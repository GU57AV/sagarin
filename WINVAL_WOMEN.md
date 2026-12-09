# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-07. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 07 Monday, 1636 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 81+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.9 points
per 40 minutes; pace = 71.7 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.79      374  |   +5.78    1 |   +4.01    2 |  +53.23    4 |  LSU
   2  JuJu Watkins              =  +8.82      287  |   +4.46   20 |   +4.36    1 |  +35.26   62 |  Southern California
   3  Jada Williams             =  +8.38      371  |   +4.88   13 |   +3.50   11 |  +50.56    6 |  LSU
   4  Ajsa Sivka                =  +8.30      256  |   +4.71   14 |   +3.58    8 |  +49.21    9 |  Kentucky
   5  Olivia Olson              =  +8.25      306  |   +4.91   11 |   +3.35   16 |  +45.56   14 |  Michigan
   6  Syla Swords               =  +8.11      313  |   +5.02    8 |   +3.09   24 |  +44.64   15 |  Michigan
   7  Dallas Loughridge         =  +7.98      304  |   +5.44    3 |   +2.54   65 |  +44.22   17 |  Michigan
   8  Zamareya Jones            =  +7.95      322  |   +4.89   12 |   +3.06   27 |  +40.20   36 |  Louisville
   9  Aubrey Galvan             =  +7.87      346  |   +5.02    9 |   +2.85   40 |  +36.39   54 |  Vanderbilt
  10  Bryanna Preston           =  +7.83      265  |   +5.35    4 |   +2.48   71 |  +39.12   38 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Grace Knox                =  +7.76      286  |   +4.00   35 |   +3.77    4 |  +56.17    1 |  LSU
  12  Breya Cunningham          =  +7.50      229  |   +5.53    2 |   +1.97  178 |  +43.87   20 |  Texas
  13  Tessa Johnson             =  +7.46      337  |   +4.58   15 |   +2.88   39 |  +28.80  140 |  South Carolina
  14  ZaKiyah Johnson           =  +7.10      296  |   +3.91   38 |   +3.19   19 |  +54.23    3 |  LSU
  15  Jadyn Wooten              =  +7.08      347  |   +4.35   24 |   +2.74   51 |  +35.86   56 |  TCU
  16  Te'Yala Delfosse          =  +7.07      292  |   +4.93   10 |   +2.14  134 |  +43.71   23 |  Michigan
  17  Jayda Clark               =  +7.03      282  |   +4.20   28 |   +2.83   43 |  +35.93   55 |  Texas
  18  Saniyah Hall              =  +6.96      256  |   +3.79   46 |   +3.17   21 |  +34.17   71 |  Southern California
  19  Berry Wallace             =  +6.94      238  |   +5.31    5 |   +1.63  301 |  +42.89   26 |  Illinois
  20  Jenica Lewis              =  +6.88      275  |   +5.28    6 |   +1.59  317 |  +33.27   78 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Jaloni Cambridge          =  +6.76      326  |   +4.45   21 |   +2.31  102 |  +26.48  192 |  Ohio St.
  22  Hannah Hidalgo            =  +6.72      342  |   +4.38   22 |   +2.34   96 |  +31.03  104 |  Notre Dame
  23  Tajianna Roberts          =  +6.69      322  |   +4.57   17 |   +2.12  136 |  +35.72   57 |  Louisville
  24  Joyce Edwards             =  +6.64      283  |   +3.94   36 |   +2.70   55 |  +30.07  117 |  South Carolina
  25  Clara Strack              =  +6.61      229  |   +3.42   63 |   +3.19   18 |  +48.09   11 |  Kentucky
  26  Laila Reynolds            =  +6.61      262  |   +3.05   96 |   +3.56   10 |  +49.85    8 |  LSU
  27  Sarah Strong              =  +6.60      321  |   +3.38   69 |   +3.22   17 |  +17.99  417 |  UConn
  28  Tianna Thompson           =  +6.57      283  |   +4.15   31 |   +2.42   82 |  +37.63   48 |  Baylor
  29  Kennedy Smith             =  +6.57      271  |   +4.17   30 |   +2.40   85 |  +31.40  101 |  Southern California
  30  Gal Raviv                 =  +6.53      358  |   +3.75   47 |   +2.79   48 |  +29.56  130 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Yuting Deng               =  +6.53      292  |   +5.26    7 |   +1.27  459 |  +30.10  116 |  Oklahoma St.
  32  Amiah Hargrove            =  +6.38      198  |   +2.75  127 |   +3.63    7 |  +41.50   32 |  Nebraska
  33  Sienna Betts              =  +6.26      243  |   +2.52  168 |   +3.74    5 |  +30.46  111 |  UCLA
  34  Kendall Dudley            =  +6.25      258  |   +3.87   40 |   +2.38   91 |  +43.87   19 |  Michigan
  35  KK Arnold                 =  +6.23      270  |   +3.26   78 |   +2.97   32 |  +20.71  336 |  UConn
  36  Imari Berry               =  +6.20      284  |   +4.29   25 |   +1.91  204 |  +38.72   42 |  Louisville
  37  Donovyn Hunter            =  +6.17      277  |   +3.18   88 |   +2.99   31 |  +27.99  150 |  UCLA
  38  Agot Makeer               =  +6.15      280  |   +4.51   18 |   +1.64  299 |  +25.72  207 |  South Carolina
  39  Sahara Williams           =  +6.13      322  |   +3.84   41 |   +2.29  105 |  +27.77  155 |  Oklahoma
  40  Avery Howell              =  +6.13      272  |   +4.35   23 |   +1.78  252 |  +30.04  121 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Jazzy Davidson            =  +6.09      281  |   +4.57   16 |   +1.52  350 |  +30.96  105 |  Southern California
  42  Madison Booker            =  +6.06      289  |   +3.80   44 |   +2.26  115 |  +33.26   80 |  Texas
  43  Tara Daye                 =  +6.05      354  |   +3.73   49 |   +2.32  101 |  +26.23  199 |  Rutgers
  44  Chloe Kitts               =  +6.01      239  |   +3.24   81 |   +2.77   49 |  +28.59  144 |  South Carolina
  45  Jovana Popovic            =  +5.89      320  |   +2.86  115 |   +3.03   29 |  +16.17  473 |  UConn
  46  Mikayla Blakes            =  +5.85      362  |   +3.30   75 |   +2.55   63 |  +31.69   98 |  Vanderbilt
  47  Monique Bobongie          =  +5.84      259  |   +3.13   91 |   +2.71   54 |  +33.67   75 |  Michigan St.
  48  Kate Koval                =  +5.83      284  |   +3.62   54 |   +2.21  124 |  +34.51   68 |  Baylor
  49  Asia Boone                =  +5.81      243  |   +3.30   74 |   +2.51   69 |  +43.88   18 |  Kentucky
  50  Kaylene Smikle            =  +5.74      284  |   +3.46   61 |   +2.28  107 |  +29.46  133 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  MiLaysia Fulwiley         =  +5.71      248  |   +2.30  218 |   +3.41   13 |  +49.95    7 |  LSU
  52  Theryn Hallock            =  +5.70      276  |   +2.62  147 |   +3.08   25 |  +31.87   96 |  Michigan St.
  53  Ashlynn Shade             =  +5.67      294  |   +3.79   45 |   +1.88  215 |  +17.58  428 |  UConn
  54  Gretchen Dolan            =  +5.62      196  |   +3.92   37 |   +1.71  284 |  +42.48   27 |  Illinois
  55  Grace Grocholski          =  +5.58      311  |   +3.22   83 |   +2.35   95 |  +23.52  260 |  Minnesota
  56  Mackenly Randolph         =  +5.58      201  |   +4.51   19 |   +1.07  567 |  +38.97   39 |  Louisville
  57  Trinity Turner            =  +5.56      330  |   +3.63   52 |   +1.93  192 |  +31.90   94 |  Baylor
  58  Emely Rodriguez           =  +5.55      269  |   +1.77  363 |   +3.78    3 |  +21.26  323 |  Syracuse
  59  Jerzy Robinson            =  +5.55      221  |   +3.55   55 |   +2.00  172 |  +30.77  107 |  South Carolina
  60  Chazadi Wright            =  +5.53      333  |   +3.32   73 |   +2.21  123 |  +23.07  276 |  Iowa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Jade Tillman              =  +5.53      194  |   +3.50   57 |   +2.03  164 |  +33.60   77 |  Ole Miss
  62  Kylee Kitts               =  +5.52      263  |   +2.68  138 |   +2.84   41 |  +27.84  153 |  Ohio St.
  63  Gabby Minus               =  +5.52      226  |   +3.12   93 |   +2.40   88 |  +34.34   69 |  Tennessee
  64  Destiny Jackson           =  +5.51      128  |   +3.41   66 |   +2.10  141 |  +54.76    2 |  Illinois
  65  Addy Nyemchek             =  +5.50      301  |   +4.26   26 |   +1.24  468 |  +24.95  231 |  Indiana
  66  Diana Collins             =  +5.48      222  |   +2.46  178 |   +3.02   30 |  +44.59   16 |  Kentucky
  67  Jordyn Jackson            =  +5.43      179  |   +3.12   92 |   +2.31  103 |  +35.19   64 |  Maryland
  68  LeeLee Bell               =  +5.41      276  |   +2.23  229 |   +3.17   20 |  +27.97  152 |  Oklahoma
  69  Kate Harpring             =  +5.40      348  |   +2.73  132 |   +2.67   58 |  +14.48  527 |  North Carolina
  70  Favour Nwaedozi           =  +5.39      262  |   +3.33   72 |   +2.06  160 |  +28.59  143 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Britt Prince              =  +5.30      255  |   +3.49   59 |   +1.82  239 |  +33.26   79 |  Nebraska
  72  Taliyah Henderson         =  +5.30      262  |   +2.23  231 |   +3.08   26 |  +27.08  173 |  Clemson
  73  Talaysia Cooper           =  +5.29      250  |   +1.63  421 |   +3.67    6 |  +27.62  158 |  Ole Miss
  74  Liv McGill                =  +5.29      265  |   +3.20   86 |   +2.09  143 |  +30.36  114 |  Oklahoma St.
  75  Milou van Vliet           =  +5.28      132  |   +3.22   84 |   +2.06  155 |  +30.06  118 |  Fairfield
  76  Sayvia Sellers            =  +5.26      258  |   +4.11   32 |   +1.15  522 |  +28.84  139 |  Washington
  77  Riley Nelson              =  +5.26      211  |   +1.89  319 |   +3.36   15 |  +24.23  247 |  Duke
  78  Aaliyah Crump             =  +5.18      227  |   +2.36  198 |   +2.82   45 |  +23.26  270 |  Duke
  79  Addi Mack                 =  +5.16      290  |   +2.73  131 |   +2.42   80 |  +25.49  218 |  Maryland
  80  Amarachi Kimpson          =  +5.10      328  |   +2.56  162 |   +2.54   64 |  +28.35  147 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Tilda Trygger             =  +5.09      216  |   +3.49   58 |   +1.60  312 |  +30.69  109 |  Washington
  82  Gisella Maul              =  +5.08      282  |   +2.80  121 |   +2.28  108 |  +26.43  193 |  California
  83  Alayna West               =  +5.08      300  |   +3.00   99 |   +2.07  152 |  +32.63   88 |  Alabama
  84  Jada Eads                 =  +5.07      249  |   +2.31  214 |   +2.75   50 |  +27.62  159 |  Tennessee
  85  Elif Istanbulluoglu       =  +5.06      211  |   +2.13  252 |   +2.93   36 |  +39.52   37 |  Louisville
  86  Clara Bielefeld           =  +5.05      221  |   +2.22  232 |   +2.83   42 |  +37.83   46 |  TCU
  87  Naomi White               =  +5.03      249  |   +3.42   65 |   +1.62  309 |  +26.77  183 |  Tennessee
  88  Courtney Ogden            =  +5.01      194  |   +1.90  316 |   +3.11   23 |  +43.81   22 |  Michigan
  89  Uche Izoje                =  +5.00      321  |   +2.37  197 |   +2.63   62 |  +19.26  378 |  Syracuse
  90  Oluchi Okananwa           =  +4.99      255  |   +3.40   67 |   +1.59  319 |  +25.28  223 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Clara Silva               =  +4.96      289  |   +3.00  100 |   +1.96  186 |  +32.79   84 |  TCU
  92  Kennedy Blair             =  +4.95      286  |   +3.26   80 |   +1.69  291 |  +29.91  125 |  Michigan St.
  93  Lanie Grant               =  +4.92      293  |   +4.17   29 |   +0.75  805 |  +31.66   99 |  TCU
  94  Samyha Suffren            =  +4.92      258  |   +3.07   95 |   +1.85  226 |  +26.04  201 |  Virginia Tech
  95  Jacy Abii                 =  +4.90      279  |   +2.93  105 |   +1.97  181 |  +29.97  123 |  Notre Dame
  96  Madison St. Rose          =  +4.89      297  |   +3.83   42 |   +1.06  573 |  +29.35  135 |  Notre Dame
  97  Amari Whiting             =  +4.85      253  |   +1.89  321 |   +2.96   34 |  +25.04  229 |  Iowa
  98  Libby Fandel              =  +4.84      329  |   +3.19   87 |   +1.65  297 |  +14.47  530 |  Kansas
  99  Daniela Abies             =  +4.82      272  |   +2.77  125 |   +2.05  162 |  +19.98  356 |  St. John's (NY)
 100  Ahnay Adams               =  +4.80      319  |   +2.50  172 |   +2.29  104 |  +27.57  160 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  McKenna Woliczko          =  +4.78      253  |   +4.11   33 |   +0.67  867 |  +25.76  206 |  Iowa
 102  Jessie-May Hall           =  +4.77      276  |   +4.23   27 |   +0.54 1004 |  +31.71   97 |  TCU
 103  Laci Steele               =  +4.74      223  |   +1.36  538 |   +3.38   14 |  +24.76  234 |  Wisconsin
 104  Anovia Sheals             =  +4.72      420  |   +2.97  102 |   +1.75  265 |  +10.63  693 |  George Mason
 105  Taylor Stremlow           =  +4.70      210  |   +3.26   79 |   +1.44  381 |  +26.98  176 |  Iowa
 106  Fadima Tall               =  +4.69      347  |   +3.42   64 |   +1.27  457 |  +11.60  644 |  Princeton
 107  Rashunda Jones            =  +4.68      282  |   +2.61  149 |   +2.07  154 |  +27.81  154 |  Arizona St.
 108  Zahirah Walton            =  +4.65      282  |   +2.32  213 |   +2.33   99 |  +19.50  369 |  West Virginia
 109  Savannah Swords           =  +4.63      226  |   +2.72  134 |   +1.91  200 |  +38.73   41 |  Kentucky
 110  Solè Williams             =  +4.62      304  |   +3.14   90 |   +1.48  359 |  +20.11  354 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Alex-Anne Bessette        =  +4.59      195  |   +3.46   62 |   +1.13  532 |  +29.81  126 |  Iowa St.
 112  KK Bransford              =  +4.59      243  |   +2.12  259 |   +2.48   72 |  +25.10  226 |  UCLA
 113  Tamar Singer              =  +4.58      360  |   +1.09  670 |   +3.49   12 |  +26.86  179 |  Butler
 114  Brooklyn Stewart          =  +4.54      222  |   +2.61  151 |   +1.94  191 |  +29.91  124 |  Oklahoma
 115  Ava Heiden                =  +4.54      246  |   +1.90  315 |   +2.64   60 |  +25.09  227 |  Iowa
 116  Jordan Lee                =  +4.52      313  |   +2.41  189 |   +2.11  138 |  +23.81  255 |  South Carolina
 117  Jess-Mine Zodia           =  +4.51      183  |   +2.42  185 |   +2.09  147 |  +34.17   72 |  Miami (FL)
 118  Jessica Dimaro            =  +4.49      234  |   +1.98  290 |   +2.51   68 |  +26.90  178 |  Virginia Tech
 119  Toby Fournier             =  +4.49      198  |   +2.37  194 |   +2.11  139 |  +22.42  293 |  Duke
 120  Blanca Quinonez           =  +4.47      239  |   +1.43  494 |   +3.04   28 |  +15.63  495 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Gia Cooke                 =  +4.47      318  |   +3.10   94 |   +1.37  414 |  +18.49  401 |  West Virginia
 122  Shaila Nde                =  +4.46      359  |   +2.44  182 |   +2.02  168 |  +16.81  449 |  Kansas St.
 123  Brooklyn Meyer            =  +4.46      250  |   +4.02   34 |   +0.44 1093 |   +8.92  796 |  South Dakota St.
 124  Kathy-Emma Otto           =  +4.45      179  |   +2.12  256 |   +2.33  100 |  +33.64   76 |  Michigan St.
 125  Timea Gardiner            =  +4.41      223  |   +2.55  164 |   +1.86  223 |  +26.63  187 |  UCLA
 126  Leila Wells               =  +4.39      285  |   +1.99  287 |   +2.40   87 |  +23.85  254 |  Virginia Tech
 127  Lara Somfai               =  +4.38      266  |   +2.58  159 |   +1.80  244 |  +33.84   74 |  TCU
 128  Aaliyah Guyton            =  +4.36      191  |   +3.36   70 |   +0.99  617 |  +38.49   43 |  Illinois
 129  Devin Coppinger           =  +4.35      258  |   +3.65   51 |   +0.70  837 |  +26.22  200 |  Washington
 130  Camille Williams          =  +4.34      107  |   +3.23   82 |   +1.11  545 |  +50.91    5 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Allison Weidner           =  +4.33      180  |   +2.51  169 |   +1.82  238 |  +35.30   60 |  Nebraska
 132  Kate Sears                =  +4.32      241  |   +2.46  179 |   +1.86  222 |  +25.23  224 |  Virginia Tech
 133  Sara Sambolic             =  +4.32      116  |   +2.53  165 |   +1.79  249 |  +42.37   28 |  Michigan St.
 134  Me'Arah O'Neal            =  +4.31      226  |   +1.78  358 |   +2.54   66 |  +41.21   33 |  Kentucky
 135  Lena Girardi              =  +4.31      292  |   +3.01   98 |   +1.30  440 |  +21.55  314 |  Utah
 136  Karlee White              =  +4.31      385  |   +3.29   76 |   +1.02  599 |   +8.32  824 |  Harvard
 137  Mykelle Richards          =  +4.31      183  |   +1.35  543 |   +2.96   33 |  +37.09   50 |  Alabama
 138  Desiree Wooten            =  +4.28      366  |   +2.61  152 |   +1.67  295 |  +13.57  574 |  NC State
 139  Zya Vann                  =  +4.25      201  |   +2.87  114 |   +1.37  411 |  +33.21   82 |  Texas
 140  Brihanna Crittendon       =  +4.23      153  |   +1.12  654 |   +3.11   22 |  +36.83   52 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Maddie Webber             =  +4.23      162  |   +2.52  167 |   +1.71  283 |  +40.73   34 |  Illinois
 142  Sienna Harvey             =  +4.23      312  |   +2.32  212 |   +1.91  202 |  +22.61  289 |  Iowa St.
 143  Reese Beaty               =  +4.19      303  |   +2.46  180 |   +1.73  274 |  +23.30  267 |  Mississippi St.
 144  Ashlyn Watkins            =  +4.16      213  |   +2.32  211 |   +1.84  230 |  +26.94  177 |  South Carolina
 145  Alicia Tournebize         =  +4.15      108  |   +1.64  415 |   +2.51   70 |  +42.26   29 |  South Carolina
 146  Kailey Woolston           =  +4.14      291  |   +2.16  245 |   +1.98  176 |  +20.68  341 |  BYU
 147  Laila Hull                =  +4.14      190  |   +1.89  322 |   +2.25  119 |  +19.85  359 |  North Carolina
 148  Sara Okeke                =  +4.12      198  |   +3.65   50 |   +0.47 1069 |  +31.87   95 |  Southern California
 149  Giselle Janowski          =  +4.12      182  |   +1.79  351 |   +2.34   97 |  +24.14  249 |  Wisconsin
 150  McKinna Brackens          =  +4.11      269  |   +2.92  107 |   +1.19  495 |  +27.05  174 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Jada Richard              =  +4.10      277  |   +1.76  368 |   +2.33   98 |  +23.32  266 |  Ole Miss
 152  Meredith Venner           =  +4.08      171  |   +2.94  103 |   +1.14  529 |  +37.87   45 |  Pittsburgh
 153  Khamil Pierre             =  +4.08      339  |   +2.90  111 |   +1.18  502 |  +13.61  573 |  NC State
 154  Aaliyah Chavez            =  +4.07      254  |   +2.01  281 |   +2.06  158 |  +18.97  388 |  Oklahoma
 155  Taylor Feldman            =  +4.07      157  |   +2.14  248 |   +1.92  196 |  +25.61  212 |  High Point
 156  Tori Oehrlein             =  +4.06      176  |   +3.47   60 |   +0.59  956 |  +27.55  161 |  Minnesota
 157  Shawnee Nordstrom         =  +4.04      253  |   +2.69  136 |   +1.35  422 |  +17.29  432 |  LMU (CA)
 158  Adriana Díaz              =  +4.03      172  |   +3.90   39 |   +0.13 1416 |  +28.85  137 |  Ohio St.
 159  Naomi Jones               =  +4.02      243  |   +2.55  163 |   +1.47  367 |  +29.01  136 |  Alabama
 160  Janeya Grant              =  +4.02      263  |   +1.75  373 |   +2.26  114 |  +19.20  379 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Lucia Yenes               =  +4.01      185  |   +2.73  130 |   +1.27  456 |  +20.35  352 |  San Francisco
 162  Malia Samuels             =  +4.00      309  |   +2.12  260 |   +1.88  214 |  +22.16  300 |  Indiana
 163  Meredith Mayes            =  +3.99      154  |   +2.37  195 |   +1.62  306 |  +24.75  235 |  Abilene Christian
 164  Tjasa Turnsek             =  +3.98      275  |   +2.02  280 |   +1.97  182 |  +23.70  257 |  Iowa St.
 165  Lety Vasconcelos          =  +3.97      109  |   +1.71  386 |   +2.26  112 |  +48.62   10 |  Illinois
 166  Elodie Lutbert            =  +3.97      278  |   +2.91  109 |   +1.06  572 |  +24.71  237 |  Houston
 167  Chloe Briggs              =  +3.95      284  |   +1.68  400 |   +2.27  111 |  +14.55  525 |  California Baptist
 168  Ace Austin                =  +3.95      394  |   +2.62  145 |   +1.33  435 |  +25.65  210 |  Alabama
 169  Taryn Barbot              =  +3.95      339  |   +2.75  126 |   +1.20  490 |  +27.19  167 |  Pittsburgh
 170  Jana Sallman              =  +3.95      194  |   +1.50  462 |   +2.45   74 |  +16.81  450 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Brinley Cannon            =  +3.95      276  |   +2.36  202 |   +1.59  320 |  +20.71  337 |  BYU
 172  Mia Woolfolk              =  +3.94      284  |   +1.94  303 |   +1.99  173 |  +30.35  115 |  Vanderbilt
 173  Julia Scott               =  +3.94      150  |   +2.06  270 |   +1.87  218 |  +33.23   81 |  Clemson
 174  Kiyomi McMiller           =  +3.92      282  |   +2.39  193 |   +1.53  342 |  +12.65  606 |  Florida
 175  Reese Ross                =  +3.89      282  |   +2.12  253 |   +1.77  257 |  +31.47  100 |  Baylor
 176  Vernell Atamah            =  +3.88      193  |   +2.17  244 |   +1.71  281 |  +37.72   47 |  Vanderbilt
 177  Chyra Evans               =  +3.88      257  |   +2.29  219 |   +1.59  315 |  +21.81  307 |  Utah
 178  Lola Lampley              =  +3.87      187  |   +1.77  362 |   +2.10  140 |  +43.85   21 |  LSU
 179  Nunu Agara                =  +3.86      253  |   +1.70  391 |   +2.17  129 |  +23.27  269 |  Maryland
 180  Marta Llompart            =  +3.86      342  |   +2.49  173 |   +1.36  418 |  +21.74  309 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Tianna Chambers           =  +3.85      284  |   +2.09  261 |   +1.76  261 |  +29.56  129 |  Alabama
 182  Leah Macy                 =  +3.85      315  |   +1.92  311 |   +1.93  195 |  +25.93  203 |  Notre Dame
 183  Ruby Whitehorn            =  +3.83      253  |   +2.14  250 |   +1.69  290 |  +27.17  168 |  Arizona St.
 184  Mackenzie Nelson          =  +3.82      334  |   +0.24 1284 |   +3.58    9 |  +20.73  334 |  Clemson
 185  Delaney Thomas            =  +3.82      195  |   +1.76  369 |   +2.06  159 |  +21.57  313 |  Duke
 186  Nene Ndiaye               =  +3.82      332  |   +2.82  120 |   +1.00  615 |  +23.22  272 |  Oklahoma St.
 187  Rainey Welson             =  +3.82      198  |   +1.37  526 |   +2.44   78 |  +27.71  156 |  Maryland
 188  Cearah Parchment          =  +3.81      166  |   +2.59  158 |   +1.22  477 |  +38.35   44 |  Illinois
 189  Aniya Trent               =  +3.81      246  |   +1.84  340 |   +1.97  180 |  +23.67  258 |  Virginia Tech
 190  Taliah Scott              =  +3.79      332  |   +2.89  113 |   +0.90  679 |  +28.07  149 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Maya Makalusky            =  +3.75      223  |   +2.74  129 |   +1.02  605 |  +26.40  194 |  Indiana
 192  Audi Crooks               =  +3.75      296  |   +2.58  161 |   +1.17  509 |  +24.50  241 |  Oklahoma St.
 193  Madison Francis           =  +3.74      281  |   +2.74  128 |   +1.01  610 |  +22.90  282 |  Mississippi St.
 194  Sophia Vital              =  +3.72      301  |   +2.24  228 |   +1.47  364 |  +14.53  526 |  Rhode Island
 195  Bella Hines               =  +3.69      212  |   +2.07  267 |   +1.61  310 |  +34.31   70 |  TCU
 196  Achol Akot                =  +3.68      264  |   +2.12  254 |   +1.56  331 |  +14.26  541 |  North Carolina
 197  Ashley Sofilkanich        =  +3.68      166  |   +1.89  323 |   +1.79  247 |  +43.08   25 |  Michigan
 198  Avary Cain                =  +3.67      308  |   +3.02   97 |   +0.65  882 |  +18.04  415 |  Oregon
 199  Melissa Guillet           =  +3.67      220  |   +2.91  108 |   +0.76  789 |  +24.50  242 |  Mississippi St.
 200  Mia Pauldo                =  +3.65      410  |   +2.91  110 |   +0.74  808 |  +19.76  364 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Trinity Jones             =  +3.64      226  |   +1.69  398 |   +1.95  190 |  +22.91  281 |  Maryland
 202  Autumn Fleary             =  +3.63      210  |   +1.86  332 |   +1.77  255 |  +19.48  371 |  Duke
 203  Edina Strausz             =  +3.63      227  |   +1.79  347 |   +1.84  232 |  +23.20  273 |  Tulane
 204  Mary Moses Amaniyo        =  +3.62      224  |   +1.18  623 |   +2.44   77 |  +13.85  562 |  UTEP
 205  Ari Long                  =  +3.62      368  |   +2.53  166 |   +1.09  558 |  +15.77  488 |  Oregon
 206  Anaya Hardy               =  +3.61      251  |   +1.37  531 |   +2.24  120 |  +27.50  162 |  Notre Dame
 207  Carys Baker               =  +3.60      251  |   +1.97  293 |   +1.63  302 |  +32.92   83 |  Louisville
 208  Qadence Samuels           =  +3.60      333  |   +2.64  141 |   +0.96  644 |  +12.28  621 |  NC State
 209  Kennedy Sanders           =  +3.59      236  |   +1.77  366 |   +1.83  235 |  +18.81  391 |  Colorado
 210  Ava Watson                =  +3.59      290  |   +1.50  465 |   +2.09  146 |  +19.72  366 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Maddi Stewart             =  +3.58      133  |   +0.87  801 |   +2.72   53 |  +38.84   40 |  Nebraska
 212  Diawna Carter-Hartley     =  +3.58      232  |   +2.60  154 |   +0.98  624 |  +14.41  535 |  Xavier
 213  Ashlyn Koupal             =  +3.58      183  |   +2.40  190 |   +1.18  507 |  +32.04   91 |  Nebraska
 214  Kennadi Williams          =  +3.56      183  |   +1.29  568 |   +2.27  110 |  +32.21   90 |  Nebraska
 215  Ayanna-Sarai Darrington   =  +3.55      150  |   +2.21  234 |   +1.34  426 |  +32.69   86 |  Arizona St.
 216  Emilee Fox                =  +3.55      244  |   +3.74   48 |   -0.19 1775 |   +7.71  866 |  South Dakota St.
 217  Kylie Torrence            =  +3.55      242  |   +1.30  564 |   +2.25  117 |  +30.44  112 |  Alabama
 218  Trista Fayta              =  +3.54      315  |   +2.33  209 |   +1.22  478 |  +18.38  405 |  Illinois St.
 219  Addison Bjorn             =  +3.54      143  |   +2.86  116 |   +0.69  856 |  +35.71   58 |  Texas
 220  Divine Tumba              =  +3.52      174  |   +2.04  276 |   +1.48  361 |  +23.17  274 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Natalie Potts             =  +3.51      184  |   +2.41  188 |   +1.10  553 |  +32.43   89 |  Nebraska
 222  Claire O'Connor           =  +3.50      176  |   +1.93  309 |   +1.57  327 |  +22.75  285 |  Colorado
 223  Olivia Hutcherson         =  +3.50      307  |   +1.58  430 |   +1.91  201 |   +9.45  763 |  Princeton
 224  Aaliyah Moore             =  +3.50      186  |   +1.91  312 |   +1.58  321 |  +24.30  245 |  Tennessee
 225  Judit Valero              =  +3.49      296  |   +0.86  811 |   +2.63   61 |  +27.09  172 |  Butler
 226  Zakiya Stephenson         =  +3.49      288  |   +1.10  668 |   +2.39   90 |  +12.85  599 |  James Madison
 227  Filipa Barros             =  +3.48      308  |   +2.28  220 |   +1.20  489 |  +18.31  406 |  Utah
 228  Anna Minaeva              =  +3.48      198  |   +1.98  288 |   +1.50  353 |  +42.07   30 |  LSU
 229  Erin Woodson              =  +3.47      214  |   +2.58  160 |   +0.89  686 |  +17.56  429 |  Abilene Christian
 230  Laia Conesa               =  +3.47      261  |   +2.62  148 |   +0.85  716 |  +20.07  355 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Sofia Ceppellotti         =  +3.46      318  |   +2.08  263 |   +1.38  406 |  +23.40  262 |  Texas St.
 232  Keanna Salave'a           =  +3.46      183  |   +1.18  621 |   +2.28  109 |  +20.71  338 |  Idaho
 233  Nevaeh Jackson            =  +3.46      341  |   +1.67  405 |   +1.79  250 |  +25.57  213 |  Butler
 234  Addison Baxter            =  +3.44      245  |   +0.98  729 |   +2.46   73 |  +19.19  380 |  Miami (OH)
 235  Jade Weathersby           =  +3.44      204  |   +2.06  272 |   +1.37  410 |  +13.36  581 |  Florida
 236  Claire Johnson            =  +3.43      250  |   +1.87  331 |   +1.56  330 |  +14.73  518 |  Murray St.
 237  Kenzie Hare               =  +3.42      337  |   +2.27  221 |   +1.15  528 |  +20.63  345 |  Indiana
 238  Rusne Augustinaite        =  +3.42      236  |   +1.38  519 |   +2.04  163 |  +23.71  256 |  Clemson
 239  Ja'Mia Harris             =  +3.41      276  |   +1.13  648 |   +2.28  106 |  +14.65  522 |  Auburn
 240  Alana Obianozie           =  +3.40      224  |   +1.64  416 |   +1.76  262 |  +19.73  365 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Kennedy Cambridge         =  +3.40      313  |   +0.48 1099 |   +2.92   37 |  +19.31  376 |  Ohio St.
 242  Meeyah Green              =  +3.39      151  |   +1.87  330 |   +1.52  348 |  +30.05  119 |  Clemson
 243  Aiyana Mitchell           =  +3.39      202  |   +1.75  375 |   +1.64  300 |  +31.07  103 |  Vanderbilt
 244  Hilke Feldrappe           =  +3.38      299  |   +0.44 1127 |   +2.94   35 |   +9.87  731 |  Columbia
 245  Taissa Queiroz            =  +3.37      209  |   +1.18  622 |   +2.19  126 |  +16.67  457 |  North Carolina
 246  Ryann Bennett             =  +3.37      171  |   +2.93  104 |   +0.43 1102 |  +28.76  141 |  Southern California
 247  Kennedy Fauntleroy        =  +3.35      259  |   +2.59  155 |   +0.76  798 |  +21.83  306 |  Tennessee
 248  Macie Phifer              =  +3.34      222  |   +1.20  612 |   +2.15  133 |  +21.60  312 |  Mississippi St.
 249  Natalie Kussow            =  +3.34      297  |   +2.65  140 |   +0.70  843 |  +19.83  362 |  Minnesota
 250  Alexia Weaver             =  +3.34      283  |   +1.79  348 |   +1.55  334 |  +15.86  485 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Lulu Twidale              =  +3.33      330  |   +2.07  266 |   +1.26  462 |  +20.64  343 |  California
 252  Nuria Jurjo               =  +3.33      214  |   +1.38  518 |   +1.95  189 |  +21.98  303 |  Miami (OH)
 253  Keziah Lofton             =  +3.33       99  |   +1.11  660 |   +2.22  122 |  +46.60   13 |  Oklahoma
 254  Meghan Andersen           =  +3.33      273  |   +1.70  393 |   +1.63  303 |   +9.67  745 |  Fairfield
 255  Bri McDaniel              =  +3.32      218  |   +1.97  292 |   +1.35  424 |  +18.39  404 |  Maryland
 256  Danyella Mporokoso        =  +3.31      281  |   +3.53   56 |   -0.22 1814 |  +18.94  389 |  Illinois St.
 257  Kennedy Klick             =  +3.31      138  |   +2.45  181 |   +0.86  706 |  +27.48  164 |  Minnesota
 258  Tatum Greene              =  +3.31      256  |   +1.46  485 |   +1.86  225 |  +20.64  344 |  Florida St.
 259  Mya Babbitt               =  +3.31      232  |   +2.59  156 |   +0.72  827 |  +24.72  236 |  Iowa St.
 260  Ehis Etute                =  +3.31      349  |   +3.62   53 |   -0.31 1913 |  +16.00  482 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Ambrosia Cole             =  +3.30      328  |   +0.94  752 |   +2.36   93 |  +16.00  483 |  Texas Tech
 262  Lainie Douglas            =  +3.29      245  |   +1.71  384 |   +1.58  322 |  +12.15  624 |  Missouri St.
 263  Isimenme Ozzy-Momodu      =  +3.29      173  |   +2.33  207 |   +0.96  639 |  +26.63  186 |  Oklahoma
 264  Kalysta Martin            =  +3.29      169  |   +1.65  412 |   +1.64  298 |  +14.28  540 |  North Texas
 265  Jessica Peterson          =  +3.28      281  |   +0.87  803 |   +2.41   84 |  +14.24  542 |  Auburn
 266  Ruby Perkins              =  +3.27      316  |   +1.08  675 |   +2.19  125 |  +21.06  328 |  California
 267  Fatou Diakite             =  +3.26      273  |   +2.62  146 |   +0.63  899 |  +15.02  508 |  South Fla.
 268  Jacy Weisbrod             =  +3.25      104  |   +1.10  665 |   +2.15  131 |  +36.95   51 |  Butler
 269  Brooke Quarles-Daniels    =  +3.25       86  |   +1.37  523 |   +1.88  217 |  +40.47   35 |  South Carolina
 270  Kennedie Shuler           =  +3.24      294  |   +2.36  200 |   +0.88  695 |   +7.92  848 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Rylie Theuerkauf          =  +3.23      244  |   +1.89  320 |   +1.34  427 |  +24.58  238 |  Tennessee
 272  Gianna Corbitt            =  +3.23      234  |   +1.51  457 |   +1.72  279 |  +26.60  189 |  Miami (FL)
 273  Madison Greene            =  +3.23      222  |   +1.23  594 |   +2.00  171 |  +30.67  110 |  Vanderbilt
 274  Saniya Jackson            =  +3.23      296  |   +1.36  536 |   +1.86  221 |  +25.55  216 |  Butler
 275  Nya Smith                 =  +3.22      335  |   +1.76  370 |   +1.46  373 |  +16.18  472 |  Georgia
 276  Elsa Lemmilä              =  +3.21      253  |   +0.41 1147 |   +2.80   47 |  +20.46  349 |  Ohio St.
 277  Skye Belker               =  +3.21      341  |   +1.16  631 |   +2.06  161 |   +9.54  754 |  Princeton
 278  Olivia Vukosa             =  +3.21      160  |   +0.52 1070 |   +2.69   56 |  +16.80  451 |  UConn
 279  Gina Garcia               =  +3.20      356  |   +2.26  223 |   +0.95  647 |  +14.87  510 |  Kansas St.
 280  Amori Jarrett             =  +3.20      189  |   +1.47  477 |   +1.73  276 |  +17.76  423 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Katie Collins             =  +3.18      311  |   +2.63  142 |   +0.55  991 |  +10.30  708 |  Penn
 282  Mecailin Marshall         =  +3.17      219  |   +1.38  516 |   +1.79  248 |  +18.12  411 |  Colorado
 283  Jocelyn Faison            =  +3.16      168  |   +1.27  578 |   +1.89  211 |  +23.90  252 |  Iowa
 284  EJ Bender                 =  +3.16      157  |   +2.79  123 |   +0.37 1153 |  +10.72  689 |  Villanova
 285  Taryn Sides               =  +3.16      399  |   +0.71  915 |   +2.45   75 |  +13.96  554 |  Kansas St.
 286  Macie Arzner              =  +3.15      174  |   +1.65  407 |   +1.49  354 |  +30.71  108 |  Pittsburgh
 287  Rachel Thatcher           =  +3.15      315  |   +2.17  243 |   +0.98  629 |  +10.54  698 |  Penn
 288  Milena Lund               =  +3.14      125  |   +1.76  372 |   +1.38  405 |  +23.33  265 |  UMass Lowell
 289  Journey Houston           =  +3.12      198  |   +2.14  247 |   +0.98  630 |  +22.20  297 |  Iowa
 290  Hope Hassmann             =  +3.12      234  |   +2.42  184 |   +0.69  847 |  +16.93  445 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Olivia Jones              =  +3.10      378  |   +2.37  196 |   +0.73  817 |   +6.99  911 |  Harvard
 292  Cali Smallwood            =  +3.10      164  |   +2.63  143 |   +0.47 1067 |  +27.25  166 |  Mississippi St.
 293  Hannah Chicken            =  +3.08      273  |   +1.19  619 |   +1.90  206 |  +18.48  402 |  Illinois St.
 294  Ella Uriarte              =  +3.08      229  |   +1.89  318 |   +1.18  500 |  +16.78  452 |  Idaho
 295  Ellie Muller              =  +3.07      190  |   +2.80  122 |   +0.27 1256 |  +21.96  304 |  Missouri
 296  Shannon Dowell            =  +3.06      281  |   +1.84  336 |   +1.22  476 |  +20.39  351 |  California
 297  Taylor Barbot             =  +3.04      297  |   +2.30  217 |   +0.74  816 |  +26.69  184 |  Pittsburgh
 298  Albina Syla               =  +3.03      211  |   +1.74  377 |   +1.29  447 |  +25.64  211 |  California
 299  Jayda Brown               =  +3.03      187  |   +0.21 1322 |   +2.82   44 |  +26.24  197 |  Tulane
 300  Fatmata Janneh            =  +3.02      219  |   +2.18  241 |   +0.84  730 |  +23.38  263 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Alisa Williams            =  +3.02      170  |   +1.91  313 |   +1.11  549 |  +25.47  219 |  Indiana
 302  Mara Braun                =  +3.01      304  |   +2.12  255 |   +0.89  689 |  +18.67  398 |  Minnesota
 303  Cassie Gallagher          =  +3.01      287  |   +2.25  225 |   +0.76  797 |   +5.46 1009 |  Marshall
 304  Kambree Taylor            =  +3.00      199  |   +1.53  450 |   +1.47  365 |  +21.29  321 |  BYU
 305  Madison Morson            =  +3.00      185  |   +1.25  584 |   +1.74  270 |  +25.55  215 |  Arizona St.
 306  Fliss Henderson           =  +3.00      273  |   +1.79  352 |   +1.21  485 |   +7.94  847 |  Columbia
 307  Milan Brown               =  +2.99      320  |   +0.08 1426 |   +2.91   38 |  +15.12  506 |  Georgia
 308  Jacey Boesel              =  +2.98      166  |   +1.46  483 |   +1.52  346 |  +19.48  372 |  Idaho
 309  Shay Bollin               =  +2.98      181  |   +2.02  279 |   +0.96  637 |  +21.19  326 |  Wisconsin
 310  Nevaeh Thomas             =  +2.97      319  |   +2.06  271 |   +0.91  675 |  +16.69  456 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Lay Fantroy               =  +2.97      269  |   +1.14  640 |   +1.83  234 |  +23.25  271 |  Texas St.
 312  Mailien Rolf              =  +2.96      275  |   +1.65  410 |   +1.31  439 |  +12.93  595 |  SMU
 313  Arisa Ihara               =  +2.96      298  |   +2.31  215 |   +0.65  884 |  +16.54  461 |  Richmond
 314  Amber Tretter             =  +2.94      196  |   +0.92  761 |   +2.03  166 |  +22.31  295 |  Miami (OH)
 315  Jhai Johnson              =  +2.94      184  |   +1.39  512 |   +1.55  335 |  +31.95   92 |  Vanderbilt
 316  Anete Adler               =  +2.93      106  |   +1.93  308 |   +1.00  614 |  +27.11  171 |  Colorado
 317  Zennia Thomas             =  +2.93      226  |   +2.35  204 |   +0.58  966 |  +24.50  240 |  Rutgers
 318  Jasmine Bascoe            =  +2.92      400  |   +2.41  186 |   +0.51 1028 |   +2.91 1209 |  Villanova
 319  Martina Borrellas         =  +2.92      229  |   +2.33  208 |   +0.59  954 |  +14.84  512 |  Rhode Island
 320  Zoe Borter                =  +2.91      246  |   +1.22  604 |   +1.70  288 |  +14.05  550 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Madalena Amaro            =  +2.91      291  |   +0.64  976 |   +2.26  113 |  +11.94  634 |  Monmouth
 322  Rhyan Mogel               =  +2.90      217  |   +1.05  696 |   +1.86  224 |  +16.01  481 |  Portland
 323  Marya Boiko               =  +2.90      108  |   +1.13  645 |   +1.77  254 |  +35.27   61 |  Maryland
 324  Clarence Djuela           =  +2.90       94  |   +1.07  685 |   +1.84  233 |  +28.84  138 |  Georgetown
 325  Shania James              =  +2.90      310  |   +0.99  725 |   +1.91  203 |  +11.66  642 |  SMU
 326  Nikki Kerstein            =  +2.90      157  |   +1.15  633 |   +1.75  268 |  +25.71  208 |  Wisconsin
 327  Ariyana Cradle            =  +2.90      196  |   +1.18  624 |   +1.72  278 |  +28.58  145 |  Louisville
 328  Stailee Heard             =  +2.90      339  |   +2.33  206 |   +0.56  984 |  +21.21  325 |  Oklahoma St.
 329  Maya Hernandez            =  +2.87      239  |   +1.48  476 |   +1.39  401 |  +14.40  536 |  LMU (CA)
 330  Josephine Fontana         =  +2.87      264  |   +1.78  356 |   +1.09  557 |  +18.10  413 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Jana El Alfy              =  +2.87      118  |   +0.97  738 |   +1.90  207 |  +22.56  290 |  UConn
 332  Zoe Best                  =  +2.86      277  |   +0.98  732 |   +1.88  216 |   +4.10 1119 |  Charlotte
 333  Brynn McGaughy            =  +2.86      222  |   +2.05  275 |   +0.81  756 |  +25.17  225 |  Washington
 334  Ciara Byars               =  +2.85       83  |   +1.44  492 |   +1.42  386 |  +47.42   12 |  Michigan
 335  Taylor Barnes             =  +2.84      319  |   +1.56  439 |   +1.28  452 |  +20.67  342 |  California
 336  Gigi Bower                =  +2.84      123  |   +1.54  448 |   +1.30  441 |  +13.95  556 |  Ohio
 337  Katie Fiso                =  +2.84      407  |   +3.82   43 |   -0.99 2519 |  +13.63  571 |  Oregon
 338  Mary Ashley Stevenson     =  +2.84      270  |   +1.03  712 |   +1.81  240 |   +9.34  772 |  Columbia
 339  Samantha Voll             =  +2.83      157  |   +1.47  481 |   +1.37  415 |  +12.56  612 |  St. Thomas (MN)
 340  Ny'Ceara Pryor            =  +2.82      311  |   +1.67  404 |   +1.15  525 |  +14.74  516 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Aga Makurat               =  +2.82      320  |   +1.85  335 |   +0.97  634 |  +16.49  462 |  Florida St.
 342  Saniyah Craig             =  +2.82      262  |   +1.77  361 |   +1.04  583 |  +10.90  681 |  Temple
 343  Saniya Burks              =  +2.81      313  |   +1.68  402 |   +1.13  533 |  +22.23  296 |  Texas St.
 344  Savannah Henderson        =  +2.81      254  |   +2.65  139 |   +0.16 1376 |  +19.53  367 |  Florida St.
 345  Destiny Agubata           =  +2.81      318  |   +2.69  137 |   +0.12 1425 |   +9.32  775 |  Georgetown
 346  Kaylah Turner             =  +2.81      272  |   +2.83  118 |   -0.03 1580 |  +10.16  712 |  Temple
 347  Nevaeh Foster             =  +2.81      276  |   +1.46  482 |   +1.34  425 |  +11.19  665 |  UIC
 348  Jasmine Brown-Hagger      =  +2.80      175  |   +2.61  150 |   +0.19 1346 |  +34.97   66 |  Illinois
 349  Tzoana Tampakou           =  +2.80      206  |   +0.87  802 |   +1.93  193 |  +18.16  410 |  Kansas St.
 350  Phoenix Stotijn           =  +2.79      259  |   +1.01  721 |   +1.79  251 |  +14.69  519 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Lola Donez                =  +2.79      217  |   +0.81  846 |   +1.97  177 |  +16.11  476 |  Fresno St.
 352  Kyndal Walker             =  +2.79      143  |   +1.45  486 |   +1.33  431 |   +6.41  944 |  Georgia Tech
 353  Mafalda Monteiro          =  +2.79      174  |   +0.79  866 |   +2.00  170 |  +13.02  591 |  Bowling Green
 354  Tori Schlagel             =  +2.74      231  |   +1.20  610 |   +1.54  338 |  +11.80  639 |  South Dakota
 355  Kymora Johnson            =  +2.73      353  |   +2.99  101 |   -0.26 1846 |   +8.19  829 |  Virginia
 356  Grace McCallop            =  +2.73      198  |   +0.81  851 |   +1.92  197 |  +21.66  310 |  Arkansas
 357  Bree Robinson             =  +2.73      333  |   +0.49 1087 |   +2.24  121 |  +10.00  721 |  James Madison
 358  Aurora Sørbye             =  +2.73      287  |   +2.43  183 |   +0.29 1239 |  +13.68  569 |  Wake Forest
 359  Logan Nissley             =  +2.72      123  |   +1.71  383 |   +1.01  608 |  +29.66  127 |  Nebraska
 360  Lourdes Da Silva Costa    =  +2.71      339  |   +0.82  837 |   +1.90  210 |   +9.22  784 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Aneisha Scott             =  +2.71      349  |   +2.50  171 |   +0.21 1329 |  +14.65  521 |  Richmond
 362  Camdyn Nelson             =  +2.71      337  |   +2.40  191 |   +0.31 1230 |   +6.31  953 |  Northwestern
 363  Jordan Marshall           =  +2.70      253  |   +0.55 1046 |   +2.15  132 |  +16.17  474 |  Louisiana Tech
 364  Kennedy Simpson           =  +2.69      145  |   +1.51  456 |   +1.18  503 |  +29.56  131 |  Tulane
 365  Delaney Gibb              =  +2.69      297  |   +1.96  298 |   +0.73  819 |  +18.59  399 |  BYU
 366  Zawadi Ogot               =  +2.69      183  |   +0.95  746 |   +1.74  273 |  +17.55  430 |  Fresno St.
 367  Maysen Hill               =  +2.68      239  |   +2.09  262 |   +0.59  942 |  +28.60  142 |  Pittsburgh
 368  Kassie Ingram             =  +2.68      234  |   +0.73  907 |   +1.96  188 |   +7.48  878 |  Marshall
 369  Kelsey Joens              =  +2.67      277  |   +1.28  571 |   +1.39  402 |   +3.77 1148 |  Villanova
 370  Delanie Hill              =  +2.66      275  |   +2.32  210 |   +0.34 1198 |  +13.08  587 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Ellie Brueggemann         =  +2.66      174  |   +3.14   89 |   -0.49 2065 |  +24.22  248 |  Oklahoma St.
 372  Reychel Douglas           =  +2.65      142  |   +0.93  758 |   +1.72  280 |  +22.74  287 |  Rice
 373  Halle Vice                =  +2.64       97  |   +1.25  587 |   +1.39  398 |  +25.95  202 |  Marquette
 374  Addison Deal              =  +2.64      275  |   +3.27   77 |   -0.62 2199 |  +15.88  484 |  Wisconsin
 375  Aliyahna Morris           =  +2.64      261  |   +1.74  378 |   +0.90  682 |   +5.07 1042 |  Arizona
 376  Shailyn Pinkney           =  +2.63       93  |   +0.87  798 |   +1.76  260 |  +17.88  420 |  Seton Hall
 377  Evalyse Cole              =  +2.63      259  |   +0.55 1048 |   +2.09  144 |   +5.21 1032 |  Toledo
 378  Lainey Spear              =  +2.63      180  |   +1.65  409 |   +0.98  628 |  +17.41  431 |  Portland
 379  Ines Goryanova            =  +2.63      153  |   +1.86  333 |   +0.77  775 |  +34.61   67 |  Baylor
 380  Maggie Mendelson          =  +2.63      212  |   -0.17 1654 |   +2.80   46 |   +9.87  728 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Zoey Ward                 =  +2.62      379  |   +2.36  201 |   +0.26 1267 |  +10.97  675 |  DePaul
 382  Kaniya Boyd               =  +2.62      277  |   +0.93  756 |   +1.69  292 |  +14.81  515 |  Texas A&M
 383  Maddyn Greenway           =  +2.62      162  |   +1.41  500 |   +1.21  487 |  +36.81   53 |  Kentucky
 384  Aaliyah Roberson          =  +2.61      277  |   +2.49  174 |   +0.13 1414 |  +26.32  196 |  Alabama
 385  Bralyah Miller            =  +2.61       92  |   +1.95  300 |   +0.66  876 |  +21.31  320 |  North Texas
 386  Dakota Howard             =  +2.61      220  |   +0.45 1121 |   +2.16  130 |  +17.71  425 |  Georgia
 387  Sydney Benally            =  +2.61      263  |   +1.31  557 |   +1.30  445 |  +18.91  390 |  BYU
 388  Savannah Catalon          =  +2.61      349  |   +0.49 1092 |   +2.12  135 |   +2.49 1246 |  Seton Hall
 389  LA Sneed                  =  +2.61      206  |   +2.70  135 |   -0.09 1661 |  +26.99  175 |  Oklahoma St.
 390  Candy Edokpaigbe          =  +2.60      277  |   +1.19  616 |   +1.41  389 |  +12.32  620 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Charnelle Hoof            =  +2.60      232  |   +0.50 1077 |   +2.10  142 |   +4.80 1067 |  Nicholls
 392  Mataya Gayle              =  +2.60      308  |   +2.60  153 |   +0.00 1547 |   +9.02  792 |  Penn
 393  Brooke Coffey             =  +2.60      103  |   +0.48 1096 |   +2.11  137 |  +41.72   31 |  Alabama
 394  Addison Harris            =  +2.59      158  |   -0.12 1611 |   +2.72   52 |   +7.26  894 |  Montana St.
 395  Niamya Holloway           =  +2.59      209  |   +0.17 1356 |   +2.42   81 |   +8.90  798 |  Creighton
 396  Mariam Traore             =  +2.58      107  |   +2.00  286 |   +0.58  968 |  +27.99  151 |  BYU
 397  Blessing Adebanjo         =  +2.57      173  |   +0.18 1341 |   +2.39   89 |  +19.87  358 |  Georgia
 398  Mia Moore                 =  +2.56      317  |   +1.03  708 |   +1.53  343 |  +17.20  437 |  Clemson
 399  Ky'She Lunan              =  +2.56      277  |   +0.99  728 |   +1.57  326 |  +13.92  559 |  NC State
 400  Ahrray Young              =  +2.56      201  |   +0.83  832 |   +1.72  277 |   +9.63  750 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Lauren Olsen              =  +2.55      259  |   +2.47  176 |   +0.07 1478 |  +11.06  671 |  California Baptist
 402  Khady Leye                =  +2.54      267  |   +3.39   68 |   -0.84 2396 |  +11.42  650 |  NC State
 403  Emily McDonald            =  +2.54      168  |   +2.30  216 |   +0.24 1298 |  +33.88   73 |  Kentucky
 404  Bonnie Deas               =  +2.54      186  |   +0.58 1024 |   +1.96  184 |  +21.26  324 |  UCLA
 405  Ines Noguero              =  +2.53      241  |   +1.70  388 |   +0.83  738 |   +7.76  861 |  Georgia Tech
 406  Grace Oliver              =  +2.53      250  |   +1.93  307 |   +0.60  938 |   +7.88  852 |  Boston College
 407  Sophie Glancey            =  +2.53      276  |   +2.73  133 |   -0.20 1790 |   +9.85  732 |  Santa Clara
 408  Callin Hake               =  +2.53      263  |   +0.93  755 |   +1.59  316 |  +20.94  331 |  Oklahoma St.
 409  Esmeralda Enriquez        =  +2.51      327  |   +2.14  246 |   +0.37 1161 |  +19.85  360 |  Houston
 410  Ally Sweeney              =  +2.51      376  |   +2.51  170 |   +0.00 1550 |  +13.74  566 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Olivia Anderson           =  +2.50      139  |   +0.59 1018 |   +1.91  199 |  +18.70  397 |  UC Santa Barbara
 412  Gracie Grzesk             =  +2.50      175  |   +2.78  124 |   -0.28 1869 |  +10.29  709 |  Green Bay
 413  Tiara Thompson            =  +2.49      154  |   +0.24 1291 |   +2.25  116 |  +17.83  422 |  UNCW
 414  Rhema Collins             =  +2.49      193  |   +1.72  382 |   +0.77  781 |  +16.07  477 |  Texas Tech
 415  Emilee Skinner            =  +2.48      163  |   +1.18  620 |   +1.30  442 |  +17.28  433 |  Duke
 416  Kimora Fields             =  +2.48      166  |   +1.35  540 |   +1.13  537 |  +24.24  246 |  Clemson
 417  Alancia Ramsey            =  +2.47      251  |   +1.69  394 |   +0.78  769 |  +25.51  217 |  Pittsburgh
 418  Vittoria Blasigh          =  +2.47      449  |   +2.12  257 |   +0.36 1180 |  +11.19  664 |  UCF
 419  Asha Sra                  =  +2.46      145  |   +0.02 1491 |   +2.45   76 |  +24.82  233 |  Tulane
 420  Jamison Philip            =  +2.46      153  |   +0.63  987 |   +1.82  236 |   +8.69  807 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Mikaia Litza              =  +2.46      398  |   +2.59  157 |   -0.13 1717 |  +10.82  684 |  DePaul
 422  Jadyn Donovan             =  +2.46       95  |   +0.56 1038 |   +1.90  209 |  +25.56  214 |  Duke
 423  Stefanie Ingram           =  +2.45      337  |   +1.84  339 |   +0.62  918 |  +12.01  629 |  South Fla.
 424  Natasa Tausova            =  +2.44      148  |   +2.01  283 |   +0.43 1100 |  +18.10  412 |  San Francisco
 425  LaNae' Corbett            =  +2.44      200  |   +0.04 1467 |   +2.40   86 |   +8.99  794 |  Elon
 426  Kierra Morrow             =  +2.43      200  |   +0.36 1185 |   +2.07  151 |   +6.75  921 |  Elon
 427  Martina Anyango           =  +2.43      194  |   +1.71  387 |   +0.73  820 |  +17.10  440 |  Texas Tech
 428  Mary Carter               =  +2.43      329  |   +1.52  453 |   +0.91  674 |  +10.20  711 |  Wake Forest
 429  Amiya Joyner              =  +2.43      179  |   +1.94  306 |   +0.49 1055 |  +30.87  106 |  Louisville
 430  Logyn Greer               =  +2.42      229  |   +1.08  674 |   +1.33  432 |  +16.05  479 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Shayla Smith              =  +2.41      270  |   +1.02  718 |   +1.40  393 |  +10.04  720 |  Temple
 432  Bella Flemings            =  +2.41      193  |   +1.45  487 |   +0.96  642 |  +15.82  486 |  Duke
 433  Kendall Bennett           =  +2.41      359  |   +1.52  452 |   +0.89  691 |   +3.06 1196 |  Binghamton
 434  Johanna Potter            =  +2.40      167  |   +0.32 1213 |   +2.08  150 |  +11.50  648 |  Stony Brook
 435  Laniah Wills              =  +2.40      165  |   +2.63  144 |   -0.22 1817 |  +26.23  198 |  Butler
 436  Alisha Peavy              =  +2.40      229  |   +0.88  793 |   +1.52  347 |  +18.75  395 |  Tulsa
 437  Adaline Sheplee           =  +2.40      261  |   +2.21  235 |   +0.19 1345 |  +14.41  534 |  Wisconsin
 438  Pania Davis               =  +2.40      103  |   +1.80  345 |   +0.59  945 |  +31.93   93 |  Southern California
 439  Sa'Myah Smith             =  +2.40      230  |   +1.64  413 |   +0.75  800 |  +22.98  279 |  Oklahoma
 440  Talexa Weeter             =  +2.39      152  |   +0.42 1144 |   +1.97  179 |  +27.49  163 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Maggie Warpus             =  +2.39      169  |   +0.64  983 |   +1.75  264 |  +10.68  691 |  Oregon St.
 442  Grace Ezebilo             =  +2.39      338  |   +0.62  997 |   +1.77  256 |   +9.37  769 |  SMU
 443  Tiffany Barbosa           =  +2.38      112  |   +2.03  278 |   +0.35 1182 |  +22.41  294 |  Portland
 444  Maya Anderson             =  +2.37      102  |   +0.29 1252 |   +2.08  149 |  +30.05  120 |  Ole Miss
 445  Jill Jekot                =  +2.36      234  |   +1.60  428 |   +0.77  782 |   +1.01 1364 |  Saint Joseph's
 446  Emily Fisher              =  +2.36      142  |   +0.51 1073 |   +1.85  227 |  +28.56  146 |  Nebraska
 447  Chloe Sotell              =  +2.35       95  |   +1.53  449 |   +0.82  744 |  +35.21   63 |  Maryland
 448  Tanja Valancic            =  +2.35      248  |   +1.07  683 |   +1.28  451 |   +0.63 1400 |  Washington St.
 449  Kate Clarke               =  +2.34      375  |   +1.51  458 |   +0.83  736 |  +11.60  645 |  DePaul
 450  Kylee Fox                 =  +2.34      249  |   +2.84  117 |   -0.50 2075 |  +10.62  694 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Jailyn Banks              =  +2.34      231  |   +0.25 1274 |   +2.08  148 |  +14.42  533 |  Georgia
 452  Chrysta Narcisse          =  +2.33      251  |   +0.35 1188 |   +1.98  175 |  +14.05  549 |  Southern Miss.
 453  Taya Ellis                =  +2.33      194  |   +0.58 1023 |   +1.75  266 |  +25.43  221 |  Butler
 454  Maia Jones                =  +2.32      250  |   +3.22   85 |   -0.90 2446 |  +10.22  710 |  Santa Clara
 455  Amayah Garcia             =  +2.32      177  |   +1.94  302 |   +0.38 1147 |  +23.50  261 |  Washington
 456  Dyani Ananiev             =  +2.32      196  |   +1.22  602 |   +1.10  551 |  +13.36  580 |  Portland
 457  Adeang Ring               =  +2.32      164  |   +1.40  503 |   +0.92  663 |  +12.63  607 |  Virginia
 458  Addy Brown                =  +2.32      206  |   +1.30  563 |   +1.02  598 |  +19.09  383 |  UCLA
 459  Riley Makalusky           =  +2.32      153  |   +1.47  478 |   +0.85  720 |  +22.62  288 |  Tennessee
 460  Kamora Pruitt             =  +2.32      184  |   +0.80  856 |   +1.52  351 |  +12.41  618 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Morgan Stewart            =  +2.32      279  |   +1.85  334 |   +0.47 1071 |  +17.22  436 |  Florida St.
 462  Olivia Jones              =  +2.32      293  |   +1.52  454 |   +0.80  757 |  +25.02  230 |  Vanderbilt
 463  Tayla Thomas              =  +2.32      170  |   +1.91  314 |   +0.41 1123 |  +21.39  318 |  Minnesota
 464  Jaeden Pratt              =  +2.31      217  |   +1.20  611 |   +1.11  547 |  +18.56  400 |  Illinois St.
 465  Alyssa Sand               =  +2.31      183  |   +0.98  730 |   +1.33  433 |   +9.26  782 |  St. Thomas (MN)
 466  Raina Tomasicka           =  +2.31      240  |   +0.39 1159 |   +1.92  198 |  +12.79  602 |  New Mexico St.
 467  Dani Carnegie             =  +2.31      271  |   +1.37  524 |   +0.93  653 |  +18.79  392 |  Iowa
 468  Jaliya Davis              =  +2.30      296  |   +1.72  381 |   +0.58  962 |  +11.29  656 |  Kansas
 469  Payton Hull               =  +2.30      210  |   +1.23  592 |   +1.07  565 |  +14.85  511 |  Abilene Christian
 470  Karina Bystry             =  +2.30      202  |   +1.14  639 |   +1.15  520 |  +24.02  250 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Meadow Roland             =  +2.29      248  |   +1.27  576 |   +1.02  601 |   +2.54 1242 |  UNLV
 472  Tabitha Betson            =  +2.28      183  |   +1.28  574 |   +1.00  613 |  +28.22  148 |  Michigan St.
 473  Brooke Moore              =  +2.28      134  |   +0.80  857 |   +1.48  362 |  +22.75  286 |  St. John's (NY)
 474  Gabby Spink               =  +2.28      183  |   +0.51 1072 |   +1.76  263 |  +13.05  588 |  Saint Louis
 475  Gracie Merkle             =  +2.28      177  |   +1.41  501 |   +0.87  703 |  +21.04  330 |  Minnesota
 476  Olivia Hamlin             =  +2.28      302  |   +2.35  203 |   -0.07 1636 |  +17.05  441 |  BYU
 477  Aryss Macktoon            =  +2.27      158  |   +0.82  843 |   +1.46  375 |  +22.52  291 |  Mississippi St.
 478  Yu Han Lin                =  +2.27      267  |   +1.64  417 |   +0.63  900 |   +3.47 1167 |  Marquette
 479  Olivia Tucker             =  +2.27       93  |   +1.35  545 |   +0.92  660 |  +27.68  157 |  St. John's (NY)
 480  Saniyah King              =  +2.27      231  |   -0.41 1899 |   +2.67   57 |   +4.71 1072 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Crystal Henderson         =  +2.26      329  |   +1.57  437 |   +0.69  851 |  +20.73  335 |  Texas St.
 482  Evelina Otto              =  +2.26      158  |   +1.77  359 |   +0.48 1060 |  +19.30  377 |  Utah
 483  Skylar Forbes             =  +2.26      286  |   +1.69  396 |   +0.57  982 |  +15.03  507 |  West Virginia
 484  Kayla Nelms               =  +2.25      163  |   +2.40  192 |   -0.15 1736 |  +29.50  132 |  Baylor
 485  Jaylah Lampley            =  +2.25      327  |   +1.36  539 |   +0.89  684 |  +19.46  373 |  Rutgers
 486  Leah Brooks               =  +2.25      144  |   +0.44 1125 |   +1.80  243 |  +32.67   87 |  Alabama
 487  Jordan Speiser            =  +2.24      286  |   +1.12  658 |   +1.13  535 |  +19.18  381 |  Oklahoma
 488  Danielle Osho             =  +2.24      263  |   +1.10  669 |   +1.15  524 |  +12.36  619 |  Auburn
 489  Lilly Williams            =  +2.24      104  |   +1.55  445 |   +0.69  848 |  +31.36  102 |  Michigan St.
 490  Mekhia Chase              =  +2.24      239  |   +1.78  353 |   +0.46 1080 |  +13.92  558 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Ayanna Patterson          =  +2.24       83  |   +1.58  435 |   +0.66  877 |  +43.12   24 |  Kentucky
 492  Jillian Huerter           =  +2.22      217  |   +1.82  344 |   +0.40 1128 |   +7.74  863 |  Fairfield
 493  Ja'Quoia Jones-Brown      =  +2.22      182  |   +1.20  609 |   +1.02  602 |  +14.62  523 |  James Madison
 494  Peyton Gerdes             =  +2.22      308  |   +0.89  779 |   +1.32  436 |  +11.68  641 |  High Point
 495  Aubrey Beckham            =  +2.22      243  |   +0.13 1391 |   +2.09  145 |  +17.26  435 |  Georgia
 496  Maya Foz                  =  +2.21      232  |   +1.14  638 |   +1.07  566 |   +9.40  767 |  Grand Canyon
 497  Madison O'Connor          =  +2.21      124  |   +0.25 1272 |   +1.96  187 |   +8.52  814 |  Montana St.
 498  Brittani Wells            =  +2.21      280  |   +1.38  515 |   +0.83  741 |  +14.47  529 |  Louisiana Tech
 499  Leah Harmon               =  +2.20      209  |   +1.47  479 |   +0.73  822 |  +19.93  357 |  Minnesota
 500  Thalia Shepard            =  +2.20      229  |   +0.02 1488 |   +2.18  127 |   +1.96 1292 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Ana Pinheiro              =  +2.19      195  |   +1.40  506 |   +0.79  761 |  +16.87  447 |  Idaho
 502  Clare Coyle               =  +2.19      291  |   +0.76  886 |   +1.43  383 |   +8.94  795 |  Furman
 503  Sharni Reisinger          =  +2.19      191  |   +0.12 1393 |   +2.06  157 |  +12.58  611 |  Davidson
 504  Khyala Ngodu              =  +2.18      237  |   +0.56 1044 |   +1.63  304 |  +15.69  491 |  West Virginia
 505  Jordin Blackmon           =  +2.18      235  |   +0.98  731 |   +1.20  491 |  +17.61  427 |  Rice
 506  Natalia Chavez            =  +2.18      117  |   +1.58  433 |   +0.60  935 |  +18.16  409 |  Abilene Christian
 507  Dora Toman                =  +2.18      223  |   +1.15  634 |   +1.03  593 |  +17.95  419 |  Tulsa
 508  Emily McElmurry           =  +2.17      200  |   +1.58  431 |   +0.59  951 |   +6.19  965 |  Eastern Wash.
 509  Sophie Swanson            =  +2.17      304  |   +2.33  205 |   -0.16 1754 |   +4.31 1097 |  Dayton
 510  Hila Karsh                =  +2.17      157  |   +1.49  471 |   +0.68  863 |  +12.62  608 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Caliyah DeVillasee        =  +2.17      326  |   +1.49  469 |   +0.67  865 |   +6.35  951 |  Cincinnati
 512  Doneelah Washington       =  +2.17      212  |   +0.91  774 |   +1.26  461 |  +21.77  308 |  Ole Miss
 513  Kennedy Austin            =  +2.17      254  |   +1.43  496 |   +0.74  809 |  +11.70  640 |  UMBC
 514  Johnea Donahue            =  +2.16      306  |   +2.48  175 |   -0.32 1921 |   +8.75  806 |  Georgetown
 515  Riley Weiss               =  +2.16      341  |   +2.05  273 |   +0.10 1446 |   +6.48  938 |  Columbia
 516  Anya McKenzie             =  +2.15      131  |   +1.41  499 |   +0.74  812 |  +17.27  434 |  New Hampshire
 517  Safi Kolliegbo            =  +2.15      253  |   +1.36  534 |   +0.79  763 |   +3.61 1162 |  Delaware
 518  Hailey Adams              =  +2.14      330  |   -0.11 1600 |   +2.25  118 |  +14.04  551 |  Rice
 519  Alicia Newell             =  +2.14      282  |   +1.36  535 |   +0.77  772 |   +3.82 1142 |  George Washington
 520  Breona Hurd               =  +2.14      283  |   +1.87  327 |   +0.26 1266 |   +7.54  875 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Mariah Clayton            =  +2.13      235  |   +1.64  418 |   +0.50 1039 |  +14.45  532 |  Southern Miss.
 522  Jess Ross                 =  +2.13      227  |   +1.23  597 |   +0.90  680 |   +2.76 1221 |  Massachusetts
 523  Nylah Wilson              =  +2.12      151  |   +0.90  777 |   +1.22  473 |  +19.00  385 |  West Virginia
 524  Rachael Okokoh            =  +2.12      142  |   -0.23 1714 |   +2.36   94 |  +25.78  204 |  Ole Miss
 525  Leia Edwards              =  +2.12      207  |   +1.61  427 |   +0.52 1021 |   +1.07 1359 |  Lehigh
 526  Kailyn Fields             =  +2.12      233  |   +1.03  711 |   +1.09  556 |   +4.30 1100 |  Radford
 527  Ashanti Fox               =  +2.12      295  |   +1.57  438 |   +0.55  999 |   +3.86 1139 |  Elon
 528  Laura Vilcinskas          =  +2.12      119  |   +1.62  422 |   +0.49 1049 |  +35.39   59 |  TCU
 529  Jalynn Bristow            =  +2.12      310  |   +0.13 1388 |   +1.98  174 |  +12.89  598 |  Texas Tech
 530  Rylee Little              =  +2.11      189  |   +1.39  508 |   +0.72  824 |  +20.94  332 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Emma Troxell              =  +2.10      140  |   +1.15  636 |   +0.95  646 |  +17.11  439 |  Abilene Christian
 532  Grace Kingery             =  +2.10      329  |   +0.95  745 |   +1.15  527 |   -4.71 1839 |  Ball St.
 533  Aniah Alexis              =  +2.10      317  |   +0.56 1037 |   +1.54  340 |  +14.47  528 |  Rice
 534  Latazia Williamson        =  +2.09      205  |   +1.11  662 |   +0.99  622 |  +11.32  655 |  South Dakota
 535  Natalie Wetzel            =  +2.09      170  |   +1.56  441 |   +0.54 1008 |  +26.50  191 |  Miami (FL)
 536  Marley Washenitz          =  +2.09      194  |   +1.94  304 |   +0.14 1390 |   +4.70 1074 |  UNLV
 537  Inia Jones                =  +2.08      261  |   +2.20  237 |   -0.11 1687 |   +5.08 1041 |  Bradley
 538  Khia Miller               =  +2.08      318  |   +1.97  295 |   +0.11 1442 |   +9.55  753 |  Georgetown
 539  Zania Socka-Nguemen       =  +2.08      237  |   +1.04  703 |   +1.04  586 |  +19.52  368 |  Indiana
 540  Eve Alexander             =  +2.07      143  |   +0.89  780 |   +1.18  504 |   +7.52  876 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Journee Hampton           =  +2.07      211  |   +1.13  647 |   +0.94  651 |   +6.33  952 |  UT Arlington
 542  Kaleo Anderson            =  +2.07      172  |   +0.20 1332 |   +1.87  220 |  +20.47  348 |  Virginia Tech
 543  Alexa Kinas               =  +2.05      291  |   +0.38 1163 |   +1.67  294 |  +17.04  444 |  Tulsa
 544  Kaelyn Hamilton           =  +2.05      260  |   +2.05  274 |   +0.00 1548 |  +18.98  387 |  Houston
 545  Sydney Bass               =  +2.05      175  |   +0.64  980 |   +1.41  388 |   +9.99  722 |  Loyola Maryland
 546  Júlia Garcia Roig         =  +2.05      282  |   +0.49 1085 |   +1.56  332 |   +6.50  935 |  Drexel
 547  Heidi Williams            =  +2.05      286  |   +0.90  778 |   +1.15  523 |  +10.40  705 |  UMBC
 548  Libby Hutton              =  +2.04      238  |   +2.47  177 |   -0.43 2025 |   +7.05  905 |  Boise St.
 549  Nyadieng Yiech            =  +2.04      299  |   +1.28  570 |   +0.75  801 |   +7.49  877 |  Grand Canyon
 550  Jenessa Cotton            =  +2.03      121  |   +0.24 1287 |   +1.79  245 |  +16.31  469 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Brilee Price              =  +2.03      125  |   +0.78  867 |   +1.25  467 |  +17.05  442 |  Austin Peay
 552  Lauren Johnson            =  +2.02      200  |   -0.01 1511 |   +2.03  165 |   +4.92 1054 |  Utah Valley
 553  Kristina Ouimette         =  +2.02      221  |   +2.14  249 |   -0.12 1703 |   +5.80  991 |  Green Bay
 554  Tutu Clayton              =  +2.01      295  |   +1.07  681 |   +0.94  649 |   +9.34  771 |  UIC
 555  Alexia Bujold             =  +2.01      269  |   +0.85  816 |   +1.16  513 |   +6.30  954 |  UAlbany
 556  Adora Nwude               =  +2.01      178  |   +0.47 1108 |   +1.54  339 |  +13.01  593 |  Wake Forest
 557  Alyssa Latham             =  +2.01      193  |   +1.30  562 |   +0.71  835 |  +18.29  407 |  Virginia Tech
 558  Carleigh Wenzel           =  +2.00      196  |   +0.84  820 |   +1.16  516 |  +23.61  259 |  Virginia Tech
 559  Jianna Morris             =  +2.00      346  |   +2.41  187 |   -0.42 2009 |  +12.61  610 |  Arkansas
 560  Brooklynn Haywood         =  +2.00      249  |   +1.82  343 |   +0.18 1357 |  +13.98  553 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Divine Dibula             =  +1.99      252  |   +1.39  511 |   +0.60  930 |   +9.75  738 |  Monmouth
 562  Natalya Hodge             =  +1.99      220  |   +0.44 1124 |   +1.55  336 |  +15.34  499 |  Missouri
 563  Kinley Asp                =  +1.99      311  |   +1.48  474 |   +0.51 1031 |   +2.86 1214 |  Marquette
 564  Lili Krasovec             =  +1.99      254  |   +0.10 1413 |   +1.89  213 |  +23.88  253 |  Butler
 565  Ashley Knox               =  +1.98       88  |   +1.55  444 |   +0.43 1105 |  +21.28  322 |  Auburn
 566  Aina Cargol               =  +1.98      288  |   +0.53 1058 |   +1.45  379 |  +11.33  654 |  San Francisco
 567  Bri Robinson              =  +1.98      166  |   +1.24  588 |   +0.74  813 |  +15.15  505 |  South Dakota
 568  Jamisyn Stinson           =  +1.98      205  |   +1.78  357 |   +0.20 1336 |   +4.14 1113 |  North Florida
 569  Kendall Puryear           =  +1.98      276  |   +0.77  881 |   +1.21  486 |  +10.13  713 |  South Fla.
 570  Kejia Ran                 =  +1.98      181  |   +0.28 1257 |   +1.69  289 |  +12.69  605 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Clare Valentine           =  +1.98      244  |   +0.38 1166 |   +1.60  314 |   +7.30  891 |  Idaho St.
 572  Brooke Zartman            =  +1.97      137  |   -0.09 1580 |   +2.06  156 |  +23.17  275 |  Miami (OH)
 573  Knisha Godfrey            =  +1.97      153  |   +0.76  883 |   +1.21  484 |  +26.66  185 |  Ole Miss
 574  Koko Akridge              =  +1.97      281  |   -0.10 1593 |   +2.07  153 |  +10.10  715 |  Sacramento St.
 575  Laura Williams            =  +1.97      137  |   +0.50 1080 |   +1.48  363 |  +22.90  283 |  Southern California
 576  Tootie Lockett            =  +1.97      228  |   +1.06  690 |   +0.91  670 |  +18.06  414 |  Mississippi St.
 577  Addison Carr              =  +1.97      118  |   +1.05  693 |   +0.91  667 |  +26.84  181 |  Texas St.
 578  Blair Baugus              =  +1.97      348  |   +0.32 1224 |   +1.65  296 |   +6.11  970 |  Middle Tenn.
 579  Molly Lavin               =  +1.96      216  |   +0.97  737 |   +0.99  623 |   +8.07  835 |  Drexel
 580  Deborah Davenport         =  +1.95      116  |   +0.06 1446 |   +1.89  212 |  +26.52  190 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Sylvie Jackson            =  +1.95       87  |   +0.11 1404 |   +1.85  229 |  +19.08  384 |  Davidson
 582  Channah Gannon            =  +1.95      148  |   +0.24 1282 |   +1.71  286 |   -3.29 1715 |  Southern Ind.
 583  Daniela López             =  +1.95      246  |   +0.20 1329 |   +1.75  267 |   +6.19  964 |  ETSU
 584  Allison Heathcock         =  +1.95      257  |   +0.10 1406 |   +1.84  231 |   +5.39 1019 |  Creighton
 585  Katie Vasecka             =  +1.94      253  |   +2.20  236 |   -0.25 1844 |   +2.55 1240 |  South Dakota St.
 586  Marley Bell               =  +1.94      129  |   +1.77  360 |   +0.17 1367 |   +9.43  766 |  Bethune-Cookman
 587  Averie Lower              =  +1.94      156  |   +1.13  649 |   +0.82  749 |  +24.92  232 |  Arizona St.
 588  Lani Smallwood            =  +1.94      115  |   +0.69  934 |   +1.25  465 |  +25.33  222 |  Mississippi St.
 589  Savi Mi                   =  +1.93      157  |   +1.35  541 |   +0.58  957 |  +14.19  544 |  San Francisco
 590  Kate Hollifield           =  +1.93      218  |   +0.96  740 |   +0.97  636 |  +12.94  594 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Madison Naro              =  +1.93      235  |   +0.78  870 |   +1.15  526 |  +11.54  646 |  UC Santa Barbara
 592  Manuella Alves            =  +1.92       97  |   +0.72  908 |   +1.20  492 |  +37.13   49 |  Illinois
 593  Cyanne Coe                =  +1.92      205  |   +0.55 1045 |   +1.37  417 |   +8.47  817 |  Fairfield
 594  Mary-Anna Asare           =  +1.92      354  |   +1.94  305 |   -0.02 1577 |   +6.59  932 |  Virginia
 595  Tateyoina Harris          =  +1.92      204  |   +1.33  553 |   +0.59  953 |   +4.83 1063 |  Coastal Carolina
 596  Orlagh Gormley            =  +1.91      329  |   +1.68  401 |   +0.22 1312 |   -1.93 1614 |  Providence
 597  Louann Battiston          =  +1.90      340  |   +0.05 1455 |   +1.85  228 |  +13.49  576 |  Rice
 598  Taylee Chirrick           =  +1.90      207  |   +0.51 1071 |   +1.38  404 |   +3.21 1188 |  Montana St.
 599  Alyssa Ervin              =  +1.90      304  |   +1.42  498 |   +0.48 1065 |   +8.67  809 |  Furman
 600  Florence Dallow           =  +1.89      143  |   +0.54 1052 |   +1.35  421 |  +17.84  421 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Allie Turner              =  +1.89      355  |   +0.81  853 |   +1.09  559 |   +4.27 1103 |  Gonzaga
 602  Taylor Wilson             =  +1.89      263  |   +0.67  954 |   +1.22  474 |   +4.95 1050 |  Army West Point
 603  Gianna Smith              =  +1.89       85  |   +1.06  686 |   +0.83  742 |  +22.12  301 |  Colorado St.
 604  London Weaver             =  +1.89      153  |   +0.31 1227 |   +1.57  324 |  +15.68  493 |  Chattanooga
 605  Eva Ruse                  =  +1.89      280  |   +2.18  242 |   -0.29 1882 |   +6.57  933 |  San Diego
 606  Ja'Kyah Smith             =  +1.88      224  |   +0.69  936 |   +1.19  494 |  +20.55  347 |  Tulane
 607  Jordan Hunter             =  +1.88      266  |   +1.12  655 |   +0.76  790 |   +3.85 1140 |  Memphis
 608  Kinley Lewis              =  +1.88      145  |   +0.25 1278 |   +1.63  305 |  +12.79  601 |  James Madison
 609  Abigail Wright            =  +1.88      349  |   +1.00  723 |   +0.87  697 |   +5.09 1040 |  Harvard
 610  Emma Broliron             =  +1.88      124  |   +0.43 1137 |   +1.44  382 |  +24.34  244 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Aniah Smith               =  +1.87      152  |   +2.04  277 |   -0.16 1755 |   +4.73 1069 |  Jacksonville
 612  Ayanna Franks             =  +1.87      278  |   +1.32  554 |   +0.55  993 |   +2.04 1287 |  Massachusetts
 613  Ella Weaver               =  +1.87      282  |   +0.46 1120 |   +1.42  387 |   +3.63 1160 |  Toledo
 614  Julianna LaMendola        =  +1.87      231  |   +1.50  463 |   +0.37 1164 |  +16.03  480 |  Miami (OH)
 615  Emilie Bessell            =  +1.87      205  |   +0.87  797 |   +0.99  619 |  +10.43  703 |  Davidson
 616  Lauryn Madsen             =  +1.86      203  |   +0.82  836 |   +1.03  588 |   +6.37  950 |  UC Irvine
 617  Tyreona Sibley            =  +1.85      187  |   +1.27  575 |   +0.58  964 |  +17.04  443 |  Georgia
 618  Isi Etute                 =  +1.85      179  |   +1.25  586 |   +0.60  934 |  +25.07  228 |  Texas
 619  Myanna Hatchette          =  +1.85      300  |   +0.74  899 |   +1.11  544 |   +4.88 1055 |  Siena
 620  Breanna Williams          =  +1.85      150  |   +1.96  297 |   -0.11 1691 |   +9.53  757 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Leah Philpotts            =  +1.85      162  |   -0.58 2063 |   +2.43   79 |  +10.64  692 |  Stony Brook
 622  MacKenzie Givens          =  +1.84      237  |   +1.76  367 |   +0.08 1468 |   +4.71 1071 |  Marquette
 623  Emma Risch                =  +1.84      228  |   +1.69  395 |   +0.15 1384 |  +14.58  524 |  Florida St.
 624  Abbey Schreacke           =  +1.84      153  |   +1.67  403 |   +0.17 1369 |  +15.44  498 |  Missouri
 625  Nyla Brooks               =  +1.84      331  |   +2.19  238 |   -0.35 1948 |   +7.62  874 |  North Carolina
 626  GiGi Battle               =  +1.84      132  |   +1.96  299 |   -0.12 1697 |  +23.36  264 |  Indiana
 627  Rebecca Donnelly          =  +1.83      249  |   +2.01  284 |   -0.17 1765 |   +4.67 1076 |  UC Davis
 628  Ksenija Scepanovic        =  +1.82      270  |   +0.60 1009 |   +1.23  472 |   +3.95 1130 |  Seton Hall
 629  Yasmeen Schmidt           =  +1.81      160  |   +1.27  580 |   +0.55  997 |  +12.44  617 |  Grand Canyon
 630  Reniya Kelly              =  +1.81      272  |   +1.56  440 |   +0.25 1275 |   +7.35  889 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Halli Poock               =  +1.81      326  |   +2.89  112 |   -1.08 2584 |   +9.04  791 |  Murray St.
 632  Queen Ikhiuwu             =  +1.81      157  |   +0.05 1460 |   +1.77  259 |  +15.24  502 |  Rhode Island
 633  Dymonique Maxie           =  +1.81      179  |   +1.04  701 |   +0.77  780 |   +7.91  849 |  UC San Diego
 634  Gabby Grantham-Medley     =  +1.81      227  |   +2.25  224 |   -0.45 2034 |   +9.53  755 |  Duquesne
 635  Brooklynn Renn            =  +1.80      201  |   +1.50  468 |   +0.31 1225 |  +10.95  676 |  Kansas
 636  McKenzie Mathurin         =  +1.80      326  |   +2.92  106 |   -1.11 2605 |  +11.15  667 |  Missouri
 637  Lauryn Swann              =  +1.80      143  |   +0.34 1200 |   +1.46  370 |  +26.85  180 |  Rutgers
 638  Eva Hamlil                =  +1.80      184  |   +0.88  789 |   +0.92  661 |  +11.94  635 |  New Mexico St.
 639  Asani Ceaser              =  +1.80      204  |   +1.34  551 |   +0.46 1079 |   +6.08  971 |  Harvard
 640  Samirah Mamoudou          =  +1.79      165  |   +1.63  420 |   +0.16 1372 |   +3.16 1190 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Zachara Perkins           =  +1.79      351  |   +1.43  493 |   +0.36 1179 |  +16.40  468 |  Rutgers
 642  Riley Grohman             =  +1.78      156  |   +1.08  676 |   +0.69  844 |  +13.10  586 |  Abilene Christian
 643  Mallory Heyer             =  +1.77      319  |   +1.87  328 |   -0.10 1671 |  +14.17  547 |  Oregon
 644  Trynce Taylor             =  +1.77      171  |   -0.76 2232 |   +2.53   67 |  +13.82  564 |  James Madison
 645  Torin Rogers              =  +1.77      186  |   +0.06 1448 |   +1.71  282 |   +7.05  904 |  App State
 646  Taylor Young              =  +1.77      286  |   +1.82  342 |   -0.05 1615 |   +4.64 1080 |  Oregon St.
 647  Leyre Urdiain             =  +1.77       87  |   +0.85  812 |   +0.91  672 |  +25.77  205 |  Georgia Tech
 648  Sarah Rambus              =  +1.77      270  |   +0.94  749 |   +0.82  743 |  +13.66  570 |  Syracuse
 649  Whitley Rogers            =  +1.76      231  |   +1.87  329 |   -0.11 1685 |  +13.46  579 |  Arkansas
 650  Alexis Bordas             =  +1.75      103  |   +0.37 1170 |   +1.38  409 |  +27.12  170 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Alana Reddy               =  +1.75      218  |   +0.05 1462 |   +1.70  287 |   -0.37 1491 |  Lehigh
 652  Juliann Woodard           =  +1.74      368  |   +0.34 1193 |   +1.40  392 |   +9.46  762 |  High Point
 653  Chloe Spreen              =  +1.74      135  |   +0.52 1065 |   +1.22  480 |  +16.42  464 |  Illinois St.
 654  GiGi Gamble               =  +1.74      316  |   +1.38  517 |   +0.36 1172 |   +8.06  837 |  Monmouth
 655  Gina Davorija             =  +1.74      278  |   +3.34   71 |   -1.61 2852 |  +11.98  633 |  DePaul
 656  Julia Dalan               =  +1.74      171  |   +0.47 1104 |   +1.27  460 |  +15.28  501 |  Portland
 657  Chelby Jordan             =  +1.73      299  |   +1.84  338 |   -0.11 1683 |   -5.22 1875 |  Belmont
 658  Kylie Buckley             =  +1.73      155  |   +1.13  644 |   +0.60  940 |   +9.44  765 |  St. Bonaventure
 659  Olivia Klanac             =  +1.73      232  |   +2.83  119 |   -1.10 2599 |   +3.44 1171 |  Coastal Carolina
 660  Daejah Richmond           =  +1.73      261  |   +0.66  964 |   +1.07  564 |   +5.13 1036 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Laine McGurk              =  +1.72      288  |   +0.43 1135 |   +1.29  448 |   +5.39 1018 |  Drexel
 662  Paloma Garcia Rosado      =  +1.71      199  |   +0.13 1387 |   +1.58  323 |   +2.82 1216 |  Hofstra
 663  Dally Moreno              =  +1.71      114  |   +1.14  642 |   +0.57  978 |   +9.79  736 |  Howard
 664  Emilija Dakic             =  +1.71      114  |   +0.78  875 |   +0.93  657 |  +21.99  302 |  Iowa St.
 665  Ella Riggs                =  +1.71      132  |   +0.80  858 |   +0.91  673 |   -2.02 1619 |  Oakland
 666  Carmen Morales Romero     =  +1.70      159  |   +1.69  397 |   +0.02 1525 |  +13.15  585 |  Southern Ill.
 667  Jasleen Green             =  +1.70      230  |   +1.96  296 |   -0.26 1853 |   +3.45 1168 |  Arizona
 668  Taija Sta. Maria          =  +1.70      243  |   +0.18 1349 |   +1.52  345 |   +5.31 1023 |  Pepperdine
 669  Lily Zeinstra             =  +1.70      320  |   +1.34  550 |   +0.35 1184 |   -0.22 1476 |  FGCU
 670  Jadyn Atchison            =  +1.69      167  |   +1.51  455 |   +0.18 1355 |   +7.12  901 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Sophie Burrows            =  +1.69      182  |   +2.25  226 |   -0.56 2132 |  +12.07  626 |  North Carolina
 672  Ivana Krajina             =  +1.69      105  |   +0.21 1320 |   +1.48  360 |  +21.10  327 |  LMU (CA)
 673  Camryn Runner             =  +1.69      267  |   +1.28  573 |   +0.41 1127 |  +13.71  567 |  Colorado St.
 674  Ja'naya Meyers            =  +1.69      159  |   +1.26  582 |   +0.43 1108 |  -13.36 2413 |  Morgan St.
 675  Brianna McDermott         =  +1.69      193  |   +0.97  739 |   +0.72  829 |   +0.73 1390 |  Holy Cross
 676  Elisabeth Aegisdottir     =  +1.68      168  |   +0.58 1028 |   +1.10  552 |   +2.41 1257 |  Liberty
 677  Hayleigh Breland          =  +1.68      292  |   +1.56  442 |   +0.12 1422 |  +11.80  638 |  Southern Miss.
 678  Jasmyn Cooper-Derba       =  +1.68      336  |   +2.36  199 |   -0.69 2258 |   +4.52 1085 |  Northwestern
 679  Elena Alvarez Castellanos =  +1.68      212  |   +0.20 1325 |   +1.47  366 |   +7.04  906 |  Davidson
 680  Landon Forbes             =  +1.67      166  |   +1.36  533 |   +0.31 1227 |  +11.23  662 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Emma Schoen               =  +1.67      145  |   +1.71  385 |   -0.04 1593 |  +18.26  408 |  Richmond
 682  Alaina Williams           =  +1.66      196  |   +1.05  695 |   +0.62  917 |  +13.01  592 |  UMBC
 683  Mya Moore                 =  +1.66      266  |   +0.78  877 |   +0.89  692 |   +5.09 1039 |  Creighton
 684  Ella Bobe                 =  +1.66      144  |   +1.06  688 |   +0.59  947 |   -3.89 1771 |  Southern Ind.
 685  Aniya Hooker              =  +1.65      260  |   +2.12  258 |   -0.46 2051 |   +8.62  811 |  Santa Clara
 686  Jaleesa Molina            =  +1.65      199  |   +0.37 1175 |   +1.28  449 |  +12.61  609 |  Syracuse
 687  Sitaya Fagan              =  +1.65      128  |   +1.50  467 |   +0.16 1380 |  +26.81  182 |  Southern California
 688  Lily Carmody              =  +1.65      322  |   +1.38  514 |   +0.27 1264 |   +5.10 1037 |  Northwestern
 689  Cristina Parrella         =  +1.65      125  |   +0.25 1273 |   +1.40  395 |  +10.78  687 |  Princeton
 690  Moriah Murray             =  +1.65      286  |   +1.66  406 |   -0.01 1565 |   +6.73  922 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Heather Baymon            =  +1.65      218  |   +1.62  425 |   +0.03 1509 |   +0.32 1431 |  Northern Colo.
 692  Maddy Skorupski           =  +1.65      319  |   +1.95  301 |   -0.30 1900 |   +3.75 1149 |  Green Bay
 693  Lauren Whittaker          =  +1.65      288  |   +0.79  865 |   +0.86  711 |   +4.56 1084 |  Gonzaga
 694  Caitlin Kramer            =  +1.64      265  |   +0.66  961 |   +0.98  626 |  +14.32  539 |  Colorado St.
 695  Jasia Ross                =  +1.64      102  |   -0.06 1561 |   +1.71  285 |  +15.54  497 |  Austin Peay
 696  TaTianna Stovall          =  +1.63      173  |   +1.30  561 |   +0.33 1208 |  +11.98  631 |  Chattanooga
 697  Molly Rullo               =  +1.63      290  |   +1.04  702 |   +0.59  949 |   +4.95 1049 |  Drexel
 698  Amaya Stewart             =  +1.63      216  |   +1.50  464 |   +0.13 1409 |  +11.26  660 |  Rhode Island
 699  Dionna Gray               =  +1.63      133  |   -0.78 2248 |   +2.41   83 |   +8.35  822 |  Arizona
 700  Lizzy Spaight             =  +1.63      101  |   +0.58 1021 |   +1.05  581 |  +27.29  165 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Ava Uhrich                =  +1.63      257  |   +1.23  591 |   +0.40 1132 |   +3.21 1187 |  Southern Utah
 702  S'Mya Nichols             =  +1.63      291  |   +0.91  764 |   +0.72  828 |   +8.46  818 |  Kansas
 703  Desrae Kyles              =  +1.63      143  |   +0.51 1074 |   +1.12  539 |  +18.98  386 |  Ole Miss
 704  Ann Zachariah             =  +1.63      256  |   +1.20  614 |   +0.43 1101 |  +11.21  663 |  VCU
 705  Lucile Jerome             =  +1.63      338  |   +2.27  222 |   -0.64 2220 |   +6.27  956 |  Xavier
 706  Alonya Waldon             =  +1.63      136  |   +2.07  264 |   -0.45 2040 |   +5.88  983 |  North Florida
 707  Lydia Chatira             =  +1.62      375  |   +1.37  525 |   +0.24 1289 |   +4.81 1066 |  Harvard
 708  Kaety L'Amoreaux          =  +1.61      305  |   +1.70  390 |   -0.09 1655 |   +5.14 1034 |  Fairfield
 709  Avery Wagner              =  +1.61      251  |   +0.62  996 |   +0.99  620 |   +3.39 1172 |  Purdue Fort Wayne
 710  Adja Kane                 =  +1.61      301  |   +1.50  461 |   +0.11 1443 |   +9.92  726 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Kathy Kersaint            =  +1.61      278  |   +0.69  933 |   +0.91  666 |   +7.82  854 |  Monmouth
 712  Courtenay Lee             =  +1.61       97  |   +0.49 1083 |   +1.11  546 |   -4.68 1834 |  Southeast Mo. St.
 713  Ava Miles                 =  +1.60      112  |   +1.15  637 |   +0.45 1083 |  +29.42  134 |  Nebraska
 714  Michaela Fairwell         =  +1.60      118  |   +1.97  294 |   -0.37 1969 |  +14.19  545 |  UC San Diego
 715  Tyi Skinner               =  +1.59      242  |   +1.16  630 |   +0.44 1098 |  +13.04  589 |  Syracuse
 716  Allison Kaminski          =  +1.59       89  |   +1.39  507 |   +0.20 1338 |   -3.06 1701 |  FDU
 717  Baylee Lowder             =  +1.59      178  |   +0.84  821 |   +0.75  802 |   +4.23 1109 |  Coastal Carolina
 718  Kyiah Prestridge          =  +1.59      231  |   +1.79  350 |   -0.20 1785 |  +14.84  513 |  Arkansas
 719  Kayla King                =  +1.59      174  |   +0.46 1117 |   +1.13  538 |  +16.74  454 |  Houston
 720  Edessa Noyan              =  +1.58      103  |   +1.37  527 |   +0.21 1332 |  +29.62  128 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Teigh Yeast               =  +1.58      332  |   +0.32 1216 |   +1.26  463 |   +4.20 1110 |  Robert Morris
 722  Camryn Tade               =  +1.57      302  |   +1.35  548 |   +0.22 1313 |   +4.07 1121 |  Army West Point
 723  Macie Mays                =  +1.57      249  |   +0.76  887 |   +0.81  753 |   +7.64  871 |  Missouri St.
 724  Daniah Trammell           =  +1.56      193  |   +0.16 1366 |   +1.40  391 |  +15.16  504 |  Arkansas
 725  Hannah Wickstrom          =  +1.56      327  |   +1.88  324 |   -0.32 1918 |   +6.60  931 |  Purdue
 726  Carter McCray             =  +1.55       87  |   +0.91  772 |   +0.65  887 |  +30.00  122 |  Michigan St.
 727  Ramiah Augurson           =  +1.55      184  |   -0.06 1557 |   +1.61  311 |  +13.82  565 |  Southern Miss.
 728  Kyla Bryant               =  +1.55      213  |   +0.64  984 |   +0.91  668 |   +7.38  884 |  Ga. Southern
 729  Aniss Tagayi              =  +1.55      230  |   +1.32  555 |   +0.23 1308 |   -3.43 1731 |  Ball St.
 730  Alice Veilleux            =  +1.55      280  |   +1.39  513 |   +0.16 1378 |   +1.03 1362 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Joy Egbuna                =  +1.54       91  |   +0.91  767 |   +0.63  904 |  +24.54  239 |  Florida St.
 732  Zoe Brooks                =  +1.54      190  |   +1.03  707 |   +0.51 1027 |   +9.30  776 |  NC State
 733  Jami Hill                 =  +1.54      156  |   +1.53  451 |   +0.01 1537 |  +26.36  195 |  Pittsburgh
 734  Nasi Simmons              =  +1.54      149  |   +0.29 1250 |   +1.25  466 |   +9.28  781 |  Columbia
 735  Aaliyah Blanchard         =  +1.53      288  |   +0.23 1298 |   +1.30  444 |   +5.61 1001 |  Middle Tenn.
 736  Saroiya Ajomale           =  +1.53      275  |   +1.16  629 |   +0.37 1158 |   +6.23  960 |  Indiana St.
 737  Taliyah Parker            =  +1.53      140  |   +0.29 1242 |   +1.23  470 |   +8.26  826 |  Florida
 738  Alicia Courthiau          =  +1.53      265  |   +1.77  365 |   -0.24 1826 |  +11.88  637 |  Wisconsin
 739  Erica Gribble             =  +1.53       81  |   +1.58  432 |   -0.05 1612 |  +22.17  299 |  Virginia
 740  Vanessa McManus           =  +1.52      189  |   +1.22  606 |   +0.31 1226 |  +10.70  690 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Erin Condron              =  +1.52      218  |   +0.25 1276 |   +1.27  458 |   +3.75 1150 |  UC San Diego
 742  Karisma Flores            =  +1.52      163  |   +0.22 1313 |   +1.30  443 |  +11.99  630 |  UC Santa Barbara
 743  Harmonie Ware             =  +1.52      140  |   +0.45 1122 |   +1.06  569 |  +16.22  470 |  Georgia
 744  Lilyana Fontcha           =  +1.52      162  |   +0.06 1450 |   +1.46  374 |  +12.46  616 |  New Mexico St.
 745  Caya Smith                =  +1.51      231  |   +1.20  608 |   +0.31 1221 |  +22.17  298 |  Oklahoma
 746  Mady Cartwright           =  +1.51      231  |   +0.52 1067 |   +0.99  616 |  +16.62  459 |  Tulsa
 747  Kortney Doman             =  +1.51      267  |   +0.24 1295 |   +1.28  454 |   +2.86 1213 |  Southern Utah
 748  Olivia Downs              =  +1.51      213  |   +0.49 1093 |   +1.03  594 |   +9.33  774 |  South Dakota
 749  Darrionna Howard          =  +1.51      159  |   +1.08  678 |   +0.43 1106 |   -4.66 1833 |  N.C. A&T
 750  Miyah Verse               =  +1.50      265  |   +0.49 1084 |   +1.01  607 |  +12.93  597 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Bryn Martin               =  +1.50      131  |   +1.08  679 |   +0.43 1107 |  +22.76  284 |  Ohio St.
 752  Kierra Merchant           =  +1.50      166  |   +0.65  969 |   +0.85  718 |   +4.24 1107 |  UTSA
 753  De'Naya Rippey            =  +1.50      184  |   +1.48  473 |   +0.02 1524 |  +11.29  658 |  Duquesne
 754  Destiny Thomas            =  +1.50      123  |   +2.07  269 |   -0.57 2147 |  +15.19  503 |  Murray St.
 755  Alyssa Jackson            =  +1.50      162  |   +1.08  677 |   +0.42 1114 |   +6.65  928 |  San Diego St.
 756  Sa'Mya Wyatt              =  +1.49      227  |   +1.31  559 |   +0.18 1354 |  +14.84  514 |  St. John's (NY)
 757  Mary Hollensteiner        =  +1.49      165  |   +0.47 1102 |   +1.02  604 |   +8.67  808 |  Harvard
 758  Emmie Streams-Stevens     =  +1.49      179  |   +1.62  426 |   -0.13 1708 |   +0.66 1398 |  Maine
 759  Anna Shreeve              =  +1.49      170  |   -0.54 2022 |   +2.02  167 |   +5.97  979 |  Utah Valley
 760  Fiona Hastick             =  +1.48      274  |   +0.64  981 |   +0.85  723 |   +3.98 1127 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Evie Bruce                =  +1.47      104  |   +0.69  930 |   +0.78  768 |  +17.69  426 |  Chattanooga
 762  Lala Woods                =  +1.47      171  |   +0.96  742 |   +0.51 1025 |   +7.00  910 |  Maine
 763  Marissa Gingrich          =  +1.47      114  |   +0.08 1428 |   +1.39  400 |  +15.55  496 |  NJIT
 764  Elisa Mevius              =  +1.47      303  |   +1.28  569 |   +0.18 1351 |   +3.55 1164 |  Green Bay
 765  Jordan Ode                =  +1.47      312  |   +1.69  399 |   -0.22 1813 |   +4.99 1048 |  Georgia Tech
 766  Ainaya Williams           =  +1.47      198  |   +0.41 1146 |   +1.05  577 |   +4.82 1064 |  Memphis
 767  Marie Outlay              =  +1.46      262  |   +0.87  805 |   +0.60  939 |   +1.74 1309 |  Detroit Mercy
 768  Blanca Thomas             =  +1.46      134  |   +0.83  831 |   +0.63  908 |  +11.54  647 |  North Carolina
 769  Emma Leon                 =  +1.46       88  |   +1.35  544 |   +0.11 1432 |   +7.74  862 |  Liberty
 770  Jocelyn Land              =  +1.46      150  |   +1.35  542 |   +0.11 1433 |   +2.16 1277 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Angelica Velez            =  +1.45      165  |   +0.85  817 |   +0.61  928 |  +14.65  520 |  Syracuse
 772  Raegan McCowan            =  +1.45      356  |   +2.00  285 |   -0.55 2123 |  +16.06  478 |  Houston
 773  Rhian Stokes              =  +1.44      121  |   -0.25 1727 |   +1.69  293 |   +1.76 1308 |  Saint Joseph's
 774  Brooke Bender             =  +1.44       97  |   +0.58 1026 |   +0.86  708 |  +10.81  686 |  Villanova
 775  Kristen McMillan          =  +1.44      210  |   +0.53 1062 |   +0.91  676 |   +8.22  827 |  Indiana St.
 776  Brooke Walker             =  +1.43      117  |   +0.66  956 |   +0.76  787 |  +18.74  396 |  Colorado
 777  Ariel Little              =  +1.43      195  |   -0.06 1556 |   +1.48  358 |   +7.98  845 |  Stony Brook
 778  Magdalena Winter          =  +1.43      193  |   -0.14 1625 |   +1.56  329 |   +9.66  747 |  UIC
 779  Cassidy Geddes            =  +1.42      225  |   -0.51 1993 |   +1.93  194 |   +6.47  941 |  William & Mary
 780  Layla Davis               =  +1.42       91  |   +1.02  713 |   +0.40 1130 |   -5.41 1887 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Meri Kanerva              =  +1.42      359  |   +0.56 1040 |   +0.86  710 |   +6.13  968 |  Xavier
 782  Lilly Taulelei            =  +1.42      160  |   +0.70  923 |   +0.72  831 |  +15.78  487 |  Rice
 783  Sinai Douglas             =  +1.42      229  |   +1.51  459 |   -0.09 1658 |   -1.63 1595 |  FGCU
 784  Key Roseby                =  +1.41      349  |   +1.77  364 |   -0.36 1955 |  +11.10  670 |  UCF
 785  Dominique Nesland         =  +1.41      176  |   +1.54  447 |   -0.13 1719 |   +0.45 1415 |  Montana
 786  Hadley Thul               =  +1.40      230  |   +2.18  240 |   -0.78 2344 |   +0.74 1386 |  South Dakota St.
 787  Keslyn Secrist            =  +1.40      280  |   +1.62  424 |   -0.22 1816 |   +9.30  777 |  Murray St.
 788  Xamiya Walton             =  +1.39      179  |   +1.33  552 |   +0.06 1485 |   +5.28 1028 |  Northwestern
 789  Candace Kpetikou          =  +1.39      313  |   +0.91  770 |   +0.49 1058 |  +11.46  649 |  UCF
 790  La'Nya Foster             =  +1.39      258  |   +2.25  227 |   -0.85 2407 |   +9.28  780 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Shelby Bowman             =  +1.39      154  |   +1.46  484 |   -0.07 1629 |   +4.46 1088 |  Western Ill.
 792  McKenna Johnson           =  +1.39      222  |   +1.38  521 |   +0.01 1531 |   +4.33 1095 |  Green Bay
 793  Paris Gilmore             =  +1.39      105  |   +0.68  944 |   +0.71  834 |   +8.05  838 |  Marshall
 794  Gift Ezekiel              =  +1.39      108  |   +1.02  717 |   +0.37 1160 |  +24.46  243 |  Iowa St.
 795  Sammie Wagner             =  +1.39      259  |   +1.98  289 |   -0.59 2162 |   +5.40 1015 |  San Diego
 796  Rayna Williams            =  +1.38      152  |   -0.78 2253 |   +2.17  128 |   -3.00 1696 |  A&M-Corpus Christi
 797  Ines Garcia Monje         =  +1.38      131  |   +0.50 1075 |   +0.87  696 |   +9.73  740 |  Davidson
 798  Taliyah Logwood           =  +1.37      158  |   +1.62  423 |   -0.25 1838 |  +10.88  682 |  Temple
 799  Paulina Hernandez         =  +1.37      190  |   +1.06  689 |   +0.31 1224 |   +4.65 1079 |  Youngstown St.
 800  Destiny Bynum-Johnson     =  +1.37      236  |   +1.03  710 |   +0.34 1197 |   +0.20 1444 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  McKenna Murphy            =  +1.37      259  |   +1.37  532 |   +0.00 1546 |  +12.81  600 |  Colorado St.
 802  Trystan James             =  +1.37      218  |   +1.70  392 |   -0.33 1928 |   +0.31 1435 |  UNLV
 803  Jailynn Brill             =  +1.37      207  |   +0.44 1132 |   +0.93  656 |   +0.69 1392 |  East Texas A&M
 804  Loghan Johnson            =  +1.37      171  |   +0.65  968 |   +0.71  833 |  +12.75  603 |  UNCW
 805  Raiane Dos Santos         =  +1.36      138  |   +0.90  776 |   +0.46 1074 |   +6.40  948 |  Stony Brook
 806  Dani Ceseretti            =  +1.36      308  |   +1.80  346 |   -0.44 2028 |   +1.56 1316 |  Villanova
 807  Heidur Karlsdottir        =  +1.36      146  |   +0.91  769 |   +0.45 1085 |  +16.42  465 |  Colorado St.
 808  Martina Boba              =  +1.36      170  |   +0.33 1212 |   +1.04  585 |  +10.84  683 |  Bryant
 809  Ja'Kahla Craft            =  +1.36      283  |   +0.17 1357 |   +1.19  496 |   +1.92 1296 |  Seton Hall
 810  Kamie Ellis               =  +1.36      138  |   +1.44  490 |   -0.08 1650 |   +5.83  987 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Jaecy Eggers              =  +1.36      235  |   +1.45  488 |   -0.09 1664 |   +2.54 1241 |  Eastern Wash.
 812  Raevin Washington         =  +1.35      229  |   +1.38  520 |   -0.02 1578 |   +9.94  724 |  Duquesne
 813  Dee Alexander             =  +1.35      208  |   +1.45  489 |   -0.10 1669 |   +7.30  892 |  Cincinnati
 814  Kendall Hendrix           =  +1.35      209  |   +0.19 1340 |   +1.16  512 |   -1.84 1606 |  Loyola Chicago
 815  Lucía Martínez López      =  +1.35      159  |   +0.71  921 |   +0.64  890 |  +15.65  494 |  Miami (OH)
 816  Sara Mangan               =  +1.35      220  |   +1.64  414 |   -0.29 1894 |   +9.83  733 |  Portland
 817  Ashley Singhateh          =  +1.34      294  |   +1.10  663 |   +0.24 1296 |   +4.10 1118 |  Indiana St.
 818  Malia Ruud                =  +1.34      165  |   -0.02 1522 |   +1.36  420 |   -0.64 1517 |  Washington St.
 819  Ni'Kiah Chesterfield      =  +1.34      192  |   +1.19  617 |   +0.15 1387 |   +7.10  902 |  Marshall
 820  Arianna Roberson          =  +1.33      156  |   +0.70  926 |   +0.63  909 |  +12.93  596 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Jessica Petrie            =  +1.33      188  |   +0.37 1174 |   +0.96  640 |  +15.69  492 |  Indiana
 822  Viki Matulevicius         =  +1.32      133  |   +0.69  939 |   +0.64  896 |   +3.01 1202 |  Towson
 823  Carmen Richardson         =  +1.32      211  |   -1.34 2644 |   +2.66   59 |   +5.01 1047 |  ETSU
 824  Syvannah Dawson           =  +1.32      178  |   +0.99  724 |   +0.32 1212 |  +13.94  557 |  St. John's (NY)
 825  Michelle Ugwah            =  +1.32      161  |   -0.06 1551 |   +1.37  413 |   +5.83  989 |  Eastern Ky.
 826  Shelley Duchemin          =  +1.31      167  |   -0.06 1553 |   +1.37  412 |   +2.16 1276 |  Seattle U
 827  Prasayus Notoa            =  +1.31      231  |   +1.32  556 |   -0.01 1564 |  +15.71  489 |  BYU
 828  Taylor Henderson          =  +1.31      294  |   +1.98  291 |   -0.67 2248 |   +5.98  976 |  Purdue
 829  Jada Kendrick             =  +1.31      183  |   -0.59 2071 |   +1.90  205 |   +5.62  998 |  Howard
 830  Louis Volker              =  +1.31      332  |   +1.93  310 |   -0.62 2191 |  +10.44  700 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Eva Agba                  =  +1.30      245  |   +0.83  830 |   +0.47 1070 |   +9.37  768 |  New Mexico St.
 832  Kanija Daniel             =  +1.30      205  |   +0.53 1061 |   +0.77  783 |  +18.77  394 |  Tulane
 833  McKinley Willardson       =  +1.30      180  |   -0.71 2187 |   +2.00  169 |   +9.67  746 |  California Baptist
 834  Ashleigh Battle           =  +1.30      200  |   -0.27 1754 |   +1.57  328 |   -7.43 2042 |  Charleston So.
 835  Maggie Hutka              =  +1.29      203  |   +0.38 1161 |   +0.91  669 |   +5.25 1030 |  Idaho St.
 836  Kennedy Umeh              =  +1.29       94  |   +0.10 1405 |   +1.19  497 |   +3.48 1165 |  Stanford
 837  Theresa Hagans            =  +1.29      363  |   -0.17 1645 |   +1.46  376 |   +7.80  855 |  SMU
 838  Kayla Cooper              =  +1.29      325  |   +1.05  697 |   +0.24 1291 |   +6.80  919 |  Southern Ill.
 839  Ella Ryan                 =  +1.29      116  |   +0.25 1275 |   +1.04  587 |  +25.66  209 |  Arizona St.
 840  Anna Liepina              =  +1.28      135  |   +0.93  757 |   +0.35 1187 |  +23.29  268 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Kylie Ray                 =  +1.28      340  |   +1.44  491 |   -0.16 1749 |   +4.25 1104 |  San Diego
 842  Devin Cosgriff            =  +1.28       82  |   +0.99  727 |   +0.29 1244 |  +35.10   65 |  Michigan
 843  Kaylinn Bethea            =  +1.27      172  |   +1.87  326 |   -0.60 2172 |   -0.88 1537 |  Saint Joseph's
 844  Aubrey Shaw               =  +1.27      172  |   +0.01 1493 |   +1.25  464 |   +6.49  937 |  Harvard
 845  Lyriq Mastin              =  +1.27      174  |   +0.10 1407 |   +1.16  514 |   +2.30 1266 |  Tennessee Tech
 846  Adriana Robles            =  +1.26      220  |   +0.71  917 |   +0.54 1001 |   +1.22 1344 |  UTSA
 847  Nataliyah Gray            =  +1.25      150  |   +0.21 1317 |   +1.04  584 |  +17.73  424 |  Tulane
 848  Lana McCarthy             =  +1.25      130  |   +0.49 1094 |   +0.76  786 |   +7.78  856 |  Fairfield
 849  London Caldwell           =  +1.25      142  |   +1.09  672 |   +0.16 1379 |   +4.33 1096 |  Delaware
 850  Jocelyn Schiller          =  +1.25      207  |   +0.68  943 |   +0.57  980 |   +1.47 1328 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Elina Aarnisalo           =  +1.25      183  |   +1.49  472 |   -0.24 1834 |  +13.21  584 |  UCLA
 852  Ashlyn Rean               =  +1.24      198  |   +0.59 1015 |   +0.65  885 |  +12.55  614 |  Fresno St.
 853  Skylar Jones              =  +1.24      191  |   +1.55  446 |   -0.31 1910 |  +21.41  316 |  Baylor
 854  Emily Robinson            =  +1.24      378  |   +1.27  579 |   -0.03 1585 |  +11.29  657 |  Arkansas
 855  Amanda Muse               =  +1.23       88  |   +0.54 1054 |   +0.69  849 |  +21.61  311 |  UCLA
 856  McKynnlie Dalan           =  +1.23      171  |   +0.33 1207 |   +0.90  683 |   +6.13  969 |  Gonzaga
 857  Brooke Carlson            =  +1.23      131  |   +0.94  748 |   +0.28 1248 |  +21.40  317 |  Washington
 858  Sienna Wolfe              =  +1.22      143  |   +1.65  408 |   -0.43 2023 |   +2.79 1218 |  Wofford
 859  Stella Lockhart           =  +1.22      124  |   +0.69  938 |   +0.53 1013 |   +9.79  735 |  Georgetown
 860  Amber Bullard             =  +1.22      221  |   +0.36 1186 |   +0.86  709 |   +5.52 1007 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Ayala Oren                =  +1.22      288  |   +0.79  861 |   +0.42 1110 |   +8.51  815 |  Duquesne
 862  Imani Lester              =  +1.21      162  |   -0.59 2073 |   +1.81  241 |  +17.14  438 |  Rutgers
 863  Maya Braxton-Young        =  +1.21      236  |   +0.65  967 |   +0.56  989 |   +8.10  833 |  New Hampshire
 864  Keiara Curtis             =  +1.21      158  |   +0.48 1097 |   +0.73  821 |   +1.11 1356 |  New Mexico
 865  Katie Donovan             =  +1.20      274  |   +0.34 1201 |   +0.87  702 |   +1.23 1343 |  Davidson
 866  Maria Konstantinidou      =  +1.20       91  |   +0.54 1055 |   +0.67  874 |   +6.87  917 |  San Diego St.
 867  Grace Slaughter           =  +1.20      366  |   +2.07  265 |   -0.87 2428 |   +9.60  751 |  Missouri
 868  Spela Brecelj             =  +1.20      236  |   +0.86  809 |   +0.34 1203 |   +9.71  744 |  California Baptist
 869  Zara Russell              =  +1.20      164  |   +0.97  735 |   +0.22 1310 |  +16.89  446 |  California
 870  Kyla Abraham              =  +1.20      118  |   +0.28 1260 |   +0.92  664 |  +25.44  220 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Ashlynn Brooke            =  +1.19      191  |   +0.96  744 |   +0.24 1300 |   +1.93 1295 |  NIU
 872  Yohana Fami               =  +1.19      133  |   -0.38 1863 |   +1.57  325 |  +16.65  458 |  St. John's (NY)
 873  Tahira Muhammad           =  +1.19      128  |   +0.85  813 |   +0.34 1199 |   +8.88  799 |  Dartmouth
 874  Jasmyn Lott               =  +1.19      283  |   +0.83  835 |   +0.37 1166 |   -1.03 1553 |  UNLV
 875  Karina Gordon             =  +1.19      193  |   +0.85  814 |   +0.34 1201 |   +1.62 1313 |  FGCU
 876  Talayah Walker            =  +1.19      323  |   +1.30  566 |   -0.11 1681 |   +4.82 1065 |  Georgia Tech
 877  Caitlyn Kramer            =  +1.19      263  |   +0.54 1053 |   +0.65  886 |   +1.19 1348 |  Brown
 878  Hodaya Kabada             =  +1.19      119  |   +0.61 1000 |   +0.58  970 |   +4.13 1115 |  CSUN
 879  Harissoum Coulibaly       =  +1.19      174  |   +1.01  720 |   +0.18 1356 |  +16.77  453 |  Tennessee
 880  Grace Ndubueze            =  +1.18      105  |   -0.35 1830 |   +1.53  344 |  +21.34  319 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Amy Terrian               =  +1.18      203  |   -0.00 1507 |   +1.18  501 |  +19.49  370 |  Michigan St.
 882  Oshauna Holland           =  +1.18      240  |   +1.90  317 |   -0.72 2289 |   +8.79  804 |  Wake Forest
 883  Ella Johnson              =  +1.18      140  |   -0.32 1803 |   +1.50  352 |   +1.54 1320 |  Montana St.
 884  Sintija Aukštikalnytė     =  +1.18      148  |   +1.17  626 |   +0.01 1541 |  +11.34  652 |  Virginia
 885  E'Marriha Johnson         =  +1.17      127  |   +1.40  505 |   -0.24 1821 |  +13.56  575 |  Louisiana Tech
 886  Ella Trinkaus             =  +1.17      146  |   +0.18 1345 |   +0.99  621 |   +6.38  949 |  St. Bonaventure
 887  Amiya Moses               =  +1.17      183  |   +0.41 1150 |   +0.76  795 |   -2.61 1667 |  La Salle
 888  Maliyah Meeks             =  +1.17      126  |   +0.67  950 |   +0.49 1048 |   -0.49 1504 |  Troy
 889  Ava Schmidt               =  +1.17      109  |   +0.59 1016 |   +0.57  974 |  +16.44  463 |  Santa Clara
 890  Atlee Vanesko             =  +1.16       98  |   +0.89  782 |   +0.27 1261 |  +26.62  188 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Stephanie Okechukwu       =  +1.15      160  |   -0.20 1681 |   +1.35  423 |  +15.71  490 |  Texas Tech
 892  Jordana Codio             =  +1.14      189  |   +0.26 1270 |   +0.88  693 |  +14.45  531 |  Georgia
 893  Kam Herring               =  +1.14       92  |   +1.12  653 |   +0.02 1522 |   +9.66  748 |  Marquette
 894  Gabriella Kelley          =  +1.14      127  |   +0.64  985 |   +0.51 1029 |   +9.55  752 |  Penn
 895  Josie Agnew               =  +1.14      247  |   -0.42 1910 |   +1.56  333 |   +7.63  873 |  California Baptist
 896  Tessa Grady               =  +1.13      231  |   +1.50  466 |   -0.37 1960 |   +1.92 1297 |  Coastal Carolina
 897  Erica Finney              =  +1.13      156  |   +1.48  475 |   -0.35 1951 |   +9.00  793 |  LMU (CA)
 898  Amelia Pfeiffer           =  +1.13      124  |   +0.39 1158 |   +0.74  814 |   +6.29  955 |  Tennessee Tech
 899  Jahda Denis               =  +1.13      346  |   +1.65  411 |   -0.52 2093 |   +7.03  907 |  Saint Louis
 900  Grace Mbugua              =  +1.13      123  |   +0.71  916 |   +0.42 1115 |  +27.15  169 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Ashlinn James             =  +1.13      135  |   +0.94  753 |   +0.19 1344 |  +20.16  353 |  Indiana
 902  Ava Leroux                =  +1.13      203  |   +1.06  691 |   +0.07 1481 |   +4.33 1094 |  Robert Morris
 903  Kate Novik                =  +1.12      255  |   +0.18 1344 |   +0.94  648 |  +10.44  702 |  South Fla.
 904  Kailyn Gilbert            =  +1.12      353  |   +0.07 1435 |   +1.05  575 |  +12.19  622 |  Texas A&M
 905  Tierney Madigan           =  +1.12      273  |   +2.13  251 |   -1.01 2528 |   -0.44 1498 |  Milwaukee
 906  Nohealani Stores          =  +1.12       92  |   -0.10 1589 |   +1.22  479 |  +11.66  643 |  UC Irvine
 907  Alyssa Koerkenmeier       =  +1.12      269  |   -0.03 1538 |   +1.15  519 |   +7.77  860 |  Saint Louis
 908  Marta Guilera             =  +1.12      159  |   -0.21 1690 |   +1.33  430 |   +3.69 1157 |  Winthrop
 909  Rylie Hite                =  +1.12      185  |   +1.26  581 |   -0.14 1733 |   -2.01 1618 |  East Carolina
 910  Amiyah Reynolds           =  +1.11      128  |   +0.77  878 |   +0.34 1200 |   +2.42 1255 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Kayla Mount               =  +1.11      158  |   +0.91  773 |   +0.21 1333 |  +11.35  651 |  Western Caro.
 912  Tish Blackwood            =  +1.11      133  |   -0.35 1835 |   +1.46  372 |  +10.46  699 |  Austin Peay
 913  Maren Westin              =  +1.10      126  |   +0.42 1142 |   +0.68  860 |   +7.78  857 |  Green Bay
 914  Mikayla Werner            =  +1.10      188  |   -0.72 2200 |   +1.82  237 |   +5.28 1027 |  St. Thomas (MN)
 915  Keira Lindemans           =  +1.10      107  |   +1.17  627 |   -0.07 1631 |   +5.24 1031 |  Oregon St.
 916  Katie Reed                =  +1.10      145  |   +0.86  807 |   +0.24 1299 |  +13.47  578 |  Murray St.
 917  Kendall Carruthers        =  +1.10      222  |   -0.00 1505 |   +1.10  554 |   +0.99 1367 |  Toledo
 918  Awa Fane                  =  +1.10      109  |   +0.48 1100 |   +0.62  913 |   +9.49  760 |  Stony Brook
 919  Camryn Collins            =  +1.10      216  |   +0.61 1001 |   +0.49 1057 |   +4.46 1089 |  Northeastern
 920  Sophia Gregory            =  +1.09      179  |   -0.37 1855 |   +1.46  371 |   +0.27 1438 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Gabbie Grooms             =  +1.09      197  |   +0.68  945 |   +0.42 1117 |  +10.98  673 |  Chattanooga
 922  Hannah Kohn               =  +1.09      312  |   +1.07  680 |   +0.02 1526 |  +10.09  717 |  South Fla.
 923  Summer Yancy              =  +1.09      335  |   +0.30 1235 |   +0.79  764 |   +4.87 1056 |  George Mason
 924  Laylah Reese              =  +1.09      232  |   -0.24 1718 |   +1.33  434 |   -2.59 1665 |  Central Ark.
 925  Aima Ofunrein             =  +1.09      222  |   +1.51  460 |   -0.42 2014 |   +2.37 1260 |  Brown
 926  Praise Egharevba          =  +1.08      117  |   +0.56 1042 |   +0.53 1015 |   +5.87  985 |  UTSA
 927  Tessa Liggio              =  +1.08      267  |   +1.37  530 |   -0.29 1885 |   +2.51 1244 |  Bucknell
 928  Izzie Harms               =  +1.08       88  |   -0.14 1628 |   +1.22  475 |  +11.25  661 |  Boise St.
 929  Jade Jones                =  +1.08      255  |   -0.52 2008 |   +1.60  313 |   +6.26  957 |  Cincinnati
 930  Lilah Moore               =  +1.07      120  |   -0.01 1510 |   +1.08  561 |   +0.37 1426 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Brooke McLeod             =  +1.07      248  |   -0.10 1592 |   +1.17  508 |   +2.31 1265 |  Dayton
 932  Kobe Johnson              =  +1.07      112  |   +0.69  932 |   +0.37 1156 |   +5.45 1010 |  UTEP
 933  Olivia Johnston           =  +1.07      217  |   -0.15 1635 |   +1.22  481 |   -0.92 1540 |  Lehigh
 934  Gerda Raulusaityte        =  +1.06      198  |   +0.17 1352 |   +0.89  690 |   +1.14 1353 |  Arizona
 935  Tristen Taylor            =  +1.06      240  |   +0.60 1011 |   +0.46 1076 |   +7.36  886 |  Temple
 936  Nile Muguira Orbe         =  +1.05      108  |   +0.24 1283 |   +0.81  750 |   +2.65 1232 |  Western Mich.
 937  Raven Preston             =  +1.05      187  |   +1.05  692 |   -0.01 1560 |   +3.87 1137 |  App State
 938  Zyanna Walker             =  +1.05      249  |   +0.08 1432 |   +0.97  633 |  +12.48  615 |  Colorado
 939  Natalie Picton            =  +1.05      286  |   -0.27 1753 |   +1.32  437 |   +8.13  831 |  Sacramento St.
 940  Nicole Torresani          =  +1.04      327  |   +0.12 1394 |   +0.92  662 |   +7.86  853 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Teryn Gardner             =  +1.04      293  |   +2.21  233 |   -1.17 2638 |   +3.02 1201 |  Gonzaga
 942  Aspen Caldwell            =  +1.04      314  |   +0.32 1223 |   +0.72  826 |   +4.31 1098 |  Idaho St.
 943  Quanirah Montague         =  +1.03      190  |   +0.22 1312 |   +0.81  751 |   +8.01  842 |  Auburn
 944  Olivia Schmitt            =  +1.03       97  |   +0.29 1244 |   +0.74  815 |  +17.96  418 |  Syracuse
 945  Tiara Bellamy             =  +1.03      211  |   +0.44 1129 |   +0.59  950 |  +10.12  714 |  UMBC
 946  Noa Morro                 =  +1.03      149  |   -0.36 1846 |   +1.39  403 |  +32.73   85 |  LSU
 947  Francie Morris            =  +1.03      212  |   +0.28 1256 |   +0.74  806 |   -5.84 1922 |  Samford
 948  Reyleigh Hess             =  +1.02      199  |   +0.65  971 |   +0.37 1159 |   +9.74  739 |  California Baptist
 949  Ava Andrews               =  +1.02      224  |   +0.78  874 |   +0.24 1294 |   +0.17 1448 |  Delaware
 950  Caterina Piatti           =  +1.02      271  |   +1.26  583 |   -0.24 1827 |   +6.41  947 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Anala Nelson              =  +1.02      250  |   +0.17 1358 |   +0.85  721 |   +4.66 1078 |  ETSU
 952  Bergan Kinnebrew          =  +1.01      220  |   +0.46 1111 |   +0.55  995 |   -1.45 1582 |  UNLV
 953  Sina Höllerl              =  +1.01      128  |   +0.70  929 |   +0.32 1217 |  +23.95  251 |  Oklahoma
 954  Teagan Mallegni           =  +1.01      261  |   +0.65  970 |   +0.36 1173 |  +11.89  636 |  Wisconsin
 955  Aimee Michel              =  +1.01      303  |   +0.72  911 |   +0.29 1241 |   +7.66  869 |  New Mexico St.
 956  Kaliyah Sain              =  +1.01      275  |   +1.34  549 |   -0.34 1938 |   -1.90 1609 |  Maine
 957  Jada Hunter               =  +1.01      193  |   -0.44 1929 |   +1.45  377 |   +9.94  725 |  Fresno St.
 958  Haven Ford                =  +1.01      288  |   +2.18  239 |   -1.17 2640 |   +7.64  872 |  Murray St.
 959  Melicia Nelson            =  +1.00      131  |   +0.60 1006 |   +0.40 1129 |   +4.63 1081 |  Southern Utah
 960  Angela Williams           =  +1.00      220  |   +0.68  946 |   +0.33 1209 |   +8.49  816 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Edie Clarke               =  +1.00      224  |   -0.54 2032 |   +1.55  337 |  +13.48  577 |  Clemson
 962  Jelena Savic              =  +1.00      187  |   +0.21 1321 |   +0.80  760 |   +9.73  742 |  Sacramento St.
 963  Caitlin Staley            =  +1.00      116  |   +1.13  643 |   -0.13 1718 |  +30.37  113 |  Alabama
 964  Amaia Jackson             =  +1.00       91  |   +1.22  605 |   -0.21 1809 |  +20.62  346 |  Clemson
 965  Lauren Jacobs             =  +1.00      146  |   +0.33 1208 |   +0.67  866 |  +19.84  361 |  Ole Miss
 966  Vanessa Harris            =  +0.99      289  |   +0.31 1228 |   +0.68  862 |   +4.84 1061 |  Florida
 967  Jaida Civil               =  +0.99      236  |   +0.14 1383 |   +0.85  715 |  +16.73  455 |  Ole Miss
 968  Brooke Wilson             =  +0.99      235  |   -0.02 1523 |   +1.01  611 |   +3.65 1159 |  Army West Point
 969  Terrayah McCoy            =  +0.99      197  |   +1.78  355 |   -0.79 2348 |   -2.09 1627 |  East Texas A&M
 970  Naomy Zonzon-Huyghe       =  +0.99      174  |   -0.41 1904 |   +1.40  397 |   +8.33  823 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Rieyan DeSouze            =  +0.98      154  |   +0.09 1419 |   +0.89  685 |  +14.74  517 |  Texas A&M
 972  Alayna Rocco              =  +0.98      151  |   +0.29 1249 |   +0.69  846 |   +5.36 1021 |  Harvard
 973  Maddy Potts               =  +0.98      147  |   -0.49 1975 |   +1.47  368 |   -3.50 1741 |  Saint Joseph's
 974  Vivien Nejašmić           =  +0.97      210  |   -0.52 2000 |   +1.49  355 |   -2.38 1648 |  La Salle
 975  Princess Okafor Nweze     =  +0.97      142  |   +0.59 1014 |   +0.38 1150 |   +0.80 1379 |  CSUN
 976  Shannon Blacher           =  +0.97      210  |   +0.05 1452 |   +0.92  665 |   -9.50 2188 |  Southern Ind.
 977  Jada Gay                  =  +0.97      170  |   -0.22 1694 |   +1.19  498 |  +10.97  674 |  Southern Miss.
 978  Anaiah Jenkins            =  +0.97      118  |   +0.03 1473 |   +0.93  654 |   +2.03 1289 |  Radford
 979  Jazzy Wilkerson           =  +0.97      193  |   -0.40 1895 |   +1.37  416 |   +5.09 1038 |  Idaho St.
 980  ZaRihanna Rudolph         =  +0.96      164  |   +1.10  667 |   -0.13 1720 |   +1.96 1294 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Brianna Mead              =  +0.96      189  |   +0.91  768 |   +0.05 1496 |   +1.12 1355 |  North Florida
 982  Jayda McNabb              =  +0.96      310  |   +0.20 1331 |   +0.77  784 |   +3.58 1163 |  Air Force
 983  Evyn Carrier              =  +0.96      143  |   +1.16  628 |   -0.21 1802 |   +9.87  727 |  UIC
 984  Jalayah Ingram            =  +0.95      154  |   +1.23  593 |   -0.28 1872 |  +14.39  537 |  Texas Tech
 985  Claudia Acin              =  +0.95      104  |   +1.58  429 |   -0.63 2212 |   +1.55 1317 |  Liberty
 986  Eris Lester               =  +0.95       86  |   +0.89  781 |   +0.06 1491 |  +14.94  509 |  Virginia
 987  Kynnedi Davis             =  +0.95      241  |   +1.04  700 |   -0.09 1668 |   +6.06  973 |  Southern Ill.
 988  Monet Dance               =  +0.95      175  |   +0.32 1217 |   +0.63  905 |   +6.25  959 |  William & Mary
 989  Lydia Ledford             =  +0.95      181  |   -0.80 2264 |   +1.75  269 |  +10.92  678 |  Chattanooga
 990  Casey Harter              =  +0.95      355  |   +2.07  268 |   -1.12 2611 |   +2.46 1251 |  Northwestern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Sara Caetano              =  +0.94      214  |   +1.11  659 |   -0.17 1757 |   +3.69 1156 |  Bowling Green
 992  Alexis Cortez             =  +0.94      265  |   +0.81  849 |   +0.13 1412 |   +3.74 1151 |  Air Force
 993  Aleah Snead               =  +0.94      217  |   +0.81  854 |   +0.13 1404 |   -2.63 1669 |  Saint Joseph's
 994  Heloisa Carrera           =  +0.94      192  |   +0.34 1195 |   +0.59  946 |  +20.46  350 |  Arizona St.
 995  Deniya Prawl              =  +0.93      126  |   -0.35 1833 |   +1.28  450 |  +22.93  280 |  Louisville
 996  Vivian Iwuchukwu          =  +0.93      269  |   +1.39  510 |   -0.46 2048 |   +3.94 1131 |  Florida
 997  Julia Coleman             =  +0.93      257  |   +1.57  436 |   -0.65 2223 |   +8.00  843 |  UIC
 998  Elli Guiney               =  +0.92      271  |   -0.70 2176 |   +1.62  308 |   +2.75 1223 |  Pepperdine
 999  Anne Bair                 =  +0.92      237  |   +1.21  607 |   -0.29 1884 |   +1.33 1334 |  George Washington
1000  Mya Pauldo                =  +0.92      208  |   -0.86 2320 |   +1.78  253 |  +16.57  460 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Hayven Smith              =  +0.91      191  |   +1.25  585 |   -0.34 1941 |   +3.14 1193 |  Western Ky.
1002  Kiera Pemberton           =  +0.91      244  |   +0.76  884 |   +0.15 1385 |   +5.73  993 |  San Diego
1003  Nadia Moore               =  +0.91      278  |   +1.31  560 |   -0.40 1990 |   +7.78  859 |  Duquesne
1004  Gabriela Escorial Ferrero =  +0.91      145  |   +0.17 1360 |   +0.74  807 |   +4.67 1077 |  Seattle U
1005  Kennedy Langham           =  +0.91      106  |   -0.43 1918 |   +1.34  429 |   +3.03 1200 |  Southern Miss.
1006  Stella Szabo              =  +0.90      169  |   +1.19  615 |   -0.29 1891 |   -5.31 1878 |  Pacific
1007  Shakira Gresham           =  +0.90      155  |   -0.20 1677 |   +1.10  555 |   -2.19 1632 |  Longwood
1008  Lilli Onnela              =  +0.90      200  |   -0.04 1540 |   +0.94  652 |   +0.90 1371 |  Davidson
1009  Mackenzie Pettinelli      =  +0.90      194  |   +0.74  900 |   +0.16 1371 |   +5.40 1016 |  St. Bonaventure
1010  Sofia Munoz               =  +0.90      140  |   +1.10  664 |   -0.21 1804 |  +11.11  669 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Joanie Quinn              =  +0.88      237  |   +0.34 1192 |   +0.54 1005 |   -5.20 1873 |  La Salle
1012  Jenna Lawrence            =  +0.88       89  |   +0.89  785 |   -0.00 1558 |  +18.40  403 |  Clemson
1013  Gabby Casey               =  +0.87      271  |   +0.88  790 |   -0.00 1557 |   -3.43 1730 |  Saint Joseph's
1014  Allie Ziebell             =  +0.87      137  |   +1.13  646 |   -0.26 1851 |   +9.63  749 |  UConn
1015  Abby Tuttle               =  +0.87      217  |   +0.92  759 |   -0.05 1610 |   -9.27 2176 |  UNI
1016  Emmy Stout                =  +0.87      175  |   -0.51 1995 |   +1.38  408 |   -0.61 1515 |  Liberty
1017  Kennedy Henry             =  +0.87      358  |   +1.87  325 |   -1.00 2527 |   -0.56 1512 |  Villanova
1018  Molly Ladwig              =  +0.87      136  |   +0.26 1271 |   +0.61  922 |   +6.71  924 |  Arizona
1019  Jelena Bulajic            =  +0.87      311  |   +1.11  661 |   -0.24 1832 |   +5.90  982 |  Purdue
1020  Tamya Smith               =  +0.87      196  |   +1.75  374 |   -0.89 2440 |   +1.22 1345 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Hilary Behrens            =  +0.86       95  |   +1.39  509 |   -0.53 2103 |   +3.37 1175 |  South Dakota St.
1022  Katie Diao                =  +0.86      117  |   +0.58 1025 |   +0.28 1249 |   +3.77 1147 |  Yale
1023  Courtney Smith            =  +0.86      156  |   +1.03  706 |   -0.17 1766 |   -5.18 1870 |  Morehead St.
1024  Daniele Paunksnyte        =  +0.85      341  |   +0.60 1005 |   +0.25 1278 |   +3.79 1144 |  Boston College
1025  Kate Wernli               =  +0.85      191  |   +0.84  828 |   +0.02 1527 |   -0.99 1545 |  New Mexico
1026  Piper Engelby             =  +0.85      266  |   -0.23 1712 |   +1.08  560 |   +5.93  981 |  NJIT
1027  Reganne Reardon           =  +0.85      215  |   +1.01  719 |   -0.16 1752 |   +2.71 1228 |  Army West Point
1028  Mauriana Hashemian-Orr    =  +0.85       90  |   +0.23 1302 |   +0.62  912 |  +14.04  552 |  UC Santa Barbara
1029  Kate Amelotte             =  +0.85      133  |   -0.64 2111 |   +1.49  356 |   +3.70 1155 |  Creighton
1030  Cerina Rolle              =  +0.85      293  |   +0.91  763 |   -0.06 1628 |   -1.11 1561 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Miriley Simon             =  +0.85      160  |   +0.85  818 |   -0.00 1554 |   +1.21 1347 |  North Dakota St.
1032  Justice Tramble           =  +0.84      184  |   +1.41  502 |   -0.56 2143 |   +4.87 1057 |  Northeastern
1033  Idara Udo                 =  +0.84      196  |   +0.05 1459 |   +0.80  759 |   +0.27 1439 |  UTSA
1034  Ellie McDermid            =  +0.84      314  |   +0.03 1476 |   +0.81  752 |   +0.14 1455 |  Bradley
1035  Gabby White               =  +0.84      198  |   +0.89  786 |   -0.05 1605 |   +8.40  821 |  North Carolina
1036  Jayden McBride            =  +0.84      123  |   +0.84  822 |   -0.01 1562 |   +7.20  897 |  App State
1037  Amirah Anderson           =  +0.83      278  |   +1.79  349 |   -0.95 2483 |  +21.05  329 |  Alabama
1038  Krista Lukasevica         =  +0.83      160  |   +0.24 1290 |   +0.59  943 |   +4.86 1058 |  UTEP
1039  Janessa Kelley            =  +0.83      136  |   -0.01 1516 |   +0.84  728 |   -9.19 2169 |  Alabama A&M
1040  Anna Gooden               =  +0.83      210  |   +0.23 1306 |   +0.60  937 |   +9.20  785 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Ivona Djikanovic          =  +0.82      226  |   +0.94  751 |   -0.11 1690 |   +4.05 1122 |  St. Bonaventure
1042  Naya Ojukwu               =  +0.82      133  |   +0.70  927 |   +0.13 1420 |  +16.14  475 |  California
1043  Kendall Perry             =  +0.82      119  |   -0.23 1710 |   +1.05  578 |  +12.12  625 |  Georgetown
1044  Maggie Taylor             =  +0.82      104  |   +0.37 1171 |   +0.45 1088 |   -3.08 1705 |  Drake
1045  Alannah Nerocker          =  +0.82      140  |   -1.05 2452 |   +1.87  219 |   -0.46 1500 |  Bethune-Cookman
1046  Addie Biel                =  +0.82      134  |   +0.84  824 |   -0.02 1575 |   +6.71  923 |  App State
1047  Kya Hurt                  =  +0.82      119  |   +1.12  656 |   -0.30 1905 |  +13.82  563 |  UCF
1048  Pien Steenbergen          =  +0.82      156  |   -0.03 1529 |   +0.84  726 |  +11.28  659 |  Texas A&M
1049  Amandine Amorich          =  +0.82      184  |   -0.26 1741 |   +1.07  563 |   +4.69 1075 |  Loyola Maryland
1050  Sofia Alonso              =  +0.82      284  |   +2.01  282 |   -1.19 2650 |   +7.71  867 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Makena Christian          =  +0.81      101  |   +0.17 1354 |   +0.64  892 |  +19.35  374 |  Minnesota
1052  Regan Williams            =  +0.81      144  |   +0.63  992 |   +0.18 1352 |   +8.14  830 |  Kansas
1053  Stella Sakalas            =  +0.81       88  |   +1.37  529 |   -0.56 2138 |  +19.13  382 |  BYU
1054  Morgan Trigueiro          =  +0.81      139  |   +0.75  895 |   +0.06 1493 |   +4.11 1116 |  Southern Utah
1055  Jovi Lefotu               =  +0.80      208  |   -0.63 2101 |   +1.43  384 |   -3.47 1738 |  Hawaii
1056  Natalie Fox               =  +0.80      188  |   -0.69 2161 |   +1.49  357 |   +4.85 1059 |  William & Mary
1057  Taylah Murtagh            =  +0.80      200  |   +0.16 1363 |   +0.64  897 |   -2.06 1623 |  Manhattan
1058  Kyra Anderson             =  +0.80      193  |   +0.78  873 |   +0.02 1521 |  +19.32  375 |  Texas St.
1059  Brooke Winchester         =  +0.80      145  |   +0.42 1138 |   +0.37 1155 |   +1.36 1333 |  North Florida
1060  Madison Howard            =  +0.80      185  |   +1.09  671 |   -0.29 1886 |   +9.09  789 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Danae Powell              =  +0.79      207  |   -1.58 2804 |   +2.38   92 |   +8.60  813 |  LMU (CA)
1062  Tyonna Bailey             =  +0.79      333  |   +0.58 1027 |   +0.22 1320 |   +6.48  939 |  Saint Louis
1063  Chloe Dix                 =  +0.79      138  |   +0.84  826 |   -0.05 1601 |   +4.42 1091 |  Columbia
1064  Layla Hays                =  +0.79       81  |   -0.09 1579 |   +0.87  698 |  +21.84  305 |  Iowa
1065  CJ Latta                  =  +0.79      173  |   +0.96  741 |   -0.18 1767 |   +3.47 1166 |  Boise St.
1066  Juliana Rodger            =  +0.78      166  |   +1.84  337 |   -1.06 2573 |   -1.93 1613 |  Morehead St.
1067  Lizzy Gruber              =  +0.78      247  |   +1.30  565 |   -0.52 2090 |   +0.32 1430 |  Maine
1068  Allie Daniels             =  +0.78      196  |   +1.38  522 |   -0.60 2165 |   -8.79 2137 |  Wright St.
1069  Grace McDonough           =  +0.77      233  |   +0.61 1003 |   +0.17 1366 |   +7.46  879 |  James Madison
1070  Reagan Wilson             =  +0.77      150  |   +0.65  965 |   +0.12 1431 |   +2.59 1237 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Brianne Bailey            =  +0.77      100  |   +0.39 1157 |   +0.38 1151 |   -0.67 1522 |  Montana St.
1072  Yakiya Milton             =  +0.77       89  |   +0.44 1131 |   +0.33 1207 |  +18.03  416 |  Clemson
1073  Macy Spencer              =  +0.77      359  |   -0.40 1890 |   +1.17  511 |   +6.69  926 |  VCU
1074  Amourie Porter            =  +0.77      268  |   +0.63  989 |   +0.13 1408 |   +8.03  839 |  South Fla.
1075  Nastja Claessens          =  +0.77      394  |   -0.38 1860 |   +1.14  530 |  +10.30  707 |  Kansas St.
1076  Ally Hollifield           =  +0.76      239  |   -0.21 1688 |   +0.97  632 |   +9.24  783 |  Western Caro.
1077  Sarah Owona               =  +0.76      224  |   +0.59 1019 |   +0.17 1363 |   +8.90  797 |  Chattanooga
1078  Kameryn Dorsey            =  +0.76      232  |   +0.00 1504 |   +0.76  796 |   +1.91 1299 |  Binghamton
1079  Mia Kalich                =  +0.76      209  |   +0.33 1203 |   +0.42 1109 |   +3.71 1154 |  Youngstown St.
1080  Marisa Frost              =  +0.76      215  |   +1.58  434 |   -0.82 2379 |   -0.48 1503 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Belle Ratliff             =  +0.76      171  |   +0.38 1160 |   +0.37 1157 |   -0.23 1477 |  North Florida
1082  Tatum Woodson             =  +0.75      173  |   -0.01 1515 |   +0.76  788 |   -6.17 1947 |  Belmont
1083  Jayci Rath                =  +0.75      128  |   -0.30 1778 |   +1.06  574 |   +6.41  945 |  St. Thomas (MN)
1084  Neleigh Gessert           =  +0.75      206  |   +0.60 1008 |   +0.15 1382 |   +1.54 1319 |  Creighton
1085  JaNyla Bush               =  +0.75      192  |   -0.99 2410 |   +1.74  271 |   +5.68  996 |  Missouri St.
1086  Ashna Tambe               =  +0.75       82  |   +0.34 1198 |   +0.41 1122 |   +8.21  828 |  Penn
1087  Savanna Creal             =  +0.75      212  |   +0.64  973 |   +0.10 1447 |   +1.91 1298 |  Vermont
1088  NYA.ROBERTSON             =  +0.75      117  |   +0.83  829 |   -0.09 1659 |  +16.18  471 |  Tennessee
1089  Mackenzie Wright-Rawls    =  +0.75      214  |   -0.32 1797 |   +1.06  570 |   +6.67  927 |  NJIT
1090  Mariyah Noel              =  +0.74      151  |   -0.66 2141 |   +1.41  390 |   +5.04 1044 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Arianna Jackson           =  +0.74      277  |   -0.03 1533 |   +0.77  774 |  +15.29  500 |  Iowa St.
1092  Natalia Martinez          =  +0.74      320  |   +0.03 1472 |   +0.70  839 |   +1.14 1354 |  San Diego St.
1093  Jessica Ajayi             =  +0.74      135  |   +0.71  914 |   +0.02 1516 |   +8.00  844 |  San Diego
1094  Salma Khedr               =  +0.74      221  |   -0.46 1946 |   +1.20  493 |   +7.25  895 |  UIC
1095  Shadasia Brackens         =  +0.74      234  |   +0.73  904 |   +0.01 1542 |   -1.49 1586 |  Old Dominion
1096  Lia Anderson              =  +0.73      131  |   +0.31 1226 |   +0.42 1111 |   +6.41  946 |  Ga. Southern
1097  Kayla Jones               =  +0.73      239  |   +0.44 1134 |   +0.30 1235 |   +8.61  812 |  LMU (CA)
1098  Brittany Harshaw          =  +0.73      275  |   +0.35 1191 |   +0.39 1144 |   +9.47  761 |  Kansas
1099  Payton Muma               =  +0.73      165  |   +1.35  546 |   -0.62 2187 |   -6.31 1956 |  Wyoming
1100  Angeliki Ziaka            =  +0.73      268  |   -0.39 1873 |   +1.12  541 |   +1.51 1323 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Emmah McAmis              =  +0.73      254  |   +1.13  650 |   -0.40 1986 |   +3.29 1179 |  ETSU
1102  J'Adore Young             =  +0.72      284  |   +1.13  651 |   -0.40 1999 |   -3.87 1770 |  Providence
1103  Peris Smith               =  +0.72      140  |   +0.06 1444 |   +0.66  881 |   -3.46 1737 |  Campbell
1104  Kaemyn Bekemeier          =  +0.72      293  |   -0.70 2181 |   +1.42  385 |   +4.83 1062 |  Missouri St.
1105  Kyndal Graham             =  +0.71      141  |   +0.36 1182 |   +0.35 1189 |   +6.42  943 |  North Texas
1106  Emma Briggs               =  +0.71      263  |   -0.13 1621 |   +0.84  725 |   +7.37  885 |  Furman
1107  TeSani Green              =  +0.71       85  |   +0.13 1392 |   +0.58  959 |   -0.67 1521 |  Lamar University
1108  Delaney White             =  +0.71      160  |   -0.40 1888 |   +1.10  550 |   +4.24 1105 |  UC Irvine
1109  Caitlyn Martin            =  +0.70      110  |   -0.32 1807 |   +1.02  595 |   +7.91  850 |  Fordham
1110  Claire Fraser             =  +0.70      278  |   +0.81  845 |   -0.12 1694 |   +0.75 1385 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Anyla Herbert             =  +0.69      261  |   +0.82  842 |   -0.12 1702 |   -0.07 1465 |  Iona
1112  Reese Zemitis             =  +0.69      290  |   +0.90  775 |   -0.21 1808 |   +1.00 1366 |  Bucknell
1113  Jordan Barnes             =  +0.69       96  |   +0.86  810 |   -0.17 1760 |   +5.53 1006 |  Rider
1114  McKayla Hosley            =  +0.69      165  |   +0.66  962 |   +0.03 1511 |   -2.61 1666 |  Longwood
1115  Janae Kent                =  +0.69      285  |   +0.02 1485 |   +0.67  873 |  +10.59  697 |  Texas A&M
1116  Tatum West                =  +0.68      201  |   +0.29 1246 |   +0.39 1138 |   -2.19 1633 |  Northern Colo.
1117  Olivia Olson              =  +0.68      267  |   +0.33 1211 |   +0.36 1181 |   +1.68 1311 |  Marshall
1118  Kimora Hughes             =  +0.68      157  |   -1.22 2564 |   +1.90  208 |   -2.40 1652 |  Troy
1119  Sanaa Tripp               =  +0.68      131  |   -0.15 1629 |   +0.83  740 |  +13.88  560 |  St. John's (NY)
1120  Lynn Peters               =  +0.68       90  |   +0.67  951 |   +0.01 1539 |   +2.70 1229 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Aniyah Ruddock            =  +0.67      170  |   +0.54 1057 |   +0.14 1399 |   +2.20 1271 |  Arkansas St.
1122  Destinee Hooks            =  +0.66      287  |   +0.09 1420 |   +0.58  971 |  +10.91  680 |  Texas Tech
1123  Saniya Jackson            =  +0.66      182  |   +1.36  537 |   -0.70 2268 |   -7.60 2050 |  Troy
1124  Marta Moscarella          =  +0.66      142  |   +0.81  844 |   -0.15 1741 |   +8.41  820 |  Xavier
1125  Izzy Sullivan             =  +0.66      121  |   +0.56 1043 |   +0.10 1449 |   -4.91 1853 |  Nevada
1126  Macey Fegan               =  +0.66      272  |   +1.05  698 |   -0.39 1982 |   -8.56 2121 |  Akron
1127  Meghan Schultz            =  +0.66      158  |   -0.21 1689 |   +0.87  699 |   +3.90 1134 |  Green Bay
1128  Julia Corsentino          =  +0.66      186  |   +1.02  716 |   -0.36 1956 |   -1.05 1557 |  Marist
1129  Shay Ijiwoye              =  +0.65      379  |   +0.85  819 |   -0.19 1780 |   -3.27 1714 |  Stanford
1130  Jada Williams             =  +0.65      144  |   +1.63  419 |   -0.98 2512 |   -0.79 1533 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Aryelle Stevens           =  +0.65      165  |   +0.93  754 |   -0.28 1871 |  -11.09 2278 |  Georgia St.
1132  Tahys Da Silva            =  +0.65      238  |   -0.38 1865 |   +1.03  590 |  +10.44  701 |  Texas Tech
1133  Ashley Redd               =  +0.65      195  |   -0.41 1903 |   +1.06  571 |   +1.54 1318 |  Binghamton
1134  Rebecca Osei-Owusu        =  +0.65      253  |   +0.60 1013 |   +0.06 1494 |   -8.45 2113 |  FDU
1135  Camryn O'Neil             =  +0.65      162  |   +0.19 1338 |   +0.46 1073 |   -6.56 1972 |  Jackson St.
1136  Ella Wigal                =  +0.65      136  |   -1.08 2473 |   +1.73  275 |   +0.35 1427 |  Winthrop
1137  Millie Pearson            =  +0.65      121  |   +0.64  982 |   +0.01 1538 |   -6.97 2009 |  Morehead St.
1138  Isla Juffermans           =  +0.65      168  |   +0.27 1266 |   +0.38 1152 |   -1.83 1605 |  Col. of Charleston
1139  Kamryn Doty               =  +0.65      220  |   -0.53 2015 |   +1.18  506 |   +0.32 1432 |  Elon
1140  Autumn McCall             =  +0.65      128  |   -0.01 1509 |   +0.65  883 |   +3.86 1138 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Amaya Williams            =  +0.64      119  |   +0.23 1307 |   +0.42 1116 |  +20.69  340 |  Arizona St.
1142  Gia Vukona                =  +0.64      107  |   -0.19 1669 |   +0.83  737 |   +3.45 1169 |  Idaho St.
1143  Kassidy Thompson          =  +0.64      171  |   +0.02 1481 |   +0.62  919 |   +7.73  865 |  New Hampshire
1144  Shorna Preston            =  +0.64      112  |   -1.13 2514 |   +1.77  258 |   +5.79  992 |  FIU
1145  Averi Aaron               =  +0.63      234  |   +0.68  941 |   -0.05 1604 |   +5.98  977 |  Purdue
1146  Milana Nenadic            =  +0.63      107  |   +1.28  572 |   -0.65 2229 |   +0.72 1391 |  Seattle U
1147  Antonicia Moultrie        =  +0.63      143  |   -0.22 1700 |   +0.85  719 |   -0.46 1501 |  Ohio
1148  Aubree Hupp               =  +0.63      216  |   -0.19 1675 |   +0.82  745 |   -1.41 1580 |  Canisius
1149  Delilah Soltys            =  +0.63      233  |   -0.39 1880 |   +1.02  603 |   +5.87  984 |  James Madison
1150  Kimmie Hicks              =  +0.63      131  |   +0.57 1031 |   +0.05 1495 |  +11.34  653 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Aicha Bah                 =  +0.63      159  |   +0.23 1299 |   +0.39 1135 |   -3.01 1697 |  Washington St.
1152  Kennedy Harris            =  +0.63      212  |   +0.31 1233 |   +0.32 1215 |  +12.19  623 |  West Virginia
1153  Justice Zimmerman         =  +0.62      100  |   -0.56 2045 |   +1.18  505 |  +12.56  613 |  Western Caro.
1154  Ariella Henigan           =  +0.62      291  |   -0.53 2021 |   +1.16  518 |   -0.16 1472 |  Howard
1155  Karrington Asp            =  +0.62      200  |   +0.33 1209 |   +0.29 1242 |   -0.92 1541 |  North Dakota St.
1156  Jorey Buwalda             =  +0.62      151  |   +0.62  999 |   -0.00 1551 |   +2.40 1258 |  Green Bay
1157  Trinity Rowe              =  +0.62      236  |   +1.22  601 |   -0.60 2175 |   +2.54 1243 |  Western Ky.
1158  Dakota Nap                =  +0.62      151  |   -0.31 1788 |   +0.93  658 |   +6.22  962 |  Weber St.
1159  Sienna Dauer              =  +0.61      181  |   -0.38 1867 |   +0.99  618 |   +9.07  790 |  UNCW
1160  Taliah Cornish            =  +0.61       87  |   +0.37 1172 |   +0.24 1290 |   +3.16 1192 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Mahli Abdouch             =  +0.61      242  |   +1.12  652 |   -0.51 2089 |   -1.00 1546 |  South Dakota St.
1162  Morgan Hawkins            =  +0.61      148  |   +0.75  893 |   -0.14 1729 |  -17.13 2583 |  Northern Ariz.
1163  Jaidyn Gunter             =  +0.61      124  |   -0.16 1641 |   +0.77  776 |   +6.25  958 |  Cincinnati
1164  Mearah Whitehead          =  +0.61      271  |   +0.79  864 |   -0.18 1772 |   -3.55 1746 |  Wofford
1165  Mya Kone                  =  +0.60      299  |   -0.84 2299 |   +1.44  380 |   +2.45 1253 |  Middle Tenn.
1166  Nicole Ogun               =  +0.60      224  |   -0.13 1620 |   +0.73  818 |   -9.83 2204 |  Utah St.
1167  Aili Tanke                =  +0.60      256  |   +0.08 1431 |   +0.52 1018 |   -7.79 2063 |  Nevada
1168  Aolani Woldai             =  +0.60      201  |   -0.68 2157 |   +1.28  455 |   +5.54 1005 |  UTEP
1169  Amit Arieli               =  +0.59      169  |   +0.72  909 |   -0.13 1710 |   -4.94 1856 |  Campbell
1170  PATIENCE JOHN             =  +0.59      113  |   +0.38 1164 |   +0.21 1323 |  -11.19 2284 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Addisen Mastriano         =  +0.58       92  |   +0.09 1414 |   +0.49 1053 |   -3.31 1717 |  Detroit Mercy
1172  Xai Whitfield             =  +0.58      206  |   -0.05 1545 |   +0.63  910 |   +2.44 1254 |  Middle Tenn.
1173  Maya Aguilar              =  +0.58      121  |   +0.33 1204 |   +0.25 1282 |   -1.65 1597 |  Mercyhurst
1174  Madisyn Jordan            =  +0.58      113  |   -0.08 1573 |   +0.66  879 |   +9.15  787 |  Wake Forest
1175  Sophia Mindermann         =  +0.58      195  |   -0.11 1597 |   +0.69  858 |   -5.75 1918 |  Pacific
1176  Alex Couch                =  +0.58       81  |   +0.84  827 |   -0.26 1852 |   -0.96 1544 |  Drake
1177  Laia Crespin Pastor       =  +0.58      295  |   +0.78  868 |   -0.21 1805 |   +5.71  994 |  VCU
1178  Eleonora Villa            =  +0.58      301  |   -0.06 1552 |   +0.63  902 |   -4.43 1813 |  Washington St.
1179  Jocelyne Grier            =  +0.57      380  |   +0.24 1288 |   +0.34 1206 |   +3.19 1189 |  Boston College
1180  Angelina Hodgens          =  +0.57       95  |   -0.25 1730 |   +0.82  746 |   -8.37 2105 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Whitney Hart              =  +0.57      165  |   +0.85  815 |   -0.28 1870 |   +8.81  801 |  Southern Miss.
1182  Avery Sussex              =  +0.57      290  |   +0.69  931 |   -0.12 1700 |   +1.10 1357 |  UC Davis
1183  Kamille Brown             =  +0.57      200  |   +1.49  470 |   -0.92 2469 |   +1.79 1306 |  Western Ky.
1184  Aiyanna Perkins           =  +0.57      254  |   -0.41 1900 |   +0.98  631 |   -0.71 1526 |  Massachusetts
1185  Shamira Morton            =  +0.57      155  |   +1.55  443 |   -0.99 2518 |   -1.11 1559 |  Seton Hall
1186  Reagan Hurst              =  +0.56      187  |   +1.22  600 |   -0.65 2236 |   +1.33 1335 |  Massachusetts
1187  Zoe Shaw                  =  +0.56       85  |   +0.24 1285 |   +0.32 1214 |  +16.40  467 |  UC Santa Barbara
1188  Sharnecce Currie-Jelks    =  +0.56      281  |   +1.09  673 |   -0.52 2094 |   +6.70  925 |  Murray St.
1189  Chelsea Bishop            =  +0.56      148  |   +0.64  975 |   -0.08 1642 |   +1.18 1349 |  UT Arlington
1190  Jordin Richardson         =  +0.56      130  |   -0.45 1938 |   +1.01  606 |   -2.27 1639 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Mason Quinn               =  +0.56      229  |   +1.42  497 |   -0.86 2410 |   +4.19 1111 |  Boise St.
1192  Naylee Cortes             =  +0.56      140  |   -0.09 1576 |   +0.65  889 |   +9.73  741 |  UNCW
1193  Alicia Mitchell           =  +0.56       95  |   +0.32 1220 |   +0.24 1288 |   +7.24  896 |  Columbia
1194  Krystal Arnason           =  +0.56      217  |   -0.07 1566 |   +0.63  903 |   +2.91 1208 |  Idaho St.
1195  Tanyuel Welch             =  +0.56      232  |   +1.23  596 |   -0.67 2250 |   +8.62  810 |  Missouri
1196  Emma Hart                 =  +0.55      153  |   -0.22 1698 |   +0.77  773 |  -14.17 2447 |  Denver
1197  Caroline Dotsey           =  +0.55      244  |   +0.88  787 |   -0.33 1935 |   -0.94 1543 |  Massachusetts
1198  Soma Okolo                =  +0.55      100  |   +0.18 1347 |   +0.37 1162 |  +23.05  277 |  Miami (FL)
1199  Sadie Sin                 =  +0.55      212  |   +1.02  715 |   -0.47 2057 |   +4.17 1112 |  UC San Diego
1200  Mahogany Chandler-Roberts =  +0.55      432  |   +1.35  547 |   -0.80 2357 |   +8.03  840 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Evelyn Shane              =  +0.55      187  |   +0.68  942 |   -0.13 1713 |   +6.79  920 |  Saint Louis
1202  Kirston Verhulst          =  +0.54      273  |   +0.18 1350 |   +0.37 1165 |   +1.67 1312 |  Middle Tenn.
1203  Kloe Froebe               =  +0.54      259  |   +0.78  869 |   -0.24 1828 |  +11.98  632 |  Colorado St.
1204  Erica Moon                =  +0.54      262  |   +0.12 1395 |   +0.42 1112 |   +3.91 1133 |  Georgia Tech
1205  Ada Toribio               =  +0.54      349  |   +0.48 1095 |   +0.06 1492 |   +7.43  880 |  VCU
1206  E'Zaria Adams             =  +0.54      162  |   +1.75  376 |   -1.21 2665 |   +1.17 1351 |  IU Indy
1207  Kaitlyn Duhon             =  +0.54      245  |   +0.64  978 |   -0.10 1678 |   +7.40  882 |  Auburn
1208  Brecken Snotherly         =  +0.54      358  |   +0.12 1399 |   +0.42 1113 |   +7.73  864 |  High Point
1209  Greta Ramon               =  +0.54      122  |   -0.09 1586 |   +0.63  907 |   -4.22 1798 |  North Ala.
1210  Rose Simpson              =  +0.54      185  |   +0.73  902 |   -0.19 1782 |   +0.19 1446 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Keiara Gregory            =  +0.54      112  |   -0.65 2125 |   +1.18  499 |   +3.79 1145 |  Bethune-Cookman
1212  Ande'a Cherisier          =  +0.54       92  |   +0.28 1261 |   +0.26 1268 |  +21.52  315 |  Pittsburgh
1213  Sophie Hawkinson          =  +0.54      179  |   +0.70  924 |   -0.17 1756 |   -1.33 1576 |  North Dakota St.
1214  Olivia O'Meally           =  +0.53      103  |   -0.44 1928 |   +0.97  635 |   +6.50  936 |  NJIT
1215  Chaney Spencer            =  +0.53      167  |   +0.05 1457 |   +0.48 1064 |  +16.41  466 |  Texas A&M
1216  Kira Reynolds             =  +0.53      145  |   -0.40 1891 |   +0.93  659 |  +12.05  627 |  Colorado
1217  Elisha Dykstra            =  +0.52      105  |   -0.34 1824 |   +0.87  705 |   -3.81 1768 |  Lindenwood
1218  Hailee Swain              =  +0.52      395  |   +0.38 1162 |   +0.14 1393 |   -3.60 1750 |  Stanford
1219  Athena Tomlinson          =  +0.52      371  |   -0.24 1720 |   +0.76  791 |   +3.35 1177 |  Boston College
1220  Jyah LoVett               =  +0.52      253  |   +0.07 1439 |   +0.45 1086 |   +0.05 1460 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Taja Bennett              =  +0.52       86  |   +0.23 1303 |   +0.29 1243 |   +3.16 1191 |  SFA
1222  Lea Bartelme              =  +0.51      191  |   +0.10 1409 |   +0.41 1121 |  +10.61  695 |  Maryland
1223  Talia Maxwell             =  +0.51      180  |   +1.70  389 |   -1.19 2646 |   -0.69 1524 |  Cal St. Fullerton
1224  Anna Foley                =  +0.51      170  |   +0.27 1262 |   +0.24 1295 |   +0.74 1389 |  Villanova
1225  Komari Booker             =  +0.51       90  |   +0.71  913 |   -0.20 1788 |   +4.29 1101 |  NIU
1226  Samara Morrow             =  +0.51      145  |   +1.47  480 |   -0.96 2491 |  +10.82  685 |  Abilene Christian
1227  Amya Moody                =  +0.51       99  |   +0.29 1247 |   +0.22 1315 |   -1.65 1596 |  CSUN
1228  Aurora Almón              =  +0.51       96  |   -0.33 1810 |   +0.84  731 |   +9.87  730 |  Florida
1229  Maggie Cavanaugh          =  +0.51      294  |   -0.08 1567 |   +0.58  958 |   +5.47 1008 |  New Hampshire
1230  Cyriah Griffin            =  +0.51      216  |   -0.54 2035 |   +1.05  576 |   +6.95  914 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Carletta Bennett          =  +0.50      287  |   +0.22 1309 |   +0.28 1252 |   +0.67 1397 |  Binghamton
1232  Ari Woodard               =  +0.50      232  |   +1.19  618 |   -0.69 2260 |   -0.28 1484 |  Seton Hall
1233  Julia Leach               =  +0.50      192  |   -0.73 2211 |   +1.23  471 |   +2.47 1250 |  Air Force
1234  Miyah Brown               =  +0.50      261  |   +0.32 1214 |   +0.18 1359 |   +6.89  916 |  UIC
1235  Izzy Adams                =  +0.49      190  |   -0.34 1826 |   +0.83  733 |   +7.14  899 |  Bryant
1236  Alli Zajac                =  +0.49      116  |   +1.10  666 |   -0.61 2181 |  -10.40 2238 |  Eastern Mich.
1237  Chloe Oliver              =  +0.49      262  |   +0.72  912 |   -0.23 1819 |   +2.86 1212 |  Cleveland St.
1238  Khloe Ford                =  +0.49      249  |   +1.29  567 |   -0.81 2365 |   +7.39  883 |  Missouri
1239  Caitie Gingras            =  +0.49       93  |   +1.23  595 |   -0.74 2310 |   -1.76 1602 |  Eastern Wash.
1240  Cambree Blackham          =  +0.49      229  |   -0.91 2352 |   +1.40  394 |   -1.55 1591 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Ariana Meriedy            =  +0.49      121  |   +0.40 1153 |   +0.08 1465 |   +4.30 1099 |  Temple
1242  Kayleigh Heckel           =  +0.49       84  |   -0.28 1757 |   +0.77  778 |   +2.50 1245 |  UConn
1243  Angela Carroll            =  +0.48      179  |   +0.46 1116 |   +0.02 1523 |   +1.01 1365 |  Arkansas St.
1244  Destiny Thomas            =  +0.48      217  |   +0.57 1035 |   -0.09 1652 |   +1.47 1329 |  Memphis
1245  Danni Scully              =  +0.48      103  |   +0.97  734 |   -0.49 2069 |   +3.06 1197 |  Ohio
1246  Hannah Linthacum          =  +0.48      195  |   +0.49 1081 |   -0.02 1570 |   +5.37 1020 |  Missouri St.
1247  Carmaya Bowman            =  +0.48      117  |   -0.21 1686 |   +0.69  853 |   -1.03 1551 |  Mercyhurst
1248  Ivy Brown                 =  +0.47      191  |   -0.29 1765 |   +0.76  785 |   +9.44  764 |  Fresno St.
1249  Marta Fernandez           =  +0.47      191  |   +0.30 1234 |   +0.17 1365 |   +2.95 1206 |  Cincinnati
1250  Mable Doumbia             =  +0.47      150  |   -0.11 1601 |   +0.58  965 |   +1.51 1322 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Cora Horvath              =  +0.47      208  |   +0.75  889 |   -0.28 1876 |   -2.31 1641 |  East Texas A&M
1252  Grace Galbavy             =  +0.47      222  |   -1.33 2640 |   +1.80  242 |   +6.47  940 |  Wake Forest
1253  Jala Wilson               =  +0.47      179  |   -0.64 2113 |   +1.11  548 |   +5.14 1035 |  Mercer
1254  Ericka Huggins            =  +0.47      107  |   +1.02  714 |   -0.55 2124 |   -0.75 1530 |  Northern Colo.
1255  Opal Bird                 =  +0.47      282  |   -0.21 1685 |   +0.68  864 |   +6.13  967 |  Wake Forest
1256  Mary-Kate Tshibuabua      =  +0.47      261  |   +0.74  898 |   -0.27 1863 |   +4.13 1114 |  George Mason
1257  Ashleigh Connor           =  +0.47      256  |   +0.47 1105 |   -0.00 1555 |  +14.14  548 |  Iowa St.
1258  Grace Sundback            =  +0.47      139  |   -0.32 1795 |   +0.78  766 |   +0.37 1425 |  Siena
1259  Megan Hollingsworth       =  +0.47      282  |   -0.54 2029 |   +1.01  609 |   +2.77 1220 |  Boston College
1260  J'Niya Weaver             =  +0.46      145  |   +1.15  632 |   -0.69 2261 |   -0.54 1509 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Taia McMechan             =  +0.46      153  |   +0.83  834 |   -0.37 1963 |   -1.81 1603 |  Sacred Heart
1262  Kyra Bruyndoncx           =  +0.46      239  |   +0.35 1189 |   +0.11 1434 |   +0.89 1372 |  Davidson
1263  Neenah George             =  +0.46      207  |   +1.04  704 |   -0.57 2151 |   -4.77 1846 |  Northern Colo.
1264  Quinn Vice                =  +0.46      230  |   +0.73  903 |   -0.27 1859 |   -5.47 1894 |  Drake
1265  Anna Stromberg            =  +0.46      110  |   +0.55 1047 |   -0.09 1665 |   -1.81 1604 |  NIU
1266  Kaitlin Cassidy           =  +0.46      158  |   +0.95  747 |   -0.49 2066 |   -1.02 1549 |  SIUE
1267  Jordyn DeVaughn           =  +0.46      301  |   +0.54 1051 |   -0.08 1649 |   +2.81 1217 |  Air Force
1268  Claire Sheppard           =  +0.46      157  |   -0.05 1547 |   +0.51 1030 |   -0.72 1528 |  South Dakota St.
1269  Vera Söderblom            =  +0.46      147  |   -0.10 1594 |   +0.56  988 |   +1.46 1330 |  USC Upstate
1270  Theresa Biladi            =  +0.45      251  |   +0.49 1089 |   -0.04 1592 |   -7.77 2061 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Abbey Vallance            =  +0.45      142  |   -1.51 2753 |   +1.96  185 |   +2.65 1234 |  St. Thomas (MN)
1272  Nila Giraud               =  +0.45      117  |   -0.32 1801 |   +0.78  771 |   +2.79 1219 |  Siena
1273  Alexis Leyva              =  +0.45      303  |   -0.29 1764 |   +0.74  811 |   -2.92 1690 |  Wichita St.
1274  Jeriyah Baines            =  +0.45       88  |   +0.50 1079 |   -0.05 1602 |   -4.54 1821 |  East Texas A&M
1275  Saniya Jones              =  +0.45       85  |   +0.31 1225 |   +0.13 1406 |   +1.45 1331 |  Howard
1276  Bella Pucci               =  +0.45      390  |   -0.07 1564 |   +0.51 1024 |   -0.38 1492 |  Binghamton
1277  Vienna Murray             =  +0.45       85  |   +0.86  806 |   -0.42 2010 |  +22.51  292 |  Oklahoma
1278  Stella Mavuanga           =  +0.45      148  |   +0.24 1286 |   +0.21 1334 |   +5.98  978 |  Xavier
1279  Veronaye Charlton         =  +0.45      145  |   -0.40 1892 |   +0.85  722 |   +5.29 1025 |  Austin Peay
1280  Jayla Hearp               =  +0.44      228  |   +0.79  860 |   -0.35 1950 |   -3.21 1712 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Zoe Stewart               =  +0.44      352  |   +0.05 1456 |   +0.39 1137 |   +0.14 1454 |  Howard
1282  Mia Broom                 =  +0.44      319  |   +0.22 1315 |   +0.23 1305 |   +4.01 1125 |  Columbia
1283  Diamond Watters           =  +0.44      134  |   +0.78  872 |   -0.34 1940 |   -0.66 1519 |  Towson
1284  Elizabeth Gentry          =  +0.44      211  |   -1.52 2765 |   +1.96  183 |   +0.28 1437 |  Utah Valley
1285  Tristan Rickenbacker      =  +0.44      143  |   +0.45 1123 |   -0.00 1556 |   -3.38 1722 |  East Carolina
1286  Nia Scott                 =  +0.44      207  |   -0.59 2072 |   +1.03  589 |   +6.97  913 |  Bryant
1287  Maria Burliga             =  +0.44      208  |   -0.68 2155 |   +1.11  542 |   +8.76  805 |  San Francisco
1288  Brianna Byars             =  +0.43      361  |   +1.17  625 |   -0.74 2305 |   +3.88 1135 |  Georgetown
1289  Trinity Moore             =  +0.43      232  |   +0.07 1437 |   +0.36 1171 |   +5.03 1045 |  James Madison
1290  Ines Zounia               =  +0.43      123  |   +0.74  897 |   -0.31 1914 |   +3.25 1184 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Ariadna Termis            =  +0.42      264  |   +0.16 1368 |   +0.27 1260 |   +2.41 1256 |  Georgia Tech
1292  Zeryhia Aokuso            =  +0.42      217  |   +0.87  799 |   -0.45 2038 |   +2.56 1239 |  Gonzaga
1293  Kyndall Hunter            =  +0.42      304  |   +0.84  823 |   -0.42 2015 |   +5.40 1017 |  Purdue
1294  Akeelah Lafleur           =  +0.41       92  |   -0.31 1790 |   +0.72  823 |   +0.74 1387 |  Towson
1295  Kayl Petersen             =  +0.41      263  |   +0.81  852 |   -0.40 1987 |   +0.92 1370 |  Marquette
1296  Anna Kunzwiler            =  +0.41      202  |   -0.09 1581 |   +0.50 1036 |   +0.67 1396 |  Bucknell
1297  Breauna Ware              =  +0.41      273  |   -0.11 1602 |   +0.52 1017 |   +6.03  974 |  Wake Forest
1298  Celeste Harper            =  +0.41      185  |   +0.10 1412 |   +0.31 1222 |   -1.48 1585 |  Manhattan
1299  Asha Nightingale          =  +0.41      124  |   +0.05 1461 |   +0.36 1169 |   +5.31 1024 |  Davidson
1300  Caroline Mullins          =  +0.41      170  |   +0.98  733 |   -0.57 2149 |   +0.94 1368 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Gracyn Lovette            =  +0.41      343  |   +0.30 1237 |   +0.11 1439 |   -4.63 1830 |  Lehigh
1302  Khadee Hession            =  +0.41      185  |   +0.36 1180 |   +0.04 1503 |  +14.18  546 |  Tulane
1303  Addy Horsley              =  +0.41       88  |   -0.37 1859 |   +0.78  767 |   -1.03 1554 |  Utah St.
1304  Dayana Mendes             =  +0.41      149  |   +0.66  958 |   -0.26 1849 |  +20.70  339 |  Miami (FL)
1305  Cate Carlson              =  +0.40      216  |   +0.02 1486 |   +0.38 1145 |   -1.29 1573 |  Radford
1306  Solenne Olenga            =  +0.40      187  |   +0.53 1063 |   -0.13 1706 |   -6.02 1934 |  Lamar University
1307  Meredith Tippner          =  +0.40      337  |   -0.18 1658 |   +0.57  973 |   +7.02  909 |  High Point
1308  Cherie Spencer            =  +0.39      224  |   +0.12 1400 |   +0.28 1253 |   +5.81  990 |  North Texas
1309  Lauren Bailey             =  +0.39      101  |   -0.82 2284 |   +1.21  482 |  +10.41  704 |  Furman
1310  Kyra Perkins              =  +0.39      162  |   +0.50 1076 |   -0.11 1689 |   +4.93 1053 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Diann Jackson             =  +0.39      172  |   +0.63  986 |   -0.24 1833 |   -5.18 1869 |  Buffalo
1312  Sydney White              =  +0.39      204  |   -0.16 1639 |   +0.55 1000 |   +3.99 1126 |  Weber St.
1313  Kaylah Thornton           =  +0.39      205  |   -0.10 1588 |   +0.48 1059 |   -9.68 2196 |  Akron
1314  Emma Blair                =  +0.39      159  |   -0.24 1724 |   +0.63  906 |   +0.87 1376 |  USC Upstate
1315  Carla Viegas              =  +0.39      289  |   +0.69  937 |   -0.30 1906 |   +5.27 1029 |  Duquesne
1316  Believe Tshibangu         =  +0.39      157  |   +0.20 1328 |   +0.19 1349 |  -10.12 2221 |  Eastern Mich.
1317  Luisa Vydrova             =  +0.39      231  |   -0.77 2241 |   +1.16  517 |   +0.04 1462 |  Yale
1318  Lucia France              =  +0.39      153  |   +0.23 1297 |   +0.15 1383 |   +3.04 1198 |  ETSU
1319  Xiao Zhang                =  +0.38      149  |   +0.19 1336 |   +0.20 1342 |  +13.95  555 |  Iowa St.
1320  Anisa Akinola             =  +0.38      181  |   -1.41 2698 |   +1.79  246 |   -2.97 1695 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Markayla Holland          =  +0.38      274  |   -0.46 1942 |   +0.83  735 |   +2.25 1268 |  Ga. Southern
1322  JaKayla Thompson          =  +0.38      150  |   -1.22 2565 |   +1.59  318 |   -2.52 1658 |  Liberty
1323  Layla-J Cameron           =  +0.37       94  |   +0.15 1376 |   +0.23 1306 |   -4.09 1786 |  Central Ark.
1324  Reagan Bender             =  +0.37      112  |   +0.16 1364 |   +0.21 1328 |  +19.79  363 |  Louisville
1325  Jaidyn Harper             =  +0.37       87  |   -0.70 2180 |   +1.07  562 |   +4.24 1106 |  ETSU
1326  Bella Hasan               =  +0.37      128  |   +0.47 1107 |   -0.10 1672 |   -0.18 1474 |  Southern Utah
1327  Haven Joseph              =  +0.37      134  |   -0.57 2058 |   +0.94  650 |  -15.00 2498 |  Oral Roberts
1328  Lamiracle Lebon           =  +0.37      145  |   -0.15 1631 |   +0.51 1023 |   -5.00 1858 |  Pacific
1329  Grace Koepke              =  +0.37      136  |   -0.45 1936 |   +0.82  748 |   -4.37 1811 |  American
1330  Gina Nikola Pirjak        =  +0.37      194  |   -0.62 2098 |   +0.98  625 |  +14.37  538 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  AVERY.HURST               =  +0.37      231  |   +0.75  894 |   -0.39 1980 |   -9.89 2209 |  Kansas City
1332  Taryn Campbell            =  +0.36      226  |   +0.57 1036 |   -0.20 1793 |   -6.71 1984 |  Central Conn. St.
1333  Winner Bartholomew        =  +0.36      187  |   +0.76  888 |   -0.39 1985 |   +5.99  975 |  Georgetown
1334  Tamia Watkins             =  +0.35      251  |   +0.43 1136 |   -0.08 1641 |   -0.31 1487 |  Elon
1335  Chauncey Andersen         =  +0.35      160  |   -0.49 1978 |   +0.84  724 |   +8.87  800 |  UC Santa Barbara
1336  Alexandra Cummins         =  +0.35      190  |   +0.49 1091 |   -0.14 1726 |   +2.15 1279 |  UC San Diego
1337  Avery Mier                =  +0.35       99  |   -0.67 2151 |   +1.02  597 |   -1.87 1607 |  Central Ark.
1338  Jim'Miyah Branton         =  +0.35      162  |   -0.76 2234 |   +1.11  543 |   +6.55  934 |  Austin Peay
1339  Micah O'Dell              =  +0.35      263  |   -1.10 2488 |   +1.45  378 |   +3.26 1181 |  Mercer
1340  Morgan Maldonado          =  +0.35      207  |   +0.63  991 |   -0.28 1874 |   +4.29 1102 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Macie Taylor              =  +0.34      280  |   +0.66  959 |   -0.32 1922 |   +2.47 1249 |  Cleveland St.
1342  Madison Roman             =  +0.34      235  |   -0.04 1541 |   +0.38 1146 |   +2.88 1210 |  UAlbany
1343  Hilary Fuller             =  +0.34      118  |   -0.69 2166 |   +1.03  591 |  +11.02  672 |  Oregon
1344  Raina McGowens            =  +0.34      259  |   +0.20 1324 |   +0.14 1396 |   +5.69  995 |  Furman
1345  Madison Lepley            =  +0.34      131  |   -0.20 1683 |   +0.54 1002 |   -2.02 1620 |  Purdue Fort Wayne
1346  Anastasija Veljovic       =  +0.34      224  |   -1.05 2457 |   +1.39  399 |   -0.53 1507 |  Fordham
1347  Indiah Hutchinson         =  +0.34       89  |   +0.59 1017 |   -0.25 1845 |   -0.86 1536 |  Howard
1348  Brooke Suttle             =  +0.33      311  |   +0.54 1056 |   -0.21 1799 |   +4.50 1086 |  Penn
1349  Ilse de Vries             =  +0.33      155  |   +0.20 1326 |   +0.13 1419 |   -1.94 1615 |  Stanford
1350  Grace Foster              =  +0.33      208  |   +0.37 1176 |   -0.04 1596 |   +4.24 1108 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Haeli Tart                =  +0.32       94  |   -0.39 1881 |   +0.71  832 |   +3.72 1153 |  Southern Ill.
1352  Chinenye Odenigbo         =  +0.32      200  |   +0.22 1314 |   +0.11 1445 |   -0.09 1466 |  Massachusetts
1353  Claudia Clement Marsan    =  +0.32       86  |   +0.71  918 |   -0.39 1983 |   -0.06 1464 |  Marist
1354  Lorena Awou               =  +0.32      101  |   +0.37 1168 |   -0.05 1609 |  +22.99  278 |  Baylor
1355  Jasmynne Gibson           =  +0.32      221  |   +0.52 1069 |   -0.20 1791 |   +9.98  723 |  UCF
1356  Jazmyne Jackson           =  +0.31      241  |   +1.31  558 |   -1.00 2526 |   -0.26 1483 |  Louisiana
1357  Doyinsola Modesayor Lijir =  +0.31      203  |   +1.72  380 |   -1.41 2764 |   +6.99  912 |  DePaul
1358  Paige Kohler              =  +0.31      190  |   -0.64 2115 |   +0.95  645 |   +2.08 1284 |  Fairfield
1359  Madison Fitzgibbon        =  +0.31      259  |   +0.84  825 |   -0.53 2100 |   -1.55 1590 |  Milwaukee
1360  Madison Eddings           =  +0.31      117  |   +0.24 1294 |   +0.08 1473 |   -6.74 1990 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Keira Scott               =  +0.31      190  |   -0.36 1845 |   +0.67  870 |  +12.03  628 |  Syracuse
1362  Nilah Rivera              =  +0.31       90  |   +0.04 1465 |   +0.27 1258 |   -3.92 1774 |  Hampton
1363  Mackenzie Chatfield       =  +0.31      288  |   +0.56 1039 |   -0.25 1842 |   -4.44 1815 |  Washington St.
1364  Shirel Nahum              =  +0.31      199  |   +0.44 1126 |   -0.13 1715 |   +3.09 1194 |  UC Irvine
1365  Fanta Kone                =  +0.31      197  |   -0.48 1971 |   +0.79  762 |   -2.76 1678 |  Sam Houston
1366  Shakara McCline           =  +0.31      191  |   -0.38 1862 |   +0.69  855 |   +5.56 1003 |  Southern Ill.
1367  Grace Booth               =  +0.31      247  |   +0.34 1199 |   -0.03 1587 |   +0.86 1377 |  USC Upstate
1368  Angelina Pelayo           =  +0.30      126  |   -0.26 1744 |   +0.57  983 |   -4.03 1782 |  Wofford
1369  Elyn Bowers               =  +0.30      238  |   +0.92  760 |   -0.62 2203 |   +0.16 1449 |  Eastern Wash.
1370  Evelyn McKnight           =  +0.30      203  |   +0.63  993 |   -0.33 1930 |   +1.98 1291 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Esther Rodellar           =  +0.30      166  |   +0.18 1346 |   +0.12 1430 |   -3.72 1761 |  Sam Houston
1372  Laura Hauge               =  +0.29      142  |   -0.01 1518 |   +0.31 1229 |   +2.71 1227 |  St. Thomas (MN)
1373  Maja Rohkohl              =  +0.29      108  |   +0.01 1499 |   +0.28 1247 |   +7.43  881 |  Duquesne
1374  Silvia Gonzalez           =  +0.29      220  |   +1.07  682 |   -0.78 2341 |   +3.77 1146 |  Cleveland St.
1375  Adrianna Gonzalez         =  +0.29      292  |   +1.14  641 |   -0.85 2405 |   -0.38 1493 |  Iona
1376  Olivia Leung              =  +0.29      329  |   +0.42 1145 |   -0.13 1712 |   +0.84 1378 |  Dayton
1377  Delainey Miller           =  +0.28      217  |   +0.57 1033 |   -0.28 1875 |   +3.88 1136 |  Santa Clara
1378  Adama Badjie Coly         =  +0.28      133  |   +0.24 1281 |   +0.04 1505 |   -0.26 1482 |  FIU
1379  Eanae Dagons              =  +0.28      209  |   -0.35 1839 |   +0.63  898 |   +3.62 1161 |  Indiana St.
1380  Mackenzie Shivers         =  +0.28      106  |   +0.02 1484 |   +0.26 1271 |   +7.70  868 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Abigail Casper            =  +0.28      163  |   +0.04 1470 |   +0.24 1293 |   -3.22 1713 |  Holy Cross
1382  Stanislava Kabernick      =  +0.27       90  |   +0.24 1280 |   +0.02 1520 |   +3.80 1143 |  Middle Tenn.
1383  Jorah Eppley              =  +0.26      223  |   +0.02 1487 |   +0.24 1284 |  -10.96 2270 |  Stetson
1384  Anjanae Richardson        =  +0.26      272  |   +0.88  788 |   -0.62 2190 |   +0.31 1433 |  Memphis
1385  Aniyah Riddell            =  +0.26       94  |   +0.82  840 |   -0.55 2128 |   +8.09  834 |  Idaho
1386  Whitney Stafford          =  +0.26      255  |   -0.20 1678 |   +0.46 1077 |  -11.04 2274 |  Kent St.
1387  Joi Williams              =  +0.26      263  |   +0.92  762 |   -0.66 2238 |   +1.23 1341 |  App State
1388  Rayne Wright              =  +0.26      184  |   +1.83  341 |   -1.57 2841 |   +9.13  788 |  Richmond
1389  Liv Collins               =  +0.25       96  |   +0.22 1310 |   +0.03 1508 |   -8.70 2129 |  Portland St.
1390  Jovana Jevtovic           =  +0.25      115  |   +0.42 1139 |   -0.17 1764 |  +14.22  543 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Ellie Richardson          =  +0.25      205  |   +0.26 1269 |   -0.01 1568 |   +9.33  773 |  Western Caro.
1392  Mia James                 =  +0.25      170  |   +0.25 1277 |   -0.00 1552 |   -3.60 1749 |  Col. of Charleston
1393  Nevaeh Lucious            =  +0.25      153  |   -0.64 2114 |   +0.89  688 |   +4.01 1124 |  Missouri St.
1394  Nayli Padilla             =  +0.25      222  |   +0.00 1503 |   +0.24 1287 |   +0.48 1413 |  San Diego St.
1395  Georgia Simonsen          =  +0.25      200  |   -0.20 1680 |   +0.45 1089 |   -1.87 1608 |  Radford
1396  Alyvia McCorkle           =  +0.24      230  |   +1.05  699 |   -0.80 2361 |  +12.70  604 |  Houston
1397  Gianna Angiolet           =  +0.24      179  |   +0.01 1500 |   +0.24 1301 |   -6.95 2007 |  UTRGV
1398  Avory DeCoite             =  +0.24       82  |   +0.13 1389 |   +0.11 1438 |   +0.37 1422 |  Montana
1399  Aubrey Hishaw             =  +0.24      167  |   -0.01 1514 |   +0.25 1276 |  -13.00 2394 |  Oral Roberts
1400  Ava Card                  =  +0.24      130  |   +0.80  855 |   -0.56 2133 |   +9.87  729 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Braxcynn Baker            =  +0.24      262  |   -0.45 1935 |   +0.68  859 |   +4.09 1120 |  Southern Ill.
1402  Emily Eadie               =  +0.24      183  |   +0.11 1402 |   +0.13 1417 |   +2.31 1264 |  Princeton
1403  Eva Levingston            =  +0.24      159  |   +0.38 1165 |   -0.14 1732 |   -0.23 1479 |  Robert Morris
1404  Larissa Hubbard           =  +0.24      102  |   -1.14 2528 |   +1.38  407 |   +0.56 1407 |  Lamar University
1405  Timberlynn Yeast          =  +0.23      103  |   +0.67  953 |   -0.43 2026 |   +2.32 1263 |  Robert Morris
1406  Joniyah Bland-Fitzpatrick =  +0.23      211  |   -0.25 1729 |   +0.48 1062 |   +2.07 1286 |  Bowling Green
1407  Lanaijha Johnson          =  +0.23      165  |   -0.17 1656 |   +0.41 1126 |   -4.74 1844 |  Sam Houston
1408  Naia Tanuvasa             =  +0.23      184  |   -0.68 2152 |   +0.91  677 |   +0.89 1373 |  Utah Valley
1409  Amaya Redd                =  +0.23      183  |   -0.39 1876 |   +0.62  915 |   -0.47 1502 |  Tennessee Tech
1410  SaBreya Monsanto          =  +0.23      141  |   -1.24 2582 |   +1.47  369 |   -0.29 1485 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Crislyn Rose              =  +0.23      335  |   +0.63  988 |   -0.41 2001 |   -1.09 1558 |  Arkansas St.
1412  Kaleigh Thompson          =  +0.23      160  |   +0.69  935 |   -0.47 2054 |  +10.06  718 |  Louisiana Tech
1413  Paris Santacaterina       =  +0.23      149  |   -0.80 2271 |   +1.03  592 |   -4.10 1788 |  Central Ark.
1414  Sydney Huber              =  +0.23      237  |   +1.76  371 |   -1.53 2824 |   +7.35  887 |  Murray St.
1415  Marisa Chapman            =  +0.22      230  |   -1.11 2498 |   +1.34  428 |   +0.20 1442 |  Yale
1416  Madison Austin            =  +0.22      117  |   +0.96  743 |   -0.74 2303 |  +10.60  696 |  Illinois St.
1417  Grace Hintz               =  +0.22      203  |   +0.79  859 |   -0.57 2150 |   +1.99 1290 |  Weber St.
1418  Julia Karpell             =  +0.22      118  |   +0.42 1141 |   -0.20 1792 |   +2.07 1285 |  Rider
1419  Kennedy Holman            =  +0.22      114  |   -1.14 2526 |   +1.36  419 |  +10.92  677 |  Oregon
1420  Zaniyah Williams          =  +0.22       97  |   -0.17 1650 |   +0.39 1142 |   +4.39 1092 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Skye Owen                 =  +0.22      133  |   +0.11 1403 |   +0.11 1435 |   +2.76 1222 |  Florida
1422  Ayse Melek Demirer        =  +0.22       84  |   -0.38 1869 |   +0.60  936 |  +20.87  333 |  Louisville
1423  Jordan Jones              =  +0.21      145  |   -0.34 1825 |   +0.55  990 |   +5.95  980 |  Florida
1424  Izzy McPherson            =  +0.21      244  |   -0.33 1808 |   +0.54 1007 |   +7.31  890 |  Chattanooga
1425  Rylee Bess                =  +0.21      268  |   -1.41 2694 |   +1.62  307 |   +7.18  898 |  High Point
1426  Sara Schmerbach           =  +0.21      136  |   +0.71  919 |   -0.50 2076 |   +2.65 1233 |  Santa Clara
1427  Ashley Chea               =  +0.20      316  |   +1.37  528 |   -1.17 2637 |   +3.30 1178 |  Princeton
1428  Imani Daniel              =  +0.20      238  |   -0.47 1953 |   +0.67  868 |   -0.33 1488 |  Louisiana
1429  Taelar Felton             =  +0.20      124  |   -0.14 1624 |   +0.34 1204 |  -23.49 2811 |  Southern U.
1430  Lev Feiman                =  +0.20      221  |   -0.41 1902 |   +0.61  924 |   +3.68 1158 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Johanna Flores            =  +0.20      182  |   -0.16 1644 |   +0.36 1170 |   -3.44 1733 |  Iona
1432  Cori Allen                =  +0.20      191  |   +0.30 1236 |   -0.10 1674 |   -0.11 1468 |  Dayton
1433  Isabella Wesley           =  +0.20      241  |   +0.57 1032 |   -0.37 1968 |   -1.03 1552 |  Brown
1434  Mya Nicholson             =  +0.20      148  |   -0.64 2119 |   +0.84  727 |   -9.99 2213 |  UNI
1435  D'Myjah Bolds             =  +0.20      294  |   +1.43  495 |   -1.23 2675 |   +5.58 1002 |  Saint Louis
1436  Bailey Flavell            =  +0.20      305  |   +0.14 1385 |   +0.06 1489 |   -5.36 1884 |  Hawaii
1437  Marta Forsline            =  +0.20      249  |   +0.33 1205 |   -0.14 1724 |   +0.20 1445 |  UC Davis
1438  Norah Gessert             =  +0.20      172  |   -0.35 1840 |   +0.55  994 |   +2.16 1275 |  Creighton
1439  Audrey Annee              =  +0.19       98  |   -0.42 1908 |   +0.61  923 |   +3.26 1183 |  Army West Point
1440  Savannah Curry            =  +0.19      176  |   -0.35 1829 |   +0.54 1006 |   +9.29  778 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Alden Yergey              =  +0.19      179  |   +0.59 1020 |   -0.40 1989 |   +6.92  915 |  UMBC
1442  Maria Sánchez Pitarch     =  +0.19      248  |   -0.16 1638 |   +0.35 1192 |   -4.18 1795 |  Canisius
1443  Shay Shippen              =  +0.19      129  |   +0.56 1041 |   -0.37 1965 |   -4.31 1805 |  Montana
1444  Isabella Casey            =  +0.19      207  |   +1.12  657 |   -0.93 2473 |   +1.96 1293 |  Bucknell
1445  Jocelyn Tate              =  +0.19      162  |   -0.31 1783 |   +0.50 1044 |  -21.95 2768 |  Southern U.
1446  Alyssa Berry              =  +0.18      158  |   +0.70  925 |   -0.52 2091 |   -0.25 1480 |  Purdue Fort Wayne
1447  Simone Pelish             =  +0.18      171  |   +0.77  880 |   -0.59 2156 |   +0.93 1369 |  Villanova
1448  Sophia Askew-Goncalves    =  +0.18      115  |   +0.54 1050 |   -0.36 1957 |  -11.02 2271 |  Grambling
1449  Torri James               =  +0.18      188  |   +0.91  766 |   -0.73 2297 |   +1.70 1310 |  Western Ky.
1450  Audrey Shindelar          =  +0.18      197  |   +0.40 1152 |   -0.22 1818 |   -2.24 1634 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Ava Zediker               =  +0.18      300  |   +0.46 1113 |   -0.29 1881 |   +1.50 1324 |  Creighton
1452  Savannah White            =  +0.17      251  |   +0.15 1375 |   +0.03 1512 |  -12.30 2353 |  Penn St.
1453  Pahlyss Hokianga          =  +0.17      144  |   +0.03 1478 |   +0.14 1391 |   +7.78  858 |  Portland
1454  Aubrie Kierscht           =  +0.17      147  |   -0.74 2217 |   +0.91  671 |   +3.44 1170 |  USC Upstate
1455  Toni Smith                =  +0.17       85  |   +0.76  885 |   -0.59 2157 |   -1.46 1584 |  American
1456  Filippa Tilliander        =  +0.17       88  |   -1.36 2658 |   +1.53  341 |   +8.10  832 |  Oregon
1457  Ava Raymond               =  +0.17      187  |   +0.04 1463 |   +0.13 1415 |   +1.23 1342 |  UT Arlington
1458  Jaeda Murphy              =  +0.17      272  |   -0.47 1958 |   +0.64  894 |   -2.37 1647 |  Milwaukee
1459  Rubi Gray                 =  +0.17      188  |   -0.28 1759 |   +0.45 1087 |   +9.36  770 |  Fresno St.
1460  Alexandra Eschmeyer       =  +0.17      291  |   -0.05 1549 |   +0.22 1314 |   -3.87 1769 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Savannah Stricker         =  +0.16      133  |   +0.06 1441 |   +0.10 1456 |   -3.03 1700 |  New Mexico
1462  Jayla Constant            =  +0.16      260  |   -0.03 1534 |   +0.19 1343 |   -3.74 1762 |  UNLV
1463  Yanniah Boyd              =  +0.16      339  |   +0.89  784 |   -0.73 2295 |   -1.24 1570 |  Binghamton
1464  Emma Haan                 =  +0.15      281  |   +1.40  504 |   -1.25 2687 |   -0.15 1469 |  Vermont
1465  Ruke Ogbevire             =  +0.14      100  |   +0.05 1458 |   +0.10 1457 |   -3.66 1755 |  Sam Houston
1466  Nicole Steiner            =  +0.14      154  |   +0.44 1128 |   -0.30 1901 |   +7.66  870 |  UC Santa Barbara
1467  Ava Persichetti           =  +0.14      314  |   +1.05  694 |   -0.91 2458 |   +9.80  734 |  Richmond
1468  Mia Bergstrom             =  +0.14      287  |   -0.03 1537 |   +0.17 1362 |   +4.72 1070 |  Saint Louis
1469  Olivia Ostoni             =  +0.14      164  |   -0.06 1560 |   +0.20 1340 |   -4.70 1838 |  La Salle
1470  Brynn Lusby               =  +0.13       96  |   +0.27 1265 |   -0.14 1723 |   -6.61 1975 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Emilia Coleman            =  +0.13      201  |   -0.47 1957 |   +0.60  932 |   -6.44 1965 |  La Salle
1472  Deja Evans                =  +0.13      216  |   +0.15 1372 |   -0.03 1581 |   -5.20 1874 |  Saint Joseph's
1473  Makenzie Luehring         =  +0.13      224  |   +0.66  963 |   -0.53 2108 |   -6.75 1994 |  Oakland
1474  Kyraha Parnell            =  +0.13      124  |   +0.28 1258 |   -0.16 1747 |   +7.07  903 |  Furman
1475  Ema Rychtecka             =  +0.12      175  |   +0.89  783 |   -0.76 2331 |   -2.06 1625 |  Delaware
1476  Cail Jahnke               =  +0.12       84  |   -0.29 1760 |   +0.41 1124 |  +13.87  561 |  Colorado
1477  Avery Waddington          =  +0.12      194  |   +0.87  804 |   -0.75 2314 |   -5.78 1919 |  Montana
1478  Ines Bettencourt          =  +0.12      299  |   -0.39 1872 |   +0.50 1032 |   +0.56 1409 |  Gonzaga
1479  Gabby Reynolds            =  +0.12      255  |   +0.87  800 |   -0.75 2320 |   +0.15 1453 |  George Washington
1480  Tyler Edwards             =  +0.12      154  |   +0.37 1178 |   -0.25 1843 |   +2.57 1238 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Yana Karamfilova          =  +0.12      147  |   -0.24 1715 |   +0.35 1186 |   -6.73 1988 |  Pacific
1482  Kate Schat                =  +0.11      160  |   +0.60 1010 |   -0.48 2064 |   +3.97 1128 |  Santa Clara
1483  Sania Richardson          =  +0.11      246  |   -1.02 2433 |   +1.13  534 |   +5.55 1004 |  Auburn
1484  Carrington Jones          =  +0.11      263  |   +0.32 1221 |   -0.21 1803 |  -14.88 2489 |  Southeast Mo. St.
1485  Lizzie Holder             =  +0.11      177  |   +0.02 1482 |   +0.09 1463 |   -5.09 1867 |  Navy
1486  Mary Amoateng             =  +0.11      413  |   -0.11 1603 |   +0.22 1316 |   +3.39 1174 |  George Mason
1487  Jamila Ray                =  +0.11       98  |   +0.19 1339 |   -0.08 1644 |   -1.71 1598 |  Western Ky.
1488  Tierney Kelsey            =  +0.10      247  |   +1.03  709 |   -0.93 2471 |   +0.15 1452 |  Memphis
1489  Monajah Ford              =  +0.10      240  |   -0.80 2263 |   +0.90  681 |   -2.18 1631 |  South Carolina St.
1490  Claudia Lazaro            =  +0.09      206  |   -0.30 1775 |   +0.40 1133 |   -5.38 1885 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Olivia Medford            =  +0.09      178  |   -0.80 2266 |   +0.89  687 |   -7.93 2075 |  Tarleton St.
1492  Emma Lizotte              =  +0.09       90  |   -0.55 2036 |   +0.64  895 |   -1.94 1616 |  Holy Cross
1493  Laura Silva               =  +0.09      208  |   -0.77 2235 |   +0.85  714 |   -1.54 1589 |  Winthrop
1494  Kayte-Madison Bjornstad   =  +0.08      212  |   +0.73  901 |   -0.65 2228 |   -9.34 2182 |  Samford
1495  Eleecia Carter            =  +0.08      170  |   +0.15 1374 |   -0.07 1630 |   +0.45 1416 |  UAB
1496  Crystal Hardy             =  +0.08      102  |   -0.73 2208 |   +0.81  755 |   -8.38 2106 |  N.C. A&T
1497  Jordan Thomas             =  +0.08      133  |   +0.06 1440 |   +0.02 1528 |  +10.31  706 |  Georgia
1498  Maya Chocano              =  +0.08      131  |   -0.61 2089 |   +0.69  857 |   -1.01 1548 |  Arkansas St.
1499  Sophie Nascimento         =  +0.08      243  |   -0.18 1663 |   +0.26 1272 |   -7.53 2046 |  Sacred Heart
1500  Olivia Brown              =  +0.08      227  |   +0.64  977 |   -0.56 2144 |  -11.43 2298 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Holland Harris            =  +0.08      135  |   -0.42 1914 |   +0.50 1043 |  +10.91  679 |  Clemson
1502  Jasmine Timmerson         =  +0.08      119  |   -0.47 1965 |   +0.55  992 |   +3.97 1129 |  Davidson
1503  Lara Alonso               =  +0.07      196  |   -0.01 1508 |   +0.08 1467 |   +0.88 1374 |  Oregon St.
1504  Zoli Khalil               =  +0.07      217  |   -0.15 1632 |   +0.22 1317 |   -3.76 1765 |  Towson
1505  Olivia Rodrigues          =  +0.07      203  |   -0.50 1991 |   +0.57  977 |   -4.93 1854 |  Providence
1506  Kylee Hunt                =  +0.07      253  |   -1.10 2487 |   +1.17  510 |   -4.29 1804 |  ULM
1507  Ritorya Tamilo            =  +0.06      264  |   -0.17 1647 |   +0.23 1303 |   -6.04 1937 |  Hawaii
1508  Da'Brya Clark             =  +0.06      196  |   -0.18 1660 |   +0.24 1297 |   -1.34 1577 |  Charlotte
1509  Grace Nelson              =  +0.06      174  |   -0.14 1626 |   +0.20 1337 |   +9.53  756 |  Illinois St.
1510  Abby Jegede               =  +0.06      152  |   -0.85 2307 |   +0.91  678 |   -2.33 1643 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Brynn Smith               =  +0.06      114  |   -0.28 1758 |   +0.34 1202 |   +9.50  759 |  Portland
1512  Kenley McCarn             =  +0.06      306  |   +0.38 1167 |   -0.32 1925 |   -8.96 2152 |  Belmont
1513  Chelsy Singleton          =  +0.05      139  |   -0.34 1828 |   +0.40 1131 |   -6.07 1940 |  A&M-Corpus Christi
1514  Dorja Zaja                =  +0.05      112  |   -0.29 1767 |   +0.35 1190 |   +8.44  819 |  Wisconsin
1515  Karsen Marshall           =  +0.05      183  |   -0.54 2028 |   +0.59  944 |   +2.67 1231 |  Indiana St.
1516  Anna Wypych               =  +0.05       92  |   -0.49 1976 |   +0.54 1003 |  +16.82  448 |  Michigan St.
1517  Karis Thomas              =  +0.05      212  |   +0.31 1230 |   -0.26 1854 |   -0.53 1506 |  Purdue Fort Wayne
1518  Erica King                =  +0.05      212  |   +0.10 1411 |   -0.05 1608 |   +0.80 1381 |  Youngstown St.
1519  Olivia McGhee             =  +0.04      152  |   -0.60 2082 |   +0.65  888 |   +4.57 1083 |  Virginia
1520  Maeva GAUFFRENET          =  +0.04      157  |   -0.25 1728 |   +0.29 1246 |   +1.49 1325 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Cortney Howell            =  +0.04      132  |   -0.71 2183 |   +0.75  804 |   -3.37 1719 |  Manhattan
1522  Kayla Cleaveland          =  +0.04      287  |   -0.25 1736 |   +0.29 1240 |   +1.53 1321 |  Ga. Southern
1523  Maya Linton               =  +0.04      110  |   +0.03 1477 |   +0.01 1543 |   -2.77 1680 |  UTSA
1524  Jestiny Dixon             =  +0.03      161  |   -0.92 2362 |   +0.96  641 |  -22.81 2791 |  Southern U.
1525  Norah Clark               =  +0.03      252  |   -0.58 2062 |   +0.61  921 |  -10.17 2224 |  Wyoming
1526  Julianna Almeida          =  +0.03      280  |   +1.74  379 |   -1.71 2887 |   -4.14 1791 |  Navy
1527  Summah Hanson             =  +0.03      157  |   -0.69 2164 |   +0.72  830 |   +2.37 1261 |  UC Irvine
1528  Morgan Sieper             =  +0.03      255  |   +0.29 1248 |   -0.26 1857 |   -5.46 1892 |  Tennessee Tech
1529  Taliah Lee                =  +0.03      176  |   +0.60 1007 |   -0.57 2152 |   -9.77 2200 |  Lipscomb
1530  Jorynn Ross               =  +0.02      118  |   +0.12 1398 |   -0.09 1667 |  +13.03  590 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Sumayah Sugapong          =  +0.02      252  |   +0.07 1436 |   -0.05 1600 |   +0.19 1447 |  Arizona
1532  Nevaeh Parrish            =  +0.02       93  |   +0.63  994 |   -0.61 2179 |   +0.44 1417 |  Eastern Wash.
1533  Oralye Kiefer             =  +0.02      212  |   +0.19 1335 |   -0.18 1770 |   -6.08 1941 |  Sacred Heart
1534  Jordyn Dyer               =  +0.02      216  |   -0.48 1967 |   +0.50 1046 |   -6.71 1985 |  Pacific
1535  Emani Bennett             =  +0.01      310  |   +1.22  603 |   -1.20 2660 |   -8.22 2092 |  Kansas City
1536  Julia Wilson              =  +0.01      106  |   +0.78  871 |   -0.77 2335 |   +2.64 1235 |  Gonzaga
1537  Mia Mancini               =  +0.01      232  |   -0.30 1777 |   +0.32 1216 |   +5.44 1012 |  Bryant
1538  Amani Williams            =  +0.01       92  |   -0.03 1536 |   +0.05 1500 |   -6.75 1993 |  ULM
1539  Daisia Mitchell           =  +0.01      193  |   -1.14 2525 |   +1.15  521 |   +1.22 1346 |  App State
1540  Madison Ruff              =  +0.00      190  |   -0.47 1963 |   +0.47 1066 |   -2.05 1621 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Savannah Scott            =  +0.00      104  |   +0.24 1289 |   -0.24 1825 |   +5.42 1013 |  Auburn
1542  Anna Habra                =  -0.00      214  |   -0.88 2333 |   +0.88  694 |  -12.59 2369 |  Eastern Mich.
1543  Zhen Craft                =  -0.00      133  |   -0.32 1796 |   +0.31 1218 |  +18.78  393 |  Tennessee
1544  Mya Moore                 =  -0.01      123  |   -0.67 2147 |   +0.66  875 |   +3.39 1173 |  Xavier
1545  Alexis Hess               =  -0.01      138  |   -0.53 2014 |   +0.52 1019 |   +5.62  999 |  Sacramento St.
1546  Jaelynn Housey            =  -0.01      239  |   -0.37 1856 |   +0.36 1174 |   -4.42 1812 |  Fla. Atlantic
1547  Caitlin Frost             =  -0.02      163  |   -0.18 1661 |   +0.16 1375 |   +2.27 1267 |  Stony Brook
1548  Frances Ulysse            =  -0.02      205  |   +1.22  598 |   -1.24 2679 |   -1.75 1601 |  Delaware
1549  Daria Shishkina           =  -0.02      241  |   -0.22 1702 |   +0.20 1335 |   +0.29 1436 |  UAlbany
1550  Keelie O'Hollaren         =  -0.02      292  |   +0.03 1475 |   -0.05 1606 |   +1.32 1336 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Joy Madison-Key           =  -0.02      207  |   -0.18 1667 |   +0.16 1374 |   +8.07  836 |  Louisiana Tech
1552  Destini Craig             =  -0.02      241  |   +1.24  590 |   -1.26 2692 |   +0.49 1412 |  IU Indy
1553  Francesca Schiro          =  -0.03      362  |   +0.27 1268 |   -0.29 1893 |   +0.20 1443 |  Siena
1554  Zuri Ransom               =  -0.03      178  |   -0.87 2322 |   +0.84  732 |   -2.14 1629 |  Western Mich.
1555  Alanna Benoit             =  -0.03      159  |   -0.39 1879 |   +0.36 1178 |   -5.89 1927 |  Quinnipiac
1556  Kylie Diaz                =  -0.03      138  |   -0.13 1622 |   +0.10 1448 |   +2.09 1283 |  UMass Lowell
1557  Ave Odegard               =  -0.03      117  |   +0.50 1078 |   -0.54 2112 |   -9.00 2155 |  Saint Mary's (CA)
1558  Karolina Padilla          =  -0.03      101  |   -1.00 2417 |   +0.96  638 |  -18.32 2635 |  Denver
1559  Carol Silva               =  -0.04      224  |   -0.02 1520 |   -0.02 1576 |   +1.89 1301 |  Bowling Green
1560  Cha Gardner               =  -0.04      138  |   -0.59 2066 |   +0.55  998 |   -5.62 1907 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Zamyra Goode              =  -0.04       82  |   +0.21 1316 |   -0.26 1850 |   -4.49 1816 |  North Ala.
1562  Elizabeth Johnson         =  -0.04      109  |   -0.24 1721 |   +0.20 1341 |  -11.15 2280 |  CSU Bakersfield
1563  Teagan Erickson           =  -0.04       96  |   +0.36 1184 |   -0.41 2000 |   -5.84 1925 |  Montana St.
1564  Aidan Langley             =  -0.05      179  |   +0.07 1434 |   -0.12 1693 |   +1.91 1300 |  Loyola Maryland
1565  KaMyra Barber             =  -0.05      190  |   +0.04 1466 |   -0.08 1648 |   +2.70 1230 |  North Texas
1566  Beautiful Waheed          =  -0.05      209  |   -0.74 2216 |   +0.69  850 |   +7.96  846 |  Arkansas
1567  Janna Vogelaar            =  -0.05      204  |   +0.15 1370 |   -0.21 1798 |   -3.76 1764 |  Col. of Charleston
1568  Johlana Tatum             =  -0.05      136  |   -0.67 2149 |   +0.62  914 |   -9.45 2184 |  Grambling
1569  Layla Gold                =  -0.06      194  |   -0.45 1934 |   +0.39 1140 |   -8.81 2139 |  Oakland
1570  Elizaveta Filchagina      =  -0.06       86  |   +0.83  833 |   -0.89 2443 |   -6.53 1970 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Erin Rodgers              =  -0.06      150  |   -0.17 1649 |   +0.11 1436 |   -4.28 1803 |  Fla. Atlantic
1572  Anja Ekstrom              =  -0.06      133  |   +0.75  896 |   -0.81 2368 |   -9.86 2206 |  McNeese
1573  Luna Ueda                 =  -0.06      275  |   -0.57 2053 |   +0.50 1033 |   +0.27 1440 |  Eastern Ky.
1574  Jenna Villa               =  -0.06      286  |   +0.46 1114 |   -0.53 2102 |   +0.75 1384 |  Oregon St.
1575  Giana Hoddinott           =  -0.06      151  |   -0.52 2006 |   +0.46 1078 |   -1.23 1569 |  Rider
1576  Eunicia Salgado           =  -0.07      311  |   +0.32 1219 |   -0.38 1978 |   +2.22 1269 |  Boston College
1577  Channing Williams         =  -0.07      166  |   -0.75 2225 |   +0.69  854 |  -15.56 2520 |  Delaware St.
1578  Kamari Sims               =  -0.07      205  |   +0.58 1022 |   -0.65 2233 |   -0.41 1496 |  George Washington
1579  Alex Newson               =  -0.07      210  |   +0.37 1169 |   -0.44 2032 |   +6.23  961 |  Rhode Island
1580  Aliyah Green              =  -0.07      118  |   -0.34 1823 |   +0.27 1262 |   -6.48 1968 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Lucia Sotelo Miguez       =  -0.07       87  |   -0.65 2123 |   +0.57  975 |   +0.62 1402 |  VCU
1582  Marina Radocaj            =  -0.08       97  |   -0.68 2156 |   +0.60  929 |   -8.69 2128 |  Pacific
1583  T'yana Todd               =  -0.08      258  |   +0.73  906 |   -0.81 2363 |   +2.99 1203 |  Grand Canyon
1584  Madison Huhn              =  -0.08       94  |   +1.00  722 |   -1.09 2588 |  -11.46 2304 |  UTRGV
1585  Anika Hyland              =  -0.08      112  |   -0.40 1885 |   +0.31 1219 |   -5.94 1930 |  SFA
1586  Morgan Borgstadt          =  -0.08      227  |   -1.82 2894 |   +1.74  272 |   -6.12 1943 |  UIW
1587  Ally Timm                 =  -0.08      340  |   +0.94  750 |   -1.02 2549 |   +6.44  942 |  DePaul
1588  Madyson Elliott           =  -0.09      125  |   +0.16 1367 |   -0.25 1835 |   -7.00 2014 |  Kennesaw St.
1589  Kirstine Munk             =  -0.09      194  |   -0.51 1992 |   +0.41 1119 |  -12.52 2367 |  Portland St.
1590  Magda Freire              =  -0.10       82  |   -0.12 1608 |   +0.02 1517 |   +0.68 1395 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Cherish Haywood           =  -0.10      192  |   -0.61 2086 |   +0.51 1026 |   -1.61 1594 |  Radford
1592  Sophie Lentfer            =  -0.10      199  |   -0.79 2258 |   +0.69  845 |   -0.56 1511 |  UC Davis
1593  Kennedy Hall              =  -0.10       98  |   -0.31 1785 |   +0.21 1326 |   -7.13 2023 |  Hampton
1594  Jacklynn Hosier           =  -0.10      263  |   +1.24  589 |   -1.34 2734 |   -0.15 1471 |  Vermont
1595  Nyla McFadden             =  -0.11      190  |   -0.05 1550 |   -0.05 1607 |   +7.27  893 |  UCF
1596  Emma Zuccon               =  -0.11      141  |   +0.52 1066 |   -0.63 2208 |   -3.38 1724 |  UAlbany
1597  Kaylee Yarbrough          =  -0.11      219  |   -0.33 1817 |   +0.22 1311 |  -10.25 2228 |  Samford
1598  Yahmani McKayle           =  -0.11      311  |   -0.19 1671 |   +0.08 1474 |   -2.83 1688 |  Massachusetts
1599  Mar'Cyah Willis           =  -0.12       88  |   +0.08 1424 |   -0.21 1797 |  -10.51 2248 |  Sam Houston
1600  Dany Diaz                 =  -0.13      154  |   -0.83 2295 |   +0.71  836 |   +0.15 1451 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Desireck Nieves           =  -0.13      241  |   -0.43 1924 |   +0.30 1232 |  -12.62 2370 |  Stetson
1602  Maayan Cohen              =  -0.13      199  |   +0.15 1371 |   -0.28 1873 |   +5.06 1043 |  Middle Tenn.
1603  Mylea Monahan             =  -0.13      279  |   -0.99 2407 |   +0.86  712 |   -5.80 1920 |  Drake
1604  Aysia Hinton              =  -0.13      177  |   -0.31 1793 |   +0.18 1350 |  -16.64 2568 |  N.C. Central
1605  Kya Smith                 =  -0.13      265  |   -0.14 1627 |   +0.01 1536 |   +0.76 1383 |  Army West Point
1606  Alexis Eberz              =  -0.13      181  |   +0.91  771 |   -1.04 2560 |   -0.45 1499 |  Villanova
1607  Brooke Nichelson          =  -0.13      132  |   -0.08 1568 |   -0.06 1618 |   +0.37 1424 |  Eastern Ky.
1608  Anna Bassett              =  -0.14      175  |   -0.31 1786 |   +0.17 1360 |   -0.78 1531 |  UC Davis
1609  Sarah Taub                =  -0.14       92  |   -0.74 2213 |   +0.60  933 |  -10.12 2220 |  McNeese
1610  Josie Gilvin              =  -0.14      226  |   -0.20 1682 |   +0.07 1482 |   -0.78 1532 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Aliyah Duval              =  -0.14      150  |   +0.30 1238 |   -0.44 2027 |  -16.76 2572 |  Oral Roberts
1612  Kiaya Davis               =  -0.14      139  |   +0.57 1029 |   -0.72 2288 |   -7.74 2057 |  Campbell
1613  Camri Hobbs               =  -0.15      145  |   +0.32 1218 |   -0.46 2052 |   +7.35  888 |  Western Caro.
1614  Clara Koulibaly           =  -0.15      134  |   -0.23 1707 |   +0.08 1466 |   -3.01 1698 |  Wichita St.
1615  Hannah Robbins            =  -0.15      193  |   -0.27 1749 |   +0.12 1427 |   +2.33 1262 |  Weber St.
1616  Gabby Mundy               =  -0.15      148  |   +0.23 1300 |   -0.38 1975 |   -5.41 1889 |  Wofford
1617  Sidney Quinn              =  -0.15       85  |   -0.40 1896 |   +0.25 1277 |   -4.25 1802 |  Navy
1618  Nevaeh Caffey             =  -0.15      356  |   +0.88  794 |   -1.03 2551 |   +6.62  930 |  Missouri
1619  Kamryn Mafua              =  -0.15       82  |   +0.47 1106 |   -0.62 2195 |   +5.87  986 |  Utah
1620  Kobi Barnes               =  -0.15      193  |   +1.07  684 |   -1.22 2668 |   +2.48 1248 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Skylie Barker             =  -0.15       83  |   +0.76  882 |   -0.92 2460 |   -3.43 1732 |  Idaho St.
1622  Yirsy Quéliz              =  -0.15      242  |   -0.72 2201 |   +0.57  979 |   +0.74 1388 |  Northeastern
1623  Aliya McIver              =  -0.15      246  |   -0.77 2236 |   +0.61  920 |   -1.11 1562 |  Rider
1624  Shelcie LeBlanc           =  -0.15      139  |   -0.18 1664 |   +0.02 1515 |   +0.06 1459 |  Nicholls
1625  Kat Righeimer             =  -0.16      144  |   +2.23  230 |   -2.39 3033 |   +0.44 1418 |  Northwestern
1626  Katlin Kangur             =  -0.16       92  |   +0.35 1190 |   -0.51 2083 |   +5.61 1000 |  Idaho
1627  Mya Skoff                 =  -0.16      270  |   +0.81  848 |   -0.98 2511 |   -4.15 1793 |  Omaha
1628  Idaysia Mercer            =  -0.17      139  |   -0.22 1693 |   +0.05 1497 |   -3.67 1756 |  Longwood
1629  Miya Giles-Jones          =  -0.17      156  |   -0.02 1525 |   -0.15 1740 |  -10.05 2217 |  Florida A&M
1630  Denza Allen               =  -0.17      181  |   -0.29 1761 |   +0.12 1426 |   -6.72 1986 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Hanna Medina Kajevic      =  -0.17      118  |   -1.30 2617 |   +1.13  536 |   +3.25 1185 |  Cleveland St.
1632  Brynna Pukis              =  -0.17      149  |   -1.22 2570 |   +1.05  579 |   +7.03  908 |  Idaho
1633  Wilma Tuomi               =  -0.17      226  |   -0.46 1947 |   +0.29 1245 |   -0.93 1542 |  Iona
1634  Celena Grant              =  -0.17      173  |   +0.36 1181 |   -0.53 2111 |   -5.39 1886 |  Canisius
1635  Mary Copple               =  -0.17       98  |   -1.24 2585 |   +1.07  568 |   -5.01 1859 |  Canisius
1636  Kiarra McElrath           =  -0.17      242  |   -1.57 2796 |   +1.40  396 |   -6.67 1980 |  Hampton
1637  Kimora Jenkins            =  -0.17      105  |   +0.14 1378 |   -0.32 1917 |   -2.92 1689 |  Mercer
1638  Princess Moody            =  -0.17      309  |   -1.41 2691 |   +1.24  469 |   -4.76 1845 |  Providence
1639  Olivia Shaughnessy        =  -0.17      122  |   -0.95 2381 |   +0.78  770 |   +3.22 1186 |  Loyola Maryland
1640  Caia Rose                 =  -0.17      173  |   -0.47 1961 |   +0.30 1236 |   +9.52  758 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Hope Counts               =  -0.18      184  |   +0.20 1323 |   -0.38 1976 |  -10.85 2267 |  Lipscomb
1642  Trinity Jones             =  -0.18      105  |   +0.86  808 |   -1.04 2561 |   +3.09 1195 |  Cornell
1643  Leah West                 =  -0.18       83  |   +0.78  876 |   -0.95 2486 |  -11.03 2272 |  Belmont
1644  Shariah Gailes            =  -0.18      190  |   +1.06  687 |   -1.24 2681 |   -5.25 1877 |  Canisius
1645  Nevaeh Scott              =  -0.18      243  |   -0.13 1619 |   -0.05 1603 |   -3.90 1773 |  ULM
1646  Kiyoko Proctor            =  -0.18      282  |   -0.31 1780 |   +0.12 1424 |   -3.57 1747 |  SIUE
1647  Mariah Cross              =  -0.19      157  |   -0.08 1574 |   -0.10 1680 |   +2.03 1288 |  Temple
1648  Karissa Antoine           =  -0.19      191  |   +0.22 1308 |   -0.41 2004 |   -0.54 1510 |  Siena
1649  Quinn Boettinger          =  -0.19      174  |   -0.04 1539 |   -0.15 1744 |   -4.59 1828 |  Navy
1650  Jing Xuan Zheng           =  -0.19      284  |   -0.54 2033 |   +0.35 1188 |  -11.82 2325 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Kendal Brueggen           =  -0.19      164  |   -0.23 1706 |   +0.03 1507 |   +2.14 1281 |  Missouri St.
1652  Aoibhe Gormley            =  -0.20      146  |   +0.14 1384 |   -0.33 1936 |   -4.20 1796 |  Boston U.
1653  Kayla Washington          =  -0.20      107  |   +0.82  839 |   -1.01 2537 |   -6.99 2013 |  Longwood
1654  Alana Rouser              =  -0.20      150  |   +0.04 1469 |   -0.23 1820 |   -3.18 1711 |  Charlotte
1655  Feryal Defne Atli         =  -0.20      175  |   +0.71  920 |   -0.91 2451 |   -0.40 1495 |  App State
1656  Maddie Rice               =  -0.20      209  |   +0.42 1140 |   -0.62 2201 |   +5.29 1026 |  UMass Lowell
1657  Lily Graves               =  -0.20      129  |   -0.87 2323 |   +0.67  872 |  -11.81 2324 |  Southern Ind.
1658  Marya Hudgins             =  -0.20      107  |   -0.44 1932 |   +0.24 1286 |  +13.29  582 |  West Virginia
1659  Cate MacDonald            =  -0.20      215  |   +0.36 1183 |   -0.56 2136 |   +1.28 1339 |  Dartmouth
1660  Tiani Ellison             =  -0.20      141  |   -0.13 1613 |   -0.07 1635 |   -5.50 1896 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Sienna Papanastasiou-Thom =  -0.20      239  |   +1.22  599 |   -1.43 2770 |   -0.69 1523 |  Vermont
1662  Valencia Fontenelle-Posso =  -0.20      242  |   +0.09 1423 |   -0.29 1892 |  -14.09 2443 |  McNeese
1663  Myriam Traore             =  -0.21      238  |   -0.52 2001 |   +0.31 1220 |   -0.23 1478 |  Robert Morris
1664  Grace O'Sullivan          =  -0.21      276  |   +0.69  940 |   -0.89 2444 |   +2.45 1252 |  Princeton
1665  Amber Scalia              =  -0.21      187  |   -0.71 2186 |   +0.50 1047 |   +9.79  737 |  Miami (OH)
1666  Maria Serrano             =  -0.21      125  |   -0.71 2191 |   +0.50 1045 |  -15.71 2525 |  Evansville
1667  Georgi Buzzetti           =  -0.21      101  |   -0.03 1531 |   -0.18 1774 |   -4.00 1778 |  North Florida
1668  Inés Sotelo Míguez        =  -0.22      352  |   -0.31 1782 |   +0.09 1461 |   -5.09 1866 |  Stanford
1669  Rita Nazario              =  -0.22      196  |   +0.01 1494 |   -0.24 1823 |   -5.08 1864 |  CSUN
1670  Fatima Ibrahim            =  -0.22      136  |   +0.28 1254 |   -0.51 2084 |   +4.79 1068 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Morgan Matthews           =  -0.22      228  |   -0.12 1610 |   -0.10 1676 |   +0.53 1410 |  Northeastern
1672  Jaidyn Elam               =  -0.23       82  |   -0.80 2270 |   +0.58  969 |   -2.92 1691 |  Arkansas St.
1673  Mary Carden               =  -0.23       90  |   -0.25 1732 |   +0.02 1518 |   -0.54 1508 |  Cincinnati
1674  Peyton White              =  -0.23       99  |   -0.71 2190 |   +0.48 1063 |   -5.51 1897 |  Towson
1675  Emma Zuniga               =  -0.23      232  |   +0.87  795 |   -1.10 2600 |  -11.90 2331 |  Portland St.
1676  Hillary Dawson            =  -0.23      141  |   -0.09 1583 |   -0.14 1734 |   +7.91  851 |  Louisiana Tech
1677  Peyton Jones              =  -0.24      203  |   +0.08 1427 |   -0.32 1916 |   +9.72  743 |  Utah
1678  Maya Woodson              =  -0.24      159  |   -0.74 2214 |   +0.50 1037 |   -7.60 2049 |  Hampton
1679  Joi Johnson               =  -0.24       94  |   +0.03 1479 |   -0.27 1861 |  -11.31 2295 |  Jackson St.
1680  Gabby Wilke               =  -0.24      157  |   -0.54 2024 |   +0.29 1238 |   -7.32 2037 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Isabel Joao               =  -0.25      234  |   -0.59 2068 |   +0.34 1194 |   +1.88 1302 |  UTEP
1682  Jahzara Green             =  -0.25       85  |   -0.84 2296 |   +0.59  952 |   -8.23 2093 |  Saint Joseph's
1683  Makayla Jackson           =  -0.25      315  |   -0.66 2142 |   +0.42 1118 |   -4.14 1792 |  Detroit Mercy
1684  Jayla McClinton           =  -0.25      152  |   +0.66  957 |   -0.91 2459 |   -4.72 1841 |  SIUE
1685  Trinity Massenberg        =  -0.25      190  |   +0.04 1471 |   -0.29 1879 |   +0.05 1461 |  George Mason
1686  Tessa Towers              =  -0.26      231  |   +0.46 1118 |   -0.71 2280 |   -8.39 2108 |  Ball St.
1687  Emerie Bohanon            =  -0.26       96  |   +0.01 1498 |   -0.26 1856 |   -2.26 1638 |  Central Ark.
1688  Angel Jones               =  -0.26      246  |   -1.54 2777 |   +1.28  453 |   -3.39 1727 |  Hofstra
1689  Talasia Thomas            =  -0.26      143  |   +0.04 1464 |   -0.30 1897 |   -8.47 2114 |  Kansas City
1690  Hayden Hearst             =  -0.26       99  |   +0.52 1068 |   -0.78 2340 |  +13.61  572 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Reagan Sipla              =  -0.26      245  |   -0.17 1655 |   -0.09 1654 |   -1.32 1575 |  IU Indy
1692  Caroline Lyles            =  -0.26      185  |   -0.86 2314 |   +0.60  941 |   -9.78 2202 |  Tarleton St.
1693  Celaine Ricco             =  -0.26      115  |   -0.79 2261 |   +0.53 1012 |  +11.13  668 |  Syracuse
1694  Eva Wilkerson             =  -0.27      202  |   -1.29 2615 |   +1.02  596 |   -4.55 1824 |  Towson
1695  Seleh Harmon              =  -0.27      217  |   +0.48 1098 |   -0.75 2318 |   +0.58 1404 |  Pepperdine
1696  Angelina Nice             =  -0.27      249  |   -0.94 2377 |   +0.67  869 |   -4.01 1780 |  Radford
1697  Maya Thompson             =  -0.27      132  |   +1.78  354 |   -2.05 2977 |   -6.28 1954 |  New Mexico
1698  Ava Sawi                  =  -0.27      162  |   -0.81 2275 |   +0.53 1010 |   +4.37 1093 |  Furman
1699  Samantha Serrano          =  -0.28      145  |   -0.67 2150 |   +0.39 1136 |   -7.82 2066 |  East Texas A&M
1700  Alaina Dadzie             =  -0.28      106  |   +0.99  726 |   -1.27 2697 |   -0.36 1490 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  NaTallia Urlacher         =  -0.28      207  |   -0.85 2310 |   +0.57  972 |   -9.33 2180 |  Saint Mary's (CA)
1702  Kenleigh Woods            =  -0.28      276  |   -0.69 2169 |   +0.41 1120 |   -0.73 1529 |  Eastern Ky.
1703  Liv Yergensen             =  -0.28      127  |   -1.26 2596 |   +0.98  627 |   -6.91 2004 |  Pacific
1704  Taylor Smith              =  -0.28      286  |   +0.62  995 |   -0.91 2455 |   -0.18 1473 |  Gonzaga
1705  Yaiza Paredes Diaz        =  -0.29      129  |   -0.31 1787 |   +0.02 1514 |   +4.94 1051 |  Southern Ill.
1706  Rylie Whitehair           =  -0.29      121  |   +0.70  928 |   -0.98 2514 |  -10.61 2255 |  UTRGV
1707  Sydney-James Desroches    =  -0.29      215  |   -0.90 2348 |   +0.62  916 |   -0.20 1475 |  ETSU
1708  Chloe Vasquez             =  -0.29      313  |   -0.39 1875 |   +0.10 1453 |   -1.72 1599 |  Iona
1709  Tina Njike                =  -0.29      262  |   -0.46 1949 |   +0.17 1368 |   +2.37 1259 |  Penn
1710  Carla Ramirez             =  -0.30      308  |   -0.86 2313 |   +0.56  987 |   -6.75 1992 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Shakirah Edwards          =  -0.30      221  |   -0.76 2229 |   +0.45 1084 |   -7.88 2071 |  Troy
1712  Chloe Mann                =  -0.30      248  |   -0.44 1930 |   +0.14 1397 |   +1.07 1360 |  Grand Canyon
1713  Tyana Walker              =  -0.31      233  |   -0.13 1612 |   -0.18 1771 |   +1.29 1338 |  Elon
1714  Cece McNair               =  -0.31      158  |   -0.05 1548 |   -0.26 1848 |   -4.02 1781 |  Milwaukee
1715  Paris Lauro               =  -0.31      115  |   +0.41 1151 |   -0.71 2284 |   +1.05 1361 |  Weber St.
1716  Jade Rucker               =  -0.31      121  |   -1.36 2661 |   +1.05  580 |   +5.03 1046 |  Austin Peay
1717  Isobel Bunyan             =  -0.31      100  |   -0.85 2305 |   +0.53 1009 |   -5.92 1929 |  Montana St.
1718  Blayke Brackens           =  -0.32      114  |   -0.49 1974 |   +0.17 1364 |   -7.03 2016 |  East Texas A&M
1719  Jalyn Brown               =  -0.32      222  |   +0.87  796 |   -1.20 2656 |   -1.73 1600 |  UT Arlington
1720  Makayla Presser-Palmer    =  -0.32      210  |   -0.31 1781 |   -0.02 1572 |   -3.38 1723 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Maddie Heiss              =  -0.33      279  |   +0.19 1337 |   -0.52 2095 |   -7.29 2034 |  Wofford
1722  Ella Mahaffey             =  -0.33      162  |   -0.27 1755 |   -0.06 1621 |   -3.17 1710 |  Colgate
1723  Carolina Williams         =  -0.34      248  |   -0.48 1966 |   +0.14 1394 |   +4.03 1123 |  New Hampshire
1724  Chikae Desdunes           =  -0.34      138  |   -1.20 2555 |   +0.86  707 |   +9.28  779 |  Rutgers
1725  Olivia Fleming            =  -0.34      271  |   -0.60 2078 |   +0.26 1269 |   -5.71 1916 |  Lehigh
1726  Katelyn Field             =  -0.34       90  |   +0.22 1311 |   -0.56 2135 |   +2.20 1272 |  Oregon St.
1727  Vivian Onugha             =  -0.34      150  |   -0.56 2044 |   +0.22 1321 |   -6.48 1967 |  Fla. Atlantic
1728  Mia Nicastro              =  -0.34      235  |   +0.09 1421 |   -0.43 2020 |   -2.12 1628 |  Western Ill.
1729  Sydney Mobley             =  -0.34      150  |   -0.10 1590 |   -0.24 1830 |  +13.23  583 |  Ohio St.
1730  Khloe Lemon               =  -0.35      193  |   -0.50 1983 |   +0.15 1386 |   +4.93 1052 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Brenna Burk               =  -0.35      229  |   -0.42 1913 |   +0.07 1479 |  -10.19 2226 |  Little Rock
1732  Makayla Johnson           =  -0.35      248  |   -1.21 2562 |   +0.87  704 |   +1.29 1337 |  George Mason
1733  Rosa Smith                =  -0.35      176  |   -0.85 2302 |   +0.50 1038 |   +0.68 1393 |  UC San Diego
1734  Alexandra Eldredge        =  -0.35      147  |   -1.64 2826 |   +1.29  446 |   +0.37 1423 |  Dartmouth
1735  Paula Pique               =  -0.35      303  |   -0.06 1558 |   -0.29 1887 |   +1.48 1327 |  Cleveland St.
1736  Rezia Castillo            =  -0.35      232  |   -0.29 1770 |   -0.06 1624 |   -4.52 1820 |  East Texas A&M
1737  Stacy Chovino             =  -0.36      235  |   -0.44 1931 |   +0.09 1460 |   +4.10 1117 |  New Mexico St.
1738  Mary Gibbons              =  -0.36      243  |   -0.61 2084 |   +0.25 1280 |   -5.86 1926 |  Navy
1739  Ava Locklear              =  -0.36      270  |   -1.05 2453 |   +0.70  842 |   +3.04 1199 |  NJIT
1740  Destinee Salgado          =  -0.36      119  |   +0.29 1251 |   -0.64 2222 |   -3.40 1728 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Claudia Fiel              =  -0.36      231  |   -0.88 2328 |   +0.52 1020 |   +0.79 1382 |  Iona
1742  Elizabeth Archer          =  -0.36      134  |   +0.49 1086 |   -0.85 2403 |   -5.52 1898 |  American
1743  Sofia Vitucci             =  -0.36      252  |   +1.03  705 |   -1.39 2759 |   -4.54 1823 |  Canisius
1744  Briana Rivera             =  -0.36      261  |   -0.55 2040 |   +0.19 1347 |  -10.37 2235 |  Samford
1745  Quinn Eubank              =  -0.36      288  |   -0.30 1779 |   -0.06 1622 |   -9.54 2189 |  Belmont
1746  Sanai Tyler               =  -0.36      100  |   -0.33 1812 |   -0.04 1591 |   +0.80 1380 |  Monmouth
1747  Alyse Aby                 =  -0.37      157  |   -0.19 1672 |   -0.18 1768 |   -2.64 1671 |  Eastern Wash.
1748  AISSATOU.KEITA            =  -0.37       87  |   -0.68 2154 |   +0.31 1228 |   +2.63 1236 |  New Mexico St.
1749  Finley van Bree           =  -0.37      115  |   -0.25 1735 |   -0.12 1698 |   +4.62 1082 |  Western Caro.
1750  Emilie Brzoňová           =  -0.37      114  |   -0.04 1542 |   -0.33 1931 |   -3.07 1703 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Keyarah Rainey            =  -0.37       88  |   +0.62  998 |   -0.99 2524 |   -3.68 1758 |  Towson
1752  Milagros Morell           =  -0.38      176  |   +0.33 1210 |   -0.70 2274 |   -7.07 2020 |  Oakland
1753  Ava Gugliuzza             =  -0.38      274  |   +0.46 1119 |   -0.83 2385 |   -3.55 1744 |  SIUE
1754  Mikayla Johnson           =  -0.38      127  |   +0.17 1361 |   -0.54 2119 |   +9.15  786 |  UCF
1755  Charlotte Tuhy            =  -0.38      117  |   +0.09 1418 |   -0.47 2058 |   -5.66 1912 |  Stanford
1756  Paige Engels              =  -0.38      133  |   -0.22 1697 |   -0.16 1750 |   -7.63 2052 |  Cornell
1757  Grace Carstensen          =  -0.38      122  |   -1.24 2581 |   +0.85  717 |   -8.04 2082 |  Fla. Atlantic
1758  Bailey Timmons            =  -0.39      210  |   -1.13 2518 |   +0.75  803 |   -1.44 1581 |  Louisiana
1759  Madison Ayers             =  -0.39      230  |   +0.57 1030 |   -0.96 2493 |  -14.49 2469 |  Southeast Mo. St.
1760  Emily Bratton             =  -0.39      189  |   +0.25 1279 |   -0.64 2217 |   -2.41 1653 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Drew Jordon               =  -0.39      144  |   -1.41 2693 |   +1.02  600 |   -7.19 2027 |  New Mexico
1762  Fernanda Ovalle           =  -0.39      235  |   -0.08 1575 |   -0.31 1909 |  -14.11 2444 |  Eastern Mich.
1763  Tamar Bargal              =  -0.39       87  |   -0.12 1609 |   -0.27 1860 |   -7.78 2062 |  San Jose St.
1764  Aisha Dabo                =  -0.39      133  |   -0.53 2010 |   +0.13 1411 |   -1.45 1583 |  Drexel
1765  Jadeah Marshall           =  -0.40      113  |   -0.37 1852 |   -0.03 1584 |   -5.91 1928 |  Buffalo
1766  Chloe Escanillas          =  -0.40      170  |   +0.41 1149 |   -0.81 2364 |   -5.19 1871 |  Marist
1767  Janyah Bohanon            =  -0.40      285  |   +0.47 1101 |   -0.87 2429 |  -16.23 2552 |  Eastern Ill.
1768  Aurelie Vanderstraeten    =  -0.40      151  |   -0.65 2130 |   +0.25 1279 |   -2.25 1636 |  Bowling Green
1769  Clearia Peterson          =  -0.40      112  |   -0.93 2372 |   +0.53 1014 |   +2.15 1278 |  Austin Peay
1770  Caylee Simpson            =  -0.40      139  |   -1.07 2464 |   +0.66  878 |  -13.53 2423 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Alma Rashelbach           =  -0.41      122  |   -1.45 2724 |   +1.05  582 |  -19.68 2695 |  Northern Ky.
1772  Bolanle Yussuf            =  -0.41      108  |   -0.72 2198 |   +0.31 1223 |  +11.17  666 |  BYU
1773  Emma Deste                =  -0.41      106  |   -0.65 2129 |   +0.24 1292 |  -16.84 2575 |  North Ala.
1774  Emma Najjuma              =  -0.41      133  |   -0.36 1844 |   -0.05 1614 |   +1.15 1352 |  Santa Clara
1775  Tali Fa'i                 =  -0.41      119  |   -0.71 2193 |   +0.30 1231 |   +2.74 1224 |  Sacramento St.
1776  Dionne Madjo              =  -0.41      160  |   -0.33 1811 |   -0.09 1653 |   +0.21 1441 |  San Diego St.
1777  Karis Finley              =  -0.41      159  |   -0.76 2231 |   +0.34 1193 |   -5.52 1899 |  Drake
1778  Klarissa Goode            =  -0.42      115  |   +0.39 1156 |   -0.81 2369 |   -3.69 1760 |  Binghamton
1779  Bailey Barnhard           =  -0.42      268  |   -0.11 1604 |   -0.30 1902 |   -1.24 1571 |  San Diego St.
1780  Asa Wolfram               =  -0.42      147  |   -0.32 1794 |   -0.10 1677 |   +1.49 1326 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Tatum Brown               =  -0.42      174  |   +0.23 1304 |   -0.65 2225 |   -3.45 1734 |  Jacksonville
1782  Inieye Oruh               =  -0.42      118  |   -1.00 2422 |   +0.58  963 |   -4.93 1855 |  Seton Hall
1783  Peyton Hoblock            =  -0.42      117  |   -0.86 2318 |   +0.44 1097 |   +0.62 1401 |  Dartmouth
1784  Jada Kennedy              =  -0.42      116  |   +0.97  736 |   -1.39 2761 |   +6.18  966 |  Portland
1785  Nina Horvath              =  -0.43      109  |   -0.82 2282 |   +0.39 1139 |   -4.71 1840 |  East Texas A&M
1786  Audrey Bhesania           =  -0.43      128  |   -0.53 2011 |   +0.10 1455 |  -10.40 2237 |  Saint Mary's (CA)
1787  Sara Lewis                =  -0.43      272  |   +0.27 1263 |   -0.70 2275 |   -1.30 1574 |  George Washington
1788  MADDIE.LEACH              =  -0.43      142  |   -0.26 1743 |   -0.17 1763 |   +4.84 1060 |  James Madison
1789  Aniya Palmer              =  -0.43      127  |   -1.44 2716 |   +1.01  612 |   -9.46 2185 |  Alabama A&M
1790  Jamiria Jones             =  -0.44      205  |   -0.93 2373 |   +0.49 1050 |   +0.48 1414 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Kodee Williams-Sefo       =  -0.44      148  |   -0.56 2047 |   +0.12 1428 |   +2.12 1282 |  Xavier
1792  Sam Wills                 =  -0.44      110  |   -0.03 1530 |   -0.42 2008 |   -4.69 1835 |  Harvard
1793  Kennedy Herrig            =  -0.45       84  |   -0.31 1784 |   -0.14 1725 |   -4.88 1851 |  Western Ill.
1794  Logan Luebbers Palmer     =  -0.45      167  |   -0.06 1559 |   -0.39 1979 |   -5.07 1863 |  Radford
1795  Audreonia Benson          =  -0.45      158  |   -1.22 2566 |   +0.77  777 |   -3.37 1721 |  Arkansas St.
1796  Lina Falk                 =  -0.45      236  |   -1.14 2524 |   +0.69  852 |   +0.11 1458 |  Pepperdine
1797  Charish Thompson          =  -0.45      190  |   -0.51 1997 |   +0.06 1483 |   -3.41 1729 |  Charlotte
1798  Amiyah Buchanan           =  -0.45      160  |   +0.21 1319 |   -0.66 2240 |  -14.31 2456 |  Southern Ind.
1799  Denver Carlton            =  -0.45      174  |   -0.24 1722 |   -0.21 1806 |   +1.25 1340 |  William & Mary
1800  Noa Lopez Tallon          =  -0.45      183  |   -0.35 1832 |   -0.11 1682 |   -3.62 1751 |  UAlbany


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Alayna Kraus              =  -0.46      167  |   -0.38 1861 |   -0.08 1639 |   -1.41 1579 |  San Diego St.
1802  Sarah Miller              =  -0.46      147  |   -0.96 2388 |   +0.50 1034 |   -1.11 1563 |  UC Irvine
1803  D'Asia Thomas-Harris      =  -0.46      221  |   -0.26 1742 |   -0.20 1794 |   +8.79  803 |  Arkansas
1804  Constanza Aravena         =  -0.46      145  |   -0.47 1964 |   +0.01 1533 |   -7.31 2036 |  Valparaiso
1805  Antil Snoddy              =  -0.46      109  |   -0.51 1996 |   +0.05 1499 |   +2.74 1225 |  Missouri St.
1806  Mya Wardle                =  -0.46      342  |   -1.16 2535 |   +0.70  841 |   -2.34 1645 |  Bradley
1807  Ofek Talker               =  -0.47      128  |   +0.17 1353 |   -0.64 2218 |   +5.65  997 |  DePaul
1808  Allie Roden               =  -0.47       87  |   +0.07 1433 |   -0.54 2115 |   +5.41 1014 |  Colorado St.
1809  Abigail Holtman           =  -0.47      244  |   -0.57 2056 |   +0.10 1451 |   +1.18 1350 |  Mercer
1810  Olivia Kulyk              =  -0.47      162  |   -0.91 2351 |   +0.44 1095 |   -5.08 1865 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Jaida Mcdonald            =  -0.47      137  |   -1.08 2472 |   +0.61  926 |   -8.28 2098 |  Old Dominion
1812  Alex Covill               =  -0.47      185  |   -0.62 2095 |   +0.14 1392 |   -7.77 2060 |  Washington St.
1813  Liz Freihofer             =  -0.48      316  |   -0.69 2171 |   +0.22 1318 |   -0.66 1520 |  Eastern Ky.
1814  Carsyn Swaney             =  -0.48      169  |   -0.42 1915 |   -0.06 1616 |   -3.45 1735 |  Middle Tenn.
1815  Tegan Young               =  -0.48      122  |   -0.15 1633 |   -0.33 1929 |   -3.64 1753 |  UC Davis
1816  Maren Schmotzer           =  -0.48      159  |   -0.85 2301 |   +0.37 1163 |  -11.62 2311 |  UNI
1817  Maria Mejia               =  -0.48      101  |   -0.46 1948 |   -0.02 1573 |  -12.97 2393 |  UC Riverside
1818  Lexi Carlsen              =  -0.48      192  |   +0.67  952 |   -1.15 2629 |   -8.24 2094 |  Drake
1819  Paula Lopez               =  -0.48      354  |   -0.08 1569 |   -0.40 1998 |   -3.32 1718 |  Detroit Mercy
1820  Emerald Parker            =  -0.48      222  |   -0.59 2069 |   +0.11 1441 |  +10.09  716 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Jada Graves               =  -0.48      141  |   -1.27 2602 |   +0.79  765 |  -11.46 2301 |  Lamar University
1822  Madilyn Dogs              =  -0.48      210  |   -1.24 2583 |   +0.76  799 |   +1.57 1315 |  NJIT
1823  Halle Dolliver            =  -0.48      254  |   +0.75  890 |   -1.24 2677 |   -6.79 1996 |  Omaha
1824  Ella Wickstrom            =  -0.48      198  |   -0.08 1572 |   -0.40 1996 |   -6.26 1952 |  Buffalo
1825  Hannah Coons              =  -0.49      148  |   +0.67  948 |   -1.16 2634 |  -17.54 2599 |  Oral Roberts
1826  Zaniah Zellous            =  -0.49       86  |   -0.40 1884 |   -0.09 1663 |   -8.84 2143 |  East Carolina
1827  Charlotte Abraham         =  -0.49      228  |   -0.43 1922 |   -0.06 1625 |   -6.53 1971 |  Washington St.
1828  Helena Danielewicz        =  -0.49      181  |   -0.02 1527 |   -0.47 2059 |   +4.49 1087 |  Wake Forest
1829  Elyse MacDonough          =  -0.49      215  |   -0.62 2097 |   +0.13 1418 |   +0.50 1411 |  St. Bonaventure
1830  Emory Klatt               =  -0.50      202  |   +0.67  955 |   -1.16 2635 |  -11.82 2326 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Gracie Gallegos           =  -0.50      243  |   -0.49 1977 |   -0.01 1563 |   +0.31 1434 |  UC Irvine
1832  Nalyce Dudley             =  -0.50      253  |   -1.20 2556 |   +0.70  838 |   -9.05 2157 |  Sacred Heart
1833  Casey Vyverman            =  -0.50      172  |   -1.00 2418 |   +0.50 1041 |   -3.11 1707 |  Western Mich.
1834  JoJo Nworie               =  -0.50      164  |   -0.29 1763 |   -0.21 1807 |  -11.64 2314 |  Pacific
1835  Jacei Denley              =  -0.50      226  |   -0.64 2110 |   +0.13 1407 |   -7.89 2072 |  Lamar University
1836  Chanel Ndi                =  -0.51       97  |   -0.11 1599 |   -0.40 1988 |   -8.40 2109 |  Col. of Charleston
1837  Jada Leonard              =  -0.51      142  |   -0.42 1909 |   -0.09 1660 |   -1.15 1565 |  Youngstown St.
1838  Madison Carlton           =  -0.51      176  |   +0.12 1396 |   -0.63 2207 |  +10.04  719 |  Houston
1839  Ally Pape                 =  -0.51      142  |   -0.88 2329 |   +0.36 1167 |   -7.17 2024 |  Cornell
1840  Sophia Loden              =  -0.51      193  |   +0.14 1377 |   -0.66 2237 |  -15.32 2513 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Linda Amaning             =  -0.51      144  |   -0.52 2009 |   +0.01 1535 |   -6.12 1944 |  Central Ark.
1842  Dora Kastl                =  -0.51      157  |   -0.20 1679 |   -0.31 1912 |   -2.63 1670 |  Yale
1843  Kendall Barnes            =  -0.52      110  |   -0.47 1962 |   -0.04 1597 |   -5.50 1895 |  Milwaukee
1844  Sophi Hutchison           =  -0.52      104  |   -1.08 2471 |   +0.56  986 |   -7.90 2074 |  La Salle
1845  Shyla Montgomery          =  -0.52      270  |   -1.12 2512 |   +0.61  925 |   -0.15 1470 |  UAlbany
1846  Esther Kursite            =  -0.52      171  |   -0.66 2139 |   +0.14 1395 |   -8.66 2126 |  South Alabama
1847  Jarahle Daniels           =  -0.52      188  |   -0.90 2343 |   +0.38 1149 |   -1.15 1564 |  Bethune-Cookman
1848  Sophia LeGoullon          =  -0.52       83  |   -0.65 2135 |   +0.13 1413 |   -2.41 1654 |  William & Mary
1849  Dagny Slomack             =  -0.52      167  |   +0.02 1492 |   -0.54 2116 |   +6.82  918 |  UMBC
1850  Charia Smith              =  -0.53      291  |   +0.61 1002 |   -1.13 2618 |   -1.19 1568 |  Bradley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Millie Perry              =  -0.53      121  |   +0.08 1430 |   -0.61 2180 |   -2.73 1677 |  Rider
1852  Elizabeth Lavoie          =  -0.53      117  |   -0.38 1870 |   -0.15 1737 |   -0.33 1489 |  New Hampshire
1853  Kirsten Lewis-Williams    =  -0.53      272  |   -0.38 1868 |   -0.15 1742 |   -1.01 1547 |  Eastern Ky.
1854  Cora Olsen                =  -0.54      147  |   -1.00 2419 |   +0.46 1072 |   -6.38 1961 |  Omaha
1855  Kylie Marshall            =  -0.54      158  |   -1.12 2503 |   +0.58  967 |   +7.14  900 |  Southern Miss.
1856  Zahra King                =  -0.54      247  |   -0.53 2018 |   -0.01 1561 |   +3.73 1152 |  SMU
1857  Vanessa Sepulveda         =  -0.54      149  |   -0.68 2153 |   +0.14 1402 |   -6.98 2011 |  Old Dominion
1858  Neso Anisiobi             =  -0.55      186  |   +0.05 1454 |   -0.60 2168 |  -11.22 2288 |  Little Rock
1859  Anya George               =  -0.55      212  |   -1.12 2510 |   +0.57  976 |  -18.91 2667 |  Coppin St.
1860  Brooklyn Hall             =  -0.55      215  |   -0.23 1705 |   -0.32 1924 |   -2.24 1635 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Alex Pirog                =  -0.55      130  |   -0.60 2076 |   +0.05 1498 |   -8.25 2095 |  Northern Colo.
1862  Justine Mouyokolo         =  -0.55      102  |   +0.20 1327 |   -0.75 2321 |   +3.26 1182 |  New Mexico St.
1863  Izzy Pugh                 =  -0.55      208  |   +0.32 1222 |   -0.87 2420 |   -4.64 1831 |  Milwaukee
1864  Erin Sellers              =  -0.55      145  |   -0.18 1659 |   -0.38 1973 |   -4.82 1849 |  Seattle U
1865  Addison Godby             =  -0.55      191  |   -1.36 2659 |   +0.81  754 |  -13.13 2403 |  Stetson
1866  Osadebamwen Igbinedion Om =  -0.55      182  |   -0.81 2277 |   +0.26 1270 |   -9.54 2190 |  Valparaiso
1867  Kali Fortson              =  -0.55       83  |   -1.87 2908 |   +1.31  438 |   -6.75 1991 |  Bradley
1868  Elle Blatchford           =  -0.55      187  |   +0.31 1232 |   -0.86 2412 |   -3.96 1777 |  North Florida
1869  Hannah Griffin            =  -0.56      280  |   +0.81  847 |   -1.37 2747 |   -6.72 1987 |  Holy Cross
1870  Giselle Grant             =  -0.56      154  |   -1.41 2699 |   +0.86  713 |   -4.17 1794 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Meghan Murray             =  -0.56      214  |   +0.82  838 |   -1.38 2752 |   +0.40 1421 |  Robert Morris
1872  Lianna Baxter             =  -0.56      164  |   -0.99 2416 |   +0.43 1099 |   -4.03 1783 |  Oakland
1873  Isabella Miljkovic        =  -0.56       82  |   -0.50 1982 |   -0.07 1632 |   -5.31 1879 |  Western Mich.
1874  Tatiana Collazo           =  -0.57      132  |   -1.26 2599 |   +0.70  840 |   -2.05 1622 |  UTEP
1875  Promise Njoku             =  -0.57      103  |   -1.78 2883 |   +1.21  483 |   +2.72 1226 |  UNCW
1876  KK Brodie                 =  -0.57      206  |   -0.85 2303 |   +0.28 1251 |  -11.46 2302 |  Belmont
1877  Alanna Tatum              =  -0.57      115  |   -1.39 2682 |   +0.82  747 |   -4.37 1809 |  ETSU
1878  Olivia Moore              =  -0.57      171  |   +0.33 1206 |   -0.90 2448 |  -16.89 2578 |  Northern Ariz.
1879  Da’Nae Jefferson          =  -0.57       93  |   -0.46 1944 |   -0.11 1684 |   -9.09 2161 |  Northern Colo.
1880  Keandra Koorits           =  -0.57      157  |   -0.00 1506 |   -0.57 2145 |   -0.79 1534 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Alena Fusetti             =  -0.57      177  |   -0.29 1771 |   -0.27 1864 |   -6.22 1950 |  Mercyhurst
1882  Laila Abdurraqib          =  -0.57      190  |   +0.46 1115 |   -1.04 2558 |   -7.67 2054 |  New Mexico
1883  Sophia Rampulla           =  -0.58       97  |   +0.19 1334 |   -0.77 2339 |   -5.84 1923 |  Milwaukee
1884  Britiya Curtis            =  -0.58      295  |   -0.59 2070 |   +0.01 1530 |   -2.77 1681 |  Nicholls
1885  Gabby Scott               =  -0.58      101  |   +0.77  879 |   -1.35 2738 |   +1.10 1358 |  UMBC
1886  Deborah Orianegbena       =  -0.58      258  |   +0.60 1004 |   -1.18 2643 |   -9.08 2159 |  South Alabama
1887  Caitlyn Jones             =  -0.58      433  |   +0.60 1012 |   -1.18 2641 |   +6.62  929 |  UCF
1888  Kyara Champagne           =  -0.58      141  |   +0.14 1379 |   -0.73 2294 |  -23.79 2826 |  Chicago St.
1889  Teriyah McFadden          =  -0.58      248  |   -1.72 2858 |   +1.14  531 |  -13.66 2427 |  LIU
1890  Colleen Phiri             =  -0.58      253  |   -0.74 2215 |   +0.15 1381 |   -6.45 1966 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Maria Messling            =  -0.59      172  |   +0.09 1422 |   -0.67 2251 |   -3.11 1706 |  Western Ill.
1892  Elizabeth Abiara          =  -0.59      172  |   +0.28 1259 |   -0.87 2424 |   +3.35 1176 |  Sacramento St.
1893  Felicia Jacobs            =  -0.59      163  |   -1.55 2781 |   +0.96  643 |   -5.05 1861 |  Hofstra
1894  Lilli Barnes              =  -0.59      262  |   +0.49 1082 |   -1.08 2586 |   -9.62 2195 |  Ball St.
1895  Helen Holley              =  -0.59      146  |   -0.06 1562 |   -0.52 2097 |  -13.35 2412 |  Ball St.
1896  Sophia Pearl              =  -0.59      259  |   +0.67  949 |   -1.26 2695 |   +3.91 1132 |  Furman
1897  Ify Nwaobi                =  -0.59      172  |   -0.81 2280 |   +0.23 1309 |   -4.94 1857 |  Liberty
1898  Kennedy Lee               =  -0.59      172  |   -1.02 2434 |   +0.43 1104 |   -2.52 1659 |  San Diego St.
1899  Aaryn Battle              =  -0.59      214  |   -1.43 2712 |   +0.84  729 |   -9.08 2160 |  Hampton
1900  Leah Crosby               =  -0.60      301  |   -0.83 2289 |   +0.23 1307 |  -11.68 2315 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Aeris Macon               =  -0.60      152  |   -0.71 2189 |   +0.11 1440 |  -10.11 2219 |  Grambling
1902  Mia Hammonds              =  -0.60      208  |   -0.58 2065 |   -0.02 1569 |   -4.01 1779 |  UTSA
1903  Jessie Joaquim            =  -0.60      251  |   -1.09 2479 |   +0.49 1054 |   -9.62 2194 |  Akron
1904  Ava Markowski             =  -0.60      198  |   -0.35 1841 |   -0.25 1840 |   -7.07 2019 |  Omaha
1905  Dylan Philip              =  -0.61      111  |   -0.75 2226 |   +0.15 1388 |  -10.16 2223 |  Montana St.
1906  Anja Djukic               =  -0.61      181  |   -0.65 2131 |   +0.05 1501 |   -4.50 1818 |  Coastal Carolina
1907  Malaya Jones              =  -0.61      289  |   -1.11 2494 |   +0.50 1040 |   -2.16 1630 |  Louisiana
1908  Sophie Sene               =  -0.61      103  |   -0.97 2397 |   +0.36 1176 |   +5.21 1033 |  Colorado St.
1909  Kate Holmquist            =  -0.61       86  |   -0.79 2257 |   +0.18 1358 |   -8.47 2115 |  Montana
1910  Madison Ohm               =  -0.62      283  |   +0.15 1373 |   -0.77 2336 |   -6.05 1938 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Janie Bachmann            =  -0.62      246  |   -0.71 2185 |   +0.09 1462 |   -7.35 2038 |  Holy Cross
1912  Noelle Anthon             =  -0.62       82  |   -0.63 2104 |   +0.01 1544 |   +0.43 1419 |  Marquette
1913  Cheyanne Kemp             =  -0.62      139  |   -0.33 1814 |   -0.29 1883 |   -5.16 1868 |  Central Ark.
1914  Makiah Asidanya           =  -0.62      110  |   -0.87 2325 |   +0.25 1283 |   -3.59 1748 |  UC Irvine
1915  Myah Hazelton             =  -0.62      130  |   -1.36 2663 |   +0.74  810 |   +8.26  825 |  Rice
1916  Ma'Riya Vincent           =  -0.63      250  |   -0.52 1999 |   -0.11 1688 |   -5.61 1906 |  Wichita St.
1917  Nuria Mucongo             =  -0.63       96  |   -0.97 2395 |   +0.34 1195 |  -11.70 2319 |  ULM
1918  Jasmine Nivar             =  -0.63      155  |   -0.71 2184 |   +0.08 1475 |   +3.84 1141 |  Florida St.
1919  London Harvey             =  -0.63      162  |   -1.46 2737 |   +0.83  734 |   -6.99 2012 |  Longwood
1920  Kyaija Stewart            =  -0.63      113  |   -0.55 2042 |   -0.08 1638 |  -14.29 2455 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Justus Fitzgerald         =  -0.63      111  |   -0.77 2237 |   +0.14 1398 |   -7.83 2067 |  Hampton
1922  Mia Moore                 =  -0.63      158  |   -2.16 2989 |   +1.52  349 |   -9.88 2207 |  Queens (NC)
1923  Dylan Mogel               =  -0.64       83  |   -0.15 1630 |   -0.49 2068 |   -0.90 1539 |  Seattle U
1924  Maia Rhay                 =  -0.64      103  |   -0.24 1719 |   -0.40 1992 |  -11.62 2312 |  Utah Tech
1925  Kayden Clark              =  -0.64      187  |   +0.24 1293 |   -0.87 2433 |  -12.41 2359 |  Le Moyne
1926  Amy Jakpa                 =  -0.64      140  |   -1.03 2437 |   +0.39 1143 |   -8.28 2097 |  UNC Greensboro
1927  Lexi Sepulveda            =  -0.64      166  |   -0.43 1919 |   -0.22 1811 |  -14.57 2473 |  Southern Ind.
1928  Alisha Murray             =  -0.64      155  |   -1.10 2485 |   +0.46 1081 |  -13.42 2415 |  Alabama A&M
1929  Keke Butler               =  -0.65      158  |   -1.10 2490 |   +0.46 1082 |   -7.51 2045 |  Fla. Atlantic
1930  Alli Carlson              =  -0.65      207  |   -1.85 2903 |   +1.20  488 |   -3.89 1772 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Ni'Rah Clark              =  -0.65      119  |   -0.23 1708 |   -0.42 2016 |  -11.68 2317 |  Eastern Mich.
1932  McKenna Johnson           =  -0.65       89  |   -0.74 2212 |   +0.09 1464 |   -6.68 1982 |  North Dakota St.
1933  Kearra Jones              =  -0.65      172  |   -0.52 2005 |   -0.13 1709 |   -2.66 1673 |  Howard
1934  Lanelle Wright            =  -0.66      163  |   -0.22 1701 |   -0.43 2024 |   -0.59 1514 |  Grand Canyon
1935  Meghan Gentile            =  -0.66      232  |   +0.44 1133 |   -1.09 2592 |   +1.43 1332 |  West Ga.
1936  Nia Coleman               =  -0.66      253  |   +0.30 1239 |   -0.96 2492 |  -11.89 2330 |  West Florida
1937  Kali Barrett              =  -0.66       94  |   -1.19 2548 |   +0.52 1016 |   -1.04 1556 |  Cincinnati
1938  Melissa Odom              =  -0.66      125  |   -0.30 1773 |   -0.37 1962 |   +5.36 1022 |  Florida St.
1939  Anaya Karriem             =  -0.67      138  |   -0.64 2112 |   -0.03 1582 |  -14.27 2453 |  N.C. A&T
1940  Mackenzie Blackford       =  -0.67      259  |   -0.50 1989 |   -0.17 1761 |   -1.53 1588 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Erica Carr                =  -0.67      176  |   -0.17 1652 |   -0.50 2072 |  -19.56 2690 |  Northwestern St.
1942  Sahnya Jah                =  -0.67      155  |   -0.63 2106 |   -0.04 1599 |   -3.07 1702 |  Cincinnati
1943  Anilys Rolon              =  -0.68      172  |   -0.65 2126 |   -0.03 1583 |   -5.70 1915 |  Col. of Charleston
1944  Julia Hall                =  -0.68      222  |   -0.02 1524 |   -0.66 2239 |   -2.57 1662 |  IU Indy
1945  Mia Galbraith             =  -0.68      148  |   -0.13 1618 |   -0.55 2120 |   -8.14 2086 |  Northern Colo.
1946  Grace O'Gara              =  -0.68      308  |   +0.41 1148 |   -1.09 2590 |   +2.16 1273 |  West Ga.
1947  Karma Wynn                =  -0.68      159  |   -0.32 1798 |   -0.36 1958 |  -17.91 2617 |  Northwestern St.
1948  Tkiyah Nelson             =  -0.68      272  |   +0.06 1443 |   -0.75 2315 |   +2.97 1204 |  Southern Ill.
1949  Jaeda Wilson              =  -0.69      175  |   +0.01 1495 |   -0.70 2269 |   -4.24 1800 |  George Washington
1950  Jermesha Frierson         =  -0.69      258  |   -0.67 2148 |   -0.02 1571 |   -2.97 1694 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Avery Cooper              =  -0.69       83  |   +0.32 1215 |   -1.01 2533 |   -5.34 1882 |  Creighton
1952  Isa Grant                 =  -0.69      113  |   +0.65  972 |   -1.34 2729 |   -8.52 2117 |  Navy
1953  Rita Gomes                =  -0.69      102  |   -0.07 1565 |   -0.62 2197 |   -8.55 2118 |  Milwaukee
1954  Amy Kurkowski             =  -0.69      204  |   -0.75 2224 |   +0.06 1490 |   -9.06 2158 |  North Ala.
1955  Isabella Ragone           =  -0.69       91  |   -0.05 1546 |   -0.65 2226 |  +13.70  568 |  Notre Dame
1956  Amina Traore              =  -0.69      244  |   +0.20 1333 |   -0.89 2442 |   -2.59 1664 |  Marquette
1957  Zaviyana Madison          =  -0.70      174  |   -0.91 2350 |   +0.21 1325 |   -8.81 2138 |  UIW
1958  Terryauna Griffin         =  -0.70       86  |   -0.53 2020 |   -0.16 1751 |   -4.51 1819 |  UAB
1959  Sa'lah Hemingway          =  -0.70      188  |   -0.08 1570 |   -0.62 2202 |   -2.35 1646 |  Howard
1960  Jenna Twedt               =  -0.70      164  |   +0.40 1154 |   -1.10 2597 |  -16.57 2567 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Kailah Correa             =  -0.70      123  |   -0.78 2246 |   +0.08 1470 |   -0.25 1481 |  Monmouth
1962  Maiesha Washington        =  -0.70      195  |   -1.09 2482 |   +0.39 1134 |   -0.59 1513 |  Missouri St.
1963  Helena Keane              =  -0.70      122  |   -0.77 2239 |   +0.07 1480 |   -3.08 1704 |  Yale
1964  Cristina Sánchez Cerqueir =  -0.70      208  |   -1.34 2647 |   +0.64  891 |  -11.46 2303 |  San Jose St.
1965  Ella Kreuzer              =  -0.71      209  |   +0.06 1447 |   -0.77 2334 |   -3.78 1766 |  Bucknell
1966  Miriam Diala              =  -0.71       88  |   +0.57 1034 |   -1.27 2701 |   -9.58 2193 |  Toledo
1967  Colleena Bryant           =  -0.71      127  |   +0.71  922 |   -1.41 2765 |   -6.89 2002 |  Detroit Mercy
1968  Kinley Paterson           =  -0.71      127  |   -0.18 1665 |   -0.53 2104 |   -2.39 1651 |  USC Upstate
1969  Zoey Rixter               =  -0.71      164  |   -1.24 2586 |   +0.53 1011 |  -10.32 2232 |  Hampton
1970  Amany Lopez               =  -0.71      105  |   -1.01 2427 |   +0.30 1234 |  -11.43 2299 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Breah Franks              =  -0.71       97  |   -0.99 2409 |   +0.28 1254 |  -12.00 2334 |  Queens (NC)
1972  Alena Cofield             =  -0.71      129  |   -0.27 1748 |   -0.45 2037 |   -4.37 1810 |  Rider
1973  Lauren Wright             =  -0.71      159  |   -0.93 2366 |   +0.21 1327 |   -5.70 1914 |  American
1974  Kamryn Kitchen            =  -0.72      219  |   +0.64  979 |   -1.36 2743 |   -2.76 1679 |  Coastal Carolina
1975  Payton Rechlicz           =  -0.72      322  |   -0.11 1595 |   -0.61 2184 |   -4.36 1808 |  Milwaukee
1976  Sira Diarra               =  -0.72       92  |   -0.95 2384 |   +0.23 1304 |   -2.82 1686 |  Robert Morris
1977  N'na Konate               =  -0.73      117  |   -0.25 1726 |   -0.48 2063 |   -4.57 1825 |  George Washington
1978  Ashlynn Chlarson          =  -0.73      135  |   -0.23 1709 |   -0.50 2074 |   +0.15 1450 |  Grand Canyon
1979  Ineivi Plata              =  -0.73      209  |   -0.40 1894 |   -0.33 1934 |  -17.74 2609 |  Saint Peter's
1980  Jade Crook                =  -0.73      169  |   -0.39 1874 |   -0.35 1946 |   +8.02  841 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Olivia Smith              =  -0.73      251  |   -0.81 2279 |   +0.08 1471 |   -2.43 1655 |  IU Indy
1982  MELONEY.THAMES            =  -0.74      191  |   +0.05 1451 |   -0.79 2350 |   +6.08  972 |  Southern Miss.
1983  Nika Lokica               =  -0.74      298  |   +0.81  850 |   -1.55 2832 |   -2.80 1684 |  Purdue Fort Wayne
1984  Molly Joyce               =  -0.74      260  |   -0.74 2220 |   +0.00 1549 |   +2.87 1211 |  South Dakota
1985  Madison Davis             =  -0.75      212  |   +0.10 1410 |   -0.85 2402 |   -2.33 1644 |  Western Ill.
1986  Aubrey Cook               =  -0.75       92  |   -1.08 2474 |   +0.34 1205 |  -14.44 2464 |  Utah Tech
1987  Skyla Tuthill             =  -0.75      241  |   -0.46 1943 |   -0.29 1890 |   -7.10 2022 |  Fla. Atlantic
1988  Cam Ward                  =  -0.75      170  |   +0.55 1049 |   -1.29 2710 |  -10.05 2216 |  Jacksonville St.
1989  Amor Harris               =  -0.75      139  |   -0.29 1769 |   -0.45 2047 |   -3.74 1763 |  George Washington
1990  Cloe Vecina               =  -0.75      258  |   +0.01 1502 |   -0.76 2326 |   -2.44 1656 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Precious Omoshola         =  -0.75      138  |   -0.63 2102 |   -0.13 1705 |   -4.32 1806 |  Fordham
1992  Maeve McErlane            =  -0.75       91  |   -0.38 1864 |   -0.37 1972 |   +4.46 1090 |  Colorado
1993  Allyson Ferguson          =  -0.75      132  |   -1.51 2758 |   +0.76  793 |   -5.62 1908 |  Arkansas St.
1994  Sa'Mahn Johnson           =  -0.75      207  |   +0.65  966 |   -1.41 2763 |   -5.44 1891 |  NIU
1995  A'Maya Holton             =  -0.75      199  |   -0.51 1994 |   -0.25 1836 |   -9.77 2199 |  UIW
1996  Alexis Riggs              =  -0.75      136  |   -0.61 2094 |   -0.14 1727 |   -2.58 1663 |  VCU
1997  Christa Ramos             =  -0.75       89  |   -0.36 1843 |   -0.40 1991 |  -14.42 2463 |  Central Conn. St.
1998  Zeynep Ozel               =  -0.76      226  |   -0.63 2105 |   -0.13 1707 |   -0.42 1497 |  Dartmouth
1999  Gabriella Morales         =  -0.76      114  |   -0.55 2041 |   -0.20 1796 |  -10.82 2264 |  Jacksonville St.
2000  Aniya Hubbard             =  -0.76      253  |   -0.32 1799 |   -0.44 2029 |   -9.26 2175 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Jada Cook                 =  -0.76      151  |   +0.06 1445 |   -0.82 2378 |   -3.17 1709 |  Stony Brook
2002  Micaela Carter            =  -0.76      301  |   +0.36 1187 |   -1.12 2607 |   -9.94 2211 |  Kansas City
2003  Alanna Neale              =  -0.76      291  |   -0.01 1519 |   -0.75 2319 |   -2.38 1649 |  Seattle U
2004  Fabiana Poindujour        =  -0.76      236  |   -0.45 1939 |   -0.31 1911 |   -8.90 2147 |  LIU
2005  Ella Corry                =  -0.76      291  |   +0.47 1110 |   -1.23 2672 |   -7.20 2029 |  Buffalo
2006  Jada Mills                =  -0.76      127  |   -0.94 2375 |   +0.17 1361 |  -17.91 2618 |  Saint Peter's
2007  Rory Conboy               =  -0.76       94  |   -0.21 1691 |   -0.55 2122 |   -8.57 2123 |  SIUE
2008  Molly O'Riordan           =  -0.77      251  |   -0.91 2353 |   +0.15 1389 |   -2.64 1672 |  Dayton
2009  Ny'Keria Flowers          =  -0.77      103  |   +0.18 1343 |   -0.95 2482 |  -14.89 2492 |  Alabama St.
2010  SAMIAH.PUCKETT            =  -0.77       99  |   -0.44 1933 |   -0.33 1926 |  -10.69 2260 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Nia Chima                 =  -0.77      203  |   -0.68 2159 |   -0.09 1657 |   +1.87 1303 |  UMass Lowell
2012  Sophia Dignadice          =  -0.77       91  |   +0.42 1143 |   -1.19 2652 |  -12.30 2352 |  CSUN
2013  Danielle Bennett          =  -0.77      126  |   -0.50 1985 |   -0.28 1866 |   -4.22 1799 |  Nicholls
2014  Elise Hill                =  -0.77      171  |   -1.71 2849 |   +0.93  655 |   +0.32 1429 |  SMU
2015  Avery Gordon              =  -0.78      149  |   -0.32 1806 |   -0.45 2046 |   +0.56 1408 |  Purdue
2016  Cameron McNamara          =  -0.78      199  |   -0.65 2128 |   -0.13 1716 |   +2.92 1207 |  Bryant
2017  Amiyah Donaldson          =  -0.78      114  |   -1.44 2720 |   +0.66  880 |   -8.89 2145 |  Hampton
2018  Mariah Sain               =  -0.78      259  |   -0.38 1866 |   -0.40 1997 |   -3.49 1739 |  Charlotte
2019  Zy Thompson               =  -0.79       92  |   -0.42 1911 |   -0.37 1966 |   -5.42 1890 |  McNeese
2020  Hannah Moss               =  -0.79      147  |   +0.06 1449 |   -0.85 2399 |   +3.28 1180 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Amina Gray                =  -0.79      311  |   -0.67 2144 |   -0.12 1701 |   -2.62 1668 |  Arkansas St.
2022  Maria Anais Rodriguez     =  -0.79      197  |   -0.69 2163 |   -0.10 1679 |   -0.39 1494 |  Xavier
2023  Laura Molnárová           =  -0.79      115  |   +0.34 1202 |   -1.13 2616 |  -18.98 2669 |  LIU
2024  Lydia Cajuste             =  -0.79      142  |   -0.24 1716 |   -0.56 2131 |   -8.76 2135 |  SFA
2025  Nora Ezike                =  -0.80      278  |   +0.17 1359 |   -0.97 2502 |   -6.65 1978 |  Stanford
2026  Tracey Bershers           =  -0.81      158  |   -0.13 1615 |   -0.68 2254 |  -10.03 2214 |  Kennesaw St.
2027  Genevive Wedemeyer        =  -0.81      169  |   -0.57 2055 |   -0.24 1829 |   +1.86 1304 |  Bryant
2028  Lucia Moreno              =  -0.81       95  |   -0.90 2342 |   +0.09 1459 |  -15.91 2532 |  UC Riverside
2029  Indya Davis               =  -0.81      215  |   -1.22 2569 |   +0.41 1125 |  -20.91 2740 |  Central Mich.
2030  Colleen Besachio          =  -0.81      131  |   -0.35 1831 |   -0.46 2053 |   -4.57 1826 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Jaida Redwine             =  -0.81      240  |   -1.26 2597 |   +0.45 1090 |   -9.56 2191 |  South Alabama
2032  LaReesha Cawthorn         =  -0.82      198  |   +0.28 1253 |   -1.10 2598 |   -8.91 2149 |  Tennessee Tech
2033  Denver Anderson           =  -0.82      160  |   -1.45 2727 |   +0.63  901 |   -4.25 1801 |  Southern Utah
2034  Aina Grane Torres         =  -0.82      177  |   -1.18 2545 |   +0.36 1168 |   -8.75 2134 |  Boston U.
2035  Taylor Derkack            =  -0.82      128  |   +0.12 1397 |   -0.94 2480 |   -6.52 1969 |  Massachusetts
2036  Kiara Croskey             =  -0.82      160  |   -1.59 2806 |   +0.76  792 |   +1.79 1307 |  Austin Peay
2037  CJ Wilson                 =  -0.83      305  |   -0.85 2300 |   +0.02 1519 |   -9.00 2154 |  South Alabama
2038  Peyton Hill               =  -0.83      278  |   +0.30 1240 |   -1.12 2613 |  -14.64 2477 |  Eastern Mich.
2039  Mackenzie Mori            =  -0.83       81  |   -0.83 2291 |   -0.00 1553 |  -14.22 2451 |  Maine
2040  Ava Marr                  =  -0.83      188  |   -0.17 1648 |   -0.66 2242 |   +5.45 1011 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Kaylea Lacey              =  -0.83      238  |   -0.25 1731 |   -0.58 2153 |   -5.35 1883 |  Wichita St.
2042  Jana Falsdottir           =  -0.83      218  |   -0.07 1563 |   -0.77 2333 |   -6.43 1964 |  Cal St. Fullerton
2043  Lexi Blue                 =  -0.83      230  |   +0.02 1483 |   -0.85 2408 |   +0.35 1428 |  Northwestern
2044  Rose Azmoudeh             =  -0.84      231  |   -0.34 1820 |   -0.50 2073 |   -8.30 2100 |  Boston U.
2045  Destiny Macharia          =  -0.84      103  |   -0.52 2007 |   -0.32 1919 |  +10.76  688 |  Butler
2046  Emilie Beggs              =  -0.84       99  |   +0.49 1088 |   -1.33 2728 |   +0.41 1420 |  San Francisco
2047  Braylee Winfrey           =  -0.84      198  |   -0.02 1526 |   -0.83 2382 |   -8.74 2132 |  SFA
2048  Karsyn Norman             =  -0.85      301  |   +0.23 1301 |   -1.08 2581 |  -12.26 2348 |  Ball St.
2049  Reagan Jackson            =  -0.85      166  |   -0.70 2179 |   -0.15 1739 |   -1.02 1550 |  Cincinnati
2050  Olivia Stephens           =  -0.85       83  |   -0.09 1584 |   -0.76 2328 |   -8.08 2085 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Olivia Flynn              =  -0.85      172  |   +0.21 1318 |   -1.06 2575 |   -2.32 1642 |  IU Indy
2052  Chloe Parker              =  -0.85       92  |   -0.40 1889 |   -0.45 2045 |   -5.67 1913 |  Air Force
2053  Jayla Williams            =  -0.85      121  |   -1.15 2531 |   +0.29 1237 |   -6.03 1935 |  Creighton
2054  Nicole Melious            =  -0.85      355  |   +0.66  960 |   -1.52 2814 |   -0.31 1486 |  Siena
2055  Abbie Boutilier           =  -0.86      190  |   -2.02 2951 |   +1.16  515 |  -18.45 2638 |  Eastern Ill.
2056  Leyocha Marigney          =  -0.86      126  |   -1.34 2645 |   +0.48 1061 |   -8.29 2099 |  Marshall
2057  Kayanna Cox               =  -0.86      197  |   -0.24 1723 |   -0.62 2189 |   -8.27 2096 |  UIW
2058  Ari Turla                 =  -0.86       97  |   +0.04 1468 |   -0.90 2447 |  -10.62 2256 |  FGCU
2059  Aiyanna Culver            =  -0.86      114  |   +0.01 1497 |   -0.87 2426 |   -8.37 2104 |  ULM
2060  Otaifo Esenabhalu         =  -0.86      183  |   -0.83 2294 |   -0.03 1586 |   +1.60 1314 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Alex Brown                =  -0.86      114  |   -0.89 2336 |   +0.03 1513 |   -2.31 1640 |  Stony Brook
2062  Parris Parham             =  -0.86      271  |   -0.90 2344 |   +0.04 1506 |   +1.83 1305 |  West Ga.
2063  Caydence Hadley           =  -0.87      301  |   +0.47 1103 |   -1.34 2731 |   -0.83 1535 |  Siena
2064  Callie Levin              =  -0.87      248  |   +0.82  841 |   -1.69 2881 |  -12.75 2378 |  UNI
2065  Mame Kane                 =  -0.87      127  |   -1.15 2530 |   +0.28 1255 |  -29.78 2969 |  Texas Southern
2066  Catherine Gilwee          =  -0.87      286  |   +1.27  577 |   -2.14 2993 |   -2.39 1650 |  Vermont
2067  Camille Wiley             =  -0.87      118  |   -1.12 2508 |   +0.24 1285 |  -24.23 2843 |  LIU
2068  Marley Long               =  -0.87      134  |   -0.34 1821 |   -0.54 2113 |   -3.02 1699 |  William & Mary
2069  Kira-May Filemu           =  -0.87      216  |   -0.57 2059 |   -0.30 1904 |   -6.71 1983 |  CSUN
2070  Danielle Cameron          =  -0.88      249  |   -0.28 1756 |   -0.60 2167 |   -1.04 1555 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Brooklyn Fely             =  -0.88      209  |   -0.26 1740 |   -0.63 2206 |   -2.83 1687 |  Southern Utah
2072  Jailah Pelly              =  -0.88      246  |   +0.14 1381 |   -1.02 2546 |  -17.43 2594 |  Ark.-Pine Bluff
2073  Anaya Harris              =  -0.88      141  |   -0.02 1521 |   -0.87 2421 |   -7.05 2018 |  Marshall
2074  Jadyn Fife                =  -0.88      172  |   -0.54 2031 |   -0.34 1942 |   -6.15 1946 |  East Texas A&M
2075  Stephie Salumu            =  -0.89      195  |   -1.13 2520 |   +0.25 1281 |  -20.38 2723 |  Northwestern St.
2076  Elyse Mitchell            =  -0.89      137  |   -1.44 2714 |   +0.55  996 |  -14.55 2472 |  CSU Bakersfield
2077  Haya Abdel Aal            =  -0.89      107  |   -0.85 2304 |   -0.04 1595 |  -25.00 2867 |  Bellarmine
2078  Kaiya Rain Tucker         =  -0.89      302  |   -0.83 2292 |   -0.06 1617 |   -1.53 1587 |  Siena
2079  Carly Sweazie             =  -0.89      100  |   -0.82 2283 |   -0.07 1633 |   -3.55 1745 |  NJIT
2080  Allison Clarke            =  -0.89      222  |   +0.72  910 |   -1.61 2857 |   +2.85 1215 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Savannah McGowan          =  -0.89       93  |   -0.60 2080 |   -0.29 1888 |   -7.01 2015 |  St. Thomas (MN)
2082  Takeira Ramey             =  -0.89      123  |   -1.10 2484 |   +0.21 1330 |   -3.68 1757 |  Loyola Maryland
2083  Faith Walker              =  -0.89      163  |   +0.11 1401 |   -1.01 2531 |  -10.27 2230 |  Ball St.
2084  Jaety Mandaquit           =  -0.90      106  |   -0.70 2175 |   -0.20 1787 |   +0.12 1457 |  Sacramento St.
2085  Christina Liggio          =  -0.90      152  |   -1.01 2429 |   +0.11 1437 |   -6.41 1962 |  Navy
2086  Ayianna Johnson           =  -0.91      148  |   -0.22 1699 |   -0.69 2263 |   +5.83  988 |  Arkansas
2087  Myka Perry                =  -0.91      214  |   -0.52 2004 |   -0.39 1984 |   -8.73 2131 |  SFA
2088  Sierra Carson             =  -0.91      169  |   -1.29 2611 |   +0.37 1154 |   -1.37 1578 |  Dartmouth
2089  Maeva Fotsa               =  -0.92       99  |   -0.09 1582 |   -0.83 2383 |   -7.29 2033 |  Robert Morris
2090  Dylan Tse                 =  -0.92       82  |   -1.50 2752 |   +0.58  960 |  -15.05 2502 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Brianna Hill              =  -0.92      124  |   -1.27 2606 |   +0.35 1183 |  -24.64 2852 |  Chicago St.
2092  Nuria Ausaverri           =  -0.92      104  |   +0.02 1490 |   -0.94 2475 |   -0.70 1525 |  Boston College
2093  Nadia Bernard             =  -0.92      155  |   -0.80 2267 |   -0.13 1704 |   -7.76 2058 |  CSUN
2094  Emma Bryant               =  -0.93      118  |   -2.05 2960 |   +1.12  540 |   -4.59 1829 |  Idaho St.
2095  Viktoria Ranisavljevic    =  -0.93      189  |   -0.86 2321 |   -0.06 1627 |   -5.53 1900 |  UAB
2096  Khloe Miller              =  -0.93      131  |   -0.69 2170 |   -0.24 1822 |   -2.56 1660 |  Temple
2097  Tiarna Chambers-Desmond   =  -0.93      142  |   -1.03 2439 |   +0.10 1454 |   -6.30 1955 |  UNC Greensboro
2098  Breasia Coit              =  -0.93       86  |   -0.06 1554 |   -0.88 2435 |  -18.15 2631 |  Florida A&M
2099  Maxine Sutisna            =  -0.93       91  |   +0.10 1408 |   -1.04 2556 |   -8.39 2107 |  Cal St. Fullerton
2100  Mallory McQuietor         =  -0.94      192  |   -0.53 2019 |   -0.40 1994 |  -17.79 2613 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Aminata Sowe              =  -0.94      250  |   -0.60 2083 |   -0.33 1937 |   -3.29 1716 |  Louisiana
2102  Savanna Jones             =  -0.94      103  |   -0.82 2287 |   -0.12 1692 |   -2.81 1685 |  Seton Hall
2103  Reese Downey              =  -0.94      334  |   -1.52 2768 |   +0.58  961 |  -11.70 2318 |  FDU
2104  Atreonia Garner           =  -0.94       93  |   -1.11 2493 |   +0.17 1370 |  -16.14 2547 |  Little Rock
2105  Teyahna Bond              =  -0.95      155  |   +0.03 1480 |   -0.97 2505 |  -12.45 2365 |  Hawaii
2106  Eva DeChent               =  -0.95      258  |   -0.74 2218 |   -0.21 1801 |   -2.70 1674 |  San Diego St.
2107  Keshia Vitalicio          =  -0.95      113  |   -0.40 1887 |   -0.56 2130 |   -7.22 2031 |  Lehigh
2108  Rachel Kaus               =  -0.96      233  |   -0.12 1606 |   -0.84 2394 |   -6.82 1997 |  Cornell
2109  Zyriah Price              =  -0.96      137  |   -0.41 1901 |   -0.55 2127 |   -8.83 2140 |  Hawaii
2110  Ada Anamekwe              =  -0.96      229  |   -0.98 2401 |   +0.01 1529 |   -0.52 1505 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Ellery Minch              =  -0.96       89  |   -0.21 1684 |   -0.75 2325 |   -8.55 2119 |  Western Ky.
2112  Taler Thornton            =  -0.96      174  |   -0.27 1752 |   -0.69 2264 |  -12.78 2382 |  Jackson St.
2113  Mirembe Twehamye Montanan =  -0.96      211  |   +0.34 1196 |   -1.30 2716 |  -17.77 2611 |  Utah St.
2114  Jenna Cook                =  -0.96       81  |   -0.54 2023 |   -0.43 2018 |  -14.23 2452 |  Central Ark.
2115  Taylor Barner             =  -0.96      136  |   -0.23 1711 |   -0.73 2296 |   -8.56 2122 |  Providence
2116  Tyra Robinson             =  -0.96      136  |   -0.92 2360 |   -0.04 1598 |   -6.17 1948 |  SIUE
2117  Bria Watkins              =  -0.97      247  |   -0.56 2050 |   -0.40 1995 |   -0.65 1518 |  Drexel
2118  Amijah Price              =  -0.97      188  |   -0.18 1657 |   -0.79 2349 |   -3.50 1740 |  Louisiana
2119  Tayla Barros              =  -0.97      181  |   -1.03 2438 |   +0.06 1486 |  -10.26 2229 |  Troy
2120  Dani Guedet               =  -0.97      202  |   -0.11 1598 |   -0.86 2411 |   -9.13 2165 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Amaya Robinson            =  -0.97      128  |   +0.91  765 |   -1.88 2933 |   -2.47 1657 |  Duquesne
2122  Achol Agok                =  -0.97      244  |   -1.41 2697 |   +0.44 1092 |   +0.57 1406 |  UMass Lowell
2123  Molly Driscoll            =  -0.97      227  |   -0.33 1809 |   -0.64 2221 |   -6.93 2006 |  American
2124  Jessica Wangolo           =  -0.97      119  |   -0.37 1853 |   -0.60 2173 |  -15.22 2506 |  Le Moyne
2125  Elise Horne               =  -0.97       86  |   +0.17 1355 |   -1.15 2624 |  -16.32 2555 |  UTRGV
2126  Jasmine Matthews          =  -0.97      187  |   +0.03 1474 |   -1.01 2530 |   -4.43 1814 |  Nicholls
2127  Hailey Smith              =  -0.98      157  |   -0.78 2247 |   -0.20 1784 |   -6.38 1959 |  IU Indy
2128  Justine Henry             =  -0.98      313  |   +0.34 1197 |   -1.32 2721 |   -6.97 2010 |  Marist
2129  Delaney Arredondo         =  -0.98      115  |   -0.81 2276 |   -0.17 1762 |  -12.25 2347 |  Nevada
2130  Gwendlyn McGrew           =  -0.98      227  |   -0.29 1762 |   -0.69 2266 |   -8.90 2146 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Mikaylah Manley           =  -0.98       99  |   -0.70 2174 |   -0.29 1880 |   -8.20 2091 |  Louisiana
2132  Samari Bankhead           =  -0.98      183  |   +0.53 1060 |   -1.52 2813 |   -7.71 2055 |  Seton Hall
2133  Lucia Navarro             =  -0.98      111  |   -0.93 2370 |   -0.05 1613 |  -15.68 2524 |  Tarleton St.
2134  Maddie Fitzpatrick        =  -0.98      333  |   -0.55 2043 |   -0.43 2021 |   -5.71 1917 |  Maine
2135  Madeline Gibbs            =  -0.98      119  |   +0.73  905 |   -1.71 2891 |   -5.05 1860 |  Eastern Wash.
2136  Jizelle James             =  -0.99      122  |   -1.65 2832 |   +0.67  871 |  -11.47 2305 |  Norfolk St.
2137  Mahaila Harrison          =  -0.99      234  |   +0.31 1231 |   -1.29 2709 |  -11.23 2289 |  Nevada
2138  Jasmine Fearne            =  -0.99      136  |   +0.64  974 |   -1.63 2864 |  -11.49 2306 |  Wright St.
2139  Hayden Kaut               =  -0.99      101  |   +0.23 1296 |   -1.22 2669 |   -9.10 2162 |  Montana
2140  Ari Mercado               =  -0.99       96  |   -1.32 2633 |   +0.33 1210 |   -5.20 1872 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  MORGAN.COCHRAN            =  -0.99      110  |   -1.79 2884 |   +0.80  758 |   -7.19 2028 |  South Carolina St.
2142  Riley Milausnic           =  -0.99       99  |   -1.13 2515 |   +0.14 1403 |  -14.45 2466 |  UNC Asheville
2143  Sravya Janapati           =  -0.99      154  |   -0.33 1815 |   -0.66 2244 |   -7.36 2039 |  Brown
2144  Akilah Shelton            =  -0.99      182  |   -1.43 2713 |   +0.44 1094 |   -5.06 1862 |  Bethune-Cookman
2145  Arynn Finley              =  -1.00      172  |   -1.56 2790 |   +0.56  985 |   -6.10 1942 |  Arizona
2146  Unique Horton             =  -1.00      183  |   -0.72 2197 |   -0.28 1867 |   -3.37 1720 |  Ga. Southern
2147  Ema Karim                 =  -1.00      205  |   -0.29 1766 |   -0.70 2273 |   -4.12 1789 |  Hofstra
2148  Bailey Tabeling           =  -1.00      186  |   -0.40 1898 |   -0.60 2164 |   -6.76 1995 |  Ohio
2149  Madisyn Moore-Nicholson   =  -1.00      146  |   -0.65 2132 |   -0.35 1944 |   -8.15 2087 |  American
2150  Tyja Beans                =  -1.00      115  |   -0.16 1640 |   -0.84 2392 |  -10.55 2252 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Mia Davis                 =  -1.00      243  |   -0.22 1703 |   -0.78 2342 |   -6.74 1989 |  Old Dominion
2152  Naomi Benson              =  -1.01       90  |   -0.87 2324 |   -0.14 1728 |   -1.60 1593 |  Cincinnati
2153  Stephany Goncalves        =  -1.01      161  |   -0.93 2365 |   -0.09 1651 |  -12.90 2389 |  Tarleton St.
2154  Victoria Rivera           =  -1.01      209  |   -1.12 2505 |   +0.10 1450 |  -11.27 2293 |  Pacific
2155  Kelsey Langston           =  -1.01      216  |   -1.58 2803 |   +0.57  981 |   -9.36 2183 |  Cornell
2156  Jayci Allen               =  -1.02      242  |   +0.44 1130 |   -1.46 2790 |   -0.62 1516 |  Indiana St.
2157  Jayda Holiman             =  -1.02       88  |   -0.42 1912 |   -0.60 2177 |  -14.81 2486 |  East Carolina
2158  Mikayla Parks             =  -1.03      229  |   -0.16 1642 |   -0.87 2422 |   +4.71 1073 |  Kansas St.
2159  Audrey Shields            =  -1.03      141  |   -0.66 2138 |   -0.37 1970 |   -7.47 2043 |  Providence
2160  Mya Jones                 =  -1.03      171  |   +0.27 1264 |   -1.30 2715 |   -0.71 1527 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Averie Harding            =  -1.03      145  |   -0.23 1713 |   -0.80 2358 |   -1.19 1567 |  New Hampshire
2162  Ruth Banjoko              =  -1.03      171  |   +0.09 1415 |   -1.12 2614 |  -20.42 2725 |  Ark.-Pine Bluff
2163  Brooklyn Vaughn           =  -1.04      258  |   +0.16 1365 |   -1.20 2659 |   -9.49 2186 |  Loyola Chicago
2164  Juju Leroux               =  -1.04      219  |   -0.94 2374 |   -0.10 1675 |   -8.08 2084 |  Fla. Atlantic
2165  April Edwards             =  -1.04      206  |   -0.35 1838 |   -0.68 2256 |   -4.73 1842 |  Howard
2166  Mia Gestosani             =  -1.04      284  |   -1.68 2841 |   +0.64  893 |   +2.14 1280 |  NJIT
2167  Shaena Brew               =  -1.04      296  |   +0.28 1255 |   -1.32 2724 |  -12.50 2366 |  Akron
2168  Madison Hall              =  -1.04       90  |   +0.08 1429 |   -1.12 2609 |   -9.31 2179 |  Vermont
2169  Lilly Thomas              =  -1.04      211  |   +0.79  862 |   -1.83 2920 |  -10.38 2236 |  Quinnipiac
2170  Milly Sharp               =  -1.04      119  |   -0.13 1617 |   -0.91 2457 |   -2.01 1617 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Nal'La Bennett            =  -1.04      225  |   -1.80 2888 |   +0.76  794 |   -8.04 2081 |  Longwood
2172  Kamryn Corporan           =  -1.05      205  |   -0.24 1725 |   -0.80 2362 |   -9.21 2170 |  Jacksonville St.
2173  Teaira Kelley             =  -1.05      291  |   -0.18 1668 |   -0.87 2427 |  -10.62 2257 |  New Haven
2174  Mylee Stiefel             =  -1.06      102  |   -1.45 2722 |   +0.39 1141 |   -9.24 2172 |  Western Ill.
2175  Jasmine Mckay             =  -1.06      228  |   -1.22 2567 |   +0.16 1377 |  -10.66 2259 |  New Haven
2176  Mimi Moon                 =  -1.06       91  |   -0.56 2049 |   -0.50 2070 |  -10.50 2245 |  Cal St. Fullerton
2177  Aina Perez Mesquida       =  -1.06      174  |   -0.90 2341 |   -0.16 1753 |   -3.63 1752 |  Rider
2178  Va'Nyah Otey              =  -1.07      181  |   -0.47 1960 |   -0.60 2166 |  -12.33 2354 |  Central Conn. St.
2179  Sara Barhoum              =  -1.07      206  |   -0.37 1854 |   -0.70 2271 |  -15.33 2514 |  Portland St.
2180  Mia Gaines                =  -1.08       99  |   -0.94 2379 |   -0.13 1714 |   -6.18 1949 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Jolie Bonderer            =  -1.08      184  |   -1.68 2846 |   +0.60  931 |  -18.79 2655 |  Southeast Mo. St.
2182  Rissi Smith               =  -1.08       97  |   -0.13 1614 |   -0.95 2485 |  -19.52 2689 |  Stonehill
2183  Addison Rhodes            =  -1.08      154  |   -0.55 2039 |   -0.53 2107 |   -2.96 1693 |  Fairfield
2184  Maddison Krug             =  -1.08      116  |   -1.46 2733 |   +0.38 1148 |  -10.55 2251 |  Lafayette
2185  Camille Nesmith           =  -1.08      127  |   -0.95 2383 |   -0.13 1711 |   +2.21 1270 |  SMU
2186  Dekyra Mitchell           =  -1.08       98  |   -0.25 1733 |   -0.83 2386 |  -24.90 2862 |  Alcorn
2187  Zia-Daye Anderson         =  -1.09      253  |   +0.49 1090 |   -1.58 2844 |   -1.57 1592 |  Boise St.
2188  Madison Williams          =  -1.09      147  |   -0.01 1512 |   -1.08 2582 |  -10.54 2250 |  UIW
2189  Bailey Hape               =  -1.09      110  |   -1.21 2559 |   +0.12 1423 |  -18.09 2628 |  Samford
2190  Skyler Walker             =  -1.09      131  |   -1.45 2723 |   +0.36 1175 |  -16.85 2576 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Zanai Barnett-Gay         =  -1.09      332  |   -0.17 1651 |   -0.92 2464 |   -5.97 1931 |  Navy
2192  Kaylen Reed               =  -1.09      258  |   -0.12 1605 |   -0.97 2507 |   -3.92 1775 |  Western Ill.
2193  Savannah Robinson-Holmes  =  -1.09      184  |   -1.35 2654 |   +0.26 1265 |   -6.05 1939 |  UNC Greensboro
2194  Maraja Pass               =  -1.09      150  |   -0.56 2051 |   -0.53 2101 |  -15.80 2530 |  N.C. A&T
2195  Amelia Hobson             =  -1.09      211  |   +0.46 1112 |   -1.56 2835 |   -7.18 2026 |  FGCU
2196  Kailee Beaudion-Foliaki   =  -1.10      184  |   +0.30 1241 |   -1.39 2760 |   -2.77 1682 |  Northeastern
2197  Anna McCarn               =  -1.10      129  |   -1.24 2580 |   +0.14 1400 |  -16.33 2557 |  Lindenwood
2198  Olivia Owens              =  -1.10      199  |   -0.25 1737 |   -0.85 2401 |   -2.25 1637 |  San Diego
2199  Damara Allen              =  -1.10      181  |   -0.92 2357 |   -0.18 1773 |   -6.01 1932 |  UTSA
2200  Taylor Ross               =  -1.10      139  |   +0.20 1330 |   -1.30 2714 |   -7.40 2041 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  KP Parr                   =  -1.10       99  |   -0.49 1972 |   -0.62 2188 |  -31.40 2992 |  Northwestern St.
2202  Malvina Haziri            =  -1.10      104  |   -0.77 2240 |   -0.33 1933 |  -13.32 2410 |  Washington St.
2203  Nikola Zdenkova           =  -1.10       91  |   -0.47 1951 |   -0.64 2216 |  -19.80 2703 |  Saint Peter's
2204  Olivia Tredrea            =  -1.11      115  |   -0.40 1886 |   -0.71 2278 |  -10.44 2241 |  North Ala.
2205  Elauni Bennett            =  -1.11      226  |   -0.15 1636 |   -0.96 2489 |  -11.50 2308 |  Kansas City
2206  Yves Cox                  =  -1.11      123  |   -0.49 1980 |   -0.62 2192 |  -15.95 2534 |  N.C. A&T
2207  Angela Le Faou            =  -1.12      173  |   -0.47 1956 |   -0.65 2227 |  -11.99 2333 |  Loyola Chicago
2208  Sarah Deng                =  -1.12      196  |   -1.18 2541 |   +0.06 1487 |   +0.13 1456 |  LMU (CA)
2209  Azalia Hoover             =  -1.12       87  |   -0.86 2316 |   -0.26 1847 |  -21.27 2755 |  Grambling
2210  Da'Naya Ross              =  -1.12      279  |   +0.18 1342 |   -1.30 2713 |  -12.75 2380 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Ali'a Matavao             =  -1.12      110  |   -1.34 2642 |   +0.22 1319 |   -3.39 1726 |  LMU (CA)
2212  Anica Skrivan             =  -1.13       91  |   -0.59 2067 |   -0.54 2114 |  -29.16 2960 |  Charleston So.
2213  Molly Mescall             =  -1.13      127  |   -1.63 2822 |   +0.50 1042 |   -8.84 2142 |  Canisius
2214  Lara Langermann           =  -1.13      287  |   -0.99 2413 |   -0.14 1722 |   -2.72 1675 |  UAlbany
2215  Breaunna Ward             =  -1.13      131  |   -1.46 2731 |   +0.33 1211 |   -8.44 2112 |  FIU
2216  Naomi Wilson              =  -1.14       95  |   -2.01 2949 |   +0.87  701 |  -25.90 2896 |  Merrimack
2217  Juliana Aragon            =  -1.14      231  |   +1.15  635 |   -2.29 3018 |   -6.38 1960 |  Cal St. Fullerton
2218  Tiana Thompson            =  -1.14      235  |   -0.18 1662 |   -0.96 2495 |   -9.79 2203 |  La Salle
2219  Lucy Hood                 =  -1.14      131  |   -0.15 1637 |   -0.99 2520 |   -4.34 1807 |  ETSU
2220  Deborah Ogayemi           =  -1.14      200  |   -1.35 2651 |   +0.21 1331 |   -7.77 2059 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Emilie Sorensen           =  -1.15      256  |   -0.86 2315 |   -0.29 1878 |   -4.74 1843 |  NIU
2222  Marckalia Celestine       =  -1.15      111  |   -1.02 2436 |   -0.12 1699 |   -8.55 2120 |  North Ala.
2223  Adriana Blazquez          =  -1.15      246  |   -0.69 2172 |   -0.45 2043 |   -5.60 1904 |  SIUE
2224  Kendall Scott             =  -1.15      135  |   -0.54 2025 |   -0.61 2182 |  -15.71 2527 |  Delaware
2225  Cassidy Gladney           =  -1.15      159  |   -0.43 1920 |   -0.73 2292 |  -14.33 2457 |  Jackson St.
2226  Kam'Ren Rhodes            =  -1.15      104  |   -0.01 1513 |   -1.14 2621 |  -18.04 2626 |  Akron
2227  Amaya Williams            =  -1.15      113  |   -0.50 1986 |   -0.65 2235 |   -5.65 1910 |  UT Arlington
2228  Enjulina Gonzalez         =  -1.15      264  |   +0.79  863 |   -1.94 2948 |  -16.51 2562 |  Penn St.
2229  Tia Bryant                =  -1.15      100  |   -0.43 1921 |   -0.72 2291 |  -22.73 2790 |  Gardner-Webb
2230  Mari Milton               =  -1.16      319  |   -1.10 2483 |   -0.06 1623 |   -6.64 1976 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Ryann Jennings            =  -1.16      307  |   +0.08 1425 |   -1.24 2680 |   -7.29 2035 |  Lehigh
2232  Destiny Robinson          =  -1.16      145  |   -0.41 1906 |   -0.75 2316 |   -6.85 1999 |  Toledo
2233  Kamryn Wilson             =  -1.16      250  |   -0.78 2251 |   -0.38 1974 |   -9.16 2167 |  Lamar University
2234  Jade Brown                =  -1.16      163  |   -1.65 2830 |   +0.49 1052 |   -9.71 2197 |  Omaha
2235  Meegan Fahy               =  -1.16      230  |   -0.43 1917 |   -0.74 2307 |   -3.66 1754 |  Purdue Fort Wayne
2236  Lucy Aherne               =  -1.17      133  |   -0.64 2120 |   -0.52 2098 |  -14.40 2462 |  Saint Mary's (CA)
2237  Jameela James             =  -1.17      119  |   -0.73 2209 |   -0.44 2031 |   -4.77 1847 |  Saint Louis
2238  Bailey Breen              =  -1.17      112  |   -0.77 2242 |   -0.40 1993 |  -16.55 2564 |  Maine
2239  Alia Cordone              =  -1.18       91  |   -1.48 2743 |   +0.30 1233 |   -4.69 1836 |  New Hampshire
2240  Trinity Vance             =  -1.18      270  |   +0.29 1245 |   -1.47 2796 |   -6.34 1957 |  Old Dominion


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Dru Carlton               =  -1.18      228  |   +1.20  613 |   -2.38 3031 |  -25.22 2878 |  Morgan St.
2242  Amiyah Ferguson           =  -1.19      137  |   -1.32 2634 |   +0.13 1405 |   -3.46 1736 |  Bethune-Cookman
2243  Kelyn Johnson             =  -1.19      114  |   -0.31 1791 |   -0.87 2432 |  -18.80 2657 |  Evansville
2244  Tess Wiczek               =  -1.19      185  |   +0.37 1179 |   -1.55 2834 |  -14.74 2484 |  Lipscomb
2245  Mya Zaccagnini            =  -1.19      119  |   +0.75  892 |   -1.94 2947 |  -14.86 2487 |  Iona
2246  Chloe Chard Peloquin      =  -1.19      142  |   -0.77 2243 |   -0.41 2005 |  -19.88 2711 |  UT Martin
2247  Autumn Simon              =  -1.19      117  |   -1.11 2496 |   -0.08 1645 |  -24.42 2847 |  Delaware St.
2248  Shaine Parker             =  -1.19      128  |   -1.41 2688 |   +0.21 1322 |  -24.70 2855 |  Southeastern La.
2249  Mildred Dibua             =  -1.19      227  |   -0.49 1981 |   -0.70 2270 |   -6.88 2001 |  East Carolina
2250  Sydne Tolbert             =  -1.20      274  |   -0.30 1772 |   -0.90 2450 |   +0.60 1403 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Malia Tharpe              =  -1.20      122  |   +0.53 1064 |   -1.72 2893 |   -4.89 1852 |  FIU
2252  Allison Schwertner        =  -1.20      184  |   -0.33 1813 |   -0.87 2430 |   -9.99 2212 |  Boston U.
2253  Shanaii Gamble            =  -1.21      194  |   -1.08 2469 |   -0.14 1721 |  -22.19 2776 |  Coppin St.
2254  Asianae Nicholson         =  -1.21      159  |   -0.59 2074 |   -0.62 2193 |  -22.93 2798 |  Alabama A&M
2255  Mylee Guinn               =  -1.21      132  |   -1.49 2750 |   +0.28 1250 |   +6.19  963 |  Rice
2256  Arionna Patterson         =  -1.22      119  |   -0.71 2182 |   -0.51 2087 |   -7.94 2076 |  Louisiana
2257  Kiyah Lewis               =  -1.22       84  |   -0.78 2245 |   -0.44 2030 |   -4.58 1827 |  Ga. Southern
2258  Siena Guttadauro          =  -1.22      156  |   +0.63  990 |   -1.85 2928 |   -4.10 1787 |  Weber St.
2259  Jasmine Davis             =  -1.23      238  |   -0.60 2077 |   -0.63 2210 |  -19.74 2699 |  Ark.-Pine Bluff
2260  Faith McCallop            =  -1.23      130  |   -0.99 2412 |   -0.24 1824 |  -11.26 2292 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Ashley Garner             =  -1.23      184  |   -1.42 2701 |   +0.19 1348 |   -6.60 1973 |  UAB
2262  Kensley Feltner           =  -1.23      342  |   +0.05 1453 |   -1.28 2706 |  -12.80 2383 |  Morehead St.
2263  Ellie Taylor              =  -1.23      126  |   -0.22 1704 |   -1.01 2532 |  -16.56 2565 |  Utah Tech
2264  Maya Anderson             =  -1.24      214  |   -1.12 2509 |   -0.12 1696 |   -8.74 2133 |  Detroit Mercy
2265  Lexi Carnegie             =  -1.24      143  |   -0.66 2140 |   -0.58 2154 |   -2.56 1661 |  Monmouth
2266  Maya Robinson             =  -1.25       85  |   -1.04 2447 |   -0.21 1800 |  -10.84 2265 |  Winthrop
2267  Kiera Neal                =  -1.25      103  |   -1.51 2761 |   +0.27 1263 |   -7.82 2065 |  Bethune-Cookman
2268  Kaylin Jackson            =  -1.25      143  |   -1.84 2897 |   +0.59  955 |   -0.10 1467 |  SMU
2269  Kitali Youmans            =  -1.25      133  |   -1.20 2552 |   -0.06 1620 |  -18.46 2640 |  Chicago St.
2270  Taryn Bond                =  -1.26      148  |   -1.23 2577 |   -0.03 1579 |  -12.40 2358 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Nyaluak Dak               =  -1.26      111  |   -0.71 2188 |   -0.55 2121 |  -13.75 2429 |  Omaha
2272  Erin Edmonds              =  -1.26      214  |   -0.99 2406 |   -0.27 1862 |   +1.02 1363 |  New Hampshire
2273  Alyssa Bartlett           =  -1.26      149  |   -1.30 2625 |   +0.04 1504 |   -4.21 1797 |  South Dakota
2274  Carley Hamilton           =  -1.26      128  |   +0.01 1496 |   -1.27 2698 |  -20.99 2745 |  McNeese
2275  Cire Worley               =  -1.26      210  |   -1.25 2590 |   -0.01 1566 |  -14.35 2458 |  Norfolk St.
2276  Tylissa Henderson         =  -1.26      196  |   -0.03 1535 |   -1.23 2671 |  -13.09 2399 |  Grambling
2277  Alejandra Rioja           =  -1.27      145  |   +0.29 1243 |   -1.56 2838 |  -22.87 2795 |  Niagara
2278  Shiloh Kalenga            =  -1.27      197  |   -0.09 1577 |   -1.18 2644 |  -13.59 2426 |  Kansas City
2279  Ne'vaeh Buntley           =  -1.27      169  |   +0.09 1417 |   -1.36 2745 |  -14.04 2439 |  Jackson St.
2280  Lena Walz                 =  -1.27      239  |   -1.43 2707 |   +0.16 1373 |   -7.08 2021 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Sofia Wilson              =  -1.27      217  |   -0.82 2281 |   -0.45 2042 |   -8.15 2088 |  Mercyhurst
2282  Aikaterini Sotiria Yfanto =  -1.27       97  |   -0.78 2252 |   -0.49 2067 |  -26.59 2909 |  Georgia St.
2283  Lili Harrison             =  -1.28      101  |   -1.71 2854 |   +0.44 1096 |  -13.46 2418 |  Wichita St.
2284  Evelyn Martyn             =  -1.28       81  |   -0.15 1634 |   -1.13 2615 |  -12.27 2349 |  Pepperdine
2285  ALEX.CROUSE               =  -1.28      176  |   -0.34 1819 |   -0.94 2479 |  -10.43 2240 |  SFA
2286  Jayda Queeley             =  -1.28       85  |   -0.60 2079 |   -0.68 2255 |   -3.51 1742 |  San Francisco
2287  Kendall Eddy              =  -1.28      279  |   -0.47 1955 |   -0.81 2370 |   -8.02 2079 |  Holy Cross
2288  Bojana Radnjic            =  -1.28      220  |   -1.73 2864 |   +0.45 1091 |   -1.11 1560 |  Idaho St.
2289  Violet McNece             =  -1.28      248  |   -1.75 2877 |   +0.47 1068 |  -12.43 2363 |  Lindenwood
2290  Raven Sims                =  -1.28      232  |   +0.88  792 |   -2.16 2996 |  -13.45 2417 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Fantasia James            =  -1.28      163  |   -1.38 2673 |   +0.10 1458 |  -10.30 2231 |  FIU
2292  Laila Tull                =  -1.29      176  |   -1.13 2519 |   -0.15 1746 |  -17.39 2593 |  Gardner-Webb
2293  Jade Clack                =  -1.29      194  |   -0.90 2346 |   -0.39 1981 |   +8.80  802 |  Tulsa
2294  Eve Blagrove              =  -1.29      188  |   -0.35 1842 |   -0.93 2474 |  -14.72 2482 |  San Jose St.
2295  Cristina Osazuwa          =  -1.29      143  |   -0.88 2330 |   -0.41 2006 |   +0.87 1375 |  Kansas St.
2296  Carys Roy                 =  -1.29      178  |   -0.32 1802 |   -0.97 2503 |  -17.18 2586 |  Saint Peter's
2297  Nya Burns                 =  -1.30      214  |   -1.09 2477 |   -0.21 1810 |   -5.60 1905 |  UAB
2298  Payton Dulin              =  -1.30      173  |   -0.11 1596 |   -1.20 2657 |  -12.42 2361 |  Quinnipiac
2299  Samiya Jones              =  -1.30      133  |   -0.29 1768 |   -1.01 2534 |  -12.11 2339 |  Belmont
2300  Leah Middleton            =  -1.31      307  |   +0.27 1267 |   -1.57 2843 |   -5.41 1888 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Kennedy Younkin           =  -1.31      143  |   -1.66 2837 |   +0.35 1185 |  -21.92 2767 |  Northern Ky.
2302  Tabi Clark                =  -1.32      115  |   -1.59 2807 |   +0.27 1259 |   -8.48 2116 |  Utah Valley
2303  Emma Heaney               =  -1.32      128  |   -1.38 2671 |   +0.06 1488 |  -10.18 2225 |  Lafayette
2304  Katarina Knezevic         =  -1.32       93  |   -0.75 2227 |   -0.56 2139 |   +0.57 1405 |  VCU
2305  Laia Izquierdo Altimira   =  -1.32      177  |   -1.50 2751 |   +0.18 1353 |   -7.88 2070 |  Manhattan
2306  Matilde Motta             =  -1.32      167  |   -1.55 2785 |   +0.23 1302 |  -17.15 2584 |  McNeese
2307  Giselle Eke               =  -1.32      102  |   +0.40 1155 |   -1.72 2892 |  -18.82 2660 |  West Florida
2308  Sanyiah Littlejohn        =  -1.33      128  |   +0.14 1380 |   -1.47 2795 |  -12.54 2368 |  Delaware
2309  MD Ntambue                =  -1.33      305  |   -1.24 2589 |   -0.09 1656 |  -10.51 2247 |  Loyola Chicago
2310  Kasey Bretones            =  -1.33      254  |   -0.20 1676 |   -1.14 2620 |   -7.54 2047 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  NyAsia McKelvey           =  -1.33      205  |   -2.01 2950 |   +0.68  861 |  -11.68 2316 |  Central Conn. St.
2312  Olivia Austin             =  -1.33      166  |   -1.96 2933 |   +0.62  911 |   -2.94 1692 |  Dartmouth
2313  Jenna Hopp                =  -1.34      124  |   -0.92 2361 |   -0.42 2011 |   -3.95 1776 |  South Dakota
2314  Taylor Spencer            =  -1.34       90  |   -0.04 1544 |   -1.30 2711 |  -13.24 2406 |  Sam Houston
2315  Ongolea Afu               =  -1.35      151  |   -0.02 1528 |   -1.32 2722 |   -1.25 1572 |  West Ga.
2316  LAKIARA ALEXANDER         =  -1.35      234  |   -0.69 2162 |   -0.66 2243 |  -13.90 2433 |  Tennessee St.
2317  Katie Fox                 =  -1.35      112  |   -1.14 2529 |   -0.20 1795 |  -12.28 2350 |  SFA
2318  Laryn Scott               =  -1.35      220  |   -0.84 2298 |   -0.51 2080 |   -4.13 1790 |  Nicholls
2319  Kristian Hieskill         =  -1.35      116  |   -0.24 1717 |   -1.11 2604 |  -17.80 2614 |  Tarleton St.
2320  Rania Curry               =  -1.35      123  |   -0.27 1751 |   -1.08 2585 |  -18.46 2639 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Nevaeh Wingate            =  -1.35      142  |   -2.18 2995 |   +0.83  739 |  -10.89 2268 |  NIU
2322  Dariasia Pitts            =  -1.35      165  |   -2.12 2976 |   +0.77  779 |  -14.22 2450 |  UNC Asheville
2323  Jordanna Schrecker        =  -1.36      217  |   -1.95 2931 |   +0.59  948 |  -11.75 2321 |  Sacred Heart
2324  Erika Mace                =  -1.36      298  |   -0.53 2016 |   -0.83 2384 |  -11.72 2320 |  San Jose St.
2325  Kaila Francis             =  -1.36      124  |   -1.44 2719 |   +0.08 1472 |  -11.33 2296 |  Colgate
2326  Addison Klosterbuer       =  -1.37      141  |   -0.69 2160 |   -0.68 2257 |  -11.83 2327 |  North Dakota
2327  Taylor Johnson            =  -1.37      121  |   -0.79 2254 |   -0.59 2158 |  -23.60 2816 |  Central Mich.
2328  Rachael Chilicki          =  -1.38      141  |   -0.51 1998 |   -0.86 2415 |  -22.73 2789 |  Mount St. Mary's
2329  My'Asia Young             =  -1.38      165  |   -0.67 2145 |   -0.71 2281 |   +2.48 1247 |  Western Caro.
2330  Maliyah Lofton            =  -1.38      170  |   -1.58 2798 |   +0.20 1339 |   -0.89 1538 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Milee Smith               =  -1.38      132  |   -1.12 2501 |   -0.26 1855 |   -4.04 1784 |  Dayton
2332  Preslee Hartsock          =  -1.38      216  |   -0.40 1897 |   -0.98 2510 |  -18.31 2634 |  Oral Roberts
2333  Tiauna King               =  -1.38      176  |   -1.16 2534 |   -0.22 1815 |  -10.81 2263 |  Troy
2334  Naiya Carney              =  -1.38      151  |   -1.51 2759 |   +0.13 1410 |  -17.09 2582 |  A&M-Corpus Christi
2335  Mya Alston                =  -1.38      128  |   -0.52 2002 |   -0.87 2417 |  -13.16 2404 |  Quinnipiac
2336  Pearson McVay             =  -1.39       97  |   -1.35 2648 |   -0.04 1594 |  -19.80 2704 |  Little Rock
2337  Olivia Poulivaati         =  -1.39      226  |   -0.16 1643 |   -1.23 2674 |  -13.12 2402 |  Nevada
2338  Laura Frances Willis      =  -1.39      161  |   -1.30 2623 |   -0.09 1666 |  -15.22 2507 |  A&M-Corpus Christi
2339  Kayla Lorenz              =  -1.39      197  |   -0.66 2137 |   -0.74 2304 |  -12.89 2388 |  San Jose St.
2340  Joya Crawford             =  -1.40      214  |   +0.14 1382 |   -1.54 2827 |   -2.06 1624 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Chania Price              =  -1.40      214  |   -0.42 1907 |   -0.98 2513 |   +0.02 1463 |  North Texas
2342  Diamond Hunter            =  -1.41      101  |   -1.33 2638 |   -0.08 1643 |  -35.79 3042 |  Southern U.
2343  Finley Kennedy            =  -1.41      242  |   -0.37 1850 |   -1.04 2563 |  -14.40 2461 |  West Florida
2344  Emily Monson              =  -1.41      193  |   -0.56 2048 |   -0.85 2404 |  -10.57 2253 |  Jacksonville St.
2345  Amanda Ajobiewe           =  -1.42      237  |   -0.85 2306 |   -0.57 2146 |   +0.66 1399 |  Georgetown
2346  Leila Nunez               =  -1.42      304  |   -1.01 2426 |   -0.41 2003 |  -13.01 2397 |  LIU
2347  Kayla Lee                 =  -1.42       89  |   -1.05 2458 |   -0.37 1967 |  -13.37 2414 |  Bethune-Cookman
2348  Riley Stack               =  -1.42      262  |   +0.88  791 |   -2.30 3021 |   -8.41 2110 |  Old Dominion
2349  London Harris             =  -1.43      130  |   -0.76 2233 |   -0.66 2245 |  -12.37 2356 |  North Dakota
2350  Riley Smith               =  -1.43       95  |   -1.68 2844 |   +0.25 1274 |  -27.24 2921 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Hillary Offing            =  -1.43      141  |   -0.37 1851 |   -1.06 2574 |  -12.14 2343 |  Valparaiso
2352  Eva Love                  =  -1.43      136  |   -1.12 2506 |   -0.32 1920 |   -4.69 1837 |  Air Force
2353  Maddie Moody              =  -1.44      167  |   +0.15 1369 |   -1.59 2848 |   -8.86 2144 |  Marshall
2354  Keira Hudson              =  -1.44      187  |   -1.56 2789 |   +0.12 1429 |   -5.56 1902 |  USC Upstate
2355  Maya Layton               =  -1.44      162  |   -1.45 2725 |   +0.01 1532 |  -24.77 2859 |  Northern Ky.
2356  Elana Weisman             =  -1.44      266  |   -0.65 2127 |   -0.79 2347 |   -4.08 1785 |  Bucknell
2357  Riley Stoker              =  -1.45       81  |   -0.06 1555 |   -1.39 2755 |   -7.87 2068 |  App State
2358  Ava Miller                =  -1.45       98  |   -1.96 2936 |   +0.51 1022 |   -6.14 1945 |  South Dakota
2359  Dianna Blake              =  -1.45      138  |   -1.26 2593 |   -0.19 1781 |  -27.75 2938 |  N.C. Central
2360  Paris Bass                =  -1.45      112  |   -1.71 2850 |   +0.26 1273 |  -20.76 2735 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Kaylyn Lelie              =  -1.45       91  |   -1.07 2465 |   -0.38 1977 |  -32.35 3012 |  Bellarmine
2362  McKenna Hoyt              =  -1.46       86  |   -0.46 1950 |   -0.99 2523 |  -16.20 2551 |  Longwood
2363  Mya Hamilton              =  -1.46      147  |   -1.01 2424 |   -0.45 2039 |   -6.93 2005 |  Winthrop
2364  Clarke Jackson            =  -1.46      239  |   -0.72 2199 |   -0.74 2309 |   -7.81 2064 |  Cornell
2365  Gloria Tony               =  -1.46      215  |   -1.16 2533 |   -0.30 1908 |   -6.90 2003 |  UNC Greensboro
2366  Emmanuelle Kaldjob        =  -1.46      147  |   -0.86 2319 |   -0.60 2174 |  -24.50 2849 |  Chicago St.
2367  Skylar Durley             =  -1.46      169  |   -0.58 2061 |   -0.88 2438 |  -17.61 2605 |  Penn St.
2368  Sarah Baker               =  -1.46      160  |   -0.94 2378 |   -0.52 2092 |   -4.54 1822 |  Youngstown St.
2369  Alli Harness              =  -1.47      104  |   -1.16 2536 |   -0.30 1903 |  -11.17 2282 |  Western Mich.
2370  Malohni Warren            =  -1.47      131  |   -0.62 2099 |   -0.84 2398 |  -19.02 2670 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Elise Jaeger              =  -1.47      214  |   -0.48 1968 |   -0.99 2517 |  -15.93 2533 |  UNI
2372  Jolie Mantz               =  -1.47      174  |   -1.37 2669 |   -0.10 1670 |  -12.42 2362 |  South Alabama
2373  Evelyn Freeman            =  -1.47      176  |   -0.37 1858 |   -1.10 2595 |  -10.77 2262 |  Tennessee Tech
2374  Kelian Cedano             =  -1.48      204  |   -0.46 1945 |   -1.02 2542 |   -7.87 2069 |  Hofstra
2375  Diana Szakolczi           =  -1.48      197  |   -0.85 2308 |   -0.63 2209 |  -23.74 2820 |  Southeastern La.
2376  Sidney Skrobot            =  -1.48       96  |   -1.97 2939 |   +0.49 1051 |  -12.72 2376 |  Western Ill.
2377  Leyla Minor               =  -1.48      216  |   -1.18 2540 |   -0.30 1907 |   -6.67 1979 |  UNC Greensboro
2378  Anna Lassan               =  -1.48      110  |   -1.20 2553 |   -0.29 1877 |  -14.18 2448 |  Detroit Mercy
2379  Emma Kirby                =  -1.48      226  |   -1.13 2513 |   -0.36 1954 |  -10.96 2269 |  Sacred Heart
2380  Jazlyn Powell             =  -1.49       88  |   -0.62 2100 |   -0.86 2414 |  -21.44 2760 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Ella Averill              =  -1.49      140  |   -1.41 2695 |   -0.07 1634 |   -9.26 2174 |  Fordham
2382  Kendall Lacoste           =  -1.49      116  |   -0.93 2367 |   -0.56 2134 |  -17.90 2616 |  West Florida
2383  Shariah Baynes            =  -1.49      199  |   -0.93 2364 |   -0.56 2141 |   +0.68 1394 |  UMBC
2384  Hildur Gunnsteinsdóttir   =  -1.49      185  |   -0.72 2202 |   -0.77 2338 |  -10.65 2258 |  Boston U.
2385  Breayah Jefferson         =  -1.50      118  |   -0.43 1923 |   -1.07 2577 |  -24.05 2836 |  Morehead St.
2386  Ashley Childers           =  -1.51      166  |   -0.54 2034 |   -0.96 2494 |   -9.29 2178 |  Cornell
2387  Brenae Jones-Grant        =  -1.51      175  |   -1.52 2767 |   +0.01 1540 |  -14.47 2467 |  Queens (NC)
2388  Liana Salamone            =  -1.51      287  |   -1.04 2445 |   -0.47 2061 |  -10.73 2261 |  Central Conn. St.
2389  Morane Dossou             =  -1.51      175  |   -0.19 1670 |   -1.33 2726 |   -6.60 1974 |  UT Arlington
2390  Makayla Minshall          =  -1.52      162  |   -0.55 2037 |   -0.97 2498 |  -18.23 2633 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Tasha Chudy               =  -1.52      163  |   +0.24 1292 |   -1.75 2905 |  -14.08 2441 |  Lafayette
2392  Kayla Stidham             =  -1.52      119  |   -0.87 2326 |   -0.65 2230 |   -5.65 1909 |  Bowling Green
2393  Meioshe Mason             =  -1.52      160  |   -0.18 1666 |   -1.34 2732 |  -19.87 2709 |  Eastern Ill.
2394  Anyra Wilson              =  -1.52      285  |   -1.09 2481 |   -0.43 2019 |   -4.83 1850 |  Nicholls
2395  Yolanda Floyd             =  -1.52      204  |   -0.57 2057 |   -0.96 2488 |  -16.57 2566 |  Presbyterian
2396  Katie Duncan              =  -1.53      184  |   -0.68 2158 |   -0.84 2397 |  -11.14 2279 |  New Mexico
2397  Maci Rhoades              =  -1.53      172  |   -0.80 2265 |   -0.73 2298 |  -15.36 2515 |  Valparaiso
2398  Carlotta Cocuzza          =  -1.53      163  |   -0.63 2108 |   -0.90 2449 |   -9.78 2201 |  CSUN
2399  Laniah Davis              =  -1.53      133  |   -1.26 2594 |   -0.28 1868 |  -11.44 2300 |  NIU
2400  Summer Faleafa            =  -1.54      226  |   -1.54 2779 |   +0.01 1545 |  -10.09 2218 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Savannah Stoker           =  -1.54      222  |   +0.67  947 |   -2.21 3006 |  -14.93 2494 |  Utah Tech
2402  Meg Lucas                 =  -1.54      328  |   -0.64 2109 |   -0.91 2453 |   -8.77 2136 |  Buffalo
2403  Monica Williams           =  -1.54      160  |   -2.41 3029 |   +0.87  700 |   -8.98 2153 |  Ohio
2404  Kennedi Alexander         =  -1.55      205  |   -0.26 1746 |   -1.28 2705 |  -12.80 2384 |  Lamar University
2405  Lea Vukic                 =  -1.55      181  |   -2.04 2959 |   +0.49 1056 |   -4.82 1848 |  Yale
2406  Lisa Thompson             =  -1.56      210  |   -0.43 1925 |   -1.12 2612 |  -17.25 2589 |  Utah St.
2407  Kylie Morris              =  -1.56      155  |   -0.80 2269 |   -0.75 2324 |  -14.99 2497 |  LIU
2408  Chelsea Dike              =  -1.56       83  |   -0.97 2394 |   -0.59 2163 |  -18.40 2637 |  East Carolina
2409  Graecyn Parahi            =  -1.56      205  |   -1.21 2560 |   -0.35 1952 |  -14.93 2493 |  UC Riverside
2410  Ashari Cassell            =  -1.56      148  |   -0.48 1970 |   -1.08 2583 |  -11.04 2275 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Lilly Amor                =  -1.56      235  |   +0.75  891 |   -2.32 3024 |   -2.72 1676 |  San Diego
2412  Valerie Norwood           =  -1.56      114  |   -1.29 2613 |   -0.27 1865 |  -13.43 2416 |  New Mexico
2413  Grecia Ferrer Leal        =  -1.57      266  |   -2.29 3020 |   +0.72  825 |   -5.59 1903 |  FIU
2414  Ashley Buragas            =  -1.57      223  |   -0.65 2124 |   -0.92 2465 |  -15.23 2508 |  Le Moyne
2415  Alexica Murphy            =  -1.57      177  |   -0.32 1800 |   -1.25 2683 |  -10.45 2242 |  South Carolina St.
2416  Madison Bob               =  -1.57      211  |   -0.22 1696 |   -1.35 2740 |   -3.69 1759 |  George Mason
2417  Mariah Knight             =  -1.57      129  |   -0.94 2376 |   -0.63 2211 |  -26.62 2913 |  Georgia St.
2418  Amerie Flowers            =  -1.57      159  |   -0.60 2075 |   -0.98 2509 |   -6.04 1936 |  Indiana St.
2419  Jessica Borders           =  -1.57       94  |   -0.81 2274 |   -0.77 2337 |  -21.39 2758 |  UTRGV
2420  Kristina Rakotobe         =  -1.58      201  |   -0.96 2389 |   -0.62 2194 |   -7.38 2040 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Dresha Moore              =  -1.58      199  |   -0.53 2012 |   -1.05 2569 |  -17.23 2587 |  CSU Bakersfield
2422  Avery Knapp               =  -1.58      100  |   -0.98 2405 |   -0.60 2169 |  -26.22 2904 |  Cal Poly
2423  Carley Voce               =  -1.58       95  |   -1.38 2681 |   -0.20 1789 |  -17.84 2615 |  Lafayette
2424  Jovana Spasovski          =  -1.59      118  |   -1.55 2784 |   -0.03 1590 |  -19.60 2692 |  Tarleton St.
2425  Klea Kaci                 =  -1.59      102  |   -1.34 2643 |   -0.25 1839 |  -13.11 2401 |  Wichita St.
2426  Desi Taylor               =  -1.59      204  |   -1.02 2435 |   -0.56 2140 |  -20.44 2727 |  UMES
2427  Kailey Starks             =  -1.59      200  |   -0.45 1941 |   -1.13 2619 |   -7.73 2056 |  Western Mich.
2428  Ana Zesati                =  -1.59      178  |   -0.61 2091 |   -0.98 2516 |  -10.19 2227 |  Manhattan
2429  Presly Samz               =  -1.60      138  |   -1.30 2620 |   -0.30 1896 |  -18.85 2662 |  Lipscomb
2430  Laynee Torres-Kahapea     =  -1.60      298  |   -0.88 2332 |   -0.71 2285 |  -15.79 2529 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Norah Moo                 =  -1.60      228  |   -0.78 2250 |   -0.82 2375 |   -8.93 2150 |  UNLV
2432  Lana Korićanac            =  -1.60      102  |   -0.89 2337 |   -0.71 2277 |  -19.75 2701 |  Eastern Ill.
2433  Na-kyah Williams          =  -1.60      188  |   -1.95 2929 |   +0.35 1191 |  -13.10 2400 |  Central Conn. St.
2434  Jenna Van Schaik          =  -1.60       82  |   -0.82 2286 |   -0.78 2343 |   -1.91 1611 |  Illinois St.
2435  Macy Wike                 =  -1.60      102  |   -0.01 1517 |   -1.59 2849 |   -8.42 2111 |  USC Upstate
2436  Gia Powell                =  -1.60      264  |   -1.11 2492 |   -0.50 2071 |   -6.64 1977 |  Brown
2437  Mydrea Moore              =  -1.61      182  |   -1.06 2462 |   -0.54 2118 |  -17.97 2622 |  CSU Bakersfield
2438  Ari Mason                 =  -1.61       97  |   -1.10 2491 |   -0.50 2078 |  -23.80 2827 |  LSU New Orleans
2439  Ysabella Von Seipler      =  -1.61      121  |   -0.52 2003 |   -1.09 2591 |  -27.79 2939 |  Cal Poly
2440  Mya Cotto                 =  -1.61      252  |   -1.64 2825 |   +0.03 1510 |  -13.47 2420 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Maleyni Tolliver          =  -1.62      162  |   -0.61 2092 |   -1.01 2529 |  -17.58 2602 |  San Jose St.
2442  Savannah Rowland          =  -1.62      136  |   -1.38 2672 |   -0.25 1837 |  -31.68 3001 |  Bellarmine
2443  Anise Geiger              =  -1.63      133  |   +0.53 1059 |   -2.16 2997 |  -30.47 2983 |  Delaware St.
2444  Lexi Primus               =  -1.63      224  |   -0.36 1847 |   -1.27 2699 |  -16.06 2543 |  Lipscomb
2445  MG Talle                  =  -1.63      243  |   -1.55 2788 |   -0.08 1640 |   -4.49 1817 |  Dayton
2446  Peyton Bradley            =  -1.64      186  |   -0.54 2030 |   -1.09 2593 |   -8.03 2080 |  UAB
2447  Ryan Oldaker              =  -1.64      199  |   -1.48 2742 |   -0.16 1748 |   -9.72 2198 |  Marist
2448  Sidni Middleton           =  -1.64      194  |   -0.93 2363 |   -0.72 2286 |  -16.02 2538 |  UT Martin
2449  MADDIE.PENNEY             =  -1.64      194  |   -0.41 1905 |   -1.23 2673 |  -17.96 2621 |  UT Martin
2450  Olivia Grgicevich Lassey  =  -1.65      257  |   -1.11 2499 |   -0.53 2109 |   -8.72 2130 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Sydnie Rodriguez          =  -1.65      230  |   -0.78 2249 |   -0.87 2425 |  -13.04 2398 |  San Jose St.
2452  Angel Wilkinson           =  -1.65      224  |   -2.08 2968 |   +0.43 1103 |  -13.22 2405 |  Grambling
2453  Shaneka Campbell          =  -1.65       91  |   -0.14 1623 |   -1.52 2811 |   -5.65 1911 |  Richmond
2454  Caroline Thiel            =  -1.66       83  |   -0.72 2194 |   -0.94 2476 |  -15.05 2501 |  Charlotte
2455  Ryiah Wilson              =  -1.66      120  |   -1.52 2764 |   -0.14 1730 |  -11.06 2276 |  Winthrop
2456  Jesstynie Scott           =  -1.66      215  |   -1.19 2550 |   -0.47 2060 |   -9.14 2166 |  Longwood
2457  Anna Hamilton             =  -1.67      198  |   -0.65 2134 |   -1.01 2535 |  -21.44 2759 |  Northern Ky.
2458  Alanah Pooler             =  -1.67      161  |   -0.99 2411 |   -0.68 2252 |  -17.67 2606 |  Alabama St.
2459  Venla Ulander             =  -1.67      167  |   -1.38 2676 |   -0.29 1889 |  -14.88 2488 |  North Ala.
2460  Kamrah Banks              =  -1.67      114  |   -1.75 2873 |   +0.08 1477 |  -22.82 2792 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Skylar White              =  -1.68       81  |   -1.22 2573 |   -0.46 2050 |  -31.78 3003 |  Alabama A&M
2462  Zoe Guice                 =  -1.68      240  |   -0.49 1973 |   -1.20 2654 |  -18.47 2641 |  Eastern Mich.
2463  Kayla Solomon             =  -1.68      236  |   -1.06 2463 |   -0.62 2196 |   -1.91 1612 |  UMass Lowell
2464  Evelini Smith             =  -1.69      145  |   +0.37 1177 |   -2.05 2975 |   -6.35 1958 |  Oregon St.
2465  Anistan Leu               =  -1.69      147  |   -0.96 2390 |   -0.73 2293 |  -12.75 2379 |  Omaha
2466  N'Kiyah Burge             =  -1.69      107  |   -0.97 2400 |   -0.71 2283 |  -18.07 2627 |  UIW
2467  Chazlyn Dettor            =  -1.69      139  |   -1.10 2489 |   -0.59 2159 |  -15.03 2500 |  UTRGV
2468  Mani Piljevic             =  -1.69      200  |   -1.05 2455 |   -0.64 2215 |   -9.58 2192 |  Fla. Atlantic
2469  Lexi Castator             =  -1.69      181  |   -0.67 2146 |   -1.02 2548 |   -5.84 1924 |  USC Upstate
2470  Kenaya Klintman           =  -1.69      255  |   -0.72 2205 |   -0.97 2499 |  -17.76 2610 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Lily Espelet              =  -1.69      210  |   -0.50 1988 |   -1.20 2655 |  -16.95 2579 |  UT Martin
2472  Amarah Streiff            =  -1.70      166  |   -1.00 2420 |   -0.70 2267 |   -8.67 2127 |  Colgate
2473  Faith Acker               =  -1.70      116  |   -0.40 1893 |   -1.30 2712 |  -15.24 2510 |  SFA
2474  Niveya Henley             =  -1.70      145  |   +0.06 1442 |   -1.76 2907 |  -17.71 2608 |  Saint Mary's (CA)
2475  Maddie Kiper              =  -1.70       89  |   -1.54 2780 |   -0.15 1745 |  -23.29 2807 |  Kent St.
2476  Jordan Meulemans          =  -1.70      300  |   -0.09 1585 |   -1.61 2853 |   -5.32 1881 |  Marquette
2477  Kaylani Polk              =  -1.70      195  |   -0.75 2222 |   -0.95 2487 |  -16.02 2537 |  UC Riverside
2478  Cristina Jones            =  -1.70      322  |   -0.26 1747 |   -1.44 2780 |   -3.51 1743 |  Seattle U
2479  Aaliyah Gayles            =  -1.71      264  |   -0.22 1695 |   -1.50 2803 |  -19.06 2672 |  Utah St.
2480  Ava Lamonica              =  -1.72      342  |   -0.96 2387 |   -0.76 2327 |   -9.10 2163 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Lexi Salazar              =  -1.72      192  |   -0.25 1734 |   -1.47 2793 |   -8.18 2089 |  American
2482  Karson Martin             =  -1.72      349  |   -0.36 1848 |   -1.36 2742 |   -7.48 2044 |  Tennessee Tech
2483  Kourtney Grossman         =  -1.72      151  |   -0.92 2359 |   -0.80 2355 |   -6.27 1953 |  Eastern Wash.
2484  Paulina Reichenauer       =  -1.72       95  |   -1.09 2478 |   -0.64 2214 |  -19.24 2679 |  Queens (NC)
2485  Ciniya Moore              =  -1.73      187  |   -0.47 1954 |   -1.26 2690 |   -6.68 1981 |  Yale
2486  Kimora Berry              =  -1.73      121  |   -0.69 2168 |   -1.04 2555 |  -20.91 2741 |  Niagara
2487  Kyra Taylor               =  -1.73       88  |   -1.72 2860 |   -0.01 1559 |  -13.54 2424 |  Winthrop
2488  Alexa Hocevar             =  -1.73      243  |   -0.38 1871 |   -1.35 2737 |   -2.79 1683 |  Cleveland St.
2489  Denika Lightbourne        =  -1.74      233  |   -0.61 2090 |   -1.13 2617 |   -9.18 2168 |  FGCU
2490  Dylan Swindle             =  -1.74      239  |   +0.23 1305 |   -1.97 2953 |   -8.05 2083 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Kylah Silver              =  -1.74      187  |   -1.21 2561 |   -0.53 2105 |   -7.63 2051 |  Providence
2492  Audrey Chen               =  -1.74      190  |   -0.72 2204 |   -1.02 2540 |  -10.53 2249 |  Cornell
2493  Evangelia Paulk           =  -1.74      102  |   -0.34 1827 |   -1.40 2762 |   -1.19 1566 |  Iowa St.
2494  Ugne Sirtautaite          =  -1.74      214  |   -1.43 2706 |   -0.31 1915 |   -8.01 2078 |  Fordham
2495  Sini Luukkonen            =  -1.75      238  |   -0.34 1818 |   -1.41 2766 |  -15.62 2523 |  Kent St.
2496  Ciona Wells               =  -1.75      159  |   -1.40 2686 |   -0.35 1947 |  -12.89 2387 |  North Dakota
2497  Rosalie Mercille          =  -1.75      287  |   -0.09 1578 |   -1.67 2875 |  -12.09 2337 |  Loyola Chicago
2498  Kendall Sneed             =  -1.76      215  |   -0.99 2414 |   -0.76 2330 |   -9.88 2208 |  East Carolina
2499  Emmanuelle Broude         =  -1.76      141  |   -1.41 2689 |   -0.35 1953 |  -14.71 2481 |  Wofford
2500  Tuana Coskun              =  -1.76      248  |   -1.17 2539 |   -0.59 2160 |   -8.19 2090 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Petra Bozan               =  -1.76      272  |   -0.03 1532 |   -1.73 2895 |  -17.08 2581 |  Penn St.
2502  Jesslynn Jalomo           =  -1.77      145  |   -0.64 2118 |   -1.12 2610 |  -12.68 2375 |  UTRGV
2503  Jayden Terry              =  -1.77      252  |   +0.47 1109 |   -2.23 3009 |  -16.05 2541 |  Wright St.
2504  Aaliyah Grant             =  -1.77      219  |   -1.72 2855 |   -0.05 1611 |  -22.67 2786 |  N.C. Central
2505  Saniah Tyler              =  -1.77      225  |   -1.69 2847 |   -0.08 1646 |  -14.45 2465 |  Lindenwood
2506  Kate McGinnis             =  -1.77      155  |   +0.13 1390 |   -1.90 2940 |  -14.16 2446 |  Belmont
2507  Yasmine Djibril           =  -1.77      224  |   -1.91 2922 |   +0.14 1401 |   -9.05 2156 |  Canisius
2508  Zoe Richardson            =  -1.77      100  |   -1.74 2871 |   -0.03 1588 |  -13.99 2437 |  USC Upstate
2509  Keiryn McGuff             =  -1.77       84  |   -0.79 2255 |   -0.99 2522 |   -6.96 2008 |  San Francisco
2510  Makylah Moore             =  -1.78      288  |   -0.39 1883 |   -1.38 2754 |  -18.88 2664 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Fleur Gamal               =  -1.78      143  |   -1.45 2726 |   -0.33 1927 |  -11.07 2277 |  Colgate
2512  Arly Zapata               =  -1.78      120  |   -1.05 2451 |   -0.73 2299 |  -25.92 2897 |  Coppin St.
2513  Amber Furch               =  -1.78      113  |   -0.72 2206 |   -1.06 2572 |  -24.77 2858 |  Long Beach St.
2514  Maya Summerville          =  -1.78      120  |   -1.73 2863 |   -0.06 1619 |  -10.15 2222 |  Northeastern
2515  Monet Witherspoon         =  -1.79       87  |   -1.03 2440 |   -0.75 2323 |  -14.69 2480 |  Brown
2516  Janette Aarnio            =  -1.80      295  |   +0.31 1229 |   -2.12 2988 |  -13.94 2436 |  UTRGV
2517  Devyn Quigley             =  -1.81      296  |   +0.18 1351 |   -1.98 2961 |  -18.10 2629 |  Penn St.
2518  Katie Ledden              =  -1.81       81  |   -1.66 2834 |   -0.15 1738 |  -20.03 2713 |  Sacred Heart
2519  Danijela Kujovic          =  -1.81      142  |   -0.37 1857 |   -1.44 2779 |  -22.67 2784 |  Long Beach St.
2520  Rhianna Battles           =  -1.81      110  |   -1.31 2628 |   -0.51 2081 |  -20.83 2737 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Talia Kemp                =  -1.81      239  |   -0.95 2380 |   -0.87 2419 |  -14.93 2495 |  Little Rock
2522  Braelynn Barnett          =  -1.82      109  |   -1.26 2600 |   -0.55 2126 |   -8.34 2103 |  San Diego
2523  Rebecca Moors             =  -1.82      231  |   -0.36 1849 |   -1.46 2789 |  -11.25 2291 |  Hawaii
2524  Rachel Griffin            =  -1.82      111  |   -1.48 2744 |   -0.34 1939 |  -23.65 2817 |  Alabama St.
2525  Liv Blomkvist             =  -1.82      180  |   -0.90 2347 |   -0.92 2461 |  -16.25 2554 |  Wyoming
2526  Arissa Jenkins            =  -1.82       88  |   -0.71 2192 |   -1.11 2602 |  -19.86 2708 |  Kennesaw St.
2527  Cici Hernandez            =  -1.82      236  |   -0.21 1687 |   -1.61 2856 |   -8.84 2141 |  Mercyhurst
2528  Missy Nuku                =  -1.83      196  |   -2.29 3017 |   +0.46 1075 |  -13.66 2428 |  Sacred Heart
2529  Noelia Mourino            =  -1.83      125  |   -0.99 2408 |   -0.84 2389 |   -3.80 1767 |  San Francisco
2530  Katie Criswell            =  -1.83      218  |   -1.08 2470 |   -0.75 2322 |  -13.01 2396 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Ana Conde                 =  -1.83      124  |   -0.35 1834 |   -1.48 2798 |  -25.15 2875 |  Denver
2532  Nykira Arrington          =  -1.83      115  |   -1.42 2704 |   -0.41 2002 |  -18.79 2656 |  Queens (NC)
2533  Karris Allen              =  -1.83      262  |   -0.33 1816 |   -1.50 2804 |  -18.49 2644 |  Southeast Mo. St.
2534  Sophie Chard Peloquin     =  -1.84       84  |   -0.04 1543 |   -1.79 2914 |  -26.61 2910 |  UT Martin
2535  Liem Bastekar             =  -1.84       88  |   -1.23 2575 |   -0.61 2183 |  -29.80 2970 |  Niagara
2536  Imani Warren              =  -1.84      224  |   -1.72 2859 |   -0.12 1695 |   -2.08 1626 |  UTEP
2537  Cece Bonner               =  -1.84      228  |   -0.49 1979 |   -1.35 2736 |  -12.14 2342 |  Oakland
2538  Rylie Beers               =  -1.84      116  |   -1.64 2827 |   -0.20 1786 |  -19.35 2682 |  Belmont
2539  Trista Whitney            =  -1.84       96  |   -0.30 1774 |   -1.54 2831 |  -23.33 2808 |  UMES
2540  Angie Smith               =  -1.84      205  |   -1.47 2738 |   -0.37 1971 |  -13.90 2432 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Olivia Young              =  -1.84      343  |   -1.75 2878 |   -0.09 1662 |   -5.47 1893 |  Brown
2542  Carla Baguda              =  -1.85      113  |   -1.83 2896 |   -0.02 1574 |  -22.47 2782 |  Samford
2543  Page Greenburg            =  -1.85      148  |   -0.66 2136 |   -1.19 2649 |   -7.17 2025 |  Robert Morris
2544  Sydney Pettis             =  -1.85       96  |   -1.38 2679 |   -0.47 2055 |  -38.56 3057 |  Texas Southern
2545  Alexis Davis              =  -1.85      148  |   -2.13 2979 |   +0.27 1257 |  -17.57 2601 |  Norfolk St.
2546  Brooke Murrell            =  -1.85      202  |   -1.25 2592 |   -0.60 2176 |  -21.72 2763 |  Denver
2547  Brenna Rucker             =  -1.86      260  |   -1.68 2842 |   -0.18 1769 |  -14.35 2459 |  Lindenwood
2548  Kailani Merrell           =  -1.86      119  |   -1.72 2857 |   -0.14 1731 |   -8.93 2151 |  George Mason
2549  Emily VanTimmeren         =  -1.86      136  |   -1.06 2461 |   -0.80 2360 |  -12.01 2335 |  Western Mich.
2550  Mya Crawford              =  -1.87      235  |   -1.00 2421 |   -0.87 2418 |  -13.01 2395 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Karly Fischer             =  -1.87      196  |   -1.53 2772 |   -0.34 1943 |  -11.18 2283 |  Marist
2552  Carlota Rey Martinez      =  -1.88       92  |   -1.51 2754 |   -0.37 1964 |  -12.65 2371 |  Bradley
2553  Niylia Wilkins            =  -1.88       95  |   -1.04 2443 |   -0.84 2390 |  -25.14 2874 |  Norfolk St.
2554  Hayley Johnson            =  -1.88       86  |   -1.46 2732 |   -0.42 2012 |  -21.55 2762 |  Wyoming
2555  Hannah Smith              =  -1.88      224  |   -0.43 1926 |   -1.45 2784 |  -14.05 2440 |  Troy
2556  Nevaeh Williams           =  -1.88      174  |   -1.58 2800 |   -0.30 1899 |  -23.05 2800 |  Central Mich.
2557  Arlisha Boston            =  -1.88       99  |   -1.18 2543 |   -0.70 2272 |  -18.35 2636 |  Hampton
2558  Acacia Hayes              =  -1.88      204  |   -1.14 2527 |   -0.74 2311 |  -22.46 2781 |  Utah St.
2559  Makayla Roberson          =  -1.88      238  |   -1.23 2579 |   -0.65 2234 |  -14.37 2460 |  Samford
2560  Bella Edwards             =  -1.88       86  |   -0.69 2173 |   -1.19 2648 |  -20.81 2736 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Kateri Poole              =  -1.89      151  |   -1.35 2652 |   -0.53 2110 |   +2.97 1205 |  Arkansas
2562  Brooklin Dailey           =  -1.89      231  |   -1.44 2718 |   -0.45 2036 |  -10.43 2239 |  Drake
2563  Zoe Mesuch                =  -1.89      357  |   +0.14 1386 |   -2.02 2969 |   -7.27 2032 |  Navy
2564  Kamryn Grant              =  -1.89      205  |   -1.35 2650 |   -0.54 2117 |  -16.86 2577 |  Florida A&M
2565  Alondra Lizama            =  -1.89       90  |   -0.30 1776 |   -1.59 2847 |  -29.34 2964 |  Northern Ariz.
2566  Kailey Kalet              =  -1.89      157  |   -0.74 2219 |   -1.15 2628 |   -5.55 1901 |  Loyola Maryland
2567  NiYonna Asbelle           =  -1.89      264  |   -1.74 2872 |   -0.15 1743 |  -14.54 2471 |  UNC Asheville
2568  Avani Tella               =  -1.90      138  |   -2.51 3042 |   +0.61  927 |   -6.23 1951 |  Mercer
2569  Taliah Martin             =  -1.90       87  |   -1.55 2787 |   -0.35 1945 |  -23.75 2821 |  Troy
2570  Ophir Weintraub           =  -1.90      139  |   -1.66 2835 |   -0.24 1831 |  -25.60 2888 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Ella Wedin                =  -1.91      145  |   -0.89 2335 |   -1.02 2544 |  -18.90 2665 |  Saint Mary's (CA)
2572  Kennedy Horton            =  -1.91      126  |   -0.39 1882 |   -1.52 2818 |  -23.12 2801 |  UT Martin
2573  Megan Campbell            =  -1.92      115  |   +0.09 1416 |   -2.01 2966 |  -16.41 2560 |  Wright St.
2574  Hailey Jackson            =  -1.92      228  |   -0.75 2223 |   -1.17 2639 |   -6.42 1963 |  UAB
2575  Isis Johnson-Musah        =  -1.92      175  |   -1.07 2468 |   -0.85 2400 |   -9.90 2210 |  Charlotte
2576  Maddie Vejsicky           =  -1.92      193  |   -0.95 2385 |   -0.97 2501 |  -13.46 2419 |  Valparaiso
2577  Dylande Innocent          =  -1.93      106  |   -0.13 1616 |   -1.80 2915 |  -23.83 2829 |  Presbyterian
2578  Abby Eller                =  -1.93      100  |   -1.51 2757 |   -0.42 2013 |  -17.24 2588 |  Wofford
2579  Senoj Jones               =  -1.93      260  |   -1.97 2941 |   +0.04 1502 |  -13.50 2422 |  Little Rock
2580  Alahnna Simpson           =  -1.93      154  |   -0.19 1674 |   -1.74 2902 |  -23.85 2830 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Anna Becker               =  -1.93      252  |   -1.33 2641 |   -0.60 2171 |  -10.46 2244 |  Drake
2582  Princess Anderson         =  -1.94      251  |   -1.51 2756 |   -0.42 2017 |  -15.89 2531 |  Grambling
2583  Shayla Cordis             =  -1.94      124  |   -1.14 2523 |   -0.81 2367 |  -25.01 2868 |  Northern Ariz.
2584  Claudia Crespo Sanchez    =  -1.94      161  |   -1.03 2442 |   -0.91 2456 |  -25.50 2886 |  Merrimack
2585  Raimi McCrary             =  -1.94       84  |   +0.17 1362 |   -2.11 2987 |   -9.49 2187 |  Abilene Christian
2586  Hana Predojevic           =  -1.95      249  |   +0.34 1194 |   -2.29 3019 |  -15.71 2528 |  Campbell
2587  Chrishawn Coleman         =  -1.95      238  |   -0.81 2273 |   -1.15 2626 |  -14.51 2470 |  Kansas City
2588  Ana Oliveira Dias         =  -1.95      166  |   -0.32 1804 |   -1.63 2863 |  -21.72 2764 |  Georgia St.
2589  Samaria Taylor            =  -1.95       94  |   -1.44 2721 |   -0.51 2085 |  -29.30 2962 |  Morehead St.
2590  Kayla Hopson              =  -1.95      234  |   -0.93 2369 |   -1.03 2553 |  -11.80 2323 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Shaila Forman             =  -1.95      220  |   -0.80 2272 |   -1.15 2630 |  -16.11 2545 |  Lamar University
2592  Lilah Turnbull            =  -1.96      178  |   -2.46 3033 |   +0.50 1035 |  -26.49 2906 |  Central Mich.
2593  Ebba Zalamans             =  -1.96      162  |   -0.76 2230 |   -1.20 2661 |  -18.63 2648 |  West Florida
2594  Kylani Rookstool          =  -1.97      300  |   -0.47 1952 |   -1.50 2805 |  -18.78 2654 |  Utah St.
2595  Kennedy Moore             =  -1.97       96  |   -0.97 2398 |   -0.99 2525 |  -22.31 2778 |  Montana
2596  Hannah Richardson         =  -1.97      110  |   -0.44 1927 |   -1.53 2822 |  -23.87 2831 |  Lipscomb
2597  Zhen Verburgt             =  -1.97      201  |   -1.30 2626 |   -0.66 2246 |  -16.03 2539 |  Ball St.
2598  Ava Black                 =  -1.97      265  |   -0.73 2210 |   -1.23 2676 |  -16.79 2574 |  Penn St.
2599  Sol Depetris              =  -1.97      138  |   -0.17 1646 |   -1.80 2916 |   -9.29 2177 |  Bowling Green
2600  Sara Menendez             =  -1.97      102  |   -0.64 2117 |   -1.33 2727 |  -22.83 2793 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Londyn Walker             =  -1.98      186  |   -1.35 2653 |   -0.62 2205 |  -18.94 2668 |  Alabama St.
2602  Olivia Johnson            =  -1.98      128  |   -1.73 2865 |   -0.25 1841 |  -18.65 2649 |  UNC Asheville
2603  Amaris Timmons            =  -1.98       97  |   -1.26 2595 |   -0.72 2290 |  -14.28 2454 |  Purdue Fort Wayne
2604  London Gamble             =  -1.98      194  |   -1.30 2619 |   -0.69 2259 |  -16.78 2573 |  UC Riverside
2605  Lanae Riley               =  -1.98      269  |   -0.26 1738 |   -1.73 2896 |  -15.97 2536 |  Morehead St.
2606  Madison Johnson           =  -1.98      173  |   -2.34 3026 |   +0.36 1177 |  -19.81 2705 |  CSU Bakersfield
2607  Anna Rodgers              =  -1.99      178  |   -1.37 2667 |   -0.61 2185 |  -28.37 2947 |  Bellarmine
2608  Dalanna Carter            =  -1.99      289  |   -0.47 1959 |   -1.52 2812 |   -8.65 2125 |  Old Dominion
2609  Audia Young               =  -1.99       86  |   -0.45 1940 |   -1.53 2825 |  -19.17 2677 |  Charlotte
2610  Payton Dunbar             =  -1.99      192  |   -0.31 1792 |   -1.68 2877 |  -10.45 2243 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Jah'Naesia Spiers         =  -1.99       81  |   -1.46 2734 |   -0.53 2106 |  -18.85 2661 |  Mercer
2612  Brooke Paquette           =  -1.99      247  |   -1.05 2454 |   -0.94 2477 |  -18.59 2647 |  Stonehill
2613  Jarius Powers             =  -1.99      211  |   -1.89 2914 |   -0.10 1673 |  -14.61 2475 |  Lindenwood
2614  Reneyia Pickering         =  -2.00      223  |   -0.57 2052 |   -1.43 2771 |  -11.21 2287 |  Lafayette
2615  Jessica Woods             =  -2.00      297  |   -0.75 2221 |   -1.25 2689 |  -14.03 2438 |  Campbell
2616  Kailani Lindsey           =  -2.00      173  |   -1.13 2521 |   -0.87 2423 |   -7.20 2030 |  Eastern Ky.
2617  Jasmine Perry             =  -2.01      186  |   -0.19 1673 |   -1.82 2918 |  -15.23 2509 |  Loyola Chicago
2618  Claudia Marina Gonzalez   =  -2.01      193  |   -1.27 2605 |   -0.74 2308 |  -20.87 2739 |  Merrimack
2619  Janavia Gage              =  -2.01      118  |   -1.95 2932 |   -0.06 1626 |  -14.20 2449 |  Charlotte
2620  Charlese McClendon        =  -2.01      167  |   -1.31 2629 |   -0.71 2276 |  -19.65 2694 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Gemma Wichmann            =  -2.02      207  |   -1.57 2797 |   -0.45 2044 |  -14.74 2483 |  Loyola Chicago
2622  Ava Sollenne              =  -2.03      103  |   -1.21 2558 |   -0.82 2374 |  -17.52 2598 |  Quinnipiac
2623  Azjah Reeves              =  -2.03      175  |   -0.89 2334 |   -1.14 2623 |  -19.86 2707 |  Presbyterian
2624  Ane Valle                 =  -2.03      260  |   -1.68 2845 |   -0.35 1949 |  -12.45 2364 |  FDU
2625  Natiah Nelson             =  -2.03      218  |   -1.53 2771 |   -0.50 2077 |   -8.32 2102 |  Toledo
2626  Julia Webster             =  -2.04      178  |   -1.22 2574 |   -0.81 2372 |  -20.31 2721 |  Stonehill
2627  Paige Lofing              =  -2.04      166  |   -0.63 2103 |   -1.41 2768 |  -13.78 2430 |  Montana
2628  Stephanie Utomi           =  -2.04      246  |   -1.30 2616 |   -0.74 2312 |   -8.32 2101 |  Detroit Mercy
2629  Yasmeen Brightwell        =  -2.04      119  |   -1.01 2425 |   -1.03 2554 |  -24.09 2837 |  Presbyterian
2630  Claire Gregwer            =  -2.04      322  |   -0.61 2085 |   -1.44 2776 |   -5.32 1880 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Jana Nogues               =  -2.04      277  |   -1.35 2649 |   -0.69 2265 |  -11.64 2313 |  Valparaiso
2632  Elliott Jessup            =  -2.04      130  |   -1.38 2678 |   -0.66 2241 |  -20.39 2724 |  Alabama St.
2633  Paula Acin                =  -2.05      126  |   -2.06 2962 |   +0.01 1534 |  -12.74 2377 |  FIU
2634  Riley Rismiller           =  -2.05      181  |   -1.30 2627 |   -0.74 2313 |  -20.08 2716 |  Kent St.
2635  Anna Campanelli           =  -2.06      153  |   -2.02 2954 |   -0.03 1589 |  -21.51 2761 |  Kent St.
2636  Naima Diawara             =  -2.06      228  |   -0.61 2087 |   -1.45 2785 |   -8.90 2148 |  Detroit Mercy
2637  Kamryn McLaurin           =  -2.06      200  |   -1.86 2905 |   -0.19 1783 |  -19.26 2680 |  UTRGV
2638  Nandinkhusel Nyamjav      =  -2.06      247  |   -0.09 1587 |   -1.97 2956 |  -17.99 2624 |  Tennessee St.
2639  Shun'teria Anumele        =  -2.07      117  |   -1.33 2639 |   -0.74 2302 |  -24.63 2851 |  Alabama A&M
2640  Laura Vera Ramirez        =  -2.07      288  |   -1.40 2683 |   -0.67 2249 |   -9.86 2205 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Kyla Hayes                =  -2.07      180  |   +0.02 1489 |   -2.08 2983 |   -6.01 1933 |  St. Bonaventure
2642  Ashantay Noble            =  -2.07      193  |   -2.15 2982 |   +0.08 1469 |  -17.50 2596 |  Queens (NC)
2643  Giselle Dogan             =  -2.07      109  |   -0.79 2256 |   -1.28 2707 |  -15.27 2511 |  SIUE
2644  Hannah Wallace            =  -2.07      127  |   -1.43 2709 |   -0.64 2219 |  -16.69 2571 |  Sam Houston
2645  Sidney Smith              =  -2.07      128  |   -0.26 1745 |   -1.81 2917 |  -16.16 2548 |  Elon
2646  Wesleigh Fergsuon         =  -2.08      122  |   -0.72 2203 |   -1.36 2741 |  -25.97 2898 |  Mount St. Mary's
2647  Kimora Fagan              =  -2.08       91  |   -0.35 1837 |   -1.73 2894 |  -21.20 2751 |  Kansas City
2648  Josefine Enander          =  -2.08      157  |   -1.12 2504 |   -0.97 2496 |  -14.88 2490 |  McNeese
2649  Jalei Pillow              =  -2.09      196  |   -0.22 1692 |   -1.87 2931 |  -12.89 2386 |  FGCU
2650  Merit Innocent            =  -2.09      230  |   -0.12 1607 |   -1.97 2955 |  -28.16 2945 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Jaela Smith               =  -2.09      133  |   -1.02 2432 |   -1.07 2579 |  -29.57 2967 |  Alcorn
2652  Lauren Gerken             =  -2.10      275  |   -0.72 2195 |   -1.38 2751 |   -3.39 1725 |  Bowling Green
2653  Aaliyah Broadus           =  -2.10      160  |   -1.19 2551 |   -0.91 2452 |  -11.21 2286 |  Wichita St.
2654  Terren Coffil             =  -2.10      283  |   -0.45 1937 |   -1.65 2871 |  -13.29 2409 |  South Alabama
2655  Kenedie Haruna            =  -2.11      196  |   -1.44 2717 |   -0.66 2247 |  -19.75 2700 |  Niagara
2656  Sumer Lee                 =  -2.11      168  |   -0.91 2349 |   -1.20 2658 |  -22.88 2796 |  Cal Poly
2657  Ava Thomas                =  -2.11      199  |   -0.53 2017 |   -1.58 2845 |  -13.49 2421 |  Quinnipiac
2658  Susan Fahnbulleh          =  -2.11      166  |   -1.27 2607 |   -0.84 2388 |  -29.02 2957 |  Southeastern La.
2659  Gianna Nichols            =  -2.11      254  |   -0.32 1805 |   -1.79 2913 |  -16.39 2559 |  Le Moyne
2660  Maya Zilbershlag          =  -2.11      123  |   -1.10 2486 |   -1.01 2539 |   -7.05 2017 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Saoirse Smart             =  -2.13       99  |   -1.42 2703 |   -0.71 2279 |  -25.38 2883 |  Presbyterian
2662  Kamora Morgan             =  -2.14      222  |   -1.11 2497 |   -1.03 2550 |  -17.78 2612 |  Morehead St.
2663  Kristen Johnson           =  -2.14      183  |   -0.89 2338 |   -1.25 2682 |  -18.80 2658 |  Florida A&M
2664  Skyla Mastronardi         =  -2.14      127  |   -1.27 2601 |   -0.88 2434 |  -10.04 2215 |  William & Mary
2665  Kyera Thornsbury          =  -2.14      201  |   -0.62 2096 |   -1.52 2819 |  -12.77 2381 |  Jacksonville St.
2666  Madison Bush-Lewis        =  -2.14      218  |   -2.47 3034 |   +0.32 1213 |   -7.65 2053 |  Winthrop
2667  Riley Talbert             =  -2.14      214  |   -0.50 1990 |   -1.64 2868 |  -15.57 2521 |  Kennesaw St.
2668  Draya Wacker              =  -2.15      111  |   -0.27 1750 |   -1.88 2934 |  -11.59 2310 |  Weber St.
2669  Yazmin Edwards            =  -2.15      127  |   -2.00 2948 |   -0.15 1735 |  -11.17 2281 |  UMass Lowell
2670  Teresa Kiewiet            =  -2.15      170  |   -1.63 2823 |   -0.52 2096 |  -15.21 2505 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Nisaa Muhammad            =  -2.15      100  |   -1.56 2793 |   -0.59 2161 |  -14.63 2476 |  UT Arlington
2672  Alyssa Bowen              =  -2.16      143  |   -0.67 2143 |   -1.49 2802 |  -19.60 2691 |  Utah Tech
2673  Gentry Baldwin            =  -2.16      320  |   -0.55 2038 |   -1.61 2860 |  -20.18 2719 |  Oral Roberts
2674  Mathis Dritz              =  -2.16       85  |   -1.24 2588 |   -0.92 2466 |  -16.03 2540 |  Columbia
2675  Jordyn Coleman            =  -2.16      112  |   -1.43 2708 |   -0.73 2300 |  -18.81 2659 |  Delaware
2676  Ava Stoller               =  -2.17      322  |   -0.90 2345 |   -1.26 2696 |  -19.50 2688 |  Eastern Ill.
2677  Voldie Basana             =  -2.17      128  |   -1.99 2945 |   -0.19 1776 |  -15.52 2519 |  Providence
2678  Frode Flos van der Schans =  -2.18      109  |   -1.91 2923 |   -0.27 1858 |  -18.86 2663 |  FIU
2679  Corniya Clay              =  -2.18      183  |   -1.22 2563 |   -0.97 2497 |  -11.24 2290 |  Canisius
2680  Laura Di Stefano          =  -2.19      132  |   -2.02 2952 |   -0.17 1758 |   +2.16 1274 |  Tulsa


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Kyra Webb                 =  -2.19      152  |   -1.87 2907 |   -0.32 1923 |  -12.42 2360 |  Hawaii
2682  Jayla Koser               =  -2.19      213  |   -1.12 2507 |   -1.07 2578 |  -25.78 2892 |  Mount St. Mary's
2683  Mecca Alexander           =  -2.19      109  |   -0.92 2356 |   -1.28 2702 |  -28.12 2943 |  Cal Poly
2684  Charlotte Adams-Lopez     =  -2.19      287  |   -0.64 2116 |   -1.55 2833 |   -6.88 2000 |  Brown
2685  Meja Jägerskog            =  -2.20      101  |   +0.01 1501 |   -2.21 3003 |  -12.82 2385 |  Vermont
2686  Kaliya Perry              =  -2.20      266  |   -0.92 2355 |   -1.29 2708 |  -20.96 2743 |  UMES
2687  Delora Pricop             =  -2.21       97  |   -0.79 2262 |   -1.41 2767 |  -36.13 3046 |  Northwestern St.
2688  Falon Bedke               =  -2.21       81  |   -2.55 3046 |   +0.34 1196 |   -9.11 2164 |  Chattanooga
2689  Kendall Dykstra           =  -2.21      166  |   -1.04 2450 |   -1.17 2636 |  -19.12 2673 |  Utah Tech
2690  Asiah Baxter              =  -2.21      160  |   -1.29 2612 |   -0.92 2467 |  -12.66 2373 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Madison Watts             =  -2.21      195  |   -1.60 2812 |   -0.61 2186 |  -24.36 2845 |  Northern Ariz.
2692  Persais Williams          =  -2.22      182  |   -1.45 2729 |   -0.76 2329 |  -20.49 2728 |  Florida A&M
2693  Sophie Alexander          =  -2.22       91  |   -1.85 2902 |   -0.37 1961 |  -13.25 2407 |  Bowling Green
2694  Nyodie Guerard            =  -2.22      234  |   -2.21 3000 |   -0.01 1567 |  -24.94 2863 |  Mount St. Mary's
2695  Arene Iyekekpolor         =  -2.22      110  |   -1.17 2538 |   -1.05 2567 |  -30.78 2985 |  Alcorn
2696  Nalah Smith               =  -2.22      176  |   -2.28 3015 |   +0.06 1484 |  -12.91 2390 |  Brown
2697  Cadence Dykstra           =  -2.22      277  |   -2.15 2984 |   -0.08 1637 |  -14.58 2474 |  Lindenwood
2698  Sumayah McIntosh          =  -2.23      116  |   -2.04 2957 |   -0.19 1779 |  -24.01 2835 |  Alabama A&M
2699  Miracle Akpotayobo        =  -2.24       87  |   -1.71 2852 |   -0.53 2099 |  -31.22 2991 |  Alabama A&M
2700  Ashanti Dias              =  -2.24      163  |   -1.23 2576 |   -1.01 2536 |  -23.83 2828 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Nyah Hardy                =  -2.24      131  |   -1.91 2925 |   -0.33 1932 |  -25.82 2893 |  Eastern Ill.
2702  Maren McKenna             =  -2.24       90  |   -1.61 2817 |   -0.63 2213 |  -19.12 2674 |  Utah Valley
2703  Mason Borcherding         =  -2.24      119  |   -1.27 2603 |   -0.98 2508 |  -11.38 2297 |  Boise St.
2704  Mireia Mustaros           =  -2.24      234  |   -1.04 2444 |   -1.21 2663 |  -19.88 2710 |  Evansville
2705  Mariah Reed-Jones         =  -2.25      139  |   -1.43 2711 |   -0.81 2371 |  -25.84 2894 |  Mississippi Val.
2706  Kayla Sullivan            =  -2.26       96  |   -0.72 2196 |   -1.54 2829 |  -23.75 2822 |  Kennesaw St.
2707  Zala Srot                 =  -2.26      204  |   -0.58 2060 |   -1.68 2879 |  -11.04 2273 |  Fordham
2708  Mariah Hardy              =  -2.26      154  |   -1.58 2801 |   -0.68 2253 |  -10.85 2266 |  Bucknell
2709  Aliyah Collins            =  -2.26      256  |   -0.82 2285 |   -1.44 2783 |  -24.66 2854 |  Southeastern La.
2710  Emma Dasovich             =  -2.26      192  |   -1.29 2614 |   -0.97 2504 |  -25.06 2871 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Genesis Harris            =  -2.26      159  |   -2.08 2966 |   -0.19 1778 |  -20.62 2732 |  Tennessee St.
2712  Kate Donovan              =  -2.27      195  |   -1.37 2668 |   -0.89 2445 |   -4.65 1832 |  NJIT
2713  Avery Simmons             =  -2.27      103  |   -1.09 2480 |   -1.18 2642 |  -12.66 2372 |  Loyola Maryland
2714  TRINITY.BUTLER            =  -2.27      158  |   -1.09 2476 |   -1.19 2645 |  -11.30 2294 |  South Carolina St.
2715  Tanavia Turpin            =  -2.28      276  |   -1.77 2880 |   -0.51 2088 |  -12.07 2336 |  New Haven
2716  Ryan Davis                =  -2.28      164  |   -0.93 2371 |   -1.35 2739 |  -19.38 2683 |  Queens (NC)
2717  Dezuray McGill            =  -2.28      157  |   -1.68 2843 |   -0.60 2170 |  -12.22 2346 |  North Florida
2718  Alexa Washington          =  -2.28      212  |   -1.30 2621 |   -0.98 2515 |   -7.98 2077 |  North Florida
2719  Jaida Helm                =  -2.28      162  |   -0.85 2309 |   -1.43 2772 |  -27.21 2920 |  Delaware St.
2720  McKayla Miller            =  -2.29      251  |   -1.24 2584 |   -1.05 2568 |  -17.69 2607 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Comari Mitchell           =  -2.29      132  |   -2.51 3043 |   +0.21 1324 |  -12.33 2355 |  Hofstra
2722  Chasity Wilson            =  -2.29      191  |   -1.41 2687 |   -0.89 2441 |  -25.18 2877 |  UMES
2723  Jakyra Jackson            =  -2.30      208  |   -0.83 2293 |   -1.46 2792 |  -24.18 2842 |  Ark.-Pine Bluff
2724  Dallas Pierce             =  -2.30       82  |   -0.81 2278 |   -1.49 2801 |  -31.18 2990 |  Delaware St.
2725  Jawelle Daquin            =  -2.30      141  |   -1.72 2856 |   -0.58 2155 |  -30.11 2978 |  Central Mich.
2726  Taniya Lawson             =  -2.31      168  |   -1.80 2886 |   -0.51 2086 |  -33.87 3020 |  Southern U.
2727  Kyleigh Brown             =  -2.31      326  |   -0.39 1878 |   -1.92 2945 |  -17.17 2585 |  Portland St.
2728  Kyori Lloyd               =  -2.31      113  |   -1.52 2763 |   -0.79 2352 |  -23.25 2806 |  UC Riverside
2729  Rayne Durant              =  -2.31      233  |   -1.36 2660 |   -0.95 2484 |   -7.89 2073 |  Howard
2730  Jayda Maves               =  -2.32      197  |   -1.71 2851 |   -0.60 2178 |  -13.34 2411 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Sophie Buzzard            =  -2.32      236  |   -1.22 2568 |   -1.10 2596 |   -5.23 1876 |  Seattle U
2732  Kaitlyn Adams             =  -2.32      214  |   -1.44 2715 |   -0.88 2437 |  -34.21 3027 |  Texas Southern
2733  Eszter Turi               =  -2.32       98  |   -1.37 2665 |   -0.95 2481 |  -35.42 3035 |  Saint Peter's
2734  Kendal Robinson           =  -2.32      145  |   -1.23 2578 |   -1.09 2589 |  -12.14 2341 |  Wichita St.
2735  Erica Hall                =  -2.33      225  |   -0.42 1916 |   -1.90 2939 |  -12.95 2391 |  Mercyhurst
2736  Tre'Miyah Berry           =  -2.33      119  |   -1.45 2728 |   -0.87 2431 |  -19.63 2693 |  UNC Asheville
2737  Haley Poser               =  -2.33      250  |   -1.22 2571 |   -1.11 2601 |  -12.10 2338 |  Lafayette
2738  Danyelle London           =  -2.33       88  |   -1.31 2630 |   -1.02 2547 |   -9.34 2181 |  UIC
2739  Ava Smith                 =  -2.34      204  |   -0.97 2399 |   -1.36 2746 |  -17.48 2595 |  Utah Tech
2740  Simone Pugh-Greaves       =  -2.34       89  |   -2.17 2994 |   -0.17 1759 |  -25.33 2881 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Haylie Adamski            =  -2.34      271  |   -1.78 2881 |   -0.57 2148 |  -11.98 2332 |  Lafayette
2742  Sille-Liis Mölder         =  -2.35      152  |   -1.56 2792 |   -0.79 2346 |  -17.92 2619 |  A&M-Corpus Christi
2743  Aloni Oliver              =  -2.35      124  |   -0.64 2121 |   -1.71 2889 |  -23.75 2823 |  CSU Bakersfield
2744  Jaida Cameron             =  -2.35      180  |   -1.07 2467 |   -1.28 2703 |  -22.67 2785 |  UMES
2745  Mariam Alowonle           =  -2.35       99  |   -2.24 3005 |   -0.11 1686 |  -30.04 2975 |  Grambling
2746  Simone Lewis              =  -2.36      118  |   -1.04 2448 |   -1.32 2720 |  -19.15 2675 |  Holy Cross
2747  Lily Esparza              =  -2.36       91  |   -0.86 2312 |   -1.50 2806 |  -33.89 3022 |  Denver
2748  Heidi Smith               =  -2.36      317  |   -1.51 2760 |   -0.84 2395 |  -15.40 2516 |  Morehead St.
2749  Olivia Alvarez            =  -2.36      328  |   -0.97 2396 |   -1.39 2757 |   -9.23 2171 |  Maine
2750  Celina Vilcinskas         =  -2.37      171  |   -2.50 3040 |   +0.12 1421 |  -26.14 2902 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Dalayja Hurt-Floyd        =  -2.38      147  |   -1.59 2809 |   -0.78 2345 |  -37.97 3054 |  Southern U.
2752  Yonta Vaughn              =  -2.38      280  |   -0.53 2013 |   -1.85 2924 |  -29.09 2958 |  Morgan St.
2753  Irene Asensio Mañosa      =  -2.38      116  |   -1.46 2735 |   -0.92 2462 |  -17.59 2603 |  Ohio
2754  Liz Udeze                 =  -2.39      138  |   -0.10 1591 |   -2.29 3017 |  -17.37 2592 |  Hawaii
2755  Tyla Heard                =  -2.39      284  |   -1.53 2773 |   -0.86 2416 |  -15.46 2518 |  Akron
2756  Sana'a Garrett            =  -2.40      183  |   -1.38 2680 |   -1.01 2538 |  -19.94 2712 |  Norfolk St.
2757  Elle Snyder               =  -2.40      253  |   -2.32 3023 |   -0.08 1647 |  -12.21 2345 |  Quinnipiac
2758  Faye Williams             =  -2.41      184  |   -1.61 2819 |   -0.80 2359 |  -25.90 2895 |  Southeast Mo. St.
2759  Abby Price                =  -2.42      169  |   -1.37 2666 |   -1.04 2564 |  -16.23 2553 |  Maine
2760  Simran Williams           =  -2.42      106  |   -1.80 2885 |   -0.62 2204 |  -38.43 3055 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Oliwia Pelka              =  -2.42      202  |   -0.64 2122 |   -1.78 2910 |  -20.42 2726 |  Eastern Mich.
2762  Kiara Williams            =  -2.42      191  |   -1.60 2815 |   -0.82 2381 |  -15.45 2517 |  La Salle
2763  Mercy Lasu                =  -2.43       92  |   -1.86 2906 |   -0.56 2137 |  -42.24 3077 |  Morgan St.
2764  Chloe Donnell             =  -2.43      174  |   -0.96 2391 |   -1.47 2794 |  -30.13 2979 |  Northwestern St.
2765  Evelyn Tounkara           =  -2.43      275  |   -1.34 2646 |   -1.08 2587 |  -15.09 2503 |  Saint Mary's (CA)
2766  Natalia Williams          =  -2.43      137  |   -0.17 1653 |   -2.26 3011 |  -12.28 2351 |  Indiana St.
2767  Tea Cleante               =  -2.43      149  |   -2.53 3045 |   +0.10 1452 |   -1.91 1610 |  Kansas St.
2768  Peyton Wohlford           =  -2.44      120  |   -1.62 2820 |   -0.82 2376 |  -20.98 2744 |  Wyoming
2769  Aretha Linger             =  -2.44      226  |   -0.96 2386 |   -1.49 2800 |  -20.07 2715 |  Presbyterian
2770  Lily Deng Lual            =  -2.45      104  |   -1.98 2942 |   -0.48 2062 |  -36.63 3047 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Kaylee Ward               =  -2.45      155  |   -0.61 2093 |   -1.84 2922 |  -26.52 2907 |  Oral Roberts
2772  Samari Taylor             =  -2.46      256  |   -1.18 2544 |   -1.28 2704 |  -24.79 2860 |  Coppin St.
2773  Deniya Thornton           =  -2.46      174  |   -1.90 2919 |   -0.56 2129 |  -34.82 3033 |  Southern U.
2774  Allia von Schlegell       =  -2.46      289  |   -0.92 2358 |   -1.54 2830 |  -11.85 2328 |  Valparaiso
2775  Savannah Davis            =  -2.47      305  |   +0.18 1348 |   -2.65 3055 |  -10.50 2246 |  Tennessee Tech
2776  Alexis Swillis            =  -2.47      230  |   -1.35 2655 |   -1.12 2608 |  -16.17 2549 |  Nevada
2777  Layke Fields              =  -2.47      116  |   -2.58 3051 |   +0.11 1444 |  -16.06 2542 |  Mercyhurst
2778  Kaelyn Flowers            =  -2.48      217  |   -0.56 2046 |   -1.92 2942 |  -14.89 2491 |  Kennesaw St.
2779  Addison Melton            =  -2.48      251  |   +0.37 1173 |   -2.85 3072 |  -17.37 2591 |  Tennessee St.
2780  Tahjae Hawes              =  -2.48      141  |   -0.90 2340 |   -1.59 2846 |  -13.26 2408 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Diamond Fields            =  -2.49      122  |   -1.69 2848 |   -0.79 2351 |  -11.78 2322 |  St. Bonaventure
2782  Carla Subirats            =  -2.49      201  |   -1.75 2876 |   -0.74 2306 |   -8.60 2124 |  UMass Lowell
2783  Myla Benton               =  -2.49      114  |   -1.18 2546 |   -1.31 2717 |  -11.52 2309 |  Temple
2784  Mia Jordan                =  -2.49      150  |   -1.85 2901 |   -0.65 2224 |  -14.98 2496 |  Fla. Atlantic
2785  Taylor Swanson            =  -2.49      173  |   -1.80 2887 |   -0.69 2262 |  -19.72 2698 |  UC Riverside
2786  Gracie Kelsey             =  -2.49      204  |   -0.08 1571 |   -2.42 3037 |  -12.97 2392 |  New Mexico
2787  Madison Butcher           =  -2.50      116  |   -1.53 2770 |   -0.97 2506 |  -29.85 2971 |  Cal Poly
2788  Isys Dunphy               =  -2.51      114  |   -1.47 2739 |   -1.04 2557 |  -22.98 2799 |  Central Conn. St.
2789  Kailee Bransford          =  -2.51      169  |   -1.60 2814 |   -0.91 2454 |  -19.35 2681 |  Akron
2790  Raegan Starks             =  -2.52      205  |   -0.54 2027 |   -1.98 2957 |  -18.01 2625 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Adlee Blacklock           =  -2.52      288  |   -0.79 2260 |   -1.73 2898 |  -14.48 2468 |  San Jose St.
2792  Ana Milanovic             =  -2.53      103  |   -1.72 2861 |   -0.81 2366 |  -13.80 2431 |  LMU (CA)
2793  Amber Howard              =  -2.53      165  |   -1.01 2428 |   -1.52 2815 |  -25.32 2879 |  Coppin St.
2794  Sydney Piekny             =  -2.53      166  |   -0.69 2167 |   -1.84 2923 |  -15.97 2535 |  North Dakota
2795  Tove Caesar               =  -2.54      229  |   -0.93 2368 |   -1.61 2858 |  -23.97 2834 |  Houston Christian
2796  Tyra Taylor               =  -2.54      222  |   -1.40 2684 |   -1.14 2622 |  -23.37 2809 |  Ark.-Pine Bluff
2797  Kenadi Banks              =  -2.54      119  |   -0.90 2339 |   -1.65 2870 |  -37.43 3052 |  N.C. Central
2798  Anja Bukvic               =  -2.54      135  |   -1.02 2431 |   -1.52 2820 |  -11.20 2285 |  Northeastern
2799  Jamaria Freeman           =  -2.55      232  |   -1.90 2916 |   -0.65 2231 |  -15.71 2526 |  UNC Asheville
2800  Jailyn Williams           =  -2.55      230  |   -1.75 2874 |   -0.80 2356 |   -5.82 1921 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Ella Meabon               =  -2.55      215  |   -1.71 2853 |   -0.84 2391 |  -10.58 2254 |  Colgate
2802  Iriona Gravley            =  -2.56      142  |   -1.12 2511 |   -1.44 2777 |  -27.54 2932 |  FDU
2803  Ebony Taylor-Smith        =  -2.56      179  |   -0.48 1969 |   -2.07 2982 |  -24.11 2839 |  Long Beach St.
2804  JADORE.HAYES.HAYES        =  -2.56      163  |   -1.06 2460 |   -1.51 2808 |  -13.92 2435 |  South Carolina St.
2805  Amaya Shaw                =  -2.57      160  |   -1.61 2816 |   -0.96 2490 |  -19.82 2706 |  UNC Asheville
2806  Armanda Sindalawa         =  -2.57      204  |   -1.51 2755 |   -1.06 2571 |   -7.58 2048 |  UTEP
2807  Amaya Harris              =  -2.57      227  |   -1.38 2677 |   -1.19 2651 |  -24.40 2846 |  N.C. Central
2808  Olivia Smith              =  -2.58      295  |   -0.57 2054 |   -2.01 2965 |  -18.22 2632 |  UT Martin
2809  Dejah Morris              =  -2.58      133  |   -1.66 2836 |   -0.92 2468 |  -39.15 3061 |  Texas Southern
2810  Teagan Colvin             =  -2.59      318  |   -1.32 2632 |   -1.27 2700 |  -18.11 2630 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Lakresha Edwards          =  -2.59      300  |   -1.66 2833 |   -0.93 2472 |   -6.85 1998 |  Fordham
2812  Mireia Jurado             =  -2.60      207  |   -0.95 2382 |   -1.64 2869 |  -15.00 2499 |  Loyola Chicago
2813  Laura Martinez            =  -2.60      196  |   -0.26 1739 |   -2.34 3026 |  -22.09 2773 |  McNeese
2814  Eryn McKinzie             =  -2.60      179  |   -0.86 2311 |   -1.75 2904 |  -30.10 2977 |  Southeastern La.
2815  Avril Smith               =  -2.61      216  |   -0.34 1822 |   -2.26 3012 |  -14.09 2442 |  Omaha
2816  Peyton Olufson            =  -2.61      116  |   -0.69 2165 |   -1.92 2943 |  -10.36 2234 |  Saint Louis
2817  Kendal Moxey              =  -2.61      214  |   -0.77 2238 |   -1.84 2921 |  -19.44 2685 |  Le Moyne
2818  Teniesha Clarke           =  -2.62      181  |   -1.04 2449 |   -1.57 2842 |  -19.04 2671 |  Akron
2819  Hailey Buckman            =  -2.62      295  |   -1.14 2522 |   -1.49 2799 |  -21.23 2753 |  Southeast Mo. St.
2820  CC Quigley                =  -2.63       99  |   -2.18 2997 |   -0.45 2035 |  -26.04 2900 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Praise Matthews           =  -2.63      120  |   -2.27 3010 |   -0.36 1959 |  -25.56 2887 |  Le Moyne
2822  Remy Hearn                =  -2.64      193  |   -1.49 2749 |   -1.15 2625 |  -27.49 2930 |  Houston Christian
2823  Selenay Tanik             =  -2.64      298  |   -0.58 2064 |   -2.05 2976 |  -21.12 2749 |  Charleston So.
2824  Safiyah Sugapong          =  -2.64       96  |   -1.84 2900 |   -0.80 2354 |  -28.83 2955 |  Denver
2825  Johari Hall               =  -2.65      127  |   -0.97 2393 |   -1.68 2878 |  -20.63 2733 |  Lafayette
2826  Kayla Martin              =  -2.65      205  |   -2.15 2983 |   -0.51 2082 |  -20.37 2722 |  Gardner-Webb
2827  Nevaeh Dickman            =  -2.66      345  |   -0.96 2392 |   -1.70 2883 |  -20.06 2714 |  Eastern Ill.
2828  Iva Medugorac             =  -2.66      302  |   -1.64 2828 |   -1.02 2541 |  -21.30 2756 |  Charleston So.
2829  Lauren Walker             =  -2.66      106  |   -1.52 2762 |   -1.15 2627 |  -25.09 2873 |  UNI
2830  Amira Ofunniyin           =  -2.67      154  |   -2.16 2992 |   -0.50 2079 |  -21.35 2757 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Avery Blue                =  -2.67      105  |   -1.86 2904 |   -0.82 2373 |  -35.80 3043 |  Wagner
2832  Tocarra Johnson           =  -2.68       96  |   -1.76 2879 |   -0.92 2463 |  -18.50 2645 |  Winthrop
2833  Mya Mayberry              =  -2.69      110  |   -1.25 2591 |   -1.44 2778 |  -19.45 2686 |  North Florida
2834  Chloe Gannon              =  -2.70      163  |   -1.02 2430 |   -1.68 2880 |  -23.74 2818 |  Southern Ind.
2835  Olivia Borsutzki          =  -2.70      217  |   -2.29 3018 |   -0.41 2007 |  -23.59 2815 |  Merrimack
2836  Sophia Georgiades         =  -2.70      247  |   -1.27 2604 |   -1.43 2773 |  -12.67 2374 |  Boston U.
2837  Keanna Coburn             =  -2.70      137  |   -1.59 2811 |   -1.11 2603 |  -29.53 2966 |  Mississippi Val.
2838  Candela Garcia-Escribano  =  -2.72      265  |   -2.79 3064 |   +0.08 1476 |  -19.49 2687 |  Stetson
2839  Karen Nimo                =  -2.73      241  |   -1.36 2657 |   -1.37 2749 |  -25.04 2870 |  Coppin St.
2840  Summer Davis              =  -2.73      259  |   -1.91 2924 |   -0.82 2380 |  -24.97 2864 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Kyla Cantey               =  -2.74       81  |   -1.41 2696 |   -1.32 2725 |  -27.67 2936 |  UNC Greensboro
2842  Demya Porter              =  -2.74      152  |   -1.49 2748 |   -1.25 2685 |  -32.70 3014 |  Southern U.
2843  Lina Fimbo                =  -2.74      196  |   -1.19 2547 |   -1.56 2836 |  -20.51 2729 |  UTRGV
2844  Chloe Sisco               =  -2.75      165  |   -1.82 2892 |   -0.92 2470 |  -27.61 2935 |  Chicago St.
2845  Konstantina Mantziori     =  -2.75      189  |   -1.43 2705 |   -1.32 2723 |  -18.50 2646 |  Lindenwood
2846  Aaliyah Youngblood        =  -2.75      277  |   -0.31 1789 |   -2.44 3038 |   -3.14 1708 |  Indiana St.
2847  Hannah Fields             =  -2.76      241  |   -2.04 2958 |   -0.72 2287 |  -25.03 2869 |  Houston Christian
2848  Tyler Jones               =  -2.76      172  |   -1.33 2637 |   -1.43 2774 |  -25.36 2882 |  UT Martin
2849  Rylan Buschell            =  -2.77      196  |   -2.47 3035 |   -0.30 1898 |  -29.31 2963 |  Central Mich.
2850  ADENA.WEBSTER             =  -2.77      307  |   -1.55 2783 |   -1.22 2667 |  -11.49 2307 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Avary Brewer              =  -2.78       92  |   -1.84 2898 |   -0.94 2478 |  -31.02 2988 |  Samford
2852  Aaliyah Smith             =  -2.79      219  |   -0.70 2177 |   -2.09 2984 |  -24.35 2844 |  Northern Ariz.
2853  Hana Abdel Aal            =  -2.80      148  |   -1.38 2675 |   -1.42 2769 |  -33.88 3021 |  Bellarmine
2854  Kaylynn Janes             =  -2.80      134  |   -2.58 3052 |   -0.22 1812 |  -24.15 2841 |  UNI
2855  Eli Clark                 =  -2.82      259  |   -1.11 2495 |   -1.71 2888 |  -17.98 2623 |  Le Moyne
2856  Jada Bates                =  -2.82      212  |   -1.37 2664 |   -1.45 2786 |  -18.91 2666 |  N.C. A&T
2857  Kambili Nelson            =  -2.83      115  |   -1.57 2794 |   -1.26 2693 |  -29.95 2973 |  Mississippi Val.
2858  Anaja Hall                =  -2.84      105  |   -1.98 2944 |   -0.85 2406 |  -47.92 3087 |  Southern U.
2859  Lila Posthuma             =  -2.84      174  |   -1.28 2608 |   -1.56 2839 |  -12.14 2340 |  Bradley
2860  Katarina Veljovic         =  -2.85      215  |   -1.54 2778 |   -1.31 2719 |  -27.44 2928 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Sydney Postell            =  -2.86       93  |   -1.22 2572 |   -1.63 2865 |  -34.15 3025 |  Le Moyne
2862  Noemi Arvai               =  -2.87      234  |   -1.36 2662 |   -1.50 2807 |  -23.74 2819 |  Long Beach St.
2863  Janessa Williams          =  -2.87      287  |   -1.53 2774 |   -1.34 2733 |  -16.32 2556 |  LIU
2864  Yasmyn Palmer             =  -2.87      221  |   -1.36 2656 |   -1.52 2816 |  -24.44 2848 |  Ark.-Pine Bluff
2865  LeAire Nicks              =  -2.89      125  |   -2.16 2991 |   -0.73 2301 |  -25.71 2889 |  Norfolk St.
2866  Dasia Hyams               =  -2.90      283  |   -1.13 2517 |   -1.76 2908 |  -23.52 2812 |  Houston Christian
2867  Maria Kealy               =  -2.90      170  |   -0.61 2088 |   -2.30 3020 |  -16.48 2561 |  Quinnipiac
2868  Mikayla Taborn            =  -2.92      130  |   -1.90 2917 |   -1.02 2543 |  -22.89 2797 |  Campbell
2869  Caroline Eaglin           =  -2.92      158  |   -1.88 2911 |   -1.05 2565 |  -26.46 2905 |  Northern Ky.
2870  Nseije Ortiz              =  -2.93      169  |   -1.30 2618 |   -1.63 2862 |  -22.72 2788 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Paris Locke               =  -2.94      200  |   -1.58 2799 |   -1.36 2744 |  -20.17 2717 |  N.C. A&T
2872  Kiyla Fowler              =  -2.94      171  |   -1.49 2746 |   -1.46 2788 |  -26.98 2917 |  Mount St. Mary's
2873  Jayleen Jones             =  -2.94      177  |   -0.79 2259 |   -2.15 2995 |  -27.13 2918 |  Coppin St.
2874  Emerson Thompson          =  -2.95      215  |   -1.07 2466 |   -1.88 2932 |  -18.67 2650 |  Campbell
2875  Briana Young              =  -2.95      157  |   -1.74 2869 |   -1.21 2666 |  -16.12 2546 |  Buffalo
2876  Jasmine Felton            =  -2.95      334  |   -0.82 2288 |   -2.13 2991 |  -15.17 2504 |  Campbell
2877  Lea Nadolny               =  -2.96      227  |   -2.66 3055 |   -0.30 1895 |  -16.18 2550 |  ULM
2878  Grace Okih                =  -2.96      122  |   -0.98 2402 |   -1.98 2959 |  -29.13 2959 |  Wright St.
2879  Favour Anyaele            =  -2.97      182  |   -2.52 3044 |   -0.44 2033 |  -23.13 2802 |  Stetson
2880  Solene Jackson            =  -2.97      119  |   -2.35 3028 |   -0.62 2200 |  -22.21 2777 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Payton Miller             =  -2.97      235  |   -1.64 2824 |   -1.34 2730 |  -25.77 2891 |  Northwestern St.
2882  Janiya Murphy             =  -2.97      132  |   -1.93 2927 |   -1.04 2562 |  -33.82 3019 |  Prairie View
2883  Nikki Stanic              =  -2.98      162  |   -1.46 2736 |   -1.52 2817 |  -25.16 2876 |  Houston Christian
2884  Tacko Sy                  =  -2.99       95  |   -1.47 2740 |   -1.52 2810 |  -44.60 3081 |  Bellarmine
2885  Kalise Hill               =  -2.99      255  |   -0.50 1984 |   -2.49 3044 |  -23.59 2814 |  UMES
2886  Elena Bertrand            =  -3.00      153  |   -2.14 2981 |   -0.86 2409 |  -21.25 2754 |  Lipscomb
2887  Lauren Nelson             =  -3.00      125  |   -1.33 2636 |   -1.67 2876 |  -35.45 3036 |  Alcorn
2888  Annika Corcoran           =  -3.00      151  |   -1.96 2934 |   -1.04 2559 |  -12.16 2344 |  Cleveland St.
2889  Somah Kamara              =  -3.01      306  |   -0.75 2228 |   -2.25 3010 |  -19.23 2678 |  Tennessee St.
2890  Camryn Golston            =  -3.01      231  |   +0.07 1438 |   -3.08 3083 |  -16.65 2570 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Karrell Greene            =  -3.02       81  |   -1.40 2685 |   -1.62 2861 |  -35.73 3041 |  Alabama St.
2892  Kayten Donley             =  -3.04      347  |   -1.00 2423 |   -2.03 2971 |  -21.21 2752 |  Oral Roberts
2893  Stella Allison            =  -3.04      222  |   -2.20 2999 |   -0.84 2387 |  -28.54 2951 |  Northwestern St.
2894  Daniella Matus            =  -3.04      130  |   -1.12 2502 |   -1.93 2946 |  -20.53 2730 |  Delaware
2895  Ella Pelletier            =  -3.05      268  |   -0.83 2290 |   -2.22 3008 |  -21.05 2748 |  Stonehill
2896  Corynne Hauser            =  -3.06      156  |   -0.88 2331 |   -2.19 2999 |  -18.68 2651 |  Kent St.
2897  Phoena Dadson             =  -3.07      111  |   -1.82 2893 |   -1.25 2686 |  -35.72 3039 |  Stonehill
2898  Ebere Egbirika            =  -3.07      138  |   -1.42 2702 |   -1.65 2872 |  -31.05 2989 |  Saint Peter's
2899  Talia Zurinskas           =  -3.08       93  |   -1.38 2674 |   -1.70 2884 |  -26.61 2912 |  Lafayette
2900  Nahia Esnaola             =  -3.09      132  |   -1.58 2802 |   -1.51 2809 |  -34.20 3026 |  Wagner


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Kati Ollilainen           =  -3.09      275  |   -2.25 3007 |   -0.84 2393 |  -16.39 2558 |  Wyoming
2902  Alecia Doyle              =  -3.11      216  |   -1.91 2921 |   -1.21 2662 |  -11.88 2329 |  NIU
2903  Valentina Vrcan           =  -3.12      245  |   -1.26 2598 |   -1.85 2927 |  -14.69 2479 |  Central Conn. St.
2904  Hedda Hakanson            =  -3.12      121  |   -2.10 2973 |   -1.02 2545 |  -14.66 2478 |  UMass Lowell
2905  Megan Sias                =  -3.12      185  |   -0.60 2081 |   -2.52 3046 |  -27.29 2923 |  Stonehill
2906  Lenora Nkangwen           =  -3.13      138  |   -1.59 2808 |   -1.54 2828 |  -34.75 3032 |  Mount St. Mary's
2907  Jade Campbell             =  -3.13      130  |   -1.68 2840 |   -1.46 2787 |  -36.67 3048 |  Niagara
2908  Blessing Teamer           =  -3.14      116  |   -1.90 2915 |   -1.24 2678 |  -27.26 2922 |  Little Rock
2909  Leah Bullard              =  -3.14      127  |   -2.11 2975 |   -1.03 2552 |  -30.88 2987 |  Northern Ariz.
2910  Nicole Willardson         =  -3.15      179  |   -1.58 2805 |   -1.56 2837 |   -9.25 2173 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Jailynn Clayton           =  -3.16      264  |   -2.28 3014 |   -0.88 2439 |  -23.22 2805 |  UMES
2912  Avery Kelley              =  -3.16      286  |   -1.20 2557 |   -1.96 2952 |  -21.00 2746 |  Evansville
2913  Ruzgar Christina Boyle    =  -3.16      112  |   -1.90 2918 |   -1.26 2694 |  -20.93 2742 |  Manhattan
2914  Asha Walker               =  -3.17      101  |   -2.12 2977 |   -1.05 2566 |  -30.86 2986 |  A&M-Corpus Christi
2915  Sara Basaran              =  -3.17      232  |   -1.19 2549 |   -1.99 2962 |  -26.58 2908 |  Northern Ky.
2916  Reese Roggenburk          =  -3.18      202  |   -2.02 2953 |   -1.16 2633 |  -24.74 2857 |  Stonehill
2917  Raven LeXander            =  -3.18      149  |   -2.47 3036 |   -0.71 2282 |  -24.55 2850 |  Stetson
2918  Maddy Tauro               =  -3.19       85  |   -2.09 2969 |   -1.10 2594 |  -45.56 3083 |  Cal Poly
2919  Taylor Donaldson          =  -3.19      212  |   -1.42 2700 |   -1.77 2909 |  -19.80 2702 |  Wyoming
2920  Grace Lanier              =  -3.19      296  |   -0.92 2354 |   -2.27 3014 |  -22.17 2775 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Sydney Huskey             =  -3.19       83  |   -1.46 2730 |   -1.74 2900 |  -41.36 3071 |  LIU
2922  Jade Hamilton-Gill        =  -3.19      143  |   -1.49 2747 |   -1.70 2886 |  -34.85 3034 |  Chicago St.
2923  Morgan Boyd               =  -3.20      140  |   -0.84 2297 |   -2.36 3029 |  -27.58 2933 |  McNeese
2924  Aliza Murray              =  -3.20      152  |   -2.58 3049 |   -0.62 2198 |  -29.95 2972 |  UMES
2925  Sophia Zufelt             =  -3.20      200  |   -1.30 2624 |   -1.90 2938 |  -20.56 2731 |  Utah Tech
2926  Lihi Azouri               =  -3.21      169  |   -0.99 2415 |   -2.21 3004 |  -20.71 2734 |  Saint Mary's (CA)
2927  Asia Wilson               =  -3.21      283  |   -1.61 2818 |   -1.60 2851 |  -12.37 2357 |  Buffalo
2928  Amy Pateman               =  -3.21       98  |   -1.60 2813 |   -1.61 2855 |  -30.49 2984 |  UC Riverside
2929  Natalie Huff              =  -3.21      217  |   -0.50 1987 |   -2.71 3066 |  -27.47 2929 |  Southeastern La.
2930  Olivia Hilliard           =  -3.21      154  |   -1.17 2537 |   -2.05 2974 |  -16.64 2569 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Lamaria Estridge          =  -3.23      193  |   -0.63 2107 |   -2.60 3054 |  -24.09 2838 |  Saint Peter's
2932  Lucia Chico Fernandez     =  -3.23       91  |   -1.28 2609 |   -1.95 2950 |  -41.65 3073 |  Long Beach St.
2933  Avari Berry               =  -3.24      317  |   -1.41 2692 |   -1.83 2919 |  -17.26 2590 |  McNeese
2934  Cristen Carter            =  -3.24      191  |   -2.59 3053 |   -0.65 2232 |  -24.98 2866 |  Penn St.
2935  Mahogany Cottingham       =  -3.24      142  |   -3.06 3075 |   -0.19 1777 |  -31.47 2995 |  Delaware St.
2936  CHASE.THOMAS              =  -3.25      313  |   -2.13 2980 |   -1.12 2606 |  -10.35 2233 |  South Carolina St.
2937  Sophia Priestley          =  -3.25      155  |   -2.10 2971 |   -1.15 2631 |  -31.90 3005 |  Wagner
2938  Laia Monclova             =  -3.26      281  |   -1.31 2631 |   -1.94 2949 |  -22.69 2787 |  Denver
2939  Bailey Burns              =  -3.26      174  |   -2.69 3058 |   -0.56 2142 |  -41.22 3068 |  Texas Southern
2940  Lena Most                 =  -3.26       87  |   -0.78 2244 |   -2.49 3043 |  -38.47 3056 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jada Landers              =  -3.27      179  |   -2.50 3041 |   -0.76 2332 |  -35.55 3037 |  Texas Southern
2942  Kristen Kelly             =  -3.28      254  |   -2.42 3030 |   -0.86 2413 |  -22.84 2794 |  Merrimack
2943  Mihjae Hayes              =  -3.28      316  |   -1.53 2769 |   -1.76 2906 |  -29.27 2961 |  Morgan St.
2944  Gabrielle Edo             =  -3.28      190  |   -1.81 2890 |   -1.47 2797 |  -34.22 3028 |  LSU New Orleans
2945  Laila Hankerson           =  -3.30      153  |   -2.33 3024 |   -0.97 2500 |  -17.60 2604 |  Colgate
2946  Marley Jeffers            =  -3.30      216  |   -2.87 3066 |   -0.43 2022 |  -28.71 2953 |  UMES
2947  Marianah Achol            =  -3.31      210  |   -2.12 2978 |   -1.19 2647 |  -39.39 3062 |  Texas Southern
2948  Telynn Lee-Rose           =  -3.33      259  |   -1.89 2913 |   -1.44 2781 |  -26.12 2901 |  Mississippi Val.
2949  Tajenae Gooden            =  -3.33      238  |   -0.39 1877 |   -2.94 3078 |  -34.57 3030 |  LSU New Orleans
2950  Victoria Baker            =  -3.34      267  |   -1.03 2441 |   -2.31 3022 |  -23.40 2810 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Janae Tyler               =  -3.34      105  |   -1.96 2935 |   -1.38 2753 |  -35.97 3045 |  Kent St.
2952  Marina Artero             =  -3.34      302  |   -1.97 2940 |   -1.37 2748 |  -20.85 2738 |  Evansville
2953  Payton Futch              =  -3.34      168  |   -2.15 2985 |   -1.19 2653 |  -21.84 2766 |  Little Rock
2954  Annarose Tyre             =  -3.35      290  |   -0.54 2026 |   -2.81 3071 |  -17.56 2600 |  West Florida
2955  Shaniyah McCarthy         =  -3.38      152  |   -0.86 2317 |   -2.52 3045 |  -27.71 2937 |  Florida A&M
2956  LaNicia Parker            =  -3.38      237  |   -2.00 2947 |   -1.38 2750 |  -18.48 2643 |  UNC Asheville
2957  Jadaya Branch             =  -3.39      248  |   -0.80 2268 |   -2.59 3053 |  -29.72 2968 |  LSU New Orleans
2958  Sophia Ross               =  -3.39       96  |   -1.95 2930 |   -1.44 2782 |  -28.90 2956 |  UNC Asheville
2959  Jah'Nae Stevens           =  -3.39      107  |   -1.08 2475 |   -2.31 3023 |  -28.04 2941 |  Central Conn. St.
2960  Julieta Ceja              =  -3.40      318  |   -2.95 3069 |   -0.45 2041 |  -14.77 2485 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Krystal Haddock           =  -3.40      227  |   -2.15 2988 |   -1.25 2684 |  -22.37 2779 |  Presbyterian
2962  Karmen McDuffie           =  -3.40       92  |   -1.55 2786 |   -1.85 2926 |  -41.59 3072 |  Mount St. Mary's
2963  Neta Mayshar              =  -3.41      111  |   -1.67 2839 |   -1.74 2903 |  -18.78 2653 |  Vermont
2964  Shania Nichols            =  -3.41      182  |   -1.55 2782 |   -1.86 2930 |  -18.70 2652 |  Kennesaw St.
2965  Lillian Merow             =  -3.41       94  |   -0.70 2178 |   -2.71 3065 |  -47.41 3086 |  Southeastern La.
2966  Gaia Castelli             =  -3.42      224  |   -1.32 2635 |   -2.09 2985 |  -27.19 2919 |  Northern Ky.
2967  Erin Maguire              =  -3.42      121  |   -1.20 2554 |   -2.22 3007 |  -28.07 2942 |  UTRGV
2968  Yar Manyiel               =  -3.43      121  |   -2.27 3012 |   -1.16 2632 |  -31.94 3006 |  Southeast Mo. St.
2969  Taziya Harris             =  -3.43      140  |   -1.15 2532 |   -2.28 3015 |  -28.63 2952 |  Alabama A&M
2970  Breana Delaney            =  -3.45      215  |   -1.67 2838 |   -1.78 2911 |  -24.82 2861 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Vanessa Wimberly          =  -3.45      222  |   -1.73 2862 |   -1.73 2897 |  -22.41 2780 |  Alabama A&M
2972  Joy Osigwe                =  -3.46      123  |   -1.12 2500 |   -2.35 3027 |  -25.44 2884 |  Fordham
2973  Triniti Ralston           =  -3.49      158  |   -2.03 2955 |   -1.46 2791 |  -37.14 3049 |  Bellarmine
2974  Kailyn Berry              =  -3.50      196  |   -1.47 2741 |   -2.03 2970 |  -27.33 2925 |  Long Beach St.
2975  Asia Keels                =  -3.52      172  |   -2.27 3011 |   -1.25 2688 |  -23.95 2833 |  Norfolk St.
2976  Delaney Cooper            =  -3.53      149  |   -1.99 2946 |   -1.53 2826 |  -32.11 3008 |  Coppin St.
2977  Makayla Legette           =  -3.53      249  |   -1.96 2937 |   -1.57 2840 |  -21.16 2750 |  Gardner-Webb
2978  Zoe Newland               =  -3.55      262  |   -1.48 2745 |   -2.07 2981 |  -23.87 2832 |  Southeast Mo. St.
2979  Dessirae Ulmer            =  -3.57       97  |   -1.56 2791 |   -2.01 2964 |  -41.71 3074 |  Cal Poly
2980  Jordan Brooks             =  -3.57      158  |   -1.97 2938 |   -1.61 2854 |  -26.01 2899 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Talia Harris              =  -3.58      211  |   -2.05 2961 |   -1.53 2823 |  -23.75 2824 |  Kent St.
2982  Chloe Crawford            =  -3.59      148  |   -1.88 2912 |   -1.71 2890 |  -37.32 3050 |  N.C. Central
2983  Katie Leonard             =  -3.60      196  |   -1.62 2821 |   -1.98 2958 |  -16.53 2563 |  Cornell
2984  Erin Henry                =  -3.60      231  |   -2.26 3009 |   -1.35 2735 |  -18.48 2642 |  ULM
2985  Sophie Locatelli          =  -3.60      287  |   -3.05 3074 |   -0.55 2125 |  -19.69 2696 |  Stetson
2986  Kennedy Coles             =  -3.61      188  |   -1.90 2920 |   -1.70 2885 |  -28.47 2948 |  Niagara
2987  Kara Bartels              =  -3.61      188  |   -2.86 3065 |   -0.75 2317 |  -31.67 3000 |  Central Mich.
2988  Danaeja Romero- Ah Sam    =  -3.61      258  |   -1.87 2909 |   -1.74 2899 |  -26.91 2915 |  Georgia St.
2989  Nicora Patrick            =  -3.61      135  |   -1.92 2926 |   -1.69 2882 |  -23.16 2804 |  Central Conn. St.
2990  Maya McCorkle             =  -3.62      227  |   -2.74 3061 |   -0.88 2436 |  -27.41 2927 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Kate Allard               =  -3.62      280  |   -0.65 2133 |   -2.97 3080 |  -13.59 2425 |  Boston U.
2992  Aaliyah Baldwin           =  -3.63      253  |   -2.03 2956 |   -1.60 2850 |  -24.66 2853 |  Georgia St.
2993  Taryn Thompson            =  -3.65      143  |   -2.34 3027 |   -1.31 2718 |  -27.51 2931 |  Gardner-Webb
2994  Jamie Kent                =  -3.66      249  |   -1.52 2766 |   -2.14 2994 |  -23.75 2825 |  Merrimack
2995  Gianna Ericksen           =  -3.67      203  |   -2.28 3013 |   -1.39 2758 |  -35.57 3038 |  LSU New Orleans
2996  Alana Shields             =  -3.67      119  |   -0.98 2403 |   -2.69 3064 |  -41.84 3075 |  Prairie View
2997  Cadence Johnson           =  -3.68      144  |   -1.78 2882 |   -1.90 2937 |  -22.05 2772 |  UAlbany
2998  Jordan Jackson            =  -3.70      275  |   -1.04 2446 |   -2.66 3059 |  -25.06 2872 |  Houston Christian
2999  DeAvion Wilson            =  -3.70      284  |   -1.18 2542 |   -2.52 3048 |  -34.47 3029 |  Texas Southern
3000  Leigha Acoff              =  -3.70      144  |   -1.73 2866 |   -1.97 2954 |  -39.00 3059 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Keelie Kronberger         =  -3.70      231  |   -1.43 2710 |   -2.27 3013 |  -24.97 2865 |  Oral Roberts
3002  Janna Dauer               =  -3.71       91  |   -2.07 2964 |   -1.64 2867 |  -44.52 3080 |  Wagner
3003  Michaela Bogans           =  -3.72      245  |   -3.26 3082 |   -0.47 2056 |  -37.91 3053 |  Texas Southern
3004  Rosie Akot                =  -3.73      127  |   -2.67 3056 |   -1.05 2570 |  -35.83 3044 |  Long Beach St.
3005  Gabby Sweeney             =  -3.75      174  |   -2.76 3063 |   -0.99 2521 |  -15.58 2522 |  Rider
3006  Indiya Bowen              =  -3.77      281  |   -1.65 2829 |   -2.12 2990 |  -24.73 2856 |  Ark.-Pine Bluff
3007  Agatha Agba               =  -3.80      155  |   -1.84 2899 |   -1.96 2951 |  -34.72 3031 |  Wagner
3008  Maja Dilen                =  -3.80      171  |   -1.74 2870 |   -2.06 2978 |  -26.14 2903 |  Wright St.
3009  Molly Masingale           =  -3.80      287  |   -2.19 2998 |   -1.61 2859 |  -14.11 2445 |  Wofford
3010  Jayden Scott              =  -3.81      314  |   -1.24 2587 |   -2.57 3052 |  -21.03 2747 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Laura Ring                =  -3.83      197  |   -1.28 2610 |   -2.54 3051 |  -16.07 2544 |  Manhattan
3012  Mackenzie Joseph          =  -3.83      116  |   -2.57 3047 |   -1.26 2691 |  -43.00 3078 |  LSU New Orleans
3013  Layla Mapp                =  -3.88       86  |   -1.87 2910 |   -2.01 2967 |  -46.05 3085 |  Wagner
3014  Niah Rhodes               =  -3.90      243  |   -0.35 1836 |   -3.55 3090 |  -22.05 2771 |  Florida A&M
3015  Mia Smith                 =  -3.91      136  |   -1.53 2775 |   -2.38 3032 |  -32.32 3011 |  Lipscomb
3016  Nina Višnjevac            =  -3.91      170  |   -0.73 2207 |   -3.19 3088 |  -20.23 2720 |  American
3017  Clara Glad                =  -3.92      323  |   -2.18 2996 |   -1.74 2901 |  -23.58 2813 |  Eastern Ill.
3018  Madison Holden            =  -3.93      260  |   -1.05 2456 |   -2.88 3074 |  -19.15 2676 |  Grambling
3019  Joi Williams              =  -3.93      226  |   -3.14 3078 |   -0.79 2353 |  -25.49 2885 |  Merrimack
3020  Jazlyn Johnson            =  -3.94       84  |   -1.74 2867 |   -2.20 3002 |  -50.08 3090 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Zaria Hurston             =  -3.95      193  |   -2.43 3031 |   -1.53 2821 |  -40.29 3063 |  Southern U.
3022  Abigail Shoff             =  -3.95      255  |   -2.17 2993 |   -1.79 2912 |  -19.70 2697 |  Saint Mary's (CA)
3023  Kayla Lindsey             =  -3.97      214  |   -2.76 3062 |   -1.21 2664 |  -20.18 2718 |  ULM
3024  Ahmani Klabunde           =  -3.99      199  |   -1.30 2622 |   -2.69 3063 |  -21.76 2765 |  Queens (NC)
3025  Rylee Sagester            =  -4.00      251  |   -0.87 2327 |   -3.12 3086 |  -22.16 2774 |  Wright St.
3026  Chrishunti Walker         =  -4.00       88  |   -2.10 2972 |   -1.90 2941 |  -49.23 3088 |  Alcorn
3027  Izabella Asp              =  -4.02      147  |   -1.38 2670 |   -2.65 3056 |  -17.51 2597 |  UMass Lowell
3028  Nihoa Dunn                =  -4.03      268  |   -1.06 2459 |   -2.97 3081 |  -21.95 2769 |  Portland St.
3029  Aunyai' Deere             =  -4.04      248  |   -1.98 2943 |   -2.07 2980 |  -27.34 2926 |  Chicago St.
3030  Natalie Barnes            =  -4.05      197  |   -1.94 2928 |   -2.11 2986 |  -24.12 2840 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Zainab Olalekan           =  -4.05      143  |   -1.57 2795 |   -2.48 3042 |  -19.43 2684 |  UTEP
3032  Sarah Hurley              =  -4.09      188  |   -1.13 2516 |   -2.96 3079 |  -15.30 2512 |  Cleveland St.
3033  Janai Jordan              =  -4.09      217  |   -2.25 3006 |   -1.85 2925 |  -22.49 2783 |  West Florida
3034  Amanda Baumgarte          =  -4.13      269  |   -2.23 3003 |   -1.89 2936 |  -13.91 2434 |  Manhattan
3035  Jailenn Green             =  -4.13      209  |   -1.65 2831 |   -2.48 3040 |  -31.87 3004 |  Central Mich.
3036  Dzenifera Rieksta         =  -4.20      196  |   -2.08 2967 |   -2.12 2989 |  -31.71 3002 |  Northern Ky.
3037  Zara Sestan               =  -4.22      342  |   -3.40 3086 |   -0.82 2377 |  -25.33 2880 |  Charleston So.
3038  Jacque Giron              =  -4.23      118  |   -2.57 3048 |   -1.66 2874 |  -45.37 3082 |  Prairie View
3039  Dacarra Ward              =  -4.24      243  |   -1.83 2895 |   -2.41 3036 |  -26.68 2914 |  Southeast Mo. St.
3040  Sierra Chambers           =  -4.25      257  |   -2.08 2965 |   -2.18 2998 |  -17.94 2620 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Noelle Hubert             =  -4.26      253  |   -2.24 3004 |   -2.02 2968 |  -28.25 2946 |  Northern Ky.
3042  Genesis Schneeberg        =  -4.26      214  |   -2.07 2963 |   -2.20 3001 |  -23.14 2803 |  Campbell
3043  Coumba Keita              =  -4.28      144  |   -3.21 3080 |   -1.07 2580 |  -42.07 3076 |  Bellarmine
3044  Keona McGee               =  -4.29      280  |   -1.53 2776 |   -2.76 3070 |  -28.52 2950 |  Chicago St.
3045  Ja'la Douglas             =  -4.29      231  |   -1.82 2891 |   -2.48 3041 |  -30.33 2982 |  Mississippi Val.
3046  Alisha Nunley             =  -4.33      186  |   -3.26 3083 |   -1.07 2576 |  -41.32 3070 |  Southern U.
3047  Skye Pepp                 =  -4.34      251  |   -2.68 3057 |   -1.66 2873 |  -28.12 2944 |  Delaware St.
3048  Bray'ana Miles            =  -4.43      336  |   -2.44 3032 |   -1.99 2963 |  -26.61 2911 |  Coppin St.
3049  Alivia Landy              =  -4.44      189  |   -3.99 3091 |   -0.46 2049 |  -33.30 3015 |  Wagner
3050  Mazzy O'Brien             =  -4.45      189  |   -3.07 3076 |   -1.39 2756 |  -31.43 2994 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Jayla Cornelius           =  -4.46      235  |   -2.48 3038 |   -1.98 2960 |  -41.31 3069 |  Texas Southern
3052  Alana Powell              =  -4.47      255  |   -2.25 3008 |   -2.21 3005 |  -29.48 2965 |  Mount St. Mary's
3053  Sydnei Marshall           =  -4.48      271  |   -1.80 2889 |   -2.67 3061 |  -30.05 2976 |  Mississippi Val.
3054  Skylah Kemp               =  -4.48      214  |   -1.75 2875 |   -2.73 3068 |  -31.65 2999 |  Delaware St.
3055  Kaylie Carr               =  -4.52      154  |   -2.48 3037 |   -2.04 2972 |  -39.03 3060 |  Prairie View
3056  Destinie Gordon           =  -4.53      276  |   -1.59 2810 |   -2.94 3077 |  -32.28 3009 |  LSU New Orleans
3057  Kayce Hyman               =  -4.53      181  |   -2.61 3054 |   -1.92 2944 |  -38.91 3058 |  Bellarmine
3058  Micah Cooper              =  -4.54      211  |   -0.98 2404 |   -3.55 3091 |  -33.60 3018 |  Southeastern La.
3059  Kaiden Kreinhagen         =  -4.57      324  |   -2.11 2974 |   -2.45 3039 |  -21.99 2770 |  Evansville
3060  Violeta Rojas             =  -4.57      227  |   -2.93 3068 |   -1.64 2866 |  -31.55 2997 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Taylor Crawford           =  -4.60      110  |   -1.74 2868 |   -2.86 3073 |  -41.18 3067 |  Mississippi Val.
3062  Shiriah Harris            =  -4.62      157  |   -2.73 3060 |   -1.89 2935 |  -30.01 2974 |  Gardner-Webb
3063  Ixana Winters             =  -4.66      319  |   -2.31 3022 |   -2.35 3028 |  -27.31 2924 |  Mississippi Val.
3064  Eva Andrews               =  -4.67      222  |   -2.30 3021 |   -2.36 3030 |  -31.57 2998 |  Mount St. Mary's
3065  Iva Cholakoska            =  -4.68      226  |   -2.29 3019 |   -2.39 3034 |  -32.29 3010 |  Charleston So.
3066  Jillian Dingler           =  -4.69      342  |   -3.26 3081 |   -1.44 2775 |  -16.97 2580 |  Central Conn. St.
3067  Valentina Saric           =  -4.73      232  |   -3.50 3087 |   -1.23 2670 |  -31.51 2996 |  Mount St. Mary's
3068  Jahzara Leamon            =  -4.75      109  |   -2.23 3002 |   -2.52 3047 |  -50.49 3091 |  Morgan St.
3069  Alyssa Febres             =  -4.81      218  |   -2.16 2990 |   -2.65 3058 |  -26.96 2916 |  Presbyterian
3070  Becca Milon               =  -4.82      201  |   -2.15 2986 |   -2.66 3060 |  -33.94 3023 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Courtney Swider           =  -4.82      176  |   -2.29 3016 |   -2.53 3050 |  -25.77 2890 |  Wofford
3072  Lauren Cummings           =  -4.83      215  |   -2.15 2987 |   -2.67 3062 |  -34.01 3024 |  Charleston So.
3073  Jada Morgan               =  -4.84      116  |   -2.71 3059 |   -2.13 2992 |  -46.01 3084 |  Alcorn
3074  Shrouq Amer               =  -4.94      297  |   -2.21 3001 |   -2.73 3067 |  -31.40 2993 |  N.C. Central
3075  Sierra Patricio           =  -4.95      222  |   -2.89 3067 |   -2.06 2979 |  -30.19 2980 |  Saint Peter's
3076  Jalyn Moore               =  -5.01      300  |   -2.48 3039 |   -2.53 3049 |  -27.61 2934 |  Niagara
3077  Sami Mancini              =  -5.08      202  |   -2.33 3025 |   -2.75 3069 |  -33.35 3016 |  Utah St.
3078  Rhian Comery              =  -5.12      283  |   -1.41 2690 |   -3.71 3092 |  -33.60 3017 |  LSU New Orleans
3079  Saray White               =  -5.18      153  |   -2.09 2970 |   -3.09 3084 |  -27.94 2940 |  CSUN
3080  Sophia Edwin              =  -5.23      309  |   -2.58 3050 |   -2.65 3057 |  -31.97 3007 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Victoria Morris           =  -5.25      353  |   -2.97 3070 |   -2.28 3016 |  -30.28 2981 |  N.C. Central
3082  Bryana Block              =  -5.34      325  |   -3.29 3084 |   -2.04 2973 |  -28.73 2954 |  Mississippi Val.
3083  Kenya Ramsey              =  -5.43      114  |   -3.10 3077 |   -2.33 3025 |  -55.77 3092 |  Morgan St.
3084  Mia Carter                =  -5.57      234  |   -3.38 3085 |   -2.19 3000 |  -32.40 3013 |  Chicago St.
3085  Sofia Ekh                 =  -5.88      359  |   -2.97 3071 |   -2.91 3075 |  -28.50 2949 |  Charleston So.
3086  Eboni Clay                =  -6.01      279  |   -4.16 3092 |   -1.86 2929 |  -35.72 3040 |  N.C. Central
3087  Grace Strickland          =  -6.04      232  |   -3.64 3088 |   -2.40 3035 |  -43.78 3079 |  Texas Southern
3088  Jisca Bila                =  -6.05      193  |   -2.98 3072 |   -3.07 3082 |  -40.64 3065 |  Niagara
3089  Chardae Rumph             =  -6.10      152  |   -3.19 3079 |   -2.92 3076 |  -49.73 3089 |  Morgan St.
3090  Joyce Mulumba             =  -6.15      188  |   -3.02 3073 |   -3.13 3087 |  -40.48 3064 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Marisa Gant               =  -6.99      251  |   -3.66 3089 |   -3.34 3089 |  -37.39 3051 |  Chicago St.
3092  Lana Beslic               =  -7.06      208  |   -3.96 3090 |   -3.10 3085 |  -40.98 3066 |  Wagner
```
