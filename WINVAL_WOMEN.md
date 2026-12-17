# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-16. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 16 Wednesday, 1929 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 88+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.35      436  |   +6.00    2 |   +4.36    2 |  +53.27    2 |  LSU
   2  JuJu Watkins              =  +9.62      389  |   +4.74   24 |   +4.88    1 |  +35.73   63 |  Southern California
   3  Jada Williams             =  +9.57      435  |   +5.28   11 |   +4.29    3 |  +51.83    4 |  LSU
   4  Syla Swords               =  +9.12      350  |   +5.49    7 |   +3.64   15 |  +44.56   18 |  Michigan
   5  Ajsa Sivka                =  +9.01      315  |   +5.17   15 |   +3.84    8 |  +45.57   14 |  Kentucky
   6  Olivia Olson              =  +8.77      341  |   +5.11   16 |   +3.66   14 |  +44.67   17 |  Michigan
   7  Tessa Johnson             =  +8.58      381  |   +5.84    3 |   +2.74   70 |  +33.83   87 |  South Carolina
   8  Jayda Clark               =  +8.52      360  |   +5.09   17 |   +3.43   22 |  +42.32   28 |  Texas
   9  Zamareya Jones            =  +8.42      394  |   +5.23   12 |   +3.19   34 |  +34.61   75 |  Louisville
  10  Te'Yala Delfosse          =  +8.24      332  |   +5.36    8 |   +2.88   57 |  +43.57   24 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Breya Cunningham          =  +8.15      297  |   +6.01    1 |   +2.15  176 |  +47.43    9 |  Texas
  12  Grace Knox                =  +8.13      336  |   +4.23   36 |   +3.89    7 |  +55.41    1 |  LSU
  13  Aubrey Galvan             =  +7.87      384  |   +5.34    9 |   +2.53   95 |  +34.16   81 |  Vanderbilt
  14  Madison Booker            =  +7.82      384  |   +5.19   14 |   +2.63   80 |  +40.08   37 |  Texas
  15  Hannah Hidalgo            =  +7.73      411  |   +5.22   13 |   +2.51   99 |  +30.84  120 |  Notre Dame
  16  Saniyah Hall              =  +7.69      339  |   +4.49   31 |   +3.20   31 |  +35.62   64 |  Southern California
  17  Joyce Edwards             =  +7.38      325  |   +4.65   26 |   +2.72   71 |  +34.73   73 |  South Carolina
  18  Kendall Dudley            =  +7.37      295  |   +4.59   28 |   +2.79   66 |  +43.69   23 |  Michigan
  19  Bryanna Preston           =  +7.27      298  |   +4.87   22 |   +2.40  113 |  +40.89   31 |  Texas
  20  Dallas Loughridge         =  +7.22      304  |   +4.92   21 |   +2.30  140 |  +44.15   21 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Yuting Deng               =  +7.18      344  |   +5.70    4 |   +1.48  409 |  +28.72  153 |  Oklahoma St.
  22  Jaloni Cambridge          =  +7.10      396  |   +5.30   10 |   +1.80  285 |  +27.45  174 |  Ohio St.
  23  Jazzy Davidson            =  +7.09      379  |   +4.85   23 |   +2.24  158 |  +32.84   93 |  Southern California
  24  Clara Strack              =  +7.09      277  |   +3.36   90 |   +3.73   11 |  +45.19   15 |  Kentucky
  25  Sarah Strong              =  +7.04      427  |   +3.78   55 |   +3.27   28 |  +16.12  491 |  UConn
  26  Chloe Kitts               =  +7.04      283  |   +3.61   68 |   +3.44   21 |  +34.29   79 |  South Carolina
  27  Agot Makeer               =  +7.04      328  |   +5.56    6 |   +1.48  412 |  +31.26  111 |  South Carolina
  28  Berry Wallace             =  +7.03      295  |   +5.57    5 |   +1.46  418 |  +40.70   33 |  Illinois
  29  Tajianna Roberts          =  +6.94      397  |   +4.64   27 |   +2.30  138 |  +30.37  128 |  Louisville
  30  Jadyn Wooten              =  +6.88      403  |   +4.43   33 |   +2.45  105 |  +33.84   85 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  MiLaysia Fulwiley         =  +6.85      303  |   +3.07  112 |   +3.79   10 |  +51.23    5 |  LSU
  32  Jenica Lewis              =  +6.82      330  |   +4.94   20 |   +1.88  260 |  +31.22  112 |  Notre Dame
  33  Tianna Thompson           =  +6.78      306  |   +4.49   32 |   +2.29  144 |  +39.43   40 |  Baylor
  34  Grace Grocholski          =  +6.71      380  |   +3.82   53 |   +2.89   54 |  +28.11  163 |  Minnesota
  35  Jerzy Robinson            =  +6.60      264  |   +3.92   50 |   +2.68   75 |  +35.42   65 |  South Carolina
  36  Ashlynn Shade             =  +6.51      383  |   +4.96   18 |   +1.54  375 |  +17.14  457 |  UConn
  37  Kylee Kitts               =  +6.48      323  |   +4.15   38 |   +2.34  130 |  +29.70  137 |  Ohio St.
  38  Donovyn Hunter            =  +6.46      344  |   +3.31   93 |   +3.15   37 |  +26.31  199 |  UCLA
  39  Samyha Suffren            =  +6.43      311  |   +3.99   44 |   +2.44  107 |  +31.21  113 |  Virginia Tech
  40  Avery Howell              =  +6.41      331  |   +4.26   35 |   +2.15  175 |  +30.07  133 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Imari Berry               =  +6.35      333  |   +4.50   30 |   +1.85  266 |  +34.01   84 |  Louisville
  42  Jovana Popovic            =  +6.31      421  |   +3.09  111 |   +3.22   30 |  +15.02  521 |  UConn
  43  Riley Nelson              =  +6.30      232  |   +2.18  282 |   +4.12    4 |  +24.80  233 |  Duke
  44  Kathy-Emma Otto           =  +6.23      231  |   +2.81  142 |   +3.42   24 |  +37.07   55 |  Michigan St.
  45  Gal Raviv                 =  +6.21      437  |   +3.36   91 |   +2.85   60 |  +20.96  338 |  Miami (FL)
  46  ZaKiyah Johnson           =  +6.20      334  |   +3.56   69 |   +2.64   79 |  +52.54    3 |  LSU
  47  Sienna Betts              =  +6.18      300  |   +2.55  195 |   +3.63   16 |  +27.23  179 |  UCLA
  48  Monique Bobongie          =  +6.18      299  |   +2.99  117 |   +3.19   35 |  +34.46   77 |  Michigan St.
  49  Kaylene Smikle            =  +6.14      363  |   +3.88   51 |   +2.25  154 |  +29.69  138 |  Tennessee
  50  Mikayla Blakes            =  +6.14      402  |   +3.71   60 |   +2.43  108 |  +30.29  129 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Trinity Turner            =  +6.13      354  |   +4.04   42 |   +2.09  192 |  +34.55   76 |  Baylor
  52  Gabby Minus               =  +6.10      290  |   +3.27   94 |   +2.82   62 |  +34.41   78 |  Tennessee
  53  Kate Koval                =  +6.07      309  |   +4.09   40 |   +1.98  227 |  +36.59   57 |  Baylor
  54  KK Arnold                 =  +6.06      360  |   +3.02  114 |   +3.04   41 |  +17.34  454 |  UConn
  55  LeeLee Bell               =  +6.02      339  |   +2.91  125 |   +3.11   39 |  +26.97  185 |  Oklahoma
  56  Addy Nyemchek             =  +6.02      363  |   +4.00   43 |   +2.02  215 |  +25.65  207 |  Indiana
  57  Kennedy Smith             =  +5.97      353  |   +3.38   87 |   +2.59   87 |  +30.92  118 |  Southern California
  58  Liv McGill                =  +5.94      338  |   +4.13   39 |   +1.81  284 |  +27.20  180 |  Oklahoma St.
  59  Diana Collins             =  +5.94      276  |   +2.43  220 |   +3.50   18 |  +41.21   29 |  Kentucky
  60  Destiny Jackson           =  +5.91      180  |   +3.65   66 |   +2.26  151 |  +49.71    6 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Kennedy Blair             =  +5.91      347  |   +3.51   73 |   +2.40  115 |  +31.29  110 |  Michigan St.
  62  Laila Reynolds            =  +5.89      299  |   +2.20  279 |   +3.68   13 |  +46.70   11 |  LSU
  63  Mackenly Randolph         =  +5.87      255  |   +4.95   19 |   +0.92  730 |  +32.48   99 |  Louisville
  64  Amiah Hargrove            =  +5.81      228  |   +1.99  337 |   +3.82    9 |  +40.54   35 |  Nebraska
  65  Jade Tillman              =  +5.78      221  |   +3.76   57 |   +2.03  211 |  +34.90   70 |  Ole Miss
  66  Addi Mack                 =  +5.77      337  |   +2.80  144 |   +2.97   47 |  +24.21  250 |  Maryland
  67  Jordyn Jackson            =  +5.75      227  |   +3.82   52 |   +1.93  243 |  +32.24  102 |  Maryland
  68  Clara Bielefeld           =  +5.75      261  |   +2.21  276 |   +3.54   17 |  +37.51   53 |  TCU
  69  Zahirah Walton            =  +5.71      343  |   +3.02  115 |   +2.69   74 |  +21.72  311 |  West Virginia
  70  Jacy Abii                 =  +5.70      337  |   +3.47   78 |   +2.23  162 |  +30.04  134 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Elif Istanbulluoglu       =  +5.67      273  |   +2.48  212 |   +3.19   33 |  +33.42   90 |  Louisville
  72  Sahara Williams           =  +5.67      376  |   +3.39   85 |   +2.28  149 |  +25.77  205 |  Oklahoma
  73  Chazadi Wright            =  +5.67      396  |   +3.37   89 |   +2.30  142 |  +23.05  281 |  Iowa
  74  Sayvia Sellers            =  +5.66      316  |   +4.07   41 |   +1.59  358 |  +29.28  144 |  Washington
  75  Leila Wells               =  +5.64      343  |   +2.74  153 |   +2.90   51 |  +28.46  157 |  Virginia Tech
  76  Alicia Tournebize         =  +5.64      146  |   +2.97  120 |   +2.67   76 |  +48.22    7 |  South Carolina
  77  Asia Boone                =  +5.57      302  |   +3.13  106 |   +2.44  106 |  +39.22   42 |  Kentucky
  78  Solè Williams             =  +5.57      326  |   +3.67   62 |   +1.89  254 |  +23.89  260 |  Florida St.
  79  Britt Prince              =  +5.56      300  |   +3.32   92 |   +2.24  157 |  +35.25   67 |  Nebraska
  80  Favour Nwaedozi           =  +5.54      312  |   +3.56   70 |   +1.99  225 |  +28.35  158 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Alayna West               =  +5.53      343  |   +3.06  113 |   +2.47  102 |  +34.04   82 |  Alabama
  82  Anovia Sheals             =  +5.50      451  |   +3.15  104 |   +2.35  124 |  +11.94  628 |  George Mason
  83  Emely Rodriguez           =  +5.49      289  |   +1.78  395 |   +3.71   12 |  +21.23  330 |  Syracuse
  84  Taylor Stremlow           =  +5.49      256  |   +3.70   61 |   +1.79  288 |  +27.66  171 |  Iowa
  85  Gretchen Dolan            =  +5.47      243  |   +3.46   80 |   +2.01  219 |  +40.25   36 |  Illinois
  86  Courtney Ogden            =  +5.39      220  |   +2.01  329 |   +3.37   25 |  +42.36   27 |  Michigan
  87  Milou van Vliet           =  +5.35      216  |   +3.41   83 |   +1.94  238 |  +22.75  289 |  Fairfield
  88  Libby Fandel              =  +5.35      422  |   +3.44   81 |   +1.90  248 |  +14.51  539 |  Kansas
  89  Taliyah Henderson         =  +5.34      308  |   +2.14  290 |   +3.20   32 |  +26.40  197 |  Clemson
  90  Tilda Trygger             =  +5.34      271  |   +2.99  116 |   +2.35  126 |  +30.57  123 |  Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  KK Bransford              =  +5.33      298  |   +2.32  242 |   +3.01   43 |  +25.21  221 |  UCLA
  92  Fadima Tall               =  +5.33      408  |   +3.94   48 |   +1.39  451 |  +12.32  616 |  Princeton
  93  Zya Vann                  =  +5.32      269  |   +2.98  118 |   +2.34  128 |  +39.97   38 |  Texas
  94  Gia Cooke                 =  +5.32      371  |   +3.82   54 |   +1.50  397 |  +20.59  349 |  West Virginia
  95  Madison St. Rose          =  +5.31      351  |   +4.73   25 |   +0.57 1009 |  +28.96  148 |  Notre Dame
  96  Uche Izoje                =  +5.29      344  |   +2.40  227 |   +2.89   52 |  +19.95  368 |  Syracuse
  97  Talaysia Cooper           =  +5.29      308  |   +1.80  389 |   +3.49   19 |  +28.72  152 |  Ole Miss
  98  Jessie-May Hall           =  +5.28      279  |   +4.54   29 |   +0.74  871 |  +31.84  103 |  TCU
  99  Tamar Singer              =  +5.28      428  |   +1.30  609 |   +3.98    6 |  +26.47  196 |  Butler
 100  Amarachi Kimpson          =  +5.24      396  |   +2.69  160 |   +2.56   92 |  +21.11  333 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Allison Weidner           =  +5.24      219  |   +2.86  137 |   +2.38  119 |  +38.79   43 |  Nebraska
 102  Jessica Dimaro            =  +5.22      260  |   +2.23  264 |   +2.98   46 |  +30.48  124 |  Virginia Tech
 103  Aaliyah Crump             =  +5.20      259  |   +2.31  245 |   +2.89   53 |  +19.90  371 |  Duke
 104  Aaliyah Moore             =  +5.12      261  |   +2.61  181 |   +2.51   98 |  +28.94  149 |  Tennessee
 105  Laila Hull                =  +5.07      230  |   +2.74  151 |   +2.33  131 |  +22.87  285 |  North Carolina
 106  Sara Sambolic             =  +5.05      163  |   +2.77  146 |   +2.28  147 |  +40.74   32 |  Michigan St.
 107  McKinna Brackens          =  +5.05      355  |   +3.47   79 |   +1.58  361 |  +26.55  194 |  Arizona St.
 108  Alana Obianozie           =  +5.04      308  |   +2.08  310 |   +2.97   48 |  +23.60  265 |  Louisiana Tech
 109  Clara Silva               =  +5.04      339  |   +2.87  133 |   +2.17  170 |  +31.70  105 |  TCU
 110  Toby Fournier             =  +5.04      222  |   +2.46  215 |   +2.58   88 |  +21.09  336 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Theryn Hallock            =  +5.02      276  |   +2.52  205 |   +2.50  100 |  +31.82  104 |  Michigan St.
 112  Amari Whiting             =  +5.02      298  |   +1.69  424 |   +3.32   27 |  +24.88  230 |  Iowa
 113  Naomi White               =  +5.00      324  |   +2.92  124 |   +2.09  193 |  +25.94  202 |  Tennessee
 114  Lizzy Spaight             =  +4.97      157  |   +2.62  176 |   +2.35  125 |  +46.00   13 |  Texas
 115  Jordan Lee                =  +4.96      364  |   +2.64  171 |   +2.31  135 |  +28.59  155 |  South Carolina
 116  Ava Watson                =  +4.95      360  |   +2.53  202 |   +2.42  109 |  +23.69  264 |  Ohio St.
 117  Gisella Maul              =  +4.93      308  |   +3.12  108 |   +1.81  283 |  +25.15  225 |  California
 118  Savannah Swords           =  +4.90      271  |   +3.21  101 |   +1.69  311 |  +36.07   61 |  Kentucky
 119  Tara Daye                 =  +4.90      395  |   +3.24   99 |   +1.66  331 |  +23.43  271 |  Rutgers
 120  Jada Eads                 =  +4.90      308  |   +2.36  235 |   +2.54   94 |  +26.27  200 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  McKenna Woliczko          =  +4.90      309  |   +4.15   37 |   +0.75  864 |  +25.35  216 |  Iowa
 122  Ava Heiden                =  +4.87      293  |   +1.87  376 |   +3.00   44 |  +25.19  222 |  Iowa
 123  Zakiya Stephenson         =  +4.87      341  |   +1.94  355 |   +2.93   49 |  +16.95  460 |  James Madison
 124  Brooklyn Stewart          =  +4.83      278  |   +2.90  127 |   +1.93  241 |  +27.90  165 |  Oklahoma
 125  Natalie Kussow            =  +4.82      371  |   +3.71   59 |   +1.11  596 |  +25.67  206 |  Minnesota
 126  Ahnay Adams               =  +4.80      381  |   +2.60  184 |   +2.20  168 |  +20.71  346 |  Miami (FL)
 127  Naomi Jones               =  +4.79      265  |   +2.95  123 |   +1.84  275 |  +32.67   95 |  Alabama
 128  Kate Harpring             =  +4.78      348  |   +2.55  193 |   +2.23  163 |  +14.46  541 |  North Carolina
 129  Me'Arah O'Neal            =  +4.77      266  |   +1.90  367 |   +2.86   58 |  +40.59   34 |  Kentucky
 130  Brihanna Crittendon       =  +4.76      197  |   +1.29  617 |   +3.47   20 |  +39.97   39 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Laci Steele               =  +4.75      241  |   +1.33  589 |   +3.42   23 |  +24.61  241 |  Wisconsin
 132  Daniela Abies             =  +4.74      356  |   +3.12  107 |   +1.62  347 |  +20.24  360 |  St. John's (NY)
 133  Shaila Nde                =  +4.74      410  |   +2.43  221 |   +2.30  137 |  +18.37  417 |  Kansas St.
 134  Aaliyah Chavez            =  +4.71      326  |   +2.34  237 |   +2.37  120 |  +18.93  401 |  Oklahoma
 135  Aaliyah Guyton            =  +4.70      231  |   +3.96   45 |   +0.74  872 |  +37.64   50 |  Illinois
 136  Jada Richard              =  +4.65      332  |   +2.37  233 |   +2.28  146 |  +26.34  198 |  Ole Miss
 137  Natalie Potts             =  +4.63      231  |   +3.12  109 |   +1.51  389 |  +36.47   58 |  Nebraska
 138  Timea Gardiner            =  +4.61      278  |   +2.59  186 |   +2.02  213 |  +25.38  213 |  UCLA
 139  Madison Morson            =  +4.60      272  |   +1.59  467 |   +3.01   42 |  +27.04  183 |  Arizona St.
 140  Lena Girardi              =  +4.60      356  |   +2.80  143 |   +1.79  287 |  +20.79  343 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Desiree Wooten            =  +4.58      425  |   +2.62  175 |   +1.95  232 |  +12.46  608 |  NC State
 142  Karlee White              =  +4.57      386  |   +3.38   88 |   +1.19  555 |   +8.30  832 |  Harvard
 143  Taissa Queiroz            =  +4.57      255  |   +1.71  418 |   +2.85   59 |  +20.09  363 |  North Carolina
 144  Maya Makalusky            =  +4.50      289  |   +2.87  134 |   +1.63  337 |  +27.69  170 |  Indiana
 145  Aniya Trent               =  +4.50      293  |   +2.67  166 |   +1.83  278 |  +27.82  167 |  Virginia Tech
 146  Lanie Grant               =  +4.50      349  |   +3.94   47 |   +0.55 1027 |  +29.53  142 |  TCU
 147  Devin Coppinger           =  +4.49      310  |   +3.49   74 |   +1.00  676 |  +26.73  189 |  Washington
 148  Anna Minaeva              =  +4.47      231  |   +2.11  298 |   +2.36  121 |  +44.38   19 |  LSU
 149  Skye Belker               =  +4.47      402  |   +1.69  428 |   +2.79   65 |  +11.60  640 |  Princeton
 150  Kate Sears                =  +4.47      300  |   +2.63  174 |   +1.85  272 |  +27.50  173 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Rashunda Jones            =  +4.46      366  |   +2.71  158 |   +1.75  293 |  +25.01  228 |  Arizona St.
 152  Ashlyn Watkins            =  +4.46      247  |   +2.48  211 |   +1.97  228 |  +30.44  126 |  South Carolina
 153  Madison Francis           =  +4.46      338  |   +3.66   63 |   +0.80  821 |  +24.52  244 |  Mississippi St.
 154  Tianna Chambers           =  +4.42      333  |   +2.41  225 |   +2.01  217 |  +31.36  109 |  Alabama
 155  Lety Vasconcelos          =  +4.40      154  |   +1.52  504 |   +2.88   56 |  +44.95   16 |  Illinois
 156  Ayla McDowell             =  +4.40      106  |   +1.95  349 |   +2.45  104 |  +47.91    8 |  South Carolina
 157  Edina Strausz             =  +4.38      288  |   +2.14  291 |   +2.24  159 |  +24.08  251 |  Tulane
 158  Ace Austin                =  +4.38      461  |   +3.41   82 |   +0.96  697 |  +27.44  175 |  Alabama
 159  Sophia Vital              =  +4.35      365  |   +2.30  247 |   +2.04  205 |  +13.85  560 |  Rhode Island
 160  Mackenzie Nelson          =  +4.34      386  |   +0.26 1311 |   +4.07    5 |  +21.85  306 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Ari Long                  =  +4.34      426  |   +2.91  126 |   +1.43  434 |  +16.25  485 |  Oregon
 162  Meredith Venner           =  +4.30      190  |   +3.18  102 |   +1.12  594 |  +35.40   66 |  Pittsburgh
 163  Blanca Quinonez           =  +4.28      303  |   +1.29  614 |   +2.99   45 |  +13.61  567 |  UConn
 164  Nunu Agara                =  +4.28      307  |   +1.48  516 |   +2.81   63 |  +21.13  331 |  Maryland
 165  Maddie Webber             =  +4.27      209  |   +3.26   97 |   +1.01  662 |  +37.61   51 |  Illinois
 166  Reese Beaty               =  +4.25      361  |   +2.66  168 |   +1.59  360 |  +23.38  273 |  Mississippi St.
 167  Mia Woolfolk              =  +4.25      315  |   +2.13  292 |   +2.12  185 |  +29.37  143 |  Vanderbilt
 168  Reese Ross                =  +4.24      305  |   +2.33  240 |   +1.90  249 |  +34.02   83 |  Baylor
 169  Chyra Evans               =  +4.22      306  |   +2.16  287 |   +2.06  200 |  +21.56  316 |  Utah
 170  Kennedy Cambridge         =  +4.18      381  |   +1.02  752 |   +3.16   36 |  +22.19  303 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Rylie Theuerkauf          =  +4.14      294  |   +2.45  216 |   +1.69  312 |  +27.07  181 |  Tennessee
 172  Kailey Woolston           =  +4.14      378  |   +2.61  177 |   +1.53  382 |  +20.78  344 |  BYU
 173  Ashley Sofilkanich        =  +4.14      184  |   +1.90  368 |   +2.24  160 |  +42.82   25 |  Michigan
 174  Brooklyn Meyer            =  +4.11      278  |   +3.93   49 |   +0.19 1398 |   +5.44 1043 |  South Dakota St.
 175  Leah Macy                 =  +4.09      382  |   +2.43  222 |   +1.67  327 |  +25.42  212 |  Notre Dame
 176  Judit Valero              =  +4.08      350  |   +0.84  873 |   +3.24   29 |  +26.91  186 |  Butler
 177  Lara Somfai               =  +4.08      311  |   +2.11  301 |   +1.97  229 |  +31.65  106 |  TCU
 178  Bri McDaniel              =  +4.08      256  |   +1.83  387 |   +2.25  156 |  +18.91  402 |  Maryland
 179  Autumn Fleary             =  +4.08      235  |   +2.04  319 |   +2.04  209 |  +18.16  427 |  Duke
 180  Jess-Mine Zodia           =  +4.07      241  |   +1.73  411 |   +2.34  127 |  +21.64  313 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Lucia Yenes               =  +4.07      245  |   +3.10  110 |   +0.96  698 |  +16.15  490 |  San Francisco
 182  Malia Samuels             =  +4.06      368  |   +1.97  345 |   +2.09  191 |  +22.52  297 |  Indiana
 183  Mykelle Richards          =  +4.06      183  |   +1.23  643 |   +2.83   61 |  +37.03   56 |  Alabama
 184  Brinley Cannon            =  +4.05      337  |   +2.42  224 |   +1.63  339 |  +21.45  320 |  BYU
 185  Madison Greene            =  +4.04      248  |   +1.98  342 |   +2.06  199 |  +31.10  115 |  Vanderbilt
 186  Audi Crooks               =  +4.03      348  |   +2.53  204 |   +1.50  402 |  +22.87  286 |  Oklahoma St.
 187  Ryann Bennett             =  +4.01      222  |   +2.98  119 |   +1.03  649 |  +30.24  132 |  Southern California
 188  Julia Scott               =  +4.00      194  |   +2.59  189 |   +1.41  441 |  +29.57  140 |  Clemson
 189  Hilke Feldrappe           =  +3.99      391  |   +1.38  558 |   +2.61   84 |   +9.54  754 |  Columbia
 190  Isimenme Ozzy-Momodu      =  +3.99      202  |   +2.66  167 |   +1.33  476 |  +28.75  151 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Kennadi Williams          =  +3.99      214  |   +1.19  659 |   +2.80   64 |  +34.98   69 |  Nebraska
 192  Qadence Samuels           =  +3.99      386  |   +2.67  165 |   +1.32  481 |  +11.43  650 |  NC State
 193  Claire Johnson            =  +3.98      298  |   +2.03  325 |   +1.95  234 |  +16.62  476 |  Murray St.
 194  Delaney Thomas            =  +3.97      216  |   +1.68  429 |   +2.29  143 |  +19.23  389 |  Duke
 195  Taylor Feldman            =  +3.97      158  |   +1.92  361 |   +2.05  202 |  +25.57  208 |  High Point
 196  Cassie Gallagher          =  +3.97      366  |   +2.54  201 |   +1.44  428 |   +8.12  846 |  Marshall
 197  Sara Okeke                =  +3.97      262  |   +3.77   56 |   +0.19 1392 |  +32.62   97 |  Southern California
 198  Avary Cain                =  +3.97      383  |   +3.23  100 |   +0.74  870 |  +16.80  469 |  Oregon
 199  Kiyomi McMiller           =  +3.96      283  |   +2.29  253 |   +1.67  322 |  +12.63  600 |  Florida
 200  Melissa Guillet           =  +3.95      274  |   +3.53   72 |   +0.43 1153 |  +24.84  231 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Taliah Scott              =  +3.95      357  |   +3.27   95 |   +0.69  916 |  +30.28  130 |  Baylor
 202  Taryn Barbot              =  +3.95      380  |   +2.64  172 |   +1.31  491 |  +24.46  247 |  Pittsburgh
 203  Sienna Harvey             =  +3.94      374  |   +1.93  359 |   +2.01  218 |  +19.05  396 |  Iowa St.
 204  Ambrosia Cole             =  +3.93      394  |   +1.46  520 |   +2.46  103 |  +14.42  546 |  Texas Tech
 205  Diawna Carter-Hartley     =  +3.92      245  |   +2.68  161 |   +1.24  520 |  +12.99  591 |  Xavier
 206  Saniya Jackson            =  +3.89      377  |   +1.74  408 |   +2.15  177 |  +25.17  224 |  Butler
 207  Tzoana Tampakou           =  +3.88      239  |   +1.76  405 |   +2.12  184 |  +21.80  308 |  Kansas St.
 208  Alexia Weaver             =  +3.87      365  |   +2.03  322 |   +1.83  279 |  +18.05  431 |  Louisiana Tech
 209  Logan Nissley             =  +3.86      162  |   +2.89  130 |   +0.97  690 |  +34.21   80 |  Nebraska
 210  Sydney Benally            =  +3.85      345  |   +2.22  269 |   +1.62  342 |  +22.24  301 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Tjasa Turnsek             =  +3.84      325  |   +1.74  409 |   +2.10  189 |  +19.73  376 |  Iowa St.
 212  Caliyah DeVillasee        =  +3.84      390  |   +2.53  203 |   +1.31  487 |  +11.31  653 |  Cincinnati
 213  Bella Hines               =  +3.84      259  |   +1.77  401 |   +2.07  198 |  +33.25   91 |  TCU
 214  Kennedy Fauntleroy        =  +3.83      344  |   +2.63  173 |   +1.21  542 |  +23.15  279 |  Tennessee
 215  Tatum Greene              =  +3.83      282  |   +1.43  535 |   +2.40  117 |  +23.57  269 |  Florida St.
 216  Justine Loubens           =  +3.82      101  |   +1.67  433 |   +2.15  174 |  +44.03   22 |  South Carolina
 217  Kylie Torrence            =  +3.82      291  |   +1.11  704 |   +2.72   72 |  +31.59  107 |  Alabama
 218  Olivia Hutcherson         =  +3.82      373  |   +1.61  460 |   +2.21  164 |   +9.93  735 |  Princeton
 219  Nya Smith                 =  +3.82      359  |   +2.30  248 |   +1.52  388 |  +19.09  394 |  Georgia
 220  Elsa Lemmilä              =  +3.81      308  |   +1.07  726 |   +2.75   69 |  +23.57  268 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Mara Braun                =  +3.81      381  |   +2.87  132 |   +0.94  721 |  +23.60  266 |  Minnesota
 222  Jordan Marshall           =  +3.80      349  |   +1.02  756 |   +2.78   67 |  +19.61  378 |  Louisiana Tech
 223  Mecailin Marshall         =  +3.80      266  |   +2.23  267 |   +1.57  365 |  +18.80  409 |  Colorado
 224  Alex-Anne Bessette        =  +3.79      234  |   +2.84  138 |   +0.95  710 |  +22.55  295 |  Iowa St.
 225  Jana Sallman              =  +3.79      217  |   +1.85  382 |   +1.94  236 |  +14.87  524 |  Grand Canyon
 226  Shawnee Nordstrom         =  +3.78      311  |   +2.55  194 |   +1.23  527 |  +13.56  568 |  LMU (CA)
 227  Lola Lampley              =  +3.78      210  |   +1.76  402 |   +2.02  216 |  +42.82   26 |  LSU
 228  Meredith Mayes            =  +3.78      154  |   +2.20  281 |   +1.58  362 |  +24.72  237 |  Abilene Christian
 229  Mia Pauldo                =  +3.75      480  |   +2.77  147 |   +0.98  687 |  +19.37  387 |  Rutgers
 230  Kennedy Simpson           =  +3.75      198  |   +2.17  284 |   +1.58  363 |  +30.86  119 |  Tulane


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Giselle Janowski          =  +3.75      196  |   +1.54  498 |   +2.21  166 |  +22.86  287 |  Wisconsin
 232  Ny'Ceara Pryor            =  +3.73      411  |   +2.38  231 |   +1.35  467 |  +17.55  446 |  St. John's (NY)
 233  Cearah Parchment          =  +3.73      166  |   +2.61  178 |   +1.11  595 |  +38.29   47 |  Illinois
 234  Lay Fantroy               =  +3.72      328  |   +1.38  560 |   +2.34  129 |  +24.07  253 |  Texas St.
 235  Tanja Valancic            =  +3.72      359  |   +2.41  226 |   +1.31  488 |   +2.77 1272 |  Washington St.
 236  Fliss Henderson           =  +3.72      358  |   +2.25  259 |   +1.47  415 |   +7.95  858 |  Columbia
 237  Lola Donez                =  +3.70      274  |   +1.39  557 |   +2.32  134 |  +19.38  385 |  Fresno St.
 238  Ayanna-Sarai Darrington   =  +3.70      182  |   +2.11  302 |   +1.60  353 |  +30.58  122 |  Arizona St.
 239  Claire O'Connor           =  +3.70      193  |   +2.22  268 |   +1.48  410 |  +22.33  300 |  Colorado
 240  Olivia Vukosa             =  +3.69      203  |   +0.55 1091 |   +3.14   38 |  +16.80  468 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Amori Jarrett             =  +3.69      231  |   +1.92  360 |   +1.76  292 |  +16.88  463 |  Rhode Island
 242  Laia Conesa               =  +3.68      310  |   +2.59  185 |   +1.09  615 |  +19.88  372 |  Utah
 243  Fatou Diakite             =  +3.68      299  |   +2.77  148 |   +0.91  738 |  +17.48  449 |  South Fla.
 244  Adriana Díaz              =  +3.68      198  |   +3.65   67 |   +0.02 1575 |  +26.53  195 |  Ohio St.
 245  Trinity Jones             =  +3.67      277  |   +1.07  725 |   +2.61   85 |  +20.34  357 |  Maryland
 246  Chloe Briggs              =  +3.67      350  |   +1.79  392 |   +1.89  256 |  +10.09  727 |  California Baptist
 247  Vernell Atamah            =  +3.67      193  |   +1.99  338 |   +1.68  318 |  +37.66   49 |  Vanderbilt
 248  Hannah Chicken            =  +3.67      300  |   +1.72  417 |   +1.95  233 |  +17.07  458 |  Illinois St.
 249  Kennedy Klick             =  +3.67      191  |   +2.97  121 |   +0.70  908 |  +28.50  156 |  Minnesota
 250  Camille Williams          =  +3.66      128  |   +2.82  140 |   +0.84  780 |  +44.34   20 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Kennedy Sanders           =  +3.65      280  |   +2.12  294 |   +1.53  380 |  +18.32  422 |  Colorado
 252  Gianna Corbitt            =  +3.65      288  |   +1.37  573 |   +2.28  148 |  +20.06  365 |  Miami (FL)
 253  Tori Oehrlein             =  +3.65      231  |   +3.40   84 |   +0.25 1337 |  +26.56  193 |  Minnesota
 254  Nevaeh Jackson            =  +3.64      402  |   +1.51  507 |   +2.13  179 |  +24.68  238 |  Butler
 255  Maddi Stewart             =  +3.64      163  |   +0.97  777 |   +2.66   78 |  +37.89   48 |  Nebraska
 256  Danyella Mporokoso        =  +3.63      306  |   +3.65   65 |   -0.03 1624 |  +17.37  451 |  Illinois St.
 257  Gina Garcia               =  +3.62      404  |   +2.71  157 |   +0.91  739 |  +16.70  472 |  Kansas St.
 258  Kymora Johnson            =  +3.62      420  |   +3.55   71 |   +0.07 1543 |  +11.34  651 |  Virginia
 259  Lyla Coogen               =  +3.60       91  |   +1.55  490 |   +2.05  204 |  +33.12   92 |  Virginia
 260  Ashlyn Koupal             =  +3.59      219  |   +2.59  188 |   +1.00  673 |  +32.26  101 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Savannah Catalon          =  +3.58      439  |   +1.34  585 |   +2.24  161 |   +2.79 1270 |  Seton Hall
 262  Khamil Pierre             =  +3.58      397  |   +2.68  163 |   +0.90  744 |  +11.01  673 |  NC State
 263  Nikki Kerstein            =  +3.57      173  |   +1.51  508 |   +2.05  201 |  +27.89  166 |  Wisconsin
 264  Stailee Heard             =  +3.56      400  |   +2.65  169 |   +0.91  734 |  +20.59  350 |  Oklahoma St.
 265  Mary Moses Amaniyo        =  +3.56      273  |   +1.20  655 |   +2.36  122 |   +9.95  734 |  UTEP
 266  Kenzie Hare               =  +3.56      385  |   +2.21  275 |   +1.35  468 |  +21.41  321 |  Indiana
 267  Addison Bjorn             =  +3.55      196  |   +3.15  105 |   +0.40 1176 |  +37.53   52 |  Texas
 268  Evalyse Cole              =  +3.55      287  |   +0.92  816 |   +2.63   81 |   +7.86  864 |  Toledo
 269  Divine Tumba              =  +3.52      202  |   +1.95  348 |   +1.56  369 |  +22.91  284 |  West Virginia
 270  Rachael Okokoh            =  +3.51      176  |   +0.81  896 |   +2.70   73 |  +32.77   94 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Jade Weathersby           =  +3.50      205  |   +2.00  336 |   +1.50  396 |  +13.34  577 |  Florida
 272  Ruby Perkins              =  +3.48      342  |   +1.01  760 |   +2.47  101 |  +21.11  334 |  California
 273  Achol Akot                =  +3.48      269  |   +2.08  309 |   +1.40  443 |  +14.71  529 |  North Carolina
 274  Carys Baker               =  +3.48      292  |   +1.70  420 |   +1.77  291 |  +28.79  150 |  Louisville
 275  Ja'Mia Harris             =  +3.47      276  |   +1.17  669 |   +2.30  139 |  +14.63  536 |  Auburn
 276  Zoe Best                  =  +3.47      299  |   +1.39  553 |   +2.08  196 |   +7.38  899 |  Charlotte
 277  Rusne Augustinaite        =  +3.47      248  |   +1.20  656 |   +2.27  150 |  +24.81  232 |  Clemson
 278  Marta Llompart            =  +3.47      405  |   +2.23  265 |   +1.24  524 |  +13.20  583 |  Houston
 279  Nevaeh Foster             =  +3.46      329  |   +1.34  588 |   +2.12  183 |  +12.60  601 |  UIC
 280  Jasmine Brown-Hagger      =  +3.45      217  |   +2.14  289 |   +1.31  489 |  +36.44   59 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Filipa Barros             =  +3.44      363  |   +2.52  206 |   +0.92  731 |  +17.64  441 |  Utah
 282  Addison Baxter            =  +3.43      318  |   +1.53  501 |   +1.90  250 |  +13.15  585 |  Miami (OH)
 283  Kennedie Shuler           =  +3.43      332  |   +2.52  207 |   +0.91  736 |   +7.02  922 |  Oregon St.
 284  Brooke Moore              =  +3.41      205  |   +1.42  545 |   +1.99  222 |  +24.50  245 |  St. John's (NY)
 285  Janeya Grant              =  +3.39      319  |   +0.99  770 |   +2.40  114 |  +18.84  407 |  St. John's (NY)
 286  Dionna Gray               =  +3.38      212  |   +0.02 1540 |   +3.36   26 |  +18.21  425 |  Arizona
 287  Katie Fiso                =  +3.38      489  |   +4.30   34 |   -0.93 2496 |  +13.54  569 |  Oregon
 288  Nevaeh Thomas             =  +3.37      342  |   +2.28  255 |   +1.09  610 |  +15.55  503 |  Illinois St.
 289  Oluchi Okananwa           =  +3.35      302  |   +2.96  122 |   +0.40 1183 |  +18.17  426 |  Maryland
 290  Blessing Adebanjo         =  +3.35      193  |   +0.81  900 |   +2.54   93 |  +24.61  242 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Anaya Hardy               =  +3.33      304  |   +1.59  468 |   +1.74  298 |  +25.54  209 |  Notre Dame
 292  Rhyan Mogel               =  +3.33      276  |   +1.31  604 |   +2.02  212 |  +10.98  674 |  Portland
 293  Jessica Peterson          =  +3.33      281  |   +0.92  823 |   +2.41  110 |  +14.22  548 |  Auburn
 294  Brooke Quarles-Daniels    =  +3.32      106  |   +1.48  514 |   +1.84  274 |  +39.22   41 |  South Carolina
 295  Zennia Thomas             =  +3.32      271  |   +2.43  223 |   +0.89  748 |  +24.73  235 |  Rutgers
 296  Elodie Lutbert            =  +3.31      335  |   +2.21  277 |   +1.11  602 |  +14.68  530 |  Houston
 297  Sofia Ceppellotti         =  +3.31      372  |   +2.09  304 |   +1.22  530 |  +22.94  283 |  Texas St.
 298  Erica Gribble             =  +3.29       99  |   +2.18  283 |   +1.11  597 |  +33.52   89 |  Virginia
 299  Olivia Jones              =  +3.28      378  |   +2.48  213 |   +0.81  808 |   +6.98  928 |  Harvard
 300  Taryn Sides               =  +3.28      457  |   +0.68  987 |   +2.60   86 |  +15.43  509 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Talexa Weeter             =  +3.27      176  |   +1.26  630 |   +2.01  221 |  +28.34  159 |  Oklahoma St.
 302  Ellie Brueggemann         =  +3.26      212  |   +3.95   46 |   -0.69 2291 |  +23.27  276 |  Oklahoma St.
 303  Chloe Sotell              =  +3.26      118  |   +1.87  375 |   +1.39  452 |  +41.09   30 |  Maryland
 304  Jordin Blackmon           =  +3.25      261  |   +1.54  496 |   +1.71  309 |  +20.68  347 |  Rice
 305  Destiny Agubata           =  +3.25      381  |   +2.86  135 |   +0.39 1192 |  +10.19  721 |  Georgetown
 306  Madison O'Connor          =  +3.25      145  |   +0.58 1058 |   +2.67   77 |  +14.86  525 |  Montana St.
 307  Trista Fayta              =  +3.24      352  |   +2.06  318 |   +1.18  559 |  +14.65  533 |  Illinois St.
 308  Jana El Alfy              =  +3.23      152  |   +1.55  489 |   +1.69  315 |  +21.70  312 |  UConn
 309  Aneisha Scott             =  +3.23      385  |   +2.88  131 |   +0.36 1226 |  +15.28  512 |  Richmond
 310  Keziah Lofton             =  +3.23      100  |   +0.97  778 |   +2.26  152 |  +46.53   12 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Lainie Douglas            =  +3.22      297  |   +2.27  256 |   +0.95  717 |  +11.20  660 |  Missouri St.
 312  Aryss Macktoon            =  +3.21      177  |   +1.44  532 |   +1.77  290 |  +26.66  191 |  Mississippi St.
 313  Kierra Morrow             =  +3.21      249  |   +0.89  840 |   +2.32  133 |  +10.48  703 |  Elon
 314  Marya Boiko               =  +3.20      131  |   +1.19  662 |   +2.02  214 |  +36.15   60 |  Maryland
 315  Ehis Etute                =  +3.20      414  |   +3.66   64 |   -0.46 2084 |  +14.92  523 |  Oregon
 316  Jordan Speiser            =  +3.18      343  |   +2.09  305 |   +1.10  606 |  +20.57  351 |  Oklahoma
 317  Kassie Ingram             =  +3.18      292  |   +1.34  587 |   +1.84  277 |   +9.30  771 |  Marshall
 318  Meeyah Green              =  +3.17      179  |   +2.15  288 |   +1.02  655 |  +27.29  178 |  Clemson
 319  Rainey Welson             =  +3.17      229  |   +1.18  665 |   +1.98  226 |  +20.11  362 |  Maryland
 320  Savannah Henderson        =  +3.17      273  |   +2.47  214 |   +0.70  900 |  +22.13  304 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Shania James              =  +3.16      326  |   +1.06  732 |   +2.11  188 |  +10.91  676 |  SMU
 322  Katie Collins             =  +3.16      311  |   +2.61  180 |   +0.55 1036 |  +10.28  714 |  Penn
 323  Khyala Ngodu              =  +3.15      287  |   +1.56  486 |   +1.59  357 |  +18.65  412 |  West Virginia
 324  Arisa Ihara               =  +3.15      330  |   +2.69  159 |   +0.46 1118 |  +16.59  477 |  Richmond
 325  Macie Phifer              =  +3.15      262  |   +1.02  758 |   +2.14  178 |  +20.91  341 |  Mississippi St.
 326  Anya McKenzie             =  +3.14      190  |   +1.73  414 |   +1.41  440 |  +16.67  473 |  New Hampshire
 327  Adaline Sheplee           =  +3.13      286  |   +2.49  210 |   +0.65  943 |  +16.97  459 |  Wisconsin
 328  Payton Hull               =  +3.13      240  |   +1.83  386 |   +1.30  497 |  +18.35  419 |  Abilene Christian
 329  Erin Woodson              =  +3.13      214  |   +2.32  243 |   +0.81  809 |  +17.54  447 |  Abilene Christian
 330  Rachel Thatcher           =  +3.12      315  |   +2.16  286 |   +0.96  702 |  +10.52  701 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Milan Brown               =  +3.11      336  |   +0.21 1375 |   +2.91   50 |  +16.63  475 |  Georgia
 332  Edie Clarke               =  +3.11      272  |   +0.82  884 |   +2.28  145 |  +19.37  386 |  Clemson
 333  Dakota Howard             =  +3.10      244  |   +0.89  842 |   +2.21  165 |  +21.23  329 |  Georgia
 334  Olivia Hamlin             =  +3.10      385  |   +2.68  162 |   +0.42 1161 |  +19.43  383 |  BYU
 335  Emilee Fox                =  +3.10      277  |   +3.74   58 |   -0.65 2261 |   +4.09 1160 |  South Dakota St.
 336  Taylor Barbot             =  +3.10      336  |   +2.39  229 |   +0.70  894 |  +23.95  257 |  Pittsburgh
 337  Alisa Williams            =  +3.09      213  |   +1.59  471 |   +1.50  394 |  +24.64  240 |  Indiana
 338  Marley Washenitz          =  +3.09      240  |   +2.72  156 |   +0.37 1213 |   +6.96  930 |  UNLV
 339  Sophie Burrows            =  +3.08      242  |   +2.86  136 |   +0.22 1363 |  +16.87  465 |  North Carolina
 340  Rylee Little              =  +3.08      227  |   +1.91  363 |   +1.17  563 |  +23.24  277 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Candy Edokpaigbe          =  +3.08      356  |   +1.40  550 |   +1.67  323 |  +10.81  683 |  San Francisco
 342  Camdyn Nelson             =  +3.07      403  |   +2.73  154 |   +0.34 1243 |   +7.08  915 |  Northwestern
 343  Grace Oliver              =  +3.06      293  |   +2.25  260 |   +0.81  807 |  +10.69  691 |  Boston College
 344  Macie Arzner              =  +3.06      191  |   +1.52  503 |   +1.53  381 |  +27.74  168 |  Pittsburgh
 345  Bralyah Miller            =  +3.05      107  |   +2.08  307 |   +0.97  695 |  +17.87  437 |  North Texas
 346  Reniya Kelly              =  +3.05      323  |   +1.73  413 |   +1.33  478 |  +11.11  666 |  North Carolina
 347  Nuria Jurjo               =  +3.05      265  |   +1.16  675 |   +1.89  255 |  +16.08  492 |  Miami (OH)
 348  Ariyana Cradle            =  +3.05      201  |   +1.31  602 |   +1.74  301 |  +28.22  161 |  Louisville
 349  Ciara Byars               =  +3.03       89  |   +1.78  396 |   +1.25  513 |  +47.09   10 |  Michigan
 350  Aliyahna Morris           =  +3.03      332  |   +2.03  324 |   +1.00  668 |  +10.36  709 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Addison Harris            =  +3.02      180  |   -0.07 1623 |   +3.09   40 |  +10.73  688 |  Montana St.
 352  Gigi Bower                =  +3.01      164  |   +1.58  477 |   +1.44  430 |  +11.32  652 |  Ohio
 353  Keanna Salave'a           =  +3.00      248  |   +1.15  682 |   +1.85  268 |  +17.75  439 |  Idaho
 354  Emma Broliron             =  +3.00      171  |   +1.39  556 |   +1.61  349 |  +28.23  160 |  Michigan St.
 355  Ellie Muller              =  +2.99      242  |   +3.25   98 |   -0.25 1852 |  +16.36  482 |  Missouri
 356  Nene Ndiaye               =  +2.99      393  |   +2.44  218 |   +0.55 1038 |  +20.07  364 |  Oklahoma St.
 357  Josephine Fontana         =  +2.99      287  |   +1.63  452 |   +1.36  464 |  +18.03  432 |  Richmond
 358  Aiyana Mitchell           =  +2.99      223  |   +1.54  495 |   +1.45  425 |  +28.15  162 |  Vanderbilt
 359  Lili Krasovec             =  +2.98      309  |   +0.81  893 |   +2.17  172 |  +25.35  215 |  Butler
 360  Jill Jekot                =  +2.97      263  |   +2.22  272 |   +0.76  852 |   +1.81 1338 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Lainey Spear              =  +2.97      231  |   +1.88  374 |   +1.10  607 |  +11.83  629 |  Portland
 362  Ruby Whitehorn            =  +2.97      340  |   +1.76  404 |   +1.21  540 |  +23.14  280 |  Arizona St.
 363  Jamison Philip            =  +2.97      176  |   +0.67 1002 |   +2.30  141 |  +12.47  607 |  Montana St.
 364  Stefanie Ingram           =  +2.96      365  |   +2.21  278 |   +0.76  854 |  +14.61  538 |  South Fla.
 365  Clare Coyle               =  +2.96      369  |   +1.03  742 |   +1.92  245 |  +12.77  596 |  Furman
 366  Ahrray Young              =  +2.95      246  |   +1.09  715 |   +1.87  264 |  +10.76  686 |  UC Irvine
 367  Bonnie Deas               =  +2.95      219  |   +1.00  765 |   +1.95  235 |  +23.94  258 |  UCLA
 368  Taylor Barnes             =  +2.94      357  |   +1.44  531 |   +1.50  404 |  +20.28  359 |  California
 369  Journey Houston           =  +2.94      227  |   +2.29  254 |   +0.65  941 |  +21.36  323 |  Iowa
 370  Leah Harmon               =  +2.93      275  |   +1.93  358 |   +1.00  669 |  +25.28  218 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Albina Syla               =  +2.93      235  |   +1.85  383 |   +1.08  617 |  +24.65  239 |  California
 372  Jailyn Banks              =  +2.93      256  |   +0.85  871 |   +2.08  195 |  +18.32  420 |  Georgia
 373  Shannon Dowell            =  +2.92      304  |   +1.22  648 |   +1.70  310 |  +19.53  380 |  California
 374  Fatmata Janneh            =  +2.92      296  |   +2.21  274 |   +0.70  895 |  +23.71  263 |  Tennessee
 375  Hope Hassmann             =  +2.91      313  |   +2.59  190 |   +0.33 1258 |  +15.22  514 |  Idaho
 376  Aga Makurat               =  +2.90      340  |   +1.46  522 |   +1.44  427 |  +18.68  411 |  Florida St.
 377  Sophie Glancey            =  +2.90      309  |   +2.90  128 |   +0.00 1604 |  +10.21  719 |  Santa Clara
 378  Shay Bollin               =  +2.90      200  |   +1.67  436 |   +1.23  528 |  +21.10  335 |  Wisconsin
 379  Bree Robinson             =  +2.89      386  |   +0.54 1104 |   +2.36  123 |  +11.83  630 |  James Madison
 380  Mailien Rolf              =  +2.89      306  |   +1.68  432 |   +1.21  539 |  +10.60  697 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Addison Deal              =  +2.89      295  |   +3.17  103 |   -0.29 1903 |  +17.36  452 |  Wisconsin
 382  Riley Makalusky           =  +2.88      185  |   +1.43  538 |   +1.45  421 |  +26.57  192 |  Tennessee
 383  Kendall Puryear           =  +2.88      297  |   +1.37  568 |   +1.50  395 |  +13.74  563 |  South Fla.
 384  Breanna Williams          =  +2.88      206  |   +2.84  139 |   +0.04 1561 |  +16.50  479 |  Arizona
 385  Grace McCallop            =  +2.87      199  |   +0.82  890 |   +2.05  203 |  +21.63  314 |  Arkansas
 386  Jayda Brown               =  +2.86      240  |   +0.23 1345 |   +2.62   82 |  +24.57  243 |  Tulane
 387  Kyndal Walker             =  +2.85      172  |   +1.18  663 |   +1.66  330 |   +4.85 1088 |  Georgia Tech
 388  Maya Hernandez            =  +2.84      293  |   +1.28  621 |   +1.56  370 |  +11.68  636 |  LMU (CA)
 389  Mya Babbitt               =  +2.84      279  |   +2.11  297 |   +0.73  877 |  +19.56  379 |  Iowa St.
 390  Syvannah Dawson           =  +2.84      261  |   +2.38  230 |   +0.45 1124 |  +19.02  397 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Maddyn Greenway           =  +2.84      190  |   +1.57  479 |   +1.27  509 |  +35.81   62 |  Kentucky
 392  Phoenix Stotijn           =  +2.83      259  |   +1.02  757 |   +1.82  282 |  +14.67  532 |  Auburn
 393  Natasa Tausova            =  +2.83      207  |   +2.12  293 |   +0.71  891 |  +14.44  542 |  San Francisco
 394  Anete Adler               =  +2.82      106  |   +1.79  393 |   +1.03  643 |  +27.07  182 |  Colorado
 395  Gracie Merkle             =  +2.82      231  |   +2.06  315 |   +0.76  849 |  +25.28  219 |  Minnesota
 396  Ashanti Fox               =  +2.82      363  |   +1.70  419 |   +1.12  592 |   +7.01  924 |  Elon
 397  Mia Moore                 =  +2.82      370  |   +1.31  605 |   +1.51  391 |  +18.51  416 |  Clemson
 398  Samantha Voll             =  +2.81      258  |   +1.36  576 |   +1.45  423 |   +7.40  897 |  St. Thomas (MN)
 399  Laura Williams            =  +2.81      192  |   +0.19 1383 |   +2.62   83 |  +26.71  190 |  Southern California
 400  Lulu Twidale              =  +2.81      365  |   +1.84  384 |   +0.96  699 |  +19.33  388 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Rhema Collins             =  +2.80      250  |   +1.92  362 |   +0.89  751 |  +13.39  574 |  Texas Tech
 402  Emily Fisher              =  +2.80      167  |   +0.84  874 |   +1.96  231 |  +30.92  117 |  Nebraska
 403  Pania Davis               =  +2.80      131  |   +1.95  350 |   +0.85  772 |  +34.79   71 |  Southern California
 404  Maggie Mendelson          =  +2.80      256  |   +0.28 1302 |   +2.52   96 |   +9.43  763 |  Pepperdine
 405  Meghan Andersen           =  +2.79      355  |   +1.75  407 |   +1.03  642 |   +8.79  804 |  Fairfield
 406  Ally Sweeney              =  +2.77      414  |   +2.73  155 |   +0.04 1562 |  +14.02  555 |  Richmond
 407  Brynn McGaughy            =  +2.77      269  |   +1.95  351 |   +0.82  794 |  +25.29  217 |  Washington
 408  Prasayus Notoa            =  +2.76      305  |   +1.69  427 |   +1.07  623 |  +20.19  361 |  BYU
 409  Jaya McClure              =  +2.76       98  |   +1.02  753 |   +1.74  299 |  +22.33  299 |  Miami (OH)
 410  Emma Risch                =  +2.75      252  |   +1.96  346 |   +0.79  827 |  +19.51  381 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Aurora Sørbye             =  +2.75      336  |   +2.74  152 |   +0.01 1601 |  +13.24  582 |  Wake Forest
 412  Jacey Boesel              =  +2.74      229  |   +1.66  440 |   +1.09  616 |  +16.72  471 |  Idaho
 413  Callin Hake               =  +2.74      312  |   +1.62  457 |   +1.12  587 |  +19.22  391 |  Oklahoma St.
 414  Skylar Forbes             =  +2.73      342  |   +2.20  280 |   +0.53 1051 |  +16.49  480 |  West Virginia
 415  Cali Smallwood            =  +2.73      194  |   +2.56  192 |   +0.17 1421 |  +25.14  226 |  Mississippi St.
 416  Aniah Alexis              =  +2.73      352  |   +0.70  975 |   +2.03  210 |  +16.16  489 |  Rice
 417  EJ Bender                 =  +2.73      179  |   +2.64  170 |   +0.08 1523 |   +6.98  929 |  Villanova
 418  Johnea Donahue            =  +2.72      368  |   +2.76  149 |   -0.03 1631 |   +9.24  779 |  Georgetown
 419  Ayanna Franks             =  +2.71      296  |   +1.88  372 |   +0.83  781 |   +5.82 1017 |  Massachusetts
 420  Maya Foz                  =  +2.71      267  |   +1.48  513 |   +1.22  533 |   +9.41  764 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Halle Vice                =  +2.69       98  |   +1.26  631 |   +1.44  429 |  +25.91  203 |  Marquette
 422  Mekhia Chase              =  +2.69      307  |   +2.27  258 |   +0.42 1164 |  +16.27  484 |  Fresno St.
 423  Maysen Hill               =  +2.68      250  |   +1.96  347 |   +0.72  878 |  +27.92  164 |  Pittsburgh
 424  Dora Toman                =  +2.68      274  |   +1.51  506 |   +1.16  567 |  +19.08  395 |  Tulsa
 425  Grace Ezebilo             =  +2.68      365  |   +0.81  898 |   +1.87  262 |   +8.25  835 |  SMU
 426  Emily McElmurry           =  +2.67      262  |   +2.08  308 |   +0.59  992 |   +8.24  837 |  Eastern Wash.
 427  Alicia Newell             =  +2.66      322  |   +1.63  455 |   +1.04  641 |   +7.72  872 |  George Washington
 428  Kaylah Turner             =  +2.66      335  |   +2.60  183 |   +0.06 1546 |   +6.21  990 |  Temple
 429  Ines Noguero              =  +2.66      277  |   +1.79  390 |   +0.86  766 |   +6.47  969 |  Georgia Tech
 430  Jhai Johnson              =  +2.66      192  |   +1.31  600 |   +1.35  470 |  +30.40  127 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Reychel Douglas           =  +2.65      152  |   +0.81  897 |   +1.84  276 |  +22.78  288 |  Rice
 432  Caitlin Kramer            =  +2.64      367  |   +1.38  565 |   +1.26  510 |  +15.07  519 |  Colorado St.
 433  Jocelyn Faison            =  +2.64      196  |   +0.78  916 |   +1.85  267 |  +21.57  315 |  Iowa
 434  BO.FROST                  =  +2.63       88  |   +1.42  544 |   +1.21  544 |  +29.61  139 |  Georgetown
 435  Saniyah Craig             =  +2.63      321  |   +2.03  326 |   +0.60  983 |   +6.88  938 |  Temple
 436  Sophie Swanson            =  +2.62      335  |   +2.61  179 |   +0.01 1590 |   +7.63  875 |  Dayton
 437  Jasia Ross                =  +2.61      181  |   +0.10 1465 |   +2.52   97 |  +15.76  498 |  Austin Peay
 438  Bergan Kinnebrew          =  +2.61      274  |   +1.31  601 |   +1.30  492 |   +2.67 1277 |  UNLV
 439  Vittoria Blasigh          =  +2.61      482  |   +2.11  300 |   +0.50 1081 |  +11.44  649 |  UCF
 440  Isi Etute                 =  +2.60      233  |   +1.78  398 |   +0.82  795 |  +30.78  121 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Zoe Borter                =  +2.60      280  |   +0.98  772 |   +1.62  344 |  +11.23  656 |  UC Santa Barbara
 442  Tori Schlagel             =  +2.60      295  |   +1.47  518 |   +1.13  584 |   +8.80  803 |  South Dakota
 443  Adeang Ring               =  +2.60      180  |   +1.38  561 |   +1.22  537 |  +14.82  528 |  Virginia
 444  Khady Leye                =  +2.59      314  |   +3.26   96 |   -0.67 2277 |   +9.69  745 |  NC State
 445  Julianna LaMendola        =  +2.59      291  |   +1.79  391 |   +0.80  822 |  +12.76  597 |  Miami (OH)
 446  Chrysta Narcisse          =  +2.59      316  |   +0.01 1546 |   +2.57   90 |  +13.13  587 |  Southern Miss.
 447  Sitaya Fagan              =  +2.58      186  |   +1.64  445 |   +0.94  720 |  +29.94  136 |  Southern California
 448  Kalysta Martin            =  +2.58      194  |   +1.18  664 |   +1.40  446 |   +6.47  970 |  North Texas
 449  Olivia Jones              =  +2.58      315  |   +1.63  453 |   +0.95  708 |  +25.04  227 |  Vanderbilt
 450  Hailey Adams              =  +2.58      361  |   -0.00 1559 |   +2.58   89 |  +15.52  505 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Ines Goryanova            =  +2.57      169  |   +1.97  344 |   +0.60  981 |  +34.74   72 |  Baylor
 452  Amber Tretter             =  +2.57      262  |   +1.20  658 |   +1.37  460 |  +14.19  550 |  Miami (OH)
 453  Maya Anderson             =  +2.57      117  |   +0.41 1193 |   +2.15  173 |  +32.54   98 |  Ole Miss
 454  Jaylah Lampley            =  +2.56      371  |   +1.42  546 |   +1.15  578 |  +19.64  377 |  Rutgers
 455  Emma Troxell              =  +2.56      174  |   +1.68  430 |   +0.88  755 |  +19.77  373 |  Abilene Christian
 456  Charnelle Hoof            =  +2.55      232  |   +0.45 1160 |   +2.10  190 |   +4.79 1096 |  Nicholls
 457  Zawadi Ogot               =  +2.55      224  |   +0.91  827 |   +1.64  336 |  +17.96  434 |  Fresno St.
 458  Heather Baymon            =  +2.55      280  |   +1.99  340 |   +0.56 1018 |   +2.83 1265 |  Northern Colo.
 459  Mataya Gayle              =  +2.54      308  |   +2.58  191 |   -0.03 1634 |   +9.00  790 |  Penn
 460  Kristina Ouimette         =  +2.54      260  |   +2.17  285 |   +0.38 1206 |   +6.14  995 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Louann Battiston          =  +2.54      377  |   +0.14 1430 |   +2.40  116 |  +15.28  511 |  Rice
 462  Kimora Fields             =  +2.54      210  |   +1.94  354 |   +0.60  984 |  +22.99  282 |  Clemson
 463  Emilee Skinner            =  +2.53      164  |   +1.21  650 |   +1.32  482 |  +17.25  455 |  Duke
 464  Tayla Thomas              =  +2.53      219  |   +2.01  330 |   +0.51 1067 |  +24.88  229 |  Minnesota
 465  Ja'Quoia Jones-Brown      =  +2.52      228  |   +1.73  412 |   +0.79  825 |  +15.86  495 |  James Madison
 466  Natassja Kolff            =  +2.52       89  |   +0.69  986 |   +1.83  280 |  +37.17   54 |  Rutgers
 467  Tiffany Barbosa           =  +2.51      152  |   +2.34  238 |   +0.17 1417 |  +14.19  549 |  Portland
 468  McKenzie Mathurin         =  +2.51      383  |   +3.49   75 |   -0.98 2548 |  +10.77  685 |  Missouri
 469  Ksenija Scepanovic        =  +2.51      330  |   +0.52 1118 |   +1.99  224 |   +4.46 1126 |  Seton Hall
 470  Lourdes Da Silva Costa    =  +2.50      371  |   +0.91  825 |   +1.59  359 |   +9.01  789 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Ines Garcia Monje         =  +2.50      171  |   +1.17  670 |   +1.33  477 |  +12.43  610 |  Davidson
 472  LA Sneed                  =  +2.49      216  |   +2.30  250 |   +0.19 1396 |  +26.12  201 |  Oklahoma St.
 473  Martina Anyango           =  +2.49      229  |   +1.53  502 |   +0.96  703 |  +15.57  502 |  Texas Tech
 474  Mafalda Monteiro          =  +2.48      222  |   +0.70  970 |   +1.78  289 |   +7.47  891 |  Bowling Green
 475  Maggie Warpus             =  +2.48      201  |   +0.66 1008 |   +1.82  281 |   +8.77  805 |  Oregon St.
 476  Amiya Joyner              =  +2.47      191  |   +1.91  366 |   +0.57 1012 |  +28.65  154 |  Louisville
 477  Kayla Nelms               =  +2.47      176  |   +2.52  208 |   -0.04 1642 |  +31.17  114 |  Baylor
 478  Queen Ikhiuwu             =  +2.47      192  |   +0.55 1094 |   +1.92  244 |  +15.92  493 |  Rhode Island
 479  Dee Alexander             =  +2.46      247  |   +2.27  257 |   +0.19 1389 |  +12.22  618 |  Cincinnati
 480  Jadyn Donovan             =  +2.46       95  |   +0.60 1042 |   +1.86  265 |  +25.52  210 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Lauren Whittaker          =  +2.46      319  |   +1.25  635 |   +1.20  547 |   +6.76  951 |  Gonzaga
 482  Aaliyah Roberson          =  +2.46      329  |   +2.90  129 |   -0.45 2073 |  +26.99  184 |  Alabama
 483  Mariam Traore             =  +2.46      155  |   +2.24  263 |   +0.22 1367 |  +24.79  234 |  BYU
 484  Marie Outlay              =  +2.45      318  |   +0.74  946 |   +1.71  307 |   +4.67 1106 |  Detroit Mercy
 485  Cyanne Coe                =  +2.45      232  |   +0.37 1239 |   +2.08  194 |  +10.88  678 |  Fairfield
 486  Taylor Henderson          =  +2.45      362  |   +2.36  234 |   +0.09 1513 |  +10.72  689 |  Purdue
 487  Delanie Hill              =  +2.45      335  |   +2.01  331 |   +0.43 1144 |  +11.21  658 |  Rhode Island
 488  Sa'Mya Wyatt              =  +2.45      307  |   +1.89  370 |   +0.56 1019 |  +17.89  436 |  St. John's (NY)
 489  Mariah Clayton            =  +2.44      280  |   +1.54  492 |   +0.90  746 |  +14.48  540 |  Southern Miss.
 490  Grace Kingery             =  +2.44      364  |   +1.07  722 |   +1.37  462 |   -1.93 1625 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Leah Brooks               =  +2.44      179  |   +0.85  867 |   +1.59  356 |  +33.53   88 |  Alabama
 492  Alancia Ramsey            =  +2.44      290  |   +1.42  543 |   +1.01  660 |  +22.20  302 |  Pittsburgh
 493  Kylee Fox                 =  +2.43      283  |   +2.75  150 |   -0.32 1941 |  +10.33  711 |  Santa Clara
 494  Lilly Williams            =  +2.43      119  |   +1.35  579 |   +1.08  621 |  +32.37  100 |  Michigan St.
 495  Moriah Murray             =  +2.43      316  |   +2.03  321 |   +0.40 1186 |   +9.13  783 |  Florida
 496  Kambree Taylor            =  +2.42      261  |   +0.94  799 |   +1.48  408 |  +19.94  370 |  BYU
 497  Kelsey Joens              =  +2.42      341  |   +1.32  594 |   +1.10  605 |   +1.63 1353 |  Villanova
 498  Saniyah King              =  +2.42      307  |   +0.21 1367 |   +2.20  167 |   +3.28 1225 |  Seton Hall
 499  Martina Borrellas         =  +2.41      278  |   +1.88  371 |   +0.53 1061 |  +12.14  620 |  Rhode Island
 500  Lily Carmody              =  +2.40      388  |   +1.64  448 |   +0.76  853 |   +6.71  954 |  Northwestern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Zoey Ward                 =  +2.39      456  |   +2.30  249 |   +0.09 1498 |   +6.05 1001 |  DePaul
 502  Emily McDonald            =  +2.39      192  |   +2.06  317 |   +0.34 1240 |  +33.84   86 |  Kentucky
 503  Alicia Courthiau          =  +2.39      288  |   +2.09  306 |   +0.31 1272 |  +14.85  526 |  Wisconsin
 504  Ky'She Lunan              =  +2.39      321  |   +0.86  861 |   +1.53  379 |  +11.80  632 |  NC State
 505  Tiara Thompson            =  +2.39      191  |   +0.38 1229 |   +2.01  220 |  +15.46  507 |  UNCW
 506  Caya Smith                =  +2.39      276  |   +1.83  385 |   +0.55 1028 |  +23.86  261 |  Oklahoma
 507  Jordan Hunter             =  +2.38      324  |   +1.06  729 |   +1.32  479 |   +6.99  926 |  Memphis
 508  Gabby Grantham-Medley     =  +2.38      276  |   +2.30  252 |   +0.09 1518 |  +11.16  662 |  Duquesne
 509  Lucía Martínez López      =  +2.37      196  |   +1.03  744 |   +1.34  472 |  +15.20  515 |  Miami (OH)
 510  Olivia Anderson           =  +2.37      159  |   +0.77  924 |   +1.60  352 |  +15.87  494 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Kendall Bennett           =  +2.36      401  |   +1.66  438 |   +0.70  898 |   +1.83 1334 |  Binghamton
 512  Johanna Potter            =  +2.36      191  |   +0.04 1521 |   +2.32  132 |  +10.84  681 |  Stony Brook
 513  Mary Ashley Stevenson     =  +2.36      354  |   +0.93  811 |   +1.43  433 |   +7.25  910 |  Columbia
 514  Jasmine Bascoe            =  +2.36      432  |   +1.94  352 |   +0.42 1168 |   +1.21 1383 |  Villanova
 515  Maia Jones                =  +2.35      280  |   +3.39   86 |   -1.04 2602 |   +9.91  736 |  Santa Clara
 516  Amayah Garcia             =  +2.35      202  |   +1.61  459 |   +0.73  874 |  +24.07  252 |  Washington
 517  Lauren Olsen              =  +2.34      320  |   +2.60  182 |   -0.26 1864 |   +7.60  882 |  California Baptist
 518  Mary-Anna Asare           =  +2.34      383  |   +2.00  334 |   +0.34 1241 |   +8.70  809 |  Virginia
 519  Jess Ross                 =  +2.34      246  |   +1.59  470 |   +0.75  860 |   +4.97 1080 |  Massachusetts
 520  Ella Bobe                 =  +2.33      161  |   +1.87  377 |   +0.47 1112 |   -0.04 1489 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Meadow Roland             =  +2.33      248  |   +1.12  696 |   +1.21  538 |   +2.54 1280 |  UNLV
 522  Knisha Godfrey            =  +2.33      191  |   +1.10  709 |   +1.23  526 |  +29.22  145 |  Ole Miss
 523  Bella Flemings            =  +2.33      217  |   +1.17  673 |   +1.16  566 |  +13.43  572 |  Duke
 524  Addy Brown                =  +2.33      255  |   +1.32  593 |   +1.00  671 |  +18.08  429 |  UCLA
 525  Logyn Greer               =  +2.32      288  |   +1.03  747 |   +1.30  496 |  +15.28  513 |  Colorado
 526  Tutu Clayton              =  +2.32      355  |   +1.50  509 |   +0.82  792 |  +10.33  712 |  UIC
 527  Danielle Osho             =  +2.31      263  |   +1.12  697 |   +1.20  550 |  +12.34  613 |  Auburn
 528  MacKenzie Givens          =  +2.31      300  |   +1.86  378 |   +0.45 1130 |   +8.12  847 |  Marquette
 529  Deb Okechukwu             =  +2.31       95  |   +1.57  482 |   +0.74  868 |  +19.95  369 |  Stony Brook
 530  Gabby Spink               =  +2.30      235  |   +0.78  918 |   +1.52  387 |   +8.96  794 |  Saint Louis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Allison Heathcock         =  +2.30      309  |   +0.84  876 |   +1.46  419 |   +2.39 1286 |  Creighton
 532  Alexa Kinas               =  +2.30      355  |   +0.30 1284 |   +1.99  223 |  +17.79  438 |  Tulsa
 533  Riley Weiss               =  +2.29      438  |   +2.45  217 |   -0.16 1736 |   +6.16  994 |  Columbia
 534  S'Mya Nichols             =  +2.29      377  |   +1.39  555 |   +0.90  745 |  +10.23  717 |  Kansas
 535  Alexia Bujold             =  +2.29      371  |   +1.09  713 |   +1.19  554 |   +1.73 1346 |  UAlbany
 536  Madalena Amaro            =  +2.28      323  |   +0.40 1206 |   +1.88  257 |  +10.16  723 |  Monmouth
 537  Brooke Coffey             =  +2.28      131  |   +0.39 1221 |   +1.90  251 |  +38.57   46 |  Alabama
 538  Katie Vasecka             =  +2.28      276  |   +1.99  339 |   +0.29 1287 |   +1.32 1373 |  South Dakota St.
 539  Sara Caetano              =  +2.28      269  |   +1.65  441 |   +0.63  958 |   +4.26 1146 |  Bowling Green
 540  Carter McCray             =  +2.28      127  |   +1.57  484 |   +0.71  890 |  +30.95  116 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Lauryn Madsen             =  +2.28      255  |   +1.03  746 |   +1.25  517 |   +8.18  840 |  UC Irvine
 542  Brooke Walker             =  +2.27      150  |   +1.46  523 |   +0.81  806 |  +21.82  307 |  Colorado
 543  Milena Lund               =  +2.27      192  |   +1.69  423 |   +0.57 1007 |  +10.06  728 |  UMass Lowell
 544  Hannah Wickstrom          =  +2.25      403  |   +2.07  311 |   +0.18 1409 |  +10.25  715 |  Purdue
 545  Lilah Moore               =  +2.25      182  |   +0.28 1300 |   +1.97  230 |   +3.76 1188 |  Northern Colo.
 546  Ja'Kyah Smith             =  +2.24      269  |   +0.49 1141 |   +1.74  297 |  +21.31  326 |  Tulane
 547  Peyton Gerdes             =  +2.24      364  |   +1.08  716 |   +1.16  573 |   +9.52  758 |  High Point
 548  Crystal Henderson         =  +2.23      397  |   +1.14  688 |   +1.09  611 |  +20.47  352 |  Texas St.
 549  Alexis Bordas             =  +2.23      121  |   +0.82  887 |   +1.40  444 |  +29.22  146 |  West Virginia
 550  Ana Pinheiro              =  +2.21      256  |   +0.89  837 |   +1.32  483 |  +15.83  497 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Tatum West                =  +2.21      259  |   +1.10  711 |   +1.11  598 |   +1.87 1329 |  Northern Colo.
 552  Lily Zeinstra             =  +2.21      387  |   +1.66  439 |   +0.55 1037 |   -0.16 1494 |  FGCU
 553  Brittani Wells            =  +2.21      367  |   +1.08  719 |   +1.13  585 |  +16.16  488 |  Louisiana Tech
 554  Taylee Chirrick           =  +2.20      236  |   +0.77  925 |   +1.43  431 |   +6.43  972 |  Montana St.
 555  Ella Uriarte              =  +2.19      311  |   +1.15  684 |   +1.05  636 |  +13.96  556 |  Idaho
 556  Kennedy Austin            =  +2.19      255  |   +1.47  517 |   +0.72  881 |  +11.68  637 |  UMBC
 557  Divine Dibula             =  +2.19      252  |   +1.48  515 |   +0.71  889 |   +9.73  743 |  Monmouth
 558  Brooke Zartman            =  +2.19      160  |   -0.13 1662 |   +2.31  136 |  +20.41  354 |  Miami (OH)
 559  Allie Turner              =  +2.18      387  |   +0.78  915 |   +1.40  445 |   +5.29 1052 |  Gonzaga
 560  Ella Weaver               =  +2.18      311  |   +0.68  990 |   +1.50  398 |   +5.12 1062 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Gracie Grzesk             =  +2.18      183  |   +2.77  145 |   -0.59 2211 |   +8.94  798 |  Green Bay
 562  Aina Cargol               =  +2.18      370  |   +0.68  992 |   +1.50  405 |   +9.53  757 |  San Francisco
 563  Cristina Parrella         =  +2.17      140  |   +0.60 1041 |   +1.57  366 |  +13.66  565 |  Princeton
 564  Jacy Weisbrod             =  +2.16      147  |   +0.94  801 |   +1.22  531 |  +25.17  223 |  Butler
 565  Sharni Reisinger          =  +2.16      248  |   +0.54 1098 |   +1.62  346 |   +9.30  772 |  Davidson
 566  Shayla Smith              =  +2.16      335  |   +1.19  660 |   +0.97  693 |   +6.06  999 |  Temple
 567  Mady Cartwright           =  +2.16      295  |   +0.78  917 |   +1.38  458 |  +18.09  428 |  Tulsa
 568  Thalia Shepard            =  +2.15      230  |   +0.02 1539 |   +2.13  181 |   +1.96 1321 |  Towson
 569  Divine Bourrage           =  +2.15      106  |   +1.16  678 |   +0.99  677 |  +38.72   44 |  Illinois
 570  Kaleo Anderson            =  +2.15      220  |   +0.63 1022 |   +1.52  385 |  +22.71  291 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Trystan James             =  +2.15      285  |   +2.55  198 |   -0.40 2017 |   +2.35 1288 |  UNLV
 572  Nylah Wilson              =  +2.14      194  |   +0.52 1116 |   +1.63  340 |  +18.07  430 |  West Virginia
 573  Raina Tomasicka           =  +2.14      269  |   +0.57 1073 |   +1.57  364 |  +11.60  639 |  New Mexico St.
 574  Alisha Peavy              =  +2.14      260  |   +0.82  886 |   +1.32  485 |  +18.35  418 |  Tulsa
 575  Shailyn Pinkney           =  +2.14      124  |   +0.39 1220 |   +1.75  294 |  +10.10  725 |  Seton Hall
 576  Maya Braxton-Young        =  +2.14      298  |   +0.84  875 |   +1.30  498 |   +9.35  765 |  New Hampshire
 577  Tyreona Sibley            =  +2.13      204  |   +1.26  632 |   +0.87  758 |  +19.45  382 |  Georgia
 578  Halli Poock               =  +2.13      383  |   +3.48   77 |   -1.35 2776 |  +10.83  682 |  Murray St.
 579  Kamora Pruitt             =  +2.13      220  |   +0.46 1158 |   +1.66  329 |  +10.23  718 |  NC State
 580  Zania Socka-Nguemen       =  +2.13      267  |   +1.06  731 |   +1.07  627 |  +20.95  339 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Jianna Morris             =  +2.12      385  |   +2.59  187 |   -0.47 2094 |  +12.15  619 |  Arkansas
 582  Clarence Djuela           =  +2.12      102  |   +0.60 1048 |   +1.53  383 |  +22.63  293 |  Georgetown
 583  Aniah Smith               =  +2.12      179  |   +2.54  199 |   -0.42 2047 |   +2.21 1300 |  Jacksonville
 584  Saniya Burks              =  +2.12      359  |   +1.35  580 |   +0.77  846 |  +20.39  355 |  Texas St.
 585  Tahys Da Silva            =  +2.12      275  |   +0.51 1124 |   +1.61  350 |  +13.34  578 |  Texas Tech
 586  Dani Carnegie             =  +2.11      313  |   +1.46  521 |   +0.65  945 |  +19.00  399 |  Iowa
 587  Kailyn Fields             =  +2.11      269  |   +1.08  720 |   +1.03  648 |   +1.93 1323 |  Radford
 588  Delaney Gibb              =  +2.11      298  |   +1.58  476 |   +0.53 1057 |  +18.56  414 |  BYU
 589  Leia Edwards              =  +2.11      207  |   +1.60  462 |   +0.51 1072 |   +1.07 1394 |  Lehigh
 590  Abigail Wright            =  +2.10      350  |   +1.11  702 |   +0.98  685 |   +5.08 1069 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Addison Carr              =  +2.09      129  |   +0.82  891 |   +1.28  505 |  +26.82  187 |  Texas St.
 592  Adja Kane                 =  +2.09      327  |   +1.58  475 |   +0.51 1068 |   +9.26  776 |  SMU
 593  Nyadieng Yiech            =  +2.08      340  |   +1.37  571 |   +0.71  887 |   +6.73  953 |  Grand Canyon
 594  Arianna Roberson          =  +2.08      186  |   +0.91  824 |   +1.17  562 |  +12.93  592 |  Duke
 595  Alyssa Ervin              =  +2.08      364  |   +1.57  483 |   +0.52 1066 |  +11.50  646 |  Furman
 596  Libby Hutton              =  +2.08      301  |   +2.49  209 |   -0.41 2036 |   +4.25 1148 |  Boise St.
 597  Joy Egbuna                =  +2.08      100  |   +1.46  524 |   +0.62  966 |  +29.13  147 |  Florida St.
 598  Leah Philpotts            =  +2.07      198  |   -0.81 2315 |   +2.88   55 |  +10.66  693 |  Stony Brook
 599  Dymonique Maxie           =  +2.06      216  |   +1.50  510 |   +0.56 1015 |   +9.13  784 |  UC San Diego
 600  Taylor Young              =  +2.06      326  |   +1.93  356 |   +0.13 1461 |   +4.20 1151 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Maddy Skorupski           =  +2.06      360  |   +2.10  303 |   -0.04 1638 |   +3.98 1169 |  Green Bay
 602  Nyla Brooks               =  +2.06      397  |   +2.00  333 |   +0.05 1552 |   +9.58  750 |  North Carolina
 603  Ashley Knox               =  +2.05       89  |   +1.64  451 |   +0.42 1166 |  +21.25  328 |  Auburn
 604  Jaecy Eggers              =  +2.05      301  |   +2.21  273 |   -0.16 1742 |   +5.71 1025 |  Eastern Wash.
 605  Aubrey Beckham            =  +2.05      263  |   -0.07 1625 |   +2.12  186 |  +18.02  433 |  Georgia
 606  Katie Reed                =  +2.04      168  |   +1.60  464 |   +0.45 1131 |  +18.54  415 |  Murray St.
 607  Keira Lindemans           =  +2.04      130  |   +1.76  403 |   +0.28 1304 |   +7.99  854 |  Oregon St.
 608  Koko Akridge              =  +2.04      357  |   -0.04 1595 |   +2.08  197 |   +7.61  880 |  Sacramento St.
 609  Blanca Thomas             =  +2.03      169  |   +0.40 1204 |   +1.63  341 |  +13.74  564 |  North Carolina
 610  Edessa Noyan              =  +2.03      138  |   +2.22  271 |   -0.19 1776 |  +31.51  108 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Jamisyn Stinson           =  +2.03      226  |   +2.25  261 |   -0.22 1810 |   +2.49 1282 |  North Florida
 612  Heidi Williams            =  +2.03      286  |   +0.92  818 |   +1.11  601 |  +10.39  708 |  UMBC
 613  Doneelah Washington       =  +2.02      262  |   +0.92  819 |   +1.10  604 |  +23.93  259 |  Ole Miss
 614  Molly Lavin               =  +2.02      235  |   +0.87  850 |   +1.15  577 |   +6.92  936 |  Drexel
 615  GiGi Battle               =  +2.00      179  |   +1.54  493 |   +0.46 1121 |  +23.78  262 |  Indiana
 616  Somto Okafor              =  +2.00       94  |   +0.83  882 |   +1.17  561 |  +24.45  248 |  UCLA
 617  Kaety L'Amoreaux          =  +2.00      410  |   +2.06  316 |   -0.06 1651 |   +7.04  920 |  Fairfield
 618  Yu Han Lin                =  +2.00      321  |   +1.22  647 |   +0.78  832 |   +5.04 1075 |  Marquette
 619  Júlia Garcia Roig         =  +1.99      313  |   +0.37 1231 |   +1.62  345 |   +4.98 1079 |  Drexel
 620  Journee Hampton           =  +1.99      264  |   +0.96  786 |   +1.03  645 |   +4.45 1127 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Lilyana Fontcha           =  +1.99      189  |   +0.28 1296 |   +1.71  308 |  +12.41  611 |  New Mexico St.
 622  Jaida Civil               =  +1.99      287  |   +1.06  727 |   +0.93  723 |  +22.52  296 |  Ole Miss
 623  Dally Moreno              =  +1.98      141  |   +1.44  529 |   +0.54 1045 |   +8.23  838 |  Howard
 624  Laniah Wills              =  +1.98      186  |   +2.55  197 |   -0.57 2182 |  +22.60  294 |  Butler
 625  Caitlyn Martin            =  +1.98      172  |   -0.13 1666 |   +2.11  187 |  +15.85  496 |  Fordham
 626  Kierra Merchant           =  +1.98      224  |   +0.60 1044 |   +1.38  455 |   +0.51 1442 |  UTSA
 627  Safi Kolliegbo            =  +1.97      253  |   +1.32  597 |   +0.65  940 |   +3.61 1198 |  Delaware
 628  Sa'Myah Smith             =  +1.96      249  |   +1.59  472 |   +0.38 1201 |  +20.77  345 |  Oklahoma
 629  Macie Mays                =  +1.96      282  |   +0.85  865 |   +1.11  600 |   +8.61  813 |  Missouri St.
 630  McKenna Johnson           =  +1.96      251  |   +1.62  456 |   +0.34 1234 |   +5.26 1053 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Olivia Tucker             =  +1.96       93  |   +1.17  668 |   +0.78  829 |  +27.64  172 |  St. John's (NY)
 632  Sarah Rambus              =  +1.95      301  |   +0.85  868 |   +1.11  603 |  +14.63  535 |  Syracuse
 633  Alyssa Latham             =  +1.94      236  |   +1.59  469 |   +0.35 1229 |  +20.91  342 |  Virginia Tech
 634  Sina Höllerl              =  +1.94      163  |   +1.03  750 |   +0.91  735 |  +26.77  188 |  Oklahoma
 635  Alyssa Jackson            =  +1.93      209  |   +1.10  707 |   +0.83  784 |   +9.08  786 |  San Diego St.
 636  Maddie Cox                =  +1.92       92  |   +0.47 1152 |   +1.46  420 |  +21.36  322 |  NC State
 637  Lala Woods                =  +1.91      171  |   +1.43  537 |   +0.48 1093 |   +6.99  925 |  Maine
 638  Asha Sra                  =  +1.91      182  |   +0.03 1531 |   +1.88  259 |  +21.26  327 |  Tulane
 639  Tyi Skinner               =  +1.91      277  |   +0.89  838 |   +1.02  656 |  +14.68  531 |  Syracuse
 640  Jaeden Pratt              =  +1.91      243  |   +0.86  859 |   +1.05  634 |  +14.62  537 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Laura Vilcinskas          =  +1.90      137  |   +1.53  500 |   +0.37 1210 |  +32.65   96 |  TCU
 642  Daniah Trammell           =  +1.90      212  |   +0.40 1211 |   +1.51  392 |  +15.45  508 |  Arkansas
 643  Makayla Presser-Palmer    =  +1.90      300  |   +0.51 1123 |   +1.39  448 |   +9.15  781 |  Arizona
 644  Lilly Taulelei            =  +1.90      182  |   +0.72  963 |   +1.18  558 |  +17.63  443 |  Rice
 645  Karina Bystry             =  +1.89      223  |   +0.91  829 |   +0.99  681 |  +21.32  324 |  Butler
 646  Magdalena Winter          =  +1.89      241  |   -0.28 1816 |   +2.17  171 |  +11.10  667 |  UIC
 647  Kaylinn Bethea            =  +1.89      198  |   +2.11  296 |   -0.23 1821 |   +0.43 1451 |  Saint Joseph's
 648  Lydia Chatira             =  +1.89      375  |   +1.50  511 |   +0.39 1188 |   +4.80 1095 |  Harvard
 649  Tateyoina Harris          =  +1.89      261  |   +0.74  953 |   +1.15  575 |   +4.67 1107 |  Coastal Carolina
 650  Lauryn Swann              =  +1.88      153  |   +0.14 1438 |   +1.75  295 |  +27.40  176 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Kaniya Boyd               =  +1.88      339  |   +0.73  958 |   +1.15  574 |   +7.73  870 |  Texas A&M
 652  Clare Valentine           =  +1.88      245  |   +0.33 1263 |   +1.55  373 |   +7.29  906 |  Idaho St.
 653  Sintija Aukštikalnytė     =  +1.88      196  |   +1.78  397 |   +0.10 1496 |  +15.51  506 |  Virginia
 654  Asani Ceaser              =  +1.88      205  |   +1.35  583 |   +0.53 1052 |   +6.08  998 |  Harvard
 655  Elisa Mevius              =  +1.88      344  |   +1.43  540 |   +0.45 1128 |   +3.82 1183 |  Green Bay
 656  Manuella Alves            =  +1.88      129  |   +0.93  810 |   +0.95  715 |  +35.06   68 |  Illinois
 657  Michelle Ugwah            =  +1.87      177  |   +0.28 1303 |   +1.59  354 |   +8.37  826 |  Eastern Ky.
 658  Riley Grohman             =  +1.86      192  |   +1.14  689 |   +0.73  876 |  +15.16  516 |  Abilene Christian
 659  Grace McDonough           =  +1.86      278  |   +1.59  466 |   +0.27 1312 |  +12.12  621 |  James Madison
 660  Taylor Wilson             =  +1.86      291  |   +0.54 1100 |   +1.32  486 |   +4.90 1084 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Natalia Chavez            =  +1.85      139  |   +2.03  323 |   -0.17 1753 |  +17.53  448 |  Abilene Christian
 662  Camryn Runner             =  +1.85      356  |   +1.56  487 |   +0.29 1288 |  +13.31  580 |  Colorado St.
 663  Key Roseby                =  +1.85      390  |   +2.07  312 |   -0.23 1822 |  +11.81  631 |  UCF
 664  Ashlyn Rean               =  +1.85      266  |   +0.78  920 |   +1.07  630 |  +15.33  510 |  Fresno St.
 665  Brianna McDermott         =  +1.84      218  |   +1.21  653 |   +0.64  951 |   +1.92 1325 |  Holy Cross
 666  Kinley Asp                =  +1.84      373  |   +1.77  400 |   +0.07 1540 |   +4.84 1089 |  Marquette
 667  McKenna Murphy            =  +1.84      332  |   +1.38  559 |   +0.46 1123 |  +13.86  559 |  Colorado St.
 668  Jasleen Green             =  +1.83      307  |   +2.82  141 |   -0.99 2554 |   +8.96  795 |  Arizona
 669  Caitlyn Kramer            =  +1.83      285  |   +0.97  781 |   +0.85  771 |   +1.80 1339 |  Brown
 670  Allison Kaminski          =  +1.82       96  |   +1.56  485 |   +0.26 1325 |   -2.01 1632 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Morgan Stewart            =  +1.82      279  |   +1.67  435 |   +0.15 1438 |  +17.19  456 |  Florida St.
 672  Ella Riggs                =  +1.81      162  |   +0.93  806 |   +0.88  757 |   -4.88 1872 |  Oakland
 673  Jalynn Bristow            =  +1.80      366  |   +0.13 1443 |   +1.68  320 |  +10.50  702 |  Texas Tech
 674  Breona Hurd               =  +1.80      341  |   +1.69  425 |   +0.11 1482 |   +8.93  799 |  Virginia
 675  Alana Reddy               =  +1.80      218  |   +0.06 1500 |   +1.73  303 |   -0.37 1506 |  Lehigh
 676  Brooklynn Haywood         =  +1.79      293  |   +1.25  634 |   +0.54 1044 |  +12.44  609 |  Oregon
 677  Raegan McCowan            =  +1.79      418  |   +2.33  241 |   -0.54 2164 |   +9.55  753 |  Houston
 678  Eva Ruse                  =  +1.79      331  |   +1.88  373 |   -0.08 1671 |   +4.70 1104 |  San Diego
 679  Kate Novik                =  +1.79      278  |   +0.40 1209 |   +1.39  450 |  +13.87  558 |  South Fla.
 680  Trynce Taylor             =  +1.79      206  |   -0.47 2017 |   +2.26  153 |  +14.42  544 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Lauren Jacobs             =  +1.78      173  |   +0.70  971 |   +1.08  618 |  +25.47  211 |  Ole Miss
 682  LaNae' Corbett            =  +1.78      243  |   -0.40 1947 |   +2.18  169 |   +8.13  844 |  Elon
 683  Averie Lower              =  +1.78      178  |   +0.95  794 |   +0.82  789 |  +23.38  274 |  Arizona St.
 684  Ella Johnson              =  +1.78      160  |   -0.26 1793 |   +2.04  207 |   +6.63  957 |  Montana St.
 685  Tabitha Betson            =  +1.78      194  |   +0.89  836 |   +0.88  753 |  +27.73  169 |  Michigan St.
 686  Mya Pauldo                =  +1.77      257  |   -0.35 1890 |   +2.13  182 |  +18.86  406 |  Rutgers
 687  Kyla Abraham              =  +1.77      127  |   +0.57 1069 |   +1.20  546 |  +29.54  141 |  Baylor
 688  Ivana Krajina             =  +1.77      105  |   +0.27 1307 |   +1.50  403 |  +21.07  337 |  LMU (CA)
 689  Kathy Kersaint            =  +1.77      300  |   +0.52 1112 |   +1.25  518 |   +7.87  863 |  Monmouth
 690  Louis Volker              =  +1.76      386  |   +1.98  341 |   -0.22 1813 |   +7.56  884 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Chelby Jordan             =  +1.76      330  |   +1.75  406 |   +0.01 1597 |   -3.86 1788 |  Belmont
 692  Alyssa Sand               =  +1.76      278  |   +0.51 1119 |   +1.25  515 |   +4.71 1102 |  St. Thomas (MN)
 693  Blair Baugus              =  +1.76      386  |   +0.11 1459 |   +1.65  332 |   +3.72 1191 |  Middle Tenn.
 694  Ayanna Patterson          =  +1.76       94  |   +1.28  622 |   +0.48 1096 |  +38.71   45 |  Kentucky
 695  Xamiya Walton             =  +1.76      231  |   +1.43  539 |   +0.33 1257 |   +6.38  978 |  Northwestern
 696  Dani Ceseretti            =  +1.75      372  |   +2.03  320 |   -0.28 1901 |   +1.18 1388 |  Villanova
 697  Kyra Bruyndoncx           =  +1.75      285  |   +0.88  847 |   +0.87  759 |   +4.30 1141 |  Davidson
 698  Whitley Rogers            =  +1.75      261  |   +1.91  365 |   -0.16 1737 |  +12.09  623 |  Arkansas
 699  Avery Wagner              =  +1.75      284  |   +0.51 1122 |   +1.24  522 |   +3.99 1168 |  Purdue Fort Wayne
 700  Desrae Kyles              =  +1.75      186  |   +0.37 1235 |   +1.38  454 |  +21.94  305 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Baylee Lowder             =  +1.75      179  |   +1.08  717 |   +0.67  932 |   +4.22 1149 |  Coastal Carolina
 702  Jillian Huerter           =  +1.74      278  |   +1.37  569 |   +0.37 1208 |   +7.37  900 |  Fairfield
 703  Ann Zachariah             =  +1.74      256  |   +1.24  641 |   +0.49 1086 |  +11.19  661 |  VCU
 704  Evelina Otto              =  +1.74      186  |   +1.39  554 |   +0.34 1233 |  +16.19  487 |  Utah
 705  Izzie Harms               =  +1.73      122  |   +0.05 1510 |   +1.68  319 |  +11.03  671 |  Boise St.
 706  Amber Bullard             =  +1.72      257  |   +0.54 1102 |   +1.18  560 |   +9.65  747 |  Cincinnati
 707  Mallory Heyer             =  +1.72      357  |   +1.59  465 |   +0.13 1462 |  +13.33  579 |  Oregon
 708  Rhian Stokes              =  +1.72      127  |   -0.01 1574 |   +1.74  302 |   +2.27 1294 |  Saint Joseph's
 709  Mary Hollensteiner        =  +1.72      165  |   +0.60 1049 |   +1.12  588 |   +8.66  812 |  Harvard
 710  Niamya Holloway           =  +1.72      245  |   +0.04 1520 |   +1.68  321 |   +2.34 1289 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Alice Veilleux            =  +1.71      351  |   +1.43  541 |   +0.29 1295 |   +0.85 1409 |  Bradley
 712  Kayla King                =  +1.71      180  |   +0.82  889 |   +0.89  749 |  +14.63  534 |  Houston
 713  Inia Jones                =  +1.71      262  |   +2.06  314 |   -0.35 1971 |   +5.07 1070 |  Bradley
 714  Keslyn Secrist            =  +1.71      327  |   +2.02  327 |   -0.31 1930 |  +11.26  655 |  Murray St.
 715  Brooke Carlson            =  +1.71      165  |   +1.00  764 |   +0.70  896 |  +24.01  256 |  Washington
 716  Vanessa McManus           =  +1.71      190  |   +1.31  603 |   +0.40 1182 |  +10.68  692 |  Monmouth
 717  Gabby White               =  +1.70      251  |   +1.45  527 |   +0.25 1330 |  +12.84  595 |  North Carolina
 718  Hila Karsh                =  +1.70      178  |   +1.15  680 |   +0.54 1042 |   +8.21  839 |  Xavier
 719  Gift Ezekiel              =  +1.69      130  |   +1.33  591 |   +0.36 1221 |  +23.44  270 |  Iowa St.
 720  Candace Kpetikou          =  +1.69      333  |   +1.11  705 |   +0.58  995 |  +12.33  615 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Yohana Fami               =  +1.68      176  |   -0.57 2097 |   +2.25  155 |  +19.01  398 |  St. John's (NY)
 722  Harissoum Coulibaly       =  +1.68      232  |   +0.88  846 |   +0.80  816 |  +19.23  390 |  Tennessee
 723  Sinai Douglas             =  +1.68      229  |   +1.37  570 |   +0.31 1269 |   -1.63 1604 |  FGCU
 724  Destiny Thomas            =  +1.68      155  |   +2.24  262 |   -0.56 2179 |  +16.77  470 |  Murray St.
 725  Nadia Moore               =  +1.68      340  |   +1.36  577 |   +0.32 1263 |  +10.01  731 |  Duquesne
 726  Taliyah Parker            =  +1.68      165  |   +0.11 1457 |   +1.57  368 |  +10.20  720 |  Florida
 727  Brooklynn Renn            =  +1.68      248  |   +1.25  633 |   +0.42 1160 |  +11.15  664 |  Kansas
 728  Ja'Kahla Craft            =  +1.67      384  |   +0.95  791 |   +0.72  883 |   +1.22 1382 |  Seton Hall
 729  Karisma Flores            =  +1.67      192  |   +0.53 1109 |   +1.13  583 |  +10.42  706 |  UC Santa Barbara
 730  Gina Davorija             =  +1.66      341  |   +3.48   76 |   -1.82 2985 |   +6.82  945 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Daniele Paunksnyte        =  +1.66      389  |   +1.35  581 |   +0.31 1271 |   +6.93  933 |  Boston College
 732  Lani Smallwood            =  +1.66      121  |   +0.67 1000 |   +0.99  682 |  +24.02  255 |  Mississippi St.
 733  Alaina Williams           =  +1.65      197  |   +1.06  730 |   +0.60  986 |  +13.00  590 |  UMBC
 734  Skylar Jones              =  +1.65      209  |   +1.86  380 |   -0.21 1797 |  +24.48  246 |  Baylor
 735  Teigh Yeast               =  +1.65      366  |   +0.20 1377 |   +1.44  426 |   +1.52 1358 |  Robert Morris
 736  Daniela López             =  +1.65      292  |   -0.02 1582 |   +1.67  325 |   +5.76 1021 |  ETSU
 737  Taliyah Logwood           =  +1.65      193  |   +1.36  575 |   +0.28 1298 |   +7.62  879 |  Temple
 738  Rebecca Donnelly          =  +1.64      286  |   +1.94  353 |   -0.30 1916 |   +4.07 1161 |  UC Davis
 739  Alonya Waldon             =  +1.64      149  |   +2.22  270 |   -0.58 2195 |   +4.29 1142 |  North Florida
 740  Orlagh Gormley            =  +1.64      394  |   +1.58  474 |   +0.06 1547 |   -2.82 1695 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Juliann Woodard           =  +1.64      434  |   +0.68  989 |   +0.95  711 |   +7.51  887 |  High Point
 742  Jasmyn Cooper-Derba       =  +1.63      396  |   +2.30  251 |   -0.66 2269 |   +5.04 1076 |  Northwestern
 743  Hayleigh Breland          =  +1.63      366  |   +1.52  505 |   +0.11 1478 |  +10.88  679 |  Southern Miss.
 744  Jordana Codio             =  +1.63      206  |   +0.22 1364 |   +1.41  438 |  +17.41  450 |  Georgia
 745  Lilli Onnela              =  +1.63      250  |   +0.62 1029 |   +1.01  664 |   +2.17 1304 |  Davidson
 746  Zyanna Walker             =  +1.63      303  |   +0.22 1356 |   +1.41  442 |  +13.84  561 |  Colorado
 747  Khia Miller               =  +1.63      383  |   +1.55  488 |   +0.08 1531 |   +8.05  852 |  Georgetown
 748  Athena Tomlinson          =  +1.63      441  |   +0.58 1059 |   +1.05  635 |   +7.07  916 |  Boston College
 749  Layla Davis               =  +1.62       91  |   +1.06  728 |   +0.56 1017 |   -5.40 1913 |  Northern Ariz.
 750  Jayda McNabb              =  +1.62      340  |   +0.70  973 |   +0.92  728 |   +5.24 1056 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Ainaya Williams           =  +1.62      245  |   +0.15 1419 |   +1.47  416 |   +7.02  921 |  Memphis
 752  Michaela Fairwell         =  +1.61      133  |   +1.93  357 |   -0.32 1935 |  +14.42  545 |  UC San Diego
 753  Kam Herring               =  +1.61      124  |   +1.41  547 |   +0.21 1381 |  +14.29  547 |  Marquette
 754  Kamie Ellis               =  +1.61      171  |   +1.64  446 |   -0.03 1629 |   +5.82 1015 |  Ohio
 755  Grace Ndubueze            =  +1.61      120  |   -0.06 1616 |   +1.67  326 |  +23.42  272 |  Mississippi St.
 756  Ariel Little              =  +1.61      228  |   +0.23 1351 |   +1.38  457 |   +7.88  862 |  Stony Brook
 757  Lauren Johnson            =  +1.60      244  |   +0.10 1461 |   +1.50  401 |   +2.07 1315 |  Utah Valley
 758  Ava Uhrich                =  +1.60      331  |   +0.96  789 |   +0.64  949 |   +1.25 1378 |  Southern Utah
 759  De'Naya Rippey            =  +1.60      228  |   +2.00  335 |   -0.40 2021 |  +11.73  635 |  Duquesne
 760  Neleigh Gessert           =  +1.60      233  |   +0.80  909 |   +0.80  815 |   +3.03 1244 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Gianna Smith              =  +1.59      113  |   +1.25  636 |   +0.34 1236 |  +18.26  424 |  Colorado St.
 762  Nastja Claessens          =  +1.59      449  |   -0.03 1590 |   +1.62  343 |  +13.06  589 |  Kansas St.
 763  Jenessa Cotton            =  +1.59      142  |   -0.10 1647 |   +1.69  314 |  +11.51  644 |  Sacramento St.
 764  Eva Hamlil                =  +1.59      192  |   +0.75  941 |   +0.84  778 |  +11.22  657 |  New Mexico St.
 765  Rachel Wirts              =  +1.59      111  |   +0.47 1150 |   +1.12  593 |   +6.30  981 |  Villanova
 766  Natalya Hodge             =  +1.59      257  |   +0.36 1242 |   +1.23  529 |  +12.04  625 |  Missouri
 767  Meghan Schultz            =  +1.59      182  |   -0.09 1637 |   +1.67  324 |   +6.57  960 |  Green Bay
 768  Amaya Stewart             =  +1.58      256  |   +1.45  526 |   +0.14 1448 |   +9.47  761 |  Rhode Island
 769  Amandine Amorich          =  +1.58      201  |   -0.21 1748 |   +1.79  286 |   +3.66 1197 |  Loyola Maryland
 770  Natalie Picton            =  +1.58      358  |   -0.01 1569 |   +1.59  355 |   +6.95  931 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Kate Clarke               =  +1.58      448  |   +0.95  790 |   +0.63  961 |   +5.89 1012 |  DePaul
 772  La'Nya Foster             =  +1.58      291  |   +2.33  239 |   -0.75 2351 |   +8.37  827 |  Georgia Tech
 773  GiGi Gamble               =  +1.58      347  |   +1.49  512 |   +0.09 1506 |   +7.46  893 |  Monmouth
 774  Neenah George             =  +1.58      259  |   +1.54  494 |   +0.04 1566 |   -0.88 1544 |  Northern Colo.
 775  Emma Schoen               =  +1.58      150  |   +1.57  480 |   +0.01 1591 |  +17.59  445 |  Richmond
 776  Kylie Buckley             =  +1.58      196  |   +0.93  807 |   +0.65  944 |   +7.85  866 |  St. Bonaventure
 777  Oshauna Holland           =  +1.57      294  |   +2.55  196 |   -0.98 2545 |   +8.96  796 |  Wake Forest
 778  JaNyla Bush               =  +1.57      240  |   -0.33 1863 |   +1.90  253 |   +8.34  830 |  Missouri St.
 779  Mimi Thiero               =  +1.57       98  |   +0.73  957 |   +0.84  779 |  +30.27  131 |  Maryland
 780  Tootie Lockett            =  +1.56      261  |   +1.14  687 |   +0.42 1157 |  +17.35  453 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Paloma Garcia Rosado      =  +1.56      227  |   +0.08 1477 |   +1.48  407 |   +2.64 1278 |  Hofstra
 782  Latazia Williamson        =  +1.56      260  |   +0.60 1039 |   +0.96  706 |   +7.53  886 |  South Dakota
 783  Bella Toomey              =  +1.56      103  |   +0.17 1399 |   +1.39  449 |  +18.62  413 |  UNCW
 784  Amy Terrian               =  +1.55      231  |   -0.19 1732 |   +1.75  296 |  +22.43  298 |  Michigan St.
 785  Kennedy Henry             =  +1.55      420  |   +2.44  219 |   -0.89 2466 |   -0.37 1507 |  Villanova
 786  Marisa Frost              =  +1.55      281  |   +2.40  228 |   -0.85 2437 |   +0.20 1467 |  North Dakota St.
 787  Kaelyn Hamilton           =  +1.54      313  |   +1.74  410 |   -0.19 1774 |  +10.14  724 |  Houston
 788  Mikaia Litza              =  +1.54      470  |   +2.38  232 |   -0.83 2420 |   +5.24 1055 |  DePaul
 789  Bryn Martin               =  +1.54      131  |   +0.83  883 |   +0.71  888 |  +22.72  290 |  Ohio St.
 790  Julia Coleman             =  +1.54      327  |   +1.54  499 |   -0.00 1606 |   +9.68  746 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Savi Mi                   =  +1.54      178  |   +1.27  625 |   +0.27 1314 |  +11.67  638 |  San Francisco
 792  Kendall Carruthers        =  +1.53      247  |   +0.55 1088 |   +0.98  686 |   +3.21 1233 |  Toledo
 793  Awa Fane                  =  +1.53      133  |   +0.37 1238 |   +1.17  565 |  +10.88  677 |  Stony Brook
 794  Florence Dallow           =  +1.53      196  |   +0.58 1061 |   +0.95  709 |   +8.76  806 |  Portland
 795  Paulina Hernandez         =  +1.52      222  |   +0.96  788 |   +0.56 1016 |   -0.54 1519 |  Youngstown St.
 796  London Weaver             =  +1.52      185  |   +0.14 1425 |   +1.38  459 |  +11.98  626 |  Chattanooga
 797  Daejah Richmond           =  +1.52      337  |   +0.31 1281 |   +1.21  543 |   +7.49  889 |  Memphis
 798  Myanna Hatchette          =  +1.51      317  |   +0.44 1176 |   +1.08  619 |   +5.63 1031 |  Siena
 799  Jaliya Davis              =  +1.51      388  |   +1.64  450 |   -0.13 1714 |  +10.05  730 |  Kansas
 800  Ella Trinkaus             =  +1.51      175  |   +0.25 1332 |   +1.26  511 |   +7.13  913 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Addie Biel                =  +1.50      190  |   +1.10  710 |   +0.40 1177 |   +4.06 1163 |  App State
 802  Channah Gannon            =  +1.50      162  |   +0.12 1448 |   +1.38  453 |   -4.44 1833 |  Southern Ind.
 803  Emilija Dakic             =  +1.50      136  |   +0.72  960 |   +0.78  836 |  +21.31  325 |  Iowa St.
 804  Kennedy Umeh              =  +1.49      120  |   +0.46 1156 |   +1.03  644 |   +0.82 1411 |  Stanford
 805  Samirah Mamoudou          =  +1.49      198  |   +1.69  426 |   -0.20 1784 |   -1.42 1577 |  Jacksonville
 806  Lea Bartelme              =  +1.49      244  |   +0.57 1065 |   +0.92  729 |  +14.15  553 |  Maryland
 807  Chelsea Bishop            =  +1.49      188  |   +1.40  551 |   +0.09 1511 |   +3.89 1176 |  UT Arlington
 808  Maddy Potts               =  +1.49      174  |   +0.26 1316 |   +1.22  532 |   -1.80 1613 |  Saint Joseph's
 809  Erica Moon                =  +1.48      287  |   +0.61 1032 |   +0.87  760 |   +5.21 1058 |  Georgia Tech
 810  Cassidy Geddes            =  +1.48      225  |   -0.45 2002 |   +1.94  237 |   +6.46  971 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Brooke Bender             =  +1.48       97  |   +0.53 1105 |   +0.95  714 |  +10.80  684 |  Villanova
 812  Ja'naya Meyers            =  +1.48      176  |   +1.41  548 |   +0.08 1536 |  -12.68 2436 |  Morgan St.
 813  Natalia Martinez          =  +1.48      381  |   +0.67 1001 |   +0.81  804 |   +4.26 1147 |  San Diego St.
 814  Kloe Froebe               =  +1.47      358  |   +1.61  461 |   -0.13 1718 |  +13.36  576 |  Colorado St.
 815  Serenity Lancaster        =  +1.46       93  |   +1.45  528 |   +0.02 1583 |  +20.30  358 |  St. John's (NY)
 816  Nicole Ogun               =  +1.46      322  |   +0.75  935 |   +0.71  892 |   -7.47 2068 |  Utah St.
 817  Tatum Woodson             =  +1.46      204  |   +0.18 1394 |   +1.28  503 |   -2.24 1648 |  Belmont
 818  Jade Jones                =  +1.46      290  |   -0.58 2113 |   +2.04  208 |   +9.08  785 |  Cincinnati
 819  Natalie Wetzel            =  +1.46      193  |   +1.37  567 |   +0.08 1526 |  +18.74  410 |  Miami (FL)
 820  Savanna Creal             =  +1.45      235  |   +1.11  699 |   +0.34 1239 |   +4.61 1112 |  Vermont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  TeSani Green              =  +1.45      100  |   +0.41 1203 |   +1.05  637 |   +6.18  991 |  Lamar University
 822  Janessa Kelley            =  +1.45      153  |   +0.23 1352 |   +1.22  535 |   -9.50 2231 |  Alabama A&M
 823  Haven Ford                =  +1.45      336  |   +2.30  246 |   -0.86 2449 |   +9.99  732 |  Murray St.
 824  Grace Slaughter           =  +1.44      429  |   +2.68  164 |   -1.24 2725 |   +8.43  824 |  Missouri
 825  Camryn Tade               =  +1.43      337  |   +1.13  691 |   +0.30 1277 |   +3.94 1174 |  Army West Point
 826  Maya Aguilar              =  +1.43      182  |   +0.76  931 |   +0.66  933 |   -1.65 1608 |  Mercyhurst
 827  Esmeralda Enriquez        =  +1.43      382  |   +1.24  640 |   +0.18 1399 |  +11.09  669 |  Houston
 828  Kayla Cooper              =  +1.42      378  |   +1.33  590 |   +0.09 1502 |   +7.97  857 |  Southern Ill.
 829  Aniya Hooker              =  +1.42      294  |   +1.98  343 |   -0.55 2175 |   +7.90  860 |  Santa Clara
 830  KLEIGHONNA.GRABLE         =  +1.42       98  |   -0.43 1973 |   +1.85  270 |   -2.84 1697 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Ashlinn James             =  +1.41      153  |   +0.84  880 |   +0.57 1005 |  +22.68  292 |  Indiana
 832  Kira Reynolds             =  +1.41      180  |   +0.09 1471 |   +1.32  480 |  +16.83  466 |  Colorado
 833  Noa Morro                 =  +1.41      172  |   -0.46 2013 |   +1.87  263 |  +34.65   74 |  LSU
 834  Emma Briggs               =  +1.41      336  |   +0.29 1292 |   +1.12  591 |  +11.76  634 |  Furman
 835  Reganne Reardon           =  +1.40      234  |   +1.22  646 |   +0.18 1406 |   +4.17 1154 |  Army West Point
 836  Saroiya Ajomale           =  +1.40      307  |   +1.47  519 |   -0.07 1659 |   +3.88 1177 |  Indiana St.
 837  Payton Muma               =  +1.40      193  |   +1.54  497 |   -0.14 1727 |   -4.39 1829 |  Wyoming
 838  Chloe Spreen              =  +1.39      152  |   +0.42 1190 |   +0.98  688 |  +11.21  659 |  Illinois St.
 839  Shelley Duchemin          =  +1.39      167  |   -0.06 1615 |   +1.45  422 |   +2.15 1308 |  Seattle U
 840  Harmonie Ware             =  +1.38      159  |   +0.41 1191 |   +0.97  694 |  +16.89  462 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Jelena Bulajic            =  +1.38      363  |   +1.37  574 |   +0.01 1596 |   +9.25  778 |  Purdue
 842  Julia Dalan               =  +1.37      202  |   +0.56 1077 |   +0.81  802 |   +9.55  752 |  Portland
 843  Nasi Simmons              =  +1.37      188  |   +0.52 1111 |   +0.85  773 |   +7.41  896 |  Columbia
 844  Gina Nikola Pirjak        =  +1.36      249  |   -0.48 2031 |   +1.85  271 |  +17.64  442 |  Tulsa
 845  Aaliyah Blanchard         =  +1.36      326  |   +0.06 1501 |   +1.30  495 |   +2.84 1264 |  Middle Tenn.
 846  Carmen Morales Romero     =  +1.36      201  |   +1.86  381 |   -0.50 2123 |  +11.57  642 |  Southern Ill.
 847  Elyn Bowers               =  +1.35      302  |   +2.07  313 |   -0.71 2315 |   +4.63 1111 |  Eastern Wash.
 848  Yakiya Milton             =  +1.35      108  |   +0.56 1080 |   +0.79  828 |  +20.95  340 |  Clemson
 849  Alicia Mitchell           =  +1.35      117  |   +1.09  712 |   +0.25 1332 |  +11.60  641 |  Columbia
 850  Stella Lockhart           =  +1.35      156  |   +0.55 1087 |   +0.79  823 |   +8.05  851 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Chloe Dix                 =  +1.34      154  |   +0.91  828 |   +0.44 1141 |   +7.07  917 |  Columbia
 852  Elli Guiney               =  +1.34      340  |   -0.17 1711 |   +1.51  390 |   +3.85 1181 |  Pepperdine
 853  Anna Liepina              =  +1.34      149  |   +0.70  974 |   +0.64  950 |  +19.22  392 |  Miami (FL)
 854  Elena Alvarez Castellanos =  +1.34      266  |   +0.18 1389 |   +1.16  570 |   +5.10 1065 |  Davidson
 855  Keiara Curtis             =  +1.34      158  |   +0.52 1115 |   +0.82  799 |   +1.11 1392 |  New Mexico
 856  Hannah Kohn               =  +1.34      341  |   +1.38  562 |   -0.04 1644 |  +12.40  612 |  South Fla.
 857  Alyssa Koerkenmeier       =  +1.33      281  |   -0.36 1895 |   +1.69  313 |   +6.75  952 |  Saint Louis
 858  Marissa Gingrich          =  +1.33      114  |   +0.02 1543 |   +1.32  484 |  +15.53  504 |  NJIT
 859  Carleigh Wenzel           =  +1.33      197  |   +0.33 1273 |   +1.01  666 |  +23.58  267 |  Virginia Tech
 860  Kyla Bryant               =  +1.33      250  |   +0.32 1275 |   +1.01  665 |   +6.53  963 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Amanda Muse               =  +1.33      110  |   +0.89  835 |   +0.43 1146 |  +23.28  275 |  UCLA
 862  Izzy Sullivan             =  +1.33      144  |   +0.98  775 |   +0.35 1230 |   -0.28 1498 |  Nevada
 863  Samira Khalil             =  +1.32      106  |   +2.02  328 |   -0.69 2300 |   +7.89  861 |  Elon
 864  Aubrey Shaw               =  +1.32      173  |   +0.05 1513 |   +1.28  506 |   +6.48  968 |  Harvard
 865  Miriley Simon             =  +1.32      207  |   +0.99  768 |   +0.33 1255 |   +1.54 1357 |  North Dakota St.
 866  Anastasija Veljovic       =  +1.32      282  |   -1.09 2519 |   +2.41  111 |   +6.43  973 |  Fordham
 867  Mikayla Werner            =  +1.32      286  |   -0.56 2089 |   +1.88  258 |   +3.54 1204 |  St. Thomas (MN)
 868  Whitney Hart              =  +1.32      217  |   +0.90  832 |   +0.42 1165 |  +10.69  690 |  Southern Miss.
 869  Emily Eadie               =  +1.32      222  |   +0.69  985 |   +0.63  957 |   +6.59  958 |  Princeton
 870  Taija Sta. Maria          =  +1.31      284  |   -0.19 1724 |   +1.49  406 |   +4.80 1094 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Courtenay Lee             =  +1.31      107  |   +0.02 1542 |   +1.29  502 |   -6.98 2036 |  Southeast Mo. St.
 872  Mackenzie Pettinelli      =  +1.31      247  |   +0.66 1004 |   +0.64  948 |   +6.18  992 |  St. Bonaventure
 873  Kylee Hunt                =  +1.31      290  |   -0.22 1753 |   +1.52  384 |   -0.48 1515 |  ULM
 874  Kristen McMillan          =  +1.31      259  |   +0.07 1493 |   +1.24  521 |   +4.19 1152 |  Indiana St.
 875  Ally Hollifield           =  +1.30      290  |   +0.23 1350 |   +1.07  622 |   +6.86  943 |  Western Caro.
 876  Lauren Bailey             =  +1.30      153  |   -0.38 1921 |   +1.68  317 |  +16.81  467 |  Furman
 877  Jaleesa Molina            =  +1.30      214  |   -0.01 1566 |   +1.31  490 |  +11.57  643 |  Syracuse
 878  Kortney Doman             =  +1.30      337  |   +0.13 1441 |   +1.16  568 |   +0.58 1433 |  Southern Utah
 879  Danae Powell              =  +1.28      267  |   -1.49 2776 |   +2.78   68 |   +8.24  836 |  LMU (CA)
 880  Aimee Michel              =  +1.28      338  |   +1.04  739 |   +0.24 1349 |   +7.59  883 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Sarah Owona               =  +1.28      282  |   +0.74  944 |   +0.54 1049 |   +9.32  769 |  Chattanooga
 882  Kinley Lewis              =  +1.28      171  |   +0.25 1326 |   +1.03  652 |  +10.87  680 |  James Madison
 883  Paris Gilmore             =  +1.28      147  |   +0.94  800 |   +0.34 1237 |   +8.13  843 |  Marshall
 884  Viki Matulevicius         =  +1.28      133  |   +0.70  977 |   +0.58  998 |   +3.01 1248 |  Towson
 885  Jessica Petrie            =  +1.26      188  |   +0.49 1140 |   +0.77  844 |  +15.66  501 |  Indiana
 886  Loghan Johnson            =  +1.26      171  |   +0.47 1154 |   +0.80  820 |  +12.73  598 |  UNCW
 887  Idara Udo                 =  +1.26      257  |   -0.01 1573 |   +1.27  508 |   -2.28 1651 |  UTSA
 888  Kobe Johnson              =  +1.26      126  |   +0.56 1082 |   +0.70  904 |   +4.19 1153 |  UTEP
 889  Aniss Tagayi              =  +1.26      253  |   +0.92  814 |   +0.33 1247 |   -2.33 1659 |  Ball St.
 890  Taya Ellis                =  +1.26      224  |   -0.25 1780 |   +1.51  393 |  +19.74  375 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Ramiyah Byrd              =  +1.25      104  |   +0.60 1047 |   +0.66  937 |  +18.32  421 |  Wake Forest
 892  Imani Lester              =  +1.25      196  |   -0.16 1706 |   +1.42  437 |  +16.88  464 |  Rutgers
 893  Jadyn Atchison            =  +1.25      246  |   +1.65  442 |   -0.40 2025 |   -1.13 1561 |  App State
 894  Ashley Singhateh          =  +1.25      351  |   +1.05  738 |   +0.20 1386 |   +0.70 1421 |  Indiana St.
 895  Maggie Hutka              =  +1.24      204  |   +0.36 1241 |   +0.88  754 |   +5.24 1054 |  Idaho St.
 896  Chinenye Odenigbo         =  +1.24      225  |   +0.79  912 |   +0.45 1127 |   +5.57 1037 |  Massachusetts
 897  Raevin Washington         =  +1.24      248  |   +1.36  578 |   -0.12 1704 |   +9.97  733 |  Duquesne
 898  Gerda Raulusaityte        =  +1.24      259  |   +0.63 1021 |   +0.61  975 |   +6.80  949 |  Arizona
 899  Mary Carter               =  +1.23      376  |   +1.26  628 |   -0.03 1625 |   +7.44  894 |  Wake Forest
 900  Kejia Ran                 =  +1.23      205  |   +0.26 1322 |   +0.97  691 |   +7.31  905 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Laylah Reese              =  +1.22      261  |   -0.33 1868 |   +1.56  372 |   -3.19 1727 |  Central Ark.
 902  Trinity Moore             =  +1.22      280  |   +0.54 1099 |   +0.68  922 |   +9.30  770 |  James Madison
 903  Brooke Wilson             =  +1.22      266  |   -0.13 1668 |   +1.35  466 |   +4.41 1130 |  Army West Point
 904  Spela Brecelj             =  +1.22      283  |   +0.77  928 |   +0.45 1133 |   +7.50  888 |  California Baptist
 905  Molly Rullo               =  +1.21      319  |   +1.00  766 |   +0.21 1375 |   +2.88 1259 |  Drexel
 906  Shannon Blacher           =  +1.21      235  |   +0.35 1246 |   +0.86  769 |   -7.50 2070 |  Southern Ind.
 907  Anne Bair                 =  +1.21      284  |   +1.01  762 |   +0.20 1387 |   +5.20 1059 |  George Washington
 908  Kynnedi Davis             =  +1.21      299  |   +1.30  610 |   -0.09 1677 |   +7.73  871 |  Southern Ill.
 909  Zara Russell              =  +1.20      170  |   +1.05  736 |   +0.15 1436 |  +16.31  483 |  California
 910  Naomy Zonzon-Huyghe       =  +1.20      174  |   -0.45 1994 |   +1.65  333 |   +8.32  831 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Jada Kendrick             =  +1.20      205  |   -0.71 2245 |   +1.92  247 |   +3.12 1239 |  Howard
 912  Emily Robinson            =  +1.20      418  |   +1.39  552 |   -0.20 1782 |  +10.59  699 |  Arkansas
 913  Kate Hollifield           =  +1.20      265  |   +1.07  721 |   +0.12 1469 |   +7.74  869 |  Western Caro.
 914  Sophia Gregory            =  +1.19      226  |   -0.45 1998 |   +1.65  334 |   -2.13 1642 |  Liberty
 915  Praise Egharevba          =  +1.19      142  |   +0.40 1208 |   +0.79  824 |   +3.48 1210 |  UTSA
 916  Elisabeth Aegisdottir     =  +1.19      198  |   +0.54 1097 |   +0.65  942 |   -1.93 1626 |  Liberty
 917  Malia Ruud                =  +1.19      253  |   -0.14 1676 |   +1.33  475 |   -1.60 1601 |  Washington St.
 918  Katie Donovan             =  +1.19      276  |   +0.16 1408 |   +1.03  647 |   +1.37 1367 |  Davidson
 919  Hodaya Kabada             =  +1.19      119  |   +0.61 1033 |   +0.58  999 |   +4.12 1158 |  CSUN
 920  Eve Alexander             =  +1.19      160  |   +0.32 1277 |   +0.87  763 |   +2.03 1318 |  FGCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Gabbie Grooms             =  +1.19      260  |   +0.50 1134 |   +0.69  912 |   +9.82  738 |  Chattanooga
 922  Summer Yancy              =  +1.19      360  |   +0.47 1153 |   +0.72  882 |   +5.52 1039 |  George Mason
 923  Jailynn Brill             =  +1.19      229  |   +0.41 1197 |   +0.77  837 |   -1.82 1616 |  East Texas A&M
 924  London Caldwell           =  +1.18      142  |   +1.07  723 |   +0.11 1481 |   +4.32 1136 |  Delaware
 925  Dyani Ananiev             =  +1.18      257  |   +0.95  797 |   +0.23 1352 |   +4.13 1156 |  Portland
 926  Anna Shreeve              =  +1.18      231  |   -1.22 2622 |   +2.39  118 |   +2.75 1274 |  Utah Valley
 927  Brilee Price              =  +1.18      173  |   +0.41 1201 |   +0.77  845 |  +10.55  700 |  Austin Peay
 928  Deniya Prawl              =  +1.17      132  |   -0.45 2001 |   +1.63  338 |  +23.21  278 |  Louisville
 929  Destiny Bynum-Johnson     =  +1.17      287  |   +0.99  769 |   +0.18 1402 |   -0.84 1539 |  Howard
 930  Reagan Hurst              =  +1.17      210  |   +1.27  623 |   -0.10 1687 |   +5.57 1036 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Vivian Iwuchukwu          =  +1.17      302  |   +1.64  447 |   -0.47 2097 |   +5.74 1022 |  Florida
 932  Toby Nweke                =  +1.17       95  |   -0.20 1742 |   +1.37  461 |  +12.08  624 |  Princeton
 933  Sofia Munoz               =  +1.17      155  |   +1.43  536 |   -0.26 1866 |  +10.59  698 |  Georgia Tech
 934  Marley Bell               =  +1.17      146  |   +1.24  637 |   -0.07 1663 |   +3.57 1202 |  Bethune-Cookman
 935  Jayden McBride            =  +1.17      181  |   +1.01  763 |   +0.16 1427 |   +2.02 1319 |  App State
 936  Kyiah Prestridge          =  +1.17      260  |   +1.59  473 |   -0.42 2046 |  +12.71  599 |  Arkansas
 937  Theresa Hagans            =  +1.16      402  |   -0.04 1596 |   +1.20  549 |   +5.80 1018 |  SMU
 938  Laine McGurk              =  +1.16      317  |   -0.09 1639 |   +1.25  516 |   +3.02 1247 |  Drexel
 939  Keira Scott               =  +1.16      214  |   -0.26 1792 |   +1.42  436 |  +15.74  499 |  Syracuse
 940  Vanessa Harris            =  +1.16      316  |   +0.71  966 |   +0.45 1135 |   +6.02 1004 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Ayala Oren                =  +1.16      360  |   +0.60 1043 |   +0.56 1025 |   +9.25  777 |  Duquesne
 942  Cori Allen                =  +1.16      212  |   +0.98  773 |   +0.18 1407 |   +5.80 1019 |  Dayton
 943  TaTianna Stovall          =  +1.16      223  |   +1.13  692 |   +0.03 1573 |   +9.32  767 |  Chattanooga
 944  Talayah Walker            =  +1.15      361  |   +1.30  606 |   -0.15 1733 |   +3.76 1187 |  Georgia Tech
 945  Sylvie Jackson            =  +1.15      110  |   +0.21 1373 |   +0.94  719 |   +9.71  744 |  Davidson
 946  Alannah Nerocker          =  +1.15      195  |   -1.42 2733 |   +2.57   91 |   +2.16 1307 |  Bethune-Cookman
 947  Alyssa Berry              =  +1.15      176  |   +1.03  743 |   +0.12 1473 |   +4.31 1138 |  Purdue Fort Wayne
 948  Trinity Holsinger         =  +1.15       94  |   +1.26  627 |   -0.12 1700 |   +5.93 1010 |  Liberty
 949  Teryn Gardner             =  +1.15      316  |   +2.11  299 |   -0.97 2532 |   +3.95 1171 |  Gonzaga
 950  Filippa Tilliander        =  +1.14      126  |   -0.43 1971 |   +1.57  367 |  +13.29  581 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Grace Galbavy             =  +1.14      243  |   -0.99 2462 |   +2.13  180 |   +8.09  848 |  Wake Forest
 952  Darrionna Howard          =  +1.13      215  |   +0.80  903 |   +0.33 1253 |   -2.01 1633 |  N.C. A&T
 953  Camila De Pool            =  +1.13      100  |   +0.12 1447 |   +1.01  663 |   +4.31 1139 |  Col. of Charleston
 954  Sammie Wagner             =  +1.13      276  |   +1.65  444 |   -0.52 2142 |   +3.49 1209 |  San Diego
 955  Heloisa Carrera           =  +1.13      266  |   +0.17 1396 |   +0.96  704 |  +19.96  367 |  Arizona St.
 956  McKynnlie Dalan           =  +1.13      184  |   +0.59 1051 |   +0.54 1046 |   +6.34  979 |  Gonzaga
 957  McKayla Hosley            =  +1.12      165  |   +0.79  910 |   +0.33 1250 |   -2.61 1677 |  Longwood
 958  Bri Robinson              =  +1.12      214  |   +0.49 1143 |   +0.64  954 |   +9.26  775 |  South Dakota
 959  Amirah Anderson           =  +1.12      341  |   +1.57  481 |   -0.45 2074 |  +24.06  254 |  Alabama
 960  Olivia Johnston           =  +1.12      217  |   -0.12 1658 |   +1.23  525 |   -0.92 1546 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Marta Fernandez           =  +1.11      228  |   +0.98  771 |   +0.13 1458 |   +7.76  868 |  Cincinnati
 962  Hillary Dawson            =  +1.11      193  |   +0.40 1213 |   +0.71  886 |  +16.54  478 |  Louisiana Tech
 963  Reyleigh Hess             =  +1.11      252  |   +1.18  667 |   -0.07 1660 |   +6.92  935 |  California Baptist
 964  Gabriella Kelley          =  +1.11      127  |   +0.60 1046 |   +0.51 1070 |   +9.53  756 |  Penn
 965  Ivona Djikanovic          =  +1.11      281  |   +0.77  926 |   +0.33 1246 |   +4.84 1091 |  St. Bonaventure
 966  Jocelyne Grier            =  +1.11      454  |   +0.74  949 |   +0.37 1215 |   +6.10  997 |  Boston College
 967  Alayna Rocco              =  +1.11      151  |   +0.33 1268 |   +0.78  834 |   +5.35 1048 |  Harvard
 968  Caterina Piatti           =  +1.10      322  |   +1.70  421 |   -0.60 2215 |   +8.58  814 |  Virginia
 969  Erin Condron              =  +1.10      236  |   +0.26 1325 |   +0.85  774 |   +3.60 1201 |  UC San Diego
 970  Zoe Brooks                =  +1.10      259  |   +0.57 1063 |   +0.53 1056 |   +6.23  989 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Kayl Petersen             =  +1.10      307  |   +0.74  954 |   +0.36 1218 |   +5.35 1049 |  Marquette
 972  Tessa Liggio              =  +1.10      267  |   +1.37  572 |   -0.27 1887 |   +2.50 1281 |  Bucknell
 973  Mia Kalich                =  +1.10      236  |   +0.43 1180 |   +0.67  931 |   +0.55 1435 |  Youngstown St.
 974  Skye Owen                 =  +1.10      171  |   +0.50 1137 |   +0.60  982 |   +8.47  822 |  Florida
 975  Meri Kanerva              =  +1.10      393  |   +0.46 1159 |   +0.64  952 |   +3.26 1227 |  Xavier
 976  Lucia France              =  +1.09      173  |   +0.77  927 |   +0.32 1262 |   +6.88  939 |  ETSU
 977  Karolina Padilla          =  +1.09      170  |   -0.84 2340 |   +1.93  242 |   -5.92 1953 |  Denver
 978  Nicole Torresani          =  +1.09      369  |   +0.16 1407 |   +0.93  724 |   +6.87  941 |  VCU
 979  Raiane Dos Santos         =  +1.09      158  |   +0.84  879 |   +0.25 1340 |   +4.87 1086 |  Stony Brook
 980  Jordan Ode                =  +1.08      330  |   +1.38  564 |   -0.30 1918 |   +3.51 1207 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Fiona Hastick             =  +1.08      307  |   +0.41 1199 |   +0.67  925 |   +3.30 1222 |  Army West Point
 982  McKinley Willardson       =  +1.08      206  |   -0.86 2356 |   +1.93  240 |   +5.62 1032 |  California Baptist
 983  Aima Ofunrein             =  +1.07      246  |   +1.34  586 |   -0.27 1883 |   +1.34 1370 |  Brown
 984  Jessica Ajayi             =  +1.07      135  |   +0.87  855 |   +0.20 1385 |   +7.99  855 |  San Diego
 985  Alexis Cortez             =  +1.07      302  |   +0.80  905 |   +0.26 1315 |   +4.58 1114 |  Air Force
 986  Brynna Pukis              =  +1.06      215  |   -0.29 1826 |   +1.36  465 |  +12.48  605 |  Idaho
 987  Paige Kohler              =  +1.06      233  |   -0.68 2207 |   +1.74  300 |   +5.60 1035 |  Fairfield
 988  Kaliyah Sain              =  +1.06      328  |   +1.08  718 |   -0.02 1620 |   -5.61 1928 |  Maine
 989  Savannah Curry            =  +1.06      201  |   +0.24 1338 |   +0.82  798 |  +13.81  562 |  South Fla.
 990  Caitlin Staley            =  +1.06      128  |   +0.87  853 |   +0.19 1393 |  +29.98  135 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Monet Dance               =  +1.06      175  |   +0.40 1212 |   +0.66  935 |   +6.24  988 |  William & Mary
 992  Lucile Jerome             =  +1.06      376  |   +2.01  332 |   -0.95 2519 |   +2.87 1262 |  Xavier
 993  Rubi Gray                 =  +1.05      246  |   -0.15 1681 |   +1.20  548 |  +13.50  571 |  Fresno St.
 994  Quanirah Montague         =  +1.05      191  |   +0.23 1354 |   +0.83  785 |   +8.00  853 |  Auburn
 995  Kendall Hendrix           =  +1.05      245  |   -0.10 1645 |   +1.15  576 |   -2.92 1705 |  Loyola Chicago
 996  Quinn Vice                =  +1.05      273  |   +0.90  833 |   +0.16 1432 |   -2.13 1643 |  Drake
 997  Allie Ziebell             =  +1.05      173  |   +1.15  681 |   -0.10 1686 |   +9.60  748 |  UConn
 998  Angelina Hodgens          =  +1.05      101  |   +0.14 1437 |   +0.91  737 |   -5.23 1896 |  Sacred Heart
 999  Delilah Soltys            =  +1.04      272  |   -0.02 1578 |   +1.06  632 |   +8.54  817 |  James Madison
1000  Destiny Thomas            =  +1.04      252  |   +0.83  881 |   +0.21 1376 |   +5.06 1074 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Eris Lester               =  +1.04      125  |   +1.14  685 |   -0.10 1688 |  +16.65  474 |  Virginia
1002  Kaitlin Cassidy           =  +1.04      175  |   +0.93  804 |   +0.11 1490 |   -2.06 1638 |  SIUE
1003  Tiara Bellamy             =  +1.04      212  |   +0.48 1147 |   +0.56 1013 |  +10.10  726 |  UMBC
1004  Winner Bartholomew        =  +1.04      221  |   +0.86  862 |   +0.18 1403 |   +8.87  802 |  Georgetown
1005  Maren Westin              =  +1.04      126  |   +0.45 1163 |   +0.59  991 |   +7.77  867 |  Green Bay
1006  Lyriq Mastin              =  +1.03      217  |   -0.05 1613 |   +1.09  613 |   +3.35 1220 |  Tennessee Tech
1007  Pinja Paananen            =  +1.03      101  |   +0.34 1257 |   +0.70  905 |  +10.66  694 |  Sacramento St.
1008  Yasmeen Schmidt           =  +1.03      178  |   +0.76  932 |   +0.27 1309 |   +8.55  815 |  Grand Canyon
1009  Jazmyne Jackson           =  +1.03      313  |   +1.55  491 |   -0.52 2147 |   -0.59 1523 |  Louisiana
1010  Zachara Perkins           =  +1.03      412  |   +1.03  748 |   -0.00 1608 |  +14.84  527 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Terrayah McCoy            =  +1.03      219  |   +1.78  399 |   -0.75 2349 |   -3.74 1776 |  East Texas A&M
1012  Rieyan DeSouze            =  +1.02      199  |   +0.39 1218 |   +0.63  956 |   +9.51  759 |  Texas A&M
1013  Rylie Hite                =  +1.02      208  |   +1.11  698 |   -0.10 1680 |   -1.46 1581 |  East Carolina
1014  Keonni Lewis              =  +1.02       93  |   +1.32  596 |   -0.30 1920 |   +5.62 1033 |  UNLV
1015  Angelica Velez            =  +1.01      181  |   +0.61 1035 |   +0.40 1184 |  +13.36  575 |  Syracuse
1016  Morgan Hawkins            =  +1.01      148  |   +0.90  831 |   +0.11 1486 |  -17.10 2670 |  Northern Ariz.
1017  Hadley Thul               =  +1.01      253  |   +1.86  379 |   -0.86 2443 |   -2.30 1655 |  South Dakota St.
1018  Piper Engelby             =  +1.01      330  |   -0.34 1875 |   +1.34  471 |   +6.26  983 |  NJIT
1019  Amaya Williams            =  +1.00      153  |   +0.08 1480 |   +0.92  727 |  +20.62  348 |  Arizona St.
1020  Angela Williams           =  +1.00      220  |   +0.72  962 |   +0.29 1297 |   +8.48  820 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Tierney Madigan           =  +1.00      314  |   +1.65  443 |   -0.65 2262 |   -3.21 1728 |  Milwaukee
1022  Mariyah Noel              =  +1.00      220  |   -1.40 2719 |   +2.40  112 |   +7.94  859 |  Kansas
1023  Isaline Alexander         =  +1.00      117  |   +0.44 1169 |   +0.56 1023 |  +27.34  177 |  Michigan St.
1024  Kate Wernli               =  +1.00      191  |   +0.89  839 |   +0.11 1485 |   -0.98 1549 |  New Mexico
1025  Shay Ijiwoye              =  +0.99      420  |   +0.86  857 |   +0.13 1460 |   -3.81 1783 |  Stanford
1026  Maliyah Meeks             =  +0.99      162  |   +0.94  798 |   +0.05 1553 |   -2.60 1676 |  Troy
1027  Martina Boba              =  +0.99      252  |   +0.22 1365 |   +0.77  840 |   +9.00  791 |  Bryant
1028  Emmy Ersdala              =  +0.99       88  |   +0.50 1127 |   +0.48 1094 |   +8.44  823 |  UC Davis
1029  Olivia Schmitt            =  +0.98       97  |   +0.33 1271 |   +0.66  936 |  +17.93  435 |  Syracuse
1030  Jami Hill                 =  +0.98      175  |   +1.24  638 |   -0.26 1865 |  +21.73  310 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Ashleigh Connor           =  +0.98      322  |   +0.68  991 |   +0.30 1284 |  +13.62  566 |  Iowa St.
1032  Ava Schmidt               =  +0.98      109  |   +0.47 1149 |   +0.50 1074 |  +16.42  481 |  Santa Clara
1033  Amor Harris               =  +0.97      172  |   +0.60 1045 |   +0.38 1202 |   +7.43  895 |  George Washington
1034  Ellie McDermid            =  +0.97      386  |   -0.02 1577 |   +0.99  678 |   +0.12 1478 |  Bradley
1035  Brianne Bailey            =  +0.97      116  |   +0.75  936 |   +0.22 1364 |   +2.16 1305 |  Montana St.
1036  Nia Scott                 =  +0.97      308  |   +0.27 1309 |   +0.70  893 |   +8.70  808 |  Bryant
1037  Casey Harter              =  +0.97      426  |   +2.12  295 |   -1.15 2668 |   +3.27 1226 |  Northwestern
1038  Regan Williams            =  +0.97      144  |   +0.50 1131 |   +0.47 1106 |   +8.13  845 |  Kansas
1039  Destinee Hooks            =  +0.97      339  |   +0.50 1125 |   +0.47 1117 |   +9.49  760 |  Texas Tech
1040  Brianna Mead              =  +0.97      215  |   +1.07  724 |   -0.10 1683 |   -0.72 1530 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Anala Nelson              =  +0.97      292  |   -0.33 1862 |   +1.29  500 |   +5.38 1046 |  ETSU
1042  Kaylea Lacey              =  +0.97      286  |   +0.89  841 |   +0.08 1533 |   +3.11 1240 |  Wichita St.
1043  Caroline Dotsey           =  +0.96      261  |   +0.67  997 |   +0.29 1291 |   +2.19 1303 |  Massachusetts
1044  Jenna Lawrence            =  +0.96       96  |   +0.93  803 |   +0.02 1576 |  +19.18  393 |  Clemson
1045  Seleh Harmon              =  +0.96      267  |   +1.43  534 |   -0.48 2102 |   +4.71 1103 |  Pepperdine
1046  Mya Moore                 =  +0.94      324  |   +0.70  976 |   +0.24 1343 |   -0.29 1499 |  Creighton
1047  Abbey Schreacke           =  +0.94      175  |   +1.19  661 |   -0.24 1843 |  +10.06  729 |  Missouri
1048  Ava Andrews               =  +0.94      224  |   +0.78  919 |   +0.16 1425 |   +0.17 1472 |  Delaware
1049  Hannah Linthacum          =  +0.94      228  |   +0.80  906 |   +0.14 1444 |   +7.06  919 |  Missouri St.
1050  Emilie Bessell            =  +0.94      253  |   +0.50 1129 |   +0.44 1140 |   +5.66 1029 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Jyah LoVett               =  +0.94      265  |   +0.39 1216 |   +0.55 1032 |   +1.69 1348 |  Toledo
1052  Amelia Pfeiffer           =  +0.94      151  |   +0.38 1226 |   +0.56 1020 |   +6.25  985 |  Tennessee Tech
1053  Kennedy Harris            =  +0.93      252  |   +0.45 1166 |   +0.48 1092 |  +13.93  557 |  West Virginia
1054  Landon Forbes             =  +0.93      197  |   +0.78  923 |   +0.16 1431 |   +7.62  877 |  Missouri St.
1055  Mia Broom                 =  +0.93      419  |   +1.05  737 |   -0.12 1709 |   +4.52 1119 |  Columbia
1056  Aspen Caldwell            =  +0.93      314  |   +0.26 1324 |   +0.67  926 |   +4.30 1140 |  Idaho St.
1057  Believe Tshibangu         =  +0.93      188  |   +0.50 1135 |   +0.43 1147 |   -5.45 1916 |  Eastern Mich.
1058  Avory DeCoite             =  +0.92      110  |   +0.24 1335 |   +0.68  921 |   +1.24 1379 |  Montana
1059  Anyla Herbert             =  +0.92      297  |   +0.87  854 |   +0.06 1549 |   +1.43 1363 |  Iona
1060  Adriana Robles            =  +0.92      280  |   -0.00 1562 |   +0.92  726 |   -2.90 1702 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Macy Spencer              =  +0.92      397  |   -0.28 1821 |   +1.21  545 |   +6.05 1000 |  VCU
1062  Jazzy Wilkerson           =  +0.92      193  |   -0.45 1990 |   +1.36  463 |   +5.09 1067 |  Idaho St.
1063  Evie Bruce                =  +0.91      123  |   +0.50 1136 |   +0.42 1167 |  +12.47  606 |  Chattanooga
1064  Alyse Aby                 =  +0.91      191  |   -0.05 1604 |   +0.96  701 |   +4.49 1124 |  Eastern Wash.
1065  Sophie Hawkinson          =  +0.91      229  |   +0.95  796 |   -0.04 1635 |   -0.83 1537 |  North Dakota St.
1066  Deborah Davenport         =  +0.91      145  |   -0.81 2323 |   +1.72  306 |  +18.87  405 |  Arizona St.
1067  Grace Mbugua              =  +0.90      126  |   +0.69  982 |   +0.21 1380 |  +25.25  220 |  Louisville
1068  Dany Diaz                 =  +0.90      184  |   -0.18 1718 |   +1.08  620 |   +8.67  811 |  Siena
1069  Lynn Peters               =  +0.90      116  |   +0.69  983 |   +0.21 1378 |   +1.36 1369 |  Liberty
1070  Evyn Carrier              =  +0.90      171  |   +1.33  592 |   -0.43 2056 |   +9.44  762 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Cerina Rolle              =  +0.90      351  |   +1.05  735 |   -0.16 1738 |   -1.60 1602 |  FGCU
1072  Kiera Pemberton           =  +0.89      283  |   +1.01  761 |   -0.12 1703 |   +4.36 1135 |  San Diego
1073  Kate Amelotte             =  +0.89      173  |   -0.18 1721 |   +1.07  625 |   +0.35 1458 |  Creighton
1074  Jasmyn Lott               =  +0.89      340  |   +1.16  677 |   -0.26 1872 |   -1.46 1582 |  UNLV
1075  Ava Leroux                =  +0.89      213  |   +1.17  674 |   -0.28 1893 |   +1.51 1359 |  Robert Morris
1076  Shirel Nahum              =  +0.89      243  |   +0.47 1151 |   +0.42 1163 |   +6.05 1002 |  UC Irvine
1077  Tamya Smith               =  +0.89      238  |   +1.79  394 |   -0.90 2475 |   +3.84 1182 |  Memphis
1078  Ashley Redd               =  +0.89      208  |   -0.56 2088 |   +1.45  424 |   +1.61 1356 |  Binghamton
1079  Princess Okafor Nweze     =  +0.89      142  |   +0.57 1068 |   +0.32 1266 |   +0.80 1412 |  CSUN
1080  J'Niya Weaver             =  +0.89      167  |   +1.21  652 |   -0.32 1942 |   -1.41 1576 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Ashleigh Battle           =  +0.89      200  |   -0.39 1931 |   +1.27  507 |   -7.42 2063 |  Charleston So.
1082  Ajong Lual                =  +0.88      100  |   +0.03 1535 |   +0.86  768 |   +9.33  766 |  Sacramento St.
1083  Jaelynn Scott             =  +0.88       99  |   +0.28 1295 |   +0.60  980 |  +21.12  332 |  Tulsa
1084  Arianna Jackson           =  +0.88      304  |   +0.19 1384 |   +0.69  913 |  +12.34  614 |  Iowa St.
1085  Shariah Gailes            =  +0.88      217  |   +1.32  595 |   -0.44 2066 |   -1.44 1580 |  Canisius
1086  Cate MacDonald            =  +0.88      305  |   +1.13  695 |   -0.25 1845 |   +1.75 1345 |  Dartmouth
1087  Ines Bettencourt          =  +0.88      332  |   -0.13 1667 |   +1.01  667 |   +3.04 1243 |  Gonzaga
1088  Karrington Asp            =  +0.87      264  |   +0.70  978 |   +0.17 1411 |   -1.28 1567 |  North Dakota St.
1089  Yahmani McKayle           =  +0.87      334  |   +0.16 1412 |   +0.72  885 |   +1.42 1365 |  Massachusetts
1090  Stephanie Okechukwu       =  +0.87      191  |   -0.04 1601 |   +0.91  732 |  +12.54  603 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Ramiah Augurson           =  +0.87      214  |   -0.67 2196 |   +1.54  376 |  +11.14  665 |  Southern Miss.
1092  NYA.ROBERTSON             =  +0.87      181  |   +0.50 1132 |   +0.37 1212 |  +20.46  353 |  Tennessee
1093  Kayleigh Heckel           =  +0.87      124  |   +0.21 1371 |   +0.66  934 |   +7.62  878 |  UConn
1094  Gabriela Escorial Ferrero =  +0.87      145  |   +0.15 1421 |   +0.72  884 |   +4.66 1109 |  Seattle U
1095  Madison Naro              =  +0.87      264  |   +0.41 1198 |   +0.46 1120 |   +7.25  907 |  UC Santa Barbara
1096  Brooke McLeod             =  +0.86      279  |   -0.20 1737 |   +1.06  633 |   +4.81 1093 |  Dayton
1097  Shadasia Brackens         =  +0.86      235  |   +0.80  908 |   +0.06 1545 |   -1.49 1586 |  Old Dominion
1098  Lana McCarthy             =  +0.86      202  |   +0.80  901 |   +0.05 1550 |   +6.77  950 |  Fairfield
1099  Jovi Lefotu               =  +0.86      208  |   -0.62 2140 |   +1.48  411 |   -3.46 1751 |  Hawaii
1100  Molly Ladwig              =  +0.86      212  |   -0.30 1833 |   +1.16  572 |  +11.95  627 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Ni'Kiah Chesterfield      =  +0.86      232  |   +1.14  690 |   -0.28 1898 |   +6.38  977 |  Marshall
1102  Natalie Fox               =  +0.85      189  |   -0.65 2169 |   +1.50  400 |   +4.84 1090 |  William & Mary
1103  Chaney Spencer            =  +0.85      185  |   +0.49 1142 |   +0.36 1219 |  +13.17  584 |  Texas A&M
1104  Francesca Baldassarre     =  +0.85       99  |   +0.24 1343 |   +0.61  973 |  +25.87  204 |  Virginia Tech
1105  Alli Zajac                =  +0.85      156  |   +1.64  449 |   -0.79 2381 |   -6.14 1970 |  Eastern Mich.
1106  Amaia Jackson             =  +0.85       94  |   +1.16  676 |   -0.31 1934 |  +20.06  366 |  Clemson
1107  Raven Preston             =  +0.84      196  |   +0.92  815 |   -0.08 1672 |   -0.17 1495 |  App State
1108  E'Marriha Johnson         =  +0.84      180  |   +1.70  422 |   -0.86 2454 |  +12.89  594 |  Louisiana Tech
1109  Tamia Watkins             =  +0.83      311  |   +0.33 1266 |   +0.50 1076 |   +3.36 1217 |  Elon
1110  Mia Mancini               =  +0.83      337  |   +0.25 1328 |   +0.58  996 |   +8.07  849 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Alex Couch                =  +0.83       91  |   +1.13  693 |   -0.30 1914 |   +1.34 1371 |  Drake
1112  Anaiah Jenkins            =  +0.83      140  |   +0.26 1321 |   +0.57 1006 |   -0.86 1540 |  Radford
1113  Veronaye Charlton         =  +0.83      224  |   +0.27 1305 |   +0.56 1024 |   +5.96 1007 |  Austin Peay
1114  Olivia Klanac             =  +0.83      295  |   +2.54  200 |   -1.71 2939 |   +1.76 1343 |  Coastal Carolina
1115  Mauriana Hashemian-Orr    =  +0.83       95  |   -0.07 1628 |   +0.90  741 |  +12.90  593 |  UC Santa Barbara
1116  Adama Badjie Coly         =  +0.83      161  |   +0.63 1019 |   +0.20 1388 |   +2.09 1313 |  FIU
1117  Nila Giraud               =  +0.83      134  |   +0.31 1283 |   +0.52 1062 |   +8.30  833 |  Siena
1118  Lydia Ledford             =  +0.82      219  |   -0.59 2117 |   +1.41  439 |   +8.96  797 |  Chattanooga
1119  Jocelyn Land              =  +0.82      206  |   +1.24  639 |   -0.42 2051 |   -4.05 1801 |  Montana
1120  Amani Jenkins             =  +0.82       93  |   -0.01 1571 |   +0.83  782 |  +24.31  249 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Kennedy Langham           =  +0.82      163  |   -0.70 2236 |   +1.52  386 |   +3.39 1215 |  Southern Miss.
1122  Olivia Leung              =  +0.81      356  |   +0.74  947 |   +0.07 1537 |   +4.05 1165 |  Dayton
1123  Emmah McAmis              =  +0.81      299  |   +1.27  626 |   -0.46 2082 |   +4.26 1145 |  ETSU
1124  Breauna Ware              =  +0.80      325  |   +0.23 1355 |   +0.58 1002 |   +6.93  934 |  Wake Forest
1125  J'Adore Young             =  +0.79      344  |   +1.01  759 |   -0.22 1812 |   -3.70 1770 |  Providence
1126  Krista Lukasevica         =  +0.79      167  |   +0.11 1460 |   +0.69  914 |   +3.47 1211 |  UTEP
1127  Eva Agba                  =  +0.79      252  |   +0.30 1288 |   +0.50 1084 |   +8.40  825 |  New Mexico St.
1128  Lara Alonso               =  +0.79      217  |   +0.28 1297 |   +0.51 1069 |   +2.48 1283 |  Oregon St.
1129  Kennedy Holman            =  +0.79      133  |   -0.64 2159 |   +1.42  435 |  +13.08  588 |  Oregon
1130  Jania Akins               =  +0.79      104  |   +0.36 1243 |   +0.43 1151 |   -4.16 1815 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Anna Foley                =  +0.79      201  |   +0.54 1103 |   +0.25 1338 |   +1.00 1400 |  Villanova
1132  Adrianna Gonzalez         =  +0.78      327  |   +1.15  679 |   -0.37 1982 |   +1.64 1352 |  Iona
1133  Kailyn Gilbert            =  +0.78      390  |   -0.60 2121 |   +1.38  456 |   +7.86  865 |  Texas A&M
1134  Solenne Olenga            =  +0.78      207  |   +0.66 1006 |   +0.12 1477 |   -2.49 1669 |  Lamar University
1135  Larissa Hubbard           =  +0.78      125  |   -1.09 2521 |   +1.87  261 |   +5.49 1042 |  Lamar University
1136  Sharnecce Currie-Jelks    =  +0.78      330  |   +1.26  629 |   -0.48 2109 |   +8.49  819 |  Murray St.
1137  Jasmine Timmerson         =  +0.77      152  |   +0.08 1483 |   +0.70  906 |   +6.00 1005 |  Davidson
1138  Gabby Casey               =  +0.77      302  |   +1.00  767 |   -0.23 1823 |   -3.86 1787 |  Saint Joseph's
1139  Mable Doumbia             =  +0.77      182  |   -0.19 1723 |   +0.95  712 |   +2.16 1306 |  FIU
1140  Kaemyn Bekemeier          =  +0.76      353  |   -0.63 2153 |   +1.39  447 |   +5.11 1063 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Millie Pearson            =  +0.76      123  |   +0.68  993 |   +0.08 1524 |   -7.48 2069 |  Morehead St.
1142  Devin Cosgriff            =  +0.76       88  |   +0.74  943 |   +0.02 1587 |  +30.45  125 |  Michigan
1143  Sara Lewis                =  +0.75      312  |   +0.81  892 |   -0.06 1655 |   +4.66 1108 |  George Washington
1144  Cora Horvath              =  +0.75      236  |   +0.49 1139 |   +0.26 1324 |   -3.68 1766 |  East Texas A&M
1145  Francie Morris            =  +0.75      262  |   +0.37 1237 |   +0.38 1199 |   -7.67 2086 |  Samford
1146  Tahira Muhammad           =  +0.75      167  |   +0.71  967 |   +0.04 1565 |   +4.99 1078 |  Dartmouth
1147  Elina Aarnisalo           =  +0.75      212  |   +1.20  657 |   -0.45 2075 |   +9.54  755 |  UCLA
1148  Rebecca Osei-Owusu        =  +0.75      273  |   +0.50 1126 |   +0.25 1342 |   -7.93 2108 |  FDU
1149  Claire Fraser             =  +0.75      278  |   +0.81  894 |   -0.06 1657 |   +0.75 1416 |  Seattle U
1150  Olivia Downs              =  +0.75      256  |   +0.25 1331 |   +0.50 1082 |   +5.42 1044 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Stella Sakalas            =  +0.74      116  |   +1.03  741 |   -0.29 1910 |  +18.89  403 |  BYU
1152  Madisyn Jordan            =  +0.74      145  |   -0.09 1638 |   +0.83  787 |  +11.04  670 |  Wake Forest
1153  Cail Jahnke               =  +0.74      107  |   -0.16 1702 |   +0.90  742 |  +18.26  423 |  Colorado
1154  Carmen Richardson         =  +0.74      262  |   -1.30 2676 |   +2.04  206 |   +4.75 1099 |  ETSU
1155  Mackenzie Chatfield       =  +0.74      421  |   +0.61 1038 |   +0.13 1452 |   -3.13 1723 |  Washington St.
1156  Bella Hasan               =  +0.74      169  |   +0.73  955 |   +0.01 1602 |   +1.30 1375 |  Southern Utah
1157  Delainey Miller           =  +0.74      249  |   +1.03  745 |   -0.29 1911 |   +5.30 1051 |  Santa Clara
1158  Kamari Sims               =  +0.74      239  |   +0.78  922 |   -0.04 1639 |   +5.50 1041 |  George Washington
1159  Soma Okolo                =  +0.74      113  |   +0.77  929 |   -0.03 1633 |  +19.75  374 |  Miami (FL)
1160  Salma Khedr               =  +0.73      269  |   -0.41 1954 |   +1.14  581 |   +7.35  902 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Ivy Brown                 =  +0.72      243  |   -0.35 1886 |   +1.07  629 |  +12.29  617 |  Fresno St.
1162  Samara Morrow             =  +0.71      161  |   +1.35  582 |   -0.64 2254 |  +13.15  586 |  Abilene Christian
1163  Indiah Hutchinson         =  +0.71      103  |   +0.61 1034 |   +0.10 1495 |   +0.85 1410 |  Howard
1164  Morgan Trigueiro          =  +0.71      158  |   +0.24 1339 |   +0.47 1115 |   +3.20 1236 |  Southern Utah
1165  Olivia Ostoni             =  +0.70      188  |   -0.12 1656 |   +0.82  793 |   -2.88 1700 |  La Salle
1166  Marisa Chapman            =  +0.70      273  |   -0.91 2383 |   +1.61  351 |   +4.55 1117 |  Yale
1167  Nile Muguira Orbe         =  +0.70      130  |   -0.10 1648 |   +0.80  811 |   -1.81 1614 |  Western Mich.
1168  Sara Mangan               =  +0.70      279  |   +1.68  431 |   -0.98 2547 |   +3.03 1246 |  Portland
1169  Laia Crespin Pastor       =  +0.70      330  |   +0.92  821 |   -0.21 1803 |   +5.09 1066 |  VCU
1170  Kylie Ray                 =  +0.70      398  |   +1.18  666 |   -0.48 2110 |   +1.82 1335 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Eleonora Villa            =  +0.70      319  |   -0.07 1627 |   +0.77  843 |   -3.70 1769 |  Washington St.
1172  Sofia Alonso              =  +0.70      346  |   +2.32  244 |   -1.62 2909 |   +4.95 1083 |  California Baptist
1173  Jeriyah Baines            =  +0.70       94  |   +0.35 1245 |   +0.34 1235 |   -3.05 1712 |  East Texas A&M
1174  Shy Hawkins               =  +0.70       99  |   -0.85 2353 |   +1.55  374 |  +17.60  444 |  Syracuse
1175  Caroline Mullins          =  +0.70      227  |   +1.24  642 |   -0.54 2165 |   +2.28 1293 |  Coastal Carolina
1176  Asha Nightingale          =  +0.69      149  |   +0.22 1363 |   +0.47 1104 |   +6.25  986 |  Davidson
1177  Emma Leon                 =  +0.68      129  |   +0.95  793 |   -0.27 1886 |   -2.13 1641 |  Liberty
1178  Amiyah Buchanan           =  +0.68      184  |   +1.10  706 |   -0.43 2055 |   -8.27 2145 |  Southern Ind.
1179  Joanie Quinn              =  +0.67      266  |   +0.26 1315 |   +0.41 1173 |   -5.84 1947 |  La Salle
1180  Naya Ojukwu               =  +0.67      145  |   +0.52 1117 |   +0.15 1434 |  +15.06  520 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Sanaa Tripp               =  +0.66      158  |   -0.80 2301 |   +1.46  417 |  +14.43  543 |  St. John's (NY)
1182  Hilary Behrens            =  +0.66      110  |   +1.63  454 |   -0.96 2530 |   +0.06 1481 |  South Dakota St.
1183  Milana Nenadic            =  +0.66      108  |   +1.27  624 |   -0.62 2236 |   +0.72 1419 |  Seattle U
1184  Vivien Nejašmić           =  +0.66      232  |   -0.81 2319 |   +1.47  414 |   -3.34 1737 |  La Salle
1185  CJ Latta                  =  +0.66      198  |   +0.87  852 |   -0.21 1800 |   +1.81 1337 |  Boise St.
1186  Emmie Streams-Stevens     =  +0.65      228  |   +0.58 1062 |   +0.08 1530 |   -6.64 2013 |  Maine
1187  Shakira Gresham           =  +0.65      175  |   -0.13 1664 |   +0.78  830 |   -5.90 1951 |  Longwood
1188  Chloe Mann                =  +0.65      281  |   +0.24 1344 |   +0.41 1171 |   +3.24 1230 |  Grand Canyon
1189  Ava Sawi                  =  +0.65      194  |   -0.26 1786 |   +0.90  740 |  +10.44  705 |  Furman
1190  Ava Miles                 =  +0.65      141  |   +0.72  961 |   -0.08 1665 |  +25.36  214 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Greta Ramon               =  +0.64      143  |   -0.42 1967 |   +1.07  631 |   -2.38 1663 |  North Ala.
1192  Nevaeh Parrish            =  +0.64      127  |   +0.92  822 |   -0.27 1885 |   +5.33 1050 |  Eastern Wash.
1193  Kenley McCarn             =  +0.64      337  |   +0.56 1076 |   +0.08 1528 |   -6.22 1975 |  Belmont
1194  Maria Konstantinidou      =  +0.64      107  |   +0.15 1418 |   +0.49 1088 |   +4.31 1137 |  San Diego St.
1195  Nevaeh Caffey             =  +0.64      427  |   +1.91  364 |   -1.27 2738 |   +6.41  975 |  Missouri
1196  Ava Card                  =  +0.64      184  |   +0.55 1086 |   +0.09 1517 |  +10.23  716 |  Chattanooga
1197  Tish Blackwood            =  +0.64      205  |   -0.36 1901 |   +1.00  675 |   +8.07  850 |  Austin Peay
1198  Kirston Verhulst          =  +0.64      290  |   +0.28 1298 |   +0.36 1223 |   +0.33 1461 |  Middle Tenn.
1199  Reese Zemitis             =  +0.64      290  |   +0.85  869 |   -0.21 1798 |   +1.00 1399 |  Bucknell
1200  Jocelyn Schiller          =  +0.64      259  |   +0.93  805 |   -0.30 1917 |   -1.08 1555 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Amiya Moses               =  +0.64      200  |   -0.10 1646 |   +0.73  873 |   -4.73 1860 |  La Salle
1202  Aicha Bah                 =  +0.63      270  |   +0.38 1228 |   +0.26 1329 |   -2.83 1696 |  Washington St.
1203  Shorna Preston            =  +0.63      115  |   -1.10 2529 |   +1.73  304 |   +5.98 1006 |  FIU
1204  Melicia Nelson            =  +0.63      169  |   -0.03 1583 |   +0.66  938 |   +0.16 1475 |  Southern Utah
1205  Kendall Perry             =  +0.63      119  |   -0.34 1883 |   +0.97  689 |  +12.11  622 |  Georgetown
1206  Torin Rogers              =  +0.62      273  |   -0.34 1872 |   +0.96  700 |   -2.32 1657 |  App State
1207  Avery Sussex              =  +0.62      326  |   +0.58 1060 |   +0.05 1555 |   +1.23 1380 |  UC Davis
1208  Belle Ratliff             =  +0.62      194  |   +0.22 1361 |   +0.40 1178 |   -3.12 1722 |  North Florida
1209  Aniyah Ruddock            =  +0.62      223  |   +0.84  878 |   -0.22 1807 |   +1.78 1340 |  Arkansas St.
1210  Brittany Harshaw          =  +0.62      360  |   +0.93  808 |   -0.31 1928 |   +9.79  739 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Lizzy Gruber              =  +0.62      297  |   +0.96  785 |   -0.35 1963 |   -4.05 1802 |  Maine
1212  Tristan Rickenbacker      =  +0.62      143  |   +0.59 1054 |   +0.03 1571 |   -3.37 1742 |  East Carolina
1213  Sadie Sin                 =  +0.61      247  |   +1.30  611 |   -0.68 2287 |   +5.68 1027 |  UC San Diego
1214  Bella Pucci               =  +0.61      424  |   +0.08 1481 |   +0.53 1053 |   -0.94 1547 |  Binghamton
1215  Antonicia Moultrie        =  +0.61      195  |   +0.22 1359 |   +0.39 1190 |   -1.37 1571 |  Ohio
1216  Angelina Nice             =  +0.61      306  |   -1.24 2635 |   +1.85  269 |   -4.00 1797 |  Radford
1217  Olivia O'Meally           =  +0.61      123  |   -0.64 2162 |   +1.25  512 |   +6.49  967 |  NJIT
1218  Macey Fegan               =  +0.61      295  |   +0.95  795 |   -0.34 1959 |   -7.22 2048 |  Akron
1219  Ariadna Termis            =  +0.61      278  |   +0.09 1472 |   +0.52 1064 |   +2.13 1311 |  Georgia Tech
1220  Meredith Tippner          =  +0.61      337  |   -0.55 2084 |   +1.16  571 |   +7.01  923 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Gia Vukona                =  +0.60      107  |   -0.22 1752 |   +0.82  796 |   +3.44 1213 |  Idaho St.
1222  Jaeda Murphy              =  +0.60      318  |   -0.09 1636 |   +0.68  917 |   -3.42 1745 |  Milwaukee
1223  Claudia Acin              =  +0.59      133  |   +1.90  369 |   -1.30 2759 |   -3.02 1708 |  Liberty
1224  Cherie Spencer            =  +0.59      257  |   +0.27 1306 |   +0.32 1265 |   +2.14 1309 |  North Texas
1225  Anna Gooden               =  +0.59      286  |   +0.97  784 |   -0.38 1992 |   +8.97  793 |  Kansas
1226  Journee Harris            =  +0.59       88  |   +0.33 1267 |   +0.26 1321 |   -3.36 1740 |  Southeast Mo. St.
1227  Jada Hunter               =  +0.59      244  |   -1.26 2650 |   +1.85  273 |  +10.64  695 |  Fresno St.
1228  Kaitlyn Duhon             =  +0.59      245  |   +0.62 1031 |   -0.03 1630 |   +7.39  898 |  Auburn
1229  Kimmie Hicks              =  +0.59      162  |   +0.45 1162 |   +0.13 1455 |  +10.46  704 |  UNCW
1230  Kyra Anderson             =  +0.58      252  |   +0.48 1144 |   +0.10 1492 |  +18.87  404 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Dominique Nesland         =  +0.58      227  |   +1.44  530 |   -0.86 2444 |   -5.28 1903 |  Montana
1232  Emmy Stout                =  +0.58      224  |   -0.36 1904 |   +0.95  718 |   -4.38 1825 |  Liberty
1233  Vienna Murray             =  +0.58      102  |   +0.70  972 |   -0.12 1705 |  +24.72  236 |  Oklahoma
1234  Allie Daniels             =  +0.58      213  |   +1.57  478 |   -0.99 2557 |   -9.56 2235 |  Wright St.
1235  Sophia Askew-Goncalves    =  +0.58      115  |   +0.65 1015 |   -0.07 1661 |  -11.00 2330 |  Grambling
1236  Zoe Stewart               =  +0.58      413  |   +0.33 1269 |   +0.25 1339 |   -1.08 1556 |  Howard
1237  Ariella Henigan           =  +0.57      342  |   -0.42 1961 |   +0.99  684 |   -1.87 1623 |  Howard
1238  Sienna Wolfe              =  +0.57      168  |   +1.30  607 |   -0.73 2334 |   -5.25 1900 |  Wofford
1239  Ava Raymond               =  +0.57      236  |   +0.31 1282 |   +0.26 1322 |   +1.85 1331 |  UT Arlington
1240  Maia Rosarion             =  +0.56       89  |   +0.44 1168 |   +0.12 1471 |   +0.56 1434 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Aniya' Foy                =  +0.56       91  |   +0.52 1113 |   +0.04 1560 |  +16.91  461 |  Colorado
1242  Cyriah Griffin            =  +0.56      236  |   -0.64 2160 |   +1.20  551 |   +6.26  984 |  VCU
1243  Amourie Porter            =  +0.56      285  |   +0.59 1050 |   -0.03 1632 |   +8.98  792 |  South Fla.
1244  Keiara Gregory            =  +0.56      112  |   -0.65 2177 |   +1.21  541 |   +3.78 1186 |  Bethune-Cookman
1245  Tessa Grady               =  +0.55      290  |   +1.02  755 |   -0.46 2091 |   +1.15 1390 |  Coastal Carolina
1246  Pien Steenbergen          =  +0.55      182  |   -0.14 1673 |   +0.69  911 |   +6.24  987 |  Texas A&M
1247  Rayna Williams            =  +0.55      174  |   -1.36 2700 |   +1.92  246 |   -7.86 2106 |  A&M-Corpus Christi
1248  Ma'Riya Vincent           =  +0.55      314  |   +0.43 1182 |   +0.12 1467 |   +1.91 1326 |  Wichita St.
1249  PATIENCE JOHN             =  +0.54      113  |   +0.38 1227 |   +0.16 1422 |  -11.17 2347 |  UMES
1250  Theresa Biladi            =  +0.54      269  |   +0.62 1030 |   -0.08 1668 |   -7.28 2050 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Reagan Wilson             =  +0.54      171  |   +0.70  980 |   -0.16 1739 |   +2.77 1271 |  Toledo
1252  Kameryn Dorsey            =  +0.54      253  |   -0.26 1789 |   +0.80  819 |   +0.60 1431 |  Binghamton
1253  Kayla Cleaveland          =  +0.53      349  |   +0.03 1530 |   +0.50 1079 |   +3.03 1245 |  Ga. Southern
1254  Erica Carr                =  +0.53      203  |   +0.42 1186 |   +0.11 1489 |  -11.83 2385 |  Northwestern St.
1255  Mahli Abdouch             =  +0.53      261  |   +0.73  956 |   -0.20 1788 |   -3.07 1716 |  South Dakota St.
1256  Dorja Zaja                =  +0.52      125  |   -0.16 1703 |   +0.69  915 |  +11.46  648 |  Wisconsin
1257  Ande'a Cherisier          =  +0.52       92  |   +0.26 1314 |   +0.26 1319 |  +21.48  317 |  Pittsburgh
1258  Tyonna Bailey             =  +0.52      401  |   +0.75  940 |   -0.22 1819 |   +3.88 1178 |  Saint Louis
1259  Peris Smith               =  +0.52      153  |   -0.06 1619 |   +0.59  994 |   -6.87 2030 |  Campbell
1260  Julia Corsentino          =  +0.52      196  |   +0.96  787 |   -0.44 2065 |   -1.43 1579 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Sydney Huber              =  +0.52      278  |   +2.23  266 |   -1.71 2937 |   +9.56  751 |  Murray St.
1262  Rose Simpson              =  +0.52      185  |   +0.69  981 |   -0.18 1754 |   +0.19 1468 |  UNC Greensboro
1263  Aili Tanke                =  +0.52      323  |   -0.34 1881 |   +0.86  767 |   -6.25 1978 |  Nevada
1264  Brooke Nichelson          =  +0.52      140  |   -0.03 1589 |   +0.55 1034 |   +4.53 1118 |  Eastern Ky.
1265  Addisen Mastriano         =  +0.52       97  |   +0.20 1378 |   +0.31 1268 |   -2.75 1688 |  Detroit Mercy
1266  Aurora Almón              =  +0.52       96  |   -0.35 1888 |   +0.87  764 |   +9.85  737 |  Florida
1267  Naylee Cortes             =  +0.52      173  |   +0.04 1518 |   +0.47 1103 |   +8.90  800 |  UNCW
1268  Yana Karamfilova          =  +0.52      167  |   +0.29 1293 |   +0.23 1354 |   -5.22 1894 |  Pacific
1269  Caitie Gingras            =  +0.51      105  |   +1.05  734 |   -0.54 2167 |   +1.51 1360 |  Eastern Wash.
1270  Grace Booth               =  +0.51      301  |   +0.86  856 |   -0.36 1973 |   +2.06 1316 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Haeli Tart                =  +0.51      126  |   -0.52 2055 |   +1.03  650 |   +6.65  956 |  Southern Ill.
1272  Vivian Onugha             =  +0.51      198  |   +0.03 1534 |   +0.48 1095 |   -3.90 1790 |  Fla. Atlantic
1273  Kyndall Hunter            =  +0.50      378  |   +0.87  851 |   -0.37 1988 |   +8.68  810 |  Purdue
1274  Akeelah Lafleur           =  +0.50       92  |   -0.25 1779 |   +0.75  862 |   +0.74 1417 |  Towson
1275  Janae Kent                =  +0.50      313  |   +0.68  988 |   -0.18 1766 |   +5.06 1073 |  Texas A&M
1276  Amiyah Reynolds           =  +0.50      168  |   +0.23 1349 |   +0.27 1311 |   -1.04 1553 |  UT Arlington
1277  Kayla Greyvensteyn        =  +0.50       97  |   +0.98  774 |   -0.48 2106 |   -4.15 1814 |  American
1278  Dora Kastl                =  +0.49      196  |   +0.85  872 |   -0.35 1967 |   +4.88 1085 |  Yale
1279  Alexandra Eschmeyer       =  +0.49      329  |   +0.08 1479 |   +0.41 1172 |   -4.38 1827 |  Stanford
1280  Abby Krzewinski           =  +0.49      114  |   -0.63 2156 |   +1.13  586 |   -0.81 1535 |  North Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Vera Söderblom            =  +0.49      193  |   +0.09 1466 |   +0.40 1185 |   +2.20 1302 |  USC Upstate
1282  Grace Hintz               =  +0.49      258  |   +1.38  563 |   -0.89 2473 |   +0.17 1474 |  Weber St.
1283  Layla-J Cameron           =  +0.48      124  |   +0.33 1265 |   +0.15 1433 |   -4.11 1810 |  Central Ark.
1284  Shakara McCline           =  +0.48      224  |   -0.27 1799 |   +0.75  865 |   +7.25  908 |  Southern Ill.
1285  Lia Anderson              =  +0.48      142  |   +0.18 1391 |   +0.30 1280 |   +5.52 1040 |  Ga. Southern
1286  Delaney White             =  +0.48      195  |   -0.67 2193 |   +1.14  579 |   +4.61 1113 |  UC Irvine
1287  Anjanae Richardson        =  +0.48      316  |   +0.95  792 |   -0.48 2104 |   +2.93 1254 |  Memphis
1288  Chikae Desdunes           =  +0.47      172  |   -0.81 2313 |   +1.28  504 |  +14.16  552 |  Rutgers
1289  Morgan Maldonado          =  +0.47      260  |   +1.03  749 |   -0.55 2174 |   +2.62 1279 |  Boise St.
1290  Mary Amoateng             =  +0.47      451  |   +0.34 1254 |   +0.13 1463 |   +4.41 1131 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Jordin Richardson         =  +0.47      151  |   -0.34 1869 |   +0.80  813 |   -4.51 1839 |  Radford
1292  Angela Carroll            =  +0.47      217  |   +0.56 1078 |   -0.10 1682 |   +1.16 1389 |  Arkansas St.
1293  Raina McGowens            =  +0.46      318  |   -0.00 1563 |   +0.47 1116 |   +8.89  801 |  Furman
1294  Gracyn Lovette            =  +0.46      343  |   +0.34 1259 |   +0.13 1466 |   -4.62 1850 |  Lehigh
1295  Ada Toribio               =  +0.46      381  |   +0.41 1192 |   +0.05 1554 |   +6.58  959 |  VCU
1296  Jayci Rath                =  +0.46      196  |   -0.24 1768 |   +0.70  909 |   +3.30 1223 |  St. Thomas (MN)
1297  Summer Bostock            =  +0.46       89  |   -0.16 1700 |   +0.62  968 |   +2.29 1292 |  Northeastern
1298  Ava Persichetti           =  +0.45      351  |   +1.29  616 |   -0.83 2421 |  +10.61  696 |  Richmond
1299  Amit Arieli               =  +0.45      184  |   +0.80  904 |   -0.35 1969 |   -8.22 2138 |  Campbell
1300  Krystal Arnason           =  +0.45      217  |   -0.15 1685 |   +0.60  985 |   +2.91 1256 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Cortney Howell            =  +0.45      150  |   -0.17 1716 |   +0.62  964 |   +0.17 1471 |  Manhattan
1302  Stella Mavuanga           =  +0.44      157  |   +0.44 1177 |   +0.01 1595 |   +3.85 1180 |  Xavier
1303  Miyah Verse               =  +0.44      321  |   -0.07 1622 |   +0.51 1071 |   +5.83 1014 |  Texas A&M
1304  Isabella Wesley           =  +0.44      266  |   +0.54 1096 |   -0.11 1691 |   -0.90 1545 |  Brown
1305  Abby Tuttle               =  +0.44      262  |   +0.57 1067 |   -0.13 1719 |  -13.76 2495 |  UNI
1306  Layla Hays                =  +0.44       96  |   -0.51 2050 |   +0.95  716 |  +20.38  356 |  Iowa
1307  Dakota Nap                =  +0.43      209  |   -0.35 1893 |   +0.79  826 |   +0.97 1401 |  Weber St.
1308  Nataliyah Gray            =  +0.43      179  |   -0.39 1928 |   +0.82  797 |  +14.94  522 |  Tulane
1309  Kayla Jones               =  +0.43      287  |   +0.39 1223 |   +0.05 1556 |   +6.29  982 |  LMU (CA)
1310  Jordyn DeVaughn           =  +0.43      302  |   +0.56 1084 |   -0.13 1715 |   +2.81 1267 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Xiao Zhang                =  +0.43      173  |   +0.19 1382 |   +0.24 1350 |  +13.40  573 |  Iowa St.
1312  Luisa Vydrova             =  +0.43      275  |   -0.59 2115 |   +1.01  661 |   +3.98 1170 |  Yale
1313  Mya Kone                  =  +0.43      333  |   -1.14 2553 |   +1.56  371 |   +0.50 1443 |  Middle Tenn.
1314  Damara Allen              =  +0.42      218  |   -0.21 1747 |   +0.63  955 |   -2.98 1707 |  UTSA
1315  Khloe Ford                =  +0.42      295  |   +1.20  654 |   -0.78 2371 |   +5.68 1026 |  Missouri
1316  Diamond Watters           =  +0.42      134  |   +0.78  914 |   -0.36 1979 |   -0.66 1526 |  Towson
1317  Ilse de Vries             =  +0.42      156  |   +0.15 1420 |   +0.27 1313 |   -1.68 1609 |  Stanford
1318  Esther Rodellar           =  +0.42      166  |   +0.18 1386 |   +0.23 1351 |   -3.71 1771 |  Sam Houston
1319  Jing Xuan Zheng           =  +0.42      342  |   -0.41 1958 |   +0.83  786 |   -8.30 2148 |  Tennessee St.
1320  Kamryn Doty               =  +0.42      276  |   -0.70 2227 |   +1.11  599 |   +2.42 1284 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Georgi Buzzetti           =  +0.41      118  |   +0.55 1089 |   -0.14 1724 |   -2.02 1634 |  North Florida
1322  Jacklynn Hosier           =  +0.41      293  |   +1.32  598 |   -0.91 2482 |   +1.78 1342 |  Vermont
1323  Sara Schmerbach           =  +0.41      148  |   +0.82  885 |   -0.41 2039 |   +3.52 1206 |  Santa Clara
1324  Kayla Mount               =  +0.41      206  |   +1.28  620 |   -0.87 2456 |   +4.05 1164 |  Western Caro.
1325  Mallory Miller            =  +0.41       90  |   +0.20 1381 |   +0.21 1377 |   +9.32  768 |  Florida
1326  Atlee Vanesko             =  +0.41      126  |   +0.57 1072 |   -0.16 1741 |  +21.47  318 |  Ohio St.
1327  Tristen Taylor            =  +0.41      288  |   +0.42 1185 |   -0.02 1619 |   +2.95 1252 |  Temple
1328  Kylie Diaz                =  +0.41      207  |   -0.29 1825 |   +0.70  907 |   +0.25 1465 |  UMass Lowell
1329  KK Brodie                 =  +0.41      228  |   -0.21 1744 |   +0.61  970 |   -6.67 2017 |  Belmont
1330  Fanta Kone                =  +0.41      198  |   -0.46 2012 |   +0.87  761 |   -2.75 1689 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Marta Forsline            =  +0.40      276  |   +0.44 1172 |   -0.04 1637 |   +0.62 1429 |  UC Davis
1332  Timberlynn Yeast          =  +0.40      103  |   +0.72  964 |   -0.31 1933 |   +2.31 1290 |  Robert Morris
1333  Kearra Jones              =  +0.40      204  |   -0.02 1581 |   +0.42 1158 |   -0.10 1491 |  Howard
1334  Ariana Meriedy            =  +0.40      157  |   +0.21 1374 |   +0.19 1391 |   +1.78 1341 |  Temple
1335  Trinity Rowe              =  +0.40      299  |   +1.11  700 |   -0.72 2318 |   -0.40 1508 |  Western Ky.
1336  Amya Moody                =  +0.39       99  |   +0.26 1323 |   +0.14 1450 |   -1.64 1607 |  CSUN
1337  Jaeda Wilson              =  +0.39      208  |   +0.30 1285 |   +0.09 1515 |   +3.49 1208 |  George Washington
1338  Ofir Parpara              =  +0.39       95  |   +0.24 1337 |   +0.15 1441 |   -3.33 1735 |  Akron
1339  Quinn Boettinger          =  +0.39      192  |   +0.08 1484 |   +0.31 1270 |   -3.55 1757 |  Navy
1340  Juliana Rodger            =  +0.39      199  |   +1.29  615 |   -0.90 2481 |   -2.81 1694 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Stanislava Kabernick      =  +0.38       90  |   +0.26 1312 |   +0.12 1472 |   +3.80 1184 |  Middle Tenn.
1342  Nuria Mucongo             =  +0.38      109  |   -0.17 1709 |   +0.55 1039 |   -4.39 1830 |  ULM
1343  Aubrey Hishaw             =  +0.38      192  |   -0.36 1898 |   +0.73  875 |  -10.68 2310 |  Oral Roberts
1344  Camryn Collins            =  +0.38      250  |   +0.52 1114 |   -0.14 1728 |   +0.48 1448 |  Northeastern
1345  Simone Pelish             =  +0.37      216  |   +0.98  776 |   -0.60 2219 |   +0.36 1456 |  Villanova
1346  Addy Horsley              =  +0.37      175  |   +0.64 1016 |   -0.27 1878 |   -4.57 1846 |  Utah St.
1347  Shamira Morton            =  +0.37      162  |   +1.17  672 |   -0.80 2384 |   -1.54 1594 |  Seton Hall
1348  Abbey Vallance            =  +0.37      177  |   -1.53 2798 |   +1.90  252 |   +1.04 1396 |  St. Thomas (MN)
1349  Brooke Winchester         =  +0.37      172  |   +0.04 1524 |   +0.33 1256 |   -2.88 1699 |  North Florida
1350  Marina Radocaj            =  +0.37      136  |   -0.52 2056 |   +0.89  750 |   -6.03 1961 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Kaylah Thornton           =  +0.37      205  |   -0.26 1790 |   +0.63  960 |   -9.67 2244 |  Akron
1352  Eva Levingston            =  +0.36      188  |   +0.65 1013 |   -0.29 1907 |   -3.61 1763 |  Robert Morris
1353  Anna Kunzwiler            =  +0.36      203  |   -0.13 1665 |   +0.49 1087 |   +0.67 1427 |  Bucknell
1354  Abigail Casper            =  +0.36      177  |   +0.09 1473 |   +0.27 1308 |   -1.86 1619 |  Holy Cross
1355  Teagan Mallegni           =  +0.36      280  |   +0.37 1233 |   -0.01 1613 |  +11.28  654 |  Wisconsin
1356  Sahnya Jah                =  +0.36      193  |   -0.26 1787 |   +0.62  967 |   +4.42 1129 |  Cincinnati
1357  Lev Feiman                =  +0.36      230  |   -0.31 1847 |   +0.67  928 |   +4.76 1098 |  UC San Diego
1358  Diann Jackson             =  +0.36      198  |   +0.47 1148 |   -0.12 1706 |   -5.70 1937 |  Buffalo
1359  Chauncey Andersen         =  +0.35      180  |   -0.10 1641 |   +0.45 1129 |   +7.67  874 |  UC Santa Barbara
1360  Olivia Olson              =  +0.35      333  |   +0.08 1478 |   +0.27 1310 |   +2.79 1269 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Jamila Ray                =  +0.35      151  |   +0.14 1428 |   +0.21 1379 |   -1.64 1606 |  Western Ky.
1362  Anna Wypych               =  +0.35      127  |   +0.26 1318 |   +0.09 1514 |  +19.41  384 |  Michigan St.
1363  Caroline Lyles            =  +0.34      256  |   -0.46 2008 |   +0.80  812 |   -4.56 1844 |  Tarleton St.
1364  Imani Daniel              =  +0.34      309  |   +0.32 1274 |   +0.02 1584 |   -1.57 1596 |  Louisiana
1365  Katie Diao                =  +0.34      140  |   +0.67  998 |   -0.33 1947 |   +4.48 1125 |  Yale
1366  Alexis Leyva              =  +0.34      320  |   -0.66 2192 |   +1.00  670 |   -0.02 1486 |  Wichita St.
1367  Ashlynn Brooke            =  +0.34      242  |   +0.27 1308 |   +0.07 1541 |   -3.08 1717 |  NIU
1368  Avery Mier                =  +0.34      108  |   -0.68 2213 |   +1.02  653 |   -2.50 1671 |  Central Ark.
1369  Brooke Suttle             =  +0.33      311  |   +0.51 1121 |   -0.18 1757 |   +4.49 1123 |  Penn
1370  Izzy Adams                =  +0.33      286  |   +0.22 1357 |   +0.11 1483 |   +7.47  892 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Claudia Clement Marsan    =  +0.33      100  |   +0.58 1057 |   -0.25 1848 |   +0.35 1457 |  Marist
1372  Grace Sundback            =  +0.33      165  |   -0.20 1740 |   +0.53 1055 |   +4.41 1132 |  Siena
1373  Carmaya Bowman            =  +0.33      137  |   -0.05 1609 |   +0.38 1200 |   -4.46 1836 |  Mercyhurst
1374  Emerie Bohanon            =  +0.33      122  |   +0.54 1095 |   -0.22 1805 |   +0.17 1473 |  Central Ark.
1375  Teagan Erickson           =  +0.33      112  |   +0.70  979 |   -0.37 1985 |   -1.46 1583 |  Montana St.
1376  Sarah Miller              =  +0.32      186  |   -0.76 2271 |   +1.09  614 |   +3.67 1196 |  UC Irvine
1377  Emma Haan                 =  +0.32      310  |   +1.34  584 |   -1.02 2587 |   +1.03 1397 |  Vermont
1378  Reagan Bender             =  +0.32      113  |   +0.16 1403 |   +0.16 1428 |  +18.96  400 |  Louisville
1379  Jalayah Ingram            =  +0.32      181  |   +1.29  613 |   -0.97 2536 |   +9.74  742 |  Texas Tech
1380  Jade Rucker               =  +0.32      191  |   -0.90 2381 |   +1.22  534 |   +7.97  856 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Tanyuel Welch             =  +0.32      274  |   +1.23  644 |   -0.91 2488 |   +5.82 1016 |  Missouri
1382  Talia Maxwell             =  +0.32      205  |   +1.23  645 |   -0.91 2487 |   -0.97 1548 |  Cal St. Fullerton
1383  Madison Howard            =  +0.32      198  |   +0.85  864 |   -0.53 2159 |   +7.48  890 |  Syracuse
1384  Adora Nwude               =  +0.32      203  |   -0.05 1605 |   +0.37 1217 |   +6.87  942 |  Wake Forest
1385  Hailee Swain              =  +0.32      396  |   +0.39 1215 |   -0.07 1664 |   -3.60 1762 |  Stanford
1386  Reagan Jackson            =  +0.32      211  |   -0.27 1806 |   +0.59  988 |   +6.53  964 |  Cincinnati
1387  Heidur Karlsdottir        =  +0.32      162  |   +0.63 1025 |   -0.31 1927 |  +13.53  570 |  Colorado St.
1388  Marta Guilera             =  +0.32      205  |   -0.70 2233 |   +1.02  659 |   -4.72 1856 |  Winthrop
1389  Charish Thompson          =  +0.32      220  |   -0.85 2347 |   +1.16  569 |   +1.75 1344 |  Charlotte
1390  AVERY.HURST               =  +0.32      278  |   +0.63 1026 |   -0.31 1929 |  -11.94 2394 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Luna Ueda                 =  +0.31      315  |   -0.26 1794 |   +0.58 1003 |   +1.33 1372 |  Eastern Ky.
1392  Ella Wigal                =  +0.31      186  |   -1.62 2839 |   +1.94  239 |   -6.79 2023 |  Winthrop
1393  Ashley Chea               =  +0.31      382  |   +1.72  415 |   -1.41 2806 |   +4.50 1121 |  Princeton
1394  Maria Burliga             =  +0.31      253  |   -0.55 2085 |   +0.86  765 |   +7.36  901 |  San Francisco
1395  Bailey Timmons            =  +0.31      265  |   -0.44 1986 |   +0.75  859 |   -1.53 1592 |  Louisiana
1396  Beautiful Waheed          =  +0.31      221  |   -0.68 2206 |   +0.99  683 |   +8.76  807 |  Arkansas
1397  Alanna Benoit             =  +0.31      159  |   -0.32 1851 |   +0.62  965 |   -5.88 1949 |  Quinnipiac
1398  Elisha Dykstra            =  +0.30      131  |   -0.38 1918 |   +0.68  918 |   -7.68 2088 |  Lindenwood
1399  Camryn O'Neil             =  +0.30      178  |   +0.08 1476 |   +0.22 1368 |   -8.67 2175 |  Jackson St.
1400  Justice Tramble           =  +0.30      212  |   +1.10  708 |   -0.80 2394 |   +1.20 1385 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Ines Zounia               =  +0.30      123  |   +0.67  996 |   -0.37 1984 |   +3.24 1229 |  Grand Canyon
1402  Makayla Jackson           =  +0.30      387  |   -0.66 2181 |   +0.96  705 |   -1.59 1599 |  Detroit Mercy
1403  Nayli Padilla             =  +0.30      260  |   +0.04 1519 |   +0.26 1327 |   +2.26 1296 |  San Diego St.
1404  Anisa Akinola             =  +0.30      216  |   -1.24 2634 |   +1.54  377 |   -3.23 1730 |  Queens (NC)
1405  Emma Blair                =  +0.29      188  |   -0.18 1720 |   +0.47 1102 |   +1.20 1386 |  USC Upstate
1406  Karissa Antoine           =  +0.29      209  |   +0.42 1188 |   -0.13 1716 |   +3.68 1193 |  Siena
1407  Alexandra Cummins         =  +0.29      222  |   +0.74  948 |   -0.45 2076 |   +3.25 1228 |  UC San Diego
1408  Aolani Woldai             =  +0.29      235  |   -0.93 2407 |   +1.22  536 |   +2.88 1261 |  UTEP
1409  Zhen Craft                =  +0.29      142  |   +0.12 1449 |   +0.17 1415 |  +21.45  319 |  Tennessee
1410  Emma Pique                =  +0.29      112  |   -0.88 2372 |   +1.17  564 |  +16.23  486 |  Texas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Carrington Jones          =  +0.29      291  |   +0.43 1181 |   -0.14 1725 |  -14.97 2559 |  Southeast Mo. St.
1412  Giana Hoddinott           =  +0.29      152  |   -0.40 1938 |   +0.68  919 |   -1.23 1564 |  Rider
1413  Jaidyn Gunter             =  +0.28      138  |   -0.44 1980 |   +0.72  880 |   +7.09  914 |  Cincinnati
1414  Daisia Mitchell           =  +0.28      268  |   -1.44 2743 |   +1.72  305 |   -2.22 1646 |  App State
1415  NaTallia Urlacher         =  +0.28      227  |   -0.53 2060 |   +0.81  810 |   -9.09 2203 |  Saint Mary's (CA)
1416  Jorey Buwalda             =  +0.28      158  |   +0.57 1074 |   -0.29 1906 |   +0.52 1441 |  Green Bay
1417  Zoe Shaw                  =  +0.27      107  |   +0.50 1133 |   -0.22 1820 |  +11.50  645 |  UC Santa Barbara
1418  Savannah Stricker         =  +0.27      133  |   +0.09 1468 |   +0.18 1408 |   -3.03 1710 |  New Mexico
1419  Bailey Flavell            =  +0.27      305  |   +0.14 1426 |   +0.13 1465 |   -5.35 1909 |  Hawaii
1420  Lanaijha Johnson          =  +0.27      165  |   -0.20 1739 |   +0.47 1110 |   -4.73 1858 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Brecken Snotherly         =  +0.27      421  |   +0.69  984 |   -0.42 2050 |   +5.74 1023 |  High Point
1422  Hanna Medina Kajevic      =  +0.27      134  |   -1.38 2710 |   +1.64  335 |   +3.67 1195 |  Cleveland St.
1423  Taia McMechan             =  +0.27      176  |   +0.49 1138 |   -0.23 1827 |   -3.15 1724 |  Sacred Heart
1424  Zaniyah Williams          =  +0.26       97  |   -0.14 1671 |   +0.40 1180 |   +4.39 1133 |  Auburn
1425  Olivia Kulyk              =  +0.26      220  |   -0.81 2314 |   +1.07  628 |   +3.95 1172 |  Fordham
1426  Komari Booker             =  +0.26       96  |   +0.77  930 |   -0.51 2133 |   +0.70 1422 |  NIU
1427  Josie Gilvin              =  +0.26      262  |   +0.22 1362 |   +0.04 1564 |   -1.58 1598 |  Western Ky.
1428  Erica King                =  +0.26      235  |   +0.24 1341 |   +0.02 1581 |   -2.54 1672 |  Youngstown St.
1429  Ari Woodard               =  +0.26      275  |   +0.66 1005 |   -0.41 2035 |   -1.54 1593 |  Seton Hall
1430  Mia James                 =  +0.25      232  |   -0.05 1603 |   +0.30 1282 |   -3.98 1794 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Liv Collins               =  +0.25       96  |   +0.21 1369 |   +0.04 1557 |   -8.69 2176 |  Portland St.
1432  Crislyn Rose              =  +0.25      390  |   +1.15  683 |   -0.90 2476 |   -0.72 1529 |  Arkansas St.
1433  Taelar Felton             =  +0.25      141  |   +0.04 1517 |   +0.21 1382 |  -24.35 2947 |  Southern U.
1434  Stella Szabo              =  +0.25      232  |   +1.45  525 |   -1.20 2695 |   -7.31 2057 |  Pacific
1435  Nohealani Stores          =  +0.25      112  |   -0.89 2379 |   +1.14  580 |   +6.67  955 |  UC Irvine
1436  Ally Timm                 =  +0.24      393  |   +1.14  686 |   -0.90 2477 |   +3.94 1173 |  DePaul
1437  Taylah Murtagh            =  +0.24      225  |   -0.53 2066 |   +0.77  839 |   -2.37 1661 |  Manhattan
1438  Addison Rhodes            =  +0.24      219  |   +0.20 1380 |   +0.04 1563 |   +4.13 1157 |  Fairfield
1439  Mackenzie Shivers         =  +0.24      106  |   +0.05 1512 |   +0.19 1397 |   +7.69  873 |  Oregon St.
1440  Yanniah Boyd              =  +0.24      378  |   +0.97  779 |   -0.74 2335 |   -1.95 1628 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Alden Yergey              =  +0.23      179  |   +0.61 1037 |   -0.37 1989 |   +6.91  937 |  UMBC
1442  Carla Viegas              =  +0.23      347  |   +0.67 1003 |   -0.43 2058 |   +6.11  996 |  Duquesne
1443  Ella Ryan                 =  +0.23      142  |   -0.44 1983 |   +0.67  924 |  +17.70  440 |  Arizona St.
1444  Mariah Cross              =  +0.23      200  |   +0.45 1164 |   -0.22 1814 |   +1.20 1384 |  Temple
1445  Aurelie Vanderstraeten    =  +0.23      201  |   -0.16 1701 |   +0.39 1196 |   -2.70 1685 |  Bowling Green
1446  Kanija Daniel             =  +0.22      247  |   +0.14 1435 |   +0.09 1519 |  +15.70  500 |  Tulane
1447  Dionne Madjo              =  +0.22      211  |   +0.28 1299 |   -0.06 1650 |   +4.72 1100 |  San Diego St.
1448  Mackenzie Wright-Rawls    =  +0.22      258  |   -0.73 2249 |   +0.95  713 |   +5.22 1057 |  NJIT
1449  Aroa Mangas               =  +0.22      109  |   -0.53 2068 |   +0.75  858 |   -8.27 2140 |  South Alabama
1450  Nilah Rivera              =  +0.22       90  |   -0.01 1570 |   +0.23 1353 |   -3.91 1792 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Alisha Murray             =  +0.22      190  |   -0.98 2444 |   +1.20  552 |  -13.97 2507 |  Alabama A&M
1452  Evelyn McKnight           =  +0.22      237  |   +0.33 1272 |   -0.11 1693 |   -2.91 1703 |  Youngstown St.
1453  Mary-Kate Tshibuabua      =  +0.22      281  |   +1.02  754 |   -0.80 2390 |   +4.13 1155 |  George Mason
1454  Amaya Redd                =  +0.22      231  |   -0.97 2443 |   +1.19  556 |   +1.90 1327 |  Tennessee Tech
1455  Avery Waddington          =  +0.22      249  |   +0.36 1240 |   -0.15 1731 |   -7.74 2093 |  Montana
1456  Zoli Khalil               =  +0.21      217  |   -0.07 1624 |   +0.28 1299 |   -3.76 1778 |  Towson
1457  Gabby Wilke               =  +0.21      188  |   -0.49 2035 |   +0.70  897 |   -5.02 1879 |  Loyola Chicago
1458  Mia Galbraith             =  +0.21      204  |   +0.45 1165 |   -0.24 1837 |   -3.57 1758 |  Northern Colo.
1459  Riana Callihan            =  +0.21       93  |   -0.07 1626 |   +0.28 1303 |   -8.37 2155 |  Troy
1460  Noelle Anthon             =  +0.21       97  |   -0.15 1683 |   +0.36 1227 |  +11.02  672 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Sidney Quinn              =  +0.21       93  |   -0.16 1694 |   +0.36 1220 |   -2.66 1680 |  Navy
1462  Jordan Jones              =  +0.21      145  |   -0.40 1946 |   +0.61  974 |   +5.94 1008 |  Florida
1463  Rayne Wright              =  +0.21      197  |   +1.66  437 |   -1.46 2833 |   +9.13  782 |  Richmond
1464  Natalie Ramsey            =  +0.20      105  |   -0.55 2082 |   +0.74  869 |   +5.15 1061 |  South Dakota
1465  Lina Falk                 =  +0.20      302  |   -0.41 1960 |   +0.61  972 |   +2.24 1298 |  Pepperdine
1466  Aniyah Riddell            =  +0.19      124  |   +0.71  968 |   -0.52 2143 |   +8.37  828 |  Idaho
1467  Olivia Rodrigues          =  +0.19      254  |   -0.28 1810 |   +0.47 1114 |   -4.11 1811 |  Providence
1468  Morgan Sieper             =  +0.19      320  |   +0.01 1553 |   +0.18 1404 |   -2.00 1631 |  Tennessee Tech
1469  Jacei Denley              =  +0.19      253  |   -0.38 1925 |   +0.57 1008 |   -3.23 1731 |  Lamar University
1470  Megan Hollingsworth       =  +0.19      329  |   -0.61 2134 |   +0.80  814 |   +4.20 1150 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Taryn Campbell            =  +0.19      275  |   +0.68  994 |   -0.49 2117 |   -8.29 2147 |  Central Conn. St.
1472  Brynn Lusby               =  +0.19      119  |   -0.24 1773 |   +0.43 1150 |   -3.99 1796 |  North Ala.
1473  Maggie Cavanaugh          =  +0.19      369  |   -0.32 1855 |   +0.50 1075 |   +4.57 1116 |  New Hampshire
1474  Shelby Bowman             =  +0.19      189  |   +0.01 1550 |   +0.18 1410 |   -2.49 1670 |  Western Ill.
1475  Jayla Hearp               =  +0.18      263  |   +0.53 1108 |   -0.35 1964 |   -2.71 1686 |  East Carolina
1476  Ruke Ogbevire             =  +0.18      100  |   +0.04 1527 |   +0.15 1440 |   -3.65 1765 |  Sam Houston
1477  Melissa Odom              =  +0.18      143  |   +0.44 1170 |   -0.26 1863 |  +12.52  604 |  Florida St.
1478  Jada Gay                  =  +0.18      203  |   -0.64 2161 |   +0.82  791 |   +8.14  842 |  Southern Miss.
1479  Lilli Barnes              =  +0.18      294  |   +0.80  902 |   -0.62 2244 |   -5.16 1887 |  Ball St.
1480  Emma Lizotte              =  +0.18       97  |   -0.40 1952 |   +0.58  997 |   -0.53 1518 |  Holy Cross


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Makena Christian          =  +0.17      157  |   +0.28 1294 |   -0.11 1694 |  +18.82  408 |  Minnesota
1482  Brooklyn Hall             =  +0.17      275  |   +0.35 1248 |   -0.18 1768 |   +3.35 1218 |  Marquette
1483  Bailey Tabeling           =  +0.17      254  |   +0.12 1452 |   +0.05 1551 |   -2.96 1706 |  Ohio
1484  Saniya Jones              =  +0.17       90  |   +0.34 1256 |   -0.17 1749 |   -0.86 1541 |  Howard
1485  D'Myjah Bolds             =  +0.16      362  |   +1.72  416 |   -1.56 2884 |   +3.21 1234 |  Saint Louis
1486  Angeliki Ziaka            =  +0.16      305  |   -0.62 2139 |   +0.78  831 |   +0.29 1462 |  UC Davis
1487  Blayke Brackens           =  +0.16      134  |   -0.38 1919 |   +0.54 1048 |   -6.48 2000 |  East Texas A&M
1488  Isabella Casey            =  +0.16      207  |   +1.11  703 |   -0.95 2520 |   +1.96 1322 |  Bucknell
1489  Danni Scully              =  +0.16      144  |   +0.97  782 |   -0.81 2400 |   +0.50 1445 |  Ohio
1490  KaMyra Barber             =  +0.16      204  |   -0.27 1805 |   +0.43 1156 |   +0.76 1415 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Ritorya Tamilo            =  +0.15      265  |   -0.15 1691 |   +0.31 1274 |   -6.03 1960 |  Hawaii
1492  Julia Wilson              =  +0.15      114  |   +1.21  651 |   -1.06 2612 |   +4.58 1115 |  Gonzaga
1493  Joy Madison-Key           =  +0.15      285  |   -0.30 1834 |   +0.45 1125 |  +10.73  687 |  Louisiana Tech
1494  Paula Tirado              =  +0.15       96  |   +0.01 1549 |   +0.14 1445 |   +8.37  829 |  San Francisco
1495  Jahzara Green             =  +0.15       93  |   -0.61 2133 |   +0.76  851 |   -5.28 1905 |  Saint Joseph's
1496  Zeryhia Aokuso            =  +0.15      232  |   +0.50 1128 |   -0.35 1970 |   +2.40 1285 |  Gonzaga
1497  Mari Milton               =  +0.15      388  |   +0.06 1494 |   +0.08 1522 |   +0.14 1476 |  Wichita St.
1498  Myriam Traore             =  +0.15      238  |   -0.45 1999 |   +0.60  978 |   -0.23 1497 |  Robert Morris
1499  Whitney Stafford          =  +0.15      287  |   +0.02 1541 |   +0.13 1464 |  -11.30 2355 |  Kent St.
1500  Lily Graves               =  +0.15      141  |   -0.62 2143 |   +0.77  847 |   -9.09 2202 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Aleah Snead               =  +0.14      233  |   +0.26 1313 |   -0.12 1710 |   -5.20 1890 |  Saint Joseph's
1502  Sydney Bass               =  +0.14      230  |   -0.44 1981 |   +0.58 1000 |   -2.64 1679 |  Loyola Maryland
1503  Maggie Taylor             =  +0.14      121  |   -0.19 1725 |   +0.32 1259 |   -5.50 1922 |  Drake
1504  Kya Smith                 =  +0.14      297  |   -0.19 1730 |   +0.33 1254 |   +1.64 1351 |  Army West Point
1505  Sania Richardson          =  +0.13      247  |   -0.96 2429 |   +1.09  609 |   +5.54 1038 |  Auburn
1506  Madison Huhn              =  +0.13      114  |   +0.74  952 |   -0.61 2225 |  -13.64 2491 |  UTRGV
1507  Apostolia Zormpala        =  +0.13       98  |   +1.09  714 |   -0.96 2529 |   -3.59 1761 |  UTEP
1508  Izzy McPherson            =  +0.13      310  |   -0.63 2152 |   +0.76  855 |   +6.53  965 |  Chattanooga
1509  Julia Leach               =  +0.12      216  |   -1.00 2464 |   +1.12  590 |   +2.25 1297 |  Air Force
1510  Hannah Robbins            =  +0.12      264  |   -0.05 1606 |   +0.17 1413 |   -0.52 1517 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Emma Zuccon               =  +0.12      184  |   +0.62 1027 |   -0.50 2127 |   -6.87 2029 |  UAlbany
1512  Carletta Bennett          =  +0.12      316  |   +0.42 1184 |   -0.30 1924 |   -1.18 1563 |  Binghamton
1513  Jayla Constant            =  +0.12      308  |   -0.04 1598 |   +0.16 1430 |   -3.41 1744 |  UNLV
1514  Macie Taylor              =  +0.12      335  |   +0.74  950 |   -0.62 2239 |   -0.07 1490 |  Cleveland St.
1515  Lizzie Holder             =  +0.12      208  |   +0.23 1346 |   -0.12 1702 |   -6.60 2009 |  Navy
1516  Johanna Flores            =  +0.12      182  |   -0.15 1680 |   +0.26 1316 |   -3.43 1747 |  Iona
1517  Julianna Almeida          =  +0.11      312  |   +1.67  434 |   -1.56 2885 |   -5.12 1885 |  Navy
1518  Tiani Ellison             =  +0.11      171  |   +0.18 1393 |   -0.06 1658 |   -4.71 1855 |  Central Ark.
1519  Jim'Miyah Branton         =  +0.11      244  |   -0.46 2007 |   +0.57 1010 |   +5.85 1013 |  Austin Peay
1520  Aliyah Green              =  +0.11      156  |   -0.44 1984 |   +0.55 1033 |   -8.66 2174 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Sienna Dauer              =  +0.11      196  |   -0.69 2224 |   +0.80  817 |   +7.60  881 |  UNCW
1522  Cloe Vecina               =  +0.11      314  |   +0.65 1014 |   -0.54 2169 |   +3.67 1194 |  Yale
1523  Destiny Lewis             =  +0.10      101  |   -0.35 1894 |   +0.46 1119 |  -19.27 2754 |  Grambling
1524  Aryelle Stevens           =  +0.10      208  |   +0.73  959 |   -0.62 2245 |  -11.28 2352 |  Georgia St.
1525  Alana Rouser              =  +0.10      161  |   +0.11 1456 |   -0.01 1615 |   +0.28 1464 |  Charlotte
1526  Jestiny Dixon             =  +0.10      195  |   -1.40 2723 |   +1.50  399 |  -26.73 3007 |  Southern U.
1527  Kennedy Lee               =  +0.10      192  |   -0.57 2103 |   +0.67  927 |   +2.08 1314 |  San Diego St.
1528  Gabby Mundy               =  +0.09      148  |   +0.39 1222 |   -0.29 1908 |   -5.40 1914 |  Wofford
1529  Kennedy Younkin           =  +0.09      176  |   -1.38 2712 |   +1.47  413 |  -14.87 2551 |  Northern Ky.
1530  Ema Rychtecka             =  +0.09      175  |   +0.88  848 |   -0.79 2374 |   -2.06 1637 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Hayven Smith              =  +0.09      219  |   +0.71  969 |   -0.62 2237 |   -1.25 1566 |  Western Ky.
1532  Kyndal Graham             =  +0.09      161  |   +0.18 1395 |   -0.09 1675 |   -0.13 1492 |  North Texas
1533  Jahda Denis               =  +0.08      417  |   +1.41  549 |   -1.32 2767 |   +2.87 1263 |  Saint Louis
1534  Miriam Diala              =  +0.08      108  |   +1.43  533 |   -1.35 2779 |   -1.86 1621 |  Toledo
1535  Helena Danielewicz        =  +0.08      220  |   +0.42 1187 |   -0.34 1958 |   +6.81  947 |  Wake Forest
1536  Madison Eddings           =  +0.08      130  |   -0.21 1743 |   +0.29 1296 |   -8.50 2163 |  Jackson St.
1537  Jada Graves               =  +0.08      162  |   -1.11 2537 |   +1.19  557 |   -5.65 1933 |  Lamar University
1538  Mahogany Chandler-Roberts =  +0.08      460  |   +1.28  619 |   -1.21 2701 |   +7.55  885 |  UCF
1539  Marta Moscarella          =  +0.08      161  |   +0.81  899 |   -0.73 2330 |   +3.72 1190 |  Xavier
1540  Elise Horne               =  +0.07      106  |   +0.48 1146 |   -0.41 2028 |  -13.15 2467 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Georgia Simonsen          =  +0.07      257  |   -0.80 2307 |   +0.88  756 |   -4.80 1861 |  Radford
1542  Elizabeth Lavoie          =  +0.07      172  |   +0.09 1470 |   -0.02 1623 |   +2.76 1273 |  New Hampshire
1543  Nevaeh Scott              =  +0.06      278  |   +0.11 1455 |   -0.05 1649 |   -2.35 1660 |  ULM
1544  D'Asia Thomas-Harris      =  +0.06      231  |   -0.34 1876 |   +0.40 1181 |   +9.77  740 |  Arkansas
1545  Mari Miller               =  +0.06       91  |   -0.24 1767 |   +0.30 1285 |   +2.96 1250 |  UAB
1546  Jorah Eppley              =  +0.05      274  |   +0.56 1075 |   -0.51 2137 |  -12.61 2433 |  Stetson
1547  Olivia Brown              =  +0.05      248  |   +0.80  907 |   -0.75 2344 |  -11.30 2357 |  Wright St.
1548  Kiara Croskey             =  +0.05      254  |   -1.24 2633 |   +1.29  501 |   +5.92 1011 |  Austin Peay
1549  Taja Bennett              =  +0.05      108  |   +0.06 1503 |   -0.01 1610 |   -2.33 1658 |  SFA
1550  Maren Schmotzer           =  +0.04      179  |   -0.79 2286 |   +0.83  783 |  -11.31 2358 |  UNI


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Kya Hurt                  =  +0.04      131  |   +0.66 1010 |   -0.62 2238 |   +9.77  741 |  UCF
1552  Savannah Scott            =  +0.04      104  |   +0.29 1291 |   -0.25 1846 |   +5.41 1045 |  Auburn
1553  Kassidy Thompson          =  +0.04      210  |   -0.25 1783 |   +0.29 1286 |   +5.10 1064 |  New Hampshire
1554  Jasmine Nivar             =  +0.04      172  |   -0.30 1838 |   +0.35 1231 |   +9.05  787 |  Florida St.
1555  Justice Zimmerman         =  +0.04      122  |   -0.63 2150 |   +0.67  930 |   +5.73 1024 |  Western Caro.
1556  Kamille Brown             =  +0.04      238  |   +0.67  995 |   -0.63 2253 |   -1.50 1588 |  Western Ky.
1557  Summah Hanson             =  +0.04      184  |   -0.93 2410 |   +0.97  692 |   +3.99 1167 |  UC Irvine
1558  Inés Sotelo Míguez        =  +0.04      391  |   -0.22 1756 |   +0.26 1326 |   -5.51 1923 |  Stanford
1559  Jordan Barnes             =  +0.04      104  |   +0.44 1175 |   -0.40 2022 |   -1.06 1554 |  Rider
1560  Brynn Smith               =  +0.03      127  |   -0.13 1669 |   +0.17 1416 |   +6.93  932 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Chloe Vasquez             =  +0.03      348  |   -0.10 1649 |   +0.14 1449 |   -0.04 1488 |  Iona
1562  Talasia Thomas            =  +0.03      165  |   -0.13 1663 |   +0.16 1429 |   -8.84 2186 |  Kansas City
1563  Claudia Lazaro            =  +0.03      235  |   -0.35 1891 |   +0.39 1198 |   -5.24 1899 |  New Haven
1564  Desireck Nieves           =  +0.03      300  |   -0.42 1964 |   +0.45 1136 |  -12.82 2444 |  Stetson
1565  Quinn Eubank              =  +0.02      321  |   -0.14 1677 |   +0.16 1424 |   -6.91 2032 |  Belmont
1566  Jaety Mandaquit           =  +0.02      153  |   -0.23 1766 |   +0.25 1335 |   +3.70 1192 |  Sacramento St.
1567  Justine Mouyokolo         =  +0.02      130  |   +0.27 1304 |   -0.26 1856 |   +5.06 1071 |  New Mexico St.
1568  Joniyah Bland-Fitzpatrick =  +0.02      274  |   +0.54 1101 |   -0.52 2150 |   -1.34 1570 |  Bowling Green
1569  Helen Holley              =  +0.02      166  |   -0.01 1575 |   +0.03 1570 |   -7.41 2061 |  Ball St.
1570  Eanae Dagons              =  +0.01      279  |   -0.53 2067 |   +0.54 1040 |   -1.03 1552 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Madison Lepley            =  +0.01      136  |   -0.36 1903 |   +0.37 1207 |   -3.46 1749 |  Purdue Fort Wayne
1572  Clearia Peterson          =  +0.01      153  |   -0.98 2450 |   +0.99  680 |   +5.67 1028 |  Austin Peay
1573  Kate Holmquist            =  +0.00      112  |   -0.70 2230 |   +0.70  899 |   -6.29 1983 |  Montana
1574  Rosa Smith                =  +0.00      211  |   -0.56 2092 |   +0.56 1014 |   +3.61 1199 |  UC San Diego
1575  Karina Gordon             =  -0.00      247  |   +0.53 1107 |   -0.54 2162 |   -2.77 1692 |  FGCU
1576  Jasmynne Gibson           =  -0.00      227  |   +0.33 1270 |   -0.33 1949 |   +9.02  788 |  UCF
1577  Rezia Castillo            =  -0.00      263  |   -0.34 1878 |   +0.34 1242 |   -5.47 1918 |  East Texas A&M
1578  Lexi Carlsen              =  -0.01      236  |   +0.87  849 |   -0.88 2460 |   -4.46 1835 |  Drake
1579  Mary Copple               =  -0.01      111  |   -1.31 2678 |   +1.30  494 |   -6.07 1967 |  Canisius
1580  Chloe Oliver              =  -0.01      304  |   +0.97  783 |   -0.97 2540 |   -0.32 1501 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  CJ Wilson                 =  -0.01      305  |   -0.30 1830 |   +0.29 1292 |   -8.98 2196 |  South Alabama
1582  Ave Odegard               =  -0.01      142  |   +0.34 1260 |   -0.35 1962 |  -10.23 2282 |  Saint Mary's (CA)
1583  Denza Allen               =  -0.01      235  |   +0.22 1360 |   -0.24 1835 |   -7.44 2065 |  Valparaiso
1584  Izzy Pugh                 =  -0.02      250  |   +0.63 1024 |   -0.64 2258 |   -4.51 1840 |  Milwaukee
1585  Mariah Sain               =  -0.02      287  |   -0.63 2158 |   +0.61  969 |   +0.94 1402 |  Charlotte
1586  Markayla Holland          =  -0.02      345  |   -0.79 2288 |   +0.76  848 |   +2.04 1317 |  Ga. Southern
1587  Lili Harrison             =  -0.02      125  |   -0.68 2210 |   +0.65  939 |   -0.34 1503 |  Wichita St.
1588  Magda Freire              =  -0.03      173  |   +0.43 1178 |   -0.46 2083 |   -1.96 1629 |  Dartmouth
1589  Isla Juffermans           =  -0.03      234  |   -0.16 1698 |   +0.13 1456 |   -4.63 1851 |  Col. of Charleston
1590  Maria Sánchez Pitarch     =  -0.03      299  |   -0.04 1593 |   +0.01 1598 |   -6.26 1979 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Maeva GAUFFRENET          =  -0.03      157  |   -0.27 1808 |   +0.25 1341 |   +1.49 1361 |  Idaho St.
1592  Taliah Cornish            =  -0.03      105  |   +0.01 1551 |   -0.04 1636 |   +1.43 1364 |  Charlotte
1593  Shay Shippen              =  -0.03      178  |   +0.15 1415 |   -0.18 1769 |   -7.61 2081 |  Montana
1594  Dayana Mendes             =  -0.03      172  |   +0.16 1404 |   -0.20 1780 |  +14.18  551 |  Miami (FL)
1595  Khadee Hession            =  -0.03      231  |   -0.06 1620 |   +0.03 1569 |  +14.04  554 |  Tulane
1596  Sumayah Sugapong          =  -0.03      340  |   +0.47 1155 |   -0.50 2122 |   +6.05 1003 |  Arizona
1597  Kimora Jenkins            =  -0.04      105  |   +0.14 1436 |   -0.17 1752 |   -2.91 1704 |  Mercer
1598  Wilma Tuomi               =  -0.04      259  |   -0.22 1757 |   +0.18 1400 |   +0.74 1418 |  Iona
1599  Ellie Richardson          =  -0.04      259  |   +0.34 1251 |   -0.38 1999 |   +5.08 1068 |  Western Caro.
1600  Nyla McFadden             =  -0.04      212  |   +0.05 1508 |   -0.09 1678 |   +7.62  876 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Zoe Shanahan              =  -0.04      112  |   -0.15 1688 |   +0.11 1479 |   +0.54 1438 |  Pepperdine
1602  Rylee Bess                =  -0.04      326  |   -1.29 2662 |   +1.25  514 |   +4.85 1087 |  High Point
1603  Savannah White            =  -0.04      281  |   -0.28 1815 |   +0.24 1348 |  -13.75 2494 |  Penn St.
1604  Maja Rohkohl              =  -0.04      142  |   +0.08 1485 |   -0.12 1701 |   +7.35  903 |  Duquesne
1605  Brianna Byars             =  -0.04      424  |   +0.82  888 |   -0.86 2450 |   +3.20 1235 |  Georgetown
1606  Celeste Harper            =  -0.05      216  |   -0.15 1689 |   +0.11 1488 |   -1.64 1605 |  Manhattan
1607  Frances Ulysse            =  -0.05      205  |   +1.21  649 |   -1.26 2737 |   -1.75 1612 |  Delaware
1608  Yirsy Quéliz              =  -0.05      271  |   -0.68 2211 |   +0.63  959 |   -0.77 1532 |  Northeastern
1609  Ciniya Moore              =  -0.05      249  |   +0.75  937 |   -0.80 2393 |   +3.53 1205 |  Yale
1610  Miyah Brown               =  -0.05      307  |   +0.24 1336 |   -0.29 1912 |   +6.43  974 |  UIC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Haven Joseph              =  -0.05      185  |   -0.65 2176 |   +0.60  977 |  -13.71 2492 |  Oral Roberts
1612  Sarah Taub                =  -0.05       92  |   -0.80 2300 |   +0.74  867 |  -10.10 2273 |  McNeese
1613  Mikayla Johnson           =  -0.06      150  |   +0.75  939 |   -0.80 2391 |  +10.40  707 |  UCF
1614  Gabby Reynolds            =  -0.06      298  |   +0.35 1247 |   -0.41 2033 |   +3.24 1231 |  George Washington
1615  Mason Quinn               =  -0.06      290  |   +1.02  751 |   -1.08 2628 |   +0.55 1436 |  Boise St.
1616  Elizabeth Gentry          =  -0.06      259  |   -1.68 2871 |   +1.61  348 |   -2.28 1653 |  Utah Valley
1617  Aidan Langley             =  -0.06      226  |   -0.20 1735 |   +0.13 1453 |   -3.40 1743 |  Loyola Maryland
1618  N'na Konate               =  -0.06      148  |   -0.05 1607 |   -0.01 1614 |   +3.18 1238 |  George Washington
1619  Mia Hammonds              =  -0.06      270  |   -0.61 2130 |   +0.54 1043 |   -5.36 1910 |  UTSA
1620  Ava Zediker               =  -0.06      371  |   +0.85  870 |   -0.91 2489 |   -2.24 1647 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Aubrie Kierscht           =  -0.06      198  |   -0.50 2042 |   +0.44 1142 |   +2.80 1268 |  USC Upstate
1622  SaBreya Monsanto          =  -0.06      155  |   -1.16 2575 |   +1.10  608 |   -0.40 1509 |  ETSU
1623  Anja Ekstrom              =  -0.07      162  |   +1.04  740 |   -1.10 2642 |   -9.12 2205 |  McNeese
1624  Opal Bird                 =  -0.07      329  |   -0.14 1678 |   +0.08 1527 |   +5.36 1047 |  Wake Forest
1625  Stacy Chovino             =  -0.07      255  |   -0.29 1827 |   +0.23 1360 |   +4.71 1101 |  New Mexico St.
1626  Silvia Gonzalez           =  -0.07      270  |   +0.86  860 |   -0.93 2495 |   +0.71 1420 |  Cleveland St.
1627  Amina Gray                =  -0.07      375  |   -0.60 2122 |   +0.53 1059 |   -1.10 1558 |  Arkansas St.
1628  Sophia Loden              =  -0.07      223  |   +0.60 1040 |   -0.68 2280 |  -11.68 2379 |  Southern Ind.
1629  Cambree Blackham          =  -0.07      297  |   -0.99 2456 |   +0.91  733 |   -3.69 1768 |  Utah Valley
1630  Mary Gibbons              =  -0.08      278  |   -0.23 1759 |   +0.15 1442 |   -6.40 1993 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Caia Rose                 =  -0.08      184  |   -0.34 1874 |   +0.25 1331 |  +10.95  675 |  Wisconsin
1632  Lucia Navarro             =  -0.09      155  |   -0.54 2073 |   +0.45 1126 |   -7.51 2073 |  Tarleton St.
1633  Madilyn Dogs              =  -0.09      271  |   -1.12 2544 |   +1.03  646 |   +3.39 1214 |  NJIT
1634  Hilary Fuller             =  -0.09      127  |   -0.63 2151 |   +0.53 1050 |   +8.47  821 |  Oregon
1635  Carsyn Swaney             =  -0.10      170  |   -0.12 1660 |   +0.03 1572 |   -3.45 1748 |  Middle Tenn.
1636  Emma Najjuma              =  -0.10      146  |   -0.05 1614 |   -0.05 1645 |   +2.69 1275 |  Santa Clara
1637  Caylee Simpson            =  -0.10      153  |   -0.69 2220 |   +0.59  989 |  -10.40 2290 |  Alabama St.
1638  Nevaeh Lucious            =  -0.10      197  |   -0.92 2391 |   +0.81  801 |   +3.19 1237 |  Missouri St.
1639  Deja Evans                =  -0.10      241  |   +0.15 1417 |   -0.26 1857 |   -5.86 1948 |  Saint Joseph's
1640  Karma Wynn                =  -0.10      181  |   -0.33 1860 |   +0.22 1362 |  -12.19 2407 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Maria Messling            =  -0.10      188  |   +0.11 1454 |   -0.22 1808 |   -1.82 1615 |  Western Ill.
1642  Abby Jegede               =  -0.11      228  |   -0.93 2409 |   +0.82  790 |   -3.43 1746 |  Col. of Charleston
1643  Ellery Minch              =  -0.11      118  |   +0.16 1414 |   -0.27 1874 |   -3.37 1741 |  Western Ky.
1644  Princess Moody            =  -0.11      349  |   -1.78 2918 |   +1.67  328 |   -5.04 1882 |  Providence
1645  Colleen Phiri             =  -0.11      283  |   -0.81 2320 |   +0.70  901 |   -3.98 1795 |  Holy Cross
1646  Kat Righeimer             =  -0.12      155  |   +2.36  236 |   -2.47 3124 |   +1.85 1332 |  Northwestern
1647  Naia Tanuvasa             =  -0.12      211  |   -0.37 1913 |   +0.26 1328 |   -1.86 1620 |  Utah Valley
1648  Toni Smith                =  -0.12       95  |   +0.56 1079 |   -0.68 2285 |   -5.94 1955 |  American
1649  Logan Luebbers Palmer     =  -0.12      217  |   +0.06 1502 |   -0.18 1765 |   -5.48 1920 |  Radford
1650  Kirstine Munk             =  -0.12      195  |   -0.56 2087 |   +0.43 1145 |  -12.51 2422 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Anna Habra                =  -0.12      289  |   -0.90 2380 |   +0.78  835 |   -9.30 2220 |  Eastern Mich.
1652  Francesca Schiro          =  -0.12      363  |   +0.10 1464 |   -0.22 1818 |   +0.20 1466 |  Siena
1653  Valencia Fontenelle-Posso =  -0.12      251  |   -0.26 1797 |   +0.14 1446 |  -13.57 2486 |  McNeese
1654  Elyse Mitchell            =  -0.13      186  |   -0.40 1948 |   +0.28 1306 |  -11.36 2361 |  CSU Bakersfield
1655  Laura Silva               =  -0.13      257  |   -1.20 2608 |   +1.07  624 |   -6.49 2001 |  Winthrop
1656  Isabel Joao               =  -0.13      288  |   -0.97 2442 |   +0.84  776 |   +0.79 1413 |  UTEP
1657  Jada Williams             =  -0.13      193  |   +0.27 1310 |   -0.40 2016 |   -7.90 2107 |  Milwaukee
1658  Meghan Gentile            =  -0.13      264  |   +0.46 1157 |   -0.60 2214 |   +0.66 1428 |  West Ga.
1659  Evelyn Shane              =  -0.13      255  |   +1.30  608 |   -1.44 2824 |   +1.87 1328 |  Saint Louis
1660  Tierney Kelsey            =  -0.14      315  |   +0.89  843 |   -1.02 2589 |   +2.88 1258 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Morgan Borgstadt          =  -0.14      228  |   -1.82 2944 |   +1.68  316 |   -6.11 1968 |  UIW
1662  Abigail Holtman           =  -0.14      281  |   -0.52 2058 |   +0.39 1195 |   +1.92 1324 |  Mercer
1663  Aiyanna Perkins           =  -0.14      277  |   -0.64 2166 |   +0.51 1073 |   -0.35 1504 |  Massachusetts
1664  Katlin Kangur             =  -0.14       93  |   +0.37 1236 |   -0.50 2129 |   +5.60 1034 |  Idaho
1665  Olivia McGhee             =  -0.14      173  |   -0.30 1837 |   +0.16 1426 |   +6.31  980 |  Virginia
1666  Mar'Cyah Willis           =  -0.14       89  |   +0.06 1506 |   -0.20 1781 |  -10.50 2297 |  Sam Houston
1667  Jenna Villa               =  -0.14      321  |   +0.28 1301 |   -0.42 2049 |   +0.05 1482 |  Oregon St.
1668  Brenna Burk               =  -0.14      268  |   -0.51 2051 |   +0.37 1211 |  -11.42 2364 |  Little Rock
1669  Jaelynn Housey            =  -0.14      274  |   -0.62 2142 |   +0.48 1100 |   -5.28 1904 |  Fla. Atlantic
1670  Audrey Shindelar          =  -0.15      223  |   +0.43 1183 |   -0.57 2189 |   -4.85 1869 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Madison Roman             =  -0.15      325  |   +0.25 1333 |   -0.39 2011 |   -0.88 1543 |  UAlbany
1672  Liz Freihofer             =  -0.15      356  |   -0.45 1992 |   +0.30 1278 |   +0.39 1454 |  Eastern Ky.
1673  Claire Sheppard           =  -0.15      176  |   -0.15 1686 |   +0.00 1603 |   -4.72 1857 |  South Dakota St.
1674  Peyton Hill               =  -0.15      346  |   +0.74  945 |   -0.89 2470 |  -10.67 2308 |  Eastern Mich.
1675  Emma Hart                 =  -0.15      173  |   -0.82 2326 |   +0.67  923 |  -13.83 2501 |  Denver
1676  Kamryn Mafua              =  -0.15       92  |   +0.57 1070 |   -0.72 2319 |   +6.51  966 |  Utah
1677  Maya Thompson             =  -0.15      132  |   +1.82  388 |   -1.97 3024 |   -6.27 1981 |  New Mexico
1678  Cheyanne Kemp             =  -0.15      168  |   +0.16 1410 |   -0.31 1931 |   -3.94 1793 |  Central Ark.
1679  Maya Linton               =  -0.16      123  |   -0.24 1776 |   +0.09 1510 |   -4.90 1873 |  UTSA
1680  Skyla Tuthill             =  -0.16      310  |   +0.32 1276 |   -0.48 2107 |   -6.15 1971 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Jala Wilson               =  -0.16      223  |   -0.63 2154 |   +0.47 1107 |   +1.23 1381 |  Mercer
1682  Courtney Smith            =  -0.16      175  |   +0.13 1442 |   -0.29 1913 |   -9.24 2215 |  Morehead St.
1683  Paula Lopez               =  -0.17      432  |   +0.07 1492 |   -0.23 1829 |   -1.32 1568 |  Detroit Mercy
1684  Myah Hazelton             =  -0.17      145  |   -1.09 2518 |   +0.92  725 |  +11.47  647 |  Rice
1685  Maayan Cohen              =  -0.17      221  |   +0.01 1548 |   -0.18 1764 |   +2.92 1255 |  Middle Tenn.
1686  Alexis Eberz              =  -0.17      211  |   +0.86  858 |   -1.03 2595 |   -1.72 1611 |  Villanova
1687  Eleecia Carter            =  -0.17      226  |   +0.41 1196 |   -0.58 2199 |   +0.33 1459 |  UAB
1688  Kobi Barnes               =  -0.17      214  |   +1.28  618 |   -1.46 2834 |   +0.93 1404 |  West Ga.
1689  Klarissa Goode            =  -0.18      135  |   +0.79  913 |   -0.97 2531 |   -3.35 1739 |  Binghamton
1690  Sydney Mobley             =  -0.18      178  |   -0.21 1749 |   +0.03 1568 |  +15.11  518 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Nicole Steiner            =  -0.18      174  |   +0.14 1433 |   -0.32 1939 |   +4.97 1081 |  UC Santa Barbara
1692  Precious Omoshola         =  -0.18      184  |   -0.01 1568 |   -0.17 1750 |   +2.96 1251 |  Fordham
1693  Aliya McIver              =  -0.19      269  |   -0.74 2257 |   +0.55 1031 |   -3.50 1754 |  Rider
1694  Kiaya Davis               =  -0.19      156  |   +0.64 1017 |   -0.82 2413 |  -10.98 2328 |  Campbell
1695  Keelie O'Hollaren         =  -0.19      326  |   -0.05 1608 |   -0.13 1721 |   +1.65 1350 |  Air Force
1696  Oralye Kiefer             =  -0.19      240  |   -0.08 1634 |   -0.10 1690 |   -6.69 2018 |  Sacred Heart
1697  Ana Beatriz Passos Alves  =  -0.19       92  |   +0.11 1453 |   -0.30 1922 |   +9.27  774 |  Idaho
1698  Miya Giles-Jones          =  -0.19      156  |   -0.08 1635 |   -0.11 1692 |  -10.03 2269 |  Florida A&M
1699  Mallory McQuietor         =  -0.19      239  |   +0.06 1495 |   -0.25 1851 |  -11.16 2346 |  Denver
1700  Angel Jones               =  -0.19      279  |   -1.53 2796 |   +1.34  474 |   -2.19 1644 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Xai Whitfield             =  -0.19      239  |   -0.28 1811 |   +0.09 1520 |   -1.61 1603 |  Middle Tenn.
1702  Felicia Jacobs            =  -0.19      182  |   -1.44 2739 |   +1.24  519 |   -2.41 1666 |  Hofstra
1703  Chelsy Singleton          =  -0.19      160  |   -0.74 2258 |   +0.55 1030 |   -8.59 2167 |  A&M-Corpus Christi
1704  Jaidyn Harper             =  -0.19      116  |   -0.74 2256 |   +0.54 1041 |   +2.30 1291 |  ETSU
1705  Jada Kennedy              =  -0.19      139  |   +0.76  933 |   -0.95 2515 |   +3.46 1212 |  Portland
1706  Aubree Hupp               =  -0.20      269  |   +0.09 1475 |   -0.28 1902 |   -6.34 1989 |  Canisius
1707  Samantha Serrano          =  -0.20      158  |   -0.76 2267 |   +0.56 1022 |   -8.70 2177 |  East Texas A&M
1708  Katka Sediva              =  -0.20       97  |   -0.42 1963 |   +0.21 1371 |   +8.54  816 |  Purdue
1709  Norah Clark               =  -0.20      287  |   -0.58 2108 |   +0.38 1205 |  -10.47 2295 |  Wyoming
1710  Kennedy Hall              =  -0.21       98  |   -0.37 1914 |   +0.17 1420 |   -7.12 2041 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Eva Bradshaw              =  -0.21      108  |   +0.23 1347 |   -0.44 2068 |   -7.15 2043 |  Stetson
1712  Ny'Keria Flowers          =  -0.21      133  |   +0.25 1334 |   -0.45 2079 |   -7.57 2078 |  Alabama St.
1713  Averi Aaron               =  -0.21      287  |   -0.03 1591 |   -0.18 1758 |   +6.82  944 |  Purdue
1714  Bailey Hape               =  -0.21      141  |   -0.80 2302 |   +0.59  993 |  -13.05 2459 |  Samford
1715  Holland Harris            =  -0.22      145  |   -0.76 2265 |   +0.54 1047 |  +10.35  710 |  Clemson
1716  Mary Carden               =  -0.22       92  |   -0.17 1714 |   -0.05 1646 |   +1.67 1349 |  Cincinnati
1717  Emma Zuniga               =  -0.22      232  |   +0.85  863 |   -1.08 2626 |  -11.89 2388 |  Portland St.
1718  Braxcynn Baker            =  -0.23      318  |   -0.67 2197 |   +0.44 1137 |   +4.42 1128 |  Southern Ill.
1719  Caitlin Frost             =  -0.23      191  |   -0.10 1642 |   -0.13 1717 |   +1.86 1330 |  Stony Brook
1720  Kyra Perkins              =  -0.23      215  |   +0.17 1400 |   -0.39 2013 |   +2.67 1276 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Kyraha Parnell            =  -0.23      125  |   +0.16 1405 |   -0.39 2009 |   +7.06  918 |  Furman
1722  Naomi Benson              =  -0.23      126  |   -0.37 1911 |   +0.14 1443 |   +5.79 1020 |  Cincinnati
1723  Sophia Mindermann         =  -0.23      261  |   -0.15 1682 |   -0.09 1673 |   -8.15 2130 |  Pacific
1724  Tamar Bargal              =  -0.24      105  |   -0.33 1865 |   +0.09 1504 |   -5.27 1901 |  San Jose St.
1725  Sam Wills                 =  -0.24      110  |   +0.06 1496 |   -0.30 1923 |   -4.68 1853 |  Harvard
1726  Eva Wilkerson             =  -0.24      202  |   -1.24 2636 |   +1.00  672 |   -4.55 1843 |  Towson
1727  Alayna Kraus              =  -0.24      188  |   -0.04 1594 |   -0.21 1793 |   +0.91 1406 |  San Diego St.
1728  Gianna Angiolet           =  -0.24      221  |   +0.11 1458 |   -0.35 1968 |  -14.33 2522 |  UTRGV
1729  Ella Wickstrom            =  -0.24      225  |   +0.02 1537 |   -0.27 1881 |   -6.21 1973 |  Buffalo
1730  Audrey Annee              =  -0.24      108  |   -0.47 2019 |   +0.22 1361 |   +0.69 1424 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Peyton White              =  -0.24       99  |   -0.69 2221 |   +0.45 1134 |   -5.50 1921 |  Towson
1732  Shelcie LeBlanc           =  -0.24      139  |   -0.22 1758 |   -0.02 1621 |   +0.06 1480 |  Nicholls
1733  Tayla Barros              =  -0.26      205  |   -1.21 2614 |   +0.95  707 |   -8.19 2135 |  Troy
1734  Kate Schat                =  -0.26      181  |   +0.59 1053 |   -0.85 2434 |   +2.88 1260 |  Santa Clara
1735  Autumn McCall             =  -0.26      205  |   -0.56 2094 |   +0.30 1275 |   -1.16 1562 |  St. Thomas (MN)
1736  Destini Craig             =  -0.26      279  |   +0.97  780 |   -1.24 2723 |   -3.77 1780 |  IU Indy
1737  Emma Deste                =  -0.27      113  |   -0.84 2344 |   +0.58 1001 |  -15.26 2579 |  North Ala.
1738  Celena Grant              =  -0.27      212  |   +0.39 1214 |   -0.66 2266 |   -8.59 2166 |  Canisius
1739  Emilia Dannebauer         =  -0.27       89  |   +0.06 1505 |   -0.33 1944 |   -1.83 1617 |  UAB
1740  Cate Carlson              =  -0.27      272  |   -0.50 2041 |   +0.23 1357 |   -5.24 1897 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Jovana Jevtovic           =  -0.27      119  |   +0.14 1424 |   -0.42 2041 |  +11.09  668 |  California
1742  Lanelle Wright            =  -0.27      188  |   -0.05 1611 |   -0.22 1811 |   +1.05 1395 |  Grand Canyon
1743  Charia Smith              =  -0.27      358  |   +0.89  844 |   -1.16 2678 |   -0.52 1516 |  Bradley
1744  Makenzie Luehring         =  -0.27      260  |   +0.33 1262 |   -0.61 2226 |   -9.39 2224 |  Oakland
1745  Allyson Ferguson          =  -0.27      161  |   -0.97 2439 |   +0.69  910 |   -3.05 1713 |  Arkansas St.
1746  MELONEY.THAMES            =  -0.28      252  |   -0.19 1726 |   -0.09 1676 |   +7.33  904 |  Southern Miss.
1747  Maya Woodson              =  -0.28      159  |   -0.81 2310 |   +0.53 1058 |   -7.59 2080 |  Hampton
1748  Emani Bennett             =  -0.28      375  |   +1.11  701 |   -1.39 2796 |  -11.30 2356 |  Kansas City
1749  Briana Rivera             =  -0.28      319  |   -0.30 1832 |   +0.02 1577 |  -10.90 2321 |  Samford
1750  Cora Olsen                =  -0.28      186  |   -1.25 2641 |   +0.97  696 |   -7.75 2096 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Kayte-Madison Bjornstad   =  -0.28      257  |   +0.14 1431 |   -0.42 2043 |  -11.14 2344 |  Samford
1752  Marya Hudgins             =  -0.28      126  |   -0.53 2065 |   +0.25 1336 |  +12.59  602 |  West Virginia
1753  Drew Jordon               =  -0.28      144  |   -1.37 2705 |   +1.09  612 |   -7.18 2044 |  New Mexico
1754  Aliyah Duval              =  -0.28      160  |   +0.03 1536 |   -0.31 1926 |  -16.45 2640 |  Oral Roberts
1755  Leah West                 =  -0.28       92  |   +0.63 1023 |   -0.91 2490 |  -10.47 2293 |  Belmont
1756  Ada Anamekwe              =  -0.28      233  |   -0.79 2287 |   +0.50 1078 |   +0.54 1437 |  Mercer
1757  Ava Locklear              =  -0.29      328  |   -1.14 2552 |   +0.84  777 |   +3.78 1185 |  NJIT
1758  E'Zaria Adams             =  -0.30      185  |   +1.61  458 |   -1.91 3009 |   -5.03 1881 |  IU Indy
1759  Alexis Hess               =  -0.30      163  |   -0.84 2343 |   +0.55 1035 |   +3.55 1203 |  Sacramento St.
1760  Jayla McClinton           =  -0.30      174  |   +0.59 1055 |   -0.88 2465 |   -8.27 2144 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Alaina Dadzie             =  -0.30      106  |   +0.94  802 |   -1.24 2724 |   -0.36 1505 |  Bucknell
1762  Olivia Medford            =  -0.30      229  |   -0.48 2030 |   +0.18 1405 |   -6.05 1964 |  Tarleton St.
1763  Abbie Boutilier           =  -0.30      211  |   -1.84 2953 |   +1.53  378 |  -15.04 2566 |  Eastern Ill.
1764  Tina Njike                =  -0.31      262  |   -0.48 2027 |   +0.17 1412 |   +2.37 1287 |  Penn
1765  Rita Nazario              =  -0.31      197  |   -0.04 1600 |   -0.27 1877 |   -5.07 1883 |  CSUN
1766  JaKayla Thompson          =  -0.31      196  |   -1.50 2783 |   +1.19  553 |   -7.30 2055 |  Liberty
1767  Emilia Coleman            =  -0.31      232  |   -0.66 2190 |   +0.36 1225 |   -7.82 2103 |  La Salle
1768  Audreonia Benson          =  -0.31      199  |   -1.08 2510 |   +0.77  842 |   -3.07 1715 |  Arkansas St.
1769  Olivia Fleming            =  -0.31      271  |   -0.59 2119 |   +0.28 1301 |   -5.70 1938 |  Lehigh
1770  Tatum Boettjer            =  -0.31      105  |   +0.02 1545 |   -0.33 1951 |   -3.09 1718 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Kiarra McElrath           =  -0.32      243  |   -1.66 2860 |   +1.34  473 |   -6.66 2016 |  Hampton
1772  Malia Tharpe              =  -0.32      158  |   +0.79  911 |   -1.11 2643 |   -0.43 1511 |  FIU
1773  Amani Williams            =  -0.32       99  |   -0.54 2069 |   +0.22 1366 |   -7.98 2115 |  ULM
1774  Rita Gomes                =  -0.32      116  |   +0.66 1011 |   -0.98 2543 |   -7.56 2077 |  Milwaukee
1775  ZaRihanna Rudolph         =  -0.32      184  |   +0.44 1171 |   -0.76 2357 |   -4.80 1862 |  Jacksonville
1776  Sophie Nascimento         =  -0.32      272  |   -0.31 1845 |   -0.02 1618 |   -8.45 2160 |  Sacred Heart
1777  Neso Anisiobi             =  -0.33      227  |   -0.07 1621 |   -0.26 1867 |  -13.63 2489 |  Little Rock
1778  Chanel Ndi                =  -0.33      120  |   +0.13 1440 |   -0.46 2089 |   -6.86 2027 |  Col. of Charleston
1779  Daria Shishkina           =  -0.33      319  |   -0.28 1820 |   -0.05 1647 |   -3.51 1755 |  UAlbany
1780  Ariana Williams           =  -0.33       95  |   -0.08 1631 |   -0.25 1853 |   -7.96 2112 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Antil Snoddy              =  -0.34      152  |   -0.51 2047 |   +0.17 1418 |   +3.93 1175 |  Missouri St.
1782  Lorena Awou               =  -0.34      116  |   +0.05 1509 |   -0.40 2018 |  +21.73  309 |  Baylor
1783  Dahni Suggs               =  -0.34      105  |   -0.33 1864 |   -0.02 1617 |  -11.92 2393 |  Norfolk St.
1784  Sophie Sene               =  -0.35      165  |   -0.78 2281 |   +0.43 1148 |   +7.20  911 |  Colorado St.
1785  Paige Engels              =  -0.35      156  |   -0.19 1734 |   -0.15 1734 |   -6.22 1974 |  Cornell
1786  Zuri Ransom               =  -0.35      205  |   -0.97 2441 |   +0.62  963 |   -4.73 1859 |  Western Mich.
1787  Jorynn Ross               =  -0.35      137  |   +0.00 1556 |   -0.36 1974 |   +5.06 1072 |  Houston
1788  Keyarah Rainey            =  -0.36       88  |   +0.63 1018 |   -0.99 2555 |   -3.68 1767 |  Towson
1789  Mylea Monahan             =  -0.36      336  |   -0.84 2342 |   +0.49 1091 |   -4.27 1822 |  Drake
1790  Fatima Ibrahim            =  -0.36      137  |   +0.10 1462 |   -0.46 2086 |   +4.79 1097 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Mia Bergstrom             =  -0.36      354  |   +0.13 1439 |   -0.49 2119 |   +1.81 1336 |  Saint Louis
1792  Katarina Knezevic         =  -0.36      113  |   -0.17 1708 |   -0.20 1779 |   +6.56  961 |  VCU
1793  Janie Bachmann            =  -0.37      274  |   -0.40 1945 |   +0.04 1567 |   -5.30 1906 |  Holy Cross
1794  Sa'Mahn Johnson           =  -0.37      256  |   +0.66 1007 |   -1.03 2594 |   -5.68 1934 |  NIU
1795  Lydia Cajuste             =  -0.37      160  |   -0.12 1661 |   -0.24 1844 |   -7.29 2054 |  SFA
1796  Anna Bassett              =  -0.37      197  |   -0.67 2200 |   +0.30 1276 |   -1.32 1569 |  UC Davis
1797  Cristina Osazuwa          =  -0.37      168  |   -0.30 1835 |   -0.07 1662 |   +6.99  927 |  Kansas St.
1798  Shakirah Edwards          =  -0.38      284  |   -0.77 2276 |   +0.39 1187 |   -7.85 2105 |  Troy
1799  Madison Austin            =  -0.38      134  |   +0.42 1189 |   -0.80 2386 |   +3.88 1179 |  Illinois St.
1800  Alyvia McCorkle           =  -0.38      275  |   +0.41 1202 |   -0.78 2373 |   +4.09 1159 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Kaleigh Thompson          =  -0.38      184  |   +0.33 1264 |   -0.71 2313 |   +9.21  780 |  Louisiana Tech
1802  Indya Davis               =  -0.38      247  |   -0.98 2453 |   +0.60  979 |  -19.32 2762 |  Central Mich.
1803  Morgan Matthews           =  -0.38      243  |   -0.63 2149 |   +0.24 1347 |   -1.48 1585 |  Northeastern
1804  Brianna Hill              =  -0.39      153  |   -0.92 2392 |   +0.53 1054 |  -22.25 2880 |  Chicago St.
1805  Jaida Mcdonald            =  -0.39      137  |   -1.07 2505 |   +0.68  920 |   -8.27 2143 |  Old Dominion
1806  LaReesha Cawthorn         =  -0.39      242  |   +0.18 1385 |   -0.57 2188 |   -4.44 1832 |  Tennessee Tech
1807  Ericka Huggins            =  -0.39      133  |   +0.66 1009 |   -1.05 2608 |   -2.11 1640 |  Northern Colo.
1808  Emory Klatt               =  -0.40      218  |   +0.74  951 |   -1.13 2661 |  -11.49 2369 |  Kent St.
1809  Charlotte Tuhy            =  -0.40      118  |   +0.00 1554 |   -0.40 2027 |   -5.57 1926 |  Stanford
1810  Maia Rhay                 =  -0.40      122  |   -0.34 1879 |   -0.06 1652 |   -8.17 2132 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Bailey Barnhard           =  -0.40      309  |   -0.17 1713 |   -0.23 1826 |   +0.58 1432 |  San Diego St.
1812  Elizabeth Abiara          =  -0.40      172  |   +0.44 1174 |   -0.84 2426 |   +3.35 1219 |  Sacramento St.
1813  Sydney White              =  -0.40      261  |   -0.26 1788 |   -0.14 1726 |   -1.39 1575 |  Weber St.
1814  Colleena Bryant           =  -0.40      166  |   +1.42  542 |   -1.83 2987 |   -3.61 1764 |  Detroit Mercy
1815  Casey Vyverman            =  -0.40      172  |   -0.91 2384 |   +0.50 1077 |   -3.10 1719 |  Western Mich.
1816  Tianna Knighton           =  -0.41      108  |   +0.40 1207 |   -0.81 2397 |  -24.12 2938 |  Northern Ariz.
1817  Olivia Vick               =  -0.41      106  |   +1.17  671 |   -1.57 2896 |  -12.05 2398 |  Merrimack
1818  Alexandra Eldredge        =  -0.41      148  |   -1.71 2887 |   +1.30  493 |   +0.37 1455 |  Dartmouth
1819  Grace Carstensen          =  -0.41      122  |   -1.34 2688 |   +0.93  722 |   -8.03 2117 |  Fla. Atlantic
1820  Denver Carlton            =  -0.41      174  |   -0.22 1754 |   -0.19 1778 |   +1.25 1377 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Trinity Massenberg        =  -0.41      202  |   +0.23 1348 |   -0.64 2260 |   +0.68 1426 |  George Mason
1822  Vanessa Sepulveda         =  -0.41      149  |   -0.63 2157 |   +0.22 1365 |   -6.97 2035 |  Old Dominion
1823  Maxine Sutisna            =  -0.42      106  |   +0.18 1388 |   -0.60 2216 |   -3.73 1774 |  Cal St. Fullerton
1824  Sanai Tyler               =  -0.42      115  |   -0.68 2204 |   +0.25 1334 |   +0.70 1423 |  Monmouth
1825  Fernanda Ovalle           =  -0.42      309  |   -0.20 1736 |   -0.23 1825 |  -10.61 2305 |  Eastern Mich.
1826  Ongolea Afu               =  -0.42      175  |   +0.61 1036 |   -1.03 2596 |   +0.49 1446 |  West Ga.
1827  Sienna Papanastasiou-Thom =  -0.43      258  |   +0.92  817 |   -1.35 2773 |   -0.47 1514 |  Vermont
1828  Carla Ramirez             =  -0.43      339  |   -1.07 2507 |   +0.64  947 |   -6.83 2026 |  New Haven
1829  Paris Lauro               =  -0.43      148  |   +0.75  938 |   -1.18 2686 |   -2.44 1667 |  Weber St.
1830  Lamiracle Lebon           =  -0.43      169  |   -0.39 1930 |   -0.04 1643 |   -8.79 2182 |  Pacific


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Maya Chocano              =  -0.44      162  |   -0.64 2163 |   +0.21 1384 |   -2.25 1649 |  Arkansas St.
1832  ReRe Jennings             =  -0.44       94  |   -0.02 1579 |   -0.42 2044 |   -4.82 1866 |  Ohio
1833  Madison Fitzgibbon        =  -0.44      292  |   +0.36 1244 |   -0.80 2389 |   -5.76 1941 |  Milwaukee
1834  Kenleigh Woods            =  -0.44      310  |   -0.52 2052 |   +0.07 1538 |   -0.65 1525 |  Eastern Ky.
1835  Jade Crook                =  -0.44      216  |   -0.24 1772 |   -0.20 1790 |  +10.18  722 |  Colorado
1836  Karsyn Norman             =  -0.45      334  |   +0.66 1012 |   -1.10 2640 |   -8.77 2181 |  Ball St.
1837  Anika Hyland              =  -0.45      128  |   -0.61 2135 |   +0.17 1419 |   -9.84 2253 |  SFA
1838  Mia Moore                 =  -0.45      192  |   -1.69 2879 |   +1.24  523 |   -8.17 2131 |  Queens (NC)
1839  Caitlyn Jones             =  -0.45      473  |   +0.84  877 |   -1.29 2747 |   +7.25  909 |  UCF
1840  Makayla Johnson           =  -0.45      248  |   -1.50 2779 |   +1.05  638 |   +1.29 1376 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Emily Bratton             =  -0.45      228  |   +0.16 1411 |   -0.61 2227 |   -0.46 1513 |  Marshall
1842  Maria Serrano             =  -0.45      185  |   -1.18 2588 |   +0.72  879 |  -19.61 2773 |  Evansville
1843  Olivia Stephens           =  -0.45      118  |   -0.16 1696 |   -0.30 1919 |   -3.78 1782 |  Utah Valley
1844  Kiyoko Proctor            =  -0.45      311  |   -0.81 2312 |   +0.35 1228 |   -7.10 2039 |  SIUE
1845  Aoibhe Gormley            =  -0.46      146  |   +0.06 1497 |   -0.52 2148 |   -4.20 1816 |  Boston U.
1846  Laila Abdurraqib          =  -0.46      190  |   +0.50 1130 |   -0.96 2523 |   -7.66 2084 |  New Mexico
1847  Kirsten Lewis-Williams    =  -0.46      310  |   -0.19 1733 |   -0.27 1876 |   -0.40 1510 |  Eastern Ky.
1848  Jordan Thomas             =  -0.46      145  |   -0.26 1784 |   -0.21 1795 |   +9.59  749 |  Georgia
1849  Chloe Escanillas          =  -0.46      189  |   +0.20 1379 |   -0.67 2273 |   -4.68 1854 |  Marist
1850  Zeynep Ozel               =  -0.46      321  |   -0.32 1854 |   -0.15 1729 |   -0.82 1536 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Destinee Salgado          =  -0.47      134  |   -0.00 1560 |   -0.46 2092 |   -0.67 1527 |  Charlotte
1852  Ofek Talker               =  -0.47      129  |   +0.17 1397 |   -0.64 2257 |   +5.64 1030 |  DePaul
1853  Claudia Fiel              =  -0.47      252  |   -0.83 2333 |   +0.37 1214 |   +1.39 1366 |  Iona
1854  Nora Arozena              =  -0.47      118  |   -0.96 2434 |   +0.50 1080 |   +1.84 1333 |  Boston College
1855  Mya Moore                 =  -0.47      141  |   -0.76 2269 |   +0.29 1289 |   -1.38 1574 |  Xavier
1856  Emilie Brzoňová           =  -0.47      126  |   -0.36 1897 |   -0.11 1696 |   -1.53 1591 |  Virginia
1857  Denver Anderson           =  -0.47      223  |   -1.24 2640 |   +0.77  841 |   -3.58 1760 |  Southern Utah
1858  Taylor Rietveld           =  -0.47       99  |   -0.11 1653 |   -0.36 1981 |   -9.94 2261 |  North Texas
1859  Camri Hobbs               =  -0.48      181  |   +0.12 1450 |   -0.59 2209 |   +2.11 1312 |  Western Caro.
1860  Shaena Brew               =  -0.48      323  |   +0.57 1064 |   -1.05 2607 |   -9.88 2256 |  Akron


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Hildur Gunnsteinsdóttir   =  -0.48      230  |   -0.32 1852 |   -0.16 1744 |   -5.32 1908 |  Boston U.
1862  Tessa Towers              =  -0.48      251  |   +0.55 1093 |   -1.03 2593 |   -7.12 2040 |  Ball St.
1863  Natalia Hall-Rosa         =  -0.48      100  |   +0.37 1234 |   -0.85 2439 |   +3.23 1232 |  Boston College
1864  Joi Williams              =  -0.49      351  |   +0.20 1376 |   -0.69 2296 |   -4.07 1803 |  App State
1865  Mya Nicholson             =  -0.49      198  |   -1.01 2471 |   +0.52 1063 |  -15.57 2595 |  UNI
1866  Kendall Eddy              =  -0.49      309  |   -0.15 1679 |   -0.34 1960 |   -4.91 1874 |  Holy Cross
1867  Jordyn Dyer               =  -0.49      247  |   -0.51 2046 |   +0.01 1588 |   -8.60 2169 |  Pacific
1868  Maria Mejia               =  -0.49      101  |   -0.51 2049 |   +0.02 1582 |  -12.95 2450 |  UC Riverside
1869  Julia Karpell             =  -0.49      147  |   +0.05 1511 |   -0.55 2170 |   -4.86 1870 |  Rider
1870  Maya Layton               =  -0.50      209  |   -1.63 2845 |   +1.14  582 |  -19.33 2763 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Jessie Joaquim            =  -0.50      278  |   -0.93 2404 |   +0.43 1155 |   -7.96 2111 |  Akron
1872  Khloe Lemon               =  -0.50      245  |   -0.12 1659 |   -0.38 2001 |   +2.93 1253 |  High Point
1873  Na'Kayjah Holman          =  -0.50      101  |   -0.14 1674 |   -0.36 1977 |  -10.27 2286 |  UT Martin
1874  Alena Fusetti             =  -0.51      220  |   -0.17 1715 |   -0.33 1945 |   -6.14 1969 |  Mercyhurst
1875  My'Asia Young             =  -0.51      203  |   -0.39 1929 |   -0.12 1707 |   +3.30 1221 |  Western Caro.
1876  Karsen Marshall           =  -0.51      205  |   -0.95 2421 |   +0.44 1138 |   -0.02 1487 |  Indiana St.
1877  Elyse MacDonough          =  -0.51      268  |   -0.84 2346 |   +0.33 1245 |   +1.12 1391 |  St. Bonaventure
1878  Karis Finley              =  -0.51      190  |   -0.92 2390 |   +0.41 1175 |   -3.74 1777 |  Drake
1879  SAMIAH.PUCKETT            =  -0.51      100  |   -0.39 1935 |   -0.12 1699 |  -10.68 2311 |  South Carolina St.
1880  Carolina Williams         =  -0.51      248  |   -0.60 2125 |   +0.09 1509 |   +4.03 1166 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Amy Kurkowski             =  -0.51      235  |   -0.80 2306 |   +0.29 1294 |   -6.95 2034 |  North Ala.
1882  Kayden Clark              =  -0.52      221  |   +0.39 1219 |   -0.90 2480 |  -15.26 2580 |  Le Moyne
1883  Jada Leonard              =  -0.52      165  |   -0.54 2070 |   +0.02 1580 |   -5.81 1944 |  Youngstown St.
1884  Myka Perry                =  -0.52      236  |   -0.37 1909 |   -0.16 1735 |   -8.75 2178 |  SFA
1885  Nalyce Dudley             =  -0.53      269  |   -1.34 2687 |   +0.82  800 |   -9.13 2206 |  Sacred Heart
1886  Yaiza Paredes Diaz        =  -0.53      146  |   -0.79 2293 |   +0.26 1317 |   +4.50 1120 |  Southern Ill.
1887  Bolanle Yussuf            =  -0.53      108  |   -0.87 2369 |   +0.34 1232 |  +11.15  663 |  BYU
1888  Aina Grane Torres         =  -0.53      195  |   -1.11 2534 |   +0.58 1004 |   -6.59 2007 |  Boston U.
1889  Haley Walker              =  -0.54       91  |   -0.43 1974 |   -0.10 1689 |   -6.40 1994 |  Fla. Atlantic
1890  Rosalie Esser             =  -0.54      115  |   -0.56 2090 |   +0.02 1578 |   +0.50 1444 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Erin Sellers              =  -0.54      145  |   -0.16 1693 |   -0.39 2003 |   -4.82 1865 |  Seattle U
1892  Maiesha Washington        =  -0.54      216  |   -1.56 2815 |   +1.02  654 |   +0.19 1470 |  Missouri St.
1893  Sarah Deng                =  -0.54      224  |   -1.02 2476 |   +0.48 1099 |   +1.01 1398 |  LMU (CA)
1894  Amaya Williams            =  -0.55      157  |   +0.04 1515 |   -0.59 2206 |   -2.28 1652 |  UT Arlington
1895  Kaylee Yarbrough          =  -0.55      270  |   -0.49 2032 |   -0.06 1656 |  -12.02 2396 |  Samford
1896  Mia Gaines                =  -0.55      121  |   -0.74 2259 |   +0.19 1390 |   +0.53 1439 |  Southern Ill.
1897  Deena Holmes              =  -0.55       88  |   -0.11 1651 |   -0.44 2070 |  -22.79 2900 |  Southeastern La.
1898  Jadeah Marshall           =  -0.55      115  |   -0.36 1906 |   -0.19 1771 |   -7.52 2074 |  Buffalo
1899  Roge'Ne' Hillard          =  -0.55      102  |   -0.95 2419 |   +0.39 1189 |  -10.25 2283 |  ULM
1900  Asa Wolfram               =  -0.56      147  |   -0.40 1940 |   -0.16 1743 |   +1.48 1362 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Isabella Miljkovic        =  -0.56       94  |   -0.47 2020 |   -0.09 1674 |   -6.23 1977 |  Western Mich.
1902  Faith McCallop            =  -0.56      161  |   -0.36 1899 |   -0.20 1787 |   -7.71 2090 |  Central Ark.
1903  Anaya Harris              =  -0.56      162  |   -0.11 1655 |   -0.45 2078 |   -3.77 1779 |  Marshall
1904  Elizabeth Archer          =  -0.56      163  |   +0.52 1110 |   -1.09 2631 |   -9.87 2255 |  American
1905  Elle Blatchford           =  -0.56      210  |   +0.40 1205 |   -0.97 2533 |   -5.45 1915 |  North Florida
1906  Mirembe Twehamye Montanan =  -0.57      286  |   +0.90  830 |   -1.47 2837 |  -14.53 2536 |  Utah St.
1907  Kendall Barnes            =  -0.57      129  |   -0.38 1915 |   -0.19 1777 |   -6.51 2005 |  Milwaukee
1908  Peyton Jones              =  -0.57      246  |   -0.19 1727 |   -0.38 2002 |   +8.50  818 |  Utah
1909  Liv Yergensen             =  -0.57      182  |   -1.18 2599 |   +0.61  971 |   -7.96 2113 |  Pacific
1910  Josie Agnew               =  -0.57      294  |   -1.16 2576 |   +0.59  990 |   +0.88 1408 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Monajah Ford              =  -0.57      370  |   -1.44 2745 |   +0.87  762 |   -9.06 2198 |  South Carolina St.
1912  Preslee Hartsock          =  -0.58      273  |   +0.26 1319 |   -0.84 2427 |  -13.30 2477 |  Oral Roberts
1913  Katie Fox                 =  -0.58      138  |   -0.79 2297 |   +0.22 1370 |   -8.79 2183 |  SFA
1914  Mya Jones                 =  -0.58      187  |   +0.81  895 |   -1.39 2794 |   -0.01 1485 |  West Ga.
1915  Alexica Murphy            =  -0.58      201  |   +0.38 1225 |   -0.96 2527 |   -9.61 2241 |  South Carolina St.
1916  Crystal Hardy             =  -0.58      121  |   -1.33 2686 |   +0.75  857 |   -8.97 2195 |  N.C. A&T
1917  Lianna Baxter             =  -0.58      164  |   -0.91 2388 |   +0.33 1248 |   -4.02 1799 |  Oakland
1918  Milagros Morell           =  -0.58      195  |   +0.18 1387 |   -0.76 2358 |   -8.91 2190 |  Oakland
1919  Gabby Scott               =  -0.58      101  |   +0.78  921 |   -1.36 2785 |   +1.10 1393 |  UMBC
1920  T'yana Todd               =  -0.58      278  |   +0.30 1287 |   -0.88 2462 |   +1.62 1355 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Dagny Slomack             =  -0.59      167  |   -0.03 1585 |   -0.56 2180 |   +6.81  948 |  UMBC
1922  Kaiya Rain Tucker         =  -0.59      325  |   -0.71 2242 |   +0.12 1474 |   +1.31 1374 |  Siena
1923  Tkiyah Nelson             =  -0.59      340  |   +0.25 1329 |   -0.85 2433 |   +4.65 1110 |  Southern Ill.
1924  Anna Stromberg            =  -0.59      149  |   -0.15 1692 |   -0.44 2067 |   -9.04 2197 |  NIU
1925  Ava Markowski             =  -0.60      248  |   -0.15 1687 |   -0.45 2077 |   -9.19 2213 |  Omaha
1926  MADDIE.LEACH              =  -0.60      171  |   -0.03 1588 |   -0.57 2184 |   +6.18  993 |  James Madison
1927  Stephany Goncalves        =  -0.60      221  |   -0.68 2208 |   +0.08 1534 |   -6.50 2002 |  Tarleton St.
1928  Avery Gordon              =  -0.61      179  |   -0.27 1800 |   -0.34 1956 |   +5.16 1060 |  Purdue
1929  Mya Wardle                =  -0.61      420  |   -1.21 2620 |   +0.61  976 |   -2.29 1654 |  Bradley
1930  Stephie Salumu            =  -0.61      216  |   -1.25 2643 |   +0.64  946 |  -16.32 2636 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Evelyn Martyn             =  -0.61      106  |   +0.34 1255 |   -0.95 2517 |   -4.09 1809 |  Pepperdine
1932  Payton Montgomery         =  -0.61      100  |   -0.33 1867 |   -0.28 1897 |   -7.68 2087 |  Pacific
1933  Sofia Vitucci             =  -0.61      307  |   +1.38  566 |   -1.99 3028 |   -6.86 2028 |  Canisius
1934  Nevaeh Wingate            =  -0.61      171  |   -2.04 3009 |   +1.43  432 |   -8.14 2128 |  NIU
1935  Amy Jakpa                 =  -0.61      140  |   -1.06 2499 |   +0.45 1132 |   -8.27 2141 |  UNC Greensboro
1936  Da’Nae Jefferson          =  -0.62       93  |   -0.45 1996 |   -0.17 1746 |   -9.07 2200 |  Northern Colo.
1937  Channing Williams         =  -0.62      192  |   -0.96 2428 |   +0.34 1244 |  -18.18 2711 |  Delaware St.
1938  Kodee Williams-Sefo       =  -0.62      157  |   -0.98 2446 |   +0.36 1222 |   -0.30 1500 |  Xavier
1939  Mia Gestosani             =  -0.62      337  |   -1.37 2702 |   +0.75  866 |   +3.60 1200 |  NJIT
1940  Paris Santacaterina       =  -0.62      162  |   -1.43 2738 |   +0.81  803 |   -8.38 2156 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Alex Newson               =  -0.62      249  |   -0.08 1633 |   -0.54 2168 |   +4.38 1134 |  Rhode Island
1942  Grace Nelson              =  -0.63      193  |   -0.91 2385 |   +0.28 1305 |   +4.28 1143 |  Illinois St.
1943  Keke Butler               =  -0.63      209  |   -0.86 2357 |   +0.23 1358 |   -7.44 2066 |  Fla. Atlantic
1944  Terryauna Griffin         =  -0.63       92  |   -0.76 2264 |   +0.12 1468 |   -4.80 1863 |  UAB
1945  Taliah Lee                =  -0.63      212  |   +0.14 1429 |   -0.77 2365 |  -10.95 2322 |  Lipscomb
1946  Nya Burns                 =  -0.64      255  |   -0.71 2243 |   +0.07 1539 |   -3.47 1752 |  UAB
1947  Aniya Palmer              =  -0.64      151  |   -1.68 2873 |   +1.04  639 |  -14.13 2514 |  Alabama A&M
1948  Gracie Gallegos           =  -0.64      281  |   -0.66 2183 |   +0.02 1586 |   +1.69 1347 |  UC Irvine
1949  Arly Zapata               =  -0.64      141  |   -0.38 1917 |   -0.27 1873 |  -18.11 2708 |  Coppin St.
1950  Pahlyss Hokianga          =  -0.64      171  |   -0.14 1672 |   -0.51 2130 |   +0.47 1449 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Doyinsola Modesayor Lijir =  -0.64      240  |   +1.60  463 |   -2.24 3084 |   +0.53 1440 |  DePaul
1952  Cha Gardner               =  -0.64      152  |   -0.78 2283 |   +0.14 1447 |   -9.85 2254 |  SFA
1953  Grace Koepke              =  -0.65      149  |   -0.98 2448 |   +0.33 1249 |  -11.57 2374 |  American
1954  Britiya Curtis            =  -0.65      296  |   -0.67 2198 |   +0.02 1579 |   -2.77 1691 |  Nicholls
1955  Yves Cox                  =  -0.65      152  |   -0.27 1809 |   -0.38 1996 |   -9.07 2201 |  N.C. A&T
1956  Madison Ohm               =  -0.65      310  |   +0.04 1525 |   -0.69 2293 |   -5.37 1912 |  Marist
1957  Sophie Lentfer            =  -0.65      214  |   -1.12 2543 |   +0.47 1109 |   -2.37 1662 |  UC Davis
1958  Johlana Tatum             =  -0.66      153  |   -1.28 2659 |   +0.62  962 |  -16.08 2629 |  Grambling
1959  Malaya Jones              =  -0.66      352  |   -1.15 2570 |   +0.50 1083 |   -3.46 1750 |  Louisiana
1960  Lea Vukic                 =  -0.66      232  |   -1.41 2727 |   +0.75  856 |   +2.81 1266 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Jocelyn Tate              =  -0.66      200  |   -0.75 2262 |   +0.09 1501 |  -28.60 3047 |  Southern U.
1962  Christina Liggio          =  -0.66      159  |   -0.94 2417 |   +0.28 1300 |   -5.64 1932 |  Navy
1963  Ineivi Plata              =  -0.67      209  |   -0.44 1987 |   -0.22 1816 |  -17.71 2689 |  Saint Peter's
1964  Peyton Hoblock            =  -0.67      172  |   -0.85 2354 |   +0.18 1401 |   -2.04 1636 |  Dartmouth
1965  Enjulina Gonzalez         =  -0.67      322  |   +0.56 1083 |   -1.23 2715 |  -15.88 2614 |  Penn St.
1966  Leyocha Marigney          =  -0.67      147  |   -1.10 2524 |   +0.43 1152 |   -4.95 1878 |  Marshall
1967  Alex Covill               =  -0.67      229  |   -0.18 1722 |   -0.49 2115 |   -6.32 1985 |  Washington St.
1968  Eunicia Salgado           =  -0.67      344  |   +0.14 1432 |   -0.81 2398 |   +3.29 1224 |  Boston College
1969  Kennedy Herrig            =  -0.67      117  |   +0.03 1532 |   -0.70 2307 |   -7.54 2076 |  Western Ill.
1970  Tannika Leger-Walker      =  -0.68       91  |   -0.69 2219 |   +0.01 1599 |  -15.92 2617 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Jelena Savic              =  -0.68      213  |   -0.93 2401 |   +0.24 1345 |   +3.08 1241 |  Sacramento St.
1972  Olivia Moore              =  -0.69      194  |   +0.26 1317 |   -0.95 2514 |  -18.98 2744 |  Northern Ariz.
1973  Alexis Riggs              =  -0.69      138  |   -0.64 2167 |   -0.04 1641 |   -3.11 1720 |  VCU
1974  Unique Horton             =  -0.69      242  |   -0.81 2309 |   +0.12 1476 |   -0.76 1531 |  Ga. Southern
1975  Justus Fitzgerald         =  -0.69      111  |   -0.79 2290 |   +0.10 1494 |   -7.81 2102 |  Hampton
1976  Faith Carson              =  -0.69       92  |   -0.46 2014 |   -0.23 1824 |   -5.36 1911 |  UT Arlington
1977  Mearah Whitehead          =  -0.69      311  |   +0.38 1230 |   -1.07 2619 |  -11.32 2359 |  Wofford
1978  Grace Foster              =  -0.69      232  |   -0.26 1798 |   -0.43 2054 |   -0.34 1502 |  Boise St.
1979  Alex Pirog                =  -0.69      178  |   -1.03 2489 |   +0.34 1238 |   -7.57 2079 |  Northern Colo.
1980  Genevive Wedemeyer        =  -0.69      235  |   -0.39 1934 |   -0.30 1921 |   +4.06 1162 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Aniya Hubbard             =  -0.70      332  |   -0.28 1819 |   -0.42 2040 |   -8.18 2133 |  Troy
1982  Rachel Kaus               =  -0.70      264  |   -0.22 1755 |   -0.48 2112 |   -5.56 1925 |  Cornell
1983  Hannah Griffin            =  -0.70      313  |   +0.29 1290 |   -0.99 2563 |   -5.51 1924 |  Holy Cross
1984  Jaidyn Elam               =  -0.71      107  |   -0.67 2201 |   -0.03 1626 |   -3.83 1785 |  Arkansas St.
1985  Kayla Washington          =  -0.71      129  |   +0.59 1052 |   -1.29 2751 |  -12.32 2414 |  Longwood
1986  Sophi Hutchison           =  -0.71      115  |   -1.08 2512 |   +0.38 1203 |   -8.59 2168 |  La Salle
1987  Aisha Dabo                =  -0.71      144  |   -0.53 2063 |   -0.18 1755 |   -3.34 1738 |  Drexel
1988  Carol Silva               =  -0.71      273  |   -0.23 1764 |   -0.47 2100 |   -2.55 1674 |  Bowling Green
1989  Erica Finney              =  -0.71      188  |   +0.93  809 |   -1.64 2918 |   +0.03 1483 |  LMU (CA)
1990  Leah Crosby               =  -0.71      326  |   -0.80 2303 |   +0.09 1512 |  -11.41 2363 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Victoria Rivera           =  -0.71      212  |   -1.24 2637 |   +0.53 1060 |  -10.96 2323 |  Pacific
1992  McKenna Johnson           =  -0.71      102  |   -1.08 2511 |   +0.37 1216 |   -6.61 2011 |  North Dakota St.
1993  Aaryn Battle              =  -0.72      214  |   -1.52 2789 |   +0.80  818 |   -9.07 2199 |  Hampton
1994  Jermesha Frierson         =  -0.72      313  |   -0.81 2317 |   +0.09 1499 |   -2.22 1645 |  Arkansas St.
1995  Kenaya Klintman           =  -0.72      329  |   -0.68 2212 |   -0.04 1640 |  -13.24 2472 |  Georgia St.
1996  Sofia Wilson              =  -0.73      270  |   -0.24 1770 |   -0.48 2111 |   -7.45 2067 |  Mercyhurst
1997  Trinity Jones             =  -0.73      125  |   +0.34 1252 |   -1.07 2622 |   +0.13 1477 |  Cornell
1998  NiYonna Asbelle           =  -0.73      351  |   -0.57 2096 |   -0.16 1740 |  -13.63 2490 |  UNC Asheville
1999  Joya Crawford             =  -0.73      253  |   +0.23 1353 |   -0.95 2521 |   +2.99 1249 |  Cincinnati
2000  Finley van Bree           =  -0.73      150  |   -0.40 1941 |   -0.33 1952 |   -0.58 1522 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Tegan Young               =  -0.74      140  |   -0.44 1985 |   -0.30 1915 |   -5.20 1889 |  UC Davis
2002  Kadidia Toure             =  -0.74       93  |   +0.48 1145 |   -1.22 2713 |   +2.13 1310 |  Wisconsin
2003  Michaela Hodge            =  -0.74       96  |   -0.27 1804 |   -0.47 2098 |   -6.27 1980 |  Hofstra
2004  Justine Henry             =  -0.74      343  |   +0.62 1028 |   -1.36 2786 |   -5.79 1943 |  Marist
2005  Celaine Ricco             =  -0.74      126  |   -0.99 2455 |   +0.24 1346 |   +9.30  773 |  Syracuse
2006  Janyah Bohanon            =  -0.74      334  |   +0.38 1224 |   -1.13 2653 |  -15.54 2592 |  Eastern Ill.
2007  A'Maya Holton             =  -0.74      199  |   -0.46 2015 |   -0.28 1896 |   -9.75 2249 |  UIW
2008  Cherish Haywood           =  -0.74      251  |   -1.16 2579 |   +0.42 1159 |   -5.78 1942 |  Radford
2009  Ella Kreuzer              =  -0.75      210  |   +0.02 1544 |   -0.76 2359 |   -3.78 1781 |  Bucknell
2010  Nora Ezike                =  -0.75      296  |   -0.21 1750 |   -0.53 2154 |   -6.94 2033 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Kennedi Alexander         =  -0.75      229  |   +0.04 1528 |   -0.78 2372 |   -7.28 2053 |  Lamar University
2012  Joi Johnson               =  -0.75      112  |   -0.37 1907 |   -0.38 2000 |  -13.61 2488 |  Jackson St.
2013  Catherine Gilwee          =  -0.75      315  |   +1.31  599 |   -2.06 3043 |   -1.02 1550 |  Vermont
2014  Kinley Paterson           =  -0.75      170  |   +0.07 1489 |   -0.82 2407 |   -0.84 1538 |  USC Upstate
2015  Cristina Sánchez Cerqueir =  -0.75      224  |   -1.52 2794 |   +0.77  838 |  -11.20 2349 |  San Jose St.
2016  Sophia Dignadice          =  -0.75       91  |   +0.40 1210 |   -1.15 2670 |  -12.28 2412 |  CSUN
2017  Skylar Durley             =  -0.75      219  |   -0.47 2021 |   -0.28 1900 |  -15.95 2620 |  Penn St.
2018  Chloe Parker              =  -0.76      127  |   -0.32 1856 |   -0.44 2062 |   -1.03 1551 |  Air Force
2019  Sydney-James Desroches    =  -0.76      262  |   -1.13 2548 |   +0.37 1209 |   -0.14 1493 |  ETSU
2020  Lucia Moreno              =  -0.76       96  |   -0.89 2375 |   +0.13 1457 |  -15.89 2615 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Shanaii Gamble            =  -0.76      274  |   -0.75 2260 |   -0.01 1612 |  -18.50 2721 |  Coppin St.
2022  Alanna Neale              =  -0.76      291  |   -0.03 1586 |   -0.73 2331 |   -2.38 1664 |  Seattle U
2023  Laura Hauge               =  -0.76      211  |   -0.25 1781 |   -0.51 2132 |   -2.03 1635 |  St. Thomas (MN)
2024  Grace O'Gara              =  -0.77      345  |   +0.45 1161 |   -1.22 2714 |   +0.43 1452 |  West Ga.
2025  Olivia Tredrea            =  -0.77      132  |   -0.31 1843 |   -0.46 2087 |   -6.81 2025 |  North Ala.
2026  Arynn Finley              =  -0.77      206  |   -2.12 3034 |   +1.35  469 |   -0.55 1521 |  Arizona
2027  Ava Marr                  =  -0.77      240  |   -0.16 1697 |   -0.61 2230 |   +8.26  834 |  Fresno St.
2028  Camille Wiley             =  -0.78      118  |   -1.08 2509 |   +0.30 1283 |  -24.19 2939 |  LIU
2029  Giselle Grant             =  -0.78      156  |   -1.60 2830 |   +0.83  788 |   -4.67 1852 |  Iona
2030  Diamond Hunter            =  -0.78      114  |   -1.35 2690 |   +0.57 1011 |  -31.58 3096 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Katelyn Field             =  -0.78      103  |   -0.39 1932 |   -0.39 2007 |   -1.12 1560 |  Oregon St.
2032  Jamiria Jones             =  -0.78      259  |   -0.95 2424 |   +0.17 1414 |   +0.33 1460 |  Ga. Southern
2033  Nicole Melious            =  -0.78      382  |   +0.92  820 |   -1.70 2934 |   +2.02 1320 |  Siena
2034  Gabriella Morales         =  -0.78      115  |   -0.60 2120 |   -0.19 1770 |  -10.70 2312 |  Jacksonville St.
2035  Sophia Pearl              =  -0.78      329  |   +0.35 1250 |   -1.13 2657 |   +6.81  946 |  Furman
2036  Amelia Hobson             =  -0.78      263  |   +0.89  834 |   -1.68 2925 |   -6.07 1966 |  FGCU
2037  Zaviyana Madison          =  -0.78      174  |   -0.93 2412 |   +0.15 1437 |   -8.79 2184 |  UIW
2038  Promise Njoku             =  -0.79      139  |   -1.65 2852 |   +0.86  770 |   +3.05 1242 |  UNCW
2039  Amelia Raidaveta          =  -0.79       91  |   -0.26 1785 |   -0.53 2158 |   -8.76 2179 |  Nevada
2040  Malvina Haziri            =  -0.79      191  |   -0.27 1807 |   -0.52 2145 |   -8.07 2121 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Dylan Philip              =  -0.79      127  |   -0.67 2195 |   -0.12 1713 |   -8.27 2142 |  Montana St.
2042  Zaniah Zellous            =  -0.79      116  |   -0.42 1962 |   -0.38 1994 |   -5.92 1952 |  East Carolina
2043  Eva DeChent               =  -0.80      300  |   -0.46 2006 |   -0.34 1954 |   +0.11 1479 |  San Diego St.
2044  Isabella Ragone           =  -0.80      106  |   -0.08 1629 |   -0.72 2323 |  +15.16  517 |  Notre Dame
2045  Angelina Pelayo           =  -0.80      148  |   -0.42 1966 |   -0.38 1995 |  -14.52 2535 |  Wofford
2046  Brooklyn Fely             =  -0.80      270  |   -0.26 1795 |   -0.54 2163 |   -3.89 1789 |  Southern Utah
2047  Akilah Shelton            =  -0.80      219  |   -1.55 2804 |   +0.75  863 |   -3.16 1726 |  Bethune-Cookman
2048  Karris Allen              =  -0.80      318  |   +0.26 1320 |   -1.06 2617 |  -14.77 2547 |  Southeast Mo. St.
2049  Layla Gold                =  -0.80      215  |   -0.69 2222 |   -0.11 1695 |  -12.04 2397 |  Oakland
2050  Millie Perry              =  -0.81      139  |   +0.01 1547 |   -0.82 2408 |   -6.41 1996 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Zoey Rixter               =  -0.81      165  |   -1.29 2667 |   +0.49 1090 |  -10.31 2288 |  Hampton
2052  Maeva Fotsa               =  -0.81      118  |   -0.31 1842 |   -0.50 2126 |   -9.49 2230 |  Robert Morris
2053  Maeve McErlane            =  -0.81      109  |   -0.89 2377 |   +0.08 1525 |   +5.94 1009 |  Colorado
2054  Norah Gessert             =  -0.82      205  |   -0.41 1955 |   -0.41 2029 |   -4.54 1842 |  Creighton
2055  Taylor Smith              =  -0.82      303  |   -0.04 1602 |   -0.77 2364 |   -0.70 1528 |  Gonzaga
2056  Tyja Beans                =  -0.82      139  |   +0.21 1368 |   -1.03 2598 |   -9.56 2234 |  Col. of Charleston
2057  Marley Long               =  -0.82      134  |   -0.31 1848 |   -0.51 2136 |   -3.02 1709 |  William & Mary
2058  Avery Cooper              =  -0.82      106  |   -0.12 1657 |   -0.71 2310 |   -8.01 2116 |  Creighton
2059  Madison Bob               =  -0.83      238  |   +0.24 1342 |   -1.06 2618 |   -0.45 1512 |  George Mason
2060  Laura Molnárová           =  -0.83      119  |   +0.14 1427 |   -0.98 2542 |  -18.94 2742 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Taylor Derkack            =  -0.83      144  |   +0.07 1486 |   -0.91 2484 |   -4.08 1808 |  Massachusetts
2062  Angel Wilkinson           =  -0.83      225  |   -1.85 2959 |   +1.02  657 |  -13.20 2469 |  Grambling
2063  Savannah McGowan          =  -0.84      133  |   -0.34 1880 |   -0.50 2121 |   -5.62 1930 |  St. Thomas (MN)
2064  Jada Cook                 =  -0.84      171  |   +0.17 1398 |   -1.01 2571 |   -2.89 1701 |  Stony Brook
2065  Idaysia Mercer            =  -0.84      165  |   -0.31 1841 |   -0.54 2161 |  -10.50 2298 |  Longwood
2066  Jade Clack                =  -0.84      248  |   -0.59 2114 |   -0.26 1859 |  +11.79  633 |  Tulsa
2067  Zamyra Goode              =  -0.84       96  |   -0.32 1857 |   -0.52 2149 |   -8.08 2123 |  North Ala.
2068  Reagan Sipla              =  -0.85      292  |   -0.45 1997 |   -0.39 2012 |   -6.18 1972 |  IU Indy
2069  Danielle Bennett          =  -0.85      127  |   -0.57 2102 |   -0.27 1889 |   -4.21 1818 |  Nicholls
2070  Laila Tull                =  -0.85      177  |   -0.93 2400 |   +0.08 1532 |  -17.36 2677 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Camiah Muldrow            =  -0.85      115  |   +0.17 1401 |   -1.02 2581 |   -7.25 2049 |  App State
2072  Sa'lah Hemingway          =  -0.85      233  |   -0.15 1684 |   -0.70 2309 |   -4.48 1837 |  Howard
2073  Clara Koulibaly           =  -0.85      139  |   -0.67 2199 |   -0.18 1762 |   -3.49 1753 |  Wichita St.
2074  Nia Chima                 =  -0.85      259  |   -1.08 2514 |   +0.23 1356 |   -1.37 1572 |  UMass Lowell
2075  Breah Franks              =  -0.86      116  |   -0.60 2126 |   -0.25 1850 |  -11.63 2377 |  Queens (NC)
2076  Ari Mason                 =  -0.86      141  |   -0.28 1812 |   -0.58 2198 |  -17.51 2682 |  LSU New Orleans
2077  LAKIARA ALEXANDER         =  -0.86      280  |   -0.60 2128 |   -0.26 1855 |  -10.16 2277 |  Tennessee St.
2078  Amiyah Donaldson          =  -0.86      114  |   -1.49 2777 |   +0.64  953 |   -8.88 2187 |  Hampton
2079  Destiny Robinson          =  -0.86      158  |   -0.47 2016 |   -0.39 2010 |   -4.21 1819 |  Toledo
2080  Kennedy Moore             =  -0.86      131  |   -0.65 2168 |   -0.21 1804 |  -14.93 2555 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Anja Djukic               =  -0.86      220  |   -0.57 2101 |   -0.29 1905 |   -4.21 1817 |  Coastal Carolina
2082  Nuria Ausaverri           =  -0.86      112  |   -0.26 1791 |   -0.60 2218 |   +1.18 1387 |  Boston College
2083  Hayden Hearst             =  -0.86      112  |   +0.25 1327 |   -1.12 2647 |  +10.29  713 |  Texas St.
2084  Jovana Spasovski          =  -0.87      179  |   -0.87 2363 |   -0.00 1609 |   -9.25 2216 |  Tarleton St.
2085  Madyson Elliott           =  -0.87      165  |   -0.01 1565 |   -0.86 2452 |  -10.64 2306 |  Kennesaw St.
2086  Maria Anais Rodriguez     =  -0.88      219  |   -0.69 2218 |   -0.19 1775 |   -2.68 1684 |  Xavier
2087  Drew Alexander            =  -0.88      113  |   -0.20 1741 |   -0.68 2288 |  -12.76 2442 |  N.C. A&T
2088  Rania Curry               =  -0.88      160  |   -0.54 2076 |   -0.35 1961 |   -9.79 2251 |  N.C. A&T
2089  Kam'Ren Rhodes            =  -0.88      120  |   +0.06 1498 |   -0.95 2512 |  -13.90 2503 |  Akron
2090  Dani Guedet               =  -0.89      259  |   -0.18 1717 |   -0.71 2312 |  -10.04 2270 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Kamryn Corporan           =  -0.89      241  |   +0.13 1445 |   -1.01 2578 |   -8.11 2127 |  Jacksonville St.
2092  Teyahna Bond              =  -0.89      155  |   +0.03 1533 |   -0.92 2492 |  -12.43 2417 |  Hawaii
2093  Inieye Oruh               =  -0.89      147  |   -1.20 2610 |   +0.31 1267 |   -6.63 2012 |  Seton Hall
2094  Jasmine Mckay             =  -0.89      248  |   -0.98 2451 |   +0.09 1505 |   -9.96 2263 |  New Haven
2095  Micah O'Dell              =  -0.89      338  |   -1.56 2812 |   +0.67  929 |   -0.88 1542 |  Mercer
2096  Zyriah Price              =  -0.89      137  |   -0.43 1977 |   -0.46 2090 |   -8.81 2185 |  Hawaii
2097  Madison Ayers             =  -0.90      266  |   -0.23 1763 |   -0.66 2268 |  -15.00 2561 |  Southeast Mo. St.
2098  Lucy Aherne               =  -0.90      133  |   -0.53 2064 |   -0.37 1983 |  -14.38 2524 |  Saint Mary's (CA)
2099  Evangelia Paulk           =  -0.90      122  |   +0.32 1280 |   -1.22 2709 |   +6.53  962 |  Iowa St.
2100  Kendal Brueggen           =  -0.90      196  |   -0.49 2034 |   -0.42 2042 |   +0.28 1463 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Mia Davis                 =  -0.91      243  |   -0.17 1707 |   -0.74 2341 |   -6.73 2020 |  Old Dominion
2102  Alanna Tatum              =  -0.91      138  |   -0.74 2255 |   -0.18 1756 |   -4.38 1826 |  ETSU
2103  Sira Diarra               =  -0.91      103  |   -0.98 2449 |   +0.07 1544 |   -6.02 1959 |  Robert Morris
2104  Mame Kane                 =  -0.91      141  |   -1.05 2494 |   +0.13 1454 |  -30.24 3081 |  Texas Southern
2105  Hope Counts               =  -0.91      231  |   +0.06 1504 |   -0.97 2538 |  -12.12 2403 |  Lipscomb
2106  Carly Sweazie             =  -0.92      119  |   -0.52 2054 |   -0.40 2020 |   -2.85 1698 |  NJIT
2107  Nika Lokica               =  -0.92      331  |   +0.56 1085 |   -1.48 2844 |   -2.40 1665 |  Purdue Fort Wayne
2108  Ari Turla                 =  -0.92      101  |   +0.04 1529 |   -0.96 2525 |  -11.10 2342 |  FGCU
2109  Teriyah McFadden          =  -0.93      287  |   -1.81 2935 |   +0.89  752 |  -12.06 2400 |  LIU
2110  Anaya Karriem             =  -0.93      184  |   -0.81 2311 |   -0.12 1711 |   -9.56 2236 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  April Edwards             =  -0.93      208  |   -0.37 1912 |   -0.56 2176 |   -4.51 1841 |  Howard
2112  Ashlynn Chlarson          =  -0.93      146  |   -0.66 2184 |   -0.27 1879 |   -0.78 1533 |  Grand Canyon
2113  Brooklyn Vaughn           =  -0.93      319  |   +0.07 1490 |   -1.00 2565 |   -8.66 2173 |  Loyola Chicago
2114  Janna Vogelaar            =  -0.93      281  |   -0.44 1979 |   -0.50 2120 |   -6.04 1962 |  Col. of Charleston
2115  Colleen Besachio          =  -0.93      152  |   -0.71 2244 |   -0.22 1817 |   -7.20 2046 |  Rider
2116  Ema Karim                 =  -0.93      240  |   -0.31 1849 |   -0.62 2242 |   -2.76 1690 |  Hofstra
2117  Audrey Shields            =  -0.94      146  |   -0.52 2057 |   -0.41 2037 |   -8.07 2120 |  Providence
2118  Parris Parham             =  -0.94      302  |   -1.15 2563 |   +0.21 1372 |   +0.19 1469 |  West Ga.
2119  Mariah Knight             =  -0.94      178  |   -0.81 2308 |   -0.13 1720 |  -19.02 2748 |  Georgia St.
2120  Sierra Carson             =  -0.94      170  |   -1.37 2704 |   +0.43 1154 |   -1.37 1573 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Cire Worley               =  -0.94      289  |   -0.86 2358 |   -0.08 1669 |  -13.16 2468 |  Norfolk St.
2122  Kelian Cedano             =  -0.95      235  |   -0.27 1803 |   -0.68 2284 |   -4.62 1849 |  Hofstra
2123  Kailah Correa             =  -0.95      131  |   -0.71 2238 |   -0.24 1840 |   -1.50 1589 |  Monmouth
2124  Aysia Hinton              =  -0.95      253  |   -0.66 2188 |   -0.29 1904 |  -22.29 2881 |  N.C. Central
2125  Maddie Fitzpatrick        =  -0.95      383  |   -0.68 2203 |   -0.27 1891 |   -8.60 2170 |  Maine
2126  Kayanna Cox               =  -0.95      198  |   -0.29 1822 |   -0.67 2271 |   -8.25 2139 |  UIW
2127  Otaifo Esenabhalu         =  -0.95      202  |   -1.04 2493 |   +0.09 1508 |   -1.47 1584 |  North Texas
2128  Aiyanna Culver            =  -0.95      114  |   -0.06 1618 |   -0.89 2472 |   -8.36 2154 |  ULM
2129  Kamryn Kitchen            =  -0.96      285  |   +0.15 1422 |   -1.10 2639 |   -1.43 1578 |  Coastal Carolina
2130  Saniya Jackson            =  -0.96      298  |   +0.85  866 |   -1.81 2982 |  -10.16 2276 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Lucia Sotelo Miguez       =  -0.96      106  |   -1.17 2580 |   +0.21 1383 |   -5.60 1927 |  VCU
2132  Rory Conboy               =  -0.96      112  |   -0.69 2223 |   -0.27 1882 |  -12.94 2448 |  SIUE
2133  Sydne Tolbert             =  -0.96      311  |   -0.23 1762 |   -0.73 2333 |   -0.79 1534 |  West Ga.
2134  Emerald Parker            =  -0.96      266  |   -0.99 2458 |   +0.02 1574 |   +4.83 1092 |  Texas A&M
2135  Alena Cofield             =  -0.97      139  |   -0.27 1802 |   -0.70 2305 |   -7.28 2051 |  Rider
2136  Emma Bryant               =  -0.97      118  |   -2.09 3024 |   +1.12  589 |   -4.58 1847 |  Idaho St.
2137  Isobel Bunyan             =  -0.97      103  |   -1.06 2502 |   +0.09 1503 |   -8.18 2134 |  Montana St.
2138  Mia Nicastro              =  -0.97      302  |   +0.00 1558 |   -0.97 2537 |   -5.21 1892 |  Western Ill.
2139  Jayla Williams            =  -0.97      149  |   -1.67 2868 |   +0.70  903 |   -7.70 2089 |  Creighton
2140  Na-kyah Williams          =  -0.98      239  |   -1.16 2578 |   +0.19 1395 |  -11.08 2339 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Eve Blagrove              =  -0.98      205  |   -0.30 1836 |   -0.68 2282 |  -12.74 2441 |  San Jose St.
2142  Osadebamwen Igbinedion Om =  -0.98      216  |   -1.29 2660 |   +0.30 1281 |  -11.04 2333 |  Valparaiso
2143  Addison Godby             =  -0.99      232  |   -1.75 2898 |   +0.76  850 |  -15.05 2567 |  Stetson
2144  Jasmine Jordan            =  -0.99      104  |   +0.00 1555 |   -0.99 2559 |   -8.07 2122 |  Arkansas St.
2145  Ari Mercado               =  -0.99       96  |   -1.31 2679 |   +0.32 1260 |   -5.19 1888 |  William & Mary
2146  Keshia Vitalicio          =  -0.99      113  |   -0.41 1956 |   -0.58 2194 |   -7.21 2047 |  Lehigh
2147  Maci Hess                 =  -0.99       89  |   -1.11 2539 |   +0.12 1470 |  -15.98 2621 |  Utah Tech
2148  Anilys Rolon              =  -0.99      229  |   -0.65 2179 |   -0.34 1957 |   -6.80 2024 |  Col. of Charleston
2149  Zy Thompson               =  -0.99      128  |   -0.15 1690 |   -0.84 2430 |   -5.82 1945 |  McNeese
2150  Amaya Harris              =  -1.00      252  |   -0.57 2104 |   -0.42 2048 |  -20.11 2790 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Va'Nyah Otey              =  -1.00      205  |   -0.61 2132 |   -0.39 2005 |  -12.62 2434 |  Central Conn. St.
2152  Hannah Coons              =  -1.00      184  |   +0.55 1090 |   -1.55 2878 |  -16.53 2642 |  Oral Roberts
2153  Sravya Janapati           =  -1.00      154  |   -0.35 1884 |   -0.66 2265 |   -7.35 2058 |  Brown
2154  Lauren Wright             =  -1.00      184  |   -0.81 2321 |   -0.19 1772 |   -9.66 2243 |  American
2155  Gwendlyn McGrew           =  -1.01      228  |   -0.25 1782 |   -0.75 2350 |   -8.89 2188 |  UIW
2156  Amanda Ajobiewe           =  -1.01      258  |   -0.27 1801 |   -0.74 2338 |   +3.38 1216 |  Georgetown
2157  Naomi Wilson              =  -1.01       95  |   -2.01 2998 |   +1.00  674 |  -25.86 2990 |  Merrimack
2158  Kira-May Filemu           =  -1.01      217  |   -0.62 2137 |   -0.39 2014 |   -6.70 2019 |  CSUN
2159  Cam Ward                  =  -1.01      202  |   +0.75  934 |   -1.77 2969 |  -10.26 2285 |  Jacksonville St.
2160  Rose Azmoudeh             =  -1.01      274  |   -0.32 1850 |   -0.70 2302 |   -7.14 2042 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Nadia Bernard             =  -1.02      155  |   -0.81 2318 |   -0.20 1789 |   -7.75 2095 |  CSUN
2162  Rylie Whitehair           =  -1.02      141  |   +0.12 1451 |   -1.13 2662 |  -17.88 2697 |  UTRGV
2163  Taylor Barner             =  -1.02      200  |   -0.34 1873 |   -0.68 2286 |   -6.42 1998 |  Providence
2164  Grace O'Sullivan          =  -1.02      318  |   +0.37 1232 |   -1.39 2797 |   +1.63 1354 |  Princeton
2165  Emilie Beggs              =  -1.02      100  |   +0.34 1258 |   -1.36 2781 |   +0.41 1453 |  San Francisco
2166  Camille Nesmith           =  -1.02      127  |   -0.93 2402 |   -0.10 1681 |   +2.21 1301 |  SMU
2167  Tiarna Chambers-Desmond   =  -1.02      142  |   -1.11 2538 |   +0.09 1516 |   -6.29 1984 |  UNC Greensboro
2168  Taylor Ross               =  -1.02      179  |   +0.55 1092 |   -1.57 2894 |   -8.92 2192 |  UTSA
2169  Milee Smith               =  -1.03      165  |   -0.23 1765 |   -0.79 2378 |   +2.90 1257 |  Dayton
2170  Esther Kursite            =  -1.03      216  |   -1.04 2492 |   +0.01 1592 |  -14.51 2534 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Jalyn Brown               =  -1.03      253  |   +0.53 1106 |   -1.56 2886 |   -2.60 1675 |  UT Arlington
2172  Ruth Banjoko              =  -1.03      195  |   +0.04 1523 |   -1.07 2624 |  -18.92 2739 |  Ark.-Pine Bluff
2173  Da'Brya Clark             =  -1.03      216  |   -1.05 2495 |   +0.02 1585 |   -2.67 1682 |  Charlotte
2174  Ava Gugliuzza             =  -1.03      305  |   -0.20 1738 |   -0.83 2419 |   -8.08 2124 |  SIUE
2175  Nina Horvath              =  -1.03      127  |   -1.14 2558 |   +0.11 1484 |   -9.64 2242 |  East Texas A&M
2176  Trinity Vance             =  -1.04      271  |   +0.39 1217 |   -1.43 2816 |   -6.33 1987 |  Old Dominion
2177  Ally Pape                 =  -1.04      156  |   -1.19 2602 |   +0.15 1439 |   -8.46 2161 |  Cornell
2178  Jasmine Matthews          =  -1.04      187  |   -0.02 1580 |   -1.02 2584 |   -4.43 1831 |  Nicholls
2179  Jada Mills                =  -1.04      137  |   -0.92 2394 |   -0.12 1708 |  -19.28 2755 |  Saint Peter's
2180  Jasmine Fearne            =  -1.04      150  |   +0.34 1253 |   -1.39 2793 |  -10.97 2325 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Micaela Carter            =  -1.04      359  |   +0.25 1330 |   -1.30 2753 |  -12.58 2427 |  Kansas City
2182  JoJo Nworie               =  -1.06      207  |   -0.71 2237 |   -0.36 1972 |  -13.07 2460 |  Pacific
2183  Ella Mahaffey             =  -1.06      221  |   -0.17 1712 |   -0.89 2468 |  -10.00 2265 |  Colgate
2184  Reese Downey              =  -1.06      362  |   -1.56 2810 |   +0.49 1085 |  -11.34 2360 |  FDU
2185  Sara Barhoum              =  -1.06      207  |   -0.40 1939 |   -0.67 2275 |  -15.31 2581 |  Portland St.
2186  Kali Fortson              =  -1.06       94  |   -2.36 3100 |   +1.29  499 |   -9.27 2219 |  Bradley
2187  Clarke Jackson            =  -1.07      269  |   -0.46 2005 |   -0.61 2229 |   -6.02 1958 |  Cornell
2188  Tea Cleante               =  -1.07      187  |   -1.63 2842 |   +0.56 1021 |   +6.88  940 |  Kansas St.
2189  Helena Keane              =  -1.07      142  |   -1.07 2506 |   +0.00 1605 |   -0.20 1496 |  Yale
2190  Elizabeth Johnson         =  -1.07      185  |   -1.40 2720 |   +0.33 1252 |  -15.05 2568 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Fabiana Poindujour        =  -1.07      268  |   -0.55 2081 |   -0.53 2152 |   -8.32 2149 |  LIU
2192  Zahra King                =  -1.08      268  |   -0.64 2164 |   -0.43 2060 |   +0.93 1403 |  SMU
2193  Olivia Shaughnessy        =  -1.08      165  |   -2.12 3030 |   +1.04  640 |   -6.50 2003 |  Loyola Maryland
2194  Kali Barrett              =  -1.08       97  |   -1.46 2757 |   +0.39 1194 |   -1.49 1587 |  Cincinnati
2195  Ify Nwaobi                =  -1.08      217  |   -1.12 2542 |   +0.04 1558 |   -8.33 2150 |  Liberty
2196  Chloe Chard Peloquin      =  -1.08      142  |   -0.65 2170 |   -0.43 2061 |  -19.85 2780 |  UT Martin
2197  Kendall Scott             =  -1.08      136  |   -0.52 2059 |   -0.56 2178 |  -15.69 2603 |  Delaware
2198  Lilah Turnbull            =  -1.08      208  |   -1.98 2988 |   +0.89  747 |  -22.12 2870 |  Central Mich.
2199  Deborah Ogayemi           =  -1.08      200  |   -1.37 2709 |   +0.29 1290 |   -7.75 2097 |  Sam Houston
2200  Cameron McNamara          =  -1.08      276  |   -0.65 2180 |   -0.43 2057 |   +4.28 1144 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Aubrey Cook               =  -1.08      106  |   -1.52 2793 |   +0.44 1143 |  -18.06 2702 |  Utah Tech
2202  Klea Kaci                 =  -1.09      151  |   -0.61 2131 |   -0.48 2105 |   -2.27 1650 |  Wichita St.
2203  Molly Mescall             =  -1.09      157  |   -1.78 2919 |   +0.70  902 |   -9.17 2210 |  Canisius
2204  Lexi Blue                 =  -1.09      264  |   -0.21 1745 |   -0.88 2464 |   +0.61 1430 |  Northwestern
2205  Madison Hall              =  -1.09       91  |   -0.05 1610 |   -1.04 2600 |   -9.18 2212 |  Vermont
2206  Madison Williams          =  -1.09      147  |   +0.01 1552 |   -1.10 2637 |  -10.53 2300 |  UIW
2207  Nikola Zdenkova           =  -1.09      111  |   -0.29 1828 |   -0.80 2392 |  -19.36 2765 |  Saint Peter's
2208  Tatiana Collazo           =  -1.10      177  |   -1.55 2805 |   +0.46 1122 |   -5.48 1919 |  UTEP
2209  Karis Thomas              =  -1.10      234  |   -0.26 1796 |   -0.83 2422 |   -3.22 1729 |  Purdue Fort Wayne
2210  Monica Williams           =  -1.10      199  |   -2.09 3025 |   +0.99  679 |   -6.64 2014 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Lexi Primus               =  -1.10      285  |   -0.04 1597 |   -1.06 2616 |  -12.76 2443 |  Lipscomb
2212  Brooklin Dailey           =  -1.10      293  |   -0.86 2361 |   -0.24 1838 |   -5.61 1929 |  Drake
2213  Kylie Marshall            =  -1.10      180  |   -1.43 2737 |   +0.33 1251 |   +4.96 1082 |  Southern Miss.
2214  Isa Grant                 =  -1.10      128  |   +0.57 1066 |   -1.67 2924 |  -11.24 2351 |  Navy
2215  Ayianna Johnson           =  -1.10      157  |   -0.23 1761 |   -0.87 2457 |   +4.69 1105 |  Arkansas
2216  Jasmine Davis             =  -1.10      261  |   -0.50 2040 |   -0.60 2220 |  -18.20 2713 |  Ark.-Pine Bluff
2217  Tyler Edwards             =  -1.11      202  |   -0.65 2175 |   -0.46 2080 |   -7.05 2038 |  Loyola Maryland
2218  Kyara Champagne           =  -1.11      161  |   +0.07 1487 |   -1.18 2683 |  -25.76 2987 |  Chicago St.
2219  Jaida Redwine             =  -1.11      286  |   -1.59 2822 |   +0.48 1097 |  -13.83 2500 |  South Alabama
2220  Mackenzie Blackford       =  -1.12      290  |   -0.42 1968 |   -0.69 2297 |   -5.21 1891 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Rissi Smith               =  -1.12      101  |   -0.01 1572 |   -1.10 2641 |  -21.74 2857 |  Stonehill
2222  Amijah Price              =  -1.12      270  |   +0.14 1423 |   -1.27 2739 |   -6.60 2008 |  Louisiana
2223  Maddison Krug             =  -1.12      116  |   -1.48 2768 |   +0.36 1224 |  -10.54 2301 |  Lafayette
2224  Tatum Brown               =  -1.13      192  |   +0.09 1469 |   -1.22 2710 |   -7.51 2072 |  Jacksonville
2225  Ali'a Matavao             =  -1.13      121  |   -1.52 2791 |   +0.39 1193 |   -4.25 1821 |  LMU (CA)
2226  Molly O'Riordan           =  -1.13      270  |   -0.73 2254 |   -0.40 2015 |   -1.09 1557 |  Dayton
2227  Savannah Robinson-Holmes  =  -1.13      184  |   -1.41 2724 |   +0.28 1307 |   -6.04 1963 |  UNC Greensboro
2228  Shaneka Campbell          =  -1.13      100  |   +0.35 1249 |   -1.48 2843 |   -1.55 1595 |  Richmond
2229  London Harvey             =  -1.14      177  |   -1.73 2891 |   +0.59  987 |  -11.06 2335 |  Longwood
2230  Ryann Jennings            =  -1.14      307  |   +0.10 1463 |   -1.24 2727 |   -7.28 2052 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Kelyn Johnson             =  -1.14      115  |   -0.21 1746 |   -0.93 2498 |  -18.77 2730 |  Evansville
2232  Jayda Holiman             =  -1.14       95  |   -0.72 2247 |   -0.42 2045 |  -14.43 2530 |  East Carolina
2233  Asia Patin                =  -1.14      101  |   -1.53 2797 |   +0.39 1191 |   -4.86 1871 |  Coastal Carolina
2234  Jordanna Schrecker        =  -1.14      243  |   -1.63 2843 |   +0.49 1089 |  -10.49 2296 |  Sacred Heart
2235  Jana Falsdottir           =  -1.14      250  |   -0.50 2038 |   -0.64 2259 |   -6.23 1976 |  Cal St. Fullerton
2236  Samari Bankhead           =  -1.14      236  |   +1.29  612 |   -2.44 3114 |   -7.81 2100 |  Seton Hall
2237  Jalei Pillow              =  -1.14      260  |   +0.93  813 |   -2.07 3045 |   -8.29 2146 |  FGCU
2238  MG Talle                  =  -1.14      280  |   -0.87 2368 |   -0.27 1884 |   +0.90 1407 |  Dayton
2239  Jailah Pelly              =  -1.14      274  |   +0.00 1557 |   -1.15 2667 |  -16.86 2661 |  Ark.-Pine Bluff
2240  Zanai Barnett-Gay         =  -1.15      333  |   -0.37 1910 |   -0.78 2369 |   -5.96 1957 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Jayda Queeley             =  -1.15      102  |   -0.78 2282 |   -0.37 1990 |   -1.91 1624 |  San Francisco
2242  Skyler Walker             =  -1.15      152  |   -1.41 2728 |   +0.26 1318 |  -21.57 2845 |  Stonehill
2243  Bria Watkins              =  -1.15      276  |   -0.83 2334 |   -0.32 1937 |   -1.87 1622 |  Drexel
2244  Lisa Thompson             =  -1.16      212  |   -0.39 1927 |   -0.77 2362 |  -16.53 2643 |  Utah St.
2245  Olivia Grgicevich Lassey  =  -1.16      279  |   -0.44 1982 |   -0.72 2320 |   -6.07 1965 |  Manhattan
2246  Maddie Heiss              =  -1.16      314  |   +0.04 1516 |   -1.21 2702 |  -13.12 2465 |  Wofford
2247  Anica Skrivan             =  -1.16       91  |   -0.54 2078 |   -0.62 2246 |  -29.11 3062 |  Charleston So.
2248  Kaylen Reed               =  -1.17      326  |   -0.03 1592 |   -1.13 2658 |   -5.68 1935 |  Western Ill.
2249  Shaila Forman             =  -1.17      250  |   -0.59 2116 |   -0.58 2193 |  -10.16 2275 |  Lamar University
2250  Ella Corry                =  -1.17      306  |   +0.16 1413 |   -1.32 2768 |   -8.93 2193 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Anna Hamilton             =  -1.17      255  |   -0.83 2330 |   -0.34 1955 |  -18.52 2722 |  Northern Ky.
2252  Carys Roy                 =  -1.17      179  |   -0.32 1858 |   -0.85 2435 |  -17.15 2673 |  Saint Peter's
2253  KP Parr                   =  -1.17       99  |   -0.44 1988 |   -0.73 2329 |  -31.35 3092 |  Northwestern St.
2254  Elauni Bennett            =  -1.17      285  |   -0.08 1630 |   -1.10 2636 |  -13.60 2487 |  Kansas City
2255  Christa Ramos             =  -1.17      100  |   -0.79 2289 |   -0.39 2004 |  -17.58 2685 |  Central Conn. St.
2256  Delaney Arredondo         =  -1.18      141  |   -1.22 2625 |   +0.04 1559 |  -10.59 2304 |  Nevada
2257  Jenna Hopp                =  -1.18      162  |   -1.15 2562 |   -0.03 1627 |   -2.55 1673 |  South Dakota
2258  Kasey Bretones            =  -1.18      280  |   -0.02 1576 |   -1.17 2682 |   -6.38 1991 |  Marist
2259  MD Ntambue                =  -1.19      357  |   -1.02 2477 |   -0.17 1745 |   -9.79 2252 |  Loyola Chicago
2260  MORGAN.COCHRAN            =  -1.19      169  |   -2.00 2993 |   +0.81  805 |  -14.58 2538 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Madison Carlton           =  -1.19      200  |   -0.16 1699 |   -1.03 2592 |   +2.23 1299 |  Houston
2262  Lexi Sepulveda            =  -1.19      186  |   -0.46 2011 |   -0.73 2327 |  -14.69 2544 |  Southern Ind.
2263  Tiana Thompson            =  -1.19      263  |   -0.48 2029 |   -0.71 2311 |   -9.51 2232 |  La Salle
2264  Niylia Wilkins            =  -1.19      147  |   -0.57 2095 |   -0.62 2248 |  -16.87 2662 |  Norfolk St.
2265  Cici Hernandez            =  -1.19      293  |   +0.15 1416 |   -1.34 2772 |   -7.04 2037 |  Mercyhurst
2266  Raven Sims                =  -1.19      232  |   +1.13  694 |   -2.32 3099 |  -13.43 2484 |  UT Martin
2267  Isis Johnson-Musah        =  -1.20      201  |   -1.35 2689 |   +0.15 1435 |   -4.05 1800 |  Charlotte
2268  Tracey Bershers           =  -1.20      205  |   +0.04 1526 |   -1.23 2722 |  -11.28 2353 |  Kennesaw St.
2269  Viktoria Ranisavljevic    =  -1.20      232  |   -0.76 2268 |   -0.44 2063 |   -5.46 1917 |  UAB
2270  Amber Scalia              =  -1.20      211  |   -0.96 2432 |   -0.24 1836 |   +5.01 1077 |  Miami (OH)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Talia Kemp                =  -1.20      288  |   -0.82 2327 |   -0.38 1991 |  -16.22 2635 |  Little Rock
2272  Kristian Hieskill         =  -1.20      142  |   -0.51 2045 |   -0.69 2298 |  -13.08 2462 |  Tarleton St.
2273  Milly Sharp               =  -1.20      150  |   -0.33 1866 |   -0.87 2455 |   -2.67 1683 |  Boise St.
2274  Ryiah Wilson              =  -1.20      157  |   -1.62 2837 |   +0.41 1169 |  -11.89 2389 |  Winthrop
2275  Ni'Rah Clark              =  -1.21      168  |   -0.73 2251 |   -0.48 2103 |  -11.10 2341 |  Eastern Mich.
2276  Shaine Parker             =  -1.21      169  |   -2.05 3012 |   +0.84  775 |  -22.81 2901 |  Southeastern La.
2277  Asianae Nicholson         =  -1.21      189  |   -0.98 2445 |   -0.23 1832 |  -25.00 2966 |  Alabama A&M
2278  Taryn Bond                =  -1.21      149  |   -1.22 2627 |   +0.01 1594 |  -12.38 2415 |  Hawaii
2279  Savanna Jones             =  -1.22      165  |   -0.71 2240 |   -0.51 2135 |   -3.74 1775 |  Seton Hall
2280  Jadyn Fife                =  -1.22      186  |   -0.52 2053 |   -0.70 2306 |   -8.49 2162 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Kimora Hughes             =  -1.23      212  |   -2.13 3037 |   +0.90  743 |   -9.74 2248 |  Troy
2282  Faith Acker               =  -1.23      145  |   -0.34 1871 |   -0.89 2469 |  -12.20 2409 |  SFA
2283  Ellie Taylor              =  -1.23      170  |   -0.10 1644 |   -1.13 2660 |  -15.55 2593 |  Utah Tech
2284  Tess Wiczek               =  -1.23      245  |   +0.16 1406 |   -1.39 2798 |  -12.46 2418 |  Lipscomb
2285  Kitali Youmans            =  -1.23      140  |   -1.21 2617 |   -0.02 1622 |  -17.84 2695 |  Chicago St.
2286  Danielle Cameron          =  -1.24      271  |   -0.56 2086 |   -0.68 2289 |   -4.93 1877 |  Youngstown St.
2287  Linda Amaning             =  -1.24      155  |   -1.03 2486 |   -0.21 1796 |   -9.72 2246 |  Central Ark.
2288  Alyssa Bartlett           =  -1.24      182  |   -1.19 2603 |   -0.05 1648 |   -3.83 1786 |  South Dakota
2289  Alli Carlson              =  -1.24      235  |   -2.26 3075 |   +1.02  658 |   -6.61 2010 |  Western Mich.
2290  Maddie Rice               =  -1.24      272  |   -0.03 1587 |   -1.21 2706 |   -0.60 1524 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Norah Moo                 =  -1.24      289  |   -0.53 2061 |   -0.72 2316 |   -6.33 1986 |  UNLV
2292  Mahaila Harrison          =  -1.25      302  |   -0.03 1584 |   -1.22 2711 |   -8.93 2194 |  Nevada
2293  Gracyn Gilliard           =  -1.25       92  |   -1.05 2497 |   -0.20 1783 |  -19.43 2766 |  Stanford
2294  Jarahle Daniels           =  -1.25      256  |   -1.37 2703 |   +0.12 1475 |   -1.94 1627 |  Bethune-Cookman
2295  Tyana Walker              =  -1.25      300  |   -0.66 2189 |   -0.59 2205 |   +2.26 1295 |  Elon
2296  Shyla Montgomery          =  -1.25      366  |   -1.14 2555 |   -0.11 1697 |   -4.92 1875 |  UAlbany
2297  Ugne Sirtautaite          =  -1.26      231  |   -1.25 2642 |   -0.01 1611 |   -3.26 1733 |  Fordham
2298  Molly Driscoll            =  -1.26      258  |   -0.29 1824 |   -0.97 2535 |  -10.44 2291 |  American
2299  Faith Walker              =  -1.26      174  |   -0.24 1771 |   -1.02 2582 |   -9.90 2258 |  Ball St.
2300  Breaunna Ward             =  -1.26      131  |   -1.45 2751 |   +0.19 1394 |   -8.42 2159 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Keandra Koorits           =  -1.27      185  |   -0.25 1777 |   -1.02 2585 |   -1.99 1630 |  Pepperdine
2302  Rachael Chilicki          =  -1.27      189  |   -0.18 1719 |   -1.09 2633 |  -24.11 2937 |  Mount St. Mary's
2303  Brooke Murrell            =  -1.27      269  |   -1.10 2530 |   -0.17 1748 |  -14.35 2523 |  Denver
2304  Presly Samz               =  -1.27      172  |   -0.84 2338 |   -0.44 2064 |  -15.10 2570 |  Lipscomb
2305  Takeira Ramey             =  -1.28      172  |   -1.56 2807 |   +0.28 1302 |  -10.06 2272 |  Loyola Maryland
2306  Destiny Macharia          =  -1.28      116  |   -0.58 2110 |   -0.70 2308 |   +7.15  912 |  Butler
2307  Chania Price              =  -1.28      238  |   -0.43 1972 |   -0.86 2442 |   -2.63 1678 |  North Texas
2308  Lexi Carnegie             =  -1.29      166  |   -0.70 2232 |   -0.59 2203 |   -1.70 1610 |  Monmouth
2309  Alejandra Rioja           =  -1.29      146  |   +0.32 1279 |   -1.61 2906 |  -22.83 2902 |  Niagara
2310  Ashley Garner             =  -1.30      238  |   -1.13 2547 |   -0.17 1747 |   -5.03 1880 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Skylar White              =  -1.30       88  |   -1.16 2574 |   -0.14 1723 |  -29.91 3075 |  Alabama A&M
2312  Payton Dulin              =  -1.30      195  |   -0.30 1831 |   -1.00 2567 |  -12.61 2432 |  Quinnipiac
2313  Mani Piljevic             =  -1.30      244  |   -0.48 2025 |   -0.82 2412 |   -8.21 2136 |  Fla. Atlantic
2314  Riley Stack               =  -1.30      262  |   +0.93  812 |   -2.23 3082 |   -8.40 2157 |  Old Dominion
2315  Juju Leroux               =  -1.31      273  |   -1.02 2482 |   -0.28 1899 |   -8.91 2189 |  Fla. Atlantic
2316  Torri James               =  -1.31      231  |   +0.09 1467 |   -1.40 2801 |   -4.50 1838 |  Western Ky.
2317  Uliana Doronina           =  -1.31       91  |   -0.22 1751 |   -1.09 2635 |  -18.00 2700 |  Quinnipiac
2318  Maddie Moody              =  -1.31      211  |   +0.32 1278 |   -1.63 2913 |   -4.57 1845 |  Marshall
2319  Jessica Wangolo           =  -1.31      142  |   -0.45 2000 |   -0.86 2445 |  -19.96 2784 |  Le Moyne
2320  Meghan Murray             =  -1.31      235  |   +0.88  845 |   -2.20 3078 |   -4.07 1807 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Allison Clarke            =  -1.31      289  |   +0.58 1056 |   -1.90 3007 |   +1.36 1368 |  LMU (CA)
2322  Rylie Beers               =  -1.31      126  |   -1.13 2551 |   -0.18 1760 |  -14.42 2527 |  Belmont
2323  Allie Roden               =  -1.31       92  |   -0.24 1774 |   -1.07 2623 |   +0.78 1414 |  Colorado St.
2324  Erin Rodgers              =  -1.32      209  |   -0.79 2294 |   -0.52 2151 |   -9.36 2222 |  Fla. Atlantic
2325  Autumn Simon              =  -1.32      132  |   -1.74 2892 |   +0.42 1162 |  -24.27 2944 |  Delaware St.
2326  Khloe Miller              =  -1.32      163  |   -0.55 2083 |   -0.77 2367 |   -5.95 1956 |  Temple
2327  Amaya Robinson            =  -1.32      143  |   +0.91  826 |   -2.23 3081 |   -3.05 1714 |  Duquesne
2328  Kimora Smith              =  -1.32      124  |   -0.99 2461 |   -0.33 1948 |  -16.76 2655 |  South Carolina St.
2329  Sanyiah Littlejohn        =  -1.32      128  |   +0.13 1444 |   -1.45 2829 |  -12.52 2424 |  Delaware
2330  Zhen Verburgt             =  -1.33      226  |   -0.95 2425 |   -0.38 1993 |  -10.73 2314 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Nina Klep                 =  -1.33       98  |   -0.70 2229 |   -0.63 2252 |  -16.76 2657 |  Saint Mary's (CA)
2332  Raimi McCrary             =  -1.34      101  |   +0.16 1402 |   -1.50 2853 |   +0.01 1484 |  Abilene Christian
2333  Aikaterini Sotiria Yfanto =  -1.34      108  |   -0.97 2435 |   -0.37 1987 |  -24.78 2962 |  Georgia St.
2334  Mya Hamilton              =  -1.34      178  |   -0.65 2171 |   -0.69 2294 |   -9.57 2237 |  Winthrop
2335  Kyaija Stewart            =  -1.34      140  |   -1.11 2532 |   -0.23 1831 |  -18.09 2704 |  Presbyterian
2336  Alahnna Simpson           =  -1.34      207  |   -0.53 2062 |   -0.81 2401 |  -18.27 2715 |  Eastern Ill.
2337  Callie Levin              =  -1.34      294  |   +0.72  965 |   -2.06 3042 |  -16.75 2653 |  UNI
2338  Averie Harding            =  -1.34      160  |   +0.07 1488 |   -1.41 2808 |   -2.08 1639 |  New Hampshire
2339  Emma Heaney               =  -1.34      129  |   -1.40 2721 |   +0.06 1548 |  -10.17 2278 |  Lafayette
2340  Kiyah Lewis               =  -1.35      118  |   -0.83 2335 |   -0.51 2139 |   -3.03 1711 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Azalia Hoover             =  -1.35      103  |   -0.57 2105 |   -0.78 2368 |  -24.50 2949 |  Grambling
2342  Sidni Middleton           =  -1.35      247  |   -1.03 2490 |   -0.32 1938 |  -13.03 2458 |  UT Martin
2343  Caydence Hadley           =  -1.35      326  |   +0.45 1167 |   -1.80 2978 |   +0.48 1447 |  Siena
2344  Maraja Pass               =  -1.35      190  |   -0.19 1731 |   -1.16 2677 |  -11.72 2382 |  N.C. A&T
2345  Bojana Radnjic            =  -1.36      221  |   -1.79 2920 |   +0.43 1149 |   -1.11 1559 |  Idaho St.
2346  Kaylyn Lelie              =  -1.36      137  |   -1.01 2469 |   -0.35 1965 |  -25.85 2989 |  Bellarmine
2347  Kourtney Grossman         =  -1.36      217  |   -0.45 1991 |   -0.91 2483 |   -1.24 1565 |  Eastern Wash.
2348  Noa Lopez Tallon          =  -1.36      232  |   -1.10 2526 |   -0.26 1861 |   -7.62 2082 |  UAlbany
2349  Arionna Patterson         =  -1.36      203  |   -0.40 1942 |   -0.96 2528 |  -10.12 2274 |  Louisiana
2350  Olivia Owens              =  -1.36      247  |   -0.31 1839 |   -1.05 2609 |   -3.12 1721 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Taylor Spencer            =  -1.36       90  |   -0.08 1632 |   -1.28 2745 |  -13.22 2470 |  Sam Houston
2352  Ta'Niyah Davis            =  -1.37      120  |   +0.21 1372 |   -1.57 2893 |  -10.96 2324 |  Arkansas St.
2353  Laryn Scott               =  -1.37      220  |   -0.89 2378 |   -0.48 2108 |   -4.12 1813 |  Nicholls
2354  Giselle Eke               =  -1.38      113  |   +0.08 1482 |   -1.46 2831 |  -16.69 2652 |  West Florida
2355  Mylee Guinn               =  -1.38      132  |   -1.64 2846 |   +0.26 1323 |   +6.41  976 |  Rice
2356  Susan Fahnbulleh          =  -1.38      207  |   -0.92 2393 |   -0.46 2085 |  -22.88 2903 |  Southeastern La.
2357  Katie Duncan              =  -1.38      184  |   -0.62 2138 |   -0.76 2361 |  -11.12 2343 |  New Mexico
2358  Tabi Clark                =  -1.38      150  |   -1.86 2961 |   +0.48 1098 |   -8.14 2129 |  Utah Valley
2359  Allison Schwertner        =  -1.38      244  |   -0.66 2182 |   -0.73 2328 |   -7.83 2104 |  Boston U.
2360  Makiah Asidanya           =  -1.39      132  |   -1.19 2604 |   -0.20 1785 |   -4.81 1864 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Anna McCarn               =  -1.39      146  |   -1.22 2624 |   -0.17 1751 |  -18.82 2734 |  Lindenwood
2362  Nia Coleman               =  -1.39      291  |   -0.40 1943 |   -0.99 2562 |  -11.03 2332 |  West Florida
2363  Halle Dolliver            =  -1.39      318  |   -0.01 1567 |   -1.38 2792 |  -10.97 2326 |  Omaha
2364  Keira Hudson              =  -1.39      219  |   -1.48 2766 |   +0.08 1521 |   -4.07 1806 |  USC Upstate
2365  Matilde Motta             =  -1.39      185  |   -1.47 2760 |   +0.08 1535 |  -16.10 2630 |  McNeese
2366  Riley Smith               =  -1.40       96  |   -1.70 2883 |   +0.30 1279 |  -27.20 3014 |  Central Mich.
2367  Alex Brown                =  -1.40      121  |   -1.21 2619 |   -0.18 1767 |   -5.24 1898 |  Stony Brook
2368  Tia Bryant                =  -1.40      107  |   -0.54 2080 |   -0.86 2446 |  -24.22 2940 |  Gardner-Webb
2369  Ella Averill              =  -1.40      174  |   -1.41 2726 |   +0.01 1600 |   -3.83 1784 |  Fordham
2370  Rhianna Battles           =  -1.41      142  |   -1.17 2582 |   -0.23 1833 |  -15.64 2601 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Paula Pique               =  -1.41      362  |   -0.43 1976 |   -0.98 2546 |   -2.30 1656 |  Cleveland St.
2372  Samiya Jones              =  -1.41      142  |   -0.58 2112 |   -0.83 2415 |  -11.30 2354 |  Belmont
2373  Olivia Flynn              =  -1.41      215  |   -0.16 1695 |   -1.26 2735 |   -7.42 2062 |  IU Indy
2374  Maci Rhoades              =  -1.41      172  |   -0.66 2191 |   -0.75 2348 |  -15.33 2582 |  Valparaiso
2375  Elana Weisman             =  -1.42      267  |   -0.62 2146 |   -0.79 2380 |   -4.07 1804 |  Bucknell
2376  Kaila Francis             =  -1.42      135  |   -1.64 2849 |   +0.23 1359 |  -13.46 2485 |  Colgate
2377  Mylee Stiefel             =  -1.43      147  |   -0.82 2325 |   -0.60 2221 |  -11.09 2340 |  Western Ill.
2378  Teaira Kelley             =  -1.43      326  |   -0.45 1989 |   -0.98 2549 |  -10.72 2313 |  New Haven
2379  Amerie Flowers            =  -1.43      199  |   -0.48 2024 |   -0.95 2518 |   -7.67 2085 |  Indiana St.
2380  Siena Guttadauro          =  -1.43      215  |   +0.67  999 |   -2.10 3052 |   -6.51 2004 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Valerie Norwood           =  -1.43      114  |   -1.24 2638 |   -0.19 1773 |  -13.41 2480 |  New Mexico
2382  Amany Lopez               =  -1.43      166  |   -2.18 3055 |   +0.75  861 |  -15.23 2578 |  UNC Asheville
2383  Wesleigh Fergsuon         =  -1.44      147  |   -0.14 1675 |   -1.30 2756 |  -21.49 2842 |  Mount St. Mary's
2384  Erika Mace                =  -1.44      331  |   -0.84 2336 |   -0.61 2222 |  -11.00 2329 |  San Jose St.
2385  Laura Di Stefano          =  -1.44      158  |   -1.58 2820 |   +0.13 1451 |   +8.16  841 |  Tulsa
2386  Tali Fa'i                 =  -1.44      132  |   -1.36 2698 |   -0.08 1670 |   -2.79 1693 |  Sacramento St.
2387  Gloria Tony               =  -1.46      216  |   -1.21 2618 |   -0.24 1841 |   -6.89 2031 |  UNC Greensboro
2388  Aminata Sowe              =  -1.46      311  |   -0.77 2277 |   -0.68 2290 |   -5.74 1940 |  Louisiana
2389  Carley Hamilton           =  -1.46      132  |   -0.10 1643 |   -1.37 2789 |  -21.52 2844 |  McNeese
2390  Mya Zaccagnini            =  -1.47      148  |   +0.21 1366 |   -1.68 2926 |  -12.14 2405 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Nal'La Bennett            =  -1.47      261  |   -1.79 2921 |   +0.32 1264 |  -11.67 2378 |  Longwood
2392  Macy Wike                 =  -1.47      122  |   +0.29 1289 |   -1.76 2965 |   -5.93 1954 |  USC Upstate
2393  Nevaeh Williams           =  -1.47      190  |   -1.54 2801 |   +0.07 1542 |  -20.91 2815 |  Central Mich.
2394  Kendall Lacoste           =  -1.47      130  |   -0.81 2316 |   -0.66 2267 |  -15.40 2585 |  West Florida
2395  Alanah Pooler             =  -1.47      189  |   -0.96 2430 |   -0.51 2140 |  -13.91 2504 |  Alabama St.
2396  Maleyni Tolliver          =  -1.48      180  |   -0.49 2037 |   -0.98 2551 |  -15.82 2611 |  San Jose St.
2397  Constanza Aravena         =  -1.48      179  |   -1.15 2571 |   -0.32 1940 |  -12.69 2438 |  Valparaiso
2398  Tamia King                =  -1.48       89  |   -0.16 1704 |   -1.32 2765 |   +0.44 1450 |  Houston
2399  Chelsea Dike              =  -1.48       93  |   -1.15 2565 |   -0.33 1943 |  -15.65 2602 |  East Carolina
2400  Meg Lucas                 =  -1.48      347  |   -0.54 2072 |   -0.94 2509 |   -9.25 2217 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Tasha Chudy               =  -1.48      164  |   +0.30 1286 |   -1.78 2974 |  -14.06 2510 |  Lafayette
2402  Jessica Borders           =  -1.48      100  |   -0.78 2285 |   -0.70 2303 |  -21.71 2856 |  UTRGV
2403  Alondra Lizama            =  -1.49      102  |   -0.11 1654 |   -1.38 2790 |  -26.54 3003 |  Northern Ariz.
2404  Denika Lightbourne        =  -1.49      285  |   -0.19 1728 |   -1.30 2758 |   -7.74 2094 |  FGCU
2405  Ebba Zalamans             =  -1.49      178  |   -0.31 1840 |   -1.19 2691 |  -14.61 2540 |  West Florida
2406  Emma Kirby                =  -1.50      242  |   -1.28 2658 |   -0.22 1806 |  -10.76 2317 |  Sacred Heart
2407  Shariah Baynes            =  -1.50      199  |   -0.93 2399 |   -0.57 2185 |   +0.68 1425 |  UMBC
2408  Keileen Thompson-Edwards  =  -1.50      108  |   -1.61 2833 |   +0.11 1480 |  -35.24 3129 |  N.C. Central
2409  Mimi Moon                 =  -1.51      104  |   -0.99 2460 |   -0.51 2141 |  -11.86 2386 |  Cal St. Fullerton
2410  Falon Bedke               =  -1.51      106  |   -2.58 3133 |   +1.07  626 |   -2.74 1687 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Malohni Warren            =  -1.51      167  |   -1.09 2515 |   -0.42 2052 |  -17.16 2674 |  CSU Bakersfield
2412  Noelia Mourino            =  -1.51      145  |   -0.97 2438 |   -0.54 2166 |   -1.84 1618 |  San Francisco
2413  Londyn Walker             =  -1.51      219  |   -1.41 2725 |   -0.10 1685 |  -14.14 2515 |  Alabama St.
2414  Liz Murphy                =  -1.52      106  |   -0.34 1877 |   -1.18 2685 |   -9.33 2221 |  UT Arlington
2415  Devyn Quigley             =  -1.53      360  |   +0.33 1261 |   -1.86 2998 |  -17.79 2692 |  Penn St.
2416  Sydnie Rodriguez          =  -1.53      255  |   -0.79 2298 |   -0.73 2332 |  -11.61 2376 |  San Jose St.
2417  Alma Rashelbach           =  -1.53      132  |   -2.09 3023 |   +0.56 1026 |  -24.30 2945 |  Northern Ky.
2418  Tyra Robinson             =  -1.53      151  |   -1.32 2683 |   -0.21 1799 |  -11.48 2368 |  SIUE
2419  Zia-Daye Anderson         =  -1.53      311  |   +0.22 1358 |   -1.76 2962 |   -3.72 1772 |  Boise St.
2420  Leyla Minor               =  -1.53      216  |   -1.26 2648 |   -0.28 1895 |   -6.66 2015 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Braylee Winfrey           =  -1.54      232  |   -0.51 2044 |   -1.03 2597 |  -11.73 2383 |  SFA
2422  Graecyn Parahi            =  -1.54      205  |   -1.21 2613 |   -0.33 1946 |  -14.91 2553 |  UC Riverside
2423  Mya Skoff                 =  -1.54      352  |   -0.23 1760 |   -1.31 2763 |   -9.22 2214 |  Omaha
2424  Lauren Gerken             =  -1.54      331  |   -0.04 1599 |   -1.50 2855 |   -3.29 1734 |  Bowling Green
2425  Amiyah Ferguson           =  -1.54      186  |   -2.32 3089 |   +0.78  833 |   -2.45 1668 |  Bethune-Cookman
2426  Grecia Ferrer Leal        =  -1.55      311  |   -2.57 3132 |   +1.03  651 |   -4.60 1848 |  FIU
2427  Finley Kennedy            =  -1.55      268  |   -0.77 2278 |   -0.77 2366 |  -12.58 2428 |  West Florida
2428  Karson Martin             =  -1.55      416  |   -0.34 1882 |   -1.21 2705 |   -4.31 1823 |  Tennessee Tech
2429  Mackenzie Mori            =  -1.55       94  |   -1.02 2478 |   -0.53 2156 |  -20.75 2807 |  Maine
2430  Nisaa Muhammad            =  -1.55      148  |   -1.15 2569 |   -0.40 2024 |   -7.81 2101 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Carley Voce               =  -1.56       95  |   -1.35 2695 |   -0.20 1791 |  -17.82 2693 |  Lafayette
2432  Angela Le Faou            =  -1.56      214  |   -0.54 2074 |   -1.02 2591 |  -12.85 2447 |  Loyola Chicago
2433  Ryan Oldaker              =  -1.56      218  |   -1.36 2699 |   -0.20 1786 |   -8.51 2164 |  Marist
2434  Riley Milausnic           =  -1.56      116  |   -1.65 2856 |   +0.09 1507 |  -18.41 2718 |  UNC Asheville
2435  Desi Taylor               =  -1.56      205  |   -1.01 2468 |   -0.56 2177 |  -20.41 2797 |  UMES
2436  Inés Monteagudo           =  -1.56      133  |   +0.04 1522 |   -1.60 2905 |  -12.61 2431 |  Boston U.
2437  Caroline Thiel            =  -1.57      103  |   -0.87 2365 |   -0.70 2304 |   -9.58 2238 |  Charlotte
2438  Diana Szakolczi           =  -1.57      227  |   -0.69 2215 |   -0.88 2463 |  -22.31 2883 |  Southeastern La.
2439  Anna Lassan               =  -1.57      136  |   -0.72 2246 |   -0.85 2438 |  -10.66 2307 |  Detroit Mercy
2440  Emmanuelle Kaldjob        =  -1.57      158  |   -0.83 2329 |   -0.74 2339 |  -24.56 2952 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Jenna Twedt               =  -1.57      209  |   +0.24 1340 |   -1.81 2980 |  -21.21 2828 |  UNI
2442  Jayci Allen               =  -1.57      303  |   -0.61 2136 |   -0.95 2522 |   -4.25 1820 |  Indiana St.
2443  Mecca Alexander           =  -1.57      121  |   -1.00 2463 |   -0.57 2191 |  -23.80 2931 |  Cal Poly
2444  Amina Traore              =  -1.57      292  |   -0.56 2091 |   -1.01 2575 |   -1.58 1597 |  Marquette
2445  Kaylani Polk              =  -1.58      195  |   -0.65 2174 |   -0.93 2497 |  -15.99 2624 |  UC Riverside
2446  Elise Hill                =  -1.58      183  |   -2.05 3013 |   +0.47 1105 |   -3.57 1759 |  SMU
2447  Mya Cotto                 =  -1.58      312  |   -1.55 2803 |   -0.03 1628 |  -16.59 2644 |  Little Rock
2448  Anyra Wilson              =  -1.58      286  |   -1.18 2590 |   -0.41 2030 |   -4.82 1867 |  Nicholls
2449  Laia Izquierdo Altimira   =  -1.58      203  |   -1.80 2926 |   +0.21 1374 |   -6.33 1988 |  Manhattan
2450  Cece Bonner               =  -1.59      264  |   -0.38 1922 |   -1.20 2698 |  -12.47 2419 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Laniah Davis              =  -1.59      141  |   -1.32 2680 |   -0.27 1875 |  -12.26 2411 |  NIU
2452  Kristina Rakotobe         =  -1.59      202  |   -1.02 2473 |   -0.57 2187 |   -7.37 2060 |  UNC Greensboro
2453  Lucy Hood                 =  -1.59      146  |   -0.36 1900 |   -1.23 2717 |   -4.38 1824 |  ETSU
2454  Petra Bozan               =  -1.59      323  |   -0.32 1853 |   -1.27 2741 |  -17.05 2666 |  Penn St.
2455  Audrey Bhesania           =  -1.59      186  |   -1.25 2647 |   -0.33 1950 |  -14.84 2549 |  Saint Mary's (CA)
2456  Madison Davis             =  -1.59      282  |   -0.35 1889 |   -1.24 2726 |   -5.88 1950 |  Western Ill.
2457  Lilly Thomas              =  -1.59      240  |   +0.41 1195 |   -2.00 3030 |  -12.96 2453 |  Quinnipiac
2458  Mathis Dritz              =  -1.59      104  |   -0.93 2403 |   -0.67 2272 |  -10.00 2266 |  Columbia
2459  Abby Duchscherer          =  -1.59      120  |   -0.48 2028 |   -1.11 2646 |  -19.13 2750 |  North Dakota
2460  Cassidy Gladney           =  -1.60      189  |   -0.47 2018 |   -1.13 2659 |  -15.07 2569 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Gentry Baldwin            =  -1.60      383  |   -0.25 1778 |   -1.35 2778 |  -16.62 2645 |  Oral Roberts
2462  Liv Blomkvist             =  -1.60      192  |   -1.13 2550 |   -0.47 2099 |  -14.81 2548 |  Wyoming
2463  Fantasia James            =  -1.60      178  |   -1.51 2788 |   -0.09 1679 |  -10.26 2284 |  FIU
2464  Erin Edmonds              =  -1.60      280  |   -1.02 2479 |   -0.58 2201 |   +0.91 1405 |  New Hampshire
2465  Rosalie Mercille          =  -1.60      344  |   -0.17 1710 |   -1.44 2825 |  -10.87 2320 |  Loyola Chicago
2466  Anya George               =  -1.61      272  |   -1.69 2876 |   +0.08 1529 |  -20.02 2786 |  Coppin St.
2467  Elizaveta Filchagina      =  -1.61      106  |   -0.51 2048 |   -1.10 2638 |  -16.05 2626 |  Washington St.
2468  Brenae Jones-Grant        =  -1.61      215  |   -1.38 2714 |   -0.23 1828 |  -12.98 2454 |  Queens (NC)
2469  Emily Monson              =  -1.61      232  |   -0.47 2022 |   -1.14 2664 |  -10.20 2280 |  Jacksonville St.
2470  Sini Luukkonen            =  -1.61      277  |   -0.34 1870 |   -1.28 2743 |  -15.01 2564 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Makayla Minshall          =  -1.62      189  |   -0.68 2205 |   -0.94 2506 |  -16.88 2663 |  Queens (NC)
2472  Audrey Chen               =  -1.62      196  |   -0.69 2216 |   -0.93 2503 |   -9.98 2264 |  Cornell
2473  Lena Walz                 =  -1.62      285  |   -1.44 2742 |   -0.18 1763 |   -7.77 2099 |  Mercyhurst
2474  Juliana Aragon            =  -1.62      269  |   +0.57 1071 |   -2.19 3077 |   -6.40 1992 |  Cal St. Fullerton
2475  Kayla Lee                 =  -1.63      117  |   -0.79 2295 |   -0.83 2424 |  -10.29 2287 |  Bethune-Cookman
2476  Taylor Johnson            =  -1.63      134  |   -1.01 2472 |   -0.61 2234 |  -23.78 2930 |  Central Mich.
2477  Anna Campanelli           =  -1.63      176  |   -2.10 3026 |   +0.47 1108 |  -18.77 2729 |  Kent St.
2478  Kamora Morgan             =  -1.63      244  |   -1.02 2481 |   -0.61 2223 |  -15.85 2612 |  Morehead St.
2479  Hailey Jackson            =  -1.64      302  |   -0.16 1705 |   -1.47 2840 |   -4.45 1834 |  UAB
2480  Addison Klosterbuer       =  -1.64      174  |   -1.03 2483 |   -0.61 2232 |  -14.90 2552 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Erica Hall                =  -1.64      254  |   -0.06 1617 |   -1.58 2898 |  -11.01 2331 |  Mercyhurst
2482  Zoe Mesuch                =  -1.64      393  |   +0.41 1200 |   -2.05 3039 |   -7.52 2075 |  Navy
2483  Hailee Brennen            =  -1.65       99  |   -0.83 2332 |   -0.82 2404 |  -13.11 2464 |  IU Indy
2484  Dakota Alston             =  -1.65       96  |   -1.16 2577 |   -0.49 2116 |  -29.49 3068 |  Morgan St.
2485  Eva Love                  =  -1.65      152  |   -1.18 2601 |   -0.47 2095 |   -4.39 1828 |  Air Force
2486  Jazlyn Powell             =  -1.65      101  |   -0.65 2172 |   -1.00 2568 |  -22.70 2897 |  Lindenwood
2487  Jolie Bonderer            =  -1.66      203  |   -1.87 2968 |   +0.21 1373 |  -20.55 2801 |  Southeast Mo. St.
2488  Carlotta Cocuzza          =  -1.66      164  |   -0.67 2194 |   -0.99 2560 |   -9.76 2250 |  CSUN
2489  N'Kiyah Burge             =  -1.66      108  |   -0.94 2415 |   -0.72 2321 |  -18.05 2701 |  UIW
2490  Laynee Torres-Kahapea     =  -1.66      299  |   -0.92 2396 |   -0.74 2337 |  -15.76 2607 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Jasmine Perry             =  -1.66      236  |   +0.09 1474 |   -1.75 2961 |  -12.53 2425 |  Loyola Chicago
2492  Nykira Arrington          =  -1.66      126  |   -1.44 2746 |   -0.22 1809 |  -16.63 2649 |  Queens (NC)
2493  Genesis Harris            =  -1.66      195  |   -2.18 3053 |   +0.52 1065 |  -15.18 2574 |  Tennessee St.
2494  Olivia Smith              =  -1.67      308  |   -1.26 2651 |   -0.41 2031 |   -8.09 2125 |  IU Indy
2495  Mason Borcherding         =  -1.67      134  |   -0.84 2345 |   -0.83 2414 |   -8.34 2152 |  Boise St.
2496  Anna Becker               =  -1.67      314  |   -1.10 2527 |   -0.57 2186 |   -7.31 2056 |  Drake
2497  Kimora Berry              =  -1.67      122  |   -0.66 2185 |   -1.01 2573 |  -20.88 2814 |  Niagara
2498  Madison Ruff              =  -1.67      246  |   -1.84 2951 |   +0.16 1423 |  -10.87 2319 |  Winthrop
2499  Kiera Neal                =  -1.67      143  |   -1.17 2584 |   -0.50 2124 |   -7.19 2045 |  Bethune-Cookman
2500  Hana Abdel Aal            =  -1.67      204  |   -0.66 2186 |   -1.01 2577 |  -24.56 2950 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Megan Campbell            =  -1.68      140  |   +0.44 1173 |   -2.11 3055 |  -13.42 2481 |  Wright St.
2502  Achol Agok                =  -1.68      322  |   -2.12 3032 |   +0.44 1139 |   -3.34 1736 |  UMass Lowell
2503  Hannah Moss               =  -1.68      179  |   -0.46 2010 |   -1.22 2712 |   -2.66 1681 |  Western Caro.
2504  Haya Abdel Aal            =  -1.68      122  |   -1.44 2744 |   -0.24 1839 |  -28.66 3050 |  Bellarmine
2505  Kate McGinnis             =  -1.68      169  |   +0.02 1538 |   -1.71 2936 |  -12.18 2406 |  Belmont
2506  Saniah Tyler              =  -1.69      225  |   -1.79 2923 |   +0.11 1487 |  -14.42 2529 |  Lindenwood
2507  Saoirse Smart             =  -1.69      113  |   -1.09 2520 |   -0.59 2212 |  -22.56 2894 |  Presbyterian
2508  Paula Acin                =  -1.69      144  |   -2.16 3048 |   +0.47 1101 |  -10.05 2271 |  FIU
2509  Deborah Orianegbena       =  -1.69      291  |   +0.07 1491 |   -1.76 2963 |  -15.19 2576 |  South Alabama
2510  Cristina Jones            =  -1.69      322  |   -0.28 1813 |   -1.41 2809 |   -3.51 1756 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Jizelle James             =  -1.69      130  |   -2.07 3018 |   +0.38 1204 |  -13.77 2497 |  Norfolk St.
2512  Somah Kamara              =  -1.70      378  |   -0.62 2148 |   -1.07 2625 |  -13.40 2479 |  Tennessee St.
2513  Nyaluak Dak               =  -1.70      157  |   -0.85 2348 |   -0.85 2441 |  -15.23 2577 |  Omaha
2514  Missy Nuku                =  -1.70      221  |   -2.25 3073 |   +0.55 1029 |  -12.51 2423 |  Sacred Heart
2515  Audia Young               =  -1.70      100  |   -0.40 1937 |   -1.31 2762 |  -12.13 2404 |  Charlotte
2516  Evelyn Freeman            =  -1.70      176  |   -0.40 1944 |   -1.30 2760 |  -10.75 2315 |  Tennessee Tech
2517  Meegan Fahy               =  -1.71      266  |   -0.76 2272 |   -0.94 2508 |   -3.91 1791 |  Purdue Fort Wayne
2518  Ashari Cassell            =  -1.71      164  |   -0.41 1957 |   -1.30 2754 |  -10.98 2327 |  Cal St. Fullerton
2519  Feryal Defne Atli         =  -1.71      242  |   +0.18 1390 |   -1.89 3005 |   -9.39 2223 |  App State
2520  Julia Hall                =  -1.71      270  |   -0.46 2009 |   -1.26 2736 |   -8.62 2171 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Charlese McClendon        =  -1.72      200  |   -1.18 2595 |   -0.53 2157 |  -14.58 2539 |  Alabama St.
2522  Stephanie Utomi           =  -1.72      299  |   -1.46 2756 |   -0.25 1854 |   -5.28 1902 |  Detroit Mercy
2523  Payton Rechlicz           =  -1.72      379  |   -0.70 2235 |   -1.02 2579 |   -7.94 2109 |  Milwaukee
2524  Kamrah Banks              =  -1.72      129  |   -1.51 2786 |   -0.21 1802 |  -23.56 2924 |  Penn St.
2525  Zoe Richardson            =  -1.72      129  |   -1.82 2942 |   +0.10 1497 |  -10.02 2267 |  USC Upstate
2526  Madeline Gibbs            =  -1.73      148  |   +0.05 1514 |   -1.77 2971 |   -5.12 1884 |  Eastern Wash.
2527  Kateri Poole              =  -1.73      172  |   -0.97 2437 |   -0.76 2355 |   +3.74 1189 |  Arkansas
2528  Kayla Stidham             =  -1.73      133  |   -1.23 2631 |   -0.50 2128 |   -6.56 2006 |  Bowling Green
2529  Dylan Swindle             =  -1.73      264  |   +0.21 1370 |   -1.94 3018 |   -7.43 2064 |  Cal St. Fullerton
2530  Kendall Mosley            =  -1.74       94  |   -1.07 2504 |   -0.67 2278 |  -12.96 2451 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Makylah Moore             =  -1.74      289  |   -0.36 1905 |   -1.38 2791 |  -18.85 2735 |  UMES
2532  Peyton Bradley            =  -1.74      247  |   -0.24 1769 |   -1.50 2851 |   -6.48 1999 |  UAB
2533  Jordan Meulemans          =  -1.74      300  |   -0.00 1561 |   -1.74 2955 |   -5.31 1907 |  Marquette
2534  Leila Nunez               =  -1.74      342  |   -1.16 2573 |   -0.58 2202 |  -11.90 2390 |  LIU
2535  Carla Baguda              =  -1.74      130  |   -1.30 2674 |   -0.44 2072 |  -21.66 2851 |  Samford
2536  Liana Salamone            =  -1.75      326  |   -1.36 2696 |   -0.39 2008 |  -12.24 2410 |  Central Conn. St.
2537  Lara Langermann           =  -1.76      388  |   -0.78 2279 |   -0.99 2552 |   -5.83 1946 |  UAlbany
2538  Sophie Alexander          =  -1.76      104  |   -1.86 2966 |   +0.10 1493 |   -9.94 2260 |  Bowling Green
2539  Meioshe Mason             =  -1.76      192  |   -0.69 2225 |   -1.07 2620 |  -18.50 2720 |  Eastern Ill.
2540  Aina Perez Mesquida       =  -1.76      198  |   -1.32 2682 |   -0.44 2069 |   -8.06 2119 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Maya Robinson             =  -1.76      103  |   -1.10 2522 |   -0.67 2274 |  -16.84 2660 |  Winthrop
2542  Pearson McVay             =  -1.76      114  |   -1.75 2900 |   -0.01 1616 |  -22.22 2879 |  Little Rock
2543  Kailey Starks             =  -1.76      230  |   -0.57 2098 |   -1.19 2694 |   -9.10 2204 |  Western Mich.
2544  Taler Thornton            =  -1.76      201  |   -1.15 2564 |   -0.61 2231 |  -15.00 2562 |  Jackson St.
2545  Karly Fischer             =  -1.77      213  |   -1.45 2752 |   -0.32 1936 |   -9.88 2257 |  Marist
2546  Tiauna King               =  -1.77      237  |   -0.87 2364 |   -0.90 2479 |  -10.47 2294 |  Troy
2547  Samaria Taylor            =  -1.77       94  |   -1.40 2718 |   -0.37 1986 |  -29.26 3065 |  Morehead St.
2548  Rebecca Moors             =  -1.77      231  |   -0.35 1887 |   -1.42 2814 |  -11.23 2350 |  Hawaii
2549  Mya Crawford              =  -1.77      282  |   -1.18 2598 |   -0.59 2204 |   -9.59 2239 |  Drake
2550  Maya Zilbershlag          =  -1.77      148  |   -1.03 2487 |   -0.74 2340 |   -1.52 1590 |  Purdue


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Yonta Vaughn              =  -1.77      280  |   -0.43 1975 |   -1.34 2771 |  -29.05 3060 |  Morgan St.
2552  Paulina Reichenauer       =  -1.78      102  |   -1.26 2652 |   -0.52 2144 |  -18.86 2736 |  Queens (NC)
2553  Ashanti Dias              =  -1.78      189  |   -0.70 2234 |   -1.08 2629 |  -21.02 2823 |  Long Beach St.
2554  Hannah Richardson         =  -1.78      137  |   -0.38 1920 |   -1.40 2803 |  -19.45 2768 |  Lipscomb
2555  Anise Geiger              =  -1.79      155  |   +0.56 1081 |   -2.35 3107 |  -30.63 3085 |  Delaware St.
2556  Charlotte Adams-Lopez     =  -1.79      323  |   -0.31 1846 |   -1.48 2842 |   -6.35 1990 |  Brown
2557  Mildred Dibua             =  -1.79      262  |   -0.98 2447 |   -0.82 2405 |   -6.76 2021 |  East Carolina
2558  Page Greenburg            =  -1.80      168  |   -0.79 2292 |   -1.01 2570 |   -9.18 2211 |  Robert Morris
2559  Dru Carlton               =  -1.80      265  |   +1.06  733 |   -2.85 3155 |  -23.07 2906 |  Morgan St.
2560  Keiryn McGuff             =  -1.80       93  |   -0.99 2457 |   -0.81 2399 |   -6.28 1982 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Zoie Lofton               =  -1.80       94  |   -1.29 2666 |   -0.51 2131 |  -28.26 3041 |  Stetson
2562  Charlotte Abraham         =  -1.81      344  |   -1.18 2592 |   -0.63 2249 |   -7.64 2083 |  Washington St.
2563  Chrishawn Coleman         =  -1.81      295  |   -0.45 1993 |   -1.36 2784 |  -15.75 2605 |  Kansas City
2564  Ophir Weintraub           =  -1.81      145  |   -1.83 2947 |   +0.01 1589 |  -25.04 2969 |  FDU
2565  Ava Lamonica              =  -1.81      378  |   -1.50 2781 |   -0.31 1932 |   -9.73 2247 |  Buffalo
2566  Aeris Macon               =  -1.81      198  |   -0.93 2413 |   -0.88 2459 |  -20.22 2792 |  Grambling
2567  Olivia Young              =  -1.82      376  |   -1.56 2811 |   -0.26 1862 |   -5.69 1936 |  Brown
2568  Marckalia Celestine       =  -1.82      145  |   -1.67 2870 |   -0.15 1730 |   -7.98 2114 |  North Ala.
2569  Bailey Breen              =  -1.82      133  |   -1.27 2654 |   -0.55 2171 |  -21.36 2835 |  Maine
2570  Senoj Jones               =  -1.82      314  |   -1.64 2847 |   -0.18 1761 |  -16.13 2631 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Naiya Carney              =  -1.82      174  |   -2.29 3080 |   +0.47 1111 |  -18.91 2737 |  A&M-Corpus Christi
2572  Breayah Jefferson         =  -1.82      139  |   -0.87 2367 |   -0.95 2516 |  -22.35 2887 |  Morehead St.
2573  Trista Whitney            =  -1.83       96  |   -0.28 1818 |   -1.54 2876 |  -23.30 2917 |  UMES
2574  Claudia Crespo Sanchez    =  -1.83      161  |   -1.11 2535 |   -0.72 2325 |  -25.46 2981 |  Merrimack
2575  Ana Conde                 =  -1.83      150  |   -0.84 2339 |   -0.99 2561 |  -20.59 2803 |  Denver
2576  Jana Nogues               =  -1.84      343  |   -1.40 2722 |   -0.43 2059 |  -11.37 2362 |  Valparaiso
2577  Kayla Lorenz              =  -1.84      221  |   -0.87 2366 |   -0.97 2534 |  -13.14 2466 |  San Jose St.
2578  Alexis Davis              =  -1.84      204  |   -1.76 2903 |   -0.08 1667 |  -16.15 2632 |  Norfolk St.
2579  Chloe Gannon              =  -1.84      183  |   -0.38 1924 |   -1.46 2830 |  -17.92 2698 |  Southern Ind.
2580  Janette Aarnio            =  -1.84      363  |   +0.41 1194 |   -2.25 3088 |  -18.54 2723 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Lexi Castator             =  -1.84      240  |   -0.44 1978 |   -1.41 2804 |   -3.72 1773 |  USC Upstate
2582  Asiah Baxter              =  -1.85      203  |   -1.25 2646 |   -0.59 2210 |   -9.47 2228 |  Ohio
2583  Dalanna Carter            =  -1.85      290  |   -0.41 1959 |   -1.44 2826 |   -8.64 2172 |  Old Dominion
2584  Kaylin Jackson            =  -1.85      168  |   -1.72 2889 |   -0.14 1722 |   -4.12 1812 |  SMU
2585  Dalayja Hurt-Floyd        =  -1.85      174  |   -1.77 2913 |   -0.08 1666 |  -35.57 3131 |  Southern U.
2586  Eszter Turi               =  -1.85      127  |   -0.85 2349 |   -1.01 2569 |  -28.94 3057 |  Saint Peter's
2587  Lily Espelet              =  -1.85      267  |   -0.84 2341 |   -1.01 2576 |  -14.69 2545 |  UT Martin
2588  Violet McNece             =  -1.85      273  |   -1.62 2838 |   -0.23 1830 |  -15.01 2563 |  Lindenwood
2589  Kensley Feltner           =  -1.86      372  |   -0.36 1902 |   -1.50 2850 |  -13.72 2493 |  Morehead St.
2590  Kyra Taylor               =  -1.86      113  |   -1.96 2986 |   +0.10 1491 |  -15.99 2623 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  MADDIE.PENNEY             =  -1.86      255  |   -0.86 2362 |   -1.00 2566 |  -15.63 2599 |  UT Martin
2592  Maliyah Lofton            =  -1.86      238  |   -1.59 2823 |   -0.27 1888 |   -3.15 1725 |  Mercer
2593  Kaylee Ward               =  -1.88      181  |   -0.19 1729 |   -1.69 2930 |  -20.94 2817 |  Oral Roberts
2594  NyAsia McKelvey           =  -1.88      261  |   -2.35 3094 |   +0.47 1113 |  -13.80 2499 |  Central Conn. St.
2595  Danijela Kujovic          =  -1.88      176  |   -0.58 2107 |   -1.30 2757 |  -21.38 2836 |  Long Beach St.
2596  Chloe Donnell             =  -1.89      200  |   -0.45 2004 |   -1.43 2822 |  -23.97 2934 |  Northwestern St.
2597  Cadence Dykstra           =  -1.89      277  |   -2.20 3062 |   +0.31 1273 |  -14.56 2537 |  Lindenwood
2598  Olivia Austin             =  -1.89      245  |   -2.30 3083 |   +0.41 1174 |   -5.63 1931 |  Dartmouth
2599  Atreonia Garner           =  -1.89      110  |   -1.63 2844 |   -0.26 1871 |  -22.14 2871 |  Little Rock
2600  Tylissa Henderson         =  -1.90      247  |   -0.54 2079 |   -1.35 2780 |  -19.86 2781 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Avery Knapp               =  -1.90      126  |   -0.88 2374 |   -1.02 2586 |  -25.00 2967 |  Cal Poly
2602  Jada Bates                =  -1.90      256  |   -0.78 2284 |   -1.12 2651 |  -11.72 2381 |  N.C. A&T
2603  Makayla Roberson          =  -1.90      289  |   -0.68 2202 |   -1.23 2719 |  -14.94 2558 |  Samford
2604  Jameela James             =  -1.90      132  |   -1.12 2541 |   -0.79 2376 |   -9.14 2207 |  Saint Louis
2605  Ana Oliveira Dias         =  -1.91      241  |   -0.83 2331 |   -1.08 2627 |  -17.08 2669 |  Georgia St.
2606  Kamryn Wilson             =  -1.91      251  |   -0.96 2431 |   -0.95 2513 |   -9.15 2208 |  Lamar University
2607  Sophia Rampulla           =  -1.91      125  |   -0.76 2266 |   -1.15 2671 |  -15.85 2613 |  Milwaukee
2608  Katie Ledden              =  -1.91       95  |   -1.66 2862 |   -0.25 1849 |  -18.70 2727 |  Sacred Heart
2609  Kamryn Grant              =  -1.91      205  |   -1.45 2747 |   -0.47 2093 |  -16.83 2659 |  Florida A&M
2610  Ana Zesati                =  -1.91      182  |   -0.79 2291 |   -1.12 2652 |  -10.75 2316 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Taliah Martin             =  -1.92      111  |   -0.88 2370 |   -1.04 2604 |  -20.84 2813 |  Troy
2612  Amber Furch               =  -1.92      159  |   -0.62 2141 |   -1.30 2755 |  -22.54 2892 |  Long Beach St.
2613  Layke Fields              =  -1.92      144  |   -2.32 3087 |   +0.40 1179 |  -10.52 2299 |  Mercyhurst
2614  Riley Rismiller           =  -1.92      202  |   -0.78 2280 |   -1.14 2665 |  -18.80 2733 |  Kent St.
2615  Lana Korićanac            =  -1.92      133  |   -1.15 2568 |   -0.77 2363 |  -19.18 2751 |  Eastern Ill.
2616  Savannah Rowland          =  -1.92      158  |   -1.56 2813 |   -0.36 1978 |  -31.41 3093 |  Bellarmine
2617  Alli Harness              =  -1.93      117  |   -1.52 2792 |   -0.41 2034 |  -13.78 2498 |  Western Mich.
2618  Alyssa Bowen              =  -1.94      143  |   -0.73 2252 |   -1.21 2700 |  -19.57 2770 |  Utah Tech
2619  Arlisha Boston            =  -1.94       99  |   -1.22 2626 |   -0.72 2317 |  -18.33 2717 |  Hampton
2620  Zoe Guice                 =  -1.94      240  |   -0.59 2118 |   -1.35 2775 |  -18.44 2719 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Sidney Smith              =  -1.94      164  |   -0.32 1859 |   -1.62 2908 |   -9.44 2226 |  Elon
2622  Mikayla Parks             =  -1.95      268  |   -0.09 1640 |   -1.86 2999 |   +4.50 1122 |  Kansas St.
2623  Acacia Hayes              =  -1.95      218  |   -1.59 2824 |   -0.36 1975 |  -22.48 2890 |  Utah St.
2624  Hayden Kaut               =  -1.95      117  |   +0.14 1434 |   -2.09 3048 |  -15.78 2608 |  Montana
2625  Mydrea Moore              =  -1.95      253  |   -1.61 2831 |   -0.35 1966 |  -17.03 2665 |  CSU Bakersfield
2626  London Gamble             =  -1.95      194  |   -1.30 2672 |   -0.66 2264 |  -16.76 2654 |  UC Riverside
2627  Yolanda Floyd             =  -1.96      235  |   -0.84 2337 |   -1.12 2649 |  -18.10 2707 |  Presbyterian
2628  Kennedy Horton            =  -1.96      154  |   -0.95 2423 |   -1.01 2574 |  -21.59 2846 |  UT Martin
2629  Avery Simmons             =  -1.96      122  |   -0.68 2209 |   -1.28 2746 |  -14.17 2516 |  Loyola Maryland
2630  Jessica Woods             =  -1.96      337  |   -0.54 2071 |   -1.43 2819 |  -16.63 2646 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Sarah Baker               =  -1.96      178  |   -1.35 2692 |   -0.61 2233 |   -9.91 2259 |  Youngstown St.
2632  Carla Subirats            =  -1.97      243  |   -2.20 3061 |   +0.23 1355 |   -7.77 2098 |  UMass Lowell
2633  Elliott Jessup            =  -1.97      149  |   -1.33 2685 |   -0.64 2256 |  -16.76 2656 |  Alabama St.
2634  Kylie Morris              =  -1.97      162  |   -0.73 2248 |   -1.25 2732 |  -16.52 2641 |  LIU
2635  Irene Asensio Mañosa      =  -1.97      153  |   -1.10 2523 |   -0.88 2458 |  -12.59 2429 |  Ohio
2636  Cece McNair               =  -1.98      182  |   -0.62 2144 |   -1.36 2782 |  -12.71 2439 |  Milwaukee
2637  Elle Snyder               =  -1.98      253  |   -2.24 3069 |   +0.26 1320 |  -12.19 2408 |  Quinnipiac
2638  Lexi Salazar              =  -1.98      221  |   -0.41 1953 |   -1.57 2895 |  -11.45 2366 |  American
2639  Rayne Durant              =  -1.98      274  |   -1.29 2665 |   -0.69 2292 |   -7.72 2092 |  Howard
2640  Jayden Terry              =  -1.99      279  |   +0.63 1020 |   -2.62 3139 |  -15.93 2618 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Morane Dossou             =  -1.99      225  |   +0.06 1499 |   -2.06 3041 |   -6.76 2022 |  UT Arlington
2642  Molly Joyce               =  -2.00      318  |   -1.50 2778 |   -0.50 2125 |   -0.55 1520 |  South Dakota
2643  Emily VanTimmeren         =  -2.00      164  |   -1.15 2561 |   -0.85 2436 |  -13.07 2461 |  Western Mich.
2644  Kelsey Langston           =  -2.00      230  |   -2.24 3070 |   +0.24 1344 |  -11.69 2380 |  Cornell
2645  Reneyia Pickering         =  -2.00      223  |   -0.57 2100 |   -1.43 2817 |  -11.20 2348 |  Lafayette
2646  Da'Naya Ross              =  -2.00      351  |   +0.18 1392 |   -2.18 3074 |  -20.06 2788 |  Grambling
2647  Tyla Heard                =  -2.00      314  |   -1.18 2594 |   -0.82 2410 |  -12.71 2440 |  Akron
2648  Jayden Sonnenberg         =  -2.01       93  |   -0.92 2397 |   -1.08 2630 |  -23.68 2929 |  North Dakota
2649  Katie Criswell            =  -2.01      218  |   -1.15 2566 |   -0.86 2447 |  -12.99 2456 |  Belmont
2650  Nalah Smith               =  -2.01      189  |   -1.75 2897 |   -0.26 1869 |  -12.06 2399 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Maggie Hartwig            =  -2.01       92  |   -0.85 2352 |   -1.16 2680 |  -19.27 2753 |  South Dakota St.
2652  Mikaylah Manley           =  -2.01      130  |   -0.86 2359 |   -1.15 2672 |  -13.93 2505 |  Louisiana
2653  Riley Talbert             =  -2.01      283  |   -0.39 1926 |   -1.63 2912 |  -14.02 2509 |  Kennesaw St.
2654  Jayleen Jones             =  -2.02      261  |   -0.60 2123 |   -1.42 2812 |  -21.13 2825 |  Coppin St.
2655  Gia Powell                =  -2.02      284  |   -1.30 2673 |   -0.72 2324 |   -7.72 2091 |  Brown
2656  Jawelle Daquin            =  -2.02      155  |   -1.84 2955 |   -0.18 1759 |  -27.37 3018 |  Central Mich.
2657  McKenna Hoyt              =  -2.02       96  |   -0.82 2324 |   -1.20 2699 |  -21.45 2840 |  Longwood
2658  Kambili Nelson            =  -2.02      155  |   -1.19 2605 |   -0.83 2416 |  -23.82 2933 |  Mississippi Val.
2659  Riley Stoker              =  -2.02      113  |   -0.40 1950 |   -1.62 2910 |  -12.84 2446 |  App State
2660  Jesslynn Jalomo           =  -2.03      172  |   -0.92 2389 |   -1.11 2645 |  -17.05 2667 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Skyla Mastronardi         =  -2.03      127  |   -1.17 2585 |   -0.85 2440 |  -10.02 2268 |  William & Mary
2662  Nandinkhusel Nyamjav      =  -2.03      294  |   +0.12 1446 |   -2.15 3067 |  -14.85 2550 |  Tennessee St.
2663  Evelini Smith             =  -2.03      151  |   +0.06 1507 |   -2.09 3047 |   -8.21 2137 |  Oregon St.
2664  Kimora Fagan              =  -2.03      101  |   -0.40 1949 |   -1.63 2914 |  -21.39 2837 |  Kansas City
2665  Ava Miller                =  -2.04      120  |   -2.45 3114 |   +0.41 1170 |   -8.36 2153 |  South Dakota
2666  Comari Mitchell           =  -2.04      149  |   -2.36 3102 |   +0.32 1261 |   -9.39 2225 |  Hofstra
2667  Ashantay Noble            =  -2.04      193  |   -2.26 3074 |   +0.22 1369 |  -17.47 2679 |  Queens (NC)
2668  Hannah Wallace            =  -2.04      127  |   -1.46 2754 |   -0.58 2200 |  -16.66 2651 |  Sam Houston
2669  Ciona Wells               =  -2.04      199  |   -1.81 2934 |   -0.23 1834 |  -15.42 2588 |  North Dakota
2670  Ava Stoller               =  -2.04      377  |   -1.03 2491 |   -1.01 2572 |  -17.59 2686 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Deniya Thornton           =  -2.05      210  |   -1.78 2914 |   -0.27 1890 |  -33.38 3114 |  Southern U.
2672  Olivia Poulivaati         =  -2.05      265  |   -0.49 2033 |   -1.56 2887 |  -13.26 2474 |  Nevada
2673  Raegan Starks             =  -2.05      268  |   -0.99 2459 |   -1.06 2615 |  -13.09 2463 |  Tennessee St.
2674  Karen Nimo                =  -2.05      311  |   -1.30 2671 |   -0.75 2353 |  -20.78 2810 |  Coppin St.
2675  Kyra Webb                 =  -2.06      152  |   -1.81 2932 |   -0.25 1847 |  -12.40 2416 |  Hawaii
2676  Dekyra Mitchell           =  -2.06      129  |   -0.82 2328 |   -1.23 2721 |  -35.05 3128 |  Alcorn
2677  Ndeye Sokhna Konteye      =  -2.07       96  |   -1.56 2809 |   -0.51 2134 |  -17.72 2690 |  Bethune-Cookman
2678  Tuana Coskun              =  -2.07      266  |   -1.60 2829 |   -0.46 2088 |   -8.40 2158 |  East Carolina
2679  Tove Caesar               =  -2.07      259  |   -0.49 2036 |   -1.58 2899 |  -20.58 2802 |  Houston Christian
2680  Shiloh Kalenga            =  -2.07      240  |   -0.31 1844 |   -1.76 2967 |  -18.31 2716 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  McKayla Miller            =  -2.07      327  |   -1.21 2615 |   -0.86 2451 |  -14.68 2543 |  Lipscomb
2682  Draya Wacker              =  -2.08      111  |   -0.36 1896 |   -1.72 2945 |  -11.57 2375 |  Weber St.
2683  Brooke Paquette           =  -2.08      277  |   -1.48 2763 |   -0.61 2224 |  -22.20 2877 |  Stonehill
2684  Adriana Blazquez          =  -2.09      271  |   -0.86 2355 |   -1.23 2718 |  -10.55 2302 |  SIUE
2685  Maddie Kiper              =  -2.09      105  |   -2.22 3067 |   +0.13 1459 |  -24.26 2943 |  Kent St.
2686  Ashley Childers           =  -2.09      175  |   -0.97 2436 |   -1.13 2655 |  -11.07 2336 |  Cornell
2687  Kristen Johnson           =  -2.10      183  |   -0.91 2386 |   -1.19 2690 |  -18.78 2731 |  Florida A&M
2688  Jarius Powers             =  -2.10      227  |   -1.79 2922 |   -0.31 1925 |  -15.56 2594 |  Lindenwood
2689  Fleur Gamal               =  -2.10      195  |   -1.53 2799 |   -0.57 2183 |  -15.02 2565 |  Colgate
2690  Abby Eller                =  -2.10      119  |   -1.69 2878 |   -0.41 2038 |  -21.45 2838 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Gianna Nichols            =  -2.11      311  |   -0.54 2075 |   -1.57 2891 |  -19.31 2759 |  Le Moyne
2692  Taniya Lawson             =  -2.11      210  |   -1.89 2971 |   -0.22 1815 |  -33.05 3109 |  Southern U.
2693  Jesstynie Scott           =  -2.12      246  |   -1.32 2681 |   -0.79 2382 |  -12.96 2452 |  Longwood
2694  Kenedie Haruna            =  -2.12      196  |   -1.43 2736 |   -0.69 2299 |  -19.72 2777 |  Niagara
2695  Lily Esparza              =  -2.12      108  |   -1.18 2589 |   -0.94 2510 |  -26.98 3012 |  Denver
2696  Ava Black                 =  -2.13      316  |   -1.01 2470 |   -1.13 2656 |  -17.51 2681 |  Penn St.
2697  Rachel Griffin            =  -2.14      132  |   -1.74 2893 |   -0.40 2023 |  -21.01 2821 |  Alabama St.
2698  Maddy Rendall             =  -2.14       97  |   -0.11 1652 |   -2.03 3036 |  -17.39 2678 |  West Florida
2699  Simone Lewis              =  -2.14      137  |   -1.39 2715 |   -0.75 2346 |  -14.92 2554 |  Holy Cross
2700  Angie Smith               =  -2.15      226  |   -1.85 2960 |   -0.29 1909 |  -15.41 2587 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Olivia Johnson            =  -2.15      150  |   -2.40 3107 |   +0.25 1333 |  -18.75 2728 |  UNC Asheville
2702  Elise Jaeger              =  -2.15      268  |   -0.60 2124 |   -1.55 2880 |  -19.61 2771 |  UNI
2703  Mya Alston                =  -2.16      162  |   -0.58 2106 |   -1.58 2900 |  -15.70 2604 |  Quinnipiac
2704  Aaliyah Grant             =  -2.16      252  |   -1.80 2928 |   -0.36 1980 |  -25.71 2984 |  N.C. Central
2705  Anistan Leu               =  -2.16      186  |   -1.57 2818 |   -0.59 2207 |  -15.79 2609 |  Omaha
2706  Adlee Blacklock           =  -2.16      321  |   -0.73 2253 |   -1.43 2820 |  -12.63 2435 |  San Jose St.
2707  Nevaeh Dickman            =  -2.16      407  |   -1.00 2466 |   -1.17 2681 |  -17.49 2680 |  Eastern Ill.
2708  Aniya Finger              =  -2.17       93  |   -1.32 2684 |   -0.84 2429 |  -17.24 2675 |  Troy
2709  Savannah Stoker           =  -2.17      284  |   +0.75  942 |   -2.92 3160 |  -16.04 2625 |  Utah Tech
2710  Maddie Vejsicky           =  -2.17      242  |   -0.77 2275 |   -1.40 2800 |  -14.42 2528 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Kristen Kelly             =  -2.17      312  |   -1.57 2819 |   -0.60 2217 |  -19.30 2757 |  Merrimack
2712  Kylani Rookstool          =  -2.18      404  |   +0.16 1409 |   -2.34 3104 |  -16.63 2650 |  Utah St.
2713  LeAire Nicks              =  -2.18      149  |   -1.80 2927 |   -0.38 1998 |  -21.61 2848 |  Norfolk St.
2714  Chasity Wilson            =  -2.18      191  |   -1.36 2697 |   -0.82 2411 |  -25.14 2973 |  UMES
2715  Madisyn Moore-Nicholson   =  -2.19      158  |   -1.29 2668 |   -0.89 2471 |  -15.11 2572 |  American
2716  Aaliyah Gayles            =  -2.19      295  |   -0.42 1965 |   -1.77 2970 |  -20.27 2795 |  Utah St.
2717  Voldie Basana             =  -2.19      143  |   -1.92 2978 |   -0.27 1880 |  -15.50 2590 |  Providence
2718  Kayla Solomon             =  -2.19      325  |   -1.81 2939 |   -0.38 1997 |   -4.84 1868 |  UMass Lowell
2719  Nicole Willardson         =  -2.20      236  |   -0.98 2454 |   -1.21 2708 |   -7.36 2059 |  Weber St.
2720  Ne'vaeh Buntley           =  -2.20      204  |   -0.50 2039 |   -1.70 2935 |  -15.98 2622 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Kyera Thornsbury          =  -2.20      235  |   -0.33 1861 |   -1.88 3004 |  -11.92 2392 |  Jacksonville St.
2722  Jakyra Jackson            =  -2.20      244  |   -0.57 2099 |   -1.63 2916 |  -21.61 2847 |  Ark.-Pine Bluff
2723  Kamryn McLaurin           =  -2.21      215  |   -1.80 2930 |   -0.40 2026 |  -22.01 2866 |  UTRGV
2724  Jordyn Coleman            =  -2.21      113  |   -1.45 2750 |   -0.76 2354 |  -18.78 2732 |  Delaware
2725  Anna Rodgers              =  -2.21      250  |   -1.94 2981 |   -0.28 1894 |  -24.70 2960 |  Bellarmine
2726  Kaliya Perry              =  -2.21      266  |   -0.92 2395 |   -1.29 2750 |  -20.93 2816 |  UMES
2727  Regan Juenemann           =  -2.22       94  |   -1.64 2848 |   -0.57 2190 |  -23.11 2910 |  Omaha
2728  Olivia Smith              =  -2.22      358  |   -0.69 2217 |   -1.53 2867 |  -15.76 2606 |  UT Martin
2729  Janavia Gage              =  -2.22      133  |   -1.96 2983 |   -0.26 1868 |  -11.42 2365 |  Charlotte
2730  Ane Valle                 =  -2.22      284  |   -1.86 2965 |   -0.36 1976 |  -12.08 2401 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Persais Williams          =  -2.22      182  |   -1.48 2764 |   -0.74 2342 |  -20.46 2798 |  Florida A&M
2732  Alia Cordone              =  -2.23      101  |   -2.08 3022 |   -0.15 1732 |  -10.21 2281 |  New Hampshire
2733  Celina Vilcinskas         =  -2.23      188  |   -2.12 3033 |   -0.11 1698 |  -24.84 2965 |  Charleston So.
2734  Lakresha Edwards          =  -2.23      357  |   -1.40 2717 |   -0.84 2425 |   -1.59 1600 |  Fordham
2735  Mariah Jones              =  -2.24      125  |   -0.89 2376 |   -1.35 2774 |  -27.28 3017 |  Delaware St.
2736  Mariah Reed-Jones         =  -2.24      223  |   -1.57 2816 |   -0.67 2279 |  -24.25 2942 |  Mississippi Val.
2737  Laura Frances Willis      =  -2.24      185  |   -1.65 2854 |   -0.59 2213 |  -18.56 2724 |  A&M-Corpus Christi
2738  Hailey Smith              =  -2.24      218  |   -1.44 2741 |   -0.81 2396 |  -13.76 2496 |  IU Indy
2739  Jaida Cameron             =  -2.24      181  |   -1.02 2475 |   -1.23 2716 |  -22.63 2895 |  UMES
2740  Kiara Williams            =  -2.24      215  |   -1.29 2661 |   -0.96 2524 |  -14.09 2513 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Simran Williams           =  -2.25      108  |   -1.75 2902 |   -0.49 2118 |  -37.43 3150 |  Morgan St.
2742  Maya Summerville          =  -2.25      128  |   -1.76 2905 |   -0.49 2114 |  -13.43 2483 |  Northeastern
2743  Gemma Wichmann            =  -2.25      208  |   -1.67 2867 |   -0.58 2196 |  -14.71 2546 |  Loyola Chicago
2744  Mariah Hardy              =  -2.25      154  |   -1.60 2825 |   -0.65 2263 |  -10.83 2318 |  Bucknell
2745  Paris Bass                =  -2.25      125  |   -2.01 2999 |   -0.24 1842 |  -24.59 2953 |  Chicago St.
2746  Emilie Sorensen           =  -2.25      316  |   -1.37 2701 |   -0.89 2467 |   -8.77 2180 |  NIU
2747  Kyori Lloyd               =  -2.26      113  |   -1.50 2784 |   -0.75 2352 |  -23.22 2913 |  UC Riverside
2748  Venla Ulander             =  -2.26      186  |   -1.67 2866 |   -0.59 2208 |  -15.10 2571 |  North Ala.
2749  ALEX.CROUSE               =  -2.26      202  |   -0.79 2296 |   -1.47 2838 |  -14.40 2526 |  SFA
2750  Miracle Akpotayobo        =  -2.27       92  |   -1.48 2771 |   -0.78 2370 |  -31.80 3098 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Summer Henderson          =  -2.27      102  |   -1.84 2956 |   -0.42 2053 |  -21.66 2852 |  Winthrop
2752  Arissa Jenkins            =  -2.27       97  |   -1.03 2484 |   -1.24 2730 |  -22.14 2872 |  Kennesaw St.
2753  Azjah Reeves              =  -2.27      212  |   -1.06 2501 |   -1.21 2703 |  -20.39 2796 |  Presbyterian
2754  Laura Vera Ramirez        =  -2.27      321  |   -1.56 2814 |   -0.71 2314 |   -9.69 2245 |  New Haven
2755  Brenna Rucker             =  -2.28      295  |   -1.66 2861 |   -0.62 2241 |  -16.32 2637 |  Lindenwood
2756  Jayda Maves               =  -2.28      261  |   -1.81 2933 |   -0.48 2101 |  -14.67 2542 |  North Dakota
2757  Imani Warren              =  -2.28      266  |   -1.84 2954 |   -0.44 2071 |   -4.02 1798 |  UTEP
2758  Josefine Enander          =  -2.29      197  |   -0.92 2398 |   -1.36 2788 |  -13.26 2475 |  McNeese
2759  Stella Sgro               =  -2.29      128  |   -1.89 2972 |   -0.40 2019 |  -33.41 3115 |  Wagner
2760  Madison Watts             =  -2.30      236  |   -1.31 2677 |   -0.99 2558 |  -25.36 2978 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Stella Allison            =  -2.30      257  |   -2.18 3051 |   -0.12 1712 |  -21.96 2864 |  Northwestern St.
2762  Cristen Carter            =  -2.31      229  |   -1.82 2943 |   -0.49 2113 |  -22.05 2868 |  Penn St.
2763  Kailee Beaudion-Foliaki   =  -2.31      201  |   -0.28 1814 |   -2.03 3035 |   -8.10 2126 |  Northeastern
2764  Teresa Kiewiet            =  -2.31      170  |   -1.69 2881 |   -0.62 2240 |  -15.18 2575 |  Lafayette
2765  Molly Corcoran            =  -2.31      105  |   -0.58 2109 |   -1.73 2950 |  -20.04 2787 |  Colgate
2766  Kailani Lindsey           =  -2.32      197  |   -1.30 2675 |   -1.02 2583 |   -7.50 2071 |  Eastern Ky.
2767  Dresha Moore              =  -2.32      291  |   -1.13 2549 |   -1.19 2693 |  -17.82 2694 |  CSU Bakersfield
2768  Paris Locke               =  -2.32      268  |   -1.52 2795 |   -0.80 2385 |  -11.47 2367 |  N.C. A&T
2769  Natiah Nelson             =  -2.33      233  |   -1.51 2787 |   -0.82 2409 |   -7.95 2110 |  Toledo
2770  Jade Hamilton-Gill        =  -2.33      160  |   -1.05 2496 |   -1.27 2742 |  -30.08 3078 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Julia Webster             =  -2.33      206  |   -1.45 2748 |   -0.88 2461 |  -25.70 2983 |  Stonehill
2772  Iriona Gravley            =  -2.33      157  |   -0.93 2406 |   -1.40 2799 |  -24.68 2958 |  FDU
2773  Hana Predojevic           =  -2.33      282  |   +0.43 1179 |   -2.76 3151 |  -19.01 2747 |  Campbell
2774  Liz Udeze                 =  -2.33      138  |   -0.10 1650 |   -2.23 3080 |  -17.34 2676 |  Hawaii
2775  Jailyn Williams           =  -2.34      288  |   -1.76 2904 |   -0.58 2197 |   -3.24 1732 |  Ga. Southern
2776  Sana'a Garrett            =  -2.34      254  |   -1.10 2528 |   -1.24 2731 |  -18.16 2710 |  Norfolk St.
2777  Kailani Merrell           =  -2.35      130  |   -1.55 2806 |   -0.79 2379 |  -10.44 2292 |  George Mason
2778  Candela Garcia-Escribano  =  -2.35      329  |   -2.73 3141 |   +0.39 1197 |  -18.14 2709 |  Stetson
2779  Tanavia Turpin            =  -2.35      303  |   -2.01 3001 |   -0.33 1953 |  -11.78 2384 |  New Haven
2780  Peyton Wohlford           =  -2.35      140  |   -1.49 2773 |   -0.86 2453 |  -19.26 2752 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Madison Butcher           =  -2.35      116  |   -1.38 2711 |   -0.98 2541 |  -29.80 3072 |  Cal Poly
2782  Braelynn Barnett          =  -2.36      125  |   -1.41 2729 |   -0.95 2511 |  -11.06 2334 |  San Diego
2783  Claire Gregwer            =  -2.36      358  |   -0.88 2373 |   -1.48 2845 |   -4.92 1876 |  Purdue Fort Wayne
2784  Oliwia Pelka              =  -2.37      268  |   -0.65 2178 |   -1.71 2940 |  -15.49 2589 |  Eastern Mich.
2785  Tahjae Hawes              =  -2.37      141  |   -0.77 2273 |   -1.60 2903 |  -13.24 2473 |  Bethune-Cookman
2786  Suzane Wembandjonga       =  -2.37       92  |   -1.46 2758 |   -0.90 2478 |  -26.03 2995 |  Canisius
2787  Kyleigh Brown             =  -2.37      326  |   -0.45 1995 |   -1.92 3012 |  -17.14 2672 |  Portland St.
2788  Lily Deng Lual            =  -2.37      104  |   -1.92 2977 |   -0.46 2081 |  -36.57 3143 |  Niagara
2789  Gracie Kelsey             =  -2.38      204  |   -0.05 1612 |   -2.32 3100 |  -12.95 2449 |  New Mexico
2790  Sophie Buzzard            =  -2.38      237  |   -1.22 2623 |   -1.16 2674 |   -5.22 1895 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Delora Pricop             =  -2.38      102  |   -0.70 2231 |   -1.68 2928 |  -35.57 3132 |  Northwestern St.
2792  Yasmine Djibril           =  -2.39      269  |   -1.57 2817 |   -0.82 2406 |  -12.60 2430 |  Canisius
2793  Kendall Sneed             =  -2.39      248  |   -1.27 2653 |   -1.12 2650 |   -9.60 2240 |  East Carolina
2794  Ysabella Von Seipler      =  -2.39      148  |   -0.85 2350 |   -1.54 2875 |  -28.65 3049 |  Cal Poly
2795  Sumer Lee                 =  -2.39      199  |   -1.20 2609 |   -1.19 2689 |  -22.18 2876 |  Cal Poly
2796  Kate Donovan              =  -2.39      216  |   -1.47 2759 |   -0.93 2494 |   -4.07 1805 |  NJIT
2797  Haylie Adamski            =  -2.39      272  |   -1.77 2908 |   -0.63 2250 |  -11.96 2395 |  Lafayette
2798  Kayla Hopson              =  -2.40      260  |   -0.66 2187 |   -1.73 2952 |  -13.93 2506 |  Quinnipiac
2799  Bella Edwards             =  -2.40       91  |   -0.90 2382 |   -1.49 2849 |  -25.02 2968 |  Kansas City
2800  Amaris Timmons            =  -2.40      107  |   -1.49 2772 |   -0.92 2491 |  -15.54 2591 |  Purdue Fort Wayne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Hedda Hakanson            =  -2.40      135  |   -1.42 2734 |   -0.98 2550 |  -11.08 2338 |  UMass Lowell
2802  Kaitlyn Adams             =  -2.40      258  |   -1.47 2762 |   -0.93 2500 |  -34.09 3121 |  Texas Southern
2803  Madison Johnson           =  -2.41      231  |   -2.35 3096 |   -0.06 1653 |  -20.79 2811 |  CSU Bakersfield
2804  Kayla Lindsey             =  -2.41      244  |   -2.01 2995 |   -0.41 2032 |  -13.29 2476 |  ULM
2805  Payton Dunbar             =  -2.42      214  |   -0.62 2145 |   -1.79 2976 |  -11.87 2387 |  Providence
2806  Savannah Davis            =  -2.42      378  |   -0.13 1670 |   -2.28 3095 |   -6.41 1995 |  Tennessee Tech
2807  Ryan Davis                =  -2.42      174  |   -1.27 2655 |   -1.15 2669 |  -19.12 2749 |  Queens (NC)
2808  Haley Poser               =  -2.42      251  |   -1.24 2632 |   -1.19 2692 |  -12.09 2402 |  Lafayette
2809  Kyla Hayes                =  -2.43      229  |   -0.39 1933 |   -2.04 3038 |   -5.22 1893 |  St. Bonaventure
2810  Alexa Washington          =  -2.44      227  |   -1.58 2821 |   -0.86 2448 |   -9.56 2233 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Amarah Streiff            =  -2.44      225  |   -0.94 2416 |   -1.50 2856 |  -14.31 2520 |  Colgate
2812  Victoria Baker            =  -2.45      342  |   -0.75 2263 |   -1.69 2932 |  -15.89 2616 |  Denver
2813  Taylor Swanson            =  -2.45      174  |   -1.77 2912 |   -0.68 2281 |  -19.69 2776 |  UC Riverside
2814  Yasmeen Brightwell        =  -2.45      123  |   -1.25 2644 |   -1.20 2697 |  -26.78 3009 |  Presbyterian
2815  Shayla Cordis             =  -2.46      139  |   -1.14 2554 |   -1.32 2766 |  -28.45 3045 |  Northern Ariz.
2816  Mia Jordan                =  -2.46      179  |   -1.82 2946 |   -0.64 2255 |  -14.27 2518 |  Fla. Atlantic
2817  Taylor Donaldson          =  -2.46      241  |   -1.21 2616 |   -1.25 2734 |  -16.63 2648 |  Wyoming
2818  Sara Menendez             =  -2.47      117  |   -0.94 2418 |   -1.53 2868 |  -25.16 2975 |  Gardner-Webb
2819  Myla Benton               =  -2.48      138  |   -0.97 2440 |   -1.51 2858 |  -11.54 2373 |  Temple
2820  Chazlyn Dettor            =  -2.48      183  |   -1.02 2480 |   -1.46 2832 |  -23.59 2925 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Peyton Olufson            =  -2.48      116  |   -0.77 2274 |   -1.71 2938 |  -10.35 2289 |  Saint Louis
2822  Hannah Smith              =  -2.48      304  |   -0.48 2026 |   -2.00 3031 |  -13.90 2502 |  Troy
2823  Dylande Innocent          =  -2.48      129  |   -0.62 2147 |   -1.86 2996 |  -25.44 2980 |  Presbyterian
2824  Lauren Hillesheim         =  -2.48       96  |   -0.38 1923 |   -2.10 3051 |  -25.72 2985 |  North Dakota
2825  Lilly Amor                =  -2.48      279  |   +0.51 1120 |   -3.00 3165 |   -5.16 1886 |  San Diego
2826  Lila Posthuma             =  -2.49      228  |   -0.76 2270 |   -1.72 2943 |   -8.57 2165 |  Bradley
2827  Mireia Mustaros           =  -2.49      297  |   -1.49 2774 |   -1.00 2564 |  -21.45 2839 |  Evansville
2828  Tyra Taylor               =  -2.49      239  |   -1.20 2607 |   -1.29 2749 |  -21.92 2862 |  Ark.-Pine Bluff
2829  Kylah Silver              =  -2.49      222  |   -1.96 2984 |   -0.53 2153 |   -9.96 2262 |  Providence
2830  Lanae Riley               =  -2.50      289  |   -0.38 1916 |   -2.12 3060 |  -17.07 2668 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Sydney Pettis             =  -2.50      109  |   -1.70 2884 |   -0.79 2383 |  -42.82 3171 |  Texas Southern
2832  Lina Fimbo                =  -2.50      253  |   -1.14 2556 |   -1.36 2783 |  -23.67 2928 |  UTRGV
2833  Sara Basaran              =  -2.50      274  |   -1.03 2488 |   -1.47 2839 |  -22.44 2888 |  Northern Ky.
2834  Keanna Coburn             =  -2.51      160  |   -1.46 2755 |   -1.04 2605 |  -26.08 2996 |  Mississippi Val.
2835  Arene Iyekekpolor         =  -2.51      136  |   -1.21 2611 |   -1.31 2761 |  -36.18 3140 |  Alcorn
2836  Nyodie Guerard            =  -2.52      294  |   -2.53 3127 |   +0.01 1593 |  -26.54 3002 |  Mount St. Mary's
2837  Remy Hearn                =  -2.52      195  |   -1.69 2880 |   -0.83 2418 |  -26.74 3008 |  Houston Christian
2838  Kailee Bransford          =  -2.52      169  |   -1.68 2874 |   -0.84 2428 |  -19.32 2760 |  Akron
2839  Summer Faleafa            =  -2.53      238  |   -1.98 2989 |   -0.55 2172 |  -11.53 2372 |  ULM
2840  Emmanuelle Broude         =  -2.53      153  |   -1.42 2730 |   -1.12 2648 |  -21.09 2824 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Hillary Offing            =  -2.54      170  |   -1.10 2531 |   -1.43 2821 |  -16.82 2658 |  Valparaiso
2842  Danyelle London           =  -2.54      106  |   -1.81 2931 |   -0.74 2336 |   -8.06 2118 |  UIC
2843  Simone Pugh-Greaves       =  -2.54      100  |   -2.33 3091 |   -0.21 1801 |  -24.61 2954 |  New Haven
2844  Ashley Buragas            =  -2.55      267  |   -1.37 2707 |   -1.18 2684 |  -20.73 2806 |  Le Moyne
2845  London Harris             =  -2.56      167  |   -1.50 2782 |   -1.06 2611 |  -17.64 2687 |  North Dakota
2846  Giselle Dogan             =  -2.56      132  |   -1.08 2508 |   -1.48 2846 |  -19.34 2764 |  SIUE
2847  Yasmyn Palmer             =  -2.56      252  |   -1.15 2567 |   -1.41 2805 |  -21.46 2841 |  Ark.-Pine Bluff
2848  Ana Milanovic             =  -2.56      138  |   -1.81 2936 |   -0.75 2347 |  -11.07 2337 |  LMU (CA)
2849  Summer Davis              =  -2.57      289  |   -1.76 2906 |   -0.80 2395 |  -23.80 2932 |  Central Mich.
2850  Alexa Hocevar             =  -2.57      300  |   -0.75 2261 |   -1.82 2986 |   -5.71 1939 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Frode Flos van der Schans =  -2.57      116  |   -2.18 3052 |   -0.39 2006 |  -19.61 2772 |  FIU
2852  Laia Monclova             =  -2.58      354  |   -1.52 2790 |   -1.06 2614 |  -16.05 2627 |  Denver
2853  Teagan Colvin             =  -2.58      319  |   -1.38 2713 |   -1.20 2696 |  -18.08 2703 |  Portland St.
2854  Avary Brewer              =  -2.58      116  |   -1.83 2950 |   -0.75 2345 |  -27.91 3030 |  Samford
2855  Paige Lofing              =  -2.60      213  |   -0.65 2173 |   -1.95 3022 |  -16.17 2634 |  Montana
2856  Niveya Henley             =  -2.60      202  |   -0.29 1823 |   -2.31 3097 |  -19.63 2774 |  Saint Mary's (CA)
2857  Hannah Fields             =  -2.60      262  |   -1.67 2864 |   -0.94 2504 |  -22.97 2904 |  Houston Christian
2858  Yazmin Edwards            =  -2.61      163  |   -2.35 3095 |   -0.26 1858 |  -12.32 2413 |  UMass Lowell
2859  Leah Middleton            =  -2.61      375  |   -0.93 2411 |   -1.68 2927 |   -9.16 2209 |  NIU
2860  Peyton Dincher            =  -2.62      101  |   -1.71 2886 |   -0.91 2485 |  -35.88 3134 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Ruzgar Christina Boyle    =  -2.63      125  |   -2.12 3031 |   -0.51 2138 |  -15.40 2586 |  Manhattan
2862  Maria Kealy               =  -2.63      197  |   -0.28 1817 |   -2.35 3106 |  -15.81 2610 |  Quinnipiac
2863  Lea Nadolny               =  -2.63      256  |   -2.43 3109 |   -0.21 1794 |  -13.42 2482 |  ULM
2864  Kendal Moxey              =  -2.63      274  |   -0.91 2387 |   -1.72 2942 |  -21.86 2859 |  Le Moyne
2865  Carlota Rey Martinez      =  -2.64      108  |   -2.10 3027 |   -0.54 2160 |  -15.61 2597 |  Bradley
2866  Sydney Piekny             =  -2.64      231  |   -0.85 2351 |   -1.79 2975 |  -17.13 2671 |  North Dakota
2867  Johari Hall               =  -2.64      127  |   -0.95 2426 |   -1.69 2929 |  -20.60 2804 |  Lafayette
2868  Lauren Walker             =  -2.66      134  |   -1.18 2600 |   -1.47 2841 |  -25.16 2974 |  UNI
2869  Ava Thomas                =  -2.66      209  |   -0.80 2305 |   -1.86 2995 |  -15.60 2596 |  Quinnipiac
2870  Caroline Eaglin           =  -2.66      183  |   -1.63 2841 |   -1.04 2601 |  -24.66 2957 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Rylan Buschell            =  -2.67      224  |   -2.41 3108 |   -0.26 1860 |  -27.43 3021 |  Central Mich.
2872  Amber Howard              =  -2.68      231  |   -1.18 2587 |   -1.50 2852 |  -21.88 2860 |  Coppin St.
2873  Kailey Kalet              =  -2.68      194  |   -0.95 2422 |   -1.73 2948 |  -11.91 2391 |  Loyola Maryland
2874  Sol Depetris              =  -2.69      172  |   -0.24 1775 |   -2.45 3118 |  -14.00 2508 |  Bowling Green
2875  Eryn McKinzie             =  -2.69      234  |   -1.35 2691 |   -1.34 2770 |  -26.90 3011 |  Southeastern La.
2876  Allia von Schlegell       =  -2.70      348  |   -0.98 2452 |   -1.71 2941 |  -12.54 2426 |  Valparaiso
2877  Tre'Miyah Berry           =  -2.71      174  |   -1.48 2767 |   -1.23 2720 |  -21.50 2843 |  UNC Asheville
2878  Claudia Marina Gonzalez   =  -2.71      230  |   -1.15 2560 |   -1.57 2889 |  -22.16 2875 |  Merrimack
2879  Meja Jägerskog            =  -2.72      111  |   -0.54 2077 |   -2.18 3076 |  -14.09 2511 |  Vermont
2880  Natalia Williams          =  -2.73      172  |   -0.37 1908 |   -2.36 3111 |  -13.01 2457 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Safiyah Sugapong          =  -2.74       96  |   -1.78 2915 |   -0.96 2526 |  -28.79 3053 |  Denver
2882  Avril Smith               =  -2.74      273  |   -0.43 1970 |   -2.32 3098 |  -15.14 2573 |  Omaha
2883  Ella Pelletier            =  -2.74      295  |   -0.80 2304 |   -1.94 3020 |  -23.46 2920 |  Stonehill
2884  Kaelyn Flowers            =  -2.75      291  |   -0.64 2165 |   -2.11 3054 |  -14.33 2521 |  Kennesaw St.
2885  Shun'teria Anumele        =  -2.75      144  |   -1.81 2940 |   -0.94 2505 |  -29.34 3066 |  Alabama A&M
2886  Iva Medugorac             =  -2.75      329  |   -1.78 2916 |   -0.98 2544 |  -21.28 2832 |  Charleston So.
2887  Avery Blue                =  -2.76      130  |   -1.98 2987 |   -0.79 2375 |  -36.13 3139 |  Wagner
2888  Maya Anderson             =  -2.76      245  |   -1.65 2858 |   -1.11 2644 |  -11.14 2345 |  Detroit Mercy
2889  Mimi Lazarevic            =  -2.76       99  |   -0.95 2427 |   -1.81 2981 |  -28.09 3034 |  UT Martin
2890  Merit Innocent            =  -2.77      266  |   -0.29 1829 |   -2.48 3125 |  -25.87 2991 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Evelyn Tounkara           =  -2.78      333  |   -1.22 2628 |   -1.55 2881 |  -16.40 2638 |  Saint Mary's (CA)
2892  Alexis Swillis            =  -2.78      282  |   -1.75 2901 |   -1.02 2590 |  -14.31 2519 |  Nevada
2893  Aliyah Collins            =  -2.78      306  |   -0.93 2408 |   -1.85 2993 |  -23.40 2918 |  Southeastern La.
2894  Laura Martinez            =  -2.79      206  |   -0.43 1969 |   -2.36 3110 |  -22.16 2873 |  McNeese
2895  Mireia Jurado             =  -2.79      208  |   -1.06 2503 |   -1.73 2947 |  -14.98 2560 |  Loyola Chicago
2896  Lily Ba                   =  -2.79      106  |   -1.64 2851 |   -1.15 2666 |  -20.24 2793 |  Wichita St.
2897  Favour Anyaele            =  -2.79      232  |   -2.73 3140 |   -0.06 1654 |  -21.02 2822 |  Stetson
2898  Aaliyah Baldwin           =  -2.79      314  |   -2.07 3017 |   -0.72 2326 |  -19.29 2756 |  Georgia St.
2899  Zala Srot                 =  -2.79      223  |   -1.37 2706 |   -1.42 2813 |   -9.49 2229 |  Fordham
2900  Naima Diawara             =  -2.79      285  |   -1.24 2639 |   -1.55 2879 |   -8.33 2151 |  Detroit Mercy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Aretha Linger             =  -2.80      262  |   -1.17 2583 |   -1.62 2911 |  -20.77 2808 |  Presbyterian
2902  Olivia Borsutzki          =  -2.80      252  |   -2.33 3092 |   -0.47 2096 |  -23.14 2911 |  Merrimack
2903  Katarina Veljovic         =  -2.80      216  |   -1.47 2761 |   -1.33 2769 |  -27.39 3019 |  Niagara
2904  Payton Miller             =  -2.80      261  |   -1.74 2894 |   -1.06 2613 |  -21.67 2853 |  Northwestern St.
2905  Maren McKenna             =  -2.81      106  |   -1.82 2941 |   -0.99 2556 |  -20.98 2819 |  Utah Valley
2906  CC Quigley                =  -2.82      112  |   -2.13 3038 |   -0.69 2295 |  -24.08 2936 |  Lipscomb
2907  Nyah Hardy                =  -2.82      167  |   -2.02 3003 |   -0.80 2387 |  -24.61 2955 |  Eastern Ill.
2908  Kendall Dykstra           =  -2.82      217  |   -0.71 2241 |   -2.12 3056 |  -19.79 2779 |  Utah Tech
2909  Ebere Egbirika            =  -2.84      165  |   -1.23 2630 |   -1.61 2907 |  -27.61 3025 |  Saint Peter's
2910  Kalise Hill               =  -2.84      255  |   -0.40 1951 |   -2.44 3115 |  -23.55 2922 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Anja Bukvic               =  -2.84      154  |   -1.03 2485 |   -1.82 2983 |  -12.49 2421 |  Northeastern
2912  Janiya Murphy             =  -2.85      132  |   -1.69 2877 |   -1.16 2679 |  -33.77 3118 |  Prairie View
2913  Morgan Boyd               =  -2.86      152  |   -0.35 1892 |   -2.51 3128 |  -24.79 2963 |  McNeese
2914  Grace Lanier              =  -2.86      380  |   -1.30 2670 |   -1.56 2888 |  -18.10 2706 |  Georgia St.
2915  Grace Okih                =  -2.87      141  |   -1.11 2533 |   -1.76 2966 |  -25.85 2988 |  Wright St.
2916  Erin Maguire              =  -2.88      178  |   -1.14 2559 |   -1.73 2951 |  -28.12 3036 |  UTRGV
2917  Dariasia Pitts            =  -2.88      231  |   -2.36 3101 |   -0.52 2146 |  -19.97 2785 |  UNC Asheville
2918  Kellyn Hunter             =  -2.88      159  |   -1.37 2708 |   -1.51 2861 |  -28.99 3059 |  Bellarmine
2919  Ebony Taylor-Smith        =  -2.89      226  |   -0.56 2093 |   -2.33 3101 |  -23.00 2905 |  Long Beach St.
2920  Selenay Tanik             =  -2.90      320  |   -0.95 2420 |   -1.95 3021 |  -21.23 2830 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Raven LeXander            =  -2.90      175  |   -1.99 2991 |   -0.91 2486 |  -22.22 2878 |  Stetson
2922  Leekaya Burke Perryman    =  -2.90      111  |   -1.21 2621 |   -1.69 2931 |  -28.76 3052 |  Omaha
2923  Samari Taylor             =  -2.91      318  |   -1.48 2770 |   -1.43 2815 |  -24.02 2935 |  Coppin St.
2924  Hailey Buckman            =  -2.91      344  |   -0.81 2322 |   -2.10 3050 |  -21.18 2827 |  Southeast Mo. St.
2925  Mya Mayberry              =  -2.91      126  |   -1.18 2597 |   -1.73 2949 |  -21.25 2831 |  North Florida
2926  Tyler Jones               =  -2.91      203  |   -1.27 2656 |   -1.64 2917 |  -25.28 2977 |  UT Martin
2927  Sophia Priestley          =  -2.92      155  |   -1.83 2948 |   -1.09 2632 |  -31.85 3099 |  Wagner
2928  Aitana Rosello Lopez      =  -2.92       93  |   -1.65 2857 |   -1.27 2740 |  -32.41 3104 |  Utah St.
2929  Konstantina Mantziori     =  -2.92      217  |   -1.29 2664 |   -1.63 2915 |  -19.95 2783 |  Lindenwood
2930  Aaliyah Broadus           =  -2.93      175  |   -1.89 2970 |   -1.04 2603 |  -10.67 2309 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Tocarra Johnson           =  -2.93      122  |   -2.11 3028 |   -0.81 2403 |  -20.18 2791 |  Winthrop
2932  Mercy Lasu                =  -2.93      110  |   -2.01 2996 |   -0.92 2493 |  -38.29 3155 |  Morgan St.
2933  Mikayla Taborn            =  -2.93      148  |   -1.77 2910 |   -1.16 2676 |  -24.22 2941 |  Campbell
2934  Aloni Oliver              =  -2.93      148  |   -0.69 2214 |   -2.24 3085 |  -26.09 2997 |  CSU Bakersfield
2935  Jolie Mantz               =  -2.94      221  |   -2.31 3086 |   -0.62 2247 |  -20.65 2805 |  South Alabama
2936  ADENA.WEBSTER             =  -2.94      445  |   -1.42 2731 |   -1.52 2865 |  -14.43 2532 |  South Carolina St.
2937  Krystal Haddock           =  -2.94      227  |   -2.00 2994 |   -0.94 2507 |  -22.34 2884 |  Presbyterian
2938  Solene Jackson            =  -2.95      146  |   -1.96 2985 |   -0.99 2553 |  -18.91 2738 |  Jacksonville St.
2939  Dasia Hyams               =  -2.95      315  |   -1.26 2649 |   -1.69 2933 |  -21.64 2850 |  Houston Christian
2940  Anaja Hall                =  -2.96      117  |   -2.16 3045 |   -0.80 2388 |  -47.36 3179 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Abby Price                =  -2.96      221  |   -2.03 3005 |   -0.93 2499 |  -19.45 2767 |  Maine
2942  Kayla Sullivan            =  -2.96      133  |   -1.10 2525 |   -1.87 3001 |  -23.08 2907 |  Kennesaw St.
2943  Teniesha Clarke           =  -2.98      200  |   -1.12 2546 |   -1.86 2994 |  -18.09 2705 |  Akron
2944  Dianna Blake              =  -2.98      177  |   -2.22 3068 |   -0.76 2356 |  -36.09 3138 |  N.C. Central
2945  Aaliyah Smith             =  -2.99      256  |   -0.58 2111 |   -2.41 3113 |  -25.50 2982 |  Northern Ariz.
2946  Emma Dasovich             =  -3.01      223  |   -1.50 2780 |   -1.51 2859 |  -27.90 3029 |  Northern Ariz.
2947  Kayten Donley             =  -3.01      415  |   -0.70 2226 |   -2.31 3096 |  -18.20 2712 |  Oral Roberts
2948  Ella Wedin                =  -3.02      190  |   -1.48 2769 |   -1.54 2870 |  -22.29 2882 |  Saint Mary's (CA)
2949  Phoena Dadson             =  -3.03      111  |   -1.75 2899 |   -1.28 2744 |  -35.66 3133 |  Stonehill
2950  Kiyla Fowler              =  -3.03      208  |   -1.06 2500 |   -1.97 3023 |  -27.23 3016 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Ella Meabon               =  -3.03      273  |   -2.22 3066 |   -0.81 2402 |  -14.67 2541 |  Colgate
2952  Isys Dunphy               =  -3.03      133  |   -1.62 2836 |   -1.41 2807 |  -25.08 2971 |  Central Conn. St.
2953  Annika Corcoran           =  -3.03      173  |   -2.20 3064 |   -0.83 2417 |  -12.68 2437 |  Cleveland St.
2954  Marley Jeffers            =  -3.03      216  |   -2.77 3144 |   -0.26 1870 |  -28.67 3051 |  UMES
2955  Jailynn Clayton           =  -3.04      265  |   -2.25 3071 |   -0.79 2377 |  -23.19 2912 |  UMES
2956  Avery Kelley              =  -3.05      319  |   -1.11 2536 |   -1.94 3019 |  -19.65 2775 |  Evansville
2957  Sophie Chard Peloquin     =  -3.06      114  |   -0.48 2023 |   -2.58 3136 |  -29.79 3071 |  UT Martin
2958  Noemi Arvai               =  -3.06      296  |   -1.70 2882 |   -1.36 2787 |  -22.45 2889 |  Long Beach St.
2959  Kati Ollilainen           =  -3.06      301  |   -2.79 3145 |   -0.27 1892 |  -15.62 2598 |  Wyoming
2960  Olivia Alvarez            =  -3.06      386  |   -2.01 2997 |   -1.06 2610 |  -12.99 2455 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Lillian Merow             =  -3.07      125  |   -0.45 2003 |   -2.62 3138 |  -35.93 3137 |  Southeastern La.
2962  Corniya Clay              =  -3.07      219  |   -1.35 2693 |   -1.72 2944 |  -15.93 2619 |  Canisius
2963  Aliza Murray              =  -3.08      152  |   -2.52 3125 |   -0.55 2173 |  -29.90 3074 |  UMES
2964  Noelle Hubert             =  -3.08      307  |   -2.04 3008 |   -1.04 2599 |  -23.23 2915 |  Northern Ky.
2965  Jade Campbell             =  -3.08      131  |   -1.60 2826 |   -1.48 2847 |  -36.62 3144 |  Niagara
2966  Jaela Smith               =  -3.08      168  |   -1.68 2875 |   -1.40 2802 |  -37.54 3151 |  Alcorn
2967  Praise Matthews           =  -3.09      131  |   -2.47 3115 |   -0.62 2243 |  -29.24 3063 |  Le Moyne
2968  Madison Bush-Lewis        =  -3.09      280  |   -3.38 3174 |   +0.29 1293 |  -13.23 2471 |  Winthrop
2969  Marianah Achol            =  -3.09      248  |   -1.54 2802 |   -1.54 2874 |  -36.91 3145 |  Texas Southern
2970  Avani Tella               =  -3.09      209  |   -2.99 3158 |   -0.10 1684 |   -9.26 2218 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Kendal Robinson           =  -3.09      191  |   -1.49 2775 |   -1.60 2904 |   -8.92 2191 |  Wichita St.
2972  Sille-Liis Mölder         =  -3.09      177  |   -2.16 3047 |   -0.93 2501 |  -20.53 2800 |  A&M-Corpus Christi
2973  Emerson Thompson          =  -3.10      241  |   -1.17 2581 |   -1.93 3014 |  -21.16 2826 |  Campbell
2974  Corynne Hauser            =  -3.10      156  |   -0.94 2414 |   -2.16 3070 |  -18.65 2725 |  Kent St.
2975  Keelie Kronberger         =  -3.10      266  |   -1.00 2465 |   -2.10 3053 |  -20.80 2812 |  Oral Roberts
2976  Sophia Georgiades         =  -3.11      315  |   -1.81 2938 |   -1.29 2752 |  -10.56 2303 |  Boston U.
2977  Reese Roggenburk          =  -3.11      219  |   -2.27 3077 |   -0.84 2431 |  -26.53 3001 |  Stonehill
2978  Asia Keels                =  -3.11      230  |   -1.60 2827 |   -1.51 2862 |  -20.06 2789 |  Norfolk St.
2979  Kara Bartels              =  -3.12      215  |   -2.50 3121 |   -0.61 2235 |  -28.20 3038 |  Central Mich.
2980  Kenadi Banks              =  -3.12      137  |   -1.28 2657 |   -1.84 2991 |  -41.99 3168 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Daniella Matus            =  -3.12      130  |   -1.14 2557 |   -1.98 3025 |  -20.49 2799 |  Delaware
2982  Mahogany Cottingham       =  -3.13      211  |   -3.22 3171 |   +0.09 1500 |  -27.03 3013 |  Delaware St.
2983  Indiya Bowen              =  -3.13      313  |   -1.06 2498 |   -2.07 3046 |  -21.69 2854 |  Ark.-Pine Bluff
2984  Janessa Williams          =  -3.13      321  |   -1.64 2850 |   -1.49 2848 |  -14.94 2557 |  LIU
2985  Molly Masingale           =  -3.14      287  |   -1.89 2973 |   -1.24 2728 |  -14.09 2512 |  Wofford
2986  Taziya Harris             =  -3.14      172  |   -1.12 2545 |   -2.01 3033 |  -28.62 3048 |  Alabama A&M
2987  Jade Brown                =  -3.14      217  |   -2.94 3157 |   -0.20 1792 |  -17.69 2688 |  Omaha
2988  Michaela Bogans           =  -3.15      295  |   -2.62 3137 |   -0.53 2155 |  -34.66 3125 |  Texas Southern
2989  Leah Bullard              =  -3.15      149  |   -2.32 3088 |   -0.83 2423 |  -30.79 3086 |  Northern Ariz.
2990  Jamaria Freeman           =  -3.16      323  |   -2.31 3085 |   -0.84 2432 |  -17.75 2691 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Heidi Smith               =  -3.16      348  |   -1.91 2976 |   -1.25 2733 |  -16.42 2639 |  Morehead St.
2992  Jayla Koser               =  -3.17      257  |   -2.01 3000 |   -1.16 2675 |  -29.85 3073 |  Mount St. Mary's
2993  Elena Bertrand            =  -3.17      190  |   -2.50 3120 |   -0.67 2276 |  -19.30 2758 |  Lipscomb
2994  Bray'ana Miles            =  -3.17      426  |   -1.75 2896 |   -1.43 2818 |  -21.63 2849 |  Coppin St.
2995  Talia Zurinskas           =  -3.19       93  |   -1.40 2716 |   -1.80 2977 |  -26.57 3004 |  Lafayette
2996  Shania Nichols            =  -3.19      182  |   -1.45 2749 |   -1.75 2960 |  -18.67 2726 |  Kennesaw St.
2997  Camryn Golston            =  -3.20      293  |   -0.35 1885 |   -2.85 3154 |  -19.53 2769 |  South Alabama
2998  Dallas Pierce             =  -3.20      106  |   -2.02 3002 |   -1.18 2687 |  -33.44 3117 |  Delaware St.
2999  Neta Mayshar              =  -3.20      116  |   -1.65 2853 |   -1.55 2883 |  -16.63 2647 |  Vermont
3000  Amy Pateman               =  -3.20       98  |   -1.61 2834 |   -1.59 2902 |  -30.45 3082 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Sumayah McIntosh          =  -3.21      126  |   -2.54 3129 |   -0.68 2283 |  -30.17 3080 |  Alabama A&M
3002  Gianna Ericksen           =  -3.22      228  |   -2.04 3007 |   -1.18 2688 |  -31.88 3100 |  LSU New Orleans
3003  Yar Manyiel               =  -3.22      164  |   -2.52 3126 |   -0.69 2301 |  -25.04 2970 |  Southeast Mo. St.
3004  Tajenae Gooden            =  -3.22      295  |   -0.01 1564 |   -3.22 3176 |  -31.13 3089 |  LSU New Orleans
3005  Addison Melton            =  -3.25      300  |   -0.71 2239 |   -2.54 3132 |  -16.07 2628 |  Tennessee St.
3006  Kayla Martin              =  -3.25      219  |   -2.62 3138 |   -0.63 2251 |  -22.53 2891 |  Gardner-Webb
3007  Amaya Shaw                =  -3.25      252  |   -1.42 2732 |   -1.84 2988 |  -21.31 2834 |  UNC Asheville
3008  Chloe Sisco               =  -3.26      181  |   -2.05 3010 |   -1.21 2707 |  -28.86 3054 |  Chicago St.
3009  Erin Henry                =  -3.27      257  |   -2.25 3072 |   -1.02 2580 |  -15.36 2584 |  ULM
3010  Jasmine Felton            =  -3.28      365  |   -1.00 2467 |   -2.28 3090 |  -17.84 2696 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Nikki Stanic              =  -3.28      184  |   -1.46 2753 |   -1.82 2984 |  -23.60 2927 |  Houston Christian
3012  Alecia Doyle              =  -3.28      268  |   -2.51 3122 |   -0.76 2360 |  -12.49 2420 |  NIU
3013  Megan Sias                =  -3.30      215  |   -0.63 2155 |   -2.67 3142 |  -31.27 3091 |  Stonehill
3014  Shaniyah McCarthy         =  -3.32      152  |   -0.86 2360 |   -2.46 3121 |  -27.67 3026 |  Florida A&M
3015  Terren Coffil             =  -3.32      332  |   -1.16 2572 |   -2.17 3072 |  -18.93 2741 |  South Alabama
3016  Nahia Esnaola             =  -3.33      174  |   -1.77 2909 |   -1.57 2890 |  -34.77 3126 |  Wagner
3017  Janae Tyler               =  -3.35      136  |   -1.84 2952 |   -1.51 2860 |  -30.57 3084 |  Kent St.
3018  Jamie Kent                =  -3.35      316  |   -1.02 2474 |   -2.33 3102 |  -21.30 2833 |  Merrimack
3019  Kate Allard               =  -3.36      345  |   -0.50 2043 |   -2.86 3157 |  -10.19 2279 |  Boston U.
3020  Amira Ofunniyin           =  -3.37      174  |   -2.30 3084 |   -1.07 2621 |  -24.31 2946 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Jada Collins              =  -3.38       89  |   -1.86 2964 |   -1.52 2864 |  -41.42 3166 |  Georgia St.
3022  Princess Anderson         =  -3.39      318  |   -2.07 3021 |   -1.31 2764 |  -24.41 2948 |  Grambling
3023  Avari Berry               =  -3.39      356  |   -1.11 2540 |   -2.28 3091 |  -16.15 2633 |  McNeese
3024  Armanda Sindalawa         =  -3.39      262  |   -2.18 3054 |   -1.21 2704 |   -9.46 2227 |  UTEP
3025  Katie Leonard             =  -3.40      223  |   -1.63 2840 |   -1.78 2973 |  -14.19 2517 |  Cornell
3026  Diamond Fields            =  -3.41      158  |   -1.87 2967 |   -1.54 2869 |  -12.83 2445 |  St. Bonaventure
3027  Olivia Hilliard           =  -3.41      172  |   -1.65 2855 |   -1.76 2964 |  -15.33 2583 |  East Carolina
3028  Sydney Postell            =  -3.41      127  |   -1.91 2975 |   -1.50 2854 |  -34.40 3123 |  Le Moyne
3029  Izabella Asp              =  -3.42      165  |   -0.88 2371 |   -2.54 3133 |  -14.48 2533 |  UMass Lowell
3030  Lihi Azouri               =  -3.43      193  |   -1.09 2516 |   -2.34 3105 |  -21.99 2865 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Ava Sollenne              =  -3.44      135  |   -1.50 2785 |   -1.93 3015 |  -22.77 2899 |  Quinnipiac
3032  Julieta Ceja              =  -3.45      385  |   -3.45 3176 |   -0.00 1607 |  -17.52 2683 |  South Alabama
3033  Mackenzie Joseph          =  -3.45      140  |   -2.21 3065 |   -1.24 2729 |  -35.91 3136 |  LSU New Orleans
3034  Zoe Newland               =  -3.45      308  |   -1.71 2885 |   -1.74 2959 |  -22.35 2886 |  Southeast Mo. St.
3035  Maya McCorkle             =  -3.46      296  |   -2.74 3143 |   -0.72 2322 |  -25.40 2979 |  Delaware St.
3036  Mia Brockmeyer            =  -3.48       94  |   -1.60 2828 |   -1.88 3003 |  -31.72 3097 |  Colgate
3037  Cadence Johnson           =  -3.48      159  |   -2.35 3093 |   -1.13 2663 |  -21.75 2858 |  UAlbany
3038  Joy Osigwe                =  -3.49      136  |   -1.25 2645 |   -2.24 3083 |  -21.22 2829 |  Fordham
3039  Dezuray McGill            =  -3.49      169  |   -2.05 3015 |   -1.44 2827 |  -17.96 2699 |  North Florida
3040  Asia Wilson               =  -3.50      305  |   -1.30 2669 |   -2.20 3079 |  -13.32 2478 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Dessirae Ulmer            =  -3.52      119  |   -1.78 2917 |   -1.74 2957 |  -36.40 3141 |  Cal Poly
3042  Jaida Helm                =  -3.53      219  |   -1.35 2694 |   -2.18 3075 |  -28.88 3055 |  Delaware St.
3043  Alana Shields             =  -3.56      154  |   -1.21 2612 |   -2.35 3108 |  -38.04 3153 |  Prairie View
3044  Laila Hankerson           =  -3.57      214  |   -2.03 3004 |   -1.54 2871 |  -18.97 2743 |  Colgate
3045  Mariam Alowonle           =  -3.57      135  |   -1.93 2979 |   -1.65 2921 |  -39.67 3161 |  Grambling
3046  Kennedy Coles             =  -3.59      188  |   -1.86 2963 |   -1.73 2946 |  -28.42 3044 |  Niagara
3047  Dejah Morris              =  -3.59      190  |   -1.44 2740 |   -2.15 3066 |  -39.18 3158 |  Texas Southern
3048  Demya Porter              =  -3.60      183  |   -2.13 3039 |   -1.47 2835 |  -37.33 3148 |  Southern U.
3049  Lenora Nkangwen           =  -3.60      169  |   -2.19 3059 |   -1.42 2810 |  -35.90 3135 |  Mount St. Mary's
3050  Faye Williams             =  -3.61      235  |   -2.59 3135 |   -1.02 2588 |  -26.78 3010 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Vanessa Wimberly          =  -3.64      260  |   -1.79 2925 |   -1.84 2990 |  -24.62 2956 |  Alabama A&M
3052  Laura Ring                =  -3.64      235  |   -1.48 2765 |   -2.16 3071 |  -11.50 2370 |  Manhattan
3053  Briana Young              =  -3.64      181  |   -2.19 3060 |   -1.45 2828 |  -18.20 2714 |  Buffalo
3054  Zaria Hurston             =  -3.65      246  |   -2.49 3119 |   -1.16 2673 |  -39.01 3157 |  Southern U.
3055  Kaylynn Janes             =  -3.66      160  |   -3.05 3163 |   -0.61 2228 |  -27.46 3022 |  UNI
3056  Karmen McDuffie           =  -3.68      101  |   -1.81 2937 |   -1.86 3000 |  -43.48 3174 |  Mount St. Mary's
3057  Annarose Tyre             =  -3.69      333  |   -0.61 2129 |   -3.08 3168 |  -14.93 2556 |  West Florida
3058  Aaliyah Youngblood        =  -3.70      335  |   -0.73 2250 |   -2.97 3164 |   -6.41 1997 |  Indiana St.
3059  Keona McGee               =  -3.70      312  |   -1.18 2596 |   -2.52 3129 |  -26.38 3000 |  Chicago St.
3060  Delaney Cooper            =  -3.71      184  |   -2.20 3063 |   -1.51 2863 |  -29.48 3067 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Natalie Huff              =  -3.71      268  |   -1.08 2513 |   -2.63 3140 |  -26.59 3005 |  Southeastern La.
3062  Ava Smith                 =  -3.72      269  |   -1.85 2958 |   -1.87 3002 |  -19.78 2778 |  Utah Tech
3063  Marina Artero             =  -3.74      373  |   -2.39 3106 |   -1.35 2777 |  -22.16 2874 |  Evansville
3064  Nicora Patrick            =  -3.74      143  |   -2.00 2992 |   -1.74 2954 |  -24.56 2951 |  Central Conn. St.
3065  Bailey Burns              =  -3.75      190  |   -2.66 3139 |   -1.09 2634 |  -43.77 3175 |  Texas Southern
3066  Sarah Hurley              =  -3.75      216  |   -1.29 2663 |   -2.46 3123 |  -14.43 2531 |  Cleveland St.
3067  Rosie Akot                =  -3.77      143  |   -3.02 3162 |   -0.75 2343 |  -33.93 3119 |  Long Beach St.
3068  Aunyai' Deere             =  -3.77      269  |   -1.86 2962 |   -1.91 3011 |  -26.02 2993 |  Chicago St.
3069  Mia Smith                 =  -3.77      156  |   -1.77 2911 |   -2.00 3032 |  -28.96 3058 |  Lipscomb
3070  Kailyn Berry              =  -3.78      236  |   -1.67 2863 |   -2.12 3058 |  -26.26 2999 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Layla Mapp                =  -3.79      113  |   -1.53 2800 |   -2.25 3087 |  -42.30 3170 |  Wagner
3072  Leigha Acoff              =  -3.79      192  |   -2.05 3011 |   -1.74 2956 |  -34.08 3120 |  Bellarmine
3073  Sidney Skrobot            =  -3.79      134  |   -3.22 3170 |   -0.57 2192 |  -25.26 2976 |  Western Ill.
3074  Payton Futch              =  -3.80      188  |   -2.30 3081 |   -1.51 2857 |  -23.59 2926 |  Little Rock
3075  Lucia Chico Fernandez     =  -3.81      128  |   -1.67 2869 |   -2.14 3062 |  -36.49 3142 |  Long Beach St.
3076  Maja Dilen                =  -3.82      201  |   -1.67 2865 |   -2.16 3069 |  -23.45 2919 |  Wright St.
3077  Jada Landers              =  -3.83      194  |   -2.90 3153 |   -0.93 2502 |  -37.83 3152 |  Texas Southern
3078  Eli Clark                 =  -3.83      318  |   -2.28 3079 |   -1.55 2877 |  -22.67 2896 |  Le Moyne
3079  Triniti Ralston           =  -3.83      252  |   -2.37 3103 |   -1.47 2836 |  -29.05 3061 |  Bellarmine
3080  Niah Rhodes               =  -3.86      243  |   -0.39 1936 |   -3.46 3180 |  -22.01 2867 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Sophia Ross               =  -3.88      146  |   -2.59 3136 |   -1.29 2748 |  -27.86 3027 |  UNC Asheville
3082  Talia Harris              =  -3.89      248  |   -1.95 2982 |   -1.93 3016 |  -23.09 2908 |  Kent St.
3083  Mihjae Hayes              =  -3.89      354  |   -1.61 2832 |   -2.28 3094 |  -27.40 3020 |  Morgan St.
3084  Alaina Nettles            =  -3.90      100  |   -1.62 2835 |   -2.28 3092 |  -40.94 3165 |  Charleston So.
3085  Clara Glad                =  -3.90      387  |   -2.16 3049 |   -1.74 2953 |  -20.95 2818 |  Eastern Ill.
3086  Jah'Nae Stevens           =  -3.91      131  |   -1.56 2808 |   -2.35 3109 |  -28.25 3040 |  Central Conn. St.
3087  Danaeja Romero- Ah Sam    =  -3.91      267  |   -1.76 2907 |   -2.15 3065 |  -26.03 2994 |  Georgia St.
3088  Gabrielle Edo             =  -3.92      213  |   -2.53 3128 |   -1.39 2795 |  -34.62 3124 |  LSU New Orleans
3089  Asha Walker               =  -3.94      122  |   -2.36 3098 |   -1.58 2901 |  -32.29 3102 |  A&M-Corpus Christi
3090  Nina Višnjevac            =  -3.96      181  |   -0.60 2127 |   -3.36 3177 |  -22.11 2869 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Taryn Thompson            =  -3.97      162  |   -2.44 3112 |   -1.53 2866 |  -28.36 3043 |  Gardner-Webb
3092  Jayden Scott              =  -3.97      349  |   -1.23 2629 |   -2.74 3149 |  -20.25 2794 |  Evansville
3093  Jordan Jackson            =  -4.00      310  |   -0.80 2299 |   -3.21 3175 |  -23.26 2916 |  Houston Christian
3094  Valentina Vrcan           =  -4.01      295  |   -2.07 3019 |   -1.94 3017 |  -17.00 2664 |  Central Conn. St.
3095  Blessing Teamer           =  -4.01      162  |   -2.44 3111 |   -1.58 2897 |  -33.23 3111 |  Little Rock
3096  Lamaria Estridge          =  -4.02      213  |   -1.18 2593 |   -2.84 3153 |  -26.11 2998 |  Saint Peter's
3097  Natalie Barnes            =  -4.02      229  |   -2.18 3056 |   -1.84 2989 |  -23.09 2909 |  Samford
3098  Breana Delaney            =  -4.02      236  |   -1.90 2974 |   -2.13 3061 |  -29.25 3064 |  Stonehill
3099  Sophie Locatelli          =  -4.04      352  |   -2.99 3160 |   -1.05 2606 |  -19.92 2782 |  Stetson
3100  Ixana Winters             =  -4.05      357  |   -2.15 3041 |   -1.89 3006 |  -25.10 2972 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Nihoa Dunn                =  -4.05      268  |   -1.09 2517 |   -2.96 3163 |  -21.92 2861 |  Portland St.
3102  Madison Holden            =  -4.07      322  |   -0.93 2405 |   -3.14 3170 |  -23.56 2923 |  Grambling
3103  Janai Jordan              =  -4.08      245  |   -2.06 3016 |   -2.02 3034 |  -18.98 2746 |  West Florida
3104  Sophia Zufelt             =  -4.09      256  |   -1.42 2735 |   -2.67 3143 |  -21.70 2855 |  Utah Tech
3105  Tacko Sy                  =  -4.09      130  |   -2.05 3014 |   -2.04 3037 |  -43.13 3172 |  Bellarmine
3106  Makayla Legette           =  -4.09      274  |   -2.52 3124 |   -1.57 2892 |  -22.73 2898 |  Gardner-Webb
3107  Coumba Keita              =  -4.09      204  |   -3.20 3169 |   -0.90 2474 |  -32.92 3108 |  Bellarmine
3108  TRINITY.BUTLER            =  -4.11      250  |   -2.27 3076 |   -1.84 2992 |  -19.32 2761 |  South Carolina St.
3109  Jacque Giron              =  -4.11      155  |   -2.99 3159 |   -1.13 2654 |  -40.62 3164 |  Prairie View
3110  Rhian Comery              =  -4.13      340  |   -0.70 2228 |   -3.43 3179 |  -28.26 3042 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Dacarra Ward              =  -4.13      270  |   -1.99 2990 |   -2.15 3063 |  -24.69 2959 |  Southeast Mo. St.
3112  Amanda Baumgarte          =  -4.14      299  |   -2.37 3104 |   -1.77 2972 |  -11.51 2371 |  Manhattan
3113  CHASE.THOMAS              =  -4.14      460  |   -2.16 3046 |   -1.98 3027 |  -15.63 2600 |  South Carolina St.
3114  Lauren Nelson             =  -4.17      158  |   -1.93 2980 |   -2.25 3086 |  -43.29 3173 |  Alcorn
3115  Jadaya Branch             =  -4.18      316  |   -2.11 3029 |   -2.06 3044 |  -28.07 3033 |  LSU New Orleans
3116  Jordan Brooks             =  -4.19      181  |   -2.07 3020 |   -2.12 3057 |  -27.22 3015 |  Gardner-Webb
3117  Chrishunti Walker         =  -4.19      101  |   -2.39 3105 |   -1.81 2979 |  -52.28 3183 |  Alcorn
3118  Genesis Schneeberg        =  -4.22      237  |   -2.16 3050 |   -2.05 3040 |  -24.76 2961 |  Campbell
3119  Gaia Castelli             =  -4.22      261  |   -1.84 2957 |   -2.38 3112 |  -27.50 3023 |  Northern Ky.
3120  Lena Most                 =  -4.22      105  |   -1.20 2606 |   -3.02 3166 |  -40.09 3162 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Kayce Hyman               =  -4.24      268  |   -2.58 3134 |   -1.66 2922 |  -30.13 3079 |  Bellarmine
3122  Jazlyn Johnson            =  -4.25      101  |   -1.74 2895 |   -2.50 3127 |  -52.77 3184 |  Alcorn
3123  Ahmani Klabunde           =  -4.25      207  |   -1.68 2872 |   -2.57 3134 |  -21.94 2863 |  Queens (NC)
3124  Sierra Chambers           =  -4.25      314  |   -2.35 3097 |   -1.90 3008 |  -14.39 2525 |  Nevada
3125  Zara Sestan               =  -4.26      371  |   -3.70 3180 |   -0.57 2181 |  -24.83 2964 |  Charleston So.
3126  Jailenn Green             =  -4.26      216  |   -1.82 2945 |   -2.44 3116 |  -31.88 3101 |  Central Mich.
3127  LaNicia Parker            =  -4.27      325  |   -1.80 2929 |   -2.46 3122 |  -20.99 2820 |  UNC Asheville
3128  Mazzy O'Brien             =  -4.29      204  |   -2.87 3150 |   -1.42 2811 |  -30.02 3077 |  Chicago St.
3129  Jahzara Leamon            =  -4.30      112  |   -2.13 3036 |   -2.17 3073 |  -48.23 3180 |  Morgan St.
3130  Nseije Ortiz              =  -4.31      247  |   -2.54 3130 |   -1.76 2968 |  -22.55 2893 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Skye Pepp                 =  -4.34      322  |   -2.91 3154 |   -1.44 2823 |  -26.67 3006 |  Delaware St.
3132  Becca Milon               =  -4.36      225  |   -2.27 3078 |   -2.09 3049 |  -27.97 3031 |  Northwestern St.
3133  DeAvion Wilson            =  -4.37      322  |   -2.03 3006 |   -2.33 3103 |  -35.53 3130 |  Texas Southern
3134  Micah Cooper              =  -4.37      240  |   -1.18 2586 |   -3.20 3174 |  -32.74 3106 |  Southeastern La.
3135  Jayla Cornelius           =  -4.37      287  |   -1.83 2949 |   -2.54 3131 |  -38.66 3156 |  Texas Southern
3136  Alana Powell              =  -4.38      321  |   -2.47 3116 |   -1.91 3010 |  -28.91 3056 |  Mount St. Mary's
3137  Gabby Sweeney             =  -4.39      184  |   -2.84 3148 |   -1.55 2882 |  -18.92 2740 |  Rider
3138  Courtney Swider           =  -4.46      176  |   -2.19 3057 |   -2.27 3089 |  -25.73 2986 |  Wofford
3139  Abigail Shoff             =  -4.47      307  |   -2.47 3117 |   -1.99 3029 |  -20.77 2809 |  Saint Mary's (CA)
3140  Violeta Rojas             =  -4.48      227  |   -2.84 3147 |   -1.65 2920 |  -31.50 3095 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Zainab Olalekan           =  -4.51      186  |   -1.65 2859 |   -2.85 3156 |  -18.98 2745 |  UTEP
3142  Chloe Crawford            =  -4.58      166  |   -2.30 3082 |   -2.28 3093 |  -42.10 3169 |  N.C. Central
3143  Taylor Crawford           =  -4.61      138  |   -1.72 2888 |   -2.89 3158 |  -37.13 3146 |  Mississippi Val.
3144  Rylee Sagester            =  -4.66      279  |   -1.18 2591 |   -3.48 3181 |  -22.34 2885 |  Wright St.
3145  Valentina Saric           =  -4.69      283  |   -3.72 3181 |   -0.97 2539 |  -30.88 3087 |  Mount St. Mary's
3146  Dzenifera Rieksta         =  -4.69      231  |   -2.16 3044 |   -2.53 3130 |  -31.47 3094 |  Northern Ky.
3147  Jada Johnson              =  -4.71      102  |   -0.96 2433 |   -3.75 3183 |  -49.93 3182 |  Wagner
3148  Lauren Cummings           =  -4.73      224  |   -2.12 3035 |   -2.61 3137 |  -33.32 3112 |  Charleston So.
3149  Kaylie Carr               =  -4.75      193  |   -2.89 3152 |   -1.86 2997 |  -37.35 3149 |  Prairie View
3150  Iva Cholakoska            =  -4.79      230  |   -2.33 3090 |   -2.46 3120 |  -32.34 3103 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Alivia Landy              =  -4.82      248  |   -4.16 3184 |   -0.67 2270 |  -34.36 3122 |  Wagner
3152  Telynn Lee-Rose           =  -4.86      360  |   -2.93 3156 |   -1.92 3013 |  -28.14 3037 |  Mississippi Val.
3153  Eva Andrews               =  -4.88      277  |   -2.15 3043 |   -2.73 3147 |  -31.19 3090 |  Mount St. Mary's
3154  Agatha Agba               =  -4.97      185  |   -2.49 3118 |   -2.48 3126 |  -39.28 3159 |  Wagner
3155  Sophia Edwin              =  -5.01      382  |   -2.86 3149 |   -2.15 3064 |  -28.07 3032 |  LSU New Orleans
3156  Jalyn Moore               =  -5.01      300  |   -2.43 3110 |   -2.58 3135 |  -27.57 3024 |  Niagara
3157  Janna Dauer               =  -5.01      136  |   -2.89 3151 |   -2.12 3059 |  -46.58 3177 |  Wagner
3158  Shiriah Harris            =  -5.03      178  |   -3.05 3164 |   -1.98 3026 |  -30.53 3083 |  Gardner-Webb
3159  Alisha Nunley             =  -5.03      213  |   -3.49 3177 |   -1.54 2872 |  -44.04 3176 |  Southern U.
3160  Jillian Dingler           =  -5.07      411  |   -3.40 3175 |   -1.67 2923 |  -17.54 2684 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Ja'la Douglas             =  -5.08      317  |   -2.44 3113 |   -2.64 3141 |  -31.04 3088 |  Mississippi Val.
3162  Destinie Gordon           =  -5.10      348  |   -2.19 3058 |   -2.91 3159 |  -29.67 3070 |  LSU New Orleans
3163  JADORE.HAYES.HAYES        =  -5.10      272  |   -2.15 3042 |   -2.95 3162 |  -23.23 2914 |  South Carolina St.
3164  Shrouq Amer               =  -5.18      349  |   -2.73 3142 |   -2.44 3117 |  -33.35 3113 |  N.C. Central
3165  Joi Williams              =  -5.20      288  |   -3.66 3178 |   -1.54 2873 |  -26.01 2992 |  Merrimack
3166  Kenya Ramsey              =  -5.23      114  |   -3.08 3166 |   -2.15 3068 |  -55.68 3185 |  Morgan St.
3167  Jada Morgan               =  -5.26      146  |   -2.57 3131 |   -2.69 3146 |  -48.64 3181 |  Alcorn
3168  Kaiden Kreinhagen         =  -5.29      404  |   -2.52 3123 |   -2.78 3152 |  -23.51 2921 |  Evansville
3169  Saray White               =  -5.31      153  |   -2.15 3040 |   -3.16 3171 |  -27.90 3028 |  CSUN
3170  Bryana Block              =  -5.31      412  |   -3.67 3179 |   -1.64 2919 |  -28.49 3046 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Sydnei Marshall           =  -5.49      383  |   -1.88 2969 |   -3.61 3182 |  -29.53 3069 |  Mississippi Val.
3172  Sierra Patricio           =  -5.49      253  |   -2.80 3146 |   -2.69 3145 |  -29.96 3076 |  Saint Peter's
3173  Alyssa Febres             =  -5.50      246  |   -2.36 3099 |   -3.14 3169 |  -28.25 3039 |  Presbyterian
3174  Grace Strickland          =  -5.54      262  |   -3.09 3167 |   -2.45 3119 |  -41.58 3167 |  Texas Southern
3175  Skylah Kemp               =  -5.56      253  |   -1.72 2890 |   -3.84 3184 |  -33.43 3116 |  Delaware St.
3176  Sami Mancini              =  -5.66      233  |   -1.79 2924 |   -3.87 3185 |  -33.06 3110 |  Utah St.
3177  Eboni Clay                =  -5.76      342  |   -4.02 3182 |   -1.74 2958 |  -35.00 3127 |  N.C. Central
3178  Sofia Ekh                 =  -5.98      387  |   -3.26 3172 |   -2.73 3148 |  -28.10 3035 |  Charleston So.
3179  Jisca Bila                =  -5.99      193  |   -2.92 3155 |   -3.08 3167 |  -40.57 3163 |  Niagara
3180  Mia Carter                =  -6.05      246  |   -3.30 3173 |   -2.75 3150 |  -32.91 3107 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Chardae Rumph             =  -6.09      161  |   -3.15 3168 |   -2.95 3161 |  -46.96 3178 |  Morgan St.
3182  Victoria Morris           =  -6.17      427  |   -3.00 3161 |   -3.17 3173 |  -32.63 3105 |  N.C. Central
3183  Joyce Mulumba             =  -6.23      254  |   -3.07 3165 |   -3.17 3172 |  -38.15 3154 |  Mississippi Val.
3184  Lana Beslic               =  -6.94      266  |   -4.26 3185 |   -2.68 3144 |  -39.45 3160 |  Wagner
3185  Marisa Gant               =  -7.41      265  |   -4.03 3183 |   -3.38 3178 |  -37.24 3147 |  Chicago St.
```
