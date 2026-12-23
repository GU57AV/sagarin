# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-22. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 22 Tuesday, 2210 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 99+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 71.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         = +10.26      479  |   +6.11    4 |   +4.15    5 |  +49.17    3 |  LSU
   2  Jada Williams             =  +9.90      472  |   +5.42   10 |   +4.48    2 |  +48.97    4 |  LSU
   3  JuJu Watkins              =  +9.19      473  |   +4.44   33 |   +4.76    1 |  +30.31  113 |  Southern California
   4  Olivia Olson              =  +8.99      378  |   +5.20   14 |   +3.78   13 |  +43.92   13 |  Michigan
   5  Aubrey Galvan             =  +8.83      447  |   +6.09    5 |   +2.74   87 |  +37.18   43 |  Vanderbilt
   6  Ajsa Sivka                =  +8.82      348  |   +5.13   15 |   +3.69   17 |  +42.27   22 |  Kentucky
   7  Tessa Johnson             =  +8.81      443  |   +6.35    1 |   +2.47  123 |  +32.32   87 |  South Carolina
   8  Syla Swords               =  +8.70      387  |   +5.06   16 |   +3.64   19 |  +42.81   18 |  Michigan
   9  Saniyah Hall              =  +8.43      415  |   +4.53   28 |   +3.90   11 |  +32.06   90 |  Southern California
  10  Jayda Clark               =  +8.42      407  |   +5.05   17 |   +3.37   29 |  +38.40   36 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Breya Cunningham          =  +8.34      356  |   +6.23    2 |   +2.12  209 |  +41.54   25 |  Texas
  12  Grace Knox                =  +8.32      370  |   +4.29   41 |   +4.03    8 |  +51.68    1 |  LSU
  13  Te'Yala Delfosse          =  +8.24      369  |   +4.85   20 |   +3.38   27 |  +42.57   20 |  Michigan
  14  Zamareya Jones            =  +8.23      418  |   +5.23   13 |   +3.00   52 |  +34.77   61 |  Louisville
  15  Jenica Lewis              =  +7.97      405  |   +5.70    8 |   +2.27  162 |  +24.76  217 |  Notre Dame
  16  Joyce Edwards             =  +7.87      386  |   +5.87    7 |   +2.00  249 |  +33.14   78 |  South Carolina
  17  Tajianna Roberts          =  +7.82      456  |   +4.90   19 |   +2.92   61 |  +32.65   85 |  Louisville
  18  Yuting Deng               =  +7.76      375  |   +6.21    3 |   +1.55  399 |  +28.75  142 |  Oklahoma St.
  19  Madison Booker            =  +7.66      461  |   +4.96   18 |   +2.70   94 |  +34.64   65 |  Texas
  20  Dallas Loughridge         =  +7.57      305  |   +5.36   11 |   +2.22  174 |  +44.12   10 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Mikayla Blakes            =  +7.54      465  |   +4.31   38 |   +3.23   39 |  +34.20   70 |  Vanderbilt
  22  Sarah Strong              =  +7.53      454  |   +4.06   48 |   +3.47   26 |  +15.16  501 |  UConn
  23  Agot Makeer               =  +7.51      386  |   +5.93    6 |   +1.58  390 |  +30.14  116 |  South Carolina
  24  Kendall Dudley            =  +7.49      330  |   +4.58   27 |   +2.91   63 |  +43.00   17 |  Michigan
  25  Jerzy Robinson            =  +7.22      307  |   +4.26   42 |   +2.96   56 |  +34.56   67 |  South Carolina
  26  Chloe Kitts               =  +7.16      325  |   +3.79   62 |   +3.37   30 |  +32.83   81 |  South Carolina
  27  Bryanna Preston           =  +7.13      356  |   +4.78   23 |   +2.35  141 |  +35.50   55 |  Texas
  28  Gabby Minus               =  +7.13      345  |   +4.22   43 |   +2.91   62 |  +34.95   60 |  Tennessee
  29  Donovyn Hunter            =  +7.04      402  |   +3.55   84 |   +3.49   25 |  +21.29  306 |  UCLA
  30  Clara Strack              =  +7.02      310  |   +3.46   92 |   +3.56   23 |  +41.86   23 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Imari Berry               =  +6.98      380  |   +4.61   26 |   +2.38  136 |  +36.13   48 |  Louisville
  32  Avery Howell              =  +6.98      358  |   +4.76   24 |   +2.21  177 |  +33.54   74 |  Washington
  33  Jaloni Cambridge          =  +6.92      431  |   +5.27   12 |   +1.64  369 |  +26.17  194 |  Ohio St.
  34  Gal Raviv                 =  +6.91      501  |   +3.66   76 |   +3.25   36 |  +24.39  228 |  Miami (FL)
  35  Jadyn Wooten              =  +6.91      429  |   +4.51   29 |   +2.41  128 |  +32.76   82 |  TCU
  36  Hannah Hidalgo            =  +6.89      490  |   +4.82   22 |   +2.07  225 |  +22.09  287 |  Notre Dame
  37  Jovana Popovic            =  +6.84      462  |   +3.61   80 |   +3.22   41 |  +13.34  577 |  UConn
  38  Kennedy Smith             =  +6.79      433  |   +3.73   67 |   +3.06   50 |  +28.08  152 |  Southern California
  39  Laci Steele               =  +6.78      279  |   +2.39  250 |   +4.39    3 |  +33.02   80 |  Wisconsin
  40  Elif Istanbulluoglu       =  +6.73      327  |   +2.89  156 |   +3.84   12 |  +35.93   50 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  MiLaysia Fulwiley         =  +6.72      343  |   +3.47   87 |   +3.25   37 |  +46.35    6 |  LSU
  42  Grace Grocholski          =  +6.66      403  |   +3.70   69 |   +2.96   58 |  +29.76  124 |  Minnesota
  43  Samyha Suffren            =  +6.66      375  |   +4.00   54 |   +2.65  101 |  +30.58  108 |  Virginia Tech
  44  Jazzy Davidson            =  +6.62      459  |   +4.35   35 |   +2.27  160 |  +28.08  151 |  Southern California
  45  Kathy-Emma Otto           =  +6.61      263  |   +3.01  138 |   +3.59   22 |  +35.53   54 |  Michigan St.
  46  Tianna Thompson           =  +6.55      340  |   +4.16   44 |   +2.40  129 |  +35.48   56 |  Baylor
  47  Gretchen Dolan            =  +6.49      327  |   +4.15   45 |   +2.33  145 |  +41.77   24 |  Illinois
  48  Riley Nelson              =  +6.47      272  |   +2.39  249 |   +4.08    7 |  +20.24  339 |  Duke
  49  Destiny Jackson           =  +6.46      266  |   +3.67   75 |   +2.79   80 |  +47.23    5 |  Illinois
  50  Kate Koval                =  +6.44      366  |   +4.03   51 |   +2.41  127 |  +31.82   93 |  Baylor


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  LeeLee Bell               =  +6.40      388  |   +3.15  122 |   +3.25   38 |  +28.87  141 |  Oklahoma
  52  Berry Wallace             =  +6.32      296  |   +5.52    9 |   +0.80  876 |  +40.67   27 |  Illinois
  53  Addy Nyemchek             =  +6.30      396  |   +4.04   50 |   +2.26  163 |  +25.71  204 |  Indiana
  54  Sayvia Sellers            =  +6.29      352  |   +4.48   31 |   +1.81  307 |  +33.03   79 |  Washington
  55  Britt Prince              =  +6.28      335  |   +3.67   74 |   +2.60  105 |  +34.99   59 |  Nebraska
  56  Sienna Betts              =  +6.25      356  |   +2.29  277 |   +3.96    9 |  +20.98  318 |  UCLA
  57  Liv McGill                =  +6.22      367  |   +4.29   40 |   +1.93  269 |  +27.03  174 |  Oklahoma St.
  58  Alana Obianozie           =  +6.18      336  |   +2.95  149 |   +3.23   40 |  +25.83  201 |  Louisiana Tech
  59  KK Arnold                 =  +6.17      398  |   +3.13  126 |   +3.05   51 |  +14.77  514 |  UConn
  60  Kaylene Smikle            =  +6.17      411  |   +4.00   55 |   +2.17  193 |  +30.11  117 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  ZaKiyah Johnson           =  +6.16      360  |   +3.46   91 |   +2.70   96 |  +49.31    2 |  LSU
  62  Tilda Trygger             =  +6.13      308  |   +3.44   94 |   +2.69   97 |  +34.60   66 |  Washington
  63  Diana Collins             =  +6.13      312  |   +2.49  232 |   +3.64   20 |  +38.59   33 |  Kentucky
  64  Mackenly Randolph         =  +6.10      306  |   +4.83   21 |   +1.28  540 |  +33.88   72 |  Louisville
  65  Trinity Turner            =  +6.05      420  |   +4.45   32 |   +1.60  384 |  +29.05  139 |  Baylor
  66  Ashlynn Shade             =  +6.02      410  |   +4.49   30 |   +1.53  403 |  +14.25  542 |  UConn
  67  Milou van Vliet           =  +5.99      238  |   +3.60   81 |   +2.39  132 |  +26.83  175 |  Fairfield
  68  Anovia Sheals             =  +5.98      473  |   +3.23  112 |   +2.75   86 |  +13.33  580 |  George Mason
  69  Alayna West               =  +5.94      400  |   +3.24  108 |   +2.70   95 |  +32.61   86 |  Alabama
  70  Sahara Williams           =  +5.94      431  |   +3.13  125 |   +2.81   76 |  +27.71  159 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Amarachi Kimpson          =  +5.89      445  |   +3.11  130 |   +2.79   81 |  +24.50  225 |  Miami (FL)
  72  Clara Bielefeld           =  +5.89      285  |   +2.34  266 |   +3.54   24 |  +36.35   46 |  TCU
  73  Taylor Stremlow           =  +5.87      277  |   +4.00   56 |   +1.87  290 |  +28.69  143 |  Iowa
  74  Zya Vann                  =  +5.87      335  |   +3.42   97 |   +2.45  125 |  +35.06   58 |  Texas
  75  Aaliyah Crump             =  +5.82      309  |   +2.83  169 |   +2.99   55 |  +16.47  460 |  Duke
  76  Jordyn Jackson            =  +5.79      244  |   +3.67   73 |   +2.12  210 |  +31.71   96 |  Maryland
  77  Jacy Abii                 =  +5.78      405  |   +3.46   90 |   +2.32  148 |  +22.63  273 |  Notre Dame
  78  Leila Wells               =  +5.78      397  |   +3.01  140 |   +2.77   83 |  +28.35  147 |  Virginia Tech
  79  Chazadi Wright            =  +5.78      420  |   +3.43   96 |   +2.35  142 |  +23.89  240 |  Iowa
  80  Monique Bobongie          =  +5.75      333  |   +2.87  159 |   +2.88   67 |  +31.62   98 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Addi Mack                 =  +5.70      365  |   +2.97  145 |   +2.73   88 |  +23.89  239 |  Maryland
  82  Amiah Hargrove            =  +5.69      250  |   +1.57  504 |   +4.12    6 |  +38.48   34 |  Nebraska
  83  Brooklyn Stewart          =  +5.68      328  |   +3.18  121 |   +2.51  114 |  +31.01  103 |  Oklahoma
  84  Kennedy Blair             =  +5.67      387  |   +3.56   83 |   +2.11  212 |  +29.30  134 |  Michigan St.
  85  Allison Weidner           =  +5.66      236  |   +2.93  152 |   +2.73   89 |  +39.09   32 |  Nebraska
  86  Jada Eads                 =  +5.66      365  |   +3.18  120 |   +2.47  120 |  +27.54  164 |  Tennessee
  87  Kylee Kitts               =  +5.62      358  |   +3.89   60 |   +1.74  334 |  +26.81  176 |  Ohio St.
  88  Alicia Tournebize         =  +5.61      166  |   +2.34  270 |   +3.27   35 |  +44.31    8 |  South Carolina
  89  Natalie Potts             =  +5.60      257  |   +3.77   64 |   +1.83  301 |  +37.45   42 |  Nebraska
  90  Taissa Queiroz            =  +5.59      289  |   +2.38  253 |   +3.21   45 |  +24.59  221 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Tara Daye                 =  +5.56      425  |   +3.76   66 |   +1.80  308 |  +26.65  178 |  Rutgers
  92  Uche Izoje                =  +5.53      376  |   +2.73  188 |   +2.79   78 |  +20.21  341 |  Syracuse
  93  Kate Harpring             =  +5.51      399  |   +3.26  107 |   +2.24  169 |  +18.02  413 |  North Carolina
  94  Ahnay Adams               =  +5.48      433  |   +3.14  124 |   +2.34  144 |  +24.42  226 |  Miami (FL)
  95  Zahirah Walton            =  +5.47      376  |   +2.80  174 |   +2.67   99 |  +20.07  344 |  West Virginia
  96  McKenna Woliczko          =  +5.47      335  |   +4.67   25 |   +0.80  879 |  +27.39  169 |  Iowa
  97  Emely Rodriguez           =  +5.45      313  |   +1.70  449 |   +3.74   14 |  +20.81  323 |  Syracuse
  98  Amari Whiting             =  +5.43      321  |   +1.82  416 |   +3.62   21 |  +26.28  191 |  Iowa
  99  Fadima Tall               =  +5.43      409  |   +3.99   57 |   +1.44  448 |  +12.32  614 |  Princeton
 100  Asia Boone                =  +5.40      330  |   +3.11  129 |   +2.29  157 |  +36.67   45 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Natalie Kussow            =  +5.39      395  |   +4.34   36 |   +1.05  682 |  +28.47  145 |  Minnesota
 102  Laila Reynolds            =  +5.37      329  |   +2.03  349 |   +3.34   32 |  +42.34   21 |  LSU
 103  Sophia Vital              =  +5.35      424  |   +3.03  136 |   +2.32  151 |  +19.75  350 |  Rhode Island
 104  Ava Heiden                =  +5.32      316  |   +2.00  361 |   +3.32   34 |  +26.77  177 |  Iowa
 105  Maddie Webber             =  +5.31      300  |   +3.30  105 |   +2.01  245 |  +39.54   31 |  Illinois
 106  Tamar Singer              =  +5.30      507  |   +1.60  493 |   +3.69   16 |  +25.73  203 |  Butler
 107  Devin Coppinger           =  +5.28      357  |   +4.01   53 |   +1.27  543 |  +30.73  106 |  Washington
 108  Talaysia Cooper           =  +5.25      366  |   +1.54  518 |   +3.71   15 |  +24.74  218 |  Ole Miss
 109  Zakiya Stephenson         =  +5.24      413  |   +2.34  267 |   +2.90   65 |  +17.58  424 |  James Madison
 110  Jordan Lee                =  +5.23      427  |   +2.84  165 |   +2.39  131 |  +27.56  162 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Favour Nwaedozi           =  +5.21      341  |   +3.40   98 |   +1.81  306 |  +26.31  187 |  Mississippi St.
 112  Ashlyn Watkins            =  +5.18      288  |   +2.37  256 |   +2.81   77 |  +30.37  112 |  South Carolina
 113  Toby Fournier             =  +5.18      271  |   +2.26  281 |   +2.92   60 |  +16.22  468 |  Duke
 114  Libby Fandel              =  +5.15      458  |   +3.48   86 |   +1.67  362 |  +11.51  647 |  Kansas
 115  McKinna Brackens          =  +5.15      421  |   +3.64   79 |   +1.52  415 |  +24.40  227 |  Arizona St.
 116  Lena Girardi              =  +5.15      393  |   +2.86  163 |   +2.29  156 |  +18.65  391 |  Utah
 117  Theryn Hallock            =  +5.12      277  |   +2.48  235 |   +2.64  102 |  +31.79   94 |  Michigan St.
 118  Courtney Ogden            =  +5.11      246  |   +1.45  563 |   +3.65   18 |  +40.60   28 |  Michigan
 119  Gia Cooke                 =  +5.09      408  |   +3.78   63 |   +1.31  514 |  +19.01  373 |  West Virginia
 120  Solè Williams             =  +5.09      384  |   +3.69   71 |   +1.40  466 |  +18.64  392 |  Florida St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Jade Tillman              =  +5.08      269  |   +3.09  134 |   +1.99  254 |  +28.09  150 |  Ole Miss
 122  Laila Hull                =  +5.08      264  |   +2.77  178 |   +2.31  152 |  +24.57  223 |  North Carolina
 123  Daniela Abies             =  +5.08      399  |   +3.39  100 |   +1.69  355 |  +21.46  300 |  St. John's (NY)
 124  Shaila Nde                =  +5.04      427  |   +2.67  195 |   +2.37  137 |  +19.19  365 |  Kansas St.
 125  Lanie Grant               =  +5.03      375  |   +3.98   58 |   +1.05  681 |  +29.32  131 |  TCU
 126  Maya Makalusky            =  +5.02      324  |   +3.02  137 |   +2.00  252 |  +27.67  160 |  Indiana
 127  Lizzy Spaight             =  +5.01      164  |   +2.84  168 |   +2.17  187 |  +44.09   11 |  Texas
 128  Jessica Dimaro            =  +5.00      260  |   +2.05  345 |   +2.95   59 |  +30.45  110 |  Virginia Tech
 129  Kailey Woolston           =  +4.99      411  |   +2.84  166 |   +2.15  202 |  +20.80  324 |  BYU
 130  Jessie-May Hall           =  +4.98      304  |   +4.30   39 |   +0.68  981 |  +29.95  121 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Aaliyah Guyton            =  +4.94      304  |   +4.36   34 |   +0.58 1056 |  +37.78   41 |  Illinois
 132  Aaliyah Chavez            =  +4.94      390  |   +2.23  289 |   +2.71   92 |  +22.12  283 |  Oklahoma
 133  Sara Sambolic             =  +4.92      200  |   +2.75  183 |   +2.17  189 |  +35.90   51 |  Michigan St.
 134  Naomi White               =  +4.92      371  |   +2.91  155 |   +2.01  248 |  +26.06  199 |  Tennessee
 135  Claire Johnson            =  +4.90      363  |   +2.96  148 |   +1.94  265 |  +19.40  358 |  Murray St.
 136  Me'Arah O'Neal            =  +4.87      294  |   +2.12  321 |   +2.76   85 |  +38.45   35 |  Kentucky
 137  KK Bransford              =  +4.87      352  |   +2.37  258 |   +2.50  116 |  +18.35  404 |  UCLA
 138  Karlee White              =  +4.87      386  |   +3.64   78 |   +1.23  567 |   +8.30  815 |  Harvard
 139  Audi Crooks               =  +4.80      368  |   +2.94  151 |   +1.86  294 |  +24.23  229 |  Oklahoma St.
 140  Taliyah Henderson         =  +4.79      334  |   +1.94  377 |   +2.85   69 |  +21.23  309 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Kate Sears                =  +4.79      352  |   +3.10  132 |   +1.69  353 |  +27.98  153 |  Virginia Tech
 142  Kennedy Simpson           =  +4.78      249  |   +2.60  207 |   +2.18  185 |  +29.52  128 |  Tulane
 143  Lety Vasconcelos          =  +4.78      205  |   +1.56  511 |   +3.22   43 |  +45.28    7 |  Illinois
 144  Jasmine Brown-Hagger      =  +4.75      296  |   +1.96  370 |   +2.79   79 |  +39.55   30 |  Illinois
 145  Madison Francis           =  +4.71      373  |   +3.82   61 |   +0.89  805 |  +23.68  246 |  Mississippi St.
 146  Kennedie Shuler           =  +4.69      393  |   +2.73  187 |   +1.96  261 |  +10.00  721 |  Oregon St.
 147  Ava Watson                =  +4.67      399  |   +2.53  221 |   +2.14  205 |  +22.57  274 |  Ohio St.
 148  Clara Silva               =  +4.66      376  |   +2.63  201 |   +2.03  241 |  +29.55  127 |  TCU
 149  Naomi Jones               =  +4.65      310  |   +3.06  135 |   +1.59  386 |  +30.21  114 |  Alabama
 150  Mia Woolfolk              =  +4.60      359  |   +2.39  248 |   +2.21  175 |  +32.24   88 |  Vanderbilt


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Gisella Maul              =  +4.58      354  |   +2.69  192 |   +1.89  286 |  +20.88  321 |  California
 152  Savannah Swords           =  +4.57      291  |   +3.21  114 |   +1.35  495 |  +33.68   73 |  Kentucky
 153  Blanca Quinonez           =  +4.57      326  |   +1.57  501 |   +3.00   53 |  +12.43  610 |  UConn
 154  Skye Belker               =  +4.53      402  |   +1.65  472 |   +2.88   66 |  +11.59  644 |  Princeton
 155  Mia Pauldo                =  +4.52      509  |   +3.38  101 |   +1.14  620 |  +22.73  268 |  Rutgers
 156  Alex-Anne Bessette        =  +4.52      241  |   +3.24  109 |   +1.28  541 |  +23.07  261 |  Iowa St.
 157  Rashunda Jones            =  +4.51      432  |   +2.59  211 |   +1.92  273 |  +23.12  257 |  Arizona St.
 158  Sara Okeke                =  +4.50      315  |   +4.12   46 |   +0.39 1224 |  +30.18  115 |  Southern California
 159  Diawna Carter-Hartley     =  +4.46      276  |   +2.82  171 |   +1.64  370 |  +13.54  569 |  Xavier
 160  Bri McDaniel              =  +4.46      286  |   +2.01  355 |   +2.44  126 |  +19.69  352 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Aniya Trent               =  +4.45      344  |   +2.59  208 |   +1.86  293 |  +27.55  163 |  Virginia Tech
 162  Tzoana Tampakou           =  +4.45      260  |   +1.98  367 |   +2.48  119 |  +23.11  259 |  Kansas St.
 163  Ashley Sofilkanich        =  +4.44      206  |   +2.05  343 |   +2.39  133 |  +43.10   16 |  Michigan
 164  Gina Garcia               =  +4.44      432  |   +3.09  133 |   +1.35  497 |  +18.18  408 |  Kansas St.
 165  Gianna Corbitt            =  +4.43      324  |   +1.83  411 |   +2.60  106 |  +24.03  234 |  Miami (FL)
 166  Aaliyah Moore             =  +4.43      283  |   +2.36  260 |   +2.06  226 |  +26.16  195 |  Tennessee
 167  Anna Minaeva              =  +4.40      237  |   +2.17  306 |   +2.24  171 |  +43.30   15 |  LSU
 168  Desiree Wooten            =  +4.40      485  |   +2.52  225 |   +1.88  287 |  +12.55  609 |  NC State
 169  Autumn Fleary             =  +4.39      281  |   +2.48  236 |   +1.91  279 |  +14.44  531 |  Duke
 170  Reese Beaty               =  +4.38      397  |   +2.92  154 |   +1.46  440 |  +22.50  276 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Kennedy Fauntleroy        =  +4.38      386  |   +3.00  141 |   +1.38  481 |  +24.03  233 |  Tennessee
 172  Judit Valero              =  +4.37      406  |   +1.03  771 |   +3.34   31 |  +26.53  181 |  Butler
 173  Brooklyn Meyer            =  +4.37      327  |   +3.65   77 |   +0.71  958 |   +6.97  917 |  South Dakota St.
 174  Jess-Mine Zodia           =  +4.35      281  |   +2.09  329 |   +2.25  166 |  +24.94  214 |  Miami (FL)
 175  Mykelle Richards          =  +4.34      215  |   +1.35  612 |   +2.99   54 |  +35.35   57 |  Alabama
 176  Madison Morson            =  +4.34      340  |   +0.96  804 |   +3.38   28 |  +23.40  253 |  Arizona St.
 177  Hannah Chicken            =  +4.33      335  |   +2.51  227 |   +1.82  305 |  +17.90  414 |  Illinois St.
 178  Tori Oehrlein             =  +4.32      254  |   +3.90   59 |   +0.42 1192 |  +30.38  111 |  Minnesota
 179  Cassie Gallagher          =  +4.32      427  |   +2.53  220 |   +1.79  316 |   +9.76  736 |  Marshall
 180  Ayla McDowell             =  +4.31      115  |   +2.16  311 |   +2.14  204 |  +44.08   12 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Shay Bollin               =  +4.30      238  |   +2.25  283 |   +2.05  237 |  +29.41  129 |  Wisconsin
 182  Timea Gardiner            =  +4.30      324  |   +2.62  203 |   +1.68  359 |  +19.23  364 |  UCLA
 183  Nunu Agara                =  +4.29      330  |   +1.42  584 |   +2.87   68 |  +21.22  310 |  Maryland
 184  Meredith Venner           =  +4.28      262  |   +2.77  179 |   +1.52  413 |  +31.33  101 |  Pittsburgh
 185  Isimenme Ozzy-Momodu      =  +4.26      242  |   +2.87  160 |   +1.39  473 |  +29.90  122 |  Oklahoma
 186  Chyra Evans               =  +4.26      337  |   +2.20  294 |   +2.06  230 |  +18.75  387 |  Utah
 187  Kymora Johnson            =  +4.25      489  |   +4.04   49 |   +0.21 1393 |  +10.22  709 |  Virginia
 188  Ari Long                  =  +4.24      455  |   +2.51  230 |   +1.74  335 |  +14.77  515 |  Oregon
 189  Ryann Bennett             =  +4.24      249  |   +3.72   68 |   +0.52 1105 |  +27.79  156 |  Southern California
 190  Logan Nissley             =  +4.24      186  |   +3.12  128 |   +1.12  639 |  +33.15   77 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Jada Richard              =  +4.23      406  |   +2.07  338 |   +2.17  192 |  +21.72  292 |  Ole Miss
 192  Madison St. Rose          =  +4.23      424  |   +4.34   37 |   -0.11 1737 |  +19.47  356 |  Notre Dame
 193  Amori Jarrett             =  +4.22      272  |   +2.01  357 |   +2.21  178 |  +22.11  284 |  Rhode Island
 194  Ayanna-Sarai Darrington   =  +4.22      219  |   +1.68  458 |   +2.54  113 |  +29.26  136 |  Arizona St.
 195  Kennedy Klick             =  +4.21      208  |   +3.20  116 |   +1.01  715 |  +31.91   92 |  Minnesota
 196  Delaney Thomas            =  +4.21      265  |   +2.14  316 |   +2.07  224 |  +14.36  534 |  Duke
 197  Kennedy Cambridge         =  +4.21      413  |   +0.87  879 |   +3.34   33 |  +21.69  293 |  Ohio St.
 198  Avary Cain                =  +4.19      418  |   +2.96  146 |   +1.23  566 |  +15.61  485 |  Oregon
 199  Hilke Feldrappe           =  +4.18      391  |   +1.44  569 |   +2.73   90 |   +9.53  748 |  Columbia
 200  Chloe Briggs              =  +4.18      385  |   +2.00  358 |   +2.17  186 |  +11.37  654 |  California Baptist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Brihanna Crittendon       =  +4.17      218  |   +0.96  811 |   +3.21   46 |  +34.71   63 |  Texas
 202  Taryn Barbot              =  +4.16      460  |   +2.82  170 |   +1.34  502 |  +24.09  231 |  Pittsburgh
 203  Brinley Cannon            =  +4.16      349  |   +2.35  263 |   +1.80  309 |  +20.89  320 |  BYU
 204  Taylor Feldman            =  +4.14      158  |   +2.06  341 |   +2.08  217 |  +25.55  207 |  High Point
 205  Tianna Chambers           =  +4.13      375  |   +1.63  477 |   +2.50  117 |  +29.32  132 |  Alabama
 206  Kristina Ouimette         =  +4.13      318  |   +3.28  106 |   +0.84  845 |  +12.58  607 |  Green Bay
 207  Melissa Guillet           =  +4.12      301  |   +3.56   82 |   +0.56 1082 |  +23.94  235 |  Mississippi St.
 208  Qadence Samuels           =  +4.12      452  |   +2.63  202 |   +1.49  426 |  +11.86  634 |  NC State
 209  Olivia Vukosa             =  +4.10      225  |   +0.88  867 |   +3.22   42 |  +15.43  492 |  UConn
 210  Brooke Moore              =  +4.10      258  |   +1.73  438 |   +2.37  138 |  +25.68  205 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Jordan Marshall           =  +4.09      366  |   +1.33  630 |   +2.77   84 |  +20.74  325 |  Louisiana Tech
 212  Meredith Mayes            =  +4.08      175  |   +2.58  212 |   +1.50  422 |  +24.71  219 |  Abilene Christian
 213  Elsa Lemmilä              =  +4.07      336  |   +1.45  568 |   +2.62  104 |  +23.40  254 |  Ohio St.
 214  Lili Krasovec             =  +4.06      358  |   +1.48  551 |   +2.58  109 |  +27.05  172 |  Butler
 215  Malia Samuels             =  +4.06      394  |   +1.90  388 |   +2.16  198 |  +22.43  279 |  Indiana
 216  Jordan Speiser            =  +4.06      381  |   +2.44  241 |   +1.62  377 |  +23.62  247 |  Oklahoma
 217  Stailee Heard             =  +4.06      436  |   +2.98  143 |   +1.08  663 |  +20.93  319 |  Oklahoma St.
 218  Caliyah DeVillasee        =  +4.06      426  |   +2.65  197 |   +1.40  467 |   +9.04  778 |  Cincinnati
 219  Khamil Pierre             =  +4.04      460  |   +3.46   89 |   +0.58 1064 |  +12.20  619 |  NC State
 220  Mackenzie Nelson          =  +4.03      413  |   -0.14 1700 |   +4.18    4 |  +18.25  407 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Bella Hines               =  +4.03      287  |   +1.96  373 |   +2.07  221 |  +32.18   89 |  TCU
 222  Claire O'Connor           =  +4.03      209  |   +2.56  216 |   +1.47  438 |  +21.50  299 |  Colorado
 223  Meghan Andersen           =  +4.02      406  |   +2.72  189 |   +1.30  524 |  +15.29  497 |  Fairfield
 224  Mara Braun                =  +4.01      403  |   +3.19  119 |   +0.82  861 |  +25.82  202 |  Minnesota
 225  Fliss Henderson           =  +4.00      359  |   +2.37  254 |   +1.63  375 |   +7.95  845 |  Columbia
 226  Jhai Johnson              =  +3.99      245  |   +2.63  200 |   +1.36  493 |  +35.89   52 |  Vanderbilt
 227  Shawnee Nordstrom         =  +3.97      381  |   +2.52  224 |   +1.46  441 |  +11.62  641 |  LMU (CA)
 228  Nevaeh Foster             =  +3.97      391  |   +1.67  460 |   +2.29  154 |  +13.99  553 |  UIC
 229  Carys Baker               =  +3.96      329  |   +1.91  384 |   +2.05  236 |  +31.47   99 |  Louisville
 230  Olivia Hutcherson         =  +3.96      373  |   +1.61  490 |   +2.34  143 |   +9.92  725 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Alisa Williams            =  +3.95      228  |   +2.17  307 |   +1.79  314 |  +27.50  166 |  Indiana
 232  Adaline Sheplee           =  +3.94      326  |   +3.15  123 |   +0.80  880 |  +22.11  285 |  Wisconsin
 233  Ny'Ceara Pryor            =  +3.94      469  |   +2.19  298 |   +1.75  328 |  +18.88  379 |  St. John's (NY)
 234  Giselle Janowski          =  +3.94      228  |   +1.63  478 |   +2.31  153 |  +27.31  170 |  Wisconsin
 235  Ace Austin                =  +3.92      529  |   +3.34  103 |   +0.59 1053 |  +25.59  206 |  Alabama
 236  Fatmata Janneh            =  +3.92      342  |   +2.88  158 |   +1.05  687 |  +26.51  182 |  Tennessee
 237  Fatou Diakite             =  +3.91      338  |   +3.24  111 |   +0.67  991 |  +17.16  445 |  South Fla.
 238  Alexia Weaver             =  +3.87      387  |   +2.35  265 |   +1.53  408 |  +18.62  393 |  Louisiana Tech
 239  Laia Conesa               =  +3.87      341  |   +2.84  167 |   +1.03  694 |  +17.51  428 |  Utah
 240  Evalyse Cole              =  +3.86      314  |   +1.02  775 |   +2.83   73 |   +9.44  754 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Sienna Harvey             =  +3.85      407  |   +1.72  443 |   +2.13  206 |  +15.77  481 |  Iowa St.
 242  Julia Scott               =  +3.85      220  |   +2.39  251 |   +1.46  439 |  +23.49  251 |  Clemson
 243  Lainie Douglas            =  +3.85      364  |   +2.95  150 |   +0.90  794 |  +12.14  621 |  Missouri St.
 244  Lola Lampley              =  +3.85      210  |   +1.74  436 |   +2.11  214 |  +42.78   19 |  LSU
 245  Nevaeh Jackson            =  +3.85      465  |   +1.60  494 |   +2.25  168 |  +24.60  220 |  Butler
 246  Tanja Valancic            =  +3.83      391  |   +2.45  239 |   +1.38  480 |   +2.44 1289 |  Washington St.
 247  Maddi Stewart             =  +3.82      170  |   +1.00  792 |   +2.82   75 |  +38.36   37 |  Nebraska
 248  Milan Brown               =  +3.82      377  |   +0.61 1071 |   +3.21   44 |  +18.66  389 |  Georgia
 249  Divine Tumba              =  +3.79      219  |   +1.62  487 |   +2.17  188 |  +22.57  275 |  West Virginia
 250  Ambrosia Cole             =  +3.79      428  |   +1.46  559 |   +2.33  147 |  +14.02  552 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Kayla Nelms               =  +3.78      215  |   +3.45   93 |   +0.33 1269 |  +29.96  120 |  Baylor
 252  Adriana Díaz              =  +3.78      198  |   +3.70   70 |   +0.08 1544 |  +26.51  184 |  Ohio St.
 253  Mary Moses Amaniyo        =  +3.78      297  |   +1.31  641 |   +2.47  121 |   +9.82  734 |  UTEP
 254  Rhyan Mogel               =  +3.78      317  |   +1.52  526 |   +2.25  165 |  +13.70  562 |  Portland
 255  Skye Owen                 =  +3.78      283  |   +2.16  309 |   +1.61  380 |  +24.57  224 |  Florida
 256  Elodie Lutbert            =  +3.77      371  |   +2.56  215 |   +1.21  576 |  +13.60  566 |  Houston
 257  Aliyahna Morris           =  +3.76      363  |   +2.53  223 |   +1.24  563 |  +10.46  698 |  Arizona
 258  Addison Harris            =  +3.76      234  |   -0.19 1748 |   +3.95   10 |  +11.06  663 |  Montana St.
 259  Ashlyn Koupal             =  +3.76      235  |   +2.69  193 |   +1.07  666 |  +32.06   91 |  Nebraska
 260  Rylie Theuerkauf          =  +3.76      296  |   +2.08  333 |   +1.68  358 |  +27.44  167 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Kennadi Williams          =  +3.76      231  |   +0.91  849 |   +2.85   70 |  +33.30   76 |  Nebraska
 262  Mecailin Marshall         =  +3.75      298  |   +2.34  269 |   +1.41  464 |  +15.90  480 |  Colorado
 263  Adeang Ring               =  +3.74      211  |   +1.82  415 |   +1.92  272 |  +16.38  464 |  Virginia
 264  Edina Strausz             =  +3.74      337  |   +1.29  651 |   +2.45  124 |  +21.14  311 |  Tulane
 265  Savannah Catalon          =  +3.73      463  |   +1.46  562 |   +2.27  161 |   +5.77 1011 |  Seton Hall
 266  Ariyana Cradle            =  +3.72      221  |   +1.84  406 |   +1.88  288 |  +31.26  102 |  Louisville
 267  Camille Williams          =  +3.71      128  |   +2.86  161 |   +0.85  833 |  +44.30    9 |  TCU
 268  Taryn Sides               =  +3.67      491  |   +0.71  991 |   +2.96   57 |  +15.99  477 |  Kansas St.
 269  Trinity Jones             =  +3.66      297  |   +0.94  821 |   +2.72   91 |  +20.36  336 |  Maryland
 270  Emilee Skinner            =  +3.65      219  |   +2.30  275 |   +1.35  496 |  +13.24  585 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Lola Donez                =  +3.62      323  |   +1.30  646 |   +2.32  150 |  +18.71  388 |  Fresno St.
 272  Madison O'Connor          =  +3.60      177  |   +0.51 1148 |   +3.10   49 |  +15.00  506 |  Montana St.
 273  Camdyn Nelson             =  +3.59      469  |   +2.69  191 |   +0.90  799 |   +8.71  798 |  Northwestern
 274  Marta Llompart            =  +3.57      440  |   +2.00  359 |   +1.57  394 |  +11.80  635 |  Houston
 275  Jamison Philip            =  +3.57      219  |   +0.75  970 |   +2.82   74 |  +13.07  592 |  Montana St.
 276  Justine Loubens           =  +3.57      108  |   +1.79  421 |   +1.78  320 |  +40.45   29 |  South Carolina
 277  Jill Jekot                =  +3.57      313  |   +2.08  331 |   +1.49  432 |   +4.31 1136 |  Saint Joseph's
 278  Nya Smith                 =  +3.56      422  |   +1.79  425 |   +1.77  321 |  +18.82  383 |  Georgia
 279  Kennedy Sanders           =  +3.56      312  |   +2.37  257 |   +1.19  592 |  +15.42  493 |  Colorado
 280  Brooke Quarles-Daniels    =  +3.56      123  |   +1.48  553 |   +2.08  220 |  +35.84   53 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Oluchi Okananwa           =  +3.55      324  |   +2.96  147 |   +0.59 1051 |  +18.84  382 |  Maryland
 282  Taliah Scott              =  +3.55      418  |   +2.99  142 |   +0.56 1086 |  +25.35  210 |  Baylor
 283  Moriah Murray             =  +3.53      406  |   +3.19  117 |   +0.34 1262 |  +17.03  451 |  Florida
 284  Jaylah Lampley            =  +3.52      397  |   +2.09  330 |   +1.43  453 |  +23.89  238 |  Rutgers
 285  Gracie Merkle             =  +3.50      250  |   +2.57  213 |   +0.93  763 |  +29.30  133 |  Minnesota
 286  Arianna Roberson          =  +3.50      240  |   +2.23  288 |   +1.27  544 |  +11.35  656 |  Duke
 287  Lucia Yenes               =  +3.50      304  |   +2.86  162 |   +0.64 1012 |  +12.33  613 |  San Francisco
 288  Zoe Best                  =  +3.48      329  |   +1.57  505 |   +1.92  276 |   +5.89 1003 |  Charlotte
 289  Sophie Burrows            =  +3.48      284  |   +3.54   85 |   -0.06 1687 |  +19.82  349 |  North Carolina
 290  Janeya Grant              =  +3.48      369  |   +1.40  594 |   +2.07  222 |  +19.69  351 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Kenzie Hare               =  +3.48      412  |   +2.22  292 |   +1.26  552 |  +21.25  308 |  Indiana
 292  Trista Fayta              =  +3.47      386  |   +2.16  310 |   +1.31  516 |  +14.92  509 |  Illinois St.
 293  Martina Borrellas         =  +3.47      327  |   +2.68  194 |   +0.79  886 |  +19.02  372 |  Rhode Island
 294  Savannah Henderson        =  +3.47      326  |   +2.76  181 |   +0.71  959 |  +18.54  397 |  Florida St.
 295  McKenna Johnson           =  +3.46      302  |   +2.49  233 |   +0.97  742 |  +11.66  640 |  Green Bay
 296  Marya Boiko               =  +3.46      146  |   +1.40  593 |   +2.06  229 |  +35.97   49 |  Maryland
 297  Cearah Parchment          =  +3.46      166  |   +2.62  205 |   +0.85  841 |  +38.26   38 |  Illinois
 298  Taylor Barbot             =  +3.45      414  |   +2.40  244 |   +1.05  683 |  +23.88  241 |  Pittsburgh
 299  Delanie Hill              =  +3.45      382  |   +2.47  238 |   +0.98  737 |  +17.46  432 |  Rhode Island
 300  Rachael Okokoh            =  +3.44      203  |   +0.30 1310 |   +3.14   47 |  +29.20  137 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Madison Greene            =  +3.43      275  |   +1.32  636 |   +2.11  211 |  +31.00  104 |  Vanderbilt
 302  Saniya Jackson            =  +3.41      438  |   +1.55  514 |   +1.85  295 |  +24.20  230 |  Butler
 303  Ja'Mia Harris             =  +3.40      364  |   +1.67  459 |   +1.72  344 |  +11.43  653 |  Auburn
 304  Kiyomi McMiller           =  +3.40      283  |   +1.74  433 |   +1.66  365 |  +12.63  603 |  Florida
 305  Shannon Dowell            =  +3.40      353  |   +1.23  683 |   +2.17  190 |  +17.74  419 |  California
 306  Ellie Muller              =  +3.39      286  |   +3.21  115 |   +0.18 1429 |  +17.65  421 |  Missouri
 307  Rusne Augustinaite        =  +3.39      264  |   +1.31  642 |   +2.08  218 |  +21.64  295 |  Clemson
 308  Dora Toman                =  +3.39      338  |   +2.22  293 |   +1.17  604 |  +18.86  381 |  Tulsa
 309  Brynn McGaughy            =  +3.38      309  |   +2.38  252 |   +0.99  725 |  +29.40  130 |  Washington
 310  Khyala Ngodu              =  +3.37      324  |   +2.06  340 |   +1.31  520 |  +17.60  422 |  West Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Anaya Hardy               =  +3.36      370  |   +1.73  437 |   +1.63  374 |  +18.49  400 |  Notre Dame
 312  Stefanie Ingram           =  +3.35      432  |   +3.19  118 |   +0.17 1446 |  +14.16  546 |  South Fla.
 313  Rylee Little              =  +3.34      251  |   +2.10  324 |   +1.24  562 |  +20.82  322 |  Utah
 314  Aiyana Mitchell           =  +3.33      260  |   +1.46  561 |   +1.87  291 |  +31.67   97 |  Vanderbilt
 315  Reese Ross                =  +3.32      361  |   +2.44  240 |   +0.88  816 |  +27.18  171 |  Baylor
 316  Lay Fantroy               =  +3.32      395  |   +1.10  735 |   +2.21  176 |  +20.58  332 |  Texas St.
 317  Emilee Fox                =  +3.32      338  |   +3.68   72 |   -0.37 1978 |   +5.12 1068 |  South Dakota St.
 318  Filipa Barros             =  +3.31      391  |   +2.36  262 |   +0.95  754 |  +15.29  498 |  Utah
 319  Cali Smallwood            =  +3.31      213  |   +2.64  199 |   +0.67  992 |  +25.31  211 |  Mississippi St.
 320  Ky'She Lunan              =  +3.31      378  |   +1.41  592 |   +1.90  283 |  +14.03  551 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Talexa Weeter             =  +3.30      184  |   +1.51  534 |   +1.80  312 |  +27.60  161 |  Oklahoma St.
 322  Olivia Jones              =  +3.30      408  |   +2.39  246 |   +0.91  787 |   +6.98  915 |  Harvard
 323  Sofia Ceppellotti         =  +3.29      409  |   +2.48  237 |   +0.82  867 |  +21.09  313 |  Texas St.
 324  Nene Ndiaye               =  +3.28      411  |   +2.72  190 |   +0.56 1079 |  +20.66  328 |  Oklahoma St.
 325  Jocelyn Faison            =  +3.27      213  |   +1.24  675 |   +2.03  240 |  +23.90  237 |  Iowa
 326  Katie Fiso                =  +3.26      528  |   +4.02   52 |   -0.77 2363 |  +12.18  620 |  Oregon
 327  Taliyah Parker            =  +3.25      243  |   +0.68 1018 |   +2.56  112 |  +22.67  270 |  Florida
 328  Nikki Kerstein            =  +3.24      194  |   +1.72  446 |   +1.53  406 |  +29.65  125 |  Wisconsin
 329  Brianna McDermott         =  +3.24      262  |   +1.77  427 |   +1.48  437 |   +4.44 1124 |  Holy Cross
 330  Kimora Fields             =  +3.24      230  |   +2.12  320 |   +1.11  646 |  +21.35  303 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Lara Somfai               =  +3.23      342  |   +1.81  417 |   +1.42  461 |  +28.43  146 |  TCU
 332  Jailyn Banks              =  +3.21      307  |   +1.15  719 |   +2.06  232 |  +19.26  362 |  Georgia
 333  Katie Vasecka             =  +3.19      335  |   +2.18  303 |   +1.01  710 |   +4.17 1141 |  South Dakota St.
 334  Addison Baxter            =  +3.19      349  |   +1.64  475 |   +1.54  400 |   +9.70  740 |  Miami (OH)
 335  Aneisha Scott             =  +3.18      450  |   +3.10  131 |   +0.08 1540 |  +14.41  533 |  Richmond
 336  Leah Macy                 =  +3.18      461  |   +1.85  404 |   +1.33  506 |  +16.93  452 |  Notre Dame
 337  Reniya Kelly              =  +3.18      368  |   +1.91  386 |   +1.27  542 |  +13.78  560 |  North Carolina
 338  Prasayus Notoa            =  +3.17      334  |   +1.80  418 |   +1.37  488 |  +19.28  361 |  BYU
 339  Ruby Whitehorn            =  +3.17      412  |   +1.68  457 |   +1.49  428 |  +21.45  301 |  Arizona St.
 340  Zennia Thomas             =  +3.17      291  |   +2.34  268 |   +0.83  859 |  +26.60  180 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Johnea Donahue            =  +3.17      393  |   +3.46   88 |   -0.30 1918 |   +8.14  825 |  Georgetown
 342  Aryss Macktoon            =  +3.17      182  |   +1.39  602 |   +1.78  318 |  +26.20  192 |  Mississippi St.
 343  Dakota Howard             =  +3.17      286  |   +0.88  868 |   +2.28  158 |  +21.32  304 |  Georgia
 344  Allison Heathcock         =  +3.16      373  |   +1.49  544 |   +1.67  363 |   +4.22 1137 |  Creighton
 345  Meeyah Green              =  +3.15      185  |   +2.17  305 |   +0.98  736 |  +26.08  198 |  Clemson
 346  Emma Troxell              =  +3.14      209  |   +2.07  334 |   +1.07  669 |  +20.63  330 |  Abilene Christian
 347  Reychel Douglas           =  +3.13      185  |   +1.06  757 |   +2.07  223 |  +22.81  266 |  Rice
 348  Arisa Ihara               =  +3.13      393  |   +2.74  184 |   +0.39 1223 |  +15.46  490 |  Richmond
 349  Chloe Sotell              =  +3.12      144  |   +1.84  409 |   +1.28  535 |  +37.15   44 |  Maryland
 350  Mekhia Chase              =  +3.12      354  |   +2.56  217 |   +0.56 1084 |  +17.29  441 |  Fresno St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Addy Brown                =  +3.11      295  |   +1.96  369 |   +1.15  616 |  +15.27  500 |  UCLA
 352  Jess Ross                 =  +3.11      291  |   +1.90  389 |   +1.21  578 |   +6.86  927 |  Massachusetts
 353  Caitlin Kramer            =  +3.10      402  |   +1.70  451 |   +1.40  469 |  +16.05  474 |  Colorado St.
 354  Kaleo Anderson            =  +3.09      270  |   +1.04  768 |   +2.05  235 |  +25.11  212 |  Virginia Tech
 355  Kassie Ingram             =  +3.09      340  |   +1.32  631 |   +1.77  324 |  +10.09  717 |  Marshall
 356  Marley Washenitz          =  +3.09      240  |   +2.74  185 |   +0.35 1252 |   +6.96  919 |  UNLV
 357  Payton Hull               =  +3.09      271  |   +1.63  480 |   +1.46  442 |  +17.86  415 |  Abilene Christian
 358  Olivia Hamlin             =  +3.08      417  |   +2.77  177 |   +0.31 1293 |  +18.09  410 |  BYU
 359  Erin Woodson              =  +3.08      215  |   +2.25  284 |   +0.83  856 |  +17.52  427 |  Abilene Christian
 360  Ehis Etute                =  +3.08      453  |   +3.33  104 |   -0.25 1881 |  +13.33  578 |  Oregon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Rainey Welson             =  +3.07      229  |   +1.23  679 |   +1.84  298 |  +20.10  343 |  Maryland
 362  Leah Harmon               =  +3.07      298  |   +2.29  276 |   +0.77  909 |  +27.53  165 |  Minnesota
 363  Nevaeh Thomas             =  +3.06      378  |   +2.14  315 |   +0.92  772 |  +14.81  512 |  Illinois St.
 364  Maysen Hill               =  +3.06      295  |   +2.00  360 |   +1.06  677 |  +28.11  148 |  Pittsburgh
 365  Mataya Gayle              =  +3.05      376  |   +2.79  175 |   +0.26 1343 |   +9.74  737 |  Penn
 366  Lourdes Da Silva Costa    =  +3.05      393  |   +1.25  669 |   +1.80  310 |  +10.85  676 |  George Mason
 367  Addison Deal              =  +3.05      337  |   +3.22  113 |   -0.17 1799 |  +21.26  307 |  Wisconsin
 368  Madalena Amaro            =  +3.04      360  |   +0.86  889 |   +2.19  183 |  +12.12  624 |  Monmouth
 369  Tori Schlagel             =  +3.04      329  |   +2.37  259 |   +0.68  983 |   +8.66  800 |  South Dakota
 370  Saniyah King              =  +3.04      330  |   +0.48 1172 |   +2.57  110 |   +7.81  855 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Bralyah Miller            =  +3.04      143  |   +2.17  308 |   +0.87  822 |  +14.19  544 |  North Texas
 372  Gabby White               =  +3.03      290  |   +2.26  279 |   +0.77  903 |  +18.58  396 |  North Carolina
 373  Lilyana Fontcha           =  +3.03      234  |   +0.33 1275 |   +2.69   98 |  +16.46  461 |  New Mexico St.
 374  Ellie Brueggemann         =  +3.02      231  |   +3.76   65 |   -0.74 2333 |  +21.32  305 |  Oklahoma St.
 375  Vernell Atamah            =  +3.02      212  |   +1.72  444 |   +1.30  528 |  +36.26   47 |  Vanderbilt
 376  Anya McKenzie             =  +3.02      219  |   +1.56  509 |   +1.45  443 |  +14.12  549 |  New Hampshire
 377  Kendall Puryear           =  +3.01      330  |   +1.42  580 |   +1.59  387 |  +13.47  573 |  South Fla.
 378  Jade Weathersby           =  +3.01      205  |   +1.54  523 |   +1.48  436 |  +13.33  579 |  Florida
 379  Kierra Morrow             =  +3.01      281  |   +0.63 1059 |   +2.38  134 |   +9.37  761 |  Elon
 380  Keira Lindemans           =  +3.01      163  |   +2.37  255 |   +0.64 1017 |  +12.28  616 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Emma Risch                =  +3.01      300  |   +1.89  395 |   +1.12  637 |  +16.15  471 |  Florida St.
 382  Jaecy Eggers              =  +3.00      351  |   +3.12  127 |   -0.12 1749 |   +9.82  733 |  Eastern Wash.
 383  Syvannah Dawson           =  +3.00      294  |   +2.06  342 |   +0.94  757 |  +20.61  331 |  St. John's (NY)
 384  Katie Collins             =  +3.00      380  |   +2.10  325 |   +0.90  798 |   +9.69  741 |  Penn
 385  Bonnie Deas               =  +2.98      219  |   +1.01  782 |   +1.97  259 |  +23.92  236 |  UCLA
 386  Shania James              =  +2.98      372  |   +0.97  800 |   +2.01  247 |  +10.72  687 |  SMU
 387  Tjasa Turnsek             =  +2.98      350  |   +1.22  688 |   +1.76  326 |  +14.92  510 |  Iowa St.
 388  Ines Noguero              =  +2.97      336  |   +1.79  422 |   +1.18  600 |   +5.56 1028 |  Georgia Tech
 389  Albina Syla               =  +2.97      268  |   +1.93  381 |   +1.04  691 |  +21.72  291 |  California
 390  Keziah Lofton             =  +2.96      113  |   +0.96  803 |   +1.99  253 |  +43.38   14 |  Oklahoma


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Grace McCallop            =  +2.96      199  |   +0.85  899 |   +2.11  213 |  +21.61  296 |  Arkansas
 392  Emma Broliron             =  +2.96      175  |   +1.31  639 |   +1.64  368 |  +27.96  154 |  Michigan St.
 393  Leah Philpotts            =  +2.96      262  |   +0.11 1453 |   +2.84   72 |  +10.09  716 |  Stony Brook
 394  Leia Edwards              =  +2.96      233  |   +2.10  323 |   +0.85  832 |   +5.63 1025 |  Lehigh
 395  Grace Oliver              =  +2.95      319  |   +2.10  326 |   +0.85  835 |   +7.04  902 |  Boston College
 396  Tatum Greene              =  +2.95      349  |   +0.91  844 |   +2.03  238 |  +16.31  465 |  Florida St.
 397  Elisa Mevius              =  +2.94      408  |   +2.51  226 |   +0.43 1180 |   +8.91  784 |  Green Bay
 398  Ahrray Young              =  +2.94      278  |   +1.01  788 |   +1.93  267 |   +9.24  766 |  UC Irvine
 399  Gigi Bower                =  +2.94      164  |   +1.49  543 |   +1.45  444 |  +11.31  657 |  Ohio
 400  Khady Leye                =  +2.94      382  |   +3.40   99 |   -0.46 2078 |  +10.90  669 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Jordin Blackmon           =  +2.93      306  |   +1.24  677 |   +1.69  352 |  +18.94  376 |  Rice
 402  Riley Makalusky           =  +2.92      215  |   +1.52  527 |   +1.40  465 |  +26.49  185 |  Tennessee
 403  Kaety L'Amoreaux          =  +2.92      468  |   +2.41  242 |   +0.51 1109 |  +13.09  591 |  Fairfield
 404  Kelsey Joens              =  +2.92      369  |   +1.50  536 |   +1.42  463 |   +3.02 1236 |  Villanova
 405  Emily Fisher              =  +2.92      185  |   +1.04  767 |   +1.88  289 |  +30.07  119 |  Nebraska
 406  Anete Adler               =  +2.91      107  |   +1.80  420 |   +1.12  643 |  +27.05  173 |  Colorado
 407  Achol Akot                =  +2.91      270  |   +1.57  499 |   +1.34  501 |  +14.70  518 |  North Carolina
 408  Alyssa Latham             =  +2.91      281  |   +1.84  407 |   +1.07  667 |  +24.07  232 |  Virginia Tech
 409  Maddy Skorupski           =  +2.91      433  |   +2.81  172 |   +0.09 1528 |   +8.49  809 |  Green Bay
 410  Júlia Garcia Roig         =  +2.90      341  |   +0.84  907 |   +2.06  231 |   +8.06  837 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  EJ Bender                 =  +2.90      193  |   +2.85  164 |   +0.05 1575 |   +8.33  814 |  Villanova
 412  Amayah Garcia             =  +2.89      247  |   +1.97  368 |   +0.92  771 |  +27.75  157 |  Washington
 413  Ayanna Franks             =  +2.88      359  |   +1.86  401 |   +1.02  700 |   +6.13  987 |  Massachusetts
 414  Macie Arzner              =  +2.88      231  |   +1.19  701 |   +1.70  351 |  +26.13  196 |  Pittsburgh
 415  Isi Etute                 =  +2.88      268  |   +1.86  403 |   +1.02  699 |  +28.10  149 |  Texas
 416  Lainey Spear              =  +2.88      284  |   +1.68  455 |   +1.20  587 |  +12.99  595 |  Portland
 417  Halli Poock               =  +2.88      450  |   +4.12   47 |   -1.24 2733 |  +13.35  575 |  Murray St.
 418  Mailien Rolf              =  +2.87      349  |   +1.26  665 |   +1.62  378 |  +10.41  704 |  SMU
 419  Vivian Iwuchukwu          =  +2.87      387  |   +2.65  198 |   +0.23 1380 |  +15.75  483 |  Florida
 420  Keanna Salave'a           =  +2.87      281  |   +1.18  703 |   +1.69  356 |  +16.86  453 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Mya Babbitt               =  +2.87      301  |   +2.17  304 |   +0.69  976 |  +17.34  437 |  Iowa St.
 422  Rhema Collins             =  +2.86      272  |   +1.74  432 |   +1.11  645 |  +13.31  582 |  Texas Tech
 423  Alicia Courthiau          =  +2.86      321  |   +2.39  247 |   +0.46 1151 |  +19.14  368 |  Wisconsin
 424  Shayla Smith              =  +2.85      390  |   +1.52  525 |   +1.32  508 |   +5.50 1034 |  Temple
 425  Grace Ezebilo             =  +2.84      416  |   +0.78  942 |   +2.06  228 |   +8.70  799 |  SMU
 426  Jana El Alfy              =  +2.84      163  |   +1.24  676 |   +1.60  382 |  +17.31  438 |  UConn
 427  Pania Davis               =  +2.84      131  |   +1.94  378 |   +0.90  796 |  +34.76   62 |  Southern California
 428  Taylee Chirrick           =  +2.84      309  |   +0.37 1249 |   +2.47  122 |   +6.88  925 |  Montana St.
 429  Ady Ketterhagen           =  +2.84      113  |   +0.78  946 |   +2.06  227 |  +19.23  363 |  Green Bay
 430  Blessing Adebanjo         =  +2.84      231  |   +0.25 1349 |   +2.59  107 |  +22.10  286 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Sa'Mya Wyatt              =  +2.83      362  |   +1.94  379 |   +0.89  808 |  +19.42  357 |  St. John's (NY)
 432  Jana Sallman              =  +2.83      242  |   +1.55  516 |   +1.28  536 |  +11.05  664 |  Grand Canyon
 433  Ksenija Scepanovic        =  +2.82      348  |   +0.70 1001 |   +2.12  208 |   +7.68  862 |  Seton Hall
 434  Aga Makurat               =  +2.81      408  |   +1.67  462 |   +1.14  626 |  +14.32  536 |  Florida St.
 435  Ashanti Fox               =  +2.81      400  |   +2.02  354 |   +0.79  888 |   +6.65  941 |  Elon
 436  Hope Hassmann             =  +2.80      349  |   +2.53  219 |   +0.27 1328 |  +14.68  519 |  Idaho
 437  Eva Hamlil                =  +2.79      224  |   +1.42  587 |   +1.37  487 |  +16.14  472 |  New Mexico St.
 438  Tateyoina Harris          =  +2.79      323  |   +1.39  597 |   +1.39  474 |   +3.04 1235 |  Coastal Carolina
 439  Nuria Jurjo               =  +2.79      294  |   +1.26  662 |   +1.53  407 |  +12.04  627 |  Miami (OH)
 440  Macie Phifer              =  +2.79      284  |   +1.06  759 |   +1.73  340 |  +19.18  366 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Mariah Clayton            =  +2.79      281  |   +1.64  476 |   +1.15  614 |  +14.47  528 |  Southern Miss.
 442  Kalysta Martin            =  +2.78      253  |   +1.33  627 |   +1.45  445 |   +7.20  887 |  North Texas
 443  Brooke Carlson            =  +2.77      211  |   +1.35  610 |   +1.42  462 |  +29.04  140 |  Washington
 444  Edie Clarke               =  +2.77      301  |   +0.51 1145 |   +2.26  164 |  +14.47  527 |  Clemson
 445  Ashley Knox               =  +2.76      144  |   +2.62  204 |   +0.14 1470 |  +18.66  390 |  Auburn
 446  Lulu Twidale              =  +2.76      429  |   +2.32  272 |   +0.44 1176 |  +16.25  467 |  California
 447  Addison Bjorn             =  +2.76      226  |   +2.80  173 |   -0.05 1669 |  +30.94  105 |  Texas
 448  GiGi Battle               =  +2.76      197  |   +2.18  302 |   +0.58 1061 |  +26.40  186 |  Indiana
 449  Danyella Mporokoso        =  +2.75      332  |   +3.24  110 |   -0.49 2103 |  +15.29  499 |  Illinois St.
 450  Molly Lavin               =  +2.75      262  |   +1.33  628 |   +1.43  457 |  +10.18  711 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Raina Tomasicka           =  +2.75      323  |   +0.52 1137 |   +2.23  173 |  +13.78  559 |  New Mexico St.
 452  Bree Robinson             =  +2.74      458  |   +0.87  875 |   +1.87  292 |  +12.41  611 |  James Madison
 453  Louann Battiston          =  +2.74      441  |   +0.03 1529 |   +2.70   93 |  +14.92  508 |  Rice
 454  Deniya Prawl              =  +2.74      164  |   +0.38 1239 |   +2.35  140 |  +29.85  123 |  Louisville
 455  Erica Gribble             =  +2.73      101  |   +1.90  391 |   +0.83  851 |  +29.29  135 |  Virginia
 456  Macie Mays                =  +2.72      325  |   +1.14  723 |   +1.58  389 |  +10.88  670 |  Missouri St.
 457  Mady Cartwright           =  +2.72      360  |   +1.61  492 |   +1.12  644 |  +17.81  416 |  Tulsa
 458  Makayla Presser-Palmer    =  +2.72      323  |   +0.94  824 |   +1.78  319 |   +9.89  727 |  Arizona
 459  Libby Hutton              =  +2.71      369  |   +2.88  157 |   -0.16 1790 |   +8.14  824 |  Boise St.
 460  Sydney Benally            =  +2.71      370  |   +1.72  440 |   +0.99  728 |  +18.80  385 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Mia Moore                 =  +2.71      393  |   +1.34  619 |   +1.36  490 |  +15.53  488 |  Clemson
 462  Clare Coyle               =  +2.70      407  |   +1.02  779 |   +1.69  357 |  +10.70  688 |  Furman
 463  Kylie Torrence            =  +2.70      323  |   +0.54 1119 |   +2.16  199 |  +27.79  155 |  Alabama
 464  Mary-Anna Asare           =  +2.69      452  |   +2.35  264 |   +0.34 1261 |   +7.45  873 |  Virginia
 465  Jacey Boesel              =  +2.68      255  |   +1.56  506 |   +1.12  638 |  +16.14  473 |  Idaho
 466  Zoe Borter                =  +2.68      309  |   +0.91  840 |   +1.76  325 |  +10.29  707 |  UC Santa Barbara
 467  Marie Outlay              =  +2.67      353  |   +0.49 1162 |   +2.18  184 |   +1.59 1356 |  Detroit Mercy
 468  Ruby Perkins              =  +2.66      391  |   +0.54 1118 |   +2.12  207 |  +16.75  456 |  California
 469  Aaliyah Roberson          =  +2.66      373  |   +3.01  139 |   -0.35 1956 |  +26.29  188 |  Alabama
 470  Breanna Williams          =  +2.66      227  |   +2.75  182 |   -0.09 1719 |  +14.26  541 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Ally Sweeney              =  +2.65      481  |   +2.51  228 |   +0.14 1473 |  +13.21  587 |  Richmond
 472  Maya Foz                  =  +2.65      298  |   +1.62  486 |   +1.03  693 |   +8.85  789 |  Grand Canyon
 473  Maddyn Greenway           =  +2.64      193  |   +1.34  622 |   +1.30  525 |  +34.70   64 |  Kentucky
 474  Tiara Thompson            =  +2.63      222  |   +0.30 1307 |   +2.33  146 |  +17.29  440 |  UNCW
 475  Lily Zeinstra             =  +2.62      466  |   +1.54  521 |   +1.09  658 |   +0.01 1510 |  FGCU
 476  Bergan Kinnebrew          =  +2.62      274  |   +1.34  623 |   +1.28  534 |   +2.67 1267 |  UNLV
 477  Sophie Swanson            =  +2.62      395  |   +2.04  346 |   +0.58 1063 |   +9.38  760 |  Dayton
 478  Callin Hake               =  +2.58      326  |   +1.71  447 |   +0.87  823 |  +18.62  394 |  Oklahoma St.
 479  Paige Kohler              =  +2.58      272  |   +0.61 1068 |   +1.97  260 |  +14.15  547 |  Fairfield
 480  Taylor Barnes             =  +2.58      416  |   +1.56  507 |   +1.01  709 |  +16.15  470 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Zawadi Ogot               =  +2.58      265  |   +1.14  721 |   +1.44  451 |  +18.06  412 |  Fresno St.
 482  Nylah Wilson              =  +2.57      222  |   +1.29  647 |   +1.28  538 |  +18.17  409 |  West Virginia
 483  Sara Caetano              =  +2.57      302  |   +1.74  434 |   +0.83  855 |   +5.12 1069 |  Bowling Green
 484  Queen Ikhiuwu             =  +2.57      223  |   +0.75  963 |   +1.82  304 |  +20.31  338 |  Rhode Island
 485  Vittoria Blasigh          =  +2.56      519  |   +2.16  313 |   +0.40 1205 |  +10.14  715 |  UCF
 486  Mafalda Monteiro          =  +2.56      255  |   +0.74  973 |   +1.82  302 |   +7.45  872 |  Bowling Green
 487  Ines Goryanova            =  +2.56      173  |   +2.03  352 |   +0.53 1099 |  +34.56   68 |  Baylor
 488  Maggie Mendelson          =  +2.55      307  |   +0.62 1060 |   +1.93  268 |   +9.08  775 |  Pepperdine
 489  Tayla Thomas              =  +2.55      237  |   +2.20  295 |   +0.35 1256 |  +26.51  183 |  Minnesota
 490  Nyla Brooks               =  +2.54      449  |   +2.24  286 |   +0.30 1303 |  +13.09  590 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Daniah Trammell           =  +2.53      236  |   +0.86  892 |   +1.68  360 |  +16.19  469 |  Arkansas
 492  Journey Houston           =  +2.53      244  |   +2.18  301 |   +0.36 1249 |  +20.34  337 |  Iowa
 493  Caya Smith                =  +2.53      332  |   +1.61  491 |   +0.92  767 |  +25.98  200 |  Oklahoma
 494  Heather Baymon            =  +2.53      351  |   +2.13  317 |   +0.40 1213 |   +1.48 1369 |  Northern Colo.
 495  Jacy Weisbrod             =  +2.52      179  |   +1.99  363 |   +0.53 1102 |  +24.88  216 |  Butler
 496  Meghan Schultz            =  +2.51      232  |   +0.59 1086 |   +1.92  275 |  +12.30  615 |  Green Bay
 497  Asha Sra                  =  +2.51      217  |   -0.11 1662 |   +2.62  103 |  +22.67  271 |  Tulane
 498  Kierra Merchant           =  +2.51      244  |   +0.66 1035 |   +1.85  296 |   +2.39 1295 |  UTSA
 499  Mary Ashley Stevenson     =  +2.50      354  |   +1.01  785 |   +1.49  427 |   +7.24  884 |  Columbia
 500  Izzy Sullivan             =  +2.50      189  |   +1.46  560 |   +1.04  688 |   +2.92 1244 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Kendall Bennett           =  +2.50      435  |   +1.79  424 |   +0.71  963 |   +1.04 1409 |  Binghamton
 502  Dionna Gray               =  +2.49      223  |   -0.41 1954 |   +2.90   64 |  +14.44  530 |  Arizona
 503  Divine Bourrage           =  +2.48      171  |   +1.50  538 |   +0.98  735 |  +38.05   39 |  Illinois
 504  Brittani Wells            =  +2.48      397  |   +1.47  555 |   +1.01  705 |  +17.08  448 |  Louisiana Tech
 505  Jasia Ross                =  +2.48      224  |   +0.43 1203 |   +2.05  234 |   +9.35  762 |  Austin Peay
 506  Alexia Bujold             =  +2.48      430  |   +1.54  517 |   +0.94  759 |   +2.03 1319 |  UAlbany
 507  Josephine Fontana         =  +2.47      336  |   +1.55  515 |   +0.92  766 |  +16.01  476 |  Richmond
 508  Jaya McClure              =  +2.47      107  |   +0.72  985 |   +1.75  329 |  +17.47  431 |  Miami (OH)
 509  Alicia Newell             =  +2.47      374  |   +1.45  565 |   +1.02  697 |   +6.55  949 |  George Washington
 510  Halle Vice                =  +2.47      145  |   +0.52 1135 |   +1.94  262 |  +17.18  444 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Skylar Forbes             =  +2.47      366  |   +2.36  261 |   +0.11 1508 |  +15.30  496 |  West Virginia
 512  Aurora Sørbye             =  +2.46      388  |   +2.92  153 |   -0.45 2073 |  +10.32  706 |  Wake Forest
 513  Crystal Henderson         =  +2.46      472  |   +1.20  696 |   +1.26  546 |  +18.76  386 |  Texas St.
 514  Aniah Smith               =  +2.46      220  |   +2.76  180 |   -0.30 1920 |   -0.37 1541 |  Jacksonville
 515  Saniyah Craig             =  +2.45      376  |   +1.87  400 |   +0.59 1052 |   +4.81 1099 |  Temple
 516  TaTianna Stovall          =  +2.45      279  |   +1.68  456 |   +0.77  915 |  +10.86  673 |  Chattanooga
 517  Tiffany Barbosa           =  +2.44      178  |   +2.26  280 |   +0.19 1426 |  +14.57  526 |  Portland
 518  Sitaya Fagan              =  +2.43      213  |   +1.64  473 |   +0.78  890 |  +26.28  190 |  Southern California
 519  Lily Carmody              =  +2.43      455  |   +1.77  426 |   +0.66 1002 |   +7.92  847 |  Northwestern
 520  Riley Weiss               =  +2.43      438  |   +2.51  229 |   -0.08 1710 |   +6.15  984 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Carter McCray             =  +2.43      144  |   +1.79  423 |   +0.64 1015 |  +30.09  118 |  Michigan St.
 522  Destiny Thomas            =  +2.42      187  |   +2.78  176 |   -0.36 1970 |  +20.53  334 |  Murray St.
 523  Jillian Huerter           =  +2.42      312  |   +2.31  274 |   +0.10 1516 |  +12.96  596 |  Fairfield
 524  Alexa Kinas               =  +2.41      419  |   +0.72  988 |   +1.70  350 |  +17.06  449 |  Tulsa
 525  Shailyn Pinkney           =  +2.41      134  |   +0.21 1370 |   +2.20  179 |  +14.08  550 |  Seton Hall
 526  Kylie Buckley             =  +2.41      237  |   +1.26  664 |   +1.16  610 |  +10.73  685 |  St. Bonaventure
 527  Kambree Taylor            =  +2.41      284  |   +0.91  842 |   +1.50  424 |  +18.26  406 |  BYU
 528  Lucía Martínez López      =  +2.40      203  |   +1.06  752 |   +1.33  505 |  +13.54  568 |  Miami (OH)
 529  Lauren Olsen              =  +2.39      356  |   +2.61  206 |   -0.22 1851 |   +8.18  822 |  California Baptist
 530  Jasmine Bascoe            =  +2.39      463  |   +1.89  393 |   +0.50 1117 |   +1.74 1342 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Knisha Godfrey            =  +2.39      234  |   +1.25  672 |   +1.14  625 |  +24.88  215 |  Ole Miss
 532  Mya Pauldo                =  +2.39      279  |   +0.20 1381 |   +2.19  181 |  +22.47  277 |  Rutgers
 533  Milena Lund               =  +2.39      223  |   +2.26  282 |   +0.13 1490 |   +8.62  803 |  UMass Lowell
 534  Jaeden Pratt              =  +2.38      275  |   +1.10  734 |   +1.28  537 |  +15.95  479 |  Illinois St.
 535  Nadia Moore               =  +2.38      395  |   +1.40  596 |   +0.99  729 |   +8.08  833 |  Duquesne
 536  Grace Kingery             =  +2.38      437  |   +0.98  798 |   +1.40  471 |   -2.14 1698 |  Ball St.
 537  Jaida Civil               =  +2.38      326  |   +1.35  615 |   +1.03  695 |  +20.67  327 |  Ole Miss
 538  Jordan Hunter             =  +2.37      324  |   +1.06  753 |   +1.31  518 |   +6.98  916 |  Memphis
 539  Alisha Peavy              =  +2.37      312  |   +1.31  640 |   +1.06  673 |  +17.43  433 |  Tulsa
 540  Candy Edokpaigbe          =  +2.37      424  |   +0.54 1122 |   +1.83  299 |   +8.13  826 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  S'Mya Nichols             =  +2.37      399  |   +1.44  571 |   +0.93  760 |   +8.33  813 |  Kansas
 542  Blanca Thomas             =  +2.37      208  |   +0.93  833 |   +1.45  446 |  +17.04  450 |  North Carolina
 543  Lauryn Madsen             =  +2.37      293  |   +1.08  744 |   +1.29  533 |   +7.04  901 |  UC Irvine
 544  Jianna Morris             =  +2.36      417  |   +2.73  186 |   -0.37 1983 |  +11.49  649 |  Arkansas
 545  Kaylah Turner             =  +2.36      402  |   +2.40  245 |   -0.04 1653 |   +3.89 1166 |  Temple
 546  Trynce Taylor             =  +2.36      256  |   +0.04 1524 |   +2.32  149 |  +16.28  466 |  James Madison
 547  Meadow Roland             =  +2.36      249  |   +1.12  728 |   +1.24  561 |   +2.54 1280 |  UNLV
 548  Maya Anderson             =  +2.34      138  |   +0.37 1258 |   +1.97  258 |  +27.41  168 |  Ole Miss
 549  McKenzie Mathurin         =  +2.33      442  |   +3.38  102 |   -1.04 2613 |  +11.60  642 |  Missouri
 550  Amor Harris               =  +2.33      206  |   +1.15  718 |   +1.17  603 |  +10.88  671 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Cassidy Geddes            =  +2.32      289  |   +0.04 1515 |   +2.28  159 |   +8.00  840 |  William & Mary
 552  Danielle Osho             =  +2.32      324  |   +1.20  694 |   +1.12  635 |   +9.81  735 |  Auburn
 553  Ashlinn James             =  +2.32      166  |   +1.43  574 |   +0.88  811 |  +26.29  189 |  Indiana
 554  Rachel Thatcher           =  +2.32      376  |   +1.60  495 |   +0.72  951 |   +8.82  793 |  Penn
 555  Saniya Burks              =  +2.31      419  |   +1.48  552 |   +0.83  852 |  +18.98  375 |  Texas St.
 556  Johanna Potter            =  +2.29      233  |   +0.07 1492 |   +2.23  172 |   +9.31  764 |  Stony Brook
 557  Jessica Peterson          =  +2.29      337  |   +0.46 1180 |   +1.84  297 |   +9.64  743 |  Auburn
 558  Tatum West                =  +2.29      316  |   +1.23  684 |   +1.07  670 |   +0.90 1420 |  Northern Colo.
 559  Clarence Djuela           =  +2.29      104  |   +0.67 1025 |   +1.62  376 |  +22.65  272 |  Georgetown
 560  Kate Novik                =  +2.29      316  |   +0.59 1084 |   +1.69  354 |  +14.43  532 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Riley Grohman             =  +2.28      228  |   +1.34  625 |   +0.94  756 |  +15.96  478 |  Abilene Christian
 562  Brooke Coffey             =  +2.28      133  |   +0.31 1301 |   +1.97  257 |  +37.90   40 |  Alabama
 563  LA Sneed                  =  +2.27      218  |   +2.02  353 |   +0.25 1348 |  +25.49  208 |  Oklahoma St.
 564  Marley Bell               =  +2.27      182  |   +1.76  429 |   +0.51 1111 |   +6.50  952 |  Bethune-Cookman
 565  Peyton Gerdes             =  +2.27      364  |   +1.09  739 |   +1.18  599 |   +9.51  751 |  High Point
 566  Julia Coleman             =  +2.26      377  |   +2.01  356 |   +0.24 1360 |  +11.72  638 |  UIC
 567  Mackenzie Pettinelli      =  +2.25      295  |   +1.26  659 |   +0.98  732 |   +9.22  767 |  St. Bonaventure
 568  Alexis Bordas             =  +2.25      121  |   +0.81  928 |   +1.44  450 |  +29.19  138 |  West Virginia
 569  Edessa Noyan              =  +2.24      152  |   +2.24  287 |   +0.01 1607 |  +31.35  100 |  Nebraska
 570  Thalia Shepard            =  +2.24      278  |   +0.19 1388 |   +2.06  233 |   +3.68 1187 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Tyreona Sibley            =  +2.24      229  |   +1.23  682 |   +1.01  712 |  +19.64  353 |  Georgia
 572  Ciara Byars               =  +2.24      102  |   +1.18  702 |   +1.06  679 |  +40.80   26 |  Michigan
 573  Blair Baugus              =  +2.24      483  |   +0.60 1079 |   +1.64  371 |   +3.45 1206 |  Middle Tenn.
 574  Delaney Gibb              =  +2.23      325  |   +1.83  410 |   +0.40 1211 |  +17.13  446 |  BYU
 575  Anna Shreeve              =  +2.23      257  |   -0.55 2081 |   +2.78   82 |   +7.24  885 |  Utah Valley
 576  Jayda Brown               =  +2.23      283  |   +0.14 1421 |   +2.09  215 |  +20.99  317 |  Tulane
 577  Ella Johnson              =  +2.23      208  |   -0.87 2345 |   +3.10   48 |   +7.67  863 |  Montana St.
 578  Julianna LaMendola        =  +2.22      322  |   +1.70  452 |   +0.53 1101 |   +8.91  785 |  Miami (OH)
 579  Samantha Voll             =  +2.22      277  |   +1.32  635 |   +0.91  791 |   +3.16 1229 |  St. Thomas (MN)
 580  Anna Liepina              =  +2.22      173  |   +1.16  713 |   +1.06  674 |  +25.40  209 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Sintija Aukštikalnytė     =  +2.22      225  |   +2.19  296 |   +0.03 1592 |  +14.78  513 |  Virginia
 582  Sa'Myah Smith             =  +2.22      292  |   +1.62  485 |   +0.60 1048 |  +22.80  267 |  Oklahoma
 583  JBionna Robinson          =  +2.22      120  |   +0.03 1534 |   +2.19  182 |  +17.49  430 |  Georgetown
 584  Kennedy Austin            =  +2.22      270  |   +1.45  566 |   +0.76  920 |   +9.69  742 |  UMBC
 585  Marisa Frost              =  +2.21      355  |   +2.50  231 |   -0.29 1913 |   +1.87 1330 |  North Dakota St.
 586  Eva Ruse                  =  +2.21      391  |   +2.03  350 |   +0.18 1432 |   +6.13  986 |  San Diego
 587  Camryn Runner             =  +2.21      390  |   +1.82  412 |   +0.39 1217 |  +14.32  537 |  Colorado St.
 588  Logyn Greer               =  +2.21      321  |   +1.15  720 |   +1.06  676 |  +12.83  598 |  Colorado
 589  Brooke Bender             =  +2.20      119  |   +0.78  945 |   +1.42  460 |  +13.81  558 |  Villanova
 590  Maya Hernandez            =  +2.20      356  |   +1.45  567 |   +0.75  926 |   +8.58  805 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Destiny Agubata           =  +2.19      456  |   +1.87  399 |   +0.32 1284 |   +6.05  992 |  Georgetown
 592  Ebele Mbagwu              =  +2.19      105  |   +1.09  742 |   +1.11  650 |  +11.78  636 |  Montana St.
 593  Cristina Parrella         =  +2.19      140  |   +0.57 1099 |   +1.62  379 |  +13.65  563 |  Princeton
 594  Charnelle Hoof            =  +2.19      283  |   +0.03 1537 |   +2.16  196 |   +2.84 1253 |  Nicholls
 595  Divine Dibula             =  +2.19      252  |   +1.49  545 |   +0.70  967 |   +9.72  738 |  Monmouth
 596  Brooke Walker             =  +2.19      156  |   +1.39  601 |   +0.80  878 |  +20.11  342 |  Colorado
 597  Latazia Williamson        =  +2.17      291  |   +1.20  695 |   +0.97  739 |   +7.79  856 |  South Dakota
 598  Ja'Quoia Jones-Brown      =  +2.17      292  |   +1.88  398 |   +0.30 1309 |  +15.41  494 |  James Madison
 599  Emily McDonald            =  +2.17      206  |   +1.77  428 |   +0.41 1204 |  +31.73   95 |  Kentucky
 600  Amandine Amorich          =  +2.17      201  |   +0.14 1427 |   +2.03  239 |   +3.65 1190 |  Loyola Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Gabby Spink               =  +2.16      270  |   +0.61 1067 |   +1.55  397 |   +6.21  979 |  Saint Louis
 602  Emily McElmurry           =  +2.16      315  |   +1.66  467 |   +0.49 1125 |   +9.41  757 |  Eastern Wash.
 603  MacKenzie Givens          =  +2.16      343  |   +1.54  522 |   +0.62 1035 |   +6.30  969 |  Marquette
 604  Brooklynn Renn            =  +2.15      264  |   +1.25  668 |   +0.90  797 |  +10.64  692 |  Kansas
 605  Kayla Cooper              =  +2.15      447  |   +1.99  365 |   +0.16 1455 |   +8.07  834 |  Southern Ill.
 606  Ines Garcia Monje         =  +2.14      230  |   +0.71  998 |   +1.43  452 |   +8.49  810 |  Davidson
 607  Trystan James             =  +2.14      286  |   +2.57  214 |   -0.43 2049 |   +2.35 1297 |  UNLV
 608  Mallory Heyer             =  +2.14      357  |   +2.16  314 |   -0.02 1638 |  +13.32  581 |  Oregon
 609  Kyra Bruyndoncx           =  +2.14      374  |   +1.40  595 |   +0.74  933 |   +3.72 1183 |  Davidson
 610  Olivia Anderson           =  +2.14      179  |   +0.59 1088 |   +1.54  401 |  +13.34  576 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Brooke Zartman            =  +2.13      173  |   -0.02 1581 |   +2.15  201 |  +17.50  429 |  Miami (OH)
 612  Lilli Onnela              =  +2.13      330  |   +0.79  940 |   +1.34  503 |   +2.06 1317 |  Davidson
 613  McKenna Murphy            =  +2.12      351  |   +1.42  586 |   +0.71  964 |  +15.07  505 |  Colorado St.
 614  Aina Cargol               =  +2.12      441  |   +0.78  943 |   +1.34  504 |   +8.01  838 |  San Francisco
 615  Aaliyah Blanchard         =  +2.11      425  |   +0.86  891 |   +1.26  555 |   +3.01 1237 |  Middle Tenn.
 616  Tahys Da Silva            =  +2.11      300  |   +0.68 1020 |   +1.42  458 |  +13.05  593 |  Texas Tech
 617  Alancia Ramsey            =  +2.11      290  |   +1.48  550 |   +0.63 1025 |  +22.18  281 |  Pittsburgh
 618  Mariam Traore             =  +2.10      167  |   +2.18  299 |   -0.08 1708 |  +21.84  289 |  BYU
 619  Olivia Johnston           =  +2.10      246  |   +0.16 1413 |   +1.94  263 |   +3.93 1163 |  Lehigh
 620  Aniah Alexis              =  +2.10      417  |   +0.18 1395 |   +1.92  277 |  +14.46  529 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Heidi Williams            =  +2.09      347  |   +1.06  760 |   +1.04  690 |   +7.73  860 |  UMBC
 622  Kendall Alexander         =  +2.08      158  |   -0.59 2112 |   +2.67  100 |   -3.04 1775 |  N.C. Central
 623  Olivia Jones              =  +2.08      363  |   +1.25  673 |   +0.84  848 |  +26.64  179 |  Vanderbilt
 624  Nastja Claessens          =  +2.08      479  |   +0.17 1403 |   +1.91  282 |  +13.96  554 |  Kansas St.
 625  Baylee Lowder             =  +2.06      179  |   +1.29  650 |   +0.77  911 |   +4.22 1138 |  Coastal Carolina
 626  Alana Reddy               =  +2.06      245  |   +0.16 1409 |   +1.90  285 |   +2.35 1298 |  Lehigh
 627  Key Roseby                =  +2.06      424  |   +2.09  328 |   -0.04 1651 |  +10.84  679 |  UCF
 628  Sophie Glancey            =  +2.06      369  |   +2.32  273 |   -0.26 1887 |   +2.60 1275 |  Santa Clara
 629  Hannah Linthacum          =  +2.06      277  |   +1.48  548 |   +0.58 1067 |  +10.91  667 |  Missouri St.
 630  Laura Vilcinskas          =  +2.06      142  |   +1.70  453 |   +0.36 1248 |  +32.66   83 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Chrysta Narcisse          =  +2.06      353  |   -0.03 1585 |   +2.08  216 |  +10.49  696 |  Southern Miss.
 632  Katie Reed                =  +2.05      197  |   +1.72  445 |   +0.34 1265 |  +19.63  354 |  Murray St.
 633  McKynnlie Dalan           =  +2.05      194  |   +1.32  634 |   +0.73  943 |   +9.07  777 |  Gonzaga
 634  Martina Anyango           =  +2.05      250  |   +1.34  618 |   +0.71  965 |  +13.76  561 |  Texas Tech
 635  BO.FROST                  =  +2.05      107  |   +0.87  885 |   +1.18  596 |  +20.66  329 |  Georgetown
 636  Koko Akridge              =  +2.05      358  |   -0.03 1588 |   +2.08  219 |   +7.60  866 |  Sacramento St.
 637  Caitlin Staley            =  +2.05      137  |   +1.21  691 |   +0.84  846 |  +34.09   71 |  Alabama
 638  Taylor Henderson          =  +2.05      431  |   +1.94  376 |   +0.10 1513 |   +7.25  883 |  Purdue
 639  Haven Ford                =  +2.05      406  |   +2.97  144 |   -0.92 2517 |  +12.57  608 |  Murray St.
 640  Lauren Whittaker          =  +2.05      352  |   +0.94  823 |   +1.10  651 |   +3.99 1155 |  Gonzaga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Dee Alexander             =  +2.04      263  |   +1.95  375 |   +0.09 1524 |   +8.94  783 |  Cincinnati
 642  Mya Moore                 =  +2.04      390  |   +0.92  834 |   +1.12  642 |   +2.33 1299 |  Creighton
 643  Sarah Owona               =  +2.03      346  |   +0.89  860 |   +1.14  622 |   +9.41  758 |  Chattanooga
 644  Amiya Joyner              =  +2.03      192  |   +1.70  450 |   +0.33 1279 |  +28.63  144 |  Louisville
 645  Alyse Aby                 =  +2.02      236  |   +0.01 1546 |   +2.01  246 |  +10.21  710 |  Eastern Wash.
 646  Leah Brooks               =  +2.02      201  |   +0.82  919 |   +1.20  584 |  +30.57  109 |  Alabama
 647  Ja'Kahla Craft            =  +2.02      404  |   +1.01  786 |   +1.01  714 |   +4.53 1116 |  Seton Hall
 648  Ella Uriarte              =  +2.01      340  |   +0.93  830 |   +1.08  662 |  +13.48  571 |  Idaho
 649  Amy Terrian               =  +2.01      245  |   +0.34 1269 |   +1.66  364 |  +23.02  262 |  Michigan St.
 650  Sarah Taub                =  +2.01      156  |   -0.29 1844 |   +2.29  155 |   +2.60 1274 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Amber Tretter             =  +2.00      290  |   +1.06  755 |   +0.94  758 |   +9.85  731 |  Miami (OH)
 652  Maggie Warpus             =  +2.00      238  |   +0.80  930 |   +1.19  591 |   +8.19  821 |  Oregon St.
 653  Natasa Tausova            =  +1.99      258  |   +2.07  336 |   -0.08 1703 |  +10.02  720 |  San Francisco
 654  Kendall Carruthers        =  +1.99      273  |   +0.95  817 |   +1.04  689 |   +5.66 1020 |  Toledo
 655  Hailey Adams              =  +1.99      417  |   -0.25 1797 |   +2.24  170 |  +13.64  565 |  Rice
 656  Alexis Black              =  +1.98      109  |   +0.56 1114 |   +1.43  456 |  +20.23  340 |  Fordham
 657  JaNyla Bush               =  +1.98      294  |   +0.26 1336 |   +1.72  345 |   +8.34  812 |  Missouri St.
 658  Nyadieng Yiech            =  +1.97      372  |   +1.62  483 |   +0.35 1254 |   +6.18  982 |  Grand Canyon
 659  Lilly Williams            =  +1.97      122  |   +1.00  789 |   +0.96  748 |  +29.65  126 |  Michigan St.
 660  Ivana Krajina             =  +1.96      105  |   +0.33 1281 |   +1.63  373 |  +21.06  316 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Gina Davorija             =  +1.96      413  |   +3.43   95 |   -1.47 2845 |   +6.56  947 |  DePaul
 662  Tutu Clayton              =  +1.96      402  |   +1.18  704 |   +0.78  893 |  +10.44  702 |  UIC
 663  Alyssa Sand               =  +1.96      302  |   +0.76  958 |   +1.20  582 |   +2.43 1290 |  St. Thomas (MN)
 664  Laniah Wills              =  +1.95      210  |   +2.22  291 |   -0.27 1898 |  +21.61  297 |  Butler
 665  Gabby Grantham-Medley     =  +1.95      338  |   +1.91  385 |   +0.04 1579 |   +6.13  985 |  Duquesne
 666  Imani Lester              =  +1.95      211  |   +0.30 1304 |   +1.65  367 |  +21.77  290 |  Rutgers
 667  LaNae' Corbett            =  +1.94      269  |   -0.55 2085 |   +2.50  118 |   +8.09  831 |  Elon
 668  Stella Szabo              =  +1.94      295  |   +2.12  319 |   -0.18 1818 |   +1.55 1362 |  Pacific
 669  Quanirah Montague         =  +1.94      237  |   +0.55 1117 |   +1.39  477 |   +9.09  774 |  Auburn
 670  McKayla Hosley            =  +1.94      209  |   +1.41  589 |   +0.52 1104 |   +1.73 1345 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Avery Wagner              =  +1.93      357  |   +0.41 1216 |   +1.52  411 |   +3.49 1202 |  Purdue Fort Wayne
 672  Averie Lower              =  +1.93      190  |   +1.57  502 |   +0.36 1241 |  +23.43  252 |  Arizona St.
 673  Maya Braxton-Young        =  +1.93      331  |   +0.88  869 |   +1.05  685 |   +7.91  849 |  New Hampshire
 674  Natassja Kolff            =  +1.93      100  |   +0.30 1311 |   +1.63  372 |  +32.65   84 |  Rutgers
 675  Natalia Martinez          =  +1.93      450  |   +0.87  876 |   +1.06  678 |   +5.91 1002 |  San Diego St.
 676  Allie Turner              =  +1.93      418  |   +0.70 1007 |   +1.23  565 |   +3.48 1204 |  Gonzaga
 677  Shelley Duchemin          =  +1.92      211  |   +0.12 1446 |   +1.80  313 |   +3.21 1227 |  Seattle U
 678  Rebecca Donnelly          =  +1.92      342  |   +1.91  383 |   +0.01 1608 |   +2.13 1310 |  UC Davis
 679  Opal Bird                 =  +1.92      385  |   +0.85  900 |   +1.07  664 |   +7.16  891 |  Wake Forest
 680  Erin Martin               =  +1.92      112  |   -0.10 1645 |   +2.02  244 |   -6.76 2088 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Chloe Spreen              =  +1.92      161  |   +0.66 1043 |   +1.26  548 |  +13.02  594 |  Illinois St.
 682  Zoe Brooks                =  +1.92      337  |   +1.16  716 |   +0.76  921 |   +9.18  770 |  NC State
 683  Natalya Hodge             =  +1.92      295  |   +0.43 1205 |   +1.49  430 |  +13.88  556 |  Missouri
 684  Kinley Asp                =  +1.92      420  |   +1.51  531 |   +0.40 1206 |   +3.84 1172 |  Marquette
 685  La'Nya Foster             =  +1.91      347  |   +2.41  243 |   -0.49 2108 |   +7.03  907 |  Georgia Tech
 686  Tyi Skinner               =  +1.91      304  |   +0.90  851 |   +1.01  708 |  +14.82  511 |  Syracuse
 687  Alyssa Jackson            =  +1.91      254  |   +1.17  706 |   +0.74  936 |   +9.47  752 |  San Diego St.
 688  Kyndal Walker             =  +1.90      218  |   +0.75  967 |   +1.16  611 |   +0.14 1499 |  Georgia Tech
 689  Caitlyn Kramer            =  +1.90      299  |   +1.03  774 |   +0.87  824 |   +2.65 1271 |  Brown
 690  Abigail Wright            =  +1.90      373  |   +0.90  858 |   +1.00  720 |   +4.65 1108 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Taylor Wilson             =  +1.89      291  |   +0.57 1098 |   +1.32  510 |   +4.90 1091 |  Army West Point
 692  Aubrey Shaw               =  +1.89      186  |   +0.13 1444 |   +1.77  323 |   +8.87  788 |  Harvard
 693  Yohana Fami               =  +1.89      207  |   -0.49 2021 |   +2.38  135 |  +20.68  326 |  St. John's (NY)
 694  Dyani Ananiev             =  +1.89      316  |   +1.73  439 |   +0.16 1451 |   +7.92  846 |  Portland
 695  Bella Flemings            =  +1.89      274  |   +0.35 1264 |   +1.53  404 |   +7.16  890 |  Duke
 696  Miriley Simon             =  +1.88      275  |   +1.16  715 |   +0.73  947 |   +3.25 1224 |  North Dakota St.
 697  Ella Weaver               =  +1.88      337  |   +0.37 1253 |   +1.51  420 |   +5.68 1018 |  Toledo
 698  Michaela Fairwell         =  +1.88      154  |   +1.90  390 |   -0.02 1639 |  +12.78  599 |  UC San Diego
 699  Natalie Wetzel            =  +1.87      230  |   +1.88  396 |   -0.01 1633 |  +23.19  256 |  Miami (FL)
 700  Dally Moreno              =  +1.86      170  |   +1.04  770 |   +0.82  864 |   +5.47 1038 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Gift Ezekiel              =  +1.86      137  |   +1.27  658 |   +0.59 1049 |  +23.08  260 |  Iowa St.
 702  Ashley Redd               =  +1.86      234  |   -0.34 1892 |   +2.20  180 |   +3.12 1232 |  Binghamton
 703  Lauren Jacobs             =  +1.86      198  |   +0.93  829 |   +0.92  768 |  +22.83  265 |  Ole Miss
 704  Amaya Stewart             =  +1.85      293  |   +1.66  469 |   +0.19 1423 |  +14.67  520 |  Rhode Island
 705  Hannah Wickstrom          =  +1.85      483  |   +1.89  394 |   -0.04 1661 |   +7.05  900 |  Purdue
 706  Izzie Harms               =  +1.85      173  |   +0.12 1447 |   +1.73  343 |  +13.52  570 |  Boise St.
 707  Lara Alonso               =  +1.85      260  |   +0.06 1499 |   +1.79  315 |   +6.74  934 |  Oregon St.
 708  Tabitha Betson            =  +1.85      194  |   +0.88  873 |   +0.97  743 |  +27.71  158 |  Michigan St.
 709  Lea Bartelme              =  +1.84      270  |   +0.75  969 |   +1.10  656 |  +15.60  486 |  Maryland
 710  Amber Bullard             =  +1.84      269  |   +0.72  986 |   +1.12  633 |   +8.82  792 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Ana Pinheiro              =  +1.84      290  |   +0.66 1032 |   +1.18  598 |  +14.70  517 |  Idaho
 712  Florence Dallow           =  +1.84      251  |   +1.42  581 |   +0.41 1193 |  +11.30  658 |  Portland
 713  Lilly Taulelei            =  +1.84      228  |   +0.88  872 |   +0.96  752 |  +17.31  439 |  Rice
 714  Whitley Rogers            =  +1.83      311  |   +1.98  366 |   -0.14 1769 |  +10.40  705 |  Arkansas
 715  Zania Socka-Nguemen       =  +1.83      290  |   +0.81  925 |   +1.02  703 |  +19.86  347 |  Indiana
 716  Kate Hollifield           =  +1.83      296  |   +1.30  643 |   +0.52 1106 |  +10.18  712 |  Western Caro.
 717  Jalynn Bristow            =  +1.82      398  |   +0.44 1194 |   +1.38  479 |  +10.62  693 |  Texas Tech
 718  Sophia Gregory            =  +1.82      276  |   -0.17 1719 |   +1.99  256 |   -0.65 1566 |  Liberty
 719  Esmeralda Enriquez        =  +1.82      414  |   +1.29  649 |   +0.53 1100 |  +10.42  703 |  Houston
 720  Chelby Jordan             =  +1.81      393  |   +1.35  613 |   +0.46 1154 |   -5.67 2012 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Raegan McCowan            =  +1.81      440  |   +2.66  196 |   -0.85 2443 |   +8.55  808 |  Houston
 722  Erica Moon                =  +1.81      339  |   +0.58 1094 |   +1.23  568 |   +4.75 1103 |  Georgia Tech
 723  Neleigh Gessert           =  +1.81      294  |   +1.27  655 |   +0.53 1097 |   +2.90 1245 |  Creighton
 724  Sharni Reisinger          =  +1.80      346  |   +0.40 1222 |   +1.40  470 |   +5.47 1037 |  Davidson
 725  Dionne Madjo              =  +1.80      261  |   +1.22  686 |   +0.57 1069 |   +9.89  728 |  San Diego St.
 726  Alyssa Berry              =  +1.80      215  |   +1.46  558 |   +0.34 1267 |   +5.96  999 |  Purdue Fort Wayne
 727  Keiara Curtis             =  +1.80      224  |   +1.66  466 |   +0.13 1485 |   +1.71 1346 |  New Mexico
 728  Grace Ndubueze            =  +1.79      128  |   +0.06 1496 |   +1.73  341 |  +23.11  258 |  Mississippi St.
 729  Lana McCarthy             =  +1.79      246  |   +1.28  654 |   +0.51 1108 |  +15.45  491 |  Fairfield
 730  Sarah Rambus              =  +1.79      321  |   +1.01  787 |   +0.78  902 |  +14.21  543 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Lydia Ledford             =  +1.79      264  |   +0.42 1213 |   +1.37  489 |  +10.03  719 |  Chattanooga
 732  Elli Guiney               =  +1.78      401  |   +0.23 1354 |   +1.55  398 |   +5.46 1040 |  Pepperdine
 733  Laylah Reese              =  +1.78      289  |   +0.02 1544 |   +1.76  327 |   -0.04 1514 |  Central Ark.
 734  Niamya Holloway           =  +1.77      310  |   +0.04 1520 |   +1.73  337 |   +2.61 1273 |  Creighton
 735  Addison Carr              =  +1.77      161  |   +0.38 1241 |   +1.39  475 |  +22.88  264 |  Texas St.
 736  Grace Slaughter           =  +1.77      482  |   +2.53  222 |   -0.76 2351 |   +9.92  726 |  Missouri
 737  Caitlyn Martin            =  +1.77      201  |   -0.15 1701 |   +1.91  280 |  +13.59  567 |  Fordham
 738  Shannon Blacher           =  +1.77      304  |   +0.19 1386 |   +1.58  392 |   -2.52 1728 |  Southern Ind.
 739  Kayla King                =  +1.76      180  |   +0.83  913 |   +0.93  762 |  +14.62  521 |  Houston
 740  Grace Galbavy             =  +1.76      273  |   -0.83 2316 |   +2.59  108 |   +9.52  750 |  Wake Forest


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Fiona Madigan             =  +1.76      120  |   +0.56 1113 |   +1.20  585 |   +3.34 1215 |  NIU
 742  Skylar Jones              =  +1.75      252  |   +1.99  364 |   -0.24 1869 |  +21.13  312 |  Baylor
 743  Aimee Michel              =  +1.75      392  |   +1.39  600 |   +0.36 1243 |   +9.89  729 |  New Mexico St.
 744  Kathy Kersaint            =  +1.75      334  |   +0.49 1165 |   +1.26  547 |   +8.74  797 |  Monmouth
 745  Dani Carnegie             =  +1.75      340  |   +1.28  653 |   +0.47 1144 |  +19.34  359 |  Iowa
 746  Adrianna Gonzalez         =  +1.75      392  |   +1.54  520 |   +0.21 1392 |   +4.46 1123 |  Iona
 747  Alyssa Ervin              =  +1.73      403  |   +1.29  648 |   +0.44 1172 |   +9.40  759 |  Furman
 748  Mimi Thiero               =  +1.73      107  |   +0.62 1061 |   +1.11  648 |  +30.66  107 |  Maryland
 749  Elyn Bowers               =  +1.73      364  |   +1.90  387 |   -0.18 1815 |   +8.00  839 |  Eastern Wash.
 750  Rhian Stokes              =  +1.72      163  |   -0.44 1983 |   +2.17  191 |   +3.66 1188 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Lilah Moore               =  +1.72      227  |   +0.05 1511 |   +1.68  361 |   +1.62 1354 |  Northern Colo.
 752  Gina Nikola Pirjak        =  +1.72      297  |   +0.14 1426 |   +1.58  393 |  +17.41  434 |  Tulsa
 753  Serenity Lancaster        =  +1.71      112  |   +1.46  556 |   +0.25 1355 |  +22.15  282 |  St. John's (NY)
 754  Teryn Gardner             =  +1.71      344  |   +2.59  209 |   -0.88 2482 |   +3.64 1192 |  Gonzaga
 755  Kendall Hendrix           =  +1.70      277  |   +0.32 1290 |   +1.38  478 |   -1.89 1676 |  Loyola Chicago
 756  Kylee Fox                 =  +1.70      341  |   +2.23  290 |   -0.52 2133 |   +2.82 1256 |  Santa Clara
 757  Vanessa McManus           =  +1.70      190  |   +1.38  603 |   +0.32 1280 |  +10.67  689 |  Monmouth
 758  Alonya Waldon             =  +1.70      184  |   +2.05  344 |   -0.35 1952 |   +2.21 1305 |  North Florida
 759  Gracie Grzesk             =  +1.70      203  |   +2.03  348 |   -0.33 1944 |   +9.08  776 |  Green Bay
 760  Manuella Alves            =  +1.70      195  |   +0.90  850 |   +0.80  883 |  +34.47   69 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  NYA.ROBERTSON             =  +1.70      226  |   +1.48  546 |   +0.21 1387 |  +23.77  244 |  Tennessee
 762  Natalia Chavez            =  +1.70      165  |   +1.51  533 |   +0.19 1427 |  +15.75  482 |  Abilene Christian
 763  Olivia Leung              =  +1.69      424  |   +0.94  825 |   +0.76  924 |   +7.45  871 |  Dayton
 764  Adriana Robles            =  +1.69      317  |   -0.22 1765 |   +1.91  281 |   -0.78 1579 |  UTSA
 765  Khia Miller               =  +1.69      448  |   +1.24  674 |   +0.45 1160 |   +6.00  995 |  Georgetown
 766  Inia Jones                =  +1.69      262  |   +2.07  335 |   -0.38 2000 |   +5.07 1076 |  Bradley
 767  Rieyan DeSouze            =  +1.69      253  |   +0.89  862 |   +0.80  882 |  +12.71  601 |  Texas A&M
 768  Emma Briggs               =  +1.68      363  |   +0.16 1410 |   +1.52  410 |  +10.97  666 |  Furman
 769  Tootie Lockett            =  +1.68      273  |   +1.07  748 |   +0.60 1045 |  +17.21  443 |  Mississippi St.
 770  Evelina Otto              =  +1.67      201  |   +1.07  749 |   +0.60 1046 |  +13.86  557 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Harmonie Ware             =  +1.67      195  |   +0.41 1218 |   +1.26  554 |  +18.07  411 |  Georgia
 772  Juliann Woodard           =  +1.66      434  |   +0.69 1011 |   +0.97  746 |   +7.51  867 |  High Point
 773  Ashna Tambe               =  +1.66      101  |   +1.02  778 |   +0.64 1011 |  +14.17  545 |  Penn
 774  Dani Ceseretti            =  +1.66      372  |   +2.16  312 |   -0.50 2111 |   +1.18 1393 |  Villanova
 775  Morgan Stewart            =  +1.66      319  |   +1.61  488 |   +0.04 1578 |  +13.28  583 |  Florida St.
 776  Zara Russell              =  +1.65      204  |   +1.31  638 |   +0.34 1268 |  +15.32  495 |  California
 777  Mya Johnson               =  +1.65      106  |   +0.87  877 |   +0.77  907 |  +11.58  646 |  Bethune-Cookman
 778  Jordana Codio             =  +1.65      252  |   -0.27 1818 |   +1.92  278 |  +17.76  418 |  Georgia
 779  Lala Woods                =  +1.64      171  |   +1.32  637 |   +0.33 1275 |   +6.99  914 |  Maine
 780  Aniss Tagayi              =  +1.64      305  |   +1.22  685 |   +0.41 1200 |   -1.57 1649 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Taija Sta. Maria          =  +1.63      341  |   +0.33 1282 |   +1.31  522 |   +6.38  962 |  Pepperdine
 782  Jasmyn Cooper-Derba       =  +1.63      466  |   +2.33  271 |   -0.70 2291 |   +6.27  971 |  Northwestern
 783  Emilija Dakic             =  +1.63      140  |   +0.72  982 |   +0.90  793 |  +21.08  315 |  Iowa St.
 784  Ainaya Williams           =  +1.63      245  |   +0.14 1428 |   +1.49  431 |   +7.02  910 |  Memphis
 785  Deb Okechukwu             =  +1.62      108  |   +0.95  813 |   +0.67  995 |  +14.31  538 |  Stony Brook
 786  Teigh Yeast               =  +1.62      401  |   +0.13 1436 |   +1.49  429 |   +2.17 1308 |  Robert Morris
 787  Kennedy Henry             =  +1.62      453  |   +2.28  278 |   -0.67 2263 |   +0.35 1475 |  Villanova
 788  Brianne Bailey            =  +1.62      144  |   +0.80  935 |   +0.82  865 |   +4.90 1092 |  Montana St.
 789  Mahli Abdouch             =  +1.61      315  |   +0.87  878 |   +0.74  934 |   +0.64 1451 |  South Dakota St.
 790  Kyla Hollier              =  +1.61      104  |   +0.77  950 |   +0.85  843 |  +18.44  401 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Alyssa Koerkenmeier       =  +1.61      281  |   -0.33 1885 |   +1.94  266 |   +6.75  933 |  Saint Louis
 792  Maya Aguilar              =  +1.61      245  |   +0.72  983 |   +0.89  809 |   -4.14 1871 |  Mercyhurst
 793  Journee Hampton           =  +1.61      297  |   +0.32 1293 |   +1.29  532 |   +2.86 1250 |  UT Arlington
 794  Cyanne Coe                =  +1.60      232  |   -0.34 1894 |   +1.94  264 |  +10.87  672 |  Fairfield
 795  Theresa Hagans            =  +1.60      473  |   +0.01 1549 |   +1.59  388 |   +6.80  929 |  SMU
 796  Trinity Moore             =  +1.60      342  |   +0.75  968 |   +0.85  840 |  +11.15  660 |  James Madison
 797  Harissoum Coulibaly       =  +1.59      261  |   +0.68 1017 |   +0.91  783 |  +19.54  355 |  Tennessee
 798  Safi Kolliegbo            =  +1.59      312  |   +0.85  901 |   +0.75  929 |   +1.78 1339 |  Delaware
 799  Somto Okafor              =  +1.59      148  |   +0.51 1147 |   +1.08  660 |   +9.16  772 |  UCLA
 800  Taliyah Logwood           =  +1.59      224  |   +1.25  670 |   +0.34 1264 |   +5.67 1019 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Bryn Martin               =  +1.59      131  |   +0.86  887 |   +0.73  946 |  +22.71  269 |  Ohio St.
 802  Aubrey Beckham            =  +1.58      306  |   -0.66 2177 |   +2.25  167 |  +16.79  454 |  Georgia
 803  Natalie Picton            =  +1.58      359  |   -0.00 1555 |   +1.58  391 |   +6.95  920 |  Sacramento St.
 804  Sinai Douglas             =  +1.58      229  |   +1.44  572 |   +0.14 1471 |   -1.63 1653 |  FGCU
 805  Jenessa Cotton            =  +1.57      142  |   -0.13 1681 |   +1.70  349 |  +11.50  648 |  Sacramento St.
 806  Mackenzie Shivers         =  +1.57      127  |   +0.70 1010 |   +0.88  820 |  +14.62  523 |  Oregon St.
 807  Jaelynn Housey            =  +1.57      336  |   +0.65 1050 |   +0.92  773 |   +2.10 1313 |  Fla. Atlantic
 808  Michelle Ugwah            =  +1.56      225  |   -0.19 1747 |   +1.75  331 |   +8.15  823 |  Eastern Ky.
 809  Phoenix Stotijn           =  +1.56      309  |   +0.04 1516 |   +1.52  412 |   +8.95  782 |  Auburn
 810  Jadyn Atchison            =  +1.56      246  |   +1.63  482 |   -0.07 1693 |   -1.13 1612 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Gabby Casey               =  +1.56      362  |   +1.52  528 |   +0.04 1582 |   -0.36 1539 |  Saint Joseph's
 812  Rachel Wirts              =  +1.55      111  |   +0.49 1164 |   +1.07  668 |   +6.30  968 |  Villanova
 813  Kloe Froebe               =  +1.55      393  |   +1.72  441 |   -0.17 1803 |  +13.90  555 |  Colorado St.
 814  Laura Williams            =  +1.55      222  |   -0.38 1927 |   +1.93  271 |  +19.85  348 |  Southern California
 815  Bella Toomey              =  +1.54      122  |   +0.03 1531 |   +1.51  416 |  +19.11  369 |  UNCW
 816  Lamiracle Lebon           =  +1.54      219  |   +0.57 1103 |   +0.97  745 |   +3.62 1194 |  Pacific
 817  Lani Smallwood            =  +1.54      123  |   +0.52 1140 |   +1.02  701 |  +23.02  263 |  Mississippi St.
 818  Aniya Hooker              =  +1.53      344  |   +1.67  461 |   -0.14 1767 |   +2.67 1268 |  Santa Clara
 819  Daejah Richmond           =  +1.52      337  |   +0.28 1323 |   +1.25  558 |   +7.48  868 |  Memphis
 820  Anyla Herbert             =  +1.52      348  |   +1.07  750 |   +0.45 1159 |   +4.01 1153 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Neenah George             =  +1.51      304  |   +1.66  468 |   -0.16 1787 |   -1.56 1647 |  Northern Colo.
 822  Emmy Ersdala              =  +1.50      102  |   +0.45 1181 |   +1.05  684 |   +9.20  769 |  UC Davis
 823  Landon Forbes             =  +1.50      220  |   +0.92  838 |   +0.58 1059 |  +10.28  708 |  Missouri St.
 824  Alayna Rocco              =  +1.50      174  |   +0.49 1163 |   +1.01  711 |   +7.40  877 |  Harvard
 825  Kaylinn Bethea            =  +1.50      242  |   +1.94  380 |   -0.44 2058 |   +1.14 1399 |  Saint Joseph's
 826  Praise Egharevba          =  +1.50      153  |   +0.20 1378 |   +1.30  531 |   +5.09 1071 |  UTSA
 827  Anala Nelson              =  +1.49      319  |   +0.38 1245 |   +1.12  641 |   +7.07  898 |  ETSU
 828  Kam Herring               =  +1.49      132  |   +1.36  609 |   +0.13 1477 |  +13.09  589 |  Marquette
 829  London Weaver             =  +1.49      215  |   +0.26 1333 |   +1.22  570 |  +11.11  662 |  Chattanooga
 830  Anne Bair                 =  +1.49      332  |   +1.56  510 |   -0.07 1697 |   +5.78 1010 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Mary Hollensteiner        =  +1.49      196  |   +0.24 1351 |   +1.24  559 |   +8.11  829 |  Harvard
 832  Louis Volker              =  +1.48      444  |   +1.27  656 |   +0.21 1395 |   +6.21  978 |  DePaul
 833  Daniela López             =  +1.48      322  |   -0.12 1666 |   +1.60  385 |   +5.86 1006 |  ETSU
 834  Ella Wigal                =  +1.48      222  |   -1.03 2468 |   +2.50  115 |   -1.48 1641 |  Winthrop
 835  Daniele Paunksnyte        =  +1.48      417  |   +1.48  554 |   -0.00 1619 |   +3.89 1164 |  Boston College
 836  Joy Egbuna                =  +1.47      112  |   +1.01  784 |   +0.46 1152 |  +21.64  294 |  Florida St.
 837  Amirah Anderson           =  +1.47      404  |   +1.99  362 |   -0.52 2130 |  +23.86  243 |  Alabama
 838  Delilah Soltys            =  +1.47      319  |   +0.27 1325 |   +1.20  586 |  +10.76  683 |  James Madison
 839  Hannah Kohn               =  +1.47      405  |   +2.10  327 |   -0.63 2232 |  +11.89  631 |  South Fla.
 840  Savannah Curry            =  +1.47      250  |   +0.61 1066 |   +0.85  836 |  +13.38  574 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Solenne Olenga            =  +1.46      259  |   +0.66 1033 |   +0.81  874 |   +0.94 1414 |  Lamar University
 842  Alaina Williams           =  +1.46      246  |   +0.84  905 |   +0.62 1034 |   +8.87  786 |  UMBC
 843  Joanie Quinn              =  +1.46      324  |   +0.46 1178 |   +1.00  719 |   -1.71 1665 |  La Salle
 844  Gia Vukona                =  +1.46      142  |   +0.57 1097 |   +0.89  810 |   +5.53 1030 |  Idaho St.
 845  Jamisyn Stinson           =  +1.46      251  |   +2.08  332 |   -0.61 2217 |   -0.78 1580 |  North Florida
 846  Ava Uhrich                =  +1.46      412  |   +1.02  781 |   +0.44 1164 |   -0.82 1586 |  Southern Utah
 847  Lucile Jerome             =  +1.46      415  |   +2.03  351 |   -0.57 2181 |   +3.76 1179 |  Xavier
 848  Jasleen Green             =  +1.46      335  |   +2.59  210 |   -1.13 2664 |   +7.03  908 |  Arizona
 849  Jelena Bulajic            =  +1.45      399  |   +1.55  513 |   -0.10 1726 |   +7.91  848 |  Purdue
 850  Orlagh Gormley            =  +1.45      430  |   +1.25  666 |   +0.20 1405 |   -3.78 1838 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Jyah LoVett               =  +1.45      292  |   +0.63 1057 |   +0.82  860 |   +4.42 1125 |  Toledo
 852  Kaniya Boyd               =  +1.44      370  |   +0.34 1272 |   +1.10  652 |   +6.90  924 |  Texas A&M
 853  Camryn Tade               =  +1.44      337  |   +1.16  712 |   +0.28 1318 |   +3.94 1161 |  Army West Point
 854  Vivien Nejašmić           =  +1.44      289  |   -0.58 2105 |   +2.02  243 |   +0.50 1461 |  La Salle
 855  Dymonique Maxie           =  +1.44      289  |   +0.82  923 |   +0.62 1027 |   +4.49 1121 |  UC San Diego
 856  Idara Udo                 =  +1.44      290  |   -0.13 1679 |   +1.56  396 |   -1.35 1627 |  UTSA
 857  Brooklynn Haywood         =  +1.44      311  |   +0.88  874 |   +0.56 1083 |  +10.58  694 |  Oregon
 858  Ashlyn Rean               =  +1.43      318  |   +0.42 1211 |   +1.01  706 |  +14.58  525 |  Fresno St.
 859  Kailyn Fields             =  +1.43      287  |   +0.76  957 |   +0.67  990 |   -2.09 1694 |  Radford
 860  Kamie Ellis               =  +1.42      190  |   +1.50  537 |   -0.08 1707 |   +4.55 1112 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Ariel Little              =  +1.42      293  |   +0.65 1046 |   +0.77  912 |   +6.16  983 |  Stony Brook
 862  Ella Bobe                 =  +1.42      173  |   +1.32  633 |   +0.10 1520 |   -2.83 1758 |  Southern Ind.
 863  Magdalena Winter          =  +1.42      287  |   -0.32 1877 |   +1.74  332 |  +10.79  681 |  UIC
 864  Lucia France              =  +1.42      189  |   +1.00  793 |   +0.42 1187 |   +9.03  779 |  ETSU
 865  Nicole Ogun               =  +1.42      349  |   +0.60 1081 |   +0.82  863 |   -7.15 2114 |  Utah St.
 866  Sofia Munoz               =  +1.41      184  |   +1.08  746 |   +0.34 1263 |   +9.14  773 |  Georgia Tech
 867  Kyla Abraham              =  +1.41      137  |   +0.23 1361 |   +1.19  593 |  +26.20  193 |  Baylor
 868  Eva Agba                  =  +1.41      270  |   +0.45 1182 |   +0.96  749 |  +11.37  655 |  New Mexico St.
 869  Savi Mi                   =  +1.41      190  |   +1.57  500 |   -0.16 1789 |  +10.14  714 |  San Francisco
 870  Kamora Pruitt             =  +1.41      255  |   -0.10 1648 |   +1.51  417 |   +9.18  771 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  McKinley Willardson       =  +1.40      233  |   -0.75 2249 |   +2.16  197 |   +7.78  857 |  California Baptist
 872  Malia Ruud                =  +1.40      283  |   +0.06 1500 |   +1.34  500 |   -1.10 1608 |  Washington St.
 873  Desrae Kyles              =  +1.40      225  |   +0.61 1076 |   +0.80  881 |  +17.54  426 |  Ole Miss
 874  Kinley Lewis              =  +1.40      184  |   +0.08 1480 |   +1.32  509 |  +11.60  643 |  James Madison
 875  Emily Eadie               =  +1.40      222  |   +0.70 1005 |   +0.70  972 |   +6.58  944 |  Princeton
 876  Jada Kendrick             =  +1.40      231  |   -1.45 2732 |   +2.85   71 |   +2.57 1279 |  Howard
 877  Stephanie Okechukwu       =  +1.39      209  |   +0.31 1299 |   +1.08  659 |  +14.13  548 |  Texas Tech
 878  Zoey Ward                 =  +1.39      530  |   +2.07  337 |   -0.68 2273 |   +3.85 1169 |  DePaul
 879  Mariyah Noel              =  +1.39      234  |   -1.00 2445 |   +2.39  130 |   +7.09  895 |  Kansas
 880  Elena Alvarez Castellanos =  +1.39      349  |   +0.41 1217 |   +0.98  738 |   +3.70 1185 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Karrington Asp            =  +1.38      319  |   +1.19  698 |   +0.19 1414 |   +0.34 1478 |  North Dakota St.
 882  Chloe Dix                 =  +1.38      154  |   +0.91  847 |   +0.47 1146 |   +7.06  899 |  Columbia
 883  Nicole Torresani          =  +1.38      408  |   +0.22 1364 |   +1.16  609 |   +7.27  881 |  VCU
 884  Hila Karsh                =  +1.38      189  |   +0.96  810 |   +0.42 1188 |   +7.09  894 |  Xavier
 885  Stella Lockhart           =  +1.38      179  |   +0.39 1237 |   +0.99  724 |   +6.86  926 |  Georgetown
 886  Julia Dalan               =  +1.38      250  |   +0.43 1198 |   +0.94  755 |  +11.20  659 |  Portland
 887  Hayleigh Breland          =  +1.38      435  |   +1.35  614 |   +0.03 1595 |   +7.81  854 |  Southern Miss.
 888  Ava Schmidt               =  +1.38      109  |   +0.75  961 |   +0.62 1028 |  +16.40  463 |  Santa Clara
 889  Keslyn Secrist            =  +1.38      386  |   +2.18  300 |   -0.80 2392 |  +11.89  632 |  Murray St.
 890  Ashley Singhateh          =  +1.37      430  |   +1.28  652 |   +0.09 1532 |   -2.14 1699 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Shadasia Brackens         =  +1.37      284  |   +0.90  853 |   +0.47 1145 |   -2.65 1739 |  Old Dominion
 892  Paloma Garcia Rosado      =  +1.37      248  |   -0.12 1671 |   +1.49  425 |   +4.09 1150 |  Hofstra
 893  AVERY.HURST               =  +1.37      351  |   +1.49  542 |   -0.12 1751 |   -5.37 1990 |  Kansas City
 894  Payton Muma               =  +1.37      218  |   +1.34  621 |   +0.03 1594 |   -7.79 2170 |  Wyoming
 895  Abbey Schreacke           =  +1.37      196  |   +1.48  549 |   -0.11 1744 |  +12.26  617 |  Missouri
 896  Nasi Simmons              =  +1.36      188  |   +0.53 1133 |   +0.84  849 |   +7.41  875 |  Columbia
 897  J'Niya Weaver             =  +1.36      179  |   +1.26  663 |   +0.10 1519 |   -0.88 1592 |  Jacksonville
 898  Lauren Johnson            =  +1.36      271  |   -0.07 1622 |   +1.43  454 |   +3.01 1238 |  Utah Valley
 899  Candace Kpetikou          =  +1.36      352  |   +0.99  796 |   +0.37 1238 |  +10.84  678 |  UCF
 900  Shakira Gresham           =  +1.35      227  |   -0.01 1560 |   +1.36  492 |   -1.74 1667 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Reganne Reardon           =  +1.35      234  |   +1.22  687 |   +0.13 1482 |   +4.17 1144 |  Army West Point
 902  Sylvie Jackson            =  +1.35      138  |   -0.43 1975 |   +1.78  317 |   +8.25  818 |  Davidson
 903  Aima Ofunrein             =  +1.35      268  |   +1.17  707 |   +0.18 1435 |   +2.60 1277 |  Brown
 904  Meri Kanerva              =  +1.35      432  |   +0.42 1214 |   +0.93  764 |   +3.88 1168 |  Xavier
 905  Eris Lester               =  +1.35      173  |   +1.88  397 |   -0.53 2138 |  +10.90  668 |  Virginia
 906  Kayleigh Heckel           =  +1.35      145  |   +0.91  846 |   +0.44 1173 |   +6.84  928 |  UConn
 907  Natalie Fox               =  +1.35      232  |   -0.17 1723 |   +1.52  414 |   +6.67  938 |  William & Mary
 908  London Caldwell           =  +1.34      170  |   +0.89  865 |   +0.46 1155 |   +4.16 1147 |  Delaware
 909  Reyleigh Hess             =  +1.34      279  |   +1.33  629 |   +0.02 1598 |   +8.26  817 |  California Baptist
 910  Antonicia Moultrie        =  +1.34      224  |   +0.66 1042 |   +0.69  979 |   +1.26 1385 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Tessa Grady               =  +1.34      308  |   +1.57  498 |   -0.23 1864 |   +1.87 1331 |  Coastal Carolina
 912  Alicia Mitchell           =  +1.34      117  |   +1.08  745 |   +0.26 1339 |  +11.59  645 |  Columbia
 913  Anastasija Veljovic       =  +1.34      314  |   -0.82 2311 |   +2.16  200 |   +6.23  976 |  Fordham
 914  GiGi Gamble               =  +1.33      380  |   +1.45  564 |   -0.12 1748 |   +7.97  842 |  Monmouth
 915  Theresa Biladi            =  +1.33      328  |   +0.72  989 |   +0.62 1038 |   -3.78 1837 |  FDU
 916  Chinenye Odenigbo         =  +1.33      280  |   +0.94  827 |   +0.39 1221 |   +5.83 1007 |  Massachusetts
 917  Brooke McLeod             =  +1.32      318  |   +0.01 1545 |   +1.31  517 |   +7.95  844 |  Dayton
 918  Clare Valentine           =  +1.32      280  |   -0.60 2127 |   +1.93  270 |   +2.88 1246 |  Idaho St.
 919  Caterina Piatti           =  +1.32      369  |   +1.75  431 |   -0.43 2051 |   +7.15  892 |  Virginia
 920  Ja'naya Meyers            =  +1.32      225  |   +2.11  322 |   -0.80 2386 |  -16.14 2656 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Alice Veilleux            =  +1.31      408  |   +1.51  529 |   -0.20 1832 |   -1.35 1628 |  Bradley
 922  Karisma Flores            =  +1.31      215  |   +0.33 1286 |   +0.98  731 |   +8.25  819 |  UC Santa Barbara
 923  Lynn Peters               =  +1.31      134  |   +0.72  984 |   +0.59 1050 |   +2.71 1263 |  Liberty
 924  Emma Schoen               =  +1.31      171  |   +1.10  736 |   +0.21 1389 |  +14.94  507 |  Richmond
 925  Jovi Lefotu               =  +1.31      257  |   -0.42 1965 |   +1.73  338 |   -2.23 1704 |  Hawaii
 926  Karina Bystry             =  +1.31      242  |   +0.45 1189 |   +0.86  828 |  +19.16  367 |  Butler
 927  Marissa Gingrich          =  +1.30      114  |   -0.04 1596 |   +1.35  498 |  +15.52  489 |  NJIT
 928  Jordan Wood               =  +1.30      117  |   +0.66 1041 |   +0.65 1007 |   +9.87  730 |  Duke
 929  Maggie Hutka              =  +1.30      250  |   +0.50 1154 |   +0.80  877 |   +2.88 1249 |  Idaho St.
 930  Sahnya Jah                =  +1.30      213  |   +0.20 1379 |   +1.10  655 |   +5.29 1054 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Vivian Onugha             =  +1.30      236  |   +0.20 1382 |   +1.10  653 |   +1.30 1381 |  Fla. Atlantic
 932  Jada Maples               =  +1.29      114  |   +1.04  766 |   +0.25 1354 |  +18.92  377 |  Missouri
 933  Mable Doumbia             =  +1.29      229  |   -0.02 1572 |   +1.31  519 |   +7.40  876 |  FIU
 934  Lydia Chatira             =  +1.29      399  |   +1.24  678 |   +0.06 1565 |   +3.81 1173 |  Harvard
 935  Oshauna Holland           =  +1.28      341  |   +2.13  318 |   -0.84 2437 |   +6.32  966 |  Wake Forest
 936  Hillary Dawson            =  +1.28      209  |   +0.92  839 |   +0.36 1245 |  +17.79  417 |  Louisiana Tech
 937  Xamiya Walton             =  +1.28      283  |   +1.49  541 |   -0.21 1843 |   +7.04  904 |  Northwestern
 938  Maggie Taylor             =  +1.28      161  |   +0.70 1003 |   +0.58 1065 |   +2.60 1276 |  Drake
 939  Noa Morro                 =  +1.28      175  |   -0.43 1972 |   +1.70  347 |  +33.35   75 |  LSU
 940  Ella Riggs                =  +1.27      228  |   +0.34 1266 |   +0.93  765 |   -8.85 2236 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Loghan Johnson            =  +1.27      171  |   +0.53 1131 |   +0.74  937 |  +12.72  600 |  UNCW
 942  Kaliyah Sain              =  +1.27      328  |   +1.00  790 |   +0.26 1340 |   -5.60 2007 |  Maine
 943  Brooke Fatupaito          =  +1.27      112  |   -0.17 1731 |   +1.44  449 |   +5.20 1060 |  Montana St.
 944  Jaleesa Molina            =  +1.26      232  |   -0.30 1857 |   +1.56  395 |  +11.74  637 |  Syracuse
 945  Zyanna Walker             =  +1.26      338  |   -0.05 1602 |   +1.31  513 |  +10.86  674 |  Colorado
 946  Allison Kaminski          =  +1.26      105  |   +1.43  577 |   -0.17 1800 |   -4.44 1906 |  FDU
 947  Mia Mancini               =  +1.26      362  |   +0.44 1193 |   +0.81  868 |   +7.87  851 |  Bryant
 948  Kobe Johnson              =  +1.25      126  |   +0.69 1016 |   +0.57 1076 |   +4.18 1139 |  UTEP
 949  Breona Hurd               =  +1.25      393  |   +1.43  575 |   -0.18 1819 |   +7.04  905 |  Virginia
 950  Kristen McMillan          =  +1.25      282  |   -0.01 1570 |   +1.26  551 |   +1.86 1332 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jaliya Davis              =  +1.24      420  |   +1.71  448 |   -0.47 2086 |   +7.27  882 |  Kansas
 952  Katie Donovan             =  +1.23      276  |   +0.08 1478 |   +1.15  612 |   +1.37 1375 |  Davidson
 953  Kate Clarke               =  +1.23      497  |   +0.75  962 |   +0.48 1138 |   +4.51 1117 |  DePaul
 954  Stella Mavuanga           =  +1.22      181  |   +0.34 1274 |   +0.88  817 |   +7.09  896 |  Xavier
 955  Regan Williams            =  +1.22      144  |   +0.54 1126 |   +0.68  982 |   +8.12  827 |  Kansas
 956  Nile Muguira Orbe         =  +1.21      187  |   +0.36 1259 |   +0.85  839 |   +1.90 1323 |  Western Mich.
 957  Zoli Khalil               =  +1.21      264  |   +0.71  992 |   +0.50 1120 |   +0.91 1419 |  Towson
 958  Sophie Hawkinson          =  +1.21      273  |   +0.78  947 |   +0.43 1177 |   +0.47 1465 |  North Dakota St.
 959  Fanta Kone                =  +1.21      269  |   -0.50 2037 |   +1.71  346 |   +1.44 1370 |  Sam Houston
 960  Ava Andrews               =  +1.20      269  |   +0.71  993 |   +0.49 1128 |   +0.25 1485 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Ashleigh Battle           =  +1.20      200  |   -0.28 1833 |   +1.48  433 |   -7.42 2134 |  Charleston So.
 962  Saroiya Ajomale           =  +1.20      361  |   +1.51  530 |   -0.31 1930 |   +0.44 1469 |  Indiana St.
 963  Elisha Dykstra            =  +1.20      207  |   -0.04 1593 |   +1.24  560 |   -0.92 1594 |  Lindenwood
 964  Sanaa Tripp               =  +1.20      183  |   -0.34 1896 |   +1.54  402 |  +17.59  423 |  St. John's (NY)
 965  Hodaya Kabada             =  +1.19      127  |   +0.81  929 |   +0.39 1222 |   +3.26 1222 |  CSUN
 966  Ava Leroux                =  +1.19      236  |   +1.35  616 |   -0.16 1784 |   +3.24 1225 |  Robert Morris
 967  Myanna Hatchette          =  +1.19      382  |   +0.13 1434 |   +1.06  675 |   +4.77 1102 |  Siena
 968  E'Marriha Johnson         =  +1.19      203  |   +1.85  405 |   -0.66 2262 |  +14.35  535 |  Louisiana Tech
 969  Raevin Washington         =  +1.19      276  |   +1.38  604 |   -0.19 1823 |   +6.51  951 |  Duquesne
 970  Taylor Young              =  +1.19      379  |   +1.39  599 |   -0.20 1834 |   +3.95 1159 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Destinee Hooks            =  +1.18      366  |   +0.65 1047 |   +0.53 1096 |  +10.08  718 |  Texas Tech
 972  Lauryn Swann              =  +1.18      164  |   -0.12 1677 |   +1.31  521 |  +26.11  197 |  Rutgers
 973  Emma Blair                =  +1.18      206  |   +0.19 1390 |   +1.00  721 |   +5.19 1062 |  USC Upstate
 974  Ella Brow                 =  +1.18      139  |   +1.33  626 |   -0.15 1780 |  +16.68  457 |  Baylor
 975  De'Naya Rippey            =  +1.18      272  |   +1.63  479 |   -0.45 2074 |   +7.04  903 |  Duquesne
 976  Darrionna Howard          =  +1.17      215  |   +0.86  886 |   +0.30 1300 |   -2.01 1687 |  N.C. A&T
 977  Brooke Wilson             =  +1.17      267  |   -0.13 1687 |   +1.30  530 |   +4.41 1126 |  Army West Point
 978  Emily Robinson            =  +1.16      465  |   +1.42  579 |   -0.26 1890 |   +9.42  755 |  Arkansas
 979  Kyiah Prestridge          =  +1.16      281  |   +1.58  497 |   -0.42 2041 |  +11.46  651 |  Arkansas
 980  Carleigh Wenzel           =  +1.16      197  |   +0.25 1344 |   +0.91  790 |  +23.56  250 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Kira Reynolds             =  +1.16      192  |   +0.14 1429 |   +1.02  698 |  +14.29  540 |  Colorado
 982  Lizzy Gruber              =  +1.15      322  |   +1.41  588 |   -0.26 1888 |   -3.99 1859 |  Maine
 983  Sina Höllerl              =  +1.15      189  |   +0.79  939 |   +0.36 1246 |  +24.58  222 |  Oklahoma
 984  Jocelyne Grier            =  +1.15      488  |   +0.82  917 |   +0.33 1273 |   +3.31 1217 |  Boston College
 985  Jeriyah Baines            =  +1.15      100  |   +0.68 1022 |   +0.47 1140 |   +0.68 1446 |  East Texas A&M
 986  Raven Preston             =  +1.15      196  |   +0.95  814 |   +0.19 1416 |   -0.17 1520 |  App State
 987  Addie Biel                =  +1.15      217  |   +1.35  617 |   -0.20 1833 |   +0.10 1502 |  App State
 988  Kaylea Lacey              =  +1.14      316  |   +0.84  904 |   +0.30 1310 |   +2.00 1322 |  Wichita St.
 989  Adama Badjie Coly         =  +1.14      206  |   +0.73  976 |   +0.41 1202 |   +7.01  911 |  FIU
 990  Brynna Pukis              =  +1.14      241  |   -0.07 1618 |   +1.21  579 |  +12.62  604 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Gabriella Kelley          =  +1.14      127  |   +0.66 1039 |   +0.48 1137 |   +9.53  749 |  Penn
 992  Mackenzie Chatfield       =  +1.14      482  |   +0.58 1096 |   +0.56 1085 |   -2.56 1731 |  Washington St.
 993  Jocelyn Land              =  +1.13      227  |   +1.23  680 |   -0.10 1725 |   -2.80 1753 |  Montana
 994  Savannah Stricker         =  +1.13      146  |   +0.13 1435 |   +1.00  716 |   +0.82 1428 |  New Mexico
 995  Mariah Cross              =  +1.13      222  |   +0.93  832 |   +0.21 1398 |   +3.60 1196 |  Temple
 996  Abby Tuttle               =  +1.13      322  |   +0.90  852 |   +0.23 1373 |   -7.26 2126 |  UNI
 997  Reagan Hurst              =  +1.13      253  |   +1.07  751 |   +0.07 1554 |   +6.08  991 |  Massachusetts
 998  Talayah Walker            =  +1.13      429  |   +1.41  590 |   -0.28 1904 |   +2.70 1265 |  Georgia Tech
 999  Raiane Dos Santos         =  +1.13      188  |   +0.88  870 |   +0.25 1351 |   +4.93 1089 |  Stony Brook
1000  Angelica Velez            =  +1.13      206  |   +0.74  974 |   +0.39 1214 |  +14.29  539 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Tish Blackwood            =  +1.13      206  |   -0.19 1743 |   +1.31  515 |   +8.06  836 |  Austin Peay
1002  Nevaeh Caffey             =  +1.13      494  |   +1.62  484 |   -0.49 2109 |   +8.56  807 |  Missouri
1003  Esther Rodellar           =  +1.13      213  |   +0.42 1209 |   +0.71  966 |   +0.69 1444 |  Sam Houston
1004  Ramiyah Byrd              =  +1.12      114  |   +0.76  955 |   +0.36 1247 |  +14.62  522 |  Wake Forest
1005  Destiny Bynum-Johnson     =  +1.12      346  |   +0.99  794 |   +0.13 1486 |   -2.18 1702 |  Howard
1006  Amaya Williams            =  +1.12      163  |   +0.27 1329 |   +0.85  834 |  +20.55  333 |  Arizona St.
1007  Elina Aarnisalo           =  +1.12      264  |   +1.51  535 |   -0.39 2002 |   +5.52 1031 |  UCLA
1008  Avery Watkins             =  +1.11      133  |   +0.26 1337 |   +0.85  837 |  +19.01  374 |  Pittsburgh
1009  Kiera Pemberton           =  +1.11      338  |   +1.01  783 |   +0.10 1522 |   +5.32 1052 |  San Diego
1010  Tamia Watkins             =  +1.11      312  |   +0.22 1363 |   +0.88  812 |   +3.36 1212 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Gabby Robinson            =  +1.10      103  |   +0.33 1280 |   +0.77  905 |   +0.93 1417 |  Cal Poly
1012  Layla-J Cameron           =  +1.10      145  |   +0.87  882 |   +0.23 1372 |   +1.74 1341 |  Central Ark.
1013  Bri Robinson              =  +1.10      220  |   +0.11 1457 |   +0.99  723 |   +8.87  787 |  South Dakota
1014  Macy Spencer              =  +1.10      436  |   -0.28 1828 |   +1.38  486 |   +6.32  964 |  VCU
1015  Kyla Bryant               =  +1.10      293  |   +0.57 1106 |   +0.53 1098 |   +2.77 1260 |  Ga. Southern
1016  Camila De Pool            =  +1.10      115  |   +0.19 1389 |   +0.91  784 |   +2.82 1255 |  Col. of Charleston
1017  Sara Mangan               =  +1.10      326  |   +1.95  374 |   -0.86 2456 |   +6.03  993 |  Portland
1018  Grace McDonough           =  +1.09      311  |   +1.21  690 |   -0.12 1750 |  +10.82  680 |  James Madison
1019  Fiona Hastick             =  +1.09      307  |   +0.42 1208 |   +0.67  993 |   +3.30 1218 |  Army West Point
1020  Summer Yancy              =  +1.09      360  |   +0.62 1063 |   +0.47 1141 |   +5.52 1032 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Emmah McAmis              =  +1.09      323  |   +1.16  714 |   -0.07 1698 |   +5.43 1043 |  ETSU
1022  Adja Kane                 =  +1.09      370  |   +0.76  956 |   +0.33 1277 |   +7.47  870 |  SMU
1023  Kortney Doman             =  +1.08      407  |   +0.39 1232 |   +0.69  975 |   -0.97 1599 |  Southern Utah
1024  Giana Hoddinott           =  +1.08      205  |   +0.32 1294 |   +0.77  916 |   +6.32  965 |  Rider
1025  Ines Bettencourt          =  +1.08      363  |   -0.06 1611 |   +1.14  628 |   +1.89 1327 |  Gonzaga
1026  Doneelah Washington       =  +1.07      290  |   +0.32 1289 |   +0.74  932 |  +19.29  360 |  Ole Miss
1027  Yasmeen Schmidt           =  +1.07      199  |   +0.80  932 |   +0.27 1337 |   +8.24  820 |  Grand Canyon
1028  Tierney Madigan           =  +1.06      315  |   +1.69  454 |   -0.63 2233 |   -3.21 1792 |  Milwaukee
1029  Kate Amelotte             =  +1.06      221  |   -0.36 1915 |   +1.42  459 |   +0.52 1459 |  Creighton
1030  Samirah Mamoudou          =  +1.06      215  |   +1.67  464 |   -0.61 2209 |   -4.10 1866 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Emma Haan                 =  +1.06      340  |   +1.96  372 |   -0.90 2499 |   +2.94 1241 |  Vermont
1032  Ally Hollifield           =  +1.06      319  |   +0.07 1486 |   +0.99  730 |   +7.62  865 |  Western Caro.
1033  Tessa Liggio              =  +1.06      320  |   +1.42  582 |   -0.37 1980 |   -0.17 1519 |  Bucknell
1034  Ivy Brown                 =  +1.06      277  |   +0.39 1233 |   +0.66  998 |  +13.64  564 |  Fresno St.
1035  Molly Rullo               =  +1.05      344  |   +0.90  855 |   +0.15 1457 |   +4.17 1143 |  Drexel
1036  Yakiya Milton             =  +1.05      118  |   +0.60 1080 |   +0.45 1161 |  +15.14  503 |  Clemson
1037  Ella Trinkaus             =  +1.05      204  |   +0.15 1418 |   +0.90  802 |   +5.27 1057 |  St. Bonaventure
1038  Mia Broom                 =  +1.05      420  |   +1.09  740 |   -0.04 1659 |   +4.51 1118 |  Columbia
1039  Tiara Bellamy             =  +1.04      271  |   +0.66 1030 |   +0.38 1229 |   +6.78  930 |  UMBC
1040  Leah Keyes                =  +1.04      104  |   -0.17 1722 |   +1.21  580 |  +16.02  475 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Heloisa Carrera           =  +1.03      305  |   +0.80  931 |   +0.23 1371 |  +18.43  402 |  Arizona St.
1042  Maia Jones                =  +1.03      339  |   +2.55  218 |   -1.52 2864 |   +1.16 1395 |  Santa Clara
1043  Lyriq Mastin              =  +1.03      217  |   -0.05 1599 |   +1.08  661 |   +3.34 1214 |  Tennessee Tech
1044  Gracyn Lovette            =  +1.03      377  |   +0.38 1247 |   +0.65 1004 |   -1.42 1635 |  Lehigh
1045  Rose Simpson              =  +1.02      210  |   +0.98  799 |   +0.05 1573 |   +1.32 1380 |  UNC Greensboro
1046  Shay Ijiwoye              =  +1.02      484  |   +0.89  863 |   +0.13 1478 |   -5.63 2011 |  Stanford
1047  Carmaya Bowman            =  +1.02      178  |   +0.11 1460 |   +0.92  774 |   -3.27 1795 |  Mercyhurst
1048  Talia Maxwell             =  +1.02      260  |   +1.67  463 |   -0.65 2251 |   +0.78 1432 |  Cal St. Fullerton
1049  Bailey Flavell            =  +1.02      367  |   +0.86  890 |   +0.16 1453 |   -3.90 1850 |  Hawaii
1050  Laine McGurk              =  +1.02      342  |   +0.03 1536 |   +0.99  727 |   +4.33 1134 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Naylee Cortes             =  +1.02      195  |   +0.12 1450 |   +0.90  801 |  +12.20  618 |  UNCW
1052  CJ Latta                  =  +1.01      225  |   +1.61  489 |   -0.60 2203 |   +5.15 1064 |  Boise St.
1053  Brooke Nichelson          =  +1.01      176  |   +0.50 1156 |   +0.51 1107 |   +8.11  830 |  Eastern Ky.
1054  Alexis Cortez             =  +1.00      367  |   +0.94  828 |   +0.06 1560 |   +2.11 1312 |  Air Force
1055  Malia Lenz                =  +1.00      104  |   +0.83  910 |   +0.16 1450 |  +11.89  633 |  Vermont
1056  Monet Dance               =  +0.99      225  |   +0.29 1318 |   +0.71  961 |   +5.55 1029 |  William & Mary
1057  Elise Horne               =  +0.99      130  |   +0.84  909 |   +0.16 1456 |   -6.08 2048 |  UTRGV
1058  Ava Zediker               =  +0.99      453  |   +1.48  547 |   -0.49 2106 |   +0.10 1503 |  Creighton
1059  Chelsea Bishop            =  +0.99      209  |   +1.03  772 |   -0.04 1649 |   +1.58 1359 |  UT Arlington
1060  Gianna Smith              =  +0.99      120  |   +1.06  756 |   -0.07 1699 |  +14.58  524 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Pinja Paananen            =  +0.99      101  |   +0.30 1308 |   +0.69  978 |  +10.65  691 |  Sacramento St.
1062  Amari Worsham             =  +0.99      108  |   -0.23 1777 |   +1.22  574 |   +0.51 1460 |  Liberty
1063  Jade Jones                =  +0.99      301  |   -0.75 2246 |   +1.74  336 |   +6.92  922 |  Cincinnati
1064  Addison Rhodes            =  +0.99      266  |   +1.36  608 |   -0.37 1988 |  +11.02  665 |  Fairfield
1065  Jessica Petrie            =  +0.98      188  |   +0.36 1261 |   +0.62 1029 |  +15.65  484 |  Indiana
1066  Jing Xuan Zheng           =  +0.98      394  |   -0.41 1949 |   +1.39  476 |  -10.21 2324 |  Tennessee St.
1067  Olivia Olson              =  +0.98      393  |   +0.28 1322 |   +0.70  970 |   +5.64 1022 |  Marshall
1068  Raina McGowens            =  +0.98      347  |   +0.43 1202 |   +0.55 1089 |   +8.83  791 |  Furman
1069  Chikae Desdunes           =  +0.98      195  |   +0.07 1489 |   +0.91  786 |  +18.90  378 |  Rutgers
1070  Allie Ziebell             =  +0.98      173  |   +1.03  773 |   -0.05 1675 |   +9.59  746 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Avery Sussex              =  +0.97      377  |   +0.37 1251 |   +0.60 1044 |   +0.03 1507 |  UC Davis
1072  Destiny Thomas            =  +0.97      253  |   +0.81  927 |   +0.17 1445 |   +5.06 1078 |  Memphis
1073  Kaylyn Buchanon           =  +0.97      109  |   +0.69 1014 |   +0.28 1323 |   +5.28 1056 |  Western Mich.
1074  Allie Daniels             =  +0.97      258  |   +2.06  339 |   -1.09 2639 |  -12.22 2465 |  Wright St.
1075  Paulina Hernandez         =  +0.97      260  |   +0.43 1200 |   +0.54 1093 |   -2.47 1723 |  Youngstown St.
1076  Krista Lukasevica         =  +0.97      183  |   -0.26 1804 |   +1.23  564 |   +3.36 1211 |  UTEP
1077  Kayl Petersen             =  +0.97      344  |   +0.66 1036 |   +0.31 1290 |   +4.32 1135 |  Marquette
1078  Dora Kastl                =  +0.97      224  |   +1.20  697 |   -0.23 1863 |   +6.43  957 |  Yale
1079  Marta Fernandez           =  +0.97      239  |   +1.12  729 |   -0.15 1773 |   +6.20  980 |  Cincinnati
1080  Amelia Pfeiffer           =  +0.97      151  |   +0.40 1224 |   +0.56 1081 |   +6.25  973 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Alannah Nerocker          =  +0.96      258  |   -1.60 2800 |   +2.56  111 |   +0.43 1471 |  Bethune-Cookman
1082  Kennedy Holman            =  +0.96      147  |   -0.74 2236 |   +1.70  348 |  +12.60  605 |  Oregon
1083  Savanna Creal             =  +0.96      261  |   +0.95  816 |   +0.01 1603 |   +3.85 1170 |  Vermont
1084  Asani Ceaser              =  +0.96      217  |   +0.83  911 |   +0.12 1493 |   +3.15 1230 |  Harvard
1085  Jazmyne Jackson           =  +0.95      348  |   +1.72  442 |   -0.77 2362 |   -0.64 1565 |  Louisiana
1086  Amina Gray                =  +0.95      431  |   +0.13 1440 |   +0.83  858 |   +0.73 1436 |  Arkansas St.
1087  Asha Nightingale          =  +0.95      208  |   +0.13 1430 |   +0.82  866 |   +4.73 1106 |  Davidson
1088  Krystal Arnason           =  +0.95      254  |   +0.04 1526 |   +0.92  777 |   +2.53 1281 |  Idaho St.
1089  Abigail Casper            =  +0.95      192  |   +0.47 1174 |   +0.48 1135 |   -0.23 1527 |  Holy Cross
1090  Jovana Jevtovic           =  +0.95      137  |   +0.91  843 |   +0.04 1586 |  +16.62  459 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Paris Gilmore             =  +0.95      184  |   +0.96  807 |   -0.01 1634 |   +8.26  816 |  Marshall
1092  Athena Tomlinson          =  +0.95      474  |   +0.17 1401 |   +0.78  901 |   +3.28 1219 |  Boston College
1093  Jessica Ajayi             =  +0.94      135  |   +0.84  906 |   +0.10 1510 |   +7.99  841 |  San Diego
1094  Kynnedi Davis             =  +0.94      349  |   +0.88  871 |   +0.07 1555 |   +6.40  960 |  Southern Ill.
1095  Emma Leon                 =  +0.94      140  |   +0.71  996 |   +0.23 1375 |   -0.75 1577 |  Liberty
1096  Madison Naro              =  +0.93      294  |   +0.26 1339 |   +0.68  985 |   +6.56  946 |  UC Santa Barbara
1097  Jayda McNabb              =  +0.93      391  |   +0.49 1160 |   +0.43 1179 |   +2.06 1316 |  Air Force
1098  Mia Kalich                =  +0.93      295  |   +0.50 1152 |   +0.43 1182 |   -0.53 1555 |  Youngstown St.
1099  Erica Carr                =  +0.92      276  |   +0.80  933 |   +0.12 1495 |   -8.98 2243 |  Northwestern St.
1100  Keira Scott               =  +0.92      223  |   -0.27 1826 |   +1.20  589 |  +15.09  504 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Olivia Ostoni             =  +0.92      227  |   -0.22 1768 |   +1.14  621 |   -0.64 1564 |  La Salle
1102  Eleonora Villa            =  +0.92      384  |   -0.28 1831 |   +1.20  590 |   -2.95 1767 |  Washington St.
1103  Kennedy Harris            =  +0.92      265  |   +0.01 1552 |   +0.91  781 |  +13.28  584 |  West Virginia
1104  Kailyn Gilbert            =  +0.92      465  |   -0.22 1767 |   +1.14  623 |   +8.95  781 |  Texas A&M
1105  Hadley Thul               =  +0.92      306  |   +1.53  524 |   -0.62 2218 |   -0.77 1578 |  South Dakota St.
1106  Amiyah Buchanan           =  +0.91      217  |   +0.65 1044 |   +0.26 1345 |   -4.48 1915 |  Southern Ind.
1107  Ja'Kyah Smith             =  +0.91      298  |   -0.28 1839 |   +1.19  594 |  +17.34  436 |  Tulane
1108  KaMyra Barber             =  +0.91      230  |   +0.29 1319 |   +0.62 1032 |   +4.51 1119 |  North Texas
1109  Carletta Bennett          =  +0.90      344  |   +0.84  908 |   +0.06 1558 |   -0.50 1551 |  Binghamton
1110  Laia Crespin Pastor       =  +0.90      348  |   +1.07  747 |   -0.17 1801 |   +5.73 1014 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Millie Pearson            =  +0.90      128  |   +0.63 1058 |   +0.28 1325 |   -8.78 2231 |  Morehead St.
1112  Caia Rose                 =  +0.90      214  |   -0.01 1568 |   +0.92  776 |  +18.80  384 |  Wisconsin
1113  Courtenay Lee             =  +0.90      110  |   -0.23 1783 |   +1.13  629 |   -9.38 2272 |  Southeast Mo. St.
1114  Ivona Djikanovic          =  +0.90      329  |   +0.96  808 |   -0.06 1691 |   +5.35 1049 |  St. Bonaventure
1115  Jasmyn Lott               =  +0.89      341  |   +1.20  693 |   -0.31 1931 |   -1.46 1638 |  UNLV
1116  Maliyah Meeks             =  +0.89      163  |   +0.76  951 |   +0.13 1491 |   -2.82 1757 |  Troy
1117  Aurelie Vanderstraeten    =  +0.89      236  |   +0.28 1320 |   +0.61 1043 |   +0.22 1490 |  Bowling Green
1118  Filippa Tilliander        =  +0.89      151  |   -0.85 2333 |   +1.74  333 |  +10.47  697 |  Oregon
1119  Kaelyn Hamilton           =  +0.89      341  |   +1.56  512 |   -0.67 2267 |   +7.30  880 |  Houston
1120  Elisabeth Aegisdottir     =  +0.89      224  |   +0.67 1026 |   +0.22 1384 |   -3.17 1788 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Princess Okafor Nweze     =  +0.88      173  |   +0.39 1236 |   +0.50 1119 |   -0.53 1556 |  CSUN
1122  Helen Holley              =  +0.88      208  |   +0.45 1188 |   +0.44 1175 |   -3.84 1844 |  Ball St.
1123  Laterria Green            =  +0.88      103  |   +0.09 1474 |   +0.79  887 |   +1.42 1373 |  Longwood
1124  Greta Ramon               =  +0.88      184  |   -0.27 1825 |   +1.15  613 |   +0.60 1453 |  North Ala.
1125  Kadidia Toure             =  +0.88      133  |   +1.19  700 |   -0.31 1932 |  +21.08  314 |  Wisconsin
1126  Helena Danielewicz        =  +0.87      250  |   +0.91  848 |   -0.04 1650 |   +7.45  874 |  Wake Forest
1127  Sophia Askew-Goncalves    =  +0.87      115  |   +0.74  972 |   +0.13 1488 |  -10.99 2386 |  Grambling
1128  Tamya Smith               =  +0.86      238  |   +1.80  419 |   -0.93 2526 |   +3.84 1171 |  Memphis
1129  Piper Engelby             =  +0.86      330  |   -0.36 1911 |   +1.22  572 |   +6.26  972 |  NJIT
1130  Evie Bruce                =  +0.86      150  |   +0.73  975 |   +0.13 1489 |  +10.85  675 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Evyn Carrier              =  +0.86      190  |   +1.38  605 |   -0.52 2131 |   +9.95  723 |  UIC
1132  Bailey Tabeling           =  +0.86      288  |   +0.76  954 |   +0.10 1523 |   -0.96 1597 |  Ohio
1133  Ava Card                  =  +0.85      236  |   +0.65 1052 |   +0.21 1397 |   +9.46  753 |  Chattanooga
1134  Kaemyn Bekemeier          =  +0.85      422  |   -0.66 2173 |   +1.51  421 |   +5.63 1024 |  Missouri St.
1135  Kirston Verhulst          =  +0.85      377  |   +0.70 1009 |   +0.15 1459 |   -0.20 1524 |  Middle Tenn.
1136  Beautiful Waheed          =  +0.84      250  |   -0.44 1978 |   +1.28  539 |   +9.70  739 |  Arkansas
1137  Denza Allen               =  +0.84      287  |   +1.11  731 |   -0.26 1893 |   -6.81 2092 |  Valparaiso
1138  Shariah Gailes            =  +0.84      265  |   +0.94  819 |   -0.10 1729 |   -0.97 1598 |  Canisius
1139  Gerda Raulusaityte        =  +0.84      273  |   +0.41 1219 |   +0.43 1178 |   +5.11 1070 |  Arizona
1140  Taya Ellis                =  +0.84      246  |   -0.29 1842 |   +1.12  632 |  +18.54  398 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Lilli Barnes              =  +0.84      347  |   +1.06  758 |   -0.22 1858 |   -3.56 1822 |  Ball St.
1142  Ajong Lual                =  +0.84      100  |   -0.02 1573 |   +0.86  831 |   +9.32  763 |  Sacramento St.
1143  Kendall Perry             =  +0.84      119  |   -0.07 1617 |   +0.91  788 |  +12.10  626 |  Georgetown
1144  Cerina Rolle              =  +0.84      422  |   +0.92  835 |   -0.09 1716 |   -1.81 1673 |  FGCU
1145  Danae Powell              =  +0.83      332  |   -1.33 2672 |   +2.16  195 |   +6.02  994 |  LMU (CA)
1146  Marina Radocaj            =  +0.83      175  |   -0.32 1872 |   +1.15  615 |   +1.50 1364 |  Pacific
1147  Ellie McDermid            =  +0.83      445  |   -0.68 2185 |   +1.51  419 |   -1.28 1623 |  Bradley
1148  Nataliyah Gray            =  +0.83      223  |   +0.10 1463 |   +0.73  948 |  +14.74  516 |  Tulane
1149  Cail Jahnke               =  +0.83      109  |   -0.18 1732 |   +1.00  718 |  +18.33  405 |  Colorado
1150  Bailey Hape               =  +0.83      161  |   -0.05 1608 |   +0.88  818 |   -3.74 1831 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Mya Kone                  =  +0.82      428  |   -0.71 2218 |   +1.53  405 |   +0.67 1447 |  Middle Tenn.
1152  Aurora Almón              =  +0.82      126  |   -0.17 1720 |   +0.98  734 |  +15.60  487 |  Florida
1153  Casey Harter              =  +0.81      494  |   +2.24  285 |   -1.42 2817 |   +4.37 1129 |  Northwestern
1154  Pien Steenbergen          =  +0.81      209  |   -0.70 2201 |   +1.51  418 |   +8.09  832 |  Texas A&M
1155  Makena Christian          =  +0.81      179  |   +0.81  926 |   +0.00 1611 |  +23.86  242 |  Minnesota
1156  Hilary Behrens            =  +0.81      129  |   +1.82  413 |   -1.01 2581 |   +0.64 1450 |  South Dakota St.
1157  Erin Condron              =  +0.81      313  |   +0.17 1399 |   +0.63 1020 |   +0.94 1415 |  UC San Diego
1158  Awa Fane                  =  +0.80      173  |   -0.63 2144 |   +1.43  455 |   +5.46 1039 |  Stony Brook
1159  Lexi Carlsen              =  +0.80      284  |   +1.19  699 |   -0.39 2004 |   -0.43 1548 |  Drake
1160  Ashleigh Connor           =  +0.80      352  |   +0.50 1158 |   +0.30 1296 |  +10.44  701 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Zoe Shaw                  =  +0.80      120  |   +0.54 1120 |   +0.26 1346 |  +13.24  586 |  UC Santa Barbara
1162  Ann Zachariah             =  +0.80      272  |   +0.83  915 |   -0.03 1646 |   +8.66  801 |  VCU
1163  Yu Han Lin                =  +0.80      359  |   +0.83  914 |   -0.03 1648 |   +2.50 1284 |  Marquette
1164  Evelyn McKnight           =  +0.80      290  |   +0.47 1176 |   +0.33 1270 |   -1.70 1664 |  Youngstown St.
1165  Ritorya Tamilo            =  +0.79      316  |   -0.13 1678 |   +0.92  770 |   -4.22 1882 |  Hawaii
1166  Deborah Davenport         =  +0.79      152  |   -1.01 2452 |   +1.80  311 |  +18.38  403 |  Arizona St.
1167  Gabbie Grooms             =  +0.79      303  |   +0.03 1528 |   +0.75  925 |   +8.63  802 |  Chattanooga
1168  Amanda Muse               =  +0.78      119  |   +0.54 1125 |   +0.24 1357 |  +17.24  442 |  UCLA
1169  Stella Sakalas            =  +0.78      116  |   +0.99  795 |   -0.21 1842 |  +18.88  380 |  BYU
1170  Yahmani McKayle           =  +0.78      410  |   +0.13 1445 |   +0.65 1003 |   +2.14 1309 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Sharnecce Currie-Jelks    =  +0.77      390  |   +1.59  496 |   -0.82 2407 |  +10.16  713 |  Murray St.
1172  Juliana Rodger            =  +0.77      199  |   +1.41  591 |   -0.64 2241 |   -2.81 1754 |  Morehead St.
1173  Rylie Hite                =  +0.77      234  |   +0.85  897 |   -0.08 1702 |   -0.11 1515 |  East Carolina
1174  Brilee Price              =  +0.77      198  |   -0.45 1990 |   +1.22  573 |   +4.99 1083 |  Austin Peay
1175  Angela Williams           =  +0.77      281  |   +0.30 1306 |   +0.47 1147 |   +5.35 1048 |  UMBC
1176  Macey Fegan               =  +0.77      333  |   +1.10  732 |   -0.34 1945 |   -6.14 2051 |  Akron
1177  Cori Allen                =  +0.77      260  |   +0.84  902 |   -0.08 1701 |   +7.03  909 |  Dayton
1178  Kyra Anderson             =  +0.77      300  |   +0.75  965 |   +0.02 1599 |  +16.78  455 |  Texas St.
1179  Seleh Harmon              =  +0.77      307  |   +1.17  708 |   -0.41 2022 |   +4.98 1085 |  Pepperdine
1180  Reagan Jackson            =  +0.77      237  |   -0.12 1676 |   +0.89  803 |   +5.15 1065 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Angelina Nice             =  +0.77      334  |   -1.23 2620 |   +2.00  251 |   -6.26 2056 |  Radford
1182  Emerie Bohanon            =  +0.76      138  |   +0.82  918 |   -0.06 1678 |   +4.54 1115 |  Central Ark.
1183  Crislyn Rose              =  +0.76      458  |   +1.66  471 |   -0.89 2492 |   +0.32 1481 |  Arkansas St.
1184  Samara Morrow             =  +0.76      175  |   +1.38  606 |   -0.61 2216 |  +13.48  572 |  Abilene Christian
1185  Ari Woodard               =  +0.75      290  |   +0.87  884 |   -0.11 1740 |   +2.29 1302 |  Seton Hall
1186  Brianna Mead              =  +0.75      277  |   +1.09  737 |   -0.34 1948 |   -3.29 1797 |  North Florida
1187  Aili Tanke                =  +0.75      383  |   +0.41 1221 |   +0.35 1255 |   -5.88 2030 |  Nevada
1188  Trinity Rowe              =  +0.74      331  |   +1.43  578 |   -0.69 2278 |   -0.37 1540 |  Western Ky.
1189  Reese Zemitis             =  +0.74      351  |   +1.17  711 |   -0.43 2047 |   -1.12 1611 |  Bucknell
1190  Kearra Jones              =  +0.74      248  |   -0.39 1942 |   +1.13  630 |   -0.44 1549 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Alli Robertson            =  +0.74      113  |   +0.96  812 |   -0.22 1857 |   -0.72 1574 |  Southern Ind.
1192  Maddy Potts               =  +0.73      215  |   -0.10 1643 |   +0.83  854 |   -2.41 1717 |  Saint Joseph's
1193  Layla Hays                =  +0.73      107  |   -0.39 1940 |   +1.12  634 |  +22.46  278 |  Iowa
1194  Tristan Rickenbacker      =  +0.73      170  |   +0.51 1141 |   +0.21 1390 |   +0.34 1477 |  East Carolina
1195  Amya Moody                =  +0.72      117  |   +0.59 1089 |   +0.13 1481 |   -0.39 1545 |  CSUN
1196  Olivia Fleming            =  +0.72      301  |   -0.05 1604 |   +0.77  908 |   -1.08 1606 |  Lehigh
1197  Zachara Perkins           =  +0.72      429  |   +0.93  831 |   -0.21 1844 |  +16.67  458 |  Rutgers
1198  Jaelynn Scott             =  +0.72      104  |   -0.02 1574 |   +0.73  942 |  +20.37  335 |  Tulsa
1199  J'Adore Young             =  +0.71      376  |   +1.02  780 |   -0.30 1923 |   -4.53 1920 |  Providence
1200  Julia Karpell             =  +0.71      202  |   +0.51 1142 |   +0.20 1406 |   +5.80 1009 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Kaylee Yarbrough          =  +0.71      294  |   +0.48 1170 |   +0.23 1370 |   -5.21 1973 |  Samford
1202  Jordyn DeVaughn           =  +0.71      302  |   +0.63 1056 |   +0.08 1541 |   +2.80 1258 |  Air Force
1203  Aolani Woldai             =  +0.71      267  |   -0.81 2301 |   +1.52  409 |   +3.56 1200 |  UTEP
1204  Sophia Loden              =  +0.71      297  |   +1.08  743 |   -0.37 1989 |   -4.96 1951 |  Southern Ind.
1205  Anna Foley                =  +0.70      222  |   +0.28 1321 |   +0.43 1183 |   +1.09 1405 |  Villanova
1206  Meredith Tippner          =  +0.70      338  |   -0.47 2012 |   +1.17  602 |   +7.00  912 |  High Point
1207  Believe Tshibangu         =  +0.70      207  |   +0.25 1345 |   +0.45 1163 |   -6.15 2052 |  Eastern Mich.
1208  Lia Anderson              =  +0.69      147  |   +0.13 1443 |   +0.57 1075 |   +5.13 1066 |  Ga. Southern
1209  Sofia Alonso              =  +0.69      383  |   +2.49  234 |   -1.80 2959 |   +5.94 1001 |  California Baptist
1210  Angela Carroll            =  +0.69      261  |   +0.89  866 |   -0.20 1825 |   +1.71 1347 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Samantha Serrano          =  +0.68      214  |   -0.23 1779 |   +0.92  778 |   -0.80 1583 |  East Texas A&M
1212  Maren Westin              =  +0.68      126  |   +0.19 1385 |   +0.49 1123 |   +7.76  858 |  Green Bay
1213  Angelina Hodgens          =  +0.68      112  |   -0.42 1962 |   +1.10  654 |   -6.65 2081 |  Sacred Heart
1214  Felicia Jacobs            =  +0.67      208  |   -1.16 2566 |   +1.83  300 |   +3.89 1165 |  Hofstra
1215  Sumayah Sugapong          =  +0.67      375  |   +0.78  944 |   -0.11 1734 |   +6.24  975 |  Arizona
1216  Eva Levingston            =  +0.67      220  |   +0.85  898 |   -0.18 1809 |   -1.66 1657 |  Robert Morris
1217  Carmen Morales Romero     =  +0.67      243  |   +1.15  717 |   -0.48 2102 |   +8.12  828 |  Southern Ill.
1218  Jocelyn Schiller          =  +0.67      323  |   +0.75  960 |   -0.08 1714 |   -0.35 1537 |  North Dakota St.
1219  Jayla McClinton           =  +0.67      225  |   +1.39  598 |   -0.72 2306 |   -1.24 1621 |  SIUE
1220  Vanessa Harris            =  +0.66      403  |   +0.66 1040 |   +0.01 1606 |  +11.47  650 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Jaeda Murphy              =  +0.66      319  |   -0.03 1590 |   +0.70  969 |   -3.42 1811 |  Milwaukee
1222  Shamira Morton            =  +0.66      175  |   +0.91  841 |   -0.25 1880 |   +2.63 1272 |  Seton Hall
1223  Emma Zuccon               =  +0.66      220  |   +0.71  999 |   -0.05 1674 |   -4.48 1914 |  UAlbany
1224  Kennedy Umeh              =  +0.66      144  |   -0.17 1729 |   +0.83  853 |   -5.62 2009 |  Stanford
1225  Sammie Wagner             =  +0.66      293  |   +1.49  540 |   -0.83 2429 |   +2.74 1261 |  San Diego
1226  Soma Okolo                =  +0.66      125  |   +0.85  895 |   -0.20 1828 |  +21.42  302 |  Miami (FL)
1227  Kejia Ran                 =  +0.65      220  |   +0.53 1129 |   +0.12 1496 |   +5.33 1051 |  Xavier
1228  Olivia Moore              =  +0.65      231  |   +0.94  822 |   -0.29 1914 |  -10.90 2373 |  Northern Ariz.
1229  Amourie Porter            =  +0.65      328  |   +0.64 1055 |   +0.01 1601 |   +8.81  795 |  South Fla.
1230  Francesca Baldassarre     =  +0.65      128  |   +0.23 1360 |   +0.42 1186 |  +23.77  245 |  Virginia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Jania Akins               =  +0.65      138  |   -0.08 1624 |   +0.72  949 |   -2.26 1708 |  Canisius
1232  PATIENCE JOHN             =  +0.63      123  |   +0.21 1375 |   +0.43 1181 |  -12.07 2458 |  UMES
1233  Luna Ueda                 =  +0.63      398  |   -0.12 1674 |   +0.75  928 |   +3.98 1156 |  Eastern Ky.
1234  Larissa Hubbard           =  +0.62      143  |   -1.37 2694 |   +1.99  255 |   +5.07 1075 |  Lamar University
1235  Samira Khalil             =  +0.62      122  |   +1.90  392 |   -1.28 2750 |   +3.28 1220 |  Elon
1236  Tina Njike                =  +0.62      320  |   -0.02 1576 |   +0.64 1013 |   +5.22 1058 |  Penn
1237  Mahliya Wilson            =  +0.62      106  |   +0.21 1376 |   +0.41 1196 |   +1.08 1406 |  Seattle U
1238  Madisyn Jordan            =  +0.62      183  |   -0.49 2026 |   +1.11  649 |   +6.67  937 |  Wake Forest
1239  Jasmine Timmerson         =  +0.62      190  |   -0.30 1859 |   +0.92  775 |   +3.96 1158 |  Davidson
1240  Kimmie Hicks              =  +0.61      162  |   +0.54 1121 |   +0.08 1547 |  +10.45  700 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Avory DeCoite             =  +0.61      122  |   +0.14 1422 |   +0.47 1148 |   -0.83 1587 |  Montana
1242  Elizabeth Gentry          =  +0.61      285  |   -1.31 2662 |   +1.92  274 |   +1.43 1372 |  Utah Valley
1243  Lauren Bailey             =  +0.61      166  |   -0.87 2343 |   +1.48  435 |  +11.97  629 |  Furman
1244  Ilse de Vries             =  +0.61      178  |   +0.37 1255 |   +0.24 1362 |   -3.33 1802 |  Stanford
1245  Morgan Hawkins            =  +0.61      222  |   +0.39 1231 |   +0.22 1385 |  -12.55 2482 |  Northern Ariz.
1246  Zuri Ransom               =  +0.61      272  |   -0.17 1726 |   +0.78  900 |   +0.28 1484 |  Western Mich.
1247  Sarah Miller              =  +0.60      210  |   -0.47 2007 |   +1.07  665 |   +3.74 1180 |  UC Irvine
1248  Charlotte Tuhy            =  +0.60      134  |   +0.47 1173 |   +0.13 1483 |   -3.12 1782 |  Stanford
1249  Daisia Mitchell           =  +0.60      268  |   -1.42 2720 |   +2.03  242 |   -2.22 1703 |  App State
1250  Madison Howard            =  +0.60      210  |   +1.42  585 |   -0.82 2409 |   +8.41  811 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Whitney Hart              =  +0.60      260  |   +0.47 1175 |   +0.13 1480 |   +5.68 1017 |  Southern Miss.
1252  Zoe Stewart               =  +0.60      474  |   +0.86  893 |   -0.26 1886 |   -2.00 1686 |  Howard
1253  Kylie Ray                 =  +0.60      467  |   +0.92  836 |   -0.33 1941 |   +2.43 1291 |  San Diego
1254  Belle Ratliff             =  +0.59      228  |   +0.10 1465 |   +0.50 1121 |   -4.37 1900 |  North Florida
1255  Emilie Bessell            =  +0.59      320  |   +0.50 1153 |   +0.09 1533 |   +3.48 1205 |  Davidson
1256  Marta Forsline            =  +0.59      334  |   +0.45 1185 |   +0.14 1476 |   -1.16 1614 |  UC Davis
1257  Shy Hawkins               =  +0.58      112  |   -0.78 2271 |   +1.36  491 |  +17.13  447 |  Syracuse
1258  Kylee Hunt                =  +0.58      355  |   -0.60 2122 |   +1.18  601 |   -6.65 2080 |  ULM
1259  Kaitlin Cassidy           =  +0.58      190  |   +0.31 1302 |   +0.27 1330 |   -2.30 1711 |  SIUE
1260  Reagan Wilson             =  +0.58      185  |   +0.79  937 |   -0.22 1853 |   +3.64 1191 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Karolina Padilla          =  +0.57      227  |   -0.63 2145 |   +1.20  583 |   -5.41 1997 |  Denver
1262  Makayla Jackson           =  +0.57      420  |   -0.49 2027 |   +1.07  671 |   -3.37 1806 |  Detroit Mercy
1263  Mary-Kate Tshibuabua      =  +0.57      294  |   +1.09  738 |   -0.52 2129 |   +6.00  996 |  George Mason
1264  Isaline Alexander         =  +0.57      142  |   +0.58 1095 |   -0.01 1630 |  +23.37  255 |  Michigan St.
1265  Bailey Barnhard           =  +0.57      370  |   +0.38 1242 |   +0.19 1419 |   +3.74 1181 |  San Diego St.
1266  Claudia Acin              =  +0.57      164  |   +2.03  347 |   -1.47 2842 |   -3.16 1787 |  Liberty
1267  Chauncey Andersen         =  +0.57      196  |   -0.34 1898 |   +0.91  782 |   +7.48  869 |  UC Santa Barbara
1268  Cambree Blackham          =  +0.56      325  |   -0.56 2087 |   +1.12  636 |   -0.15 1517 |  Utah Valley
1269  Emma Lizotte              =  +0.56      124  |   -0.25 1793 |   +0.81  871 |   +0.56 1456 |  Holy Cross
1270  Teagan Erickson           =  +0.56      141  |   +0.32 1292 |   +0.24 1365 |   +0.28 1483 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Olivia Kulyk              =  +0.56      239  |   -0.41 1955 |   +0.97  744 |   +4.91 1090 |  Fordham
1272  Akeelah Lafleur           =  +0.55      125  |   -0.21 1758 |   +0.77  919 |   +3.38 1208 |  Towson
1273  Naomy Zonzon-Huyghe       =  +0.55      192  |   -1.05 2491 |   +1.61  381 |   +5.17 1063 |  UC Santa Barbara
1274  Jacklynn Hosier           =  +0.55      327  |   +1.26  660 |   -0.72 2304 |   +2.69 1266 |  Vermont
1275  Isabella Wesley           =  +0.54      294  |   +0.38 1244 |   +0.17 1443 |   +0.03 1508 |  Brown
1276  Hanna Medina Kajevic      =  +0.54      201  |   -1.82 2929 |   +2.37  139 |   +3.37 1209 |  Cleveland St.
1277  Gabby Reynolds            =  +0.54      362  |   +1.12  730 |   -0.57 2184 |   +3.88 1167 |  George Washington
1278  Sophie Sene               =  +0.54      177  |   -0.00 1559 |   +0.55 1091 |  +11.69  639 |  Colorado St.
1279  Mallory Miller            =  +0.54      150  |   +0.72  987 |   -0.18 1814 |  +19.96  345 |  Florida
1280  Ayala Oren                =  +0.54      435  |   +0.17 1405 |   +0.37 1236 |   +4.80 1100 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Francesca Schiro          =  +0.54      363  |   +0.49 1166 |   +0.05 1571 |   +0.20 1494 |  Siena
1282  Olivia O'Meally           =  +0.53      123  |   -0.69 2199 |   +1.23  569 |   +6.49  955 |  NJIT
1283  Carrington Jones          =  +0.53      320  |   +0.75  971 |   -0.21 1847 |  -14.25 2563 |  Southeast Mo. St.
1284  Terrayah McCoy            =  +0.53      250  |   +1.25  671 |   -0.72 2303 |   -3.81 1840 |  East Texas A&M
1285  Milana Nenadic            =  +0.53      108  |   +1.05  762 |   -0.52 2132 |   +0.72 1440 |  Seattle U
1286  Jordan Barnes             =  +0.53      111  |   +0.56 1112 |   -0.03 1645 |   +4.38 1128 |  Rider
1287  Addisen Mastriano         =  +0.53      107  |   +0.14 1423 |   +0.38 1226 |   -5.51 2001 |  Detroit Mercy
1288  Danika Galea              =  +0.53      106  |   +0.08 1479 |   +0.45 1162 |   -3.15 1785 |  Utah St.
1289  Indiah Hutchinson         =  +0.53      107  |   +0.53 1128 |   -0.01 1629 |   -0.71 1571 |  Howard
1290  Alli Zajac                =  +0.52      186  |   +1.56  508 |   -1.04 2611 |   -7.09 2109 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Eleecia Carter            =  +0.52      291  |   +1.05  761 |   -0.53 2140 |   +5.09 1072 |  UAB
1292  Natalie Ramsey            =  +0.52      124  |   +0.10 1470 |   +0.42 1185 |   +5.88 1004 |  South Dakota
1293  Grace Booth               =  +0.52      317  |   +1.05  763 |   -0.53 2147 |   +2.95 1240 |  USC Upstate
1294  Luisa Vydrova             =  +0.52      300  |   -0.37 1919 |   +0.89  806 |   +4.60 1110 |  Yale
1295  Grace Hintz               =  +0.52      258  |   +1.36  607 |   -0.85 2442 |   +0.17 1497 |  Weber St.
1296  Brittany Harshaw          =  +0.51      385  |   +0.98  797 |   -0.47 2085 |   +7.69  861 |  Kansas
1297  Janae Kent                =  +0.51      313  |   +0.61 1070 |   -0.10 1723 |   +5.06 1077 |  Texas A&M
1298  Winner Bartholomew        =  +0.51      264  |   +0.33 1283 |   +0.18 1430 |   +4.97 1086 |  Georgetown
1299  Miyah Verse               =  +0.51      372  |   +0.24 1350 |   +0.26 1341 |   +7.09  897 |  Texas A&M
1300  Alden Yergey              =  +0.50      192  |   +0.79  936 |   -0.29 1916 |   +7.97  843 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Eve Alexander             =  +0.50      181  |   -0.31 1862 |   +0.81  870 |   -0.89 1593 |  FGCU
1302  Princess Moody            =  +0.50      380  |   -1.66 2836 |   +2.16  194 |   -4.35 1896 |  Providence
1303  Erin Rodgers              =  +0.50      265  |   +0.76  953 |   -0.26 1892 |   +0.63 1452 |  Fla. Atlantic
1304  Nia Scott                 =  +0.50      339  |   -0.27 1823 |   +0.77  910 |   +6.94  921 |  Bryant
1305  Lev Feiman                =  +0.50      259  |   -0.18 1734 |   +0.68  984 |   +3.60 1197 |  UC San Diego
1306  Mikayla Werner            =  +0.49      312  |   -1.01 2448 |   +1.50  423 |   -0.87 1590 |  St. Thomas (MN)
1307  Journee Harris            =  +0.49      102  |   +0.15 1420 |   +0.35 1258 |   -5.22 1976 |  Southeast Mo. St.
1308  Aicha Bah                 =  +0.49      290  |   +0.37 1256 |   +0.13 1492 |   -3.09 1776 |  Washington St.
1309  Grace Mbugua              =  +0.49      143  |   +0.22 1365 |   +0.27 1329 |  +23.56  249 |  Louisville
1310  KK Brodie                 =  +0.49      269  |   -0.23 1781 |   +0.72  952 |   -7.60 2153 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Carmen Richardson         =  +0.49      290  |   -1.17 2571 |   +1.66  366 |   +4.55 1113 |  ETSU
1312  Marta Guilera             =  +0.49      246  |   -0.39 1935 |   +0.88  821 |   -2.82 1755 |  Winthrop
1313  Breauna Ware              =  +0.49      387  |   +0.34 1268 |   +0.14 1468 |   +4.18 1140 |  Wake Forest
1314  Jada Gay                  =  +0.49      237  |   -0.24 1785 |   +0.73  945 |   +7.17  889 |  Southern Miss.
1315  Caroline Mullins          =  +0.49      307  |   +0.96  801 |   -0.48 2095 |   -2.48 1725 |  Coastal Carolina
1316  Gabriela Escorial Ferrero =  +0.48      186  |   +0.45 1186 |   +0.03 1587 |   +2.53 1283 |  Seattle U
1317  Maja Uranker              =  +0.48      112  |   +0.42 1207 |   +0.06 1563 |  +22.29  280 |  Miami (FL)
1318  Janessa Kelley            =  +0.48      178  |   -0.14 1698 |   +0.62 1036 |  -14.04 2553 |  Alabama A&M
1319  Francie Morris            =  +0.47      279  |   +0.34 1271 |   +0.13 1479 |   -5.04 1957 |  Samford
1320  Cora Horvath              =  +0.47      297  |   +0.44 1196 |   +0.03 1588 |   -1.68 1660 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Anjanae Richardson        =  +0.47      316  |   +0.95  818 |   -0.48 2094 |   +2.93 1243 |  Memphis
1322  Tahira Muhammad           =  +0.47      183  |   +0.54 1124 |   -0.07 1696 |   +0.79 1431 |  Dartmouth
1323  Jordan Ode                =  +0.47      385  |   +1.17  709 |   -0.70 2293 |   +0.83 1427 |  Georgia Tech
1324  Dominique Nesland         =  +0.47      257  |   +1.67  465 |   -1.20 2707 |   -5.14 1965 |  Montana
1325  E'Zaria Adams             =  +0.46      235  |   +1.93  382 |   -1.46 2837 |   -3.94 1854 |  IU Indy
1326  Ofir Parpara              =  +0.46      121  |   +0.21 1369 |   +0.25 1352 |   -2.25 1707 |  Akron
1327  Channah Gannon            =  +0.46      185  |   -0.54 2078 |   +1.00  717 |   -6.26 2057 |  Southern Ind.
1328  Jayci Rath                =  +0.46      215  |   -0.26 1802 |   +0.71  955 |   +0.77 1433 |  St. Thomas (MN)
1329  Mauriana Hashemian-Orr    =  +0.46      107  |   -0.34 1893 |   +0.79  884 |   +8.81  794 |  UC Santa Barbara
1330  Alyvia McCorkle           =  +0.45      300  |   +0.71  990 |   -0.26 1895 |   +4.54 1114 |  Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Sophia Mindermann         =  +0.45      319  |   +0.51 1146 |   -0.06 1688 |   -1.95 1681 |  Pacific
1332  Diann Jackson             =  +0.45      198  |   +0.57 1104 |   -0.12 1756 |   -5.69 2014 |  Buffalo
1333  Jayla Hearp               =  +0.44      307  |   +0.61 1072 |   -0.17 1796 |   +0.68 1445 |  East Carolina
1334  Alisha Murray             =  +0.44      206  |   -0.86 2338 |   +1.30  529 |  -13.81 2543 |  Alabama A&M
1335  Brooklyn Hall             =  +0.44      297  |   +0.54 1123 |   -0.10 1724 |   +3.76 1178 |  Marquette
1336  Ashley Chea               =  +0.44      383  |   +1.74  435 |   -1.30 2762 |   +4.50 1120 |  Princeton
1337  Gabby Mundy               =  +0.44      180  |   +0.48 1171 |   -0.04 1655 |   -0.67 1569 |  Wofford
1338  Ines Zounia               =  +0.44      123  |   +0.71 1000 |   -0.27 1896 |   +3.24 1226 |  Grand Canyon
1339  N'na Konate               =  +0.44      171  |   +0.16 1411 |   +0.28 1320 |   +5.76 1012 |  George Washington
1340  Aubrey Hishaw             =  +0.44      218  |   -0.78 2270 |   +1.21  577 |   -7.06 2106 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Emmie Streams-Stevens     =  +0.44      258  |   +0.84  903 |   -0.41 2025 |   -8.67 2227 |  Maine
1342  Nila Giraud               =  +0.44      145  |   +0.32 1295 |   +0.12 1497 |   +5.50 1035 |  Siena
1343  Savannah Scott            =  +0.44      141  |   +0.57 1107 |   -0.13 1760 |   +6.76  931 |  Auburn
1344  Jacei Denley              =  +0.43      320  |   -0.35 1900 |   +0.78  892 |   -1.03 1603 |  Lamar University
1345  Tannika Leger-Walker      =  +0.43      112  |   +0.12 1451 |   +0.32 1288 |  -11.15 2400 |  Omaha
1346  Caroline Dotsey           =  +0.43      311  |   +0.02 1540 |   +0.41 1201 |   +1.73 1344 |  Massachusetts
1347  Chloe Emanga              =  +0.43      106  |   -1.05 2486 |   +1.48  434 |  +10.78  682 |  FIU
1348  Alexica Murphy            =  +0.43      265  |   +1.05  764 |   -0.62 2228 |   -3.53 1821 |  South Carolina St.
1349  Keiara Gregory            =  +0.42      112  |   -0.71 2220 |   +1.14  627 |   +3.78 1177 |  Bethune-Cookman
1350  Hailee Swain              =  +0.42      396  |   +0.21 1371 |   +0.21 1388 |   -3.60 1824 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Molly Ladwig              =  +0.42      229  |   -0.57 2102 |   +1.00  722 |   +9.42  756 |  Arizona
1352  Kamryn Doty               =  +0.42      311  |   -0.37 1924 |   +0.79  885 |   +2.67 1269 |  Elon
1353  Khloe Ford                =  +0.41      343  |   +1.42  583 |   -1.01 2583 |   +6.97  918 |  Missouri
1354  Bella Hasan               =  +0.41      208  |   +0.50 1157 |   -0.08 1713 |   -1.23 1620 |  Southern Utah
1355  Addy Horsley              =  +0.41      199  |   +0.57 1105 |   -0.15 1783 |   -4.26 1884 |  Utah St.
1356  Damara Allen              =  +0.41      246  |   -0.36 1907 |   +0.77  917 |   -2.58 1732 |  UTSA
1357  Mary Amoateng             =  +0.41      472  |   +0.23 1359 |   +0.18 1431 |   +5.37 1046 |  George Mason
1358  Melicia Nelson            =  +0.41      206  |   -0.17 1725 |   +0.58 1057 |   -1.83 1674 |  Southern Utah
1359  Tatum Woodson             =  +0.41      261  |   -0.57 2101 |   +0.98  733 |   -8.04 2188 |  Belmont
1360  Maayan Cohen              =  +0.41      285  |   +0.82  924 |   -0.41 2023 |   +3.36 1210 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Mikayla Johnson           =  +0.41      168  |   +0.61 1075 |   -0.20 1830 |  +10.46  699 |  UCF
1362  Zy Thompson               =  +0.41      191  |   +0.13 1433 |   +0.28 1324 |   +1.22 1390 |  McNeese
1363  Claire Fraser             =  +0.41      337  |   +1.14  722 |   -0.73 2318 |   +1.44 1371 |  Seattle U
1364  Madison Roman             =  +0.41      387  |   +0.23 1355 |   +0.18 1437 |   +0.07 1504 |  UAlbany
1365  Mikaia Litza              =  +0.40      547  |   +1.66  470 |   -1.26 2747 |   +3.13 1231 |  DePaul
1366  Blayke Brackens           =  +0.40      180  |   -0.82 2306 |   +1.21  575 |   -1.22 1619 |  East Texas A&M
1367  Wilma Tuomi               =  +0.40      324  |   -0.37 1921 |   +0.77  913 |   +2.98 1239 |  Iona
1368  Alexandra Eschmeyer       =  +0.40      381  |   +0.07 1490 |   +0.33 1272 |   -6.11 2049 |  Stanford
1369  Shorna Preston            =  +0.39      115  |   -1.21 2598 |   +1.60  383 |   +5.98  998 |  FIU
1370  Viki Matulevicius         =  +0.39      152  |   +0.29 1314 |   +0.10 1512 |   +0.21 1491 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Maria Burliga             =  +0.39      317  |   -0.06 1614 |   +0.46 1156 |   +6.49  954 |  San Francisco
1372  Marisa Chapman            =  +0.39      292  |   -1.01 2450 |   +1.40  468 |   +4.17 1142 |  Yale
1373  Anna Kunzwiler            =  +0.39      226  |   -0.10 1653 |   +0.49 1126 |   -1.56 1646 |  Bucknell
1374  Cate MacDonald            =  +0.39      334  |   +0.75  959 |   -0.36 1975 |   -1.78 1672 |  Dartmouth
1375  Amit Arieli               =  +0.39      201  |   +0.82  920 |   -0.43 2052 |   -7.97 2182 |  Campbell
1376  Ava Raymond               =  +0.39      253  |   +0.38 1246 |   +0.01 1604 |   +0.94 1416 |  UT Arlington
1377  Mary Carden               =  +0.39      112  |   -0.10 1652 |   +0.49 1130 |   +1.35 1376 |  Cincinnati
1378  Dakota Nap                =  +0.39      209  |   -0.40 1943 |   +0.78  896 |   +0.97 1413 |  Weber St.
1379  Mia Moore                 =  +0.38      260  |   -0.96 2414 |   +1.34  499 |   -3.19 1791 |  Queens (NC)
1380  Anaiah Jenkins            =  +0.38      159  |   +0.18 1393 |   +0.20 1409 |   -6.02 2038 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Ava Miles                 =  +0.38      143  |   +0.73  979 |   -0.35 1957 |  +24.94  213 |  Nebraska
1382  Abbie Boutilier           =  +0.38      264  |   -1.77 2901 |   +2.15  203 |  -12.89 2503 |  Eastern Ill.
1383  Ni'Kiah Chesterfield      =  +0.38      255  |   +1.02  776 |   -0.65 2249 |   +6.12  988 |  Marshall
1384  Avery Waddington          =  +0.37      282  |   +0.79  938 |   -0.42 2039 |   -6.53 2075 |  Montana
1385  Lizzie Holder             =  +0.37      234  |   +0.18 1392 |   +0.19 1418 |   -8.61 2223 |  Navy
1386  Deja Evans                =  +0.37      294  |   +0.29 1317 |   +0.09 1537 |   -2.09 1693 |  Saint Joseph's
1387  Kayla Greyvensteyn        =  +0.37      102  |   +1.04  769 |   -0.67 2265 |   -4.69 1936 |  American
1388  Jailynn Brill             =  +0.37      279  |   -0.13 1689 |   +0.50 1116 |   -2.04 1691 |  East Texas A&M
1389  Aubrie Kierscht           =  +0.37      216  |   -0.47 2003 |   +0.84  850 |   +5.00 1082 |  USC Upstate
1390  Peyton White              =  +0.37      127  |   -0.30 1855 |   +0.66  997 |   +0.77 1434 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Jaidyn Gunter             =  +0.36      145  |   -0.61 2130 |   +0.96  747 |   +6.19  981 |  Cincinnati
1392  Kate Wernli               =  +0.36      231  |   +0.40 1227 |   -0.04 1663 |   -3.21 1793 |  New Mexico
1393  Maeva GAUFFRENET          =  +0.36      203  |   +0.41 1215 |   -0.06 1683 |   +1.11 1402 |  Idaho St.
1394  Emmy Stout                =  +0.35      283  |   -0.34 1897 |   +0.70  973 |   -4.66 1933 |  Liberty
1395  Ava Sawi                  =  +0.35      199  |   -0.46 1997 |   +0.81  872 |   +8.60  804 |  Furman
1396  Caitlin Frost             =  +0.34      252  |   +0.57 1108 |   -0.22 1859 |   +2.85 1251 |  Stony Brook
1397  Anna Gooden               =  +0.34      309  |   +0.96  809 |   -0.62 2222 |   +6.47  956 |  Kansas
1398  Cortney Howell            =  +0.34      173  |   -0.10 1646 |   +0.44 1168 |   -3.37 1805 |  Manhattan
1399  Kaylah Thornton           =  +0.34      205  |   -0.27 1824 |   +0.62 1039 |   -9.66 2285 |  Akron
1400  Ella Ryan                 =  +0.34      144  |   -0.33 1889 |   +0.67  989 |  +18.52  399 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Meghan Gentile            =  +0.34      326  |   +0.70 1004 |   -0.36 1971 |   +0.80 1429 |  West Ga.
1402  Frances Ulysse            =  +0.34      252  |   +1.09  741 |   -0.75 2345 |   -0.61 1561 |  Delaware
1403  Shelby Bowman             =  +0.33      212  |   +0.11 1456 |   +0.22 1382 |   -5.60 2008 |  Western Ill.
1404  Ada Toribio               =  +0.33      419  |   +0.16 1414 |   +0.17 1441 |   +6.36  963 |  VCU
1405  Jorey Buwalda             =  +0.33      180  |   +0.51 1149 |   -0.18 1816 |   +3.79 1174 |  Green Bay
1406  Brecken Snotherly         =  +0.33      421  |   +0.71  995 |   -0.39 2001 |   +5.74 1013 |  High Point
1407  Caroline Lyles            =  +0.32      257  |   -0.45 1991 |   +0.77  906 |   -4.56 1921 |  Tarleton St.
1408  Peris Smith               =  +0.32      182  |   -0.02 1577 |   +0.34 1260 |   -8.48 2214 |  Campbell
1409  Madison Lepley            =  +0.32      149  |   -0.58 2109 |   +0.90  795 |   -1.49 1642 |  Purdue Fort Wayne
1410  Kenley McCarn             =  +0.32      400  |   +0.27 1328 |   +0.05 1574 |   -8.30 2206 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Shay Shippen              =  +0.32      206  |   +0.73  977 |   -0.41 2029 |   -5.62 2010 |  Montana
1412  Georgia Simonsen          =  +0.31      280  |   -0.86 2337 |   +1.17  605 |   -6.69 2083 |  Radford
1413  Tyonna Bailey             =  +0.31      465  |   +0.60 1082 |   -0.28 1906 |   +1.90 1326 |  Saint Louis
1414  Kaitlyn Duhon             =  +0.31      289  |   +1.12  727 |   -0.81 2398 |   +3.72 1182 |  Auburn
1415  Jahda Denis               =  +0.31      476  |   +1.64  474 |   -1.33 2779 |   +1.59 1358 |  Saint Louis
1416  Mia James                 =  +0.31      265  |   -0.01 1561 |   +0.32 1285 |   -4.43 1905 |  Col. of Charleston
1417  Markayla Holland          =  +0.31      418  |   -0.33 1880 |   +0.63 1019 |   -0.29 1532 |  Ga. Southern
1418  Josie Gilvin              =  +0.31      263  |   +0.10 1466 |   +0.21 1394 |   -1.58 1650 |  Western Ky.
1419  Jenna Villa               =  +0.31      373  |   +0.48 1169 |   -0.17 1806 |   +2.53 1282 |  Oregon St.
1420  Ari Mercado               =  +0.31      135  |   -0.52 2054 |   +0.83  857 |   +3.12 1233 |  William & Mary


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Charish Thompson          =  +0.31      231  |   -0.86 2341 |   +1.17  606 |   +1.04 1408 |  Charlotte
1422  Yanniah Boyd              =  +0.30      403  |   +0.83  912 |   -0.53 2137 |   -2.44 1720 |  Binghamton
1423  Ariella Henigan           =  +0.30      386  |   -0.21 1757 |   +0.51 1113 |   -3.39 1808 |  Howard
1424  Zeryhia Aokuso            =  +0.30      255  |   +0.70 1008 |   -0.40 2015 |   +1.24 1387 |  Gonzaga
1425  Madison Eddings           =  +0.29      170  |   -0.27 1821 |   +0.57 1077 |  -10.41 2341 |  Jackson St.
1426  Myka Perry                =  +0.29      297  |   -0.24 1790 |   +0.54 1094 |   -3.86 1846 |  SFA
1427  Vienna Murray             =  +0.29      111  |   +0.50 1150 |   -0.21 1846 |  +23.59  248 |  Oklahoma
1428  Teagan Mallegni           =  +0.29      313  |   +0.25 1342 |   +0.04 1584 |  +15.15  502 |  Wisconsin
1429  Rezia Castillo            =  +0.29      316  |   -0.59 2114 |   +0.88  819 |   -2.66 1740 |  East Texas A&M
1430  Miriam Diala              =  +0.28      128  |   +1.10  733 |   -0.82 2410 |   +1.87 1329 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Elyse MacDonough          =  +0.28      322  |   -0.21 1761 |   +0.50 1118 |   +4.16 1146 |  St. Bonaventure
1432  Channing Williams         =  +0.28      229  |   -0.48 2016 |   +0.77  918 |  -18.13 2746 |  Delaware St.
1433  NaTallia Urlacher         =  +0.28      251  |   -0.57 2099 |   +0.85  838 |   -9.41 2273 |  Saint Mary's (CA)
1434  JaKayla Thompson          =  +0.28      247  |   -1.62 2808 |   +1.90  284 |   -5.04 1958 |  Liberty
1435  Madison Huhn              =  +0.28      116  |   +0.65 1051 |   -0.37 1984 |  -12.60 2485 |  UTRGV
1436  Rayna Williams            =  +0.28      256  |   -1.48 2748 |   +1.75  330 |  -11.40 2414 |  A&M-Corpus Christi
1437  Alana Rouser              =  +0.27      175  |   +0.11 1458 |   +0.17 1444 |   +0.20 1492 |  Charlotte
1438  Brooke Suttle             =  +0.27      368  |   +0.64 1054 |   -0.36 1976 |   +5.01 1081 |  Penn
1439  Marta Moscarella          =  +0.27      169  |   +1.23  681 |   -0.96 2537 |   +5.45 1041 |  Xavier
1440  Julia Leach               =  +0.27      253  |   -1.11 2535 |   +1.38  484 |   +1.11 1403 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Mary Carter               =  +0.26      429  |   +0.82  921 |   -0.55 2162 |   +5.02 1080 |  Wake Forest
1442  Nuria Mucongo             =  +0.26      160  |   -0.71 2215 |   +0.97  740 |  -10.96 2382 |  ULM
1443  Simone Pelish             =  +0.26      241  |   +0.85  894 |   -0.59 2196 |   +1.33 1378 |  Villanova
1444  Aniyah Ruddock            =  +0.26      286  |   +0.65 1049 |   -0.39 2003 |   +0.44 1468 |  Arkansas St.
1445  Kayla Jones               =  +0.26      340  |   +0.26 1338 |   +0.00 1614 |   +5.08 1074 |  LMU (CA)
1446  Jaidyn Harper             =  +0.25      132  |   -0.01 1565 |   +0.27 1336 |   +5.28 1055 |  ETSU
1447  Amiya Moses               =  +0.25      229  |   -0.49 2024 |   +0.74  935 |   -4.19 1876 |  La Salle
1448  Isabel Joao               =  +0.25      321  |   -0.91 2373 |   +1.16  607 |   +1.35 1377 |  UTEP
1449  Anisa Akinola             =  +0.25      272  |   -1.76 2898 |   +2.00  250 |   -1.76 1670 |  Queens (NC)
1450  Jordyn Hollawell          =  +0.25      102  |   -0.57 2096 |   +0.81  869 |   -5.18 1969 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Shakara McCline           =  +0.24      257  |   -0.22 1766 |   +0.46 1153 |   +5.99  997 |  Southern Ill.
1452  Rebecca Osei-Owusu        =  +0.24      316  |   +0.27 1330 |   -0.03 1643 |   -7.13 2111 |  FDU
1453  Eva Wilkerson             =  +0.24      260  |   -0.54 2077 |   +0.78  894 |   -0.39 1544 |  Towson
1454  Jada Hunter               =  +0.24      291  |   -1.08 2508 |   +1.32  512 |  +10.50  695 |  Fresno St.
1455  Angel Jones               =  +0.24      313  |   -1.02 2463 |   +1.26  549 |   +1.62 1353 |  Hofstra
1456  Jalayah Ingram            =  +0.24      192  |   +1.21  689 |   -0.98 2553 |   +9.62  744 |  Texas Tech
1457  Caitie Gingras            =  +0.24      152  |   -0.16 1714 |   +0.40 1212 |   +4.73 1105 |  Eastern Wash.
1458  Sienna Wolfe              =  +0.23      179  |   +0.70 1002 |   -0.47 2090 |   -5.15 1966 |  Wofford
1459  Kamille Brown             =  +0.23      269  |   +0.91  845 |   -0.68 2275 |   -1.64 1654 |  Western Ky.
1460  Isabella Casey            =  +0.23      233  |   +0.96  802 |   -0.74 2326 |   +0.70 1441 |  Bucknell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Sydney Mobley             =  +0.22      196  |   -0.09 1638 |   +0.31 1289 |  +16.44  462 |  Ohio St.
1462  Alexis Leyva              =  +0.22      355  |   -1.04 2473 |   +1.26  553 |   -1.67 1659 |  Wichita St.
1463  Kassidy Thompson          =  +0.22      244  |   -0.56 2094 |   +0.78  895 |   +4.86 1095 |  New Hampshire
1464  Morgan Sieper             =  +0.22      320  |   +0.01 1548 |   +0.20 1401 |   -2.00 1684 |  Tennessee Tech
1465  Isabella Miljkovic        =  +0.22      114  |   +0.38 1248 |   -0.16 1788 |   +0.77 1435 |  Western Mich.
1466  Whitney Stafford          =  +0.21      342  |   +0.45 1183 |   -0.24 1867 |  -11.93 2450 |  Kent St.
1467  Holland Harris            =  +0.21      148  |   -0.52 2058 |   +0.73  939 |  +12.10  625 |  Clemson
1468  Timberlynn Yeast          =  +0.21      103  |   +0.66 1037 |   -0.45 2064 |   +2.31 1300 |  Robert Morris
1469  Chaney Spencer            =  +0.21      222  |   +0.03 1538 |   +0.18 1434 |  +10.84  677 |  Texas A&M
1470  Ruke Ogbevire             =  +0.20      119  |   +0.27 1326 |   -0.07 1700 |   -1.49 1643 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Jahzara Green             =  +0.20       99  |   -0.82 2307 |   +1.01  707 |   -4.57 1925 |  Saint Joseph's
1472  Spela Brecelj             =  +0.20      310  |   +0.23 1353 |   -0.04 1652 |   +6.08  990 |  California Baptist
1473  Olivia Brown              =  +0.20      312  |   +0.59 1090 |   -0.39 2008 |  -15.00 2608 |  Wright St.
1474  Mia Hammonds              =  +0.19      296  |   -0.92 2374 |   +1.11  647 |   -3.95 1856 |  UTSA
1475  Sania Richardson          =  +0.19      326  |   -0.38 1933 |   +0.58 1066 |   +4.84 1097 |  Auburn
1476  Ramiah Augurson           =  +0.19      258  |   -1.25 2633 |   +1.44  447 |   +6.59  943 |  Southern Miss.
1477  Maggie Cavanaugh          =  +0.19      408  |   -0.51 2044 |   +0.70  971 |   +3.94 1160 |  New Hampshire
1478  Julia Wilson              =  +0.19      120  |   +1.30  644 |   -1.12 2654 |   +4.34 1133 |  Gonzaga
1479  Morgan Maldonado          =  +0.18      321  |   +0.82  916 |   -0.64 2247 |   +5.12 1067 |  Boise St.
1480  Jada Kennedy              =  +0.18      167  |   +1.50  539 |   -1.32 2773 |   +7.15  893 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Aleah Snead               =  +0.17      299  |   +0.16 1407 |   +0.01 1605 |   -1.92 1678 |  Saint Joseph's
1482  Aliyah Duval              =  +0.17      182  |   +0.08 1477 |   +0.09 1530 |  -10.62 2352 |  Oral Roberts
1483  Joy Madison-Key           =  +0.17      294  |   -0.61 2136 |   +0.78  898 |  +11.45  652 |  Louisiana Tech
1484  Kameryn Dorsey            =  +0.17      259  |   -0.32 1878 |   +0.49 1131 |   -0.79 1581 |  Binghamton
1485  Imani Daniel              =  +0.16      326  |   +0.23 1358 |   -0.06 1689 |   -1.88 1675 |  Louisiana
1486  Torin Rogers              =  +0.16      299  |   -0.58 2107 |   +0.75  930 |   -5.18 1970 |  App State
1487  Jorah Eppley              =  +0.16      325  |   +0.95  815 |   -0.78 2376 |  -12.16 2463 |  Stetson
1488  Isla Juffermans           =  +0.16      257  |   -0.02 1583 |   +0.19 1425 |   -4.45 1909 |  Col. of Charleston
1489  Mar'Cyah Willis           =  +0.16      136  |   +0.16 1408 |   -0.00 1621 |   -4.26 1885 |  Sam Houston
1490  Amaya Redd                =  +0.16      232  |   -0.96 2417 |   +1.13  631 |   +1.90 1325 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Taia McMechan             =  +0.16      216  |   +0.07 1491 |   +0.09 1527 |   -1.02 1600 |  Sacred Heart
1492  Rubi Gray                 =  +0.16      283  |   -0.98 2427 |   +1.14  619 |  +11.91  630 |  Fresno St.
1493  Elizabeth Archer          =  +0.16      186  |   +0.85  896 |   -0.69 2286 |   -7.39 2133 |  American
1494  Emma Zuniga               =  +0.15      277  |   +1.13  724 |   -0.97 2552 |  -14.41 2573 |  Portland St.
1495  Mari Miller               =  +0.15      102  |   -0.40 1946 |   +0.55 1087 |   +4.98 1084 |  UAB
1496  Paula Tirado              =  +0.15      116  |   -0.33 1888 |   +0.48 1134 |   +6.30  967 |  San Francisco
1497  KLEIGHONNA.GRABLE         =  +0.15      131  |   -1.25 2627 |   +1.40  472 |   -7.00 2103 |  South Carolina St.
1498  Aliyah Green              =  +0.15      156  |   -0.43 1968 |   +0.57 1072 |   -8.65 2225 |  North Dakota
1499  Jayla Constant            =  +0.14      308  |   -0.01 1566 |   +0.15 1464 |   -3.41 1810 |  UNLV
1500  Chloe Oliver              =  +0.13      304  |   +1.54  519 |   -1.40 2807 |   -0.32 1536 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Ciniya Moore              =  +0.13      287  |   +0.96  805 |   -0.83 2427 |   +4.35 1131 |  Yale
1502  Amani Jenkins             =  +0.13      107  |   -0.53 2068 |   +0.66  999 |  +19.89  346 |  Virginia Tech
1503  Maria Messling            =  +0.13      214  |   +0.05 1509 |   +0.08 1546 |   -4.80 1942 |  Western Ill.
1504  Charia Smith              =  +0.13      420  |   +1.44  573 |   -1.31 2767 |   -1.04 1604 |  Bradley
1505  Aroa Mangas               =  +0.13      124  |   -0.36 1912 |   +0.49 1133 |   -9.28 2263 |  South Alabama
1506  Mackenzie Wright-Rawls    =  +0.12      258  |   -0.76 2254 |   +0.88  815 |   +5.21 1059 |  NJIT
1507  Aliya McIver              =  +0.12      324  |   -0.45 1992 |   +0.57 1070 |   +1.56 1360 |  Rider
1508  Hannah Robbins            =  +0.12      264  |   -0.08 1623 |   +0.20 1408 |   -0.52 1554 |  Weber St.
1509  Kennedy Langham           =  +0.12      229  |   -1.13 2555 |   +1.25  557 |   -0.81 1585 |  Southern Miss.
1510  Kyndal Graham             =  +0.12      211  |   -0.15 1702 |   +0.27 1332 |   +2.18 1306 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Oralye Kiefer             =  +0.12      291  |   -0.22 1770 |   +0.34 1259 |   -3.16 1786 |  Sacred Heart
1512  Aspen Caldwell            =  +0.12      381  |   -0.16 1718 |   +0.28 1319 |   +0.14 1500 |  Idaho St.
1513  Kimora Jenkins            =  +0.12      105  |   +0.17 1397 |   -0.06 1684 |   -2.91 1765 |  Mercer
1514  Cherie Spencer            =  +0.12      302  |   -0.39 1941 |   +0.51 1112 |   +2.26 1304 |  North Texas
1515  Jayden McBride            =  +0.12      201  |   +0.60 1083 |   -0.48 2098 |   -3.94 1855 |  App State
1516  Bailey Timmons            =  +0.11      278  |   -0.38 1926 |   +0.49 1129 |   -1.93 1679 |  Louisiana
1517  Ema Rychtecka             =  +0.11      203  |   +0.86  888 |   -0.75 2341 |   -1.59 1652 |  Delaware
1518  Mya Nicholson             =  +0.11      251  |   -0.74 2235 |   +0.84  844 |   -8.36 2211 |  UNI
1519  Aniyah Riddell            =  +0.11      134  |   +0.51 1143 |   -0.41 2026 |   +8.07  835 |  Idaho
1520  Kya Smith                 =  +0.11      297  |   -0.18 1733 |   +0.28 1317 |   +1.64 1351 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Ally Timm                 =  +0.10      455  |   +0.69 1012 |   -0.60 2200 |   +3.26 1223 |  DePaul
1522  Ada Anamekwe              =  +0.10      233  |   -0.68 2190 |   +0.78  897 |   +0.54 1458 |  Mercer
1523  My'Asia Young             =  +0.10      226  |   -0.10 1655 |   +0.20 1403 |   +6.65  940 |  Western Caro.
1524  Vera Söderblom            =  +0.10      209  |   -0.14 1697 |   +0.24 1368 |   +1.62 1355 |  USC Upstate
1525  Kate Holmquist            =  +0.10      125  |   -0.76 2257 |   +0.86  829 |   -5.29 1982 |  Montana
1526  Elli Porter               =  +0.09      104  |   -0.15 1705 |   +0.24 1359 |   -7.50 2140 |  Wofford
1527  Olivia Downs              =  +0.09      281  |   -0.21 1753 |   +0.30 1307 |   +3.19 1228 |  South Dakota
1528  Faith McCallop            =  +0.09      186  |   +0.06 1501 |   +0.03 1590 |   -2.15 1701 |  Central Ark.
1529  Nohealani Stores          =  +0.09      117  |   -0.87 2344 |   +0.96  750 |   +5.43 1042 |  UC Irvine
1530  Tayla Barros              =  +0.09      213  |   -0.94 2398 |   +1.03  692 |   -6.40 2065 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Jaety Mandaquit           =  +0.09      153  |   -0.21 1760 |   +0.30 1302 |   +3.69 1186 |  Sacramento St.
1532  Taelar Felton             =  +0.09      156  |   -0.10 1651 |   +0.19 1421 |  -26.17 3033 |  Southern U.
1533  TeSani Green              =  +0.08      125  |   +0.17 1406 |   -0.08 1712 |   -1.39 1632 |  Lamar University
1534  Ava Persichetti           =  +0.08      411  |   +1.25  667 |   -1.17 2686 |   +9.84  732 |  Richmond
1535  Lexi Sepulveda            =  +0.08      251  |   +0.61 1065 |   -0.53 2142 |   -5.27 1980 |  Southern Ind.
1536  Taylor Spencer            =  +0.08      138  |   +0.59 1087 |   -0.51 2120 |   -1.03 1602 |  Sam Houston
1537  Delaney White             =  +0.08      223  |   -0.77 2268 |   +0.86  830 |   +2.72 1262 |  UC Irvine
1538  Khloe Miller              =  +0.08      195  |   -0.24 1787 |   +0.32 1282 |   -1.31 1625 |  Temple
1539  Jami Hill                 =  +0.08      209  |   +0.89  861 |   -0.81 2400 |  +18.60  395 |  Pittsburgh
1540  Taja Bennett              =  +0.08      145  |   +0.21 1377 |   -0.13 1759 |   +0.15 1498 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Kamari Sims               =  +0.08      280  |   +0.96  806 |   -0.88 2484 |   +3.28 1221 |  George Washington
1542  Paula Lopez               =  +0.07      469  |   -0.07 1620 |   +0.15 1463 |   -3.27 1796 |  Detroit Mercy
1543  Maria Konstantinidou      =  +0.07      122  |   -0.15 1707 |   +0.23 1381 |   +2.42 1292 |  San Diego St.
1544  Izzy Pugh                 =  +0.07      251  |   +0.66 1031 |   -0.59 2193 |   -4.51 1918 |  Milwaukee
1545  Jaeda Wilson              =  +0.07      246  |   -0.23 1780 |   +0.30 1305 |   +2.40 1293 |  George Washington
1546  Katie Diao                =  +0.07      148  |   +0.40 1229 |   -0.33 1943 |   +3.66 1189 |  Yale
1547  Brianna Hill              =  +0.07      186  |   -0.63 2148 |   +0.70  974 |  -19.78 2827 |  Chicago St.
1548  Apostolia Zormpala        =  +0.07      120  |   +0.89  859 |   -0.83 2418 |   -3.51 1818 |  UTEP
1549  Quinn Vice                =  +0.06      306  |   +0.21 1368 |   -0.15 1775 |   -3.86 1845 |  Drake
1550  Keyarah Rainey            =  +0.06      125  |   +0.79  941 |   -0.73 2317 |   +1.20 1391 |  Towson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Khadee Hession            =  +0.05      296  |   -0.11 1659 |   +0.16 1448 |  +13.10  588 |  Tulane
1552  Kylie Diaz                =  +0.05      234  |   -0.31 1863 |   +0.36 1250 |   -1.11 1609 |  UMass Lowell
1553  Morgan Trigueiro          =  +0.05      194  |   -0.33 1883 |   +0.38 1232 |   -0.85 1588 |  Southern Utah
1554  Kobi Barnes               =  +0.05      264  |   +1.05  765 |   -1.00 2570 |   +0.89 1423 |  West Ga.
1555  Mari Milton               =  +0.05      422  |   -0.07 1616 |   +0.12 1500 |   -1.32 1626 |  Wichita St.
1556  Xiao Zhang                =  +0.05      183  |   -0.00 1558 |   +0.05 1570 |   +9.61  745 |  Iowa St.
1557  Mahogany Chandler-Roberts =  +0.05      496  |   +1.57  503 |   -1.52 2865 |   +6.60  942 |  UCF
1558  Kayla Mount               =  +0.04      229  |   +0.87  883 |   -0.83 2413 |   +4.02 1152 |  Western Caro.
1559  Macie Taylor              =  +0.04      403  |   +0.61 1074 |   -0.56 2175 |   -0.43 1547 |  Cleveland St.
1560  Tiana Thompson            =  +0.04      316  |   -0.19 1744 |   +0.23 1379 |   -4.19 1877 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Arly Zapata               =  +0.04      177  |   -0.23 1774 |   +0.27 1331 |  -16.06 2651 |  Coppin St.
1562  Jim'Miyah Branton         =  +0.04      305  |   -0.47 2005 |   +0.51 1114 |   +1.26 1384 |  Austin Peay
1563  Geren Hawthorne           =  +0.04      107  |   -0.35 1904 |   +0.39 1218 |   -9.50 2278 |  Jacksonville
1564  Morgan Matthews           =  +0.03      274  |   -0.13 1686 |   +0.16 1447 |   +0.73 1437 |  Northeastern
1565  Sam Wills                 =  +0.03      115  |   +0.08 1483 |   -0.04 1667 |   -2.79 1752 |  Harvard
1566  Adora Nwude               =  +0.03      232  |   -0.27 1817 |   +0.30 1306 |   +4.39 1127 |  Wake Forest
1567  Briana Rivera             =  +0.03      341  |   +0.06 1503 |   -0.03 1647 |   -6.80 2091 |  Samford
1568  Yirsy Quéliz              =  +0.03      302  |   -0.34 1891 |   +0.37 1240 |   +0.49 1462 |  Northeastern
1569  Brynn Lusby               =  +0.03      152  |   -0.12 1669 |   +0.15 1460 |   -2.66 1741 |  North Ala.
1570  Cloe Vecina               =  +0.03      352  |   +0.71  994 |   -0.69 2279 |   +3.98 1157 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Colleen Besachio          =  +0.02      202  |   +0.04 1517 |   -0.02 1635 |   +1.78 1338 |  Rider
1572  Jala Wilson               =  +0.02      244  |   -0.61 2129 |   +0.63 1023 |   +0.69 1443 |  Mercer
1573  Anna Habra                =  +0.02      290  |   -0.87 2348 |   +0.90  800 |   -9.30 2267 |  Eastern Mich.
1574  Danni Scully              =  +0.02      165  |   +0.90  854 |   -0.88 2475 |   -0.31 1535 |  Ohio
1575  Kiera Healy               =  +0.02      100  |   -0.66 2170 |   +0.68  988 |   +6.43  958 |  Eastern Ky.
1576  Isobel Bunyan             =  +0.02      133  |   -1.00 2442 |   +1.02  702 |   -1.04 1605 |  Montana St.
1577  Liz Freihofer             =  +0.02      440  |   -0.38 1932 |   +0.40 1209 |   +2.77 1259 |  Eastern Ky.
1578  Savannah White            =  +0.02      314  |   -0.23 1772 |   +0.24 1361 |  -12.29 2468 |  Penn St.
1579  Atlee Vanesko             =  +0.01      136  |   +0.58 1093 |   -0.57 2178 |  +19.08  370 |  Ohio St.
1580  Desireck Nieves           =  +0.01      352  |   -0.47 2006 |   +0.48 1139 |  -13.15 2514 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Ma'Riya Vincent           =  +0.01      338  |   -0.19 1746 |   +0.20 1411 |   -0.61 1562 |  Wichita St.
1582  Deborah Ogayemi           =  +0.01      276  |   -1.18 2580 |   +1.18  597 |   -1.67 1658 |  Sam Houston
1583  Sophia LeGoullon          =  +0.00      123  |   -0.62 2139 |   +0.62 1033 |   +2.07 1315 |  William & Mary
1584  Sofia Vitucci             =  -0.00      366  |   +1.76  430 |   -1.76 2950 |   -4.31 1891 |  Canisius
1585  Morgan Borgstadt          =  -0.00      258  |   -1.82 2927 |   +1.82  303 |   -2.98 1769 |  UIW
1586  Maya Layton               =  -0.00      249  |   -1.38 2702 |   +1.38  483 |  -18.63 2770 |  Northern Ky.
1587  Anna Wypych               =  -0.01      131  |   +0.23 1356 |   -0.24 1870 |  +17.68  420 |  Michigan St.
1588  Eva Bradshaw              =  -0.01      128  |   +0.31 1296 |   -0.32 1938 |   -6.00 2035 |  Stetson
1589  Laura Silva               =  -0.01      308  |   -1.08 2506 |   +1.07  672 |   -4.94 1948 |  Winthrop
1590  Lucia Sotelo Miguez       =  -0.01      131  |   -0.79 2281 |   +0.77  904 |   +1.12 1401 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Myah Hazelton             =  -0.01      166  |   -1.07 2502 |   +1.06  680 |  +11.99  628 |  Rice
1592  Tamar Bargal              =  -0.01      136  |   -0.12 1665 |   +0.10 1511 |   -3.65 1827 |  San Jose St.
1593  Aryelle Stevens           =  -0.02      215  |   +0.62 1062 |   -0.63 2238 |  -11.48 2422 |  Georgia St.
1594  Mia Galbraith             =  -0.02      263  |   +0.57 1102 |   -0.59 2194 |   -4.41 1903 |  Northern Colo.
1595  Martina Boba              =  -0.02      284  |   -0.41 1951 |   +0.39 1220 |   +5.72 1016 |  Bryant
1596  Rosalie Esser             =  -0.02      157  |   -0.04 1592 |   +0.02 1597 |   +3.93 1162 |  San Diego
1597  Zhen Craft                =  -0.02      159  |   +0.10 1468 |   -0.11 1743 |  +21.99  288 |  Tennessee
1598  Celeste Harper            =  -0.02      231  |   -0.11 1663 |   +0.09 1529 |   -3.74 1832 |  Manhattan
1599  Justice Tramble           =  -0.02      234  |   +0.87  881 |   -0.89 2496 |   +1.25 1386 |  Northeastern
1600  Olivia Rodrigues          =  -0.02      269  |   -0.23 1778 |   +0.21 1399 |   -5.20 1972 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Dany Diaz                 =  -0.03      247  |   -0.93 2392 |   +0.91  789 |   +5.38 1045 |  Siena
1602  Karsyn Norman             =  -0.03      414  |   +0.55 1115 |   -0.58 2192 |   -7.19 2118 |  Ball St.
1603  Jailah Pelly              =  -0.03      339  |   +0.44 1192 |   -0.47 2091 |  -10.82 2361 |  Ark.-Pine Bluff
1604  Komari Booker             =  -0.03      105  |   +0.65 1048 |   -0.68 2277 |   -3.51 1819 |  NIU
1605  Sienna Dauer              =  -0.04      220  |   -0.55 2083 |   +0.51 1110 |   +8.84  790 |  UNCW
1606  Myriam Traore             =  -0.04      238  |   -0.51 2040 |   +0.47 1149 |   -0.23 1526 |  Robert Morris
1607  Zynaye Henry              =  -0.04      105  |   -0.45 1988 |   +0.41 1203 |   -5.27 1981 |  La Salle
1608  Reagan Bender             =  -0.04      127  |   +0.00 1554 |   -0.04 1666 |  +17.57  425 |  Louisville
1609  Dorja Zaja                =  -0.04      131  |   -0.48 2020 |   +0.44 1167 |  +12.13  622 |  Wisconsin
1610  Dayana Mendes             =  -0.04      196  |   +0.48 1168 |   -0.53 2136 |  +17.35  435 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Quinn Boettinger          =  -0.04      215  |   -0.14 1693 |   +0.09 1525 |   -7.84 2176 |  Navy
1612  Aisha Dabo                =  -0.04      160  |   -0.26 1803 |   +0.21 1386 |   +1.41 1374 |  Drexel
1613  Mya Wardle                =  -0.04      485  |   -1.31 2665 |   +1.27  545 |   -2.69 1744 |  Bradley
1614  Ariadna Termis            =  -0.04      304  |   +0.26 1340 |   -0.30 1922 |   -0.55 1559 |  Georgia Tech
1615  Alexis Eberz              =  -0.05      221  |   +0.82  922 |   -0.86 2464 |   -0.72 1575 |  Villanova
1616  Rylee Bess                =  -0.05      326  |   -1.31 2663 |   +1.26  550 |   +4.85 1096 |  High Point
1617  Payton Dulin              =  -0.05      251  |   +1.21  692 |   -1.26 2745 |   -6.04 2041 |  Quinnipiac
1618  Lucia Navarro             =  -0.05      155  |   -0.52 2057 |   +0.47 1143 |   -7.51 2141 |  Tarleton St.
1619  Jada Williams             =  -0.05      193  |   +0.32 1291 |   -0.37 1985 |   -7.90 2179 |  Milwaukee
1620  Claudia Fiel              =  -0.05      303  |   -0.51 2042 |   +0.45 1157 |   +3.71 1184 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Maren Schmotzer           =  -0.05      194  |   -1.14 2561 |   +1.09  657 |   -8.04 2189 |  UNI
1622  Taliah Cornish            =  -0.06      107  |   +0.06 1493 |   -0.13 1758 |   +0.66 1449 |  Charlotte
1623  Sara Schmerbach           =  -0.06      187  |   +0.51 1144 |   -0.57 2183 |   -3.00 1772 |  Santa Clara
1624  Nayli Padilla             =  -0.06      291  |   +0.09 1472 |   -0.16 1786 |   +2.31 1301 |  San Diego St.
1625  Justice Zimmerman         =  -0.07      128  |   -0.72 2224 |   +0.65 1006 |   +6.11  989 |  Western Caro.
1626  Emani Bennett             =  -0.07      446  |   +1.12  726 |   -1.19 2704 |   -7.33 2129 |  Kansas City
1627  Mia Bergstrom             =  -0.07      402  |   +0.36 1263 |   -0.43 2046 |   +0.80 1430 |  Saint Louis
1628  Sadie Sin                 =  -0.07      304  |   +1.17  710 |   -1.24 2730 |   +2.12 1311 |  UC San Diego
1629  Destiny Whitaker          =  -0.07      111  |   +0.03 1530 |   -0.11 1732 |   +0.36 1474 |  UIW
1630  Carsyn Swaney             =  -0.08      170  |   -0.30 1861 |   +0.23 1378 |   -3.45 1814 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Cora Olsen                =  -0.08      227  |   -1.38 2699 |   +1.30  523 |   -8.10 2196 |  Omaha
1632  Georgi Buzzetti           =  -0.08      125  |   +0.37 1252 |   -0.45 2065 |   -6.03 2040 |  North Florida
1633  Karina Gordon             =  -0.08      294  |   -0.17 1728 |   +0.10 1521 |   -2.60 1735 |  FGCU
1634  Naya Ojukwu               =  -0.08      159  |   -0.08 1629 |   -0.00 1620 |   +9.97  722 |  California
1635  Megan Hollingsworth       =  -0.08      356  |   -0.28 1835 |   +0.20 1412 |   +0.88 1424 |  Boston College
1636  Klarissa Goode            =  -0.08      146  |   +0.94  826 |   -1.02 2594 |   -3.91 1851 |  Binghamton
1637  Nicole Steiner            =  -0.09      189  |   -0.08 1632 |   -0.00 1623 |   +4.59 1111 |  UC Santa Barbara
1638  D'Myjah Bolds             =  -0.09      422  |   +1.84  408 |   -1.93 3009 |   +1.14 1400 |  Saint Louis
1639  Julia Corsentino          =  -0.09      244  |   +0.01 1547 |   -0.10 1728 |   -4.36 1899 |  Marist
1640  Madilyn Dogs              =  -0.09      272  |   -1.05 2482 |   +0.96  753 |   +3.39 1207 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Lanaijha Johnson          =  -0.09      204  |   -0.51 2046 |   +0.42 1189 |   -2.99 1771 |  Sam Houston
1642  Brooke Winchester         =  -0.09      231  |   -0.21 1754 |   +0.11 1503 |   -5.44 1998 |  North Florida
1643  Sanai Tyler               =  -0.10      139  |   -0.81 2298 |   +0.71  960 |   +5.19 1061 |  Monmouth
1644  Kanija Daniel             =  -0.10      296  |   +0.17 1400 |   -0.27 1897 |  +12.87  597 |  Tulane
1645  Evelyn Martyn             =  -0.10      124  |   +0.36 1260 |   -0.46 2075 |   +0.32 1480 |  Pepperdine
1646  Alanna Benoit             =  -0.10      159  |   -0.66 2176 |   +0.56 1078 |   -5.87 2029 |  Quinnipiac
1647  Miyah Brown               =  -0.10      373  |   +0.25 1348 |   -0.35 1951 |   +7.89  850 |  UIC
1648  Jamila Ray                =  -0.10      170  |   -0.02 1575 |   -0.08 1709 |   -3.83 1841 |  Western Ky.
1649  Macie Brown               =  -0.10      106  |   -0.33 1887 |   +0.23 1376 |   -5.10 1962 |  Utah St.
1650  Emma Deste                =  -0.10      135  |   -1.06 2496 |   +0.96  751 |  -11.16 2402 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Kaelyn Carroll            =  -0.10      100  |   -0.70 2208 |   +0.60 1047 |  +21.60  298 |  Washington
1652  Ava Gugliuzza             =  -0.11      374  |   +0.48 1167 |   -0.59 2197 |   -3.48 1816 |  SIUE
1653  Johanna Flores            =  -0.11      182  |   -0.18 1736 |   +0.07 1553 |   -3.43 1812 |  Iona
1654  Jordan Jones              =  -0.11      145  |   -0.70 2204 |   +0.58 1058 |   +5.94 1000 |  Florida
1655  Amy Kurkowski             =  -0.12      300  |   -0.35 1905 |   +0.24 1367 |   -3.11 1781 |  North Ala.
1656  Lina Falk                 =  -0.12      357  |   -0.31 1865 |   +0.19 1415 |   +2.84 1252 |  Pepperdine
1657  Heidur Karlsdottir        =  -0.12      168  |   +0.50 1155 |   -0.62 2221 |  +12.12  623 |  Colorado St.
1658  Stanislava Kabernick      =  -0.13      105  |   -0.08 1626 |   -0.05 1672 |   -0.17 1521 |  Middle Tenn.
1659  Tierney Kelsey            =  -0.13      315  |   +0.90  857 |   -1.02 2597 |   +2.88 1248 |  Memphis
1660  Olivia Stephens           =  -0.13      142  |   -0.16 1709 |   +0.03 1591 |   -0.86 1589 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Tanyuel Welch             =  -0.13      290  |   +1.27  657 |   -1.40 2806 |   +5.34 1050 |  Missouri
1662  Peyton Jones              =  -0.13      266  |   -0.40 1945 |   +0.27 1338 |   +7.74  859 |  Utah
1663  Malia Tharpe              =  -0.13      203  |   +0.39 1234 |   -0.52 2134 |   +4.80 1101 |  FIU
1664  Kiyoko Proctor            =  -0.14      378  |   -0.71 2221 |   +0.58 1062 |   -3.63 1825 |  SIUE
1665  Brenna Burk               =  -0.14      268  |   -0.50 2032 |   +0.36 1244 |  -11.41 2415 |  Little Rock
1666  Maya Woodson              =  -0.14      212  |   -0.85 2332 |   +0.71  956 |   -3.44 1813 |  Hampton
1667  Elyse Mitchell            =  -0.14      206  |   -0.45 1994 |   +0.32 1287 |  -10.41 2340 |  CSU Bakersfield
1668  Claudia Clement Marsan    =  -0.14      123  |   +0.77  949 |   -0.91 2510 |   -3.32 1800 |  Marist
1669  Amy Jakpa                 =  -0.14      166  |   -0.72 2222 |   +0.58 1068 |   -5.97 2033 |  UNC Greensboro
1670  Maya Linton               =  -0.14      134  |   -0.25 1798 |   +0.11 1504 |   -4.29 1887 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Ariana Meriedy            =  -0.14      207  |   +0.13 1438 |   -0.27 1899 |   -1.58 1651 |  Temple
1672  Salma Khedr               =  -0.14      317  |   -0.90 2367 |   +0.76  922 |   +6.42  959 |  UIC
1673  CJ Wilson                 =  -0.15      314  |   -0.37 1917 |   +0.22 1383 |  -10.22 2326 |  South Alabama
1674  Sydney Bass               =  -0.15      254  |   -0.78 2274 |   +0.63 1018 |   -4.90 1944 |  Loyola Maryland
1675  Ericka Huggins            =  -0.15      158  |   +0.68 1021 |   -0.83 2415 |   -1.27 1622 |  Northern Colo.
1676  Nevaeh Parrish            =  -0.15      161  |   -0.27 1813 |   +0.12 1498 |   +4.73 1104 |  Eastern Wash.
1677  Maya Thompson             =  -0.15      163  |   +1.82  414 |   -1.97 3017 |   -5.36 1989 |  New Mexico
1678  Sarah Deng                =  -0.15      233  |   -0.86 2342 |   +0.72  954 |   +1.48 1368 |  LMU (CA)
1679  Cate Carlson              =  -0.15      300  |   -0.50 2035 |   +0.35 1253 |   -7.65 2159 |  Radford
1680  Tkiyah Nelson             =  -0.15      412  |   +0.49 1161 |   -0.65 2248 |   +4.89 1093 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Allyson Ferguson          =  -0.16      182  |   -0.97 2418 |   +0.81  873 |   -2.23 1705 |  Arkansas St.
1682  Olivia Klanac             =  -0.16      354  |   +1.86  402 |   -2.02 3029 |   -3.39 1807 |  Coastal Carolina
1683  Arianna Jackson           =  -0.16      330  |   -0.56 2090 |   +0.40 1207 |   +7.39  878 |  Iowa St.
1684  Braxcynn Baker            =  -0.16      388  |   -0.31 1864 |   +0.15 1465 |   +4.01 1154 |  Southern Ill.
1685  Kyndall Hunter            =  -0.16      450  |   +0.60 1078 |   -0.77 2361 |   +5.51 1033 |  Purdue
1686  Jordan Thomas             =  -0.17      174  |   +0.04 1518 |   -0.21 1841 |  +12.41  612 |  Georgia
1687  Ashlynn Brooke            =  -0.17      278  |   +0.26 1341 |   -0.42 2042 |   -5.85 2026 |  NIU
1688  Tristen Taylor            =  -0.17      354  |   -0.03 1589 |   -0.14 1765 |   +0.25 1486 |  Temple
1689  Hilary Fuller             =  -0.17      130  |   -0.65 2166 |   +0.48 1136 |   +7.35  879 |  Oregon
1690  Norah Gessert             =  -0.17      239  |   +0.18 1396 |   -0.35 1961 |   -1.39 1634 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Sara Lewis                =  -0.17      360  |   +0.37 1250 |   -0.55 2157 |   +2.71 1264 |  George Washington
1692  Jasmine Nivar             =  -0.18      199  |   -0.13 1690 |   -0.05 1671 |   +5.38 1044 |  Florida St.
1693  Bella Pucci               =  -0.18      457  |   -0.53 2062 |   +0.35 1257 |   -2.71 1747 |  Binghamton
1694  Tatum Boettjer            =  -0.18      108  |   +0.05 1506 |   -0.23 1865 |   -1.91 1677 |  Western Ky.
1695  Jana Vesic                =  -0.18      104  |   -0.25 1794 |   +0.07 1551 |   +6.24  974 |  New Mexico St.
1696  Chloe Mann                =  -0.18      305  |   -0.33 1884 |   +0.14 1469 |   +1.27 1383 |  Grand Canyon
1697  Jasmynne Gibson           =  -0.18      227  |   +0.15 1417 |   -0.34 1946 |   +9.02  780 |  UCF
1698  Camri Hobbs               =  -0.18      201  |   +0.22 1366 |   -0.40 2014 |   +4.67 1107 |  Western Caro.
1699  Sofia Wilson              =  -0.19      328  |   -0.06 1610 |   -0.13 1761 |   -6.94 2101 |  Mercyhurst
1700  Claire Sheppard           =  -0.19      208  |   -0.19 1750 |   +0.01 1610 |   -4.38 1901 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Diamond Watters           =  -0.19      160  |   +0.67 1024 |   -0.86 2458 |   -1.57 1648 |  Towson
1702  Julianna Almeida          =  -0.19      342  |   +1.63  481 |   -1.82 2967 |   -8.18 2200 |  Navy
1703  Jadeah Marshall           =  -0.19      126  |   -0.15 1704 |   -0.04 1660 |   -6.34 2062 |  Buffalo
1704  Maja Rohkohl              =  -0.19      173  |   -0.18 1742 |   -0.01 1627 |   +4.16 1145 |  Duquesne
1705  Sydney Huber              =  -0.20      318  |   +1.96  371 |   -2.15 3059 |   +9.26  765 |  Murray St.
1706  Ave Odegard               =  -0.20      152  |   +0.15 1415 |   -0.35 1958 |  -11.21 2404 |  Saint Mary's (CA)
1707  Abby Krzewinski           =  -0.20      186  |   -1.19 2593 |   +0.99  726 |   -2.13 1697 |  North Dakota St.
1708  Kennedy Younkin           =  -0.21      231  |   -1.46 2736 |   +1.25  556 |  -18.06 2745 |  Northern Ky.
1709  Jazzy Wilkerson           =  -0.21      246  |   -0.94 2395 |   +0.73  940 |   -1.51 1644 |  Idaho St.
1710  Jada Graves               =  -0.21      203  |   -1.13 2550 |   +0.92  769 |   -4.35 1897 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Toni Smith                =  -0.21      113  |   +0.37 1254 |   -0.58 2188 |   -7.54 2144 |  American
1712  Mariah Sain               =  -0.21      316  |   -0.83 2317 |   +0.62 1037 |   -0.54 1557 |  Charlotte
1713  Hayven Smith              =  -0.21      254  |   +0.71  997 |   -0.92 2514 |   -2.82 1756 |  Western Ky.
1714  Emilia Coleman            =  -0.21      266  |   -0.84 2325 |   +0.63 1026 |   -5.82 2025 |  La Salle
1715  Maya Kovacic              =  -0.21      109  |   -0.26 1810 |   +0.05 1569 |   -3.40 1809 |  St. Thomas (MN)
1716  Jordin Richardson         =  -0.22      166  |   -0.63 2149 |   +0.41 1195 |   -9.38 2271 |  Radford
1717  Caylee Simpson            =  -0.23      189  |   -0.88 2354 |   +0.66 1001 |  -11.61 2432 |  Alabama St.
1718  Abby Jegede               =  -0.23      258  |   -1.09 2518 |   +0.86  826 |   -4.21 1879 |  Col. of Charleston
1719  Ellie Richardson          =  -0.23      259  |   +0.40 1225 |   -0.63 2237 |   +5.08 1073 |  Western Caro.
1720  Haeli Tart                =  -0.23      147  |   -0.96 2415 |   +0.73  941 |   +2.47 1285 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Rory Conboy               =  -0.23      140  |   -0.08 1631 |   -0.15 1774 |   -5.48 2000 |  SIUE
1722  Destiny Robinson          =  -0.24      177  |   -0.10 1647 |   -0.14 1763 |   -0.18 1523 |  Toledo
1723  Alex Newson               =  -0.24      297  |   +0.31 1297 |   -0.55 2161 |  +10.72  686 |  Rhode Island
1724  Arynn Finley              =  -0.24      230  |   -1.44 2725 |   +1.20  588 |   +0.59 1454 |  Arizona
1725  Kiara Croskey             =  -0.24      297  |   -1.02 2459 |   +0.78  899 |   +1.48 1367 |  Austin Peay
1726  ZaRihanna Rudolph         =  -0.24      225  |   +0.73  978 |   -0.97 2550 |   -6.79 2090 |  Jacksonville
1727  Claudia Lazaro            =  -0.25      266  |   -0.35 1902 |   +0.11 1507 |   -8.82 2233 |  New Haven
1728  Evelyn Shane              =  -0.25      319  |   +1.34  624 |   -1.59 2891 |   -0.38 1542 |  Saint Louis
1729  Salese Blow               =  -0.25      123  |   +0.29 1312 |   -0.54 2155 |   +6.90  923 |  Texas A&M
1730  Audreonia Benson          =  -0.25      222  |   -1.27 2639 |   +1.02  704 |   -2.31 1713 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Marya Hudgins             =  -0.25      126  |   -0.57 2097 |   +0.31 1291 |  +12.58  606 |  West Virginia
1732  Veronaye Charlton         =  -0.26      275  |   -0.34 1895 |   +0.09 1538 |   -1.18 1615 |  Austin Peay
1733  Melissa Odom              =  -0.26      172  |   -0.05 1606 |   -0.20 1837 |   +6.50  953 |  Florida St.
1734  Janie Bachmann            =  -0.26      339  |   -0.28 1830 |   +0.02 1600 |   -5.72 2016 |  Holy Cross
1735  Nora Ezike                =  -0.26      352  |   +0.21 1373 |   -0.47 2087 |   -7.76 2168 |  Stanford
1736  Zaniah Zellous            =  -0.26      165  |   -0.45 1989 |   +0.19 1422 |   +0.89 1422 |  East Carolina
1737  Amiyah Reynolds           =  -0.26      192  |   -0.36 1913 |   +0.10 1517 |   -3.83 1843 |  UT Arlington
1738  Taylor Rietveld           =  -0.26      137  |   +0.25 1343 |   -0.52 2127 |   -4.29 1888 |  North Texas
1739  Elizabeth Lavoie          =  -0.26      193  |   -0.11 1661 |   -0.15 1778 |   +1.00 1412 |  New Hampshire
1740  Alexis Hess               =  -0.26      163  |   -0.81 2302 |   +0.55 1088 |   +3.54 1201 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Jada Cook                 =  -0.27      203  |   +0.10 1464 |   -0.36 1972 |   -0.36 1538 |  Stony Brook
1742  Caitlyn Jones             =  -0.27      511  |   +0.92  837 |   -1.19 2697 |   +6.40  961 |  UCF
1743  Lydia Cajuste             =  -0.27      210  |   +0.16 1412 |   -0.42 2043 |   -3.45 1815 |  SFA
1744  Tiani Ellison             =  -0.27      191  |   -0.02 1584 |   -0.24 1872 |   -3.59 1823 |  Central Ark.
1745  Jessie Joaquim            =  -0.27      305  |   -0.67 2181 |   +0.40 1208 |   -6.70 2084 |  Akron
1746  Haven Joseph              =  -0.27      185  |   -0.76 2259 |   +0.49 1124 |  -13.70 2537 |  Oral Roberts
1747  Ella Mahaffey             =  -0.27      250  |   +0.06 1505 |   -0.33 1940 |   -7.58 2147 |  Colgate
1748  Audrey Annee              =  -0.27      108  |   -0.45 1993 |   +0.18 1433 |   +0.69 1442 |  Army West Point
1749  Sophie Nascimento         =  -0.27      320  |   -0.37 1918 |   +0.09 1526 |   -5.56 2002 |  Sacred Heart
1750  Doyinsola Modesayor Lijir =  -0.27      263  |   +1.46  557 |   -1.74 2941 |   +1.59 1357 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Lili Harrison             =  -0.28      139  |   -0.93 2386 |   +0.65 1005 |   -2.86 1762 |  Wichita St.
1752  Katie Fox                 =  -0.28      176  |   -0.56 2093 |   +0.29 1315 |   -4.40 1902 |  SFA
1753  Alexandra Eldredge        =  -0.28      148  |   -1.63 2821 |   +1.35  494 |   +0.37 1473 |  Dartmouth
1754  Laila Abdurraqib          =  -0.28      248  |   +0.36 1262 |   -0.64 2242 |   -5.85 2028 |  New Mexico
1755  Emma Najjuma              =  -0.28      176  |   +0.14 1424 |   -0.42 2040 |   -2.55 1729 |  Santa Clara
1756  Paige Engels              =  -0.28      174  |   -0.17 1730 |   -0.11 1733 |   -6.87 2094 |  Cornell
1757  Caydence Hadley           =  -0.28      354  |   +0.64 1053 |   -0.93 2520 |   +2.36 1296 |  Siena
1758  Gwendlyn McGrew           =  -0.28      287  |   +0.53 1130 |   -0.82 2405 |   -2.04 1690 |  UIW
1759  Rita Gomes                =  -0.28      116  |   +0.67 1027 |   -0.95 2532 |   -7.55 2146 |  Milwaukee
1760  Rita Nazario              =  -0.28      228  |   -0.23 1775 |   -0.06 1680 |   -5.45 1999 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Casey Vyverman            =  -0.29      199  |   -1.04 2474 |   +0.75  927 |   -0.62 1563 |  Western Mich.
1762  Alondra Lizama            =  -0.29      147  |   +0.60 1077 |   -0.89 2491 |  -12.51 2480 |  Northern Ariz.
1763  Dani Guedet               =  -0.29      315  |   -0.14 1696 |   -0.15 1772 |   -9.54 2279 |  Valparaiso
1764  Lanelle Wright            =  -0.29      208  |   +0.17 1402 |   -0.45 2071 |   +1.14 1398 |  Grand Canyon
1765  Leah Crosby               =  -0.29      385  |   -0.53 2064 |   +0.24 1366 |   -8.19 2201 |  FDU
1766  Nyla McFadden             =  -0.29      213  |   -0.21 1755 |   -0.08 1711 |   +7.03  906 |  UCF
1767  Cha Gardner               =  -0.29      203  |   -0.70 2209 |   +0.41 1198 |   -4.79 1941 |  SFA
1768  Jestiny Dixon             =  -0.29      230  |   -2.02 3004 |   +1.73  342 |  -29.29 3092 |  Southern U.
1769  Cyriah Griffin            =  -0.29      246  |   -0.92 2380 |   +0.63 1022 |   +4.04 1151 |  VCU
1770  Gabby Wilke               =  -0.29      215  |   -0.84 2326 |   +0.55 1090 |   -7.19 2119 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Izzy McPherson            =  -0.29      361  |   -1.21 2600 |   +0.92  779 |   +6.23  977 |  Chattanooga
1772  Averi Aaron               =  -0.30      315  |   -0.50 2038 |   +0.21 1396 |   +4.83 1098 |  Purdue
1773  Gracie Gallegos           =  -0.30      308  |   -0.75 2244 |   +0.44 1165 |   +1.82 1336 |  UC Irvine
1774  Kiaya Davis               =  -0.30      197  |   +0.27 1332 |   -0.57 2180 |  -11.55 2427 |  Campbell
1775  Angeliki Ziaka            =  -0.31      346  |   -0.75 2243 |   +0.44 1169 |   -2.40 1716 |  UC Davis
1776  Danielle Cameron          =  -0.31      328  |   +0.06 1502 |   -0.37 1977 |   -3.14 1784 |  Youngstown St.
1777  Nalyce Dudley             =  -0.31      330  |   -1.50 2756 |   +1.19  595 |   -5.38 1993 |  Sacred Heart
1778  Alexandra Cummins         =  -0.31      302  |   +0.29 1316 |   -0.60 2204 |   +0.17 1496 |  UC San Diego
1779  Angel Wilkinson           =  -0.31      225  |   -1.69 2859 |   +1.38  482 |  -13.19 2517 |  Grambling
1780  Stephie Salumu            =  -0.32      278  |   -1.01 2451 |   +0.69  977 |  -13.18 2516 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Mary Copple               =  -0.32      116  |   -1.52 2765 |   +1.20  581 |   -7.16 2116 |  Canisius
1782  Katelyn Field             =  -0.32      124  |   +0.06 1498 |   -0.38 1998 |   +3.58 1199 |  Oregon St.
1783  Emma Hart                 =  -0.32      210  |   -0.75 2245 |   +0.43 1184 |  -11.74 2440 |  Denver
1784  Inieye Oruh               =  -0.32      166  |   -1.07 2500 |   +0.75  931 |   +1.09 1404 |  Seton Hall
1785  Rosa Smith                =  -0.32      280  |   -0.93 2393 |   +0.61 1042 |   +0.89 1421 |  UC San Diego
1786  Alayna Kraus              =  -0.33      204  |   -0.21 1756 |   -0.12 1747 |   +1.78 1337 |  San Diego St.
1787  Eanae Dagons              =  -0.33      350  |   -0.61 2134 |   +0.29 1314 |   -4.71 1937 |  Indiana St.
1788  Olivia Medford            =  -0.33      229  |   -0.50 2031 |   +0.17 1439 |   -6.05 2045 |  Tarleton St.
1789  Camryn Collins            =  -0.33      271  |   +0.31 1298 |   -0.64 2246 |   -0.28 1531 |  Northeastern
1790  Kirsten Lewis-Williams    =  -0.33      373  |   -0.39 1939 |   +0.06 1559 |   +1.77 1340 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Quinn Eubank              =  -0.33      373  |   -0.53 2066 |   +0.20 1404 |   -8.72 2230 |  Belmont
1792  Kat Righeimer             =  -0.33      164  |   +2.19  297 |   -2.52 3131 |   +1.49 1366 |  Northwestern
1793  Cheyanne Kemp             =  -0.33      196  |   -0.01 1563 |   -0.32 1935 |   -1.75 1669 |  Central Ark.
1794  Britiya Curtis            =  -0.33      296  |   -0.64 2153 |   +0.31 1294 |   -2.77 1748 |  Nicholls
1795  Zoe Shanahan              =  -0.33      156  |   -0.10 1641 |   -0.24 1868 |   +1.83 1335 |  Pepperdine
1796  Anja Ekstrom              =  -0.33      169  |   +1.02  777 |   -1.35 2785 |   -8.04 2190 |  McNeese
1797  Nya Burns                 =  -0.33      299  |   -0.77 2263 |   +0.44 1174 |   +0.24 1489 |  UAB
1798  Alanna Neale              =  -0.34      345  |   +0.52 1138 |   -0.86 2457 |   -0.31 1534 |  Seattle U
1799  Osadebamwen Igbinedion Om =  -0.34      270  |   -0.84 2328 |   +0.51 1115 |  -10.03 2309 |  Valparaiso
1800  Magda Freire              =  -0.34      206  |   +0.29 1315 |   -0.63 2236 |   -6.74 2087 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Neso Anisiobi             =  -0.34      227  |   -0.05 1601 |   -0.29 1915 |  -13.62 2532 |  Little Rock
1802  Ava Locklear              =  -0.34      328  |   -1.12 2546 |   +0.78  891 |   +3.78 1176 |  NJIT
1803  Milee Smith               =  -0.34      222  |   -0.09 1637 |   -0.25 1875 |   +7.86  852 |  Dayton
1804  Jaida Mcdonald            =  -0.34      166  |   -1.05 2489 |   +0.71  957 |  -11.49 2423 |  Old Dominion
1805  Alli Carlson              =  -0.34      291  |   -1.66 2833 |   +1.32  511 |   -1.69 1662 |  Western Mich.
1806  Josie Agnew               =  -0.34      316  |   -0.98 2426 |   +0.64 1014 |   +2.57 1278 |  California Baptist
1807  Malaya Jones              =  -0.35      385  |   -1.08 2512 |   +0.74  938 |   -2.55 1730 |  Louisiana
1808  Kali Barrett              =  -0.35      112  |   -1.24 2623 |   +0.89  807 |   +0.56 1457 |  Cincinnati
1809  Va'Nyah Otey              =  -0.35      224  |   -0.46 1998 |   +0.11 1505 |  -13.36 2524 |  Central Conn. St.
1810  Emilia Dannebauer         =  -0.36      118  |   -0.13 1684 |   -0.23 1862 |   +1.32 1379 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Madison Fitzgibbon        =  -0.36      293  |   +0.40 1223 |   -0.76 2353 |   -5.75 2019 |  Milwaukee
1812  Haley Walker              =  -0.36      138  |   +0.30 1305 |   -0.66 2259 |   +0.92 1418 |  Fla. Atlantic
1813  Yana Karamfilova          =  -0.36      192  |   -0.15 1703 |   -0.21 1845 |   -5.40 1996 |  Pacific
1814  Jade Clack                =  -0.36      296  |   +0.02 1539 |   -0.38 1999 |  +12.65  602 |  Tulsa
1815  Colleen Phiri             =  -0.36      344  |   -1.24 2626 |   +0.88  814 |   -5.12 1964 |  Holy Cross
1816  Drew Jordon               =  -0.36      166  |   -1.51 2760 |   +1.15  618 |   -6.74 2086 |  New Mexico
1817  Emily Bratton             =  -0.36      271  |   +0.06 1497 |   -0.43 2044 |   +2.28 1303 |  Marshall
1818  Sydney White              =  -0.37      261  |   -0.29 1843 |   -0.08 1706 |   -1.39 1633 |  Weber St.
1819  Otaifo Esenabhalu         =  -0.37      237  |   -0.93 2389 |   +0.56 1080 |   +1.15 1396 |  North Texas
1820  Kayla Cleaveland          =  -0.37      413  |   -0.80 2295 |   +0.44 1170 |   -0.87 1591 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Madison Ohm               =  -0.37      354  |   -0.02 1579 |   -0.35 1950 |   -5.40 1995 |  Marist
1822  Destiny Lewis             =  -0.37      112  |   -0.51 2039 |   +0.14 1472 |  -24.64 2992 |  Grambling
1823  Amelia Hobson             =  -0.37      344  |   +0.77  948 |   -1.14 2670 |   -4.64 1930 |  FGCU
1824  Colleena Bryant           =  -0.37      185  |   +1.26  661 |   -1.63 2907 |   -6.67 2082 |  Detroit Mercy
1825  Clearia Peterson          =  -0.37      188  |   -0.63 2150 |   +0.26 1342 |   +0.04 1505 |  Austin Peay
1826  Destini Craig             =  -0.37      329  |   +0.65 1045 |   -1.02 2598 |   -5.07 1961 |  IU Indy
1827  LaReesha Cawthorn         =  -0.37      242  |   +0.21 1374 |   -0.58 2191 |   -4.44 1907 |  Tennessee Tech
1828  Lea Vukic                 =  -0.37      268  |   -1.26 2635 |   +0.88  813 |   +3.79 1175 |  Yale
1829  SaBreya Monsanto          =  -0.38      160  |   -1.25 2628 |   +0.87  825 |   -1.35 1629 |  ETSU
1830  Ebbony Wilson             =  -0.38      109  |   +0.13 1439 |   -0.50 2113 |   +9.21  768 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Lianna Baxter             =  -0.38      164  |   -0.70 2207 |   +0.32 1281 |   -4.02 1860 |  Oakland
1832  Justine Mouyokolo         =  -0.38      176  |   -0.23 1773 |   -0.15 1779 |   +5.73 1015 |  New Mexico St.
1833  Naia Tanuvasa             =  -0.38      229  |   -0.61 2132 |   +0.23 1374 |   -0.38 1543 |  Utah Valley
1834  Shirel Nahum              =  -0.38      272  |   +0.19 1387 |   -0.57 2177 |   +2.02 1321 |  UC Irvine
1835  Chloe Escanillas          =  -0.38      231  |   -0.03 1587 |   -0.36 1966 |   -4.57 1924 |  Marist
1836  Lily Graves               =  -0.38      177  |   -1.03 2470 |   +0.65 1008 |   -8.15 2198 |  Southern Ind.
1837  Kaleigh Thompson          =  -0.39      194  |   +0.37 1257 |   -0.75 2343 |   +9.54  747 |  Louisiana Tech
1838  Izzy Adams                =  -0.39      320  |   -0.39 1936 |   +0.00 1617 |   +5.31 1053 |  Bryant
1839  Emma Pique                =  -0.39      176  |   -1.71 2876 |   +1.32  507 |  +10.67  690 |  Texas St.
1840  Alex Pirog                =  -0.39      218  |   -0.97 2419 |   +0.58 1060 |   -5.78 2023 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Jada Leonard              =  -0.39      222  |   -0.69 2198 |   +0.30 1304 |   -4.66 1932 |  Youngstown St.
1842  Ny'Keria Flowers          =  -0.40      202  |   -0.81 2300 |   +0.42 1191 |   -9.88 2294 |  Alabama St.
1843  Noelle Anthon             =  -0.40      110  |   -0.54 2080 |   +0.15 1462 |   +7.21  886 |  Marquette
1844  Elizabeth Abiara          =  -0.40      172  |   +0.45 1187 |   -0.85 2440 |   +3.34 1213 |  Sacramento St.
1845  Leyocha Marigney          =  -0.40      180  |   -1.08 2507 |   +0.68  987 |   -0.49 1550 |  Marshall
1846  Joniyah Bland-Fitzpatrick =  -0.40      306  |   +0.33 1284 |   -0.73 2315 |   -1.47 1639 |  Bowling Green
1847  Kya Hurt                  =  -0.40      137  |   +0.69 1013 |   -1.10 2641 |   +6.76  932 |  UCF
1848  Catherine Gilwee          =  -0.40      347  |   +1.51  532 |   -1.92 3006 |   +0.45 1466 |  Vermont
1849  Rachael Chilicki          =  -0.41      220  |   +0.04 1522 |   -0.45 2061 |  -19.27 2804 |  Mount St. Mary's
1850  Pahlyss Hokianga          =  -0.41      207  |   +0.43 1201 |   -0.84 2433 |   +3.49 1203 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Rayne Wright              =  -0.41      213  |   +1.13  725 |   -1.54 2869 |   +6.73  936 |  Richmond
1852  Ellery Minch              =  -0.41      127  |   +0.05 1508 |   -0.46 2082 |   -5.33 1985 |  Western Ky.
1853  Linda Amaning             =  -0.42      173  |   -0.74 2239 |   +0.33 1274 |   -4.13 1869 |  Central Ark.
1854  Aubree Hupp               =  -0.42      318  |   +0.06 1494 |   -0.48 2099 |   -5.39 1994 |  Canisius
1855  Ongolea Afu               =  -0.42      218  |   +1.00  791 |   -1.42 2815 |   +0.20 1493 |  West Ga.
1856  Evangelia Paulk           =  -0.42      128  |   +0.44 1197 |   -0.85 2453 |   +8.75  796 |  Iowa St.
1857  Aiyanna Perkins           =  -0.42      317  |   -1.04 2477 |   +0.62 1031 |   -0.40 1546 |  Massachusetts
1858  Precious Omoshola         =  -0.42      204  |   -0.50 2033 |   +0.08 1542 |   +1.90 1324 |  Fordham
1859  Camille Nesmith           =  -0.42      160  |   -1.12 2541 |   +0.70  968 |   +6.56  945 |  SMU
1860  Chloe Gannon              =  -0.42      245  |   +0.42 1206 |   -0.85 2441 |   -7.64 2157 |  Southern Ind.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  McKenna Johnson           =  -0.42      124  |   -1.33 2674 |   +0.91  785 |   -4.33 1893 |  North Dakota St.
1862  Kamryn Corporan           =  -0.42      314  |   +0.38 1238 |   -0.81 2397 |   -5.34 1987 |  Jacksonville St.
1863  Delainey Miller           =  -0.43      304  |   +0.08 1482 |   -0.50 2115 |   -2.38 1715 |  Santa Clara
1864  Celena Grant              =  -0.43      248  |   +0.14 1425 |   -0.57 2179 |   -7.43 2137 |  Canisius
1865  Sienna Papanastasiou-Thom =  -0.43      279  |   +0.87  880 |   -1.30 2764 |   -0.00 1511 |  Vermont
1866  Janyah Bohanon            =  -0.43      376  |   +0.40 1228 |   -0.83 2420 |  -14.44 2575 |  Eastern Ill.
1867  Jenna Twedt               =  -0.43      264  |   +0.75  966 |   -1.18 2694 |  -11.09 2395 |  UNI
1868  Katarina Knezevic         =  -0.43      113  |   -0.16 1716 |   -0.27 1902 |   +6.55  948 |  VCU
1869  Avery Mier                =  -0.44      114  |   -1.12 2543 |   +0.69  980 |   -5.11 1963 |  Central Ark.
1870  Paris Lauro               =  -0.44      148  |   +0.70 1006 |   -1.14 2667 |   -2.44 1719 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Chelsy Singleton          =  -0.44      215  |   -0.59 2111 |   +0.15 1467 |  -11.22 2405 |  A&M-Corpus Christi
1872  Eva DeChent               =  -0.45      358  |   -0.13 1688 |   -0.32 1934 |   +2.44 1287 |  San Diego St.
1873  Grace Sundback            =  -0.45      176  |   -0.59 2118 |   +0.15 1466 |   +1.02 1410 |  Siena
1874  Kylie Marshall            =  -0.45      210  |   -1.11 2534 |   +0.66 1000 |   +5.36 1047 |  Southern Miss.
1875  Ofek Talker               =  -0.45      129  |   +0.34 1273 |   -0.79 2380 |   +5.64 1021 |  DePaul
1876  Kayte-Madison Bjornstad   =  -0.45      271  |   +0.10 1467 |   -0.55 2159 |   -8.22 2203 |  Samford
1877  Aoibhe Gormley            =  -0.45      146  |   +0.05 1507 |   -0.51 2118 |   -4.20 1878 |  Boston U.
1878  Hannah Coons              =  -0.46      210  |   +0.59 1085 |   -1.05 2617 |  -10.85 2367 |  Oral Roberts
1879  A'Maya Holton             =  -0.46      232  |   -0.29 1849 |   -0.17 1795 |   -5.58 2003 |  UIW
1880  Laura Hauge               =  -0.46      233  |   +0.12 1452 |   -0.58 2189 |   -3.31 1799 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Taliah Lee                =  -0.46      226  |   +0.00 1553 |   -0.46 2084 |  -10.62 2353 |  Lipscomb
1882  Kinley Paterson           =  -0.46      187  |   +0.27 1327 |   -0.74 2325 |   +1.17 1394 |  USC Upstate
1883  Joya Crawford             =  -0.47      276  |   +0.39 1235 |   -0.85 2450 |   +1.87 1328 |  Cincinnati
1884  Avery Gordon              =  -0.47      215  |   +0.01 1550 |   -0.47 2092 |   +4.12 1148 |  Purdue
1885  Stacy Chovino             =  -0.47      291  |   -0.37 1920 |   -0.09 1722 |   +5.63 1023 |  New Mexico St.
1886  Skylar Durley             =  -0.47      250  |   +0.03 1527 |   -0.50 2112 |  -13.46 2527 |  Penn St.
1887  Merceius Mili             =  -0.47      105  |   -0.09 1640 |   -0.38 1994 |  -16.61 2682 |  Wyoming
1888  Maria Anais Rodriguez     =  -0.47      252  |   -0.78 2272 |   +0.30 1295 |   -1.09 1607 |  Xavier
1889  Trinity Massenberg        =  -0.48      218  |   -0.11 1656 |   -0.37 1979 |   +1.86 1333 |  George Mason
1890  Skyla Tuthill             =  -0.48      360  |   -0.32 1879 |   -0.15 1782 |   -3.30 1798 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Makayla Johnson           =  -0.48      249  |   -1.39 2707 |   +0.91  780 |   +1.28 1382 |  George Mason
1892  Emilie Brzoňová           =  -0.48      144  |   -0.31 1867 |   -0.17 1794 |   +0.04 1506 |  Virginia
1893  Alaina Dadzie             =  -0.48      122  |   +0.76  952 |   -1.24 2735 |   -2.62 1738 |  Bucknell
1894  Karris Allen              =  -0.48      347  |   +0.53 1134 |   -1.01 2579 |  -14.09 2557 |  Southeast Mo. St.
1895  Madison Hurta             =  -0.48      148  |   +0.73  981 |   -1.21 2711 |   -4.86 1943 |  Houston Christian
1896  Mason Quinn               =  -0.49      301  |   +0.59 1092 |   -1.07 2627 |   +1.20 1392 |  Boise St.
1897  Anaya Harris              =  -0.49      168  |   +0.08 1481 |   -0.56 2176 |   -2.69 1746 |  Marshall
1898  Gianna Angiolet           =  -0.49      284  |   -0.12 1668 |   -0.37 1981 |  -12.42 2474 |  UTRGV
1899  Logan Luebbers Palmer     =  -0.49      237  |   -0.23 1782 |   -0.26 1889 |   -8.87 2237 |  Radford
1900  Naomi Benson              =  -0.49      136  |   -0.44 1980 |   -0.06 1681 |   +2.39 1294 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Olivia Tredrea            =  -0.50      179  |   -0.29 1848 |   -0.20 1836 |   -2.30 1709 |  North Ala.
1902  Zaviyana Madison          =  -0.50      207  |   -0.69 2196 |   +0.19 1417 |   -3.73 1830 |  UIW
1903  Aina Grane Torres         =  -0.50      196  |   -1.13 2549 |   +0.63 1024 |   -6.58 2078 |  Boston U.
1904  Inés Sotelo Míguez        =  -0.50      439  |   -0.26 1806 |   -0.24 1871 |   -7.85 2177 |  Stanford
1905  Grecia Ferrer Leal        =  -0.50      377  |   -2.23 3061 |   +1.73  339 |   +1.70 1348 |  FIU
1906  Maria Sánchez Pitarch     =  -0.51      336  |   +0.03 1533 |   -0.54 2148 |   -6.39 2064 |  Canisius
1907  Mia Gaines                =  -0.51      138  |   -0.88 2353 |   +0.37 1235 |   +0.84 1426 |  Southern Ill.
1908  Shaneka Campbell          =  -0.51      116  |   +0.61 1064 |   -1.12 2661 |   +2.44 1288 |  Richmond
1909  Peyton Hill               =  -0.51      381  |   +0.80  934 |   -1.31 2768 |  -10.86 2368 |  Eastern Mich.
1910  Karis Finley              =  -0.52      215  |   -0.78 2277 |   +0.27 1334 |   -3.10 1778 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Summah Hanson             =  -0.52      195  |   -1.09 2517 |   +0.57 1073 |   +1.53 1363 |  UC Irvine
1912  Kayanna Cox               =  -0.52      250  |   +0.33 1285 |   -0.85 2447 |   -2.14 1700 |  UIW
1913  Unique Horton             =  -0.52      312  |   -0.41 1958 |   -0.11 1736 |   -2.97 1768 |  Ga. Southern
1914  Emerald Parker            =  -0.52      330  |   -1.00 2436 |   +0.47 1142 |   +7.19  888 |  Texas A&M
1915  Jalei Pillow              =  -0.52      321  |   +1.34  620 |   -1.87 2988 |   -5.72 2018 |  FGCU
1916  Ruth Banjoko              =  -0.53      234  |   +0.19 1384 |   -0.72 2307 |  -13.07 2512 |  Ark.-Pine Bluff
1917  Maya Chocano              =  -0.53      163  |   -0.65 2159 |   +0.12 1499 |   -2.24 1706 |  Arkansas St.
1918  Amelia Raidaveta          =  -0.53      104  |   -0.22 1771 |   -0.31 1926 |   -6.23 2054 |  Nevada
1919  Gracyn Gilliard           =  -0.53      162  |   -0.30 1854 |   -0.24 1866 |  -16.08 2653 |  Stanford
1920  Jasmine Davis             =  -0.53      302  |   -0.43 1973 |   -0.11 1731 |  -13.90 2549 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Kendall Barnes            =  -0.53      130  |   -0.36 1910 |   -0.18 1812 |   -6.51 2074 |  Milwaukee
1922  Mary Gibbons              =  -0.54      311  |   -0.43 1969 |   -0.11 1739 |  -10.08 2314 |  Navy
1923  Ella Wickstrom            =  -0.54      238  |   -0.36 1914 |   -0.18 1807 |   -7.88 2178 |  Buffalo
1924  Camille Wiley             =  -0.54      118  |   -0.92 2377 |   +0.38 1228 |  -24.17 2976 |  LIU
1925  Lorena Awou               =  -0.54      128  |   +0.03 1532 |   -0.57 2182 |  +19.03  371 |  Baylor
1926  Brooke Murrell            =  -0.54      298  |   -0.46 2001 |   -0.08 1704 |   -9.97 2302 |  Denver
1927  Taylor Derkack            =  -0.54      172  |   -0.09 1636 |   -0.45 2069 |   -1.70 1663 |  Massachusetts
1928  Brynn Smith               =  -0.54      153  |   +0.13 1432 |   -0.68 2272 |   +5.48 1036 |  Portland
1929  Maeva Fotsa               =  -0.54      126  |   -0.33 1881 |   -0.22 1855 |   -7.64 2158 |  Robert Morris
1930  Bolanle Yussuf            =  -0.55      109  |   -0.92 2381 |   +0.38 1230 |  +11.14  661 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Taryn Campbell            =  -0.55      288  |   +0.50 1151 |   -1.05 2616 |  -12.89 2501 |  Central Conn. St.
1932  Kate Schat                =  -0.55      228  |   +0.33 1277 |   -0.88 2481 |   -2.99 1770 |  Santa Clara
1933  Ashley Garner             =  -0.55      277  |   -0.48 2017 |   -0.06 1692 |   +0.02 1509 |  UAB
1934  Grace Carstensen          =  -0.55      122  |   -1.49 2752 |   +0.93  761 |   -8.02 2186 |  Fla. Atlantic
1935  Laura Molnárová           =  -0.55      122  |   +0.18 1391 |   -0.74 2327 |  -18.56 2765 |  LIU
1936  Taylah Murtagh            =  -0.55      255  |   -0.80 2291 |   +0.25 1356 |   -7.24 2125 |  Manhattan
1937  Olivia McGhee             =  -0.55      189  |   -0.46 2002 |   -0.09 1720 |   +4.10 1149 |  Virginia
1938  Raven Sims                =  -0.56      232  |   +1.18  705 |   -1.73 2937 |  -13.42 2526 |  UT Martin
1939  Grace Koepke              =  -0.56      170  |   -0.73 2232 |   +0.18 1436 |  -11.56 2428 |  American
1940  Destinee Salgado          =  -0.56      142  |   +0.09 1471 |   -0.65 2256 |   -1.75 1668 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Malvina Haziri            =  -0.56      237  |   -0.31 1868 |   -0.25 1874 |   -5.98 2034 |  Washington St.
1942  Abbey Vallance            =  -0.56      193  |   -2.33 3086 |   +1.77  322 |   -4.47 1912 |  St. Thomas (MN)
1943  Keelie O'Hollaren         =  -0.56      383  |   -0.51 2047 |   -0.05 1673 |   -0.58 1560 |  Air Force
1944  Maiesha Washington        =  -0.57      216  |   -1.79 2914 |   +1.22  571 |   +0.19 1495 |  Missouri St.
1945  Khloe Lemon               =  -0.57      246  |   -0.18 1738 |   -0.39 2005 |   +2.93 1242 |  High Point
1946  Nevaeh Scott              =  -0.57      361  |   -0.27 1816 |   -0.30 1924 |   -8.99 2244 |  ULM
1947  Akilah Shelton            =  -0.57      281  |   -1.46 2739 |   +0.89  804 |   -2.61 1737 |  Bethune-Cookman
1948  Diamond Hunter            =  -0.57      114  |   -1.21 2602 |   +0.64 1016 |  -31.56 3119 |  Southern U.
1949  Mallory McQuietor         =  -0.58      286  |   +0.43 1204 |   -1.00 2575 |   -9.85 2292 |  Denver
1950  Avery Cooper              =  -0.58      124  |   +0.21 1372 |   -0.79 2377 |   -5.59 2005 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Crystal Hardy             =  -0.58      121  |   -1.31 2660 |   +0.73  944 |   -8.96 2240 |  N.C. A&T
1952  Promise Njoku             =  -0.58      154  |   -1.63 2813 |   +1.05  686 |   +5.56 1027 |  UNCW
1953  Anna Stromberg            =  -0.58      196  |   -0.36 1909 |   -0.23 1861 |   -9.97 2301 |  NIU
1954  Tessa Towers              =  -0.58      291  |   +0.33 1278 |   -0.91 2512 |   -6.95 2102 |  Ball St.
1955  Erin Sellers              =  -0.59      158  |   -0.40 1947 |   -0.19 1820 |   -4.67 1935 |  Seattle U
1956  Sydnie Rodriguez          =  -0.59      306  |   -0.22 1769 |   -0.36 1973 |   -7.63 2154 |  San Jose St.
1957  NiYonna Asbelle           =  -0.59      351  |   -0.52 2059 |   -0.06 1690 |  -13.62 2533 |  UNC Asheville
1958  Zaniyah Williams          =  -0.59      107  |   -0.38 1929 |   -0.21 1849 |   -1.97 1682 |  Auburn
1959  Hope Counts               =  -0.59      257  |   -0.05 1609 |   -0.54 2150 |  -11.08 2392 |  Lipscomb
1960  SAMIAH.PUCKETT            =  -0.60      100  |   -0.43 1976 |   -0.16 1791 |  -10.67 2355 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Indya Davis               =  -0.60      276  |   -1.18 2583 |   +0.59 1054 |  -19.59 2818 |  Central Mich.
1962  Shaena Brew               =  -0.60      323  |   +0.56 1110 |   -1.16 2680 |   -9.87 2293 |  Akron
1963  Ashlynn Chlarson          =  -0.60      166  |   -0.46 1999 |   -0.14 1766 |   +1.22 1388 |  Grand Canyon
1964  Liv Collins               =  -0.60      124  |   -0.41 1950 |   -0.20 1827 |  -17.04 2706 |  Portland St.
1965  Chloe Vasquez             =  -0.61      409  |   -0.71 2213 |   +0.10 1515 |   +0.47 1464 |  Iona
1966  Rachel Kaus               =  -0.61      295  |   -0.22 1764 |   -0.39 2006 |   -6.47 2070 |  Cornell
1967  Ana Beatriz Passos Alves  =  -0.61      110  |   -0.30 1856 |   -0.31 1933 |   +7.84  853 |  Idaho
1968  Grace Foster              =  -0.61      261  |   +0.10 1462 |   -0.71 2300 |   +1.85 1334 |  Boise St.
1969  Kyraha Parnell            =  -0.61      138  |   -0.04 1591 |   -0.57 2185 |   +4.36 1130 |  Furman
1970  Sophie Lentfer            =  -0.61      236  |   -0.88 2352 |   +0.27 1333 |   -3.32 1801 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Nina Horvath              =  -0.62      156  |   -1.04 2475 |   +0.42 1190 |   -4.63 1929 |  East Texas A&M
1972  Breaunna Ward             =  -0.62      156  |   -1.34 2677 |   +0.72  953 |   -1.19 1617 |  FIU
1973  Zanai Barnett-Gay         =  -0.62      333  |   -0.16 1710 |   -0.46 2083 |   -5.96 2032 |  Navy
1974  Amaya Williams            =  -0.62      187  |   -0.06 1612 |   -0.56 2173 |   -2.78 1750 |  UT Arlington
1975  Harisa Mehmedovic         =  -0.62       99  |   -1.00 2439 |   +0.37 1237 |  -16.16 2660 |  UC Riverside
1976  MG Talle                  =  -0.63      333  |   -0.43 1967 |   -0.20 1835 |   +4.48 1122 |  Dayton
1977  Kennedy Hall              =  -0.63      146  |   +0.01 1551 |   -0.63 2239 |   -3.93 1853 |  Hampton
1978  Aiyanna Culver            =  -0.63      119  |   +0.33 1279 |   -0.96 2543 |   -7.42 2135 |  ULM
1979  Stephany Goncalves        =  -0.63      221  |   -0.67 2180 |   +0.04 1583 |   -6.49 2072 |  Tarleton St.
1980  Jade Rucker               =  -0.63      237  |   -1.75 2895 |   +1.12  640 |   +0.25 1487 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Juju Leroux               =  -0.63      322  |   -0.26 1809 |   -0.37 1987 |   -3.34 1804 |  Fla. Atlantic
1982  Carla Viegas              =  -0.64      403  |   +0.22 1362 |   -0.86 2462 |   +1.69 1350 |  Duquesne
1983  MADDIE.LEACH              =  -0.64      198  |   -0.13 1682 |   -0.51 2122 |   +6.74  935 |  James Madison
1984  Nia Chima                 =  -0.64      286  |   -0.68 2186 |   +0.04 1580 |   -0.72 1573 |  UMass Lowell
1985  Katka Sediva              =  -0.64      147  |   -0.69 2197 |   +0.05 1572 |   +2.08 1314 |  Purdue
1986  Amaya Harris              =  -0.65      354  |   -0.52 2056 |   -0.12 1757 |  -15.50 2633 |  N.C. Central
1987  Jada Mills                =  -0.65      157  |   -0.95 2406 |   +0.30 1298 |  -16.52 2674 |  Saint Peter's
1988  Lola Bond                 =  -0.65      104  |   +0.07 1487 |   -0.72 2301 |   -4.23 1883 |  Western Ky.
1989  Aina Perez Mesquida       =  -0.65      245  |   -0.98 2423 |   +0.33 1278 |   +0.31 1482 |  Rider
1990  Yves Cox                  =  -0.66      152  |   -0.24 1788 |   -0.41 2036 |   -9.07 2248 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Sidney Quinn              =  -0.66      104  |   -0.50 2029 |   -0.17 1792 |  -10.95 2380 |  Navy
1992  Brianna Byars             =  -0.66      502  |   +0.22 1367 |   -0.88 2477 |   +0.85 1425 |  Georgetown
1993  Kenleigh Woods            =  -0.67      311  |   -0.66 2172 |   -0.01 1632 |   -0.65 1567 |  Eastern Ky.
1994  Preslee Hartsock          =  -0.67      292  |   -0.14 1692 |   -0.53 2145 |  -11.05 2389 |  Oral Roberts
1995  Hayden Hearst             =  -0.67      126  |   +0.29 1313 |   -0.97 2548 |  +10.76  684 |  Texas St.
1996  Silvia Gonzalez           =  -0.68      334  |   -0.08 1633 |   -0.59 2195 |   -0.79 1582 |  Cleveland St.
1997  Liv Yergensen             =  -0.68      221  |   -1.49 2753 |   +0.80  875 |   -4.07 1863 |  Pacific
1998  Jelena Savic              =  -0.68      213  |   -0.92 2375 |   +0.23 1369 |   +3.08 1234 |  Sacramento St.
1999  Fatima Ibrahim            =  -0.68      143  |   +0.15 1419 |   -0.84 2432 |   +4.88 1094 |  Dayton
2000  Fernanda Ovalle           =  -0.69      347  |   -0.26 1808 |   -0.43 2048 |  -10.61 2351 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Delaney Arredondo         =  -0.69      165  |   -0.96 2412 |   +0.27 1327 |   -7.49 2139 |  Nevada
2002  Mia Gestosani             =  -0.69      337  |   -1.41 2716 |   +0.72  950 |   +3.60 1195 |  NJIT
2003  Anja Djukic               =  -0.69      265  |   -0.68 2184 |   -0.02 1636 |   -5.58 2004 |  Coastal Carolina
2004  Sierra Carson             =  -0.70      170  |   -1.19 2590 |   +0.49 1132 |   -1.37 1631 |  Dartmouth
2005  Cristina Jones            =  -0.70      390  |   +0.52 1136 |   -1.22 2722 |   -0.52 1553 |  Seattle U
2006  Denver Carlton            =  -0.70      210  |   -0.59 2117 |   -0.11 1735 |   +0.66 1448 |  William & Mary
2007  Ava Marr                  =  -0.70      295  |   +0.04 1519 |   -0.74 2335 |   +9.95  724 |  Fresno St.
2008  Marley Long               =  -0.71      183  |   -0.33 1882 |   -0.38 1995 |   -1.12 1610 |  William & Mary
2009  Chloe Chard Peloquin      =  -0.71      142  |   -0.61 2133 |   -0.10 1727 |  -19.84 2830 |  UT Martin
2010  Saniya Jackson            =  -0.71      340  |   +1.44  570 |   -2.15 3057 |   -8.06 2193 |  Troy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Grace O'Gara              =  -0.71      422  |   +0.53 1132 |   -1.24 2728 |   -0.03 1513 |  West Ga.
2012  Kam'Ren Rhodes            =  -0.72      144  |   +0.23 1357 |   -0.95 2530 |  -11.00 2388 |  Akron
2013  Micaela Carter            =  -0.72      423  |   +0.46 1177 |   -1.18 2696 |   -8.49 2215 |  Kansas City
2014  Idaysia Mercer            =  -0.72      226  |   -0.47 2004 |   -0.25 1883 |   -6.28 2058 |  Longwood
2015  Ryiah Wilson              =  -0.72      199  |   -1.57 2784 |   +0.85  842 |   -8.00 2184 |  Winthrop
2016  MELONEY.THAMES            =  -0.72      324  |   -0.32 1870 |   -0.41 2024 |   +3.63 1193 |  Southern Miss.
2017  Madison Williams          =  -0.72      182  |   +0.34 1270 |   -1.06 2624 |   -4.30 1889 |  UIW
2018  D'Asia Thomas-Harris      =  -0.72      257  |   -0.88 2356 |   +0.16 1452 |   +6.27  970 |  Arkansas
2019  Brooklin Dailey           =  -0.72      347  |   -0.68 2187 |   -0.04 1664 |   -3.26 1794 |  Drake
2020  Mya Zaccagnini            =  -0.73      203  |   +0.67 1028 |   -1.39 2802 |   -5.05 1959 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Mylea Monahan             =  -0.73      377  |   -1.00 2438 |   +0.27 1335 |   -3.69 1829 |  Drake
2022  Jocelyn Tate              =  -0.73      222  |   -1.03 2469 |   +0.30 1308 |  -29.76 3101 |  Southern U.
2023  Maeve McErlane            =  -0.74      111  |   -0.99 2434 |   +0.26 1347 |   +5.82 1008 |  Colorado
2024  Anika Hyland              =  -0.74      157  |   -1.11 2536 |   +0.37 1233 |   -8.02 2185 |  SFA
2025  Milagros Morell           =  -0.74      243  |   +0.07 1485 |   -0.81 2401 |  -10.90 2372 |  Oakland
2026  Mirembe Twehamye Montanan =  -0.74      303  |   +0.75  964 |   -1.49 2851 |  -14.37 2569 |  Utah St.
2027  Yaiza Paredes Diaz        =  -0.74      152  |   -1.11 2538 |   +0.37 1234 |   +3.58 1198 |  Southern Ill.
2028  Amaya Lacy                =  -0.74      103  |   -0.80 2289 |   +0.06 1562 |   -5.37 1991 |  Wichita St.
2029  Keandra Koorits           =  -0.74      201  |   +0.06 1495 |   -0.81 2395 |   +0.58 1455 |  Pepperdine
2030  Miya Giles-Jones          =  -0.75      215  |   -0.71 2211 |   -0.04 1658 |  -13.72 2539 |  Florida A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Aniya Hubbard             =  -0.75      364  |   -0.12 1675 |   -0.62 2229 |   -7.24 2123 |  Troy
2032  Layla Gold                =  -0.75      258  |   -0.77 2269 |   +0.03 1593 |  -12.78 2497 |  Oakland
2033  Da'Brya Clark             =  -0.75      235  |   -0.71 2219 |   -0.04 1656 |   -2.47 1724 |  Charlotte
2034  Mahaila Harrison          =  -0.75      359  |   -0.08 1625 |   -0.68 2271 |   -7.60 2152 |  Nevada
2035  Audrey Shindelar          =  -0.76      263  |   +0.52 1139 |   -1.28 2751 |   -5.17 1968 |  South Dakota St.
2036  Callie Levin              =  -0.76      348  |   +0.90  856 |   -1.66 2912 |  -10.81 2358 |  UNI
2037  Denver Anderson           =  -0.76      271  |   -0.59 2110 |   -0.18 1811 |   -5.02 1954 |  Southern Utah
2038  Leyla Minor               =  -0.76      253  |   -0.56 2091 |   -0.20 1831 |   -4.56 1923 |  UNC Greensboro
2039  Gabriella Morales         =  -0.77      120  |   -0.35 1903 |   -0.41 2031 |  -10.36 2339 |  Jacksonville St.
2040  Antil Snoddy              =  -0.77      198  |   +0.08 1476 |   -0.85 2445 |   +1.56 1361 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Maxine Sutisna            =  -0.77      126  |   -0.07 1619 |   -0.70 2287 |   -4.72 1938 |  Cal St. Fullerton
2042  Tiarna Chambers-Desmond   =  -0.77      159  |   -0.71 2214 |   -0.06 1686 |   -5.35 1988 |  UNC Greensboro
2043  Amiyah Donaldson          =  -0.77      161  |   -1.78 2910 |   +1.01  713 |   -3.98 1858 |  Hampton
2044  Chanel Ndi                =  -0.77      133  |   -0.42 1959 |   -0.36 1968 |   -9.08 2251 |  Col. of Charleston
2045  Braylee Winfrey           =  -0.78      301  |   +0.05 1513 |   -0.83 2419 |   -6.13 2050 |  SFA
2046  Ava Thomas                =  -0.78      244  |   +0.10 1469 |   -0.88 2473 |   -7.28 2128 |  Quinnipiac
2047  Elizaveta Filchagina      =  -0.78      120  |   -0.32 1875 |   -0.46 2079 |   -9.33 2268 |  Washington St.
2048  Mallory Heise             =  -0.79      105  |   -1.95 2974 |   +1.16  608 |   -4.65 1931 |  St. Bonaventure
2049  Cristina Sánchez Cerqueir =  -0.79      261  |   -1.93 2966 |   +1.14  624 |   -9.92 2299 |  San Jose St.
2050  Xai Whitfield             =  -0.79      325  |   -0.26 1799 |   -0.53 2144 |   -2.95 1766 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Laila Tull                =  -0.79      177  |   -0.82 2312 |   +0.03 1589 |  -17.35 2716 |  Gardner-Webb
2052  Jordyn Dyer               =  -0.79      298  |   -0.39 1934 |   -0.40 2020 |   -4.47 1913 |  Pacific
2053  Mearah Whitehead          =  -0.79      343  |   +0.34 1267 |   -1.13 2665 |   -9.08 2250 |  Wofford
2054  Maddie Fitzpatrick        =  -0.80      414  |   -0.68 2189 |   -0.11 1741 |   -8.94 2238 |  Maine
2055  Denika Lightbourne        =  -0.80      342  |   -0.02 1578 |   -0.77 2367 |   -5.30 1983 |  FGCU
2056  Jenna Hopp                =  -0.80      197  |   -0.29 1845 |   -0.51 2125 |   -0.67 1570 |  South Dakota
2057  Ineivi Plata              =  -0.80      209  |   -0.26 1807 |   -0.55 2156 |  -17.70 2727 |  Saint Peter's
2058  Sa'lah Hemingway          =  -0.81      281  |   +0.04 1523 |   -0.85 2439 |   -5.31 1984 |  Howard
2059  Kenaya Klintman           =  -0.81      352  |   -0.50 2036 |   -0.31 1925 |  -12.82 2499 |  Georgia St.
2060  Karma Wynn                =  -0.81      236  |   -0.43 1974 |   -0.38 1997 |  -12.41 2473 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Madison Austin            =  -0.81      146  |   +0.18 1394 |   -1.00 2566 |   +2.46 1286 |  Illinois St.
2062  Jorynn Ross               =  -0.82      141  |   -0.42 1963 |   -0.39 2011 |   +2.66 1270 |  Houston
2063  Savanna Jones             =  -0.82      179  |   -0.60 2126 |   -0.22 1854 |   +1.74 1343 |  Seton Hall
2064  Drew Alexander            =  -0.82      113  |   -0.15 1706 |   -0.67 2268 |  -12.75 2494 |  N.C. A&T
2065  Zeynep Ozel               =  -0.82      350  |   -0.24 1791 |   -0.58 2190 |   -3.88 1848 |  Dartmouth
2066  Mia Davis                 =  -0.83      300  |   +0.33 1276 |   -1.16 2684 |   -8.27 2204 |  Old Dominion
2067  Sophia Pearl              =  -0.83      365  |   +0.17 1398 |   -1.00 2574 |   +5.58 1026 |  Furman
2068  Tyja Beans                =  -0.83      149  |   +0.12 1449 |   -0.96 2535 |   -9.21 2258 |  Col. of Charleston
2069  Eunicia Salgado           =  -0.84      358  |   -0.13 1680 |   -0.71 2299 |   +1.15 1397 |  Boston College
2070  Dylan Philip              =  -0.84      149  |   -0.89 2361 |   +0.06 1567 |   -7.55 2145 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Sa'Mahn Johnson           =  -0.84      296  |   -0.12 1667 |   -0.72 2305 |   -8.60 2221 |  NIU
2072  Kennedi Alexander         =  -0.84      293  |   +0.07 1484 |   -0.91 2513 |   -5.02 1956 |  Lamar University
2073  Janna Vogelaar            =  -0.85      310  |   -0.27 1820 |   -0.58 2186 |   -6.04 2043 |  Col. of Charleston
2074  Lori Zlatoper             =  -0.85      102  |   -1.18 2585 |   +0.34 1266 |  -16.78 2688 |  A&M-Corpus Christi
2075  Autumn McCall             =  -0.85      224  |   -0.84 2329 |   -0.01 1625 |   -5.16 1967 |  St. Thomas (MN)
2076  Shakirah Edwards          =  -0.85      302  |   -1.10 2529 |   +0.25 1350 |   -8.06 2195 |  Troy
2077  ReRe Jennings             =  -0.85      104  |   -0.06 1615 |   -0.79 2382 |   -7.43 2138 |  Ohio
2078  Valencia Fontenelle-Posso =  -0.86      251  |   -0.59 2113 |   -0.27 1901 |  -13.56 2529 |  McNeese
2079  Carla Ramirez             =  -0.86      374  |   -1.30 2653 |   +0.44 1166 |  -10.02 2307 |  New Haven
2080  Finley van Bree           =  -0.86      168  |   -0.83 2322 |   -0.03 1644 |   +0.45 1467 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Samari Bankhead           =  -0.86      256  |   +1.43  576 |   -2.29 3104 |   -2.84 1759 |  Seton Hall
2082  Christina Liggio          =  -0.87      168  |   -1.12 2545 |   +0.26 1344 |   -8.28 2205 |  Navy
2083  Mame Kane                 =  -0.87      163  |   -1.12 2539 |   +0.24 1358 |  -28.16 3080 |  Texas Southern
2084  Parris Parham             =  -0.87      365  |   -0.83 2315 |   -0.05 1670 |   -0.15 1516 |  West Ga.
2085  Ari Turla                 =  -0.87      104  |   +0.09 1473 |   -0.96 2544 |  -11.12 2397 |  FGCU
2086  Faith Carson              =  -0.87      100  |   -0.83 2323 |   -0.04 1657 |   -6.53 2076 |  UT Arlington
2087  Kodee Williams-Sefo       =  -0.87      157  |   -0.96 2413 |   +0.09 1534 |   -0.30 1533 |  Xavier
2088  Kourtney Grossman         =  -0.88      284  |   -0.83 2324 |   -0.04 1662 |   +4.61 1109 |  Eastern Wash.
2089  Somah Kamara              =  -0.88      385  |   -0.50 2034 |   -0.38 1991 |  -13.37 2525 |  Tennessee St.
2090  Monajah Ford              =  -0.88      433  |   -1.74 2892 |   +0.86  827 |   -6.91 2097 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  April Edwards             =  -0.88      222  |   -0.57 2100 |   -0.31 1929 |   -4.26 1886 |  Howard
2092  Anaya Karriem             =  -0.88      184  |   -0.76 2256 |   -0.12 1753 |   -9.55 2280 |  N.C. A&T
2093  Carol Silva               =  -0.89      298  |   -0.35 1906 |   -0.53 2146 |   -2.32 1714 |  Bowling Green
2094  Nikola Zdenkova           =  -0.89      129  |   -0.16 1712 |   -0.73 2320 |  -16.97 2701 |  Saint Peter's
2095  Alex Brown                =  -0.89      160  |   -1.10 2526 |   +0.21 1391 |   -2.12 1696 |  Stony Brook
2096  Aidan Langley             =  -0.89      244  |   -0.80 2292 |   -0.09 1718 |   -7.37 2132 |  Loyola Maryland
2097  Carolina Williams         =  -0.89      268  |   -1.19 2588 |   +0.30 1311 |   +2.88 1247 |  New Hampshire
2098  Amani Williams            =  -0.89      118  |   -1.02 2457 |   +0.12 1494 |  -14.14 2560 |  ULM
2099  Johlana Tatum             =  -0.89      166  |   -1.31 2655 |   +0.41 1199 |  -20.17 2841 |  Grambling
2100  Skyler Walker             =  -0.90      191  |   -1.12 2547 |   +0.23 1377 |  -20.13 2838 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Cristina Osazuwa          =  -0.90      174  |   -0.65 2160 |   -0.25 1879 |   +4.96 1087 |  Kansas St.
2102  Rania Curry               =  -0.90      161  |   -0.53 2060 |   -0.37 1990 |   -9.78 2289 |  N.C. A&T
2103  Gabby Scott               =  -0.90      124  |   +0.40 1226 |   -1.30 2766 |   -4.45 1908 |  UMBC
2104  Mariyah Brown             =  -0.90      120  |   -0.07 1621 |   -0.83 2428 |  -17.04 2705 |  Jacksonville
2105  Mya Hamilton              =  -0.91      193  |   -0.29 1852 |   -0.61 2214 |   -7.59 2149 |  Winthrop
2106  Esther Kursite            =  -0.91      217  |   -0.88 2355 |   -0.02 1640 |  -14.50 2580 |  South Alabama
2107  Daria Shishkina           =  -0.91      379  |   -0.74 2237 |   -0.17 1797 |   -4.18 1875 |  UAlbany
2108  Abigail Holtman           =  -0.91      320  |   -0.82 2305 |   -0.09 1721 |   -0.81 1584 |  Mercer
2109  Nuria Ausaverri           =  -0.91      114  |   -0.32 1876 |   -0.59 2198 |   -0.27 1529 |  Boston College
2110  Gianna Nichols            =  -0.92      360  |   +0.11 1454 |   -1.03 2604 |  -14.69 2595 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Grace O'Sullivan          =  -0.92      318  |   +0.40 1230 |   -1.31 2771 |   +1.63 1352 |  Princeton
2112  Emilie Beggs              =  -0.92      100  |   +0.38 1243 |   -1.30 2761 |   +0.41 1472 |  San Francisco
2113  Ava Markowski             =  -0.92      283  |   -0.05 1605 |   -0.87 2467 |  -11.81 2444 |  Omaha
2114  Emma Bryant               =  -0.92      118  |   -2.07 3019 |   +1.15  617 |   -4.58 1926 |  Idaho St.
2115  Trinity Vance             =  -0.92      271  |   +0.24 1352 |   -1.16 2681 |   -6.33 2061 |  Old Dominion
2116  Jamiria Jones             =  -0.92      314  |   -1.11 2532 |   +0.18 1428 |   -2.04 1688 |  Ga. Southern
2117  Kyra Perkins              =  -0.92      268  |   +0.31 1300 |   -1.23 2727 |   -1.65 1656 |  Ga. Southern
2118  Trinity Jones             =  -0.92      147  |   -0.04 1595 |   -0.88 2483 |   -2.90 1764 |  Cornell
2119  Zoe Richardson            =  -0.93      149  |   -1.70 2862 |   +0.77  914 |   -3.64 1826 |  USC Upstate
2120  Lilah Turnbull            =  -0.93      226  |   -1.90 2953 |   +0.97  741 |  -21.41 2880 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Leah West                 =  -0.93      102  |   +0.57 1100 |   -1.50 2854 |  -16.90 2695 |  Belmont
2122  Danielle Bennett          =  -0.93      157  |   -0.49 2028 |   -0.44 2059 |   -4.18 1874 |  Nicholls
2123  KP Parr                   =  -0.94       99  |   -0.39 1938 |   -0.55 2163 |  -31.33 3117 |  Northwestern St.
2124  Mackenzie Blackford       =  -0.94      316  |   -0.55 2084 |   -0.39 2007 |   -3.78 1839 |  Robert Morris
2125  Alexis Riggs              =  -0.95      140  |   -0.70 2202 |   -0.25 1882 |   -4.46 1911 |  VCU
2126  Olivia DiFranco           =  -0.95      100  |   -2.33 3083 |   +1.38  485 |   -5.80 2024 |  St. Bonaventure
2127  Celaine Ricco             =  -0.95      127  |   -1.01 2453 |   +0.06 1561 |   +8.58  806 |  Syracuse
2128  Jaidyn Elam               =  -0.96      122  |   -0.95 2405 |   -0.01 1628 |   -4.56 1922 |  Arkansas St.
2129  Jayleen Jones             =  -0.96      304  |   +0.11 1459 |   -1.07 2625 |  -19.28 2805 |  Coppin St.
2130  Natalia Hall-Rosa         =  -0.96      111  |   +0.26 1334 |   -1.22 2724 |   -2.89 1763 |  Boston College


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Lilly Thomas              =  -0.96      298  |   +1.35  611 |   -2.32 3108 |   -8.84 2234 |  Quinnipiac
2132  Nora Arozena              =  -0.96      129  |   -0.95 2408 |   -0.01 1631 |   -3.90 1849 |  Boston College
2133  Camryn O'Neil             =  -0.96      225  |   -0.68 2183 |   -0.29 1911 |  -15.24 2619 |  Jackson St.
2134  Taylor Smith              =  -0.96      324  |   -0.14 1694 |   -0.83 2416 |   -2.00 1685 |  Gonzaga
2135  Petra Bozan               =  -0.96      351  |   +0.05 1510 |   -1.01 2588 |  -14.53 2581 |  Penn St.
2136  Sira Diarra               =  -0.97      104  |   -1.01 2449 |   +0.04 1581 |   -6.02 2039 |  Robert Morris
2137  Angelina Pelayo           =  -0.97      170  |   -0.64 2151 |   -0.34 1947 |  -11.24 2407 |  Wofford
2138  Fantasia James            =  -0.98      217  |   -1.23 2614 |   +0.25 1349 |   -3.02 1773 |  FIU
2139  Maria Serrano             =  -0.98      225  |   -1.38 2697 |   +0.40 1210 |  -22.39 2916 |  Evansville
2140  Peyton Bradley            =  -0.98      303  |   +0.49 1159 |   -1.47 2843 |   -0.65 1568 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Mya Moore                 =  -0.98      148  |   -0.94 2400 |   -0.04 1654 |   -3.50 1817 |  Xavier
2142  Christa Ramos             =  -0.99      101  |   -0.74 2238 |   -0.25 1873 |  -17.77 2730 |  Central Conn. St.
2143  Maleyni Tolliver          =  -0.99      214  |   -0.53 2063 |   -0.46 2080 |  -11.69 2435 |  San Jose St.
2144  Taylor Ross               =  -0.99      207  |   +0.30 1309 |   -1.29 2754 |   -7.51 2143 |  UTSA
2145  Jovana Spasovski          =  -0.99      179  |   -0.93 2394 |   -0.05 1676 |   -9.24 2260 |  Tarleton St.
2146  Karissa Antoine           =  -0.99      274  |   -0.51 2048 |   -0.47 2093 |   +0.44 1470 |  Siena
2147  Victoria Rivera           =  -0.99      212  |   -1.40 2712 |   +0.41 1194 |  -10.95 2381 |  Pacific
2148  Dagny Slomack             =  -0.99      192  |   -0.31 1869 |   -0.67 2270 |   +2.83 1254 |  UMBC
2149  Audrey Shields            =  -0.99      146  |   -0.43 1977 |   -0.56 2165 |   -8.06 2194 |  Providence
2150  Ella Corry                =  -0.99      319  |   +0.13 1437 |   -1.12 2659 |   -9.05 2246 |  Buffalo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Kennedy Lee               =  -0.99      214  |   -1.27 2641 |   +0.28 1326 |   -0.52 1552 |  San Diego St.
2152  Carly Sweazie             =  -0.99      119  |   -0.54 2076 |   -0.45 2072 |   -2.85 1761 |  NJIT
2153  Justine Henry             =  -0.99      409  |   -0.10 1650 |   -0.89 2493 |   -6.46 2069 |  Marist
2154  Genevive Wedemeyer        =  -1.00      261  |   -0.62 2141 |   -0.38 1993 |   +2.82 1257 |  Bryant
2155  T'yana Todd               =  -1.00      299  |   +0.27 1331 |   -1.27 2748 |   +0.72 1438 |  Grand Canyon
2156  Jalyn Brown               =  -1.00      253  |   +0.73  980 |   -1.73 2936 |   -2.60 1733 |  UT Arlington
2157  Nevaeh Wingate            =  -1.00      211  |   -2.30 3077 |   +1.30  527 |  -11.88 2446 |  NIU
2158  Madison Bob               =  -1.00      255  |   -0.05 1598 |   -0.96 2538 |   +0.35 1476 |  George Mason
2159  Ta'Niyah Davis            =  -1.01      152  |   +0.07 1488 |   -1.08 2630 |   -7.15 2115 |  Arkansas St.
2160  Talasia Thomas            =  -1.01      186  |   -0.88 2351 |   -0.13 1762 |  -10.45 2343 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Mya Jones                 =  -1.01      231  |   +0.02 1542 |   -1.03 2608 |   -1.44 1636 |  West Ga.
2162  Madyson Elliott           =  -1.01      190  |   -0.18 1739 |   -0.83 2430 |  -11.54 2425 |  Kennesaw St.
2163  Dylan Swindle             =  -1.02      325  |   +0.30 1303 |   -1.32 2774 |   -4.42 1904 |  Cal St. Fullerton
2164  Ali'a Matavao             =  -1.02      128  |   -1.84 2933 |   +0.82  862 |   -3.67 1828 |  LMU (CA)
2165  Taryn Bond                =  -1.02      172  |   -1.17 2569 |   +0.15 1461 |  -11.15 2399 |  Hawaii
2166  Gentry Baldwin            =  -1.02      417  |   -0.00 1557 |   -1.02 2592 |  -12.67 2490 |  Oral Roberts
2167  Peyton Hoblock            =  -1.02      187  |   -1.02 2461 |   +0.00 1616 |   -5.33 1986 |  Dartmouth
2168  LAKIARA ALEXANDER         =  -1.02      327  |   -0.01 1567 |   -1.01 2584 |  -13.69 2535 |  Tennessee St.
2169  Cam Ward                  =  -1.02      279  |   +0.54 1127 |   -1.56 2876 |   -7.58 2148 |  Jacksonville St.
2170  Makenzie Luehring         =  -1.03      336  |   -0.16 1715 |   -0.87 2466 |  -12.13 2462 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Asianae Nicholson         =  -1.03      207  |   -1.10 2524 |   +0.06 1556 |  -23.55 2952 |  Alabama A&M
2172  Angela Le Faou            =  -1.03      234  |   -0.16 1717 |   -0.87 2468 |  -11.28 2412 |  Loyola Chicago
2173  Brooklyn Vaughn           =  -1.04      335  |   +0.11 1455 |   -1.15 2672 |   -8.84 2235 |  Loyola Chicago
2174  Reese Downey              =  -1.04      418  |   -2.06 3016 |   +1.02  696 |   -9.18 2256 |  FDU
2175  Ema Karim                 =  -1.05      269  |   -0.18 1740 |   -0.87 2465 |   -0.15 1518 |  Hofstra
2176  Kaylani Polk              =  -1.05      195  |   -0.25 1792 |   -0.80 2389 |  -15.98 2647 |  UC Riverside
2177  Jazlyn Powell             =  -1.05      147  |   -0.68 2191 |   -0.36 1974 |  -12.11 2460 |  Lindenwood
2178  Tegan Young               =  -1.05      180  |   -0.85 2334 |   -0.20 1826 |   -7.78 2169 |  UC Davis
2179  Hildur Gunnsteinsdóttir   =  -1.05      258  |   -0.44 1982 |   -0.61 2211 |   -6.90 2096 |  Boston U.
2180  Jade Crook                =  -1.05      239  |   -0.32 1874 |   -0.73 2319 |   +6.66  939 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Ava Renninger             =  -1.05      124  |   +0.68 1019 |   -1.74 2940 |   -5.71 2015 |  Towson
2182  Eve Blagrove              =  -1.05      237  |   -0.30 1853 |   -0.76 2349 |  -10.87 2369 |  San Jose St.
2183  Tatiana Collazo           =  -1.06      186  |   -1.67 2845 |   +0.61 1040 |   -4.78 1940 |  UTEP
2184  Aaryn Battle              =  -1.06      279  |   -1.70 2868 |   +0.65 1009 |   -6.42 2068 |  Hampton
2185  Makayla Roberson          =  -1.06      310  |   +0.05 1512 |   -1.10 2647 |   -9.29 2266 |  Samford
2186  Jesstynie Scott           =  -1.06      308  |   -0.85 2336 |   -0.20 1838 |   -7.23 2122 |  Longwood
2187  Kennedy Herrig            =  -1.06      137  |   -0.09 1639 |   -0.97 2546 |  -12.89 2502 |  Western Ill.
2188  Helena Keane              =  -1.06      142  |   -1.06 2497 |   +0.00 1615 |   -0.20 1525 |  Yale
2189  Kayla Washington          =  -1.06      142  |   +0.44 1190 |   -1.51 2857 |  -12.33 2470 |  Longwood
2190  Zoey Rixter               =  -1.06      231  |   -1.31 2666 |   +0.25 1353 |   -6.08 2047 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Lisa Thompson             =  -1.07      212  |   -0.28 1832 |   -0.79 2381 |  -16.52 2673 |  Utah St.
2192  Ella Kreuzer              =  -1.07      254  |   -0.18 1737 |   -0.89 2488 |   -5.95 2031 |  Bucknell
2193  Karis Thomas              =  -1.07      296  |   -0.36 1916 |   -0.71 2294 |   -2.66 1743 |  Purdue Fort Wayne
2194  Anna McCarn               =  -1.08      193  |   -1.46 2735 |   +0.38 1227 |  -12.38 2471 |  Lindenwood
2195  Aminata Sowe              =  -1.08      346  |   -0.60 2121 |   -0.48 2096 |   -4.46 1910 |  Louisiana
2196  Anilys Rolon              =  -1.08      245  |   -0.83 2318 |   -0.25 1876 |   -7.07 2108 |  Col. of Charleston
2197  Jasmine Mckay             =  -1.08      280  |   -0.77 2262 |   -0.31 1928 |  -12.98 2506 |  New Haven
2198  Sanyiah Littlejohn        =  -1.08      142  |   -0.28 1837 |   -0.80 2390 |  -11.27 2410 |  Delaware
2199  Jakyra Jackson            =  -1.08      309  |   -0.04 1594 |   -1.04 2610 |  -14.10 2558 |  Ark.-Pine Bluff
2200  Lexi Carnegie             =  -1.08      195  |   -0.19 1745 |   -0.89 2494 |   +2.02 1320 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Vanessa Sepulveda         =  -1.08      186  |   -0.93 2390 |   -0.15 1776 |  -12.92 2505 |  Old Dominion
2202  Kiyah Lewis               =  -1.08      150  |   -0.10 1654 |   -0.98 2555 |   -4.10 1867 |  Ga. Southern
2203  Erica Hall                =  -1.08      296  |   +0.56 1111 |   -1.64 2909 |   -9.97 2303 |  Mercyhurst
2204  Maddie Heiss              =  -1.09      349  |   -0.17 1721 |   -0.92 2515 |  -10.16 2320 |  Wofford
2205  Kailey Starks             =  -1.09      297  |   -0.16 1708 |   -0.93 2527 |   -3.97 1857 |  Western Mich.
2206  Olivia Flynn              =  -1.09      253  |   +0.02 1541 |   -1.11 2653 |   -6.92 2099 |  IU Indy
2207  Tess Wiczek               =  -1.09      277  |   +0.66 1034 |   -1.75 2945 |  -11.58 2430 |  Lipscomb
2208  Erica King                =  -1.09      285  |   -0.66 2174 |   -0.43 2055 |   -6.00 2036 |  Youngstown St.
2209  Alena Fusetti             =  -1.10      240  |   -0.54 2072 |   -0.56 2166 |   -8.31 2207 |  Mercyhurst
2210  Kendall Lacoste           =  -1.10      156  |   -0.82 2313 |   -0.28 1903 |  -12.69 2491 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Brooklyn Fely             =  -1.10      335  |   -0.10 1649 |   -1.00 2573 |   -5.72 2017 |  Southern Utah
2212  Nika Lokica               =  -1.10      399  |   +0.61 1073 |   -1.71 2927 |   -2.30 1712 |  Purdue Fort Wayne
2213  Aniya Palmer              =  -1.10      165  |   -1.77 2902 |   +0.67  994 |  -16.42 2669 |  Alabama A&M
2214  Justus Fitzgerald         =  -1.10      124  |   -1.10 2527 |   +0.00 1613 |   -9.28 2264 |  Hampton
2215  Kiarra McElrath           =  -1.10      314  |   -1.72 2885 |   +0.62 1030 |   -5.22 1974 |  Hampton
2216  Joi Williams              =  -1.10      381  |   -0.20 1751 |   -0.90 2500 |   -6.48 2071 |  App State
2217  Molly Mescall             =  -1.10      181  |   -2.01 3000 |   +0.91  792 |   -7.69 2162 |  Canisius
2218  Ophir Weintraub           =  -1.11      198  |   -1.90 2955 |   +0.79  889 |  -15.83 2640 |  FDU
2219  Shanaii Gamble            =  -1.11      320  |   -0.83 2321 |   -0.28 1908 |  -20.47 2849 |  Coppin St.
2220  Ashari Cassell            =  -1.12      224  |   -0.66 2171 |   -0.46 2077 |   -6.81 2093 |  Cal St. Fullerton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Addison Godby             =  -1.12      260  |   -1.96 2980 |   +0.84  847 |  -15.63 2638 |  Stetson
2222  Shyla Montgomery          =  -1.13      433  |   -1.13 2556 |   +0.00 1612 |   -4.16 1873 |  UAlbany
2223  Gloria Tony               =  -1.13      251  |   -0.77 2267 |   -0.36 1963 |   -5.85 2027 |  UNC Greensboro
2224  Arionna Patterson         =  -1.13      212  |   -0.18 1741 |   -0.95 2529 |   -9.16 2254 |  Louisiana
2225  Jana Falsdottir           =  -1.13      310  |   -0.72 2223 |   -0.42 2037 |   -5.19 1971 |  Cal St. Fullerton
2226  Mya Skoff                 =  -1.13      402  |   +0.12 1448 |   -1.26 2744 |   -9.58 2282 |  Omaha
2227  Faith Acker               =  -1.14      174  |   -0.24 1789 |   -0.89 2495 |   -8.58 2220 |  SFA
2228  Jayda Queeley             =  -1.14      109  |   -0.70 2205 |   -0.44 2060 |   -2.46 1721 |  San Francisco
2229  Rebecca Moors             =  -1.14      274  |   -0.21 1759 |   -0.93 2523 |   -8.63 2224 |  Hawaii
2230  Lucy Aherne               =  -1.14      162  |   -0.49 2025 |   -0.65 2255 |  -15.20 2616 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Kendall Scott             =  -1.15      148  |   -0.27 1812 |   -0.88 2479 |  -15.49 2632 |  Delaware
2232  Nadia Bernard             =  -1.15      174  |   -0.79 2279 |   -0.36 1969 |   -8.51 2216 |  CSUN
2233  Jordan Meulemans          =  -1.15      350  |   -0.12 1673 |   -1.03 2599 |   -4.22 1881 |  Marquette
2234  Kira-May Filemu           =  -1.15      251  |   -0.64 2152 |   -0.52 2126 |   -7.21 2121 |  CSUN
2235  Taliah Martin             =  -1.15      132  |   -0.39 1937 |   -0.76 2358 |  -13.21 2518 |  Troy
2236  Savannah McGowan          =  -1.15      151  |   -0.43 1970 |   -0.73 2313 |   -9.22 2259 |  St. Thomas (MN)
2237  Makiah Asidanya           =  -1.15      133  |   -1.13 2554 |   -0.02 1641 |   -4.06 1862 |  UC Irvine
2238  Hannah Griffin            =  -1.15      377  |   -0.40 1948 |   -0.75 2346 |   -6.78 2089 |  Holy Cross
2239  Sydney-James Desroches    =  -1.16      282  |   -1.24 2624 |   +0.09 1535 |   -0.55 1558 |  ETSU
2240  Talia Kemp                =  -1.16      289  |   -0.80 2290 |   -0.36 1967 |  -16.21 2662 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Kirstine Munk             =  -1.16      229  |   -1.22 2610 |   +0.06 1557 |  -18.48 2758 |  Portland St.
2242  Audia Young               =  -1.16      114  |   +0.02 1543 |   -1.18 2693 |   -8.97 2242 |  Charlotte
2243  Breah Franks              =  -1.16      130  |   -0.81 2299 |   -0.35 1962 |  -11.26 2408 |  Queens (NC)
2244  Chrishawn Coleman         =  -1.17      356  |   -0.52 2050 |   -0.65 2252 |   -9.94 2300 |  Kansas City
2245  Ni'Rah Clark              =  -1.17      168  |   -0.73 2233 |   -0.44 2056 |  -11.09 2394 |  Eastern Mich.
2246  Kaila Francis             =  -1.17      139  |   -1.52 2766 |   +0.35 1251 |  -11.92 2448 |  Colgate
2247  Ugne Sirtautaite          =  -1.17      253  |   -0.83 2319 |   -0.35 1953 |   -2.69 1745 |  Fordham
2248  Kaylen Reed               =  -1.18      358  |   -0.02 1582 |   -1.15 2677 |   -8.52 2218 |  Western Ill.
2249  Lauren Gerken             =  -1.18      370  |   -0.18 1735 |   -1.00 2571 |   -1.76 1671 |  Bowling Green
2250  Mayla Ham                 =  -1.18      102  |   -0.29 1850 |   -0.89 2485 |   -4.34 1895 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Micah O'Dell              =  -1.18      370  |   -1.38 2698 |   +0.20 1407 |   -2.51 1727 |  Mercer
2252  Asia Patin                =  -1.18      147  |   -1.81 2922 |   +0.63 1021 |   -7.13 2113 |  Coastal Carolina
2253  Roge'Ne' Hillard          =  -1.18      132  |   -1.34 2679 |   +0.16 1454 |  -16.16 2659 |  ULM
2254  Monica Williams           =  -1.18      231  |   -1.83 2930 |   +0.64 1010 |   -5.76 2020 |  Ohio
2255  Amber Scalia              =  -1.19      238  |   -0.70 2210 |   -0.48 2101 |   +2.17 1307 |  Miami (OH)
2256  Rose Azmoudeh             =  -1.19      298  |   -0.20 1752 |   -0.98 2560 |   -7.51 2142 |  Boston U.
2257  Amina Traore              =  -1.19      336  |   -0.53 2061 |   -0.66 2260 |   -1.14 1613 |  Marquette
2258  Nevaeh Lucious            =  -1.19      232  |   -1.22 2609 |   +0.04 1585 |   -0.74 1576 |  Missouri St.
2259  Deena Holmes              =  -1.19      110  |   -0.43 1971 |   -0.76 2356 |  -24.86 2999 |  Southeastern La.
2260  Tatum Brown               =  -1.19      223  |   +0.04 1525 |   -1.22 2723 |   -9.16 2253 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Clara Koulibaly           =  -1.19      146  |   -0.68 2193 |   -0.51 2123 |   -5.77 2021 |  Wichita St.
2262  Lara Langermann           =  -1.19      451  |   -0.60 2125 |   -0.59 2199 |   -4.31 1892 |  UAlbany
2263  JoJo Nworie               =  -1.20      232  |   -0.79 2286 |   -0.40 2019 |  -10.29 2330 |  Pacific
2264  Kristian Hieskill         =  -1.20      142  |   -0.51 2043 |   -0.69 2282 |  -13.07 2511 |  Tarleton St.
2265  Faith Walker              =  -1.20      200  |   -0.22 1762 |   -0.98 2558 |   -9.19 2257 |  Ball St.
2266  Emory Klatt               =  -1.20      254  |   +0.19 1383 |   -1.39 2803 |  -14.12 2559 |  Kent St.
2267  Chloe Parker              =  -1.20      173  |   -0.79 2282 |   -0.41 2032 |   -4.21 1880 |  Air Force
2268  Kaylyn Lelie              =  -1.20      156  |   -1.16 2564 |   -0.04 1668 |  -23.63 2957 |  Bellarmine
2269  Karsen Marshall           =  -1.20      220  |   -1.37 2696 |   +0.17 1440 |   -3.87 1847 |  Indiana St.
2270  Enjulina Gonzalez         =  -1.20      354  |   +0.35 1265 |   -1.56 2874 |  -15.54 2635 |  Penn St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Maya Robinson             =  -1.21      112  |   -0.92 2382 |   -0.29 1909 |  -13.00 2508 |  Winthrop
2272  Ayianna Johnson           =  -1.21      161  |   -0.38 1925 |   -0.83 2431 |   +4.34 1132 |  Arkansas
2273  Norah Moo                 =  -1.22      289  |   -0.48 2015 |   -0.74 2328 |   -6.32 2060 |  UNLV
2274  Alyssa Bartlett           =  -1.22      182  |   -1.46 2734 |   +0.24 1364 |   -3.83 1842 |  South Dakota
2275  Jaida Redwine             =  -1.22      319  |   -1.83 2932 |   +0.61 1041 |  -14.39 2570 |  South Alabama
2276  Molly O'Riordan           =  -1.22      317  |   -0.79 2284 |   -0.43 2053 |   +1.22 1389 |  Dayton
2277  Elle Blatchford           =  -1.23      251  |   -0.01 1571 |   -1.21 2716 |   -8.36 2212 |  North Florida
2278  Hannah Moss               =  -1.23      201  |   -0.19 1749 |   -1.04 2609 |   +1.01 1411 |  Western Caro.
2279  Keshia Vitalicio          =  -1.23      113  |   -0.49 2022 |   -0.74 2334 |   -7.21 2120 |  Lehigh
2280  Paris Santacaterina       =  -1.23      173  |   -1.78 2909 |   +0.55 1092 |   -9.09 2252 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Aikaterini Sotiria Yfanto =  -1.23      108  |   -1.06 2493 |   -0.17 1805 |  -24.76 2995 |  Georgia St.
2282  Camiah Muldrow            =  -1.24      128  |   +0.45 1184 |   -1.68 2923 |  -10.95 2379 |  App State
2283  Samaria Taylor            =  -1.24      116  |   -1.06 2495 |   -0.17 1804 |  -28.98 3090 |  Morehead St.
2284  Maddie Vejsicky           =  -1.24      288  |   -0.08 1627 |   -1.16 2682 |  -12.41 2472 |  Valparaiso
2285  Keira Hudson              =  -1.24      236  |   -1.56 2782 |   +0.32 1283 |   -2.09 1692 |  USC Upstate
2286  Tracey Bershers           =  -1.24      225  |   +0.05 1514 |   -1.29 2757 |  -11.92 2449 |  Kennesaw St.
2287  Alena Cofield             =  -1.24      159  |   -0.17 1727 |   -1.07 2626 |   -4.61 1928 |  Rider
2288  Zamyra Goode              =  -1.25      130  |   -0.42 1964 |   -0.83 2417 |   -6.59 2079 |  North Ala.
2289  Nykira Arrington          =  -1.25      160  |   -1.08 2513 |   -0.17 1798 |  -10.81 2360 |  Queens (NC)
2290  Jarahle Daniels           =  -1.25      299  |   -1.92 2963 |   +0.66  996 |   -2.60 1736 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Sravya Janapati           =  -1.25      154  |   -0.35 1899 |   -0.91 2506 |   -7.35 2130 |  Brown
2292  Giselle Eke               =  -1.26      126  |   -0.17 1724 |   -1.09 2636 |  -15.53 2634 |  West Florida
2293  Na-kyah Williams          =  -1.26      253  |   -1.45 2733 |   +0.19 1420 |  -14.20 2562 |  Central Conn. St.
2294  Elauni Bennett            =  -1.26      326  |   -0.28 1841 |   -0.98 2556 |  -10.52 2347 |  Kansas City
2295  Alanah Pooler             =  -1.26      249  |   -1.13 2551 |   -0.14 1764 |  -13.23 2520 |  Alabama St.
2296  Jasmine Jordan            =  -1.26      129  |   -0.44 1979 |   -0.83 2421 |   -8.05 2192 |  Arkansas St.
2297  Isabella Ragone           =  -1.27      140  |   +0.13 1441 |   -1.40 2805 |   +6.53  950 |  Notre Dame
2298  Meghan Murray             =  -1.27      259  |   +0.94  820 |   -2.21 3081 |   -2.77 1749 |  Robert Morris
2299  Madison Davis             =  -1.27      307  |   -0.12 1664 |   -1.16 2679 |   -7.75 2166 |  Western Ill.
2300  Elise Hill                =  -1.27      204  |   -1.95 2975 |   +0.68  986 |   -1.22 1618 |  SMU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Tabi Clark                =  -1.27      166  |   -1.64 2825 |   +0.36 1242 |   -5.22 1975 |  Utah Valley
2302  Nevaeh Williams           =  -1.27      190  |   -1.45 2731 |   +0.18 1438 |  -20.89 2862 |  Central Mich.
2303  Tuana Coskun              =  -1.28      331  |   -1.01 2455 |   -0.26 1891 |   -2.46 1722 |  East Carolina
2304  Kelian Cedano             =  -1.28      253  |   -0.38 1930 |   -0.90 2502 |   -3.18 1789 |  Hofstra
2305  Rylie Whitehair           =  -1.28      151  |   +0.03 1535 |   -1.31 2769 |  -18.27 2751 |  UTRGV
2306  Elizabeth Johnson         =  -1.28      204  |   -1.52 2764 |   +0.24 1363 |  -14.61 2590 |  CSU Bakersfield
2307  Ar'Jayla Elder            =  -1.28      105  |   -0.65 2161 |   -0.64 2240 |  -18.50 2761 |  Old Dominion
2308  Erica Finney              =  -1.28      224  |   +1.06  754 |   -2.35 3115 |   -1.94 1680 |  LMU (CA)
2309  Reagan Sipla              =  -1.29      340  |   -0.65 2163 |   -0.64 2244 |   -7.75 2164 |  IU Indy
2310  Desi Taylor               =  -1.29      224  |   -0.89 2362 |   -0.40 2013 |  -19.51 2816 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Autumn Simon              =  -1.29      133  |   -1.68 2850 |   +0.39 1216 |  -25.38 3010 |  Delaware St.
2312  Anna Hamilton             =  -1.29      317  |   -0.69 2195 |   -0.61 2210 |  -20.90 2863 |  Northern Ky.
2313  Riley Stack               =  -1.29      326  |   +1.30  645 |   -2.60 3146 |  -10.19 2321 |  Old Dominion
2314  Chania Price              =  -1.30      289  |   -0.79 2285 |   -0.50 2114 |   -0.93 1595 |  North Texas
2315  Asa Wolfram               =  -1.30      177  |   -0.75 2251 |   -0.54 2153 |   -4.08 1865 |  Idaho St.
2316  Norah Clark               =  -1.30      331  |   -0.89 2359 |   -0.41 2028 |  -15.14 2613 |  Wyoming
2317  Ify Nwaobi                =  -1.30      271  |   -1.12 2544 |   -0.18 1813 |   -8.04 2191 |  Liberty
2318  Diana Szakolczi           =  -1.30      262  |   -0.53 2065 |   -0.77 2366 |  -19.80 2828 |  Southeastern La.
2319  Torri James               =  -1.30      266  |   +0.13 1442 |   -1.43 2819 |   -4.66 1934 |  Western Ky.
2320  Alex Covill               =  -1.30      267  |   -0.48 2018 |   -0.82 2411 |   -7.67 2160 |  Washington St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Sydne Tolbert             =  -1.31      383  |   -0.13 1683 |   -1.18 2692 |   -1.53 1645 |  West Ga.
2322  Grace Nelson              =  -1.31      206  |   -0.94 2396 |   -0.37 1982 |   +2.04 1318 |  Illinois St.
2323  Sophie Elzina René        =  -1.31      104  |   -0.54 2075 |   -0.77 2365 |  -13.89 2548 |  Binghamton
2324  Maraja Pass               =  -1.31      190  |   -0.14 1695 |   -1.18 2691 |  -11.71 2437 |  N.C. A&T
2325  Mariah Knight             =  -1.32      212  |   -0.54 2073 |   -0.78 2371 |  -17.68 2726 |  Georgia St.
2326  Kitali Youmans            =  -1.33      154  |   -1.05 2483 |   -0.28 1905 |  -18.20 2748 |  Chicago St.
2327  Kamrah Banks              =  -1.33      133  |   -1.51 2762 |   +0.19 1424 |  -21.16 2870 |  Penn St.
2328  Liz Murphy                =  -1.33      131  |   -0.48 2014 |   -0.85 2452 |   -7.24 2124 |  UT Arlington
2329  Michaela Hodge            =  -1.33      106  |   -0.57 2098 |   -0.76 2357 |   -7.60 2151 |  Hofstra
2330  Yonta Vaughn              =  -1.33      283  |   -0.29 1846 |   -1.04 2612 |  -29.37 3094 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  N'Kiyah Burge             =  -1.33      143  |   -0.71 2217 |   -0.62 2227 |   -7.68 2161 |  UIW
2332  Kailah Correa             =  -1.34      143  |   -1.47 2741 |   +0.13 1484 |   -1.64 1655 |  Monmouth
2333  Presly Samz               =  -1.34      188  |   -1.36 2688 |   +0.02 1596 |  -14.63 2591 |  Lipscomb
2334  Amany Lopez               =  -1.34      166  |   -2.09 3024 |   +0.76  923 |  -15.22 2618 |  UNC Asheville
2335  Savannah Robinson-Holmes  =  -1.34      184  |   -1.63 2823 |   +0.29 1313 |   -6.04 2042 |  UNC Greensboro
2336  Madison Ruff              =  -1.35      314  |   -1.39 2708 |   +0.05 1577 |   -7.83 2175 |  Winthrop
2337  Rylie Beers               =  -1.35      141  |   -1.29 2649 |   -0.06 1685 |  -15.28 2623 |  Belmont
2338  Cire Worley               =  -1.35      352  |   -0.73 2231 |   -0.62 2225 |  -18.24 2749 |  Norfolk St.
2339  Alejandra Rioja           =  -1.35      202  |   +0.42 1212 |   -1.77 2953 |  -19.65 2821 |  Niagara
2340  Fabiana Poindujour        =  -1.36      300  |   -0.91 2372 |   -0.45 2062 |  -10.12 2316 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Tiauna King               =  -1.37      264  |   -0.52 2051 |   -0.86 2454 |   -7.90 2180 |  Troy
2342  Klea Kaci                 =  -1.37      167  |   -0.96 2410 |   -0.42 2038 |   -4.61 1927 |  Wichita St.
2343  Tasha Chudy               =  -1.37      184  |   +0.46 1179 |   -1.83 2971 |  -16.78 2690 |  Lafayette
2344  Siena Guttadauro          =  -1.37      215  |   +0.66 1029 |   -2.03 3033 |   -6.50 2073 |  Weber St.
2345  Josefine Enander          =  -1.37      258  |   -0.92 2384 |   -0.45 2068 |   -6.92 2098 |  McNeese
2346  Monica Marsh              =  -1.38      104  |   -0.49 2023 |   -0.89 2489 |  -12.66 2487 |  Arkansas St.
2347  Kennedy Moore             =  -1.38      156  |   -0.41 1957 |   -0.96 2545 |  -14.66 2593 |  Montana
2348  Saoirse Smart             =  -1.38      138  |   -0.70 2206 |   -0.68 2276 |  -19.10 2793 |  Presbyterian
2349  Jasmine Perry             =  -1.38      254  |   +0.15 1416 |   -1.54 2868 |  -11.48 2421 |  Loyola Chicago
2350  Violet McNece             =  -1.38      338  |   -1.12 2548 |   -0.26 1884 |  -10.06 2312 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Zia-Daye Anderson         =  -1.38      365  |   +0.42 1210 |   -1.80 2961 |   +0.12 1501 |  Boise St.
2352  Mylee Guinn               =  -1.38      145  |   -1.50 2757 |   +0.12 1501 |   +7.00  913 |  Rice
2353  Angela Mirkovic           =  -1.39      103  |   -0.03 1586 |   -1.36 2790 |  -21.83 2895 |  UT Martin
2354  Kendall Eddy              =  -1.39      370  |   -0.65 2168 |   -0.73 2323 |   -6.93 2100 |  Holy Cross
2355  Clarke Jackson            =  -1.39      275  |   -0.72 2226 |   -0.67 2264 |   -7.06 2105 |  Cornell
2356  Carys Roy                 =  -1.39      209  |   -0.82 2309 |   -0.58 2187 |  -16.67 2684 |  Saint Peter's
2357  Dahni Suggs               =  -1.39      131  |   -1.20 2596 |   -0.19 1824 |  -21.17 2871 |  Norfolk St.
2358  Katie Duncan              =  -1.40      227  |   +0.17 1404 |   -1.56 2877 |   -9.44 2275 |  New Mexico
2359  Milly Sharp               =  -1.40      169  |   -0.74 2242 |   -0.66 2258 |   -0.95 1596 |  Boise St.
2360  Giselle Grant             =  -1.40      168  |   -1.94 2972 |   +0.54 1095 |   -5.77 2022 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Lexi Castator             =  -1.40      267  |   -0.42 1961 |   -0.98 2559 |   -1.29 1624 |  USC Upstate
2362  Madison Watts             =  -1.41      293  |   -0.62 2143 |   -0.78 2370 |  -17.85 2738 |  Northern Ariz.
2363  Kaiya Rain Tucker         =  -1.41      391  |   -0.90 2366 |   -0.51 2119 |   +0.25 1488 |  Siena
2364  Mani Piljevic             =  -1.41      293  |   -0.05 1600 |   -1.36 2792 |   -4.76 1939 |  Fla. Atlantic
2365  Laura Martinez            =  -1.41      272  |   +0.25 1347 |   -1.66 2915 |  -12.67 2488 |  McNeese
2366  Maia Rhay                 =  -1.41      148  |   -0.80 2288 |   -0.62 2220 |  -11.37 2413 |  Utah Tech
2367  Zyriah Price              =  -1.41      158  |   -0.56 2095 |   -0.85 2448 |  -10.82 2362 |  Hawaii
2368  Kayla Lee                 =  -1.42      133  |   -0.40 1944 |   -1.02 2595 |   -9.29 2265 |  Bethune-Cookman
2369  Ellie Taylor              =  -1.42      190  |   -0.31 1866 |   -1.11 2652 |  -14.53 2582 |  Utah Tech
2370  Cici Hernandez            =  -1.42      336  |   -0.08 1630 |   -1.34 2782 |   -7.69 2163 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Keke Butler               =  -1.42      237  |   -1.05 2484 |   -0.38 1992 |   -7.10 2110 |  Fla. Atlantic
2372  Noelia Mourino            =  -1.42      167  |   -1.18 2576 |   -0.25 1878 |   -1.98 1683 |  San Francisco
2373  Constanza Aravena         =  -1.43      203  |   -1.28 2648 |   -0.14 1768 |  -12.55 2483 |  Valparaiso
2374  Jordanna Schrecker        =  -1.43      269  |   -1.88 2949 |   +0.45 1158 |   -9.26 2261 |  Sacred Heart
2375  Megan Campbell            =  -1.43      194  |   +1.32  632 |   -2.75 3162 |  -16.94 2699 |  Wright St.
2376  Hana Abdel Aal            =  -1.43      225  |   -0.60 2123 |   -0.83 2423 |  -22.61 2930 |  Bellarmine
2377  Shelcie LeBlanc           =  -1.43      208  |   -0.72 2227 |   -0.71 2296 |   -4.50 1917 |  Nicholls
2378  Alanna Tatum              =  -1.44      147  |   -1.27 2642 |   -0.17 1793 |   -6.04 2044 |  ETSU
2379  Paula Pique               =  -1.44      432  |   -0.87 2350 |   -0.56 2169 |   -2.30 1710 |  Cleveland St.
2380  Kimora Smith              =  -1.44      129  |   -1.12 2540 |   -0.33 1942 |  -15.91 2644 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Jessica Borders           =  -1.45      102  |   -0.65 2167 |   -0.79 2385 |  -21.21 2873 |  UTRGV
2382  Aysia Hinton              =  -1.45      361  |   -0.47 2008 |   -0.98 2554 |  -18.49 2759 |  N.C. Central
2383  Kali Fortson              =  -1.45      115  |   -2.75 3154 |   +1.30  526 |  -12.55 2481 |  Bradley
2384  Lauren Wright             =  -1.45      196  |   -1.05 2487 |   -0.40 2021 |  -10.98 2385 |  American
2385  Rosalie Mercille          =  -1.46      380  |   +0.32 1288 |   -1.78 2955 |  -10.49 2344 |  Loyola Chicago
2386  Lana Korićanac            =  -1.46      165  |   -1.10 2530 |   -0.35 1960 |  -16.58 2679 |  Eastern Ill.
2387  Meg Lucas                 =  -1.46      371  |   -0.55 2086 |   -0.90 2501 |  -10.05 2311 |  Buffalo
2388  Mya Alston                =  -1.46      212  |   -0.44 1986 |   -1.01 2589 |   -9.27 2262 |  Quinnipiac
2389  Brenna Rucker             =  -1.46      370  |   -1.55 2776 |   +0.09 1536 |  -10.35 2338 |  Lindenwood
2390  Lexi Primus               =  -1.46      305  |   -0.37 1923 |   -1.09 2637 |  -13.36 2523 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Tali Fa'i                 =  -1.47      132  |   -1.36 2692 |   -0.10 1730 |   -2.78 1751 |  Sacramento St.
2392  Takeira Ramey             =  -1.47      187  |   -1.62 2810 |   +0.15 1458 |  -11.96 2452 |  Loyola Maryland
2393  Claudia Crespo Sanchez    =  -1.48      161  |   -1.07 2498 |   -0.41 2033 |  -25.44 3012 |  Merrimack
2394  Isa Grant                 =  -1.48      143  |   +0.41 1220 |   -1.89 2997 |  -14.81 2600 |  Navy
2395  Anna Bassett              =  -1.48      225  |   -1.31 2657 |   -0.18 1808 |   -6.30 2059 |  UC Davis
2396  Tianna Knighton           =  -1.48      134  |   -0.01 1562 |   -1.48 2847 |  -24.78 2996 |  Northern Ariz.
2397  Mildred Dibua             =  -1.49      310  |   -1.16 2568 |   -0.32 1937 |   -2.50 1726 |  East Carolina
2398  Shiloh Kalenga            =  -1.49      287  |   +0.13 1431 |   -1.62 2904 |  -11.97 2453 |  Kansas City
2399  Anna Becker               =  -1.49      376  |   -0.95 2403 |   -0.54 2149 |   -4.99 1952 |  Drake
2400  Averie Harding            =  -1.49      173  |   -0.16 1711 |   -1.33 2776 |   -2.85 1760 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Lexi Blue                 =  -1.49      304  |   -0.64 2158 |   -0.85 2444 |   +1.05 1407 |  Northwestern
2402  Gia Powell                =  -1.49      312  |   -1.21 2603 |   -0.28 1907 |   -5.37 1992 |  Brown
2403  Sarah Baker               =  -1.50      223  |   -1.15 2562 |   -0.35 1954 |   -7.59 2150 |  Youngstown St.
2404  MD Ntambue                =  -1.50      383  |   -1.66 2840 |   +0.17 1442 |  -10.35 2336 |  Loyola Chicago
2405  Aubrey Cook               =  -1.50      113  |   -1.69 2860 |   +0.20 1410 |  -19.36 2809 |  Utah Tech
2406  Shaine Parker             =  -1.50      216  |   -1.94 2973 |   +0.44 1171 |  -20.48 2851 |  Southeastern La.
2407  Ally Pape                 =  -1.50      166  |   -1.43 2721 |   -0.08 1705 |  -10.84 2365 |  Cornell
2408  Kendall Mosley            =  -1.50      116  |   -1.35 2684 |   -0.15 1777 |   -7.63 2155 |  North Texas
2409  Courtney Smith            =  -1.51      210  |   -0.41 1953 |   -1.10 2643 |  -18.74 2779 |  Morehead St.
2410  Olivia Young              =  -1.51      407  |   -1.39 2703 |   -0.12 1752 |   -4.05 1861 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Karson Martin             =  -1.51      417  |   -0.32 1873 |   -1.19 2701 |   -4.30 1890 |  Tennessee Tech
2412  Macy Wike                 =  -1.51      131  |   +0.25 1346 |   -1.76 2951 |   -4.93 1947 |  USC Upstate
2413  Payton Montgomery         =  -1.51      108  |   -0.65 2162 |   -0.86 2463 |  -10.88 2370 |  Pacific
2414  Emma Kirby                =  -1.51      300  |   -2.04 3009 |   +0.52 1103 |   -6.90 2095 |  Sacred Heart
2415  Eszter Turi               =  -1.52      134  |   -0.64 2155 |   -0.88 2474 |  -26.49 3046 |  Saint Peter's
2416  Madison Ayers             =  -1.52      279  |   -0.50 2030 |   -1.02 2596 |  -16.60 2681 |  Southeast Mo. St.
2417  Isis Johnson-Musah        =  -1.52      220  |   -1.17 2573 |   -0.35 1955 |   -5.68 2013 |  Charlotte
2418  Tia Bryant                =  -1.52      137  |   -0.92 2378 |   -0.60 2206 |  -24.03 2974 |  Gardner-Webb
2419  Lucy Hood                 =  -1.53      152  |   -0.41 1952 |   -1.12 2657 |   -3.11 1780 |  ETSU
2420  Molly Driscoll            =  -1.53      293  |   -0.74 2240 |   -0.78 2372 |  -11.12 2396 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Mecca Alexander           =  -1.53      124  |   -0.90 2368 |   -0.62 2230 |  -22.51 2926 |  Cal Poly
2422  Mia Nicastro              =  -1.53      331  |   -0.34 1890 |   -1.19 2706 |   -9.01 2245 |  Western Ill.
2423  Skyla Mastronardi         =  -1.53      154  |   -0.81 2297 |   -0.72 2311 |   -3.51 1820 |  William & Mary
2424  Kamryn Grant              =  -1.53      258  |   -1.07 2503 |   -0.46 2081 |  -16.94 2698 |  Florida A&M
2425  Taylor Barner             =  -1.54      227  |   -0.68 2194 |   -0.85 2451 |   -8.65 2226 |  Providence
2426  Cherish Haywood           =  -1.54      272  |   -1.42 2719 |   -0.11 1742 |  -10.20 2323 |  Radford
2427  Zhen Verburgt             =  -1.54      282  |   -1.08 2511 |   -0.46 2076 |  -10.03 2308 |  Ball St.
2428  Katie Criswell            =  -1.54      218  |   -0.77 2265 |   -0.77 2359 |  -12.98 2507 |  Belmont
2429  Maci Rhoades              =  -1.54      172  |   -0.92 2383 |   -0.62 2223 |  -15.32 2626 |  Valparaiso
2430  Emma Heaney               =  -1.54      135  |   -1.54 2768 |   -0.00 1622 |  -12.48 2478 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Hailey Jackson            =  -1.54      364  |   -0.01 1564 |   -1.53 2867 |   -0.71 1572 |  UAB
2432  Allison Schwertner        =  -1.54      274  |   -0.81 2304 |   -0.73 2321 |   -7.99 2183 |  Boston U.
2433  Comari Mitchell           =  -1.55      175  |   -2.13 3037 |   +0.59 1055 |   -2.66 1742 |  Hofstra
2434  Makayla Minshall          =  -1.55      241  |   -0.71 2212 |   -0.84 2435 |  -12.47 2476 |  Queens (NC)
2435  Riley Milausnic           =  -1.55      116  |   -1.65 2830 |   +0.10 1518 |  -18.39 2755 |  UNC Asheville
2436  Tea Cleante               =  -1.55      192  |   -1.94 2969 |   +0.38 1225 |   +5.04 1079 |  Kansas St.
2437  Monet Witherspoon         =  -1.55      100  |   -1.10 2525 |   -0.45 2070 |  -11.27 2409 |  Brown
2438  Mathis Dritz              =  -1.55      104  |   -0.91 2370 |   -0.65 2250 |   -9.99 2304 |  Columbia
2439  Amber Furch               =  -1.56      186  |   -0.73 2230 |   -0.83 2422 |  -18.40 2756 |  Long Beach St.
2440  Jessica Woods             =  -1.56      410  |   -0.59 2115 |   -0.97 2549 |  -15.84 2642 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Sophi Hutchison           =  -1.56      142  |   -1.66 2838 |   +0.10 1514 |  -10.28 2329 |  La Salle
2442  Abby Duchscherer          =  -1.56      120  |   -0.46 1995 |   -1.11 2650 |  -19.11 2795 |  North Dakota
2443  Sophie Buzzard            =  -1.56      298  |   -0.37 1922 |   -1.19 2699 |   -1.19 1616 |  Seattle U
2444  Mya Cotto                 =  -1.57      312  |   -1.54 2773 |   -0.02 1642 |  -16.57 2677 |  Little Rock
2445  Kaylin Jackson            =  -1.57      204  |   -1.71 2875 |   +0.14 1475 |   -1.03 1601 |  SMU
2446  Maddie Moody              =  -1.57      248  |   -0.00 1556 |   -1.57 2882 |   -2.60 1734 |  Marshall
2447  Rachel Griffin            =  -1.57      177  |   -1.95 2977 |   +0.38 1231 |  -17.05 2707 |  Alabama St.
2448  Lena Walz                 =  -1.58      321  |   -1.43 2723 |   -0.15 1770 |   -8.52 2217 |  Mercyhurst
2449  Ava Black                 =  -1.58      338  |   -0.93 2385 |   -0.65 2253 |  -15.29 2624 |  Penn St.
2450  Mydrea Moore              =  -1.58      287  |   -1.39 2706 |   -0.19 1822 |  -14.58 2588 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Kasey Bretones            =  -1.58      328  |   -0.24 1786 |   -1.34 2781 |   -7.42 2136 |  Marist
2452  Elle Snyder               =  -1.59      303  |   -1.91 2962 |   +0.33 1276 |   -9.07 2249 |  Quinnipiac
2453  Stephanie Utomi           =  -1.59      326  |   -1.48 2750 |   -0.11 1738 |   -7.06 2107 |  Detroit Mercy
2454  Avril Smith               =  -1.59      304  |   +0.04 1521 |   -1.63 2906 |  -12.26 2466 |  Omaha
2455  Alahnna Simpson           =  -1.59      259  |   -0.87 2346 |   -0.72 2308 |  -18.57 2767 |  Eastern Ill.
2456  Grace Lesko               =  -1.59      110  |   -1.66 2837 |   +0.07 1549 |  -11.85 2445 |  Coastal Carolina
2457  Viktoria Ranisavljevic    =  -1.60      275  |   -1.04 2478 |   -0.56 2168 |   -3.02 1774 |  UAB
2458  Raimi McCrary             =  -1.60      119  |   -0.36 1908 |   -1.25 2737 |   -0.02 1512 |  Abilene Christian
2459  Evelini Smith             =  -1.60      176  |   +0.57 1101 |   -2.18 3071 |   -4.10 1868 |  Oregon St.
2460  Emily VanTimmeren         =  -1.61      219  |   -1.21 2604 |   -0.39 2010 |   -7.13 2112 |  Western Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Kimora Berry              =  -1.61      173  |   -0.92 2379 |   -0.69 2280 |  -17.77 2731 |  Niagara
2462  Teriyah McFadden          =  -1.61      316  |   -2.00 2997 |   +0.39 1215 |  -14.45 2576 |  LIU
2463  Audrey Chen               =  -1.61      211  |   -0.53 2070 |   -1.08 2634 |  -10.54 2348 |  Cornell
2464  Marckalia Celestine       =  -1.62      181  |   -1.67 2844 |   +0.05 1568 |   -3.75 1833 |  North Ala.
2465  Addison Klosterbuer       =  -1.62      174  |   -0.99 2430 |   -0.63 2235 |  -14.89 2605 |  North Dakota
2466  Haya Abdel Aal            =  -1.62      122  |   -1.44 2726 |   -0.18 1817 |  -28.64 3089 |  Bellarmine
2467  Hailee Brennen            =  -1.62      100  |   -0.70 2203 |   -0.93 2521 |  -12.64 2486 |  IU Indy
2468  Amiyah Ferguson           =  -1.62      253  |   -1.75 2896 |   +0.13 1487 |   -3.18 1790 |  Bethune-Cookman
2469  Amanda Ajobiewe           =  -1.63      298  |   -0.90 2369 |   -0.73 2316 |   +0.48 1463 |  Georgetown
2470  Emily Monson              =  -1.63      309  |   -0.26 1801 |   -1.38 2799 |   -8.03 2187 |  Jacksonville St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Madison Carlton           =  -1.63      227  |   -0.23 1776 |   -1.41 2809 |   -0.18 1522 |  Houston
2472  Brenae Jones-Grant        =  -1.64      261  |   -1.58 2789 |   -0.06 1682 |   -9.91 2295 |  Queens (NC)
2473  Jasmine Matthews          =  -1.64      250  |   +0.20 1380 |   -1.84 2977 |   -5.60 2006 |  Nicholls
2474  Halle Dolliver            =  -1.64      361  |   -0.46 2000 |   -1.18 2695 |  -12.21 2464 |  Omaha
2475  Keileen Thompson-Edwards  =  -1.65      131  |   -1.97 2981 |   +0.33 1271 |  -31.27 3116 |  N.C. Central
2476  Elana Weisman             =  -1.65      331  |   -1.08 2514 |   -0.56 2174 |   -6.06 2046 |  Bucknell
2477  Devyn Quigley             =  -1.65      389  |   +0.59 1091 |   -2.24 3090 |  -16.87 2692 |  Penn St.
2478  Jolie Bonderer            =  -1.65      210  |   -1.81 2923 |   +0.16 1449 |  -20.26 2842 |  Southeast Mo. St.
2479  Taniya Lawson             =  -1.65      240  |   -1.58 2794 |   -0.07 1695 |  -32.44 3128 |  Southern U.
2480  Kamryn McLaurin           =  -1.65      241  |   -1.70 2865 |   +0.05 1576 |  -18.90 2785 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Ralee Bare                =  -1.65      100  |   -1.71 2874 |   +0.06 1564 |  -21.42 2881 |  Radford
2482  Carla Baguda              =  -1.65      140  |   -1.21 2597 |   -0.45 2066 |  -16.58 2678 |  Samford
2483  Evelyn Freeman            =  -1.66      176  |   -0.42 1960 |   -1.24 2731 |  -10.74 2357 |  Tennessee Tech
2484  Carrington Davis          =  -1.66      118  |   -1.25 2629 |   -0.41 2034 |  -11.73 2438 |  UC Davis
2485  Amerie Flowers            =  -1.66      244  |   -0.47 2009 |   -1.19 2702 |  -10.00 2306 |  Indiana St.
2486  Laryn Scott               =  -1.66      264  |   -0.80 2294 |   -0.86 2459 |   -5.24 1978 |  Nicholls
2487  Olivia Owens              =  -1.67      314  |   -0.79 2278 |   -0.88 2480 |   -1.69 1661 |  San Diego
2488  Jayla Williams            =  -1.67      162  |   -1.87 2947 |   +0.21 1400 |   -9.33 2269 |  Creighton
2489  Payton Rechlicz           =  -1.67      379  |   -0.65 2169 |   -1.01 2587 |   -7.93 2181 |  Milwaukee
2490  London Harvey             =  -1.67      212  |   -1.47 2743 |   -0.20 1829 |  -10.07 2313 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Kendal Brueggen           =  -1.67      233  |   -0.30 1860 |   -1.37 2793 |   -2.10 1695 |  Missouri St.
2492  Carley Hamilton           =  -1.68      153  |   -0.30 1858 |   -1.38 2795 |  -18.86 2784 |  McNeese
2493  Paulina Reichenauer       =  -1.68      117  |   -1.06 2494 |   -0.62 2219 |  -15.45 2630 |  Queens (NC)
2494  Mikaylah Manley           =  -1.68      139  |   -0.61 2128 |   -1.07 2629 |  -11.62 2433 |  Louisiana
2495  Juliana Aragon            =  -1.68      344  |   +0.56 1109 |   -2.24 3092 |   -5.24 1977 |  Cal St. Fullerton
2496  Elise Jaeger              =  -1.68      324  |   -0.27 1815 |   -1.42 2814 |  -12.80 2498 |  UNI
2497  Keiryn McGuff             =  -1.69      137  |   -0.78 2273 |   -0.91 2509 |   -4.14 1872 |  San Francisco
2498  Mylee Stiefel             =  -1.69      166  |   -1.13 2557 |   -0.56 2171 |  -14.94 2606 |  Western Ill.
2499  Nal'La Bennett            =  -1.69      324  |   -2.00 2998 |   +0.31 1292 |   -8.95 2239 |  Longwood
2500  Avary Brewer              =  -1.69      133  |   -1.18 2587 |   -0.51 2121 |  -16.52 2672 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Jermesha Frierson         =  -1.70      361  |   -1.41 2715 |   -0.29 1910 |   -3.76 1834 |  Arkansas St.
2502  Danijela Kujovic          =  -1.70      200  |   -0.68 2182 |   -1.02 2593 |  -18.49 2760 |  Long Beach St.
2503  Destiny Macharia          =  -1.70      129  |   -0.53 2069 |   -1.17 2685 |   +5.88 1005 |  Butler
2504  Bailey Breen              =  -1.71      133  |   -1.31 2658 |   -0.40 2018 |  -21.34 2879 |  Maine
2505  Kaylee Ward               =  -1.71      198  |   -0.27 1827 |   -1.43 2820 |  -16.53 2675 |  Oral Roberts
2506  Jasmine Fearne            =  -1.71      199  |   -0.05 1603 |   -1.66 2913 |  -17.87 2739 |  Wright St.
2507  Kendall Sneed             =  -1.71      301  |   -1.10 2528 |   -0.61 2207 |   -3.77 1835 |  East Carolina
2508  Mackenzie Mori            =  -1.71      104  |   -1.23 2613 |   -0.49 2104 |  -21.81 2893 |  Maine
2509  Niylia Wilkins            =  -1.72      187  |   -0.52 2055 |   -1.19 2705 |  -22.51 2925 |  Norfolk St.
2510  Pearson McVay             =  -1.72      114  |   -1.71 2877 |   -0.01 1626 |  -22.20 2907 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Anya George               =  -1.72      309  |   -1.79 2915 |   +0.07 1548 |  -21.54 2885 |  Coppin St.
2512  Ryann Jennings            =  -1.72      307  |   -0.14 1691 |   -1.59 2890 |   -7.28 2127 |  Lehigh
2513  Elliott Jessup            =  -1.72      185  |   -1.30 2651 |   -0.43 2045 |  -15.25 2620 |  Alabama St.
2514  ADENA.WEBSTER             =  -1.73      517  |   -1.17 2574 |   -0.56 2164 |   -9.72 2287 |  South Carolina St.
2515  Irene Asensio Mañosa      =  -1.73      175  |   -0.89 2358 |   -0.84 2438 |   -9.83 2291 |  Ohio
2516  Allison Clarke            =  -1.73      350  |   +0.10 1461 |   -1.84 2975 |   +0.34 1479 |  LMU (CA)
2517  Kimora Hughes             =  -1.73      227  |   -2.04 3008 |   +0.30 1299 |  -10.14 2318 |  Troy
2518  Maria Mejia               =  -1.74      153  |   -0.98 2424 |   -0.75 2347 |  -19.70 2823 |  UC Riverside
2519  Hayden Kaut               =  -1.74      125  |   +0.09 1475 |   -1.82 2969 |  -14.03 2552 |  Montana
2520  Page Greenburg            =  -1.74      175  |   -0.77 2264 |   -0.97 2551 |   -8.11 2197 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Maddison Krug             =  -1.75      144  |   -1.07 2505 |   -0.67 2269 |  -17.76 2729 |  Lafayette
2522  Liv Blomkvist             =  -1.75      220  |   -1.05 2485 |   -0.70 2288 |  -17.14 2709 |  Wyoming
2523  Zahra King                =  -1.75      320  |   -1.39 2704 |   -0.36 1965 |   +0.72 1439 |  SMU
2524  Eva Love                  =  -1.75      181  |   -1.46 2737 |   -0.29 1912 |   -4.94 1949 |  Air Force
2525  Maddie Kiper              =  -1.75      113  |   -2.24 3064 |   +0.49 1127 |  -22.42 2918 |  Kent St.
2526  Nicole Melious            =  -1.75      405  |   +0.69 1015 |   -2.44 3125 |   -0.27 1530 |  Siena
2527  Sidni Middleton           =  -1.75      298  |   -0.67 2179 |   -1.09 2635 |  -16.07 2652 |  UT Martin
2528  Dylan Mogel               =  -1.75      108  |   -0.79 2287 |   -0.96 2540 |   -6.24 2055 |  Seattle U
2529  Teyahna Bond              =  -1.75      193  |   -0.62 2138 |   -1.14 2668 |  -14.47 2577 |  Hawaii
2530  Inés Monteagudo           =  -1.76      166  |   +0.06 1504 |   -1.81 2966 |  -12.00 2456 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Teaira Kelley             =  -1.76      367  |   -0.71 2216 |   -1.05 2615 |  -13.78 2541 |  New Haven
2532  Yasmyn Palmer             =  -1.76      308  |   -0.42 1966 |   -1.34 2780 |  -15.87 2643 |  Ark.-Pine Bluff
2533  Charlotte Adams-Lopez     =  -1.76      356  |   -0.55 2082 |   -1.22 2718 |   -5.26 1979 |  Brown
2534  Adlee Blacklock           =  -1.77      380  |   -0.76 2253 |   -1.01 2585 |  -10.15 2319 |  San Jose St.
2535  Sophie Alexander          =  -1.77      109  |   -1.71 2879 |   -0.06 1677 |   -9.05 2247 |  Bowling Green
2536  Azalia Hoover             =  -1.77      114  |   -0.56 2088 |   -1.21 2710 |  -29.38 3095 |  Grambling
2537  LeAire Nicks              =  -1.77      160  |   -1.56 2778 |   -0.21 1848 |  -22.42 2917 |  Norfolk St.
2538  Caroline Thiel            =  -1.78      109  |   -1.22 2605 |   -0.56 2170 |  -10.92 2376 |  Charlotte
2539  Tahjae Hawes              =  -1.78      184  |   -0.05 1607 |   -1.73 2935 |   -8.44 2213 |  Bethune-Cookman
2540  Ella Averill              =  -1.78      187  |   -1.26 2637 |   -0.52 2128 |   -5.05 1960 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Karen Nimo                =  -1.78      369  |   -1.28 2643 |   -0.51 2117 |  -21.07 2867 |  Coppin St.
2542  Nalah Smith               =  -1.78      206  |   -1.66 2834 |   -0.12 1754 |  -10.05 2310 |  Brown
2543  Mimi Moon                 =  -1.79      119  |   -0.91 2371 |   -0.88 2472 |  -11.13 2398 |  Cal St. Fullerton
2544  Kyra Webb                 =  -1.79      194  |   -1.98 2985 |   +0.19 1413 |  -10.25 2328 |  Hawaii
2545  Teresa Kiewiet            =  -1.79      170  |   -1.63 2820 |   -0.16 1785 |  -15.17 2615 |  Lafayette
2546  Taler Thornton            =  -1.79      255  |   -1.67 2843 |   -0.12 1755 |  -16.45 2670 |  Jackson St.
2547  Shariah Baynes            =  -1.79      269  |   -1.31 2664 |   -0.48 2100 |   -2.04 1689 |  UMBC
2548  Gracie Kelsey             =  -1.79      250  |   +0.55 1116 |   -2.34 3114 |   -9.59 2283 |  New Mexico
2549  Jana Nogues               =  -1.79      413  |   -0.95 2409 |   -0.84 2436 |  -11.80 2441 |  Valparaiso
2550  Olivia Smith              =  -1.79      376  |   -1.32 2671 |   -0.47 2088 |   -8.97 2241 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Ari Mason                 =  -1.80      194  |   -1.04 2472 |   -0.76 2350 |  -19.98 2837 |  LSU New Orleans
2552  Simran Williams           =  -1.80      162  |   -1.07 2504 |   -0.72 2310 |  -31.65 3121 |  Morgan St.
2553  Erika Mace                =  -1.80      392  |   -0.87 2347 |   -0.92 2518 |  -10.00 2305 |  San Jose St.
2554  Kateri Poole              =  -1.80      194  |   -1.11 2533 |   -0.69 2284 |   +3.32 1216 |  Arkansas
2555  Laura Di Stefano          =  -1.80      161  |   -1.90 2957 |   +0.11 1509 |   +7.62  864 |  Tulsa
2556  Anyra Wilson              =  -1.81      367  |   -1.06 2492 |   -0.75 2342 |   -4.91 1945 |  Nicholls
2557  Sophia Rampulla           =  -1.81      125  |   -0.72 2228 |   -1.09 2638 |  -15.84 2641 |  Milwaukee
2558  Senoj Jones               =  -1.82      314  |   -1.64 2826 |   -0.18 1810 |  -16.12 2655 |  Little Rock
2559  Mikayla Parks             =  -1.82      292  |   -0.25 1796 |   -1.57 2878 |   +4.95 1088 |  Kansas St.
2560  Bria Watkins              =  -1.82      299  |   -1.13 2558 |   -0.69 2281 |   -1.47 1640 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Acacia Hayes              =  -1.82      218  |   -1.50 2758 |   -0.32 1939 |  -22.47 2921 |  Utah St.
2562  Samiya Jones              =  -1.83      169  |   -1.07 2499 |   -0.76 2354 |  -14.05 2554 |  Belmont
2563  Joi Johnson               =  -1.83      150  |   -0.97 2421 |   -0.86 2455 |  -19.72 2824 |  Jackson St.
2564  Olivia Shaughnessy        =  -1.83      181  |   -2.54 3128 |   +0.71  962 |  -10.30 2332 |  Loyola Maryland
2565  Achol Agok                =  -1.83      322  |   -2.41 3101 |   +0.57 1071 |   -3.34 1803 |  UMass Lowell
2566  Leila Nunez               =  -1.83      372  |   -1.30 2654 |   -0.53 2141 |  -13.09 2513 |  LIU
2567  Tyla Heard                =  -1.84      353  |   -1.12 2542 |   -0.72 2302 |  -11.07 2390 |  Akron
2568  Alyssa Bowen              =  -1.84      143  |   -0.60 2124 |   -1.24 2734 |  -19.56 2817 |  Utah Tech
2569  Rayne Durant              =  -1.84      311  |   -0.86 2339 |   -0.99 2561 |   -7.83 2173 |  Howard
2570  Jadyn Fife                =  -1.85      204  |   -0.44 1984 |   -1.40 2808 |   -9.49 2277 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Atreonia Garner           =  -1.85      110  |   -1.62 2806 |   -0.23 1860 |  -22.12 2905 |  Little Rock
2572  Zoe Guice                 =  -1.85      240  |   -0.59 2119 |   -1.25 2743 |  -18.43 2757 |  Eastern Mich.
2573  Emmanuelle Kaldjob        =  -1.85      185  |   -0.94 2399 |   -0.91 2507 |  -24.44 2984 |  Chicago St.
2574  Alli Harness              =  -1.85      132  |   -1.66 2839 |   -0.19 1821 |  -11.23 2406 |  Western Mich.
2575  Maddie Rice               =  -1.85      303  |   -0.02 1580 |   -1.83 2973 |   -1.71 1666 |  UMass Lowell
2576  Olivia Grgicevich Lassey  =  -1.85      302  |   -0.63 2146 |   -1.23 2725 |   -9.80 2290 |  Manhattan
2577  Deborah Orianegbena       =  -1.86      318  |   -0.04 1597 |   -1.81 2965 |  -16.02 2648 |  South Alabama
2578  Tyler Edwards             =  -1.86      225  |   -0.95 2404 |   -0.91 2505 |  -10.51 2346 |  Loyola Maryland
2579  Reneyia Pickering         =  -1.86      250  |   -0.10 1644 |   -1.76 2952 |  -13.58 2530 |  Lafayette
2580  Hannah Wallace            =  -1.86      177  |   -1.86 2943 |   +0.00 1618 |  -10.29 2331 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Ebba Zalamans             =  -1.86      218  |   -0.41 1956 |   -1.45 2829 |  -15.27 2622 |  West Florida
2582  Maggie Hartwig            =  -1.87      122  |   -0.51 2049 |   -1.36 2788 |  -15.08 2610 |  South Dakota St.
2583  Paris Bass                =  -1.87      140  |   -2.34 3089 |   +0.47 1150 |  -22.24 2911 |  Chicago St.
2584  Kayden Clark              =  -1.87      250  |   -0.77 2261 |   -1.11 2648 |  -17.37 2718 |  Le Moyne
2585  Asiah Baxter              =  -1.88      230  |   -0.93 2388 |   -0.95 2531 |   -8.18 2199 |  Ohio
2586  Ana Conde                 =  -1.88      197  |   -1.09 2521 |   -0.78 2374 |  -15.97 2646 |  Denver
2587  MORGAN.COCHRAN            =  -1.88      184  |   -2.16 3044 |   +0.28 1321 |  -14.97 2607 |  South Carolina St.
2588  Hailey Smith              =  -1.88      281  |   -1.35 2680 |   -0.53 2143 |  -12.75 2496 |  IU Indy
2589  Millie Perry              =  -1.88      164  |   -0.09 1634 |   -1.80 2960 |   -6.41 2067 |  Rider
2590  Shaila Forman             =  -1.88      298  |   -0.64 2154 |   -1.25 2736 |   -9.41 2274 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Kyaija Stewart            =  -1.89      173  |   -1.25 2634 |   -0.64 2243 |  -18.99 2790 |  Presbyterian
2592  Avery Knapp               =  -1.89      126  |   -0.76 2258 |   -1.13 2663 |  -24.99 3001 |  Cal Poly
2593  Lea Nadolny               =  -1.89      304  |   -2.26 3071 |   +0.37 1239 |  -14.00 2551 |  ULM
2594  Jarius Powers             =  -1.90      264  |   -1.52 2763 |   -0.38 1996 |  -11.54 2424 |  Lindenwood
2595  Dianna Blake              =  -1.90      230  |   -1.70 2863 |   -0.20 1839 |  -26.09 3028 |  N.C. Central
2596  Jada Bates                =  -1.90      257  |   -0.75 2247 |   -1.15 2676 |  -11.71 2436 |  N.C. A&T
2597  Rhianna Battles           =  -1.91      171  |   -1.36 2687 |   -0.55 2160 |  -17.82 2736 |  Jackson St.
2598  Ashantay Noble            =  -1.91      235  |   -1.85 2941 |   -0.06 1679 |  -13.60 2531 |  Queens (NC)
2599  Ashley Childers           =  -1.91      204  |   -0.66 2175 |   -1.25 2739 |  -10.95 2378 |  Cornell
2600  Janette Aarnio            =  -1.91      427  |   +0.43 1199 |   -2.34 3112 |  -16.19 2661 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Amijah Price              =  -1.91      300  |   -0.47 2011 |   -1.44 2823 |   -7.83 2174 |  Louisiana
2602  Paige Lofing              =  -1.91      239  |   -0.06 1613 |   -1.85 2985 |  -12.69 2492 |  Montana
2603  Rissi Smith               =  -1.92      116  |   -0.16 1713 |   -1.76 2949 |  -25.55 3016 |  Stonehill
2604  Mason Borcherding         =  -1.92      179  |   -0.46 1996 |   -1.46 2836 |   -3.13 1783 |  Boise St.
2605  Nia Coleman               =  -1.92      354  |   -0.54 2079 |   -1.38 2797 |  -12.00 2455 |  West Florida
2606  Valerie Norwood           =  -1.92      135  |   -2.00 2996 |   +0.08 1545 |  -14.27 2566 |  New Mexico
2607  Feryal Defne Atli         =  -1.93      264  |   +0.66 1038 |   -2.58 3143 |  -10.89 2371 |  App State
2608  Sara Barhoum              =  -1.93      268  |   -0.82 2310 |   -1.11 2651 |  -20.64 2856 |  Portland St.
2609  Danyelle London           =  -1.93      131  |   -1.37 2695 |   -0.56 2172 |   -1.37 1630 |  UIC
2610  Kennedy Horton            =  -1.93      177  |   -0.72 2225 |   -1.21 2715 |  -21.97 2898 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Lily Deng Lual            =  -1.93      108  |   -1.64 2824 |   -0.30 1921 |  -33.56 3140 |  Niagara
2612  Cece McNair               =  -1.94      182  |   -0.58 2108 |   -1.35 2786 |  -12.70 2493 |  Milwaukee
2613  Tyana Walker              =  -1.94      340  |   -0.76 2255 |   -1.17 2688 |   +1.50 1365 |  Elon
2614  Yolanda Floyd             =  -1.94      269  |   -0.52 2052 |   -1.42 2813 |  -17.32 2715 |  Presbyterian
2615  Kayla Stidham             =  -1.94      138  |   -1.13 2552 |   -0.81 2403 |   -6.55 2077 |  Bowling Green
2616  Victoria Baker            =  -1.94      412  |   -0.28 1836 |   -1.66 2916 |  -11.99 2454 |  Denver
2617  Audrey Bhesania           =  -1.95      211  |   -1.35 2681 |   -0.60 2201 |  -16.11 2654 |  Saint Mary's (CA)
2618  Draya Wacker              =  -1.95      111  |   -0.33 1886 |   -1.62 2905 |  -11.56 2429 |  Weber St.
2619  Madison Johnson           =  -1.95      250  |   -2.09 3023 |   +0.14 1474 |  -18.54 2764 |  CSU Bakersfield
2620  Lexi Salazar              =  -1.95      221  |   -0.28 1834 |   -1.67 2920 |  -11.44 2417 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Kelsey Langston           =  -1.95      248  |   -2.25 3067 |   +0.30 1301 |  -12.03 2457 |  Cornell
2622  Ciona Wells               =  -1.96      199  |   -1.74 2890 |   -0.21 1850 |  -15.41 2628 |  North Dakota
2623  Ne'vaeh Buntley           =  -1.96      247  |   -0.64 2157 |   -1.32 2772 |  -17.21 2711 |  Jackson St.
2624  Ana Oliveira Dias         =  -1.97      274  |   -0.84 2327 |   -1.13 2662 |  -15.60 2637 |  Georgia St.
2625  Cameron McNamara          =  -1.97      297  |   -1.32 2670 |   -0.65 2257 |   +1.69 1349 |  Bryant
2626  Cece Bonner               =  -1.97      313  |   -0.12 1670 |   -1.85 2981 |  -13.98 2550 |  Oakland
2627  Susan Fahnbulleh          =  -1.97      254  |   -1.18 2581 |   -0.79 2379 |  -21.98 2899 |  Southeastern La.
2628  Lauren Walker             =  -1.97      157  |   -0.98 2425 |   -0.99 2563 |  -16.89 2693 |  UNI
2629  Summer Faleafa            =  -1.98      271  |   -1.68 2851 |   -0.30 1919 |  -12.67 2489 |  ULM
2630  Kiara Williams            =  -1.98      257  |   -1.09 2520 |   -0.89 2486 |   -9.71 2286 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Miracle Akpotayobo        =  -1.98      111  |   -1.18 2584 |   -0.80 2388 |  -27.55 3069 |  Alabama A&M
2632  Dalayja Hurt-Floyd        =  -1.98      186  |   -1.98 2984 |   -0.01 1624 |  -36.52 3162 |  Southern U.
2633  Alma Rashelbach           =  -1.99      141  |   -2.38 3095 |   +0.39 1219 |  -27.58 3071 |  Northern Ky.
2634  Hana Predojevic           =  -1.99      371  |   +0.27 1324 |   -2.26 3097 |  -17.52 2722 |  Campbell
2635  Adriana Blazquez          =  -1.99      336  |   -0.78 2275 |   -1.21 2713 |   -6.73 2085 |  SIUE
2636  Saniah Tyler              =  -2.00      225  |   -1.91 2961 |   -0.09 1717 |  -14.41 2572 |  Lindenwood
2637  Matilde Motta             =  -2.00      201  |   -1.65 2831 |   -0.35 1959 |  -15.38 2627 |  McNeese
2638  Erin Edmonds              =  -2.01      297  |   -1.31 2661 |   -0.70 2290 |   -0.24 1528 |  New Hampshire
2639  Kyara Champagne           =  -2.01      211  |   -0.26 1805 |   -1.75 2946 |  -26.46 3042 |  Chicago St.
2640  Laia Monclova             =  -2.01      411  |   -1.27 2640 |   -0.74 2336 |  -12.47 2475 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Ava Stoller               =  -2.01      444  |   -1.40 2713 |   -0.61 2212 |  -17.00 2703 |  Eastern Ill.
2642  Kambili Nelson            =  -2.02      156  |   -1.16 2563 |   -0.86 2461 |  -23.80 2964 |  Mississippi Val.
2643  Hannah Richardson         =  -2.02      154  |   -0.29 1847 |   -1.73 2934 |  -19.20 2797 |  Lipscomb
2644  Chloe Donnell             =  -2.02      242  |   -1.00 2437 |   -1.03 2605 |  -22.13 2906 |  Northwestern St.
2645  Malohni Warren            =  -2.02      189  |   -0.99 2435 |   -1.03 2607 |  -17.24 2713 |  CSU Bakersfield
2646  Jade Hamilton-Gill        =  -2.03      197  |   -0.93 2391 |   -1.10 2642 |  -26.83 3052 |  Chicago St.
2647  Anna Lassan               =  -2.03      147  |   -1.04 2476 |   -0.99 2565 |  -14.25 2564 |  Detroit Mercy
2648  Jayden Terry              =  -2.03      332  |   +0.44 1195 |   -2.47 3128 |  -18.68 2776 |  Wright St.
2649  Ava Miller                =  -2.03      120  |   -2.60 3135 |   +0.57 1074 |   -8.35 2210 |  South Dakota
2650  Kayla Lorenz              =  -2.03      273  |   -0.90 2365 |   -1.13 2666 |  -11.80 2442 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Ryan Oldaker              =  -2.03      251  |   -1.71 2878 |   -0.32 1936 |   -9.91 2297 |  Marist
2652  Kamryn Kitchen            =  -2.04      346  |   -0.28 1840 |   -1.75 2947 |   -6.36 2063 |  Coastal Carolina
2653  Breasia Coit              =  -2.04      114  |   -0.90 2364 |   -1.15 2671 |  -24.18 2977 |  Florida A&M
2654  Kelyn Johnson             =  -2.04      162  |   -0.94 2397 |   -1.10 2645 |  -23.27 2944 |  Evansville
2655  NyAsia McKelvey           =  -2.05      279  |   -2.15 3042 |   +0.11 1506 |  -16.86 2691 |  Central Conn. St.
2656  Arlisha Boston            =  -2.05      125  |   -1.63 2819 |   -0.41 2035 |  -13.64 2534 |  Hampton
2657  Aeris Macon               =  -2.05      215  |   -0.99 2431 |   -1.06 2620 |  -23.36 2946 |  Grambling
2658  Lilly Amor                =  -2.05      328  |   +0.89  864 |   -2.94 3179 |   -2.43 1718 |  San Diego
2659  Ava Lamonica              =  -2.05      412  |   -1.64 2827 |   -0.41 2027 |  -10.96 2384 |  Buffalo
2660  Charlese McClendon        =  -2.05      225  |   -1.51 2761 |   -0.54 2151 |  -15.97 2645 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Voldie Basana             =  -2.05      145  |   -1.78 2911 |   -0.27 1900 |  -15.10 2611 |  Providence
2662  Konstantina Mantziori     =  -2.06      292  |   -1.00 2447 |   -1.05 2619 |  -11.96 2451 |  Lindenwood
2663  Kailani Lindsey           =  -2.06      232  |   -0.76 2252 |   -1.30 2763 |   -3.77 1836 |  Eastern Ky.
2664  Amaya Robinson            =  -2.07      184  |   +0.67 1023 |   -2.75 3163 |   -7.82 2172 |  Duquesne
2665  Laniah Davis              =  -2.07      163  |   -1.24 2625 |   -0.83 2424 |  -14.34 2568 |  NIU
2666  McKayla Miller            =  -2.08      361  |   -0.96 2416 |   -1.12 2655 |  -14.28 2567 |  Lipscomb
2667  Dasia Hyams               =  -2.08      380  |   -0.75 2248 |   -1.33 2777 |  -16.15 2657 |  Houston Christian
2668  Meioshe Mason             =  -2.08      215  |   -1.07 2501 |   -1.02 2590 |  -19.39 2811 |  Eastern Ill.
2669  Olivia Johnson            =  -2.10      150  |   -2.40 3099 |   +0.29 1312 |  -18.74 2778 |  UNC Asheville
2670  Abby Eller                =  -2.11      120  |   -1.76 2899 |   -0.34 1949 |  -21.24 2875 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Olivia Vick               =  -2.11      176  |   +0.44 1191 |   -2.55 3139 |  -21.34 2878 |  Merrimack
2672  Haylie Adamski            =  -2.11      310  |   -1.33 2673 |   -0.78 2369 |  -14.66 2592 |  Lafayette
2673  Kailee Beaudion-Foliaki   =  -2.12      216  |   -0.44 1985 |   -1.67 2919 |   -6.01 2037 |  Northeastern
2674  Graecyn Parahi            =  -2.12      246  |   -1.40 2711 |   -0.72 2309 |  -17.79 2733 |  UC Riverside
2675  Tylissa Henderson         =  -2.12      268  |   -0.63 2147 |   -1.49 2852 |  -23.00 2938 |  Grambling
2676  Anna Rodgers              =  -2.13      263  |   -1.98 2982 |   -0.15 1781 |  -23.57 2954 |  Bellarmine
2677  Kaliya Perry              =  -2.13      291  |   -1.23 2619 |   -0.90 2498 |  -21.05 2866 |  UMES
2678  Kristina Rakotobe         =  -2.13      210  |   -1.35 2682 |   -0.78 2375 |   -8.57 2219 |  UNC Greensboro
2679  ALEX.CROUSE               =  -2.13      239  |   -1.05 2490 |   -1.08 2631 |  -10.82 2363 |  SFA
2680  Mya Crawford              =  -2.14      315  |   -1.11 2531 |   -1.03 2606 |   -9.45 2276 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Megan Rullo               =  -2.14      100  |   -1.45 2729 |   -0.69 2285 |  -11.00 2387 |  Drexel
2682  Maya Zilbershlag          =  -2.14      164  |   -1.18 2575 |   -0.97 2547 |   -4.33 1894 |  Purdue
2683  Ashanti Dias              =  -2.15      229  |   -0.87 2349 |   -1.27 2749 |  -19.23 2798 |  Long Beach St.
2684  Morane Dossou             =  -2.15      250  |   -0.28 1829 |   -1.87 2990 |   -7.02 2104 |  UT Arlington
2685  Hannah Smith              =  -2.16      340  |   -0.11 1658 |   -2.05 3036 |  -11.46 2420 |  Troy
2686  Frode Flos van der Schans =  -2.16      146  |   -2.05 3011 |   -0.12 1746 |  -10.14 2317 |  FIU
2687  Madisyn Moore-Nicholson   =  -2.16      171  |   -1.38 2701 |   -0.78 2373 |  -14.58 2589 |  American
2688  Niveya Henley             =  -2.16      233  |   -0.11 1657 |   -2.06 3038 |  -17.90 2740 |  Saint Mary's (CA)
2689  Stella Allison            =  -2.16      341  |   -2.22 3056 |   +0.06 1566 |  -18.02 2743 |  Northwestern St.
2690  Katie Ledden              =  -2.17      100  |   -1.72 2886 |   -0.45 2063 |  -19.46 2814 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Falon Bedke               =  -2.17      123  |   -2.58 3132 |   +0.41 1197 |   -4.96 1950 |  Chattanooga
2692  Makylah Moore             =  -2.17      300  |   -0.32 1871 |   -1.86 2987 |  -20.29 2844 |  UMES
2693  Meja Jägerskog            =  -2.18      126  |   -0.28 1838 |   -1.90 2999 |   -8.60 2222 |  Vermont
2694  Maddy Rendall             =  -2.18      128  |   -0.12 1672 |   -2.05 3037 |  -15.58 2636 |  West Florida
2695  Missy Nuku                =  -2.18      262  |   -2.67 3146 |   +0.50 1122 |  -10.42 2342 |  Sacred Heart
2696  Riley Talbert             =  -2.18      317  |   -0.53 2067 |   -1.65 2910 |  -14.83 2602 |  Kennesaw St.
2697  Riley Rismiller           =  -2.18      241  |   -0.48 2019 |   -1.70 2924 |  -19.04 2791 |  Kent St.
2698  Madison Butcher           =  -2.18      137  |   -1.57 2786 |   -0.61 2213 |  -24.21 2978 |  Cal Poly
2699  Nicole Willardson         =  -2.18      236  |   -1.02 2462 |   -1.16 2683 |   -7.35 2131 |  Weber St.
2700  Riley Stoker              =  -2.19      133  |   -0.22 1763 |   -1.97 3019 |  -13.82 2544 |  App State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Laura Vera Ramirez        =  -2.19      352  |   -1.23 2615 |   -0.96 2541 |  -11.73 2439 |  New Haven
2702  Jawelle Daquin            =  -2.19      161  |   -2.02 3005 |   -0.17 1802 |  -28.63 3088 |  Central Mich.
2703  Genesis Harris            =  -2.20      231  |   -2.28 3075 |   +0.08 1543 |  -20.60 2854 |  Tennessee St.
2704  Noa Lopez Tallon          =  -2.21      261  |   -1.38 2700 |   -0.83 2426 |   -8.80 2232 |  UAlbany
2705  Jayda Maves               =  -2.21      262  |   -1.74 2891 |   -0.47 2089 |  -14.66 2594 |  North Dakota
2706  Dakota Alston             =  -2.21      135  |   -1.81 2924 |   -0.40 2016 |  -31.05 3112 |  Morgan St.
2707  Alia Cordone              =  -2.22      101  |   -2.00 2995 |   -0.22 1856 |  -10.20 2322 |  New Hampshire
2708  Emmanuelle Broude         =  -2.22      166  |   -1.47 2746 |   -0.75 2338 |  -17.22 2712 |  Wofford
2709  Kate McGinnis             =  -2.22      195  |   -0.35 1901 |   -1.87 2989 |  -14.40 2571 |  Belmont
2710  Kyra Taylor               =  -2.23      151  |   -1.68 2848 |   -0.55 2158 |  -14.77 2599 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Maya Summerville          =  -2.23      142  |   -1.51 2759 |   -0.73 2314 |  -10.91 2374 |  Northeastern
2712  Brooke Paquette           =  -2.23      337  |   -1.43 2722 |   -0.80 2393 |  -22.48 2922 |  Stonehill
2713  Maliyah Lofton            =  -2.24      261  |   -1.76 2900 |   -0.48 2097 |   -5.02 1955 |  Mercer
2714  Kiera Neal                =  -2.24      160  |   -1.24 2621 |   -1.00 2576 |  -10.50 2345 |  Bethune-Cookman
2715  Finley Kennedy            =  -2.24      321  |   -1.23 2616 |   -1.01 2582 |  -13.89 2547 |  West Florida
2716  Carley Voce               =  -2.24      116  |   -1.41 2714 |   -0.84 2434 |  -25.39 3011 |  Lafayette
2717  Azjah Reeves              =  -2.25      251  |   -1.00 2440 |   -1.25 2738 |  -19.11 2794 |  Presbyterian
2718  Erin Maguire              =  -2.25      243  |   -0.29 1851 |   -1.95 3015 |  -19.47 2815 |  UTRGV
2719  Evelyn Tounkara           =  -2.25      357  |   -0.80 2293 |   -1.45 2827 |  -15.44 2629 |  Saint Mary's (CA)
2720  Fleur Gamal               =  -2.25      205  |   -1.60 2801 |   -0.65 2254 |  -15.06 2609 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Kylie Morris              =  -2.26      176  |   -1.05 2488 |   -1.21 2712 |  -18.24 2750 |  LIU
2722  Sumayah McIntosh          =  -2.27      146  |   -2.33 3087 |   +0.07 1552 |  -24.36 2983 |  Alabama A&M
2723  Chasity Wilson            =  -2.27      195  |   -1.39 2705 |   -0.88 2471 |  -25.52 3015 |  UMES
2724  Nyodie Guerard            =  -2.28      363  |   -2.35 3090 |   +0.07 1550 |  -21.53 2884 |  Mount St. Mary's
2725  Carla Subirats            =  -2.28      253  |   -2.59 3133 |   +0.32 1286 |   -8.21 2202 |  UMass Lowell
2726  Kyera Thornsbury          =  -2.28      310  |   -0.25 1795 |   -2.03 3031 |   -9.56 2281 |  Jacksonville St.
2727  Iriona Gravley            =  -2.28      171  |   -1.03 2466 |   -1.25 2742 |  -22.02 2900 |  FDU
2728  Kimora Fagan              =  -2.28      131  |   -0.73 2229 |   -1.56 2875 |  -16.34 2666 |  Kansas City
2729  Na'Kayjah Holman          =  -2.29      120  |   -0.81 2296 |   -1.48 2850 |  -22.22 2909 |  UT Martin
2730  Leah Bullard              =  -2.29      210  |   -1.63 2812 |   -0.67 2266 |  -18.99 2789 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Carlotta Cocuzza          =  -2.30      183  |   -1.22 2611 |   -1.07 2628 |  -11.80 2443 |  CSUN
2732  Aaliyah Smith             =  -2.30      342  |   -0.01 1569 |   -2.29 3103 |  -17.36 2717 |  Northern Ariz.
2733  Mariah Reed-Jones         =  -2.30      224  |   -1.56 2779 |   -0.75 2337 |  -24.23 2980 |  Mississippi Val.
2734  Ana Milanovic             =  -2.30      166  |   -1.61 2802 |   -0.70 2289 |   -8.34 2209 |  LMU (CA)
2735  Dalanna Carter            =  -2.31      362  |   -0.67 2178 |   -1.64 2908 |  -11.45 2418 |  Old Dominion
2736  Paris Locke               =  -2.31      268  |   -1.48 2747 |   -0.83 2425 |  -11.46 2419 |  N.C. A&T
2737  India McMahon             =  -2.31      127  |   -1.08 2516 |   -1.23 2726 |  -18.64 2773 |  Northwestern St.
2738  Claire Gregwer            =  -2.32      437  |   -0.74 2241 |   -1.57 2881 |   -3.93 1852 |  Purdue Fort Wayne
2739  Karly Fischer             =  -2.32      244  |   -2.10 3026 |   -0.22 1852 |  -11.55 2426 |  Marist
2740  Ysabella Von Seipler      =  -2.32      169  |   -1.02 2464 |   -1.29 2759 |  -24.61 2990 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Dresha Moore              =  -2.32      314  |   -1.45 2728 |   -0.87 2469 |  -16.91 2697 |  CSU Bakersfield
2742  Shayla Cordis             =  -2.32      156  |   -0.99 2429 |   -1.33 2778 |  -23.62 2956 |  Northern Ariz.
2743  Gemma Wichmann            =  -2.32      208  |   -1.69 2858 |   -0.63 2234 |  -14.70 2597 |  Loyola Chicago
2744  Chelsea Dike              =  -2.32      112  |   -1.58 2795 |   -0.73 2324 |  -15.48 2631 |  East Carolina
2745  Zoe Mesuch                =  -2.32      433  |   +0.26 1335 |   -2.58 3144 |  -10.81 2359 |  Navy
2746  Sydney Postell            =  -2.33      162  |   -1.54 2770 |   -0.79 2378 |  -22.45 2920 |  Le Moyne
2747  Mariah Hardy              =  -2.33      206  |   -1.69 2857 |   -0.64 2245 |  -11.27 2411 |  Bucknell
2748  Heidi Smith               =  -2.33      348  |   -1.71 2880 |   -0.62 2224 |  -16.41 2668 |  Morehead St.
2749  Jesslynn Jalomo           =  -2.33      191  |   -1.08 2509 |   -1.25 2741 |  -16.58 2680 |  UTRGV
2750  Jayci Allen               =  -2.33      359  |   -0.96 2411 |   -1.37 2794 |   -7.64 2156 |  Indiana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Kayla Lindsey             =  -2.33      262  |   -1.77 2906 |   -0.56 2167 |  -13.88 2546 |  ULM
2752  Charlotte Abraham         =  -2.34      404  |   -1.45 2730 |   -0.89 2487 |   -7.79 2171 |  Washington St.
2753  Sumer Lee                 =  -2.34      232  |   -1.43 2724 |   -0.91 2504 |  -18.51 2762 |  Cal Poly
2754  Molly Joyce               =  -2.34      348  |   -1.36 2689 |   -0.98 2557 |   -1.46 1637 |  South Dakota
2755  Natalia Williams          =  -2.34      204  |   -0.14 1699 |   -2.20 3076 |  -12.32 2469 |  Indiana St.
2756  Nevaeh Dickman            =  -2.34      468  |   -1.25 2631 |   -1.09 2640 |  -17.25 2714 |  Eastern Ill.
2757  McKenna Hoyt              =  -2.35      103  |   -1.21 2599 |   -1.15 2673 |  -21.58 2886 |  Longwood
2758  Peyton Olufson            =  -2.36      116  |   -0.77 2266 |   -1.58 2888 |  -10.34 2334 |  Saint Louis
2759  Kayla Solomon             =  -2.36      352  |   -1.93 2967 |   -0.43 2050 |   -5.02 1953 |  UMass Lowell
2760  Wesleigh Fergsuon         =  -2.36      172  |   -0.51 2045 |   -1.85 2984 |  -22.52 2927 |  Mount St. Mary's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Kylani Rookstool          =  -2.36      433  |   -0.10 1642 |   -2.26 3098 |  -16.15 2658 |  Utah St.
2762  Jessica Wangolo           =  -2.36      161  |   -1.14 2559 |   -1.22 2721 |  -22.07 2904 |  Le Moyne
2763  Avari Berry               =  -2.36      427  |   -0.64 2156 |   -1.72 2932 |  -10.83 2364 |  McNeese
2764  Hannah Fields             =  -2.37      323  |   -1.63 2817 |   -0.73 2322 |  -17.51 2719 |  Houston Christian
2765  Savannah Davis            =  -2.37      378  |   -0.11 1660 |   -2.26 3096 |   -6.40 2066 |  Tennessee Tech
2766  Cadence Dykstra           =  -2.37      277  |   -2.33 3082 |   -0.04 1665 |  -14.55 2586 |  Lindenwood
2767  Angie Smith               =  -2.37      267  |   -2.49 3120 |   +0.11 1502 |  -16.38 2667 |  Oakland
2768  Liz Udeze                 =  -2.37      151  |   -0.13 1685 |   -2.24 3093 |  -16.90 2696 |  Hawaii
2769  Alexis Davis              =  -2.38      246  |   -1.63 2818 |   -0.75 2340 |  -21.04 2865 |  Norfolk St.
2770  Ryan Davis                =  -2.38      214  |   -1.28 2646 |   -1.10 2644 |  -14.82 2601 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Jameela James             =  -2.38      147  |   -1.28 2645 |   -1.10 2646 |  -11.68 2434 |  Saint Louis
2772  Lily Esparza              =  -2.39      142  |   -1.22 2607 |   -1.17 2687 |  -21.63 2887 |  Denver
2773  Jizelle James             =  -2.39      157  |   -2.41 3100 |   +0.01 1602 |  -19.93 2834 |  Norfolk St.
2774  Maria Kealy               =  -2.39      249  |   -0.27 1814 |   -2.13 3048 |  -11.92 2447 |  Quinnipiac
2775  Olivia Poulivaati         =  -2.39      296  |   -0.89 2357 |   -1.51 2859 |  -13.22 2519 |  Nevada
2776  Jailyn Williams           =  -2.39      351  |   -1.70 2869 |   -0.69 2283 |   -4.93 1946 |  Ga. Southern
2777  Dylan Tse                 =  -2.40      119  |   -2.15 3040 |   -0.25 1877 |  -23.25 2943 |  UC Riverside
2778  Simone Pugh-Greaves       =  -2.40      100  |   -2.33 3085 |   -0.07 1694 |  -24.59 2988 |  New Haven
2779  Summer Henderson          =  -2.40      104  |   -1.91 2958 |   -0.49 2107 |  -21.69 2889 |  Winthrop
2780  Myla Benton               =  -2.40      175  |   -1.18 2578 |   -1.22 2720 |  -10.22 2325 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Laura Frances Willis      =  -2.40      250  |   -1.60 2799 |   -0.80 2391 |  -18.98 2787 |  A&M-Corpus Christi
2782  Jaida Cameron             =  -2.40      186  |   -1.11 2537 |   -1.29 2758 |  -23.40 2948 |  UMES
2783  Alexa Hocevar             =  -2.41      371  |   -1.22 2606 |   -1.19 2700 |   -4.48 1916 |  Cleveland St.
2784  Meegan Fahy               =  -2.41      337  |   -0.97 2420 |   -1.44 2822 |   -4.52 1919 |  Purdue Fort Wayne
2785  Laia Izquierdo Altimira   =  -2.41      225  |   -1.87 2946 |   -0.54 2154 |  -10.92 2375 |  Manhattan
2786  Sara Menendez             =  -2.41      117  |   -0.83 2320 |   -1.58 2887 |  -25.15 3006 |  Gardner-Webb
2787  Zoie Lofton               =  -2.42      103  |   -1.57 2783 |   -0.85 2449 |  -31.23 3115 |  Stetson
2788  Sophia Priestley          =  -2.43      155  |   -1.61 2804 |   -0.82 2408 |  -31.83 3125 |  Wagner
2789  Dekyra Mitchell           =  -2.43      160  |   -1.14 2560 |   -1.29 2756 |  -34.04 3146 |  Alcorn
2790  Imani Warren              =  -2.43      286  |   -1.73 2887 |   -0.70 2292 |   -4.13 1870 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Claudia Marina Gonzalez   =  -2.43      241  |   -1.28 2647 |   -1.15 2675 |  -22.80 2935 |  Merrimack
2792  Amarah Streiff            =  -2.43      257  |   -1.03 2465 |   -1.41 2810 |  -13.15 2515 |  Colgate
2793  Chazlyn Dettor            =  -2.43      240  |   -0.81 2303 |   -1.62 2903 |  -18.73 2777 |  UTRGV
2794  Ana Zesati                =  -2.44      201  |   -0.99 2432 |   -1.44 2826 |  -14.54 2584 |  Manhattan
2795  Savannah Stoker           =  -2.44      323  |   +0.61 1069 |   -3.05 3184 |  -14.84 2603 |  Utah Tech
2796  Mia Jordan                =  -2.45      202  |   -2.00 2994 |   -0.45 2067 |  -10.93 2377 |  Fla. Atlantic
2797  Julia Hall                =  -2.45      315  |   -1.09 2522 |   -1.36 2789 |  -10.55 2350 |  IU Indy
2798  Ane Valle                 =  -2.45      331  |   -2.43 3109 |   -0.02 1637 |  -10.12 2315 |  FDU
2799  Ndeye Sokhna Konteye      =  -2.46      107  |   -1.69 2853 |   -0.77 2364 |  -18.33 2752 |  Bethune-Cookman
2800  Aaliyah Gayles            =  -2.46      322  |   -0.58 2103 |   -1.89 2995 |  -19.45 2813 |  Utah St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Aaliyah Grant             =  -2.47      256  |   -1.85 2937 |   -0.62 2231 |  -26.14 3032 |  N.C. Central
2802  Sol Depetris              =  -2.48      199  |   -0.52 2053 |   -1.96 3016 |  -11.09 2393 |  Bowling Green
2803  Anna Campanelli           =  -2.48      228  |   -1.59 2798 |   -0.90 2497 |  -20.17 2840 |  Kent St.
2804  Hedda Hakanson            =  -2.49      135  |   -1.53 2767 |   -0.96 2542 |  -11.07 2391 |  UMass Lowell
2805  Avery Simmons             =  -2.49      132  |   -0.89 2360 |   -1.60 2899 |  -17.91 2741 |  Loyola Maryland
2806  Kamora Morgan             =  -2.49      273  |   -1.02 2458 |   -1.48 2846 |  -21.48 2882 |  Morehead St.
2807  Bojana Radnjic            =  -2.50      260  |   -2.24 3063 |   -0.26 1885 |   -6.17 2053 |  Idaho St.
2808  Tanavia Turpin            =  -2.50      322  |   -2.19 3052 |   -0.31 1927 |  -13.71 2538 |  New Haven
2809  Kensley Feltner           =  -2.50      413  |   -0.61 2131 |   -1.89 2998 |  -18.18 2747 |  Morehead St.
2810  Arissa Jenkins            =  -2.50       99  |   -1.21 2601 |   -1.29 2760 |  -23.51 2950 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Kylah Silver              =  -2.51      245  |   -2.36 3093 |   -0.15 1771 |   -9.64 2284 |  Providence
2812  Olivia Austin             =  -2.51      269  |   -2.60 3136 |   +0.09 1531 |   -9.37 2270 |  Dartmouth
2813  Celina Vilcinskas         =  -2.51      220  |   -2.16 3043 |   -0.36 1964 |  -27.41 3066 |  Charleston So.
2814  Kaitlyn Adams             =  -2.51      277  |   -1.76 2897 |   -0.76 2352 |  -33.51 3138 |  Texas Southern
2815  Jordyn Coleman            =  -2.52      119  |   -1.39 2709 |   -1.12 2660 |  -20.48 2850 |  Delaware
2816  Tyra Robinson             =  -2.53      173  |   -1.85 2939 |   -0.68 2274 |  -13.02 2509 |  SIUE
2817  Kamryn Wilson             =  -2.53      316  |   -0.95 2401 |   -1.58 2886 |   -7.76 2167 |  Lamar University
2818  Keanna Coburn             =  -2.53      160  |   -1.47 2744 |   -1.06 2622 |  -26.07 3026 |  Mississippi Val.
2819  Kate Donovan              =  -2.53      217  |   -1.54 2772 |   -0.99 2564 |   -4.07 1864 |  NJIT
2820  Taylor Swanson            =  -2.54      221  |   -2.62 3137 |   +0.08 1539 |  -20.28 2843 |  UC Riverside


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  London Harris             =  -2.54      167  |   -1.48 2749 |   -1.06 2621 |  -17.63 2725 |  North Dakota
2822  Kalise Hill               =  -2.54      278  |   -0.61 2135 |   -1.93 3008 |  -22.64 2931 |  UMES
2823  CC Quigley                =  -2.54      123  |   -2.15 3039 |   -0.39 2009 |  -21.67 2888 |  Lipscomb
2824  MADDIE.PENNEY             =  -2.54      307  |   -1.49 2754 |   -1.05 2618 |  -18.59 2769 |  UT Martin
2825  Olivia Hilliard           =  -2.54      211  |   -1.19 2592 |   -1.35 2787 |   -7.75 2165 |  East Carolina
2826  Sini Luukkonen            =  -2.55      343  |   -0.56 2092 |   -1.98 3020 |  -16.89 2694 |  Kent St.
2827  Teniesha Clarke           =  -2.55      219  |   -1.04 2481 |   -1.51 2860 |  -15.31 2625 |  Akron
2828  Venla Ulander             =  -2.55      249  |   -2.03 3007 |   -0.52 2135 |  -10.84 2366 |  North Ala.
2829  Remy Hearn                =  -2.56      195  |   -1.71 2871 |   -0.85 2446 |  -26.72 3050 |  Houston Christian
2830  Summer Davis              =  -2.56      315  |   -1.81 2925 |   -0.75 2339 |  -23.66 2958 |  Central Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Kailee Bransford          =  -2.57      169  |   -1.69 2854 |   -0.88 2478 |  -19.30 2807 |  Akron
2832  Avery Kelley              =  -2.57      353  |   -0.85 2335 |   -1.71 2929 |  -19.90 2832 |  Evansville
2833  Natiah Nelson             =  -2.57      248  |   -1.65 2832 |   -0.91 2511 |   -7.18 2117 |  Toledo
2834  Anise Geiger              =  -2.57      188  |   -0.09 1635 |   -2.48 3129 |  -34.23 3149 |  Delaware St.
2835  Kyla Hayes                =  -2.57      269  |   -0.27 1822 |   -2.30 3105 |   -3.11 1779 |  St. Bonaventure
2836  Lina Fimbo                =  -2.57      318  |   -1.18 2579 |   -1.40 2804 |  -19.61 2819 |  UTRGV
2837  Amaris Timmons            =  -2.58      123  |   -1.58 2792 |   -1.00 2569 |  -14.14 2561 |  Purdue Fort Wayne
2838  Ophelia Powell            =  -2.59      117  |   -0.99 2428 |   -1.60 2898 |  -24.82 2998 |  Wyoming
2839  Kayten Donley             =  -2.59      450  |   -0.38 1931 |   -2.21 3080 |  -14.57 2587 |  Oral Roberts
2840  Teagan Colvin             =  -2.60      377  |   -1.18 2577 |   -1.42 2816 |  -20.70 2858 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Sydney Piekny             =  -2.60      231  |   -0.79 2283 |   -1.81 2963 |  -17.12 2708 |  North Dakota
2842  Nandinkhusel Nyamjav      =  -2.60      352  |   +0.33 1287 |   -2.93 3178 |  -18.65 2774 |  Tennessee St.
2843  Kailani Merrell           =  -2.61      147  |   -1.99 2988 |   -0.62 2226 |   -8.72 2229 |  George Mason
2844  Kellyn Hunter             =  -2.61      185  |   -1.42 2717 |   -1.19 2703 |  -25.33 3009 |  Bellarmine
2845  Candela Garcia-Escribano  =  -2.61      398  |   -2.62 3138 |   +0.01 1609 |  -17.77 2732 |  Stetson
2846  Deniya Thornton           =  -2.62      248  |   -2.36 3092 |   -0.26 1894 |  -35.44 3155 |  Southern U.
2847  Taylor Johnson            =  -2.62      149  |   -1.67 2842 |   -0.96 2536 |  -28.04 3075 |  Central Mich.
2848  Mireia Mustaros           =  -2.62      340  |   -1.61 2803 |   -1.02 2591 |  -22.83 2936 |  Evansville
2849  Peyton Dincher            =  -2.63      133  |   -1.62 2807 |   -1.00 2577 |  -27.57 3070 |  Le Moyne
2850  Janavia Gage              =  -2.63      154  |   -2.11 3031 |   -0.51 2124 |  -12.91 2504 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Layke Fields              =  -2.63      170  |   -2.91 3164 |   +0.29 1316 |  -13.06 2510 |  Mercyhurst
2852  Marley Jeffers            =  -2.63      236  |   -2.91 3163 |   +0.28 1322 |  -26.71 3049 |  UMES
2853  Payton Dunbar             =  -2.63      229  |   -0.47 2010 |   -2.16 3062 |  -12.26 2467 |  Providence
2854  Dru Carlton               =  -2.65      336  |   +0.38 1240 |   -3.03 3182 |  -25.97 3024 |  Morgan St.
2855  Tre'Miyah Berry           =  -2.66      174  |   -1.48 2751 |   -1.18 2690 |  -21.48 2883 |  UNC Asheville
2856  Avery Blue                =  -2.66      145  |   -2.05 3012 |   -0.61 2208 |  -36.74 3166 |  Wagner
2857  Tove Caesar               =  -2.66      313  |   -0.61 2137 |   -2.05 3034 |  -17.80 2734 |  Houston Christian
2858  Tyra Taylor               =  -2.66      283  |   -1.25 2632 |   -1.41 2811 |  -18.36 2754 |  Ark.-Pine Bluff
2859  Delora Pricop             =  -2.66      117  |   -0.69 2200 |   -1.97 3018 |  -34.70 3152 |  Northwestern St.
2860  Maryan Eniafe             =  -2.67       99  |   -1.71 2872 |   -0.96 2539 |  -22.04 2901 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Kyori Lloyd               =  -2.67      131  |   -1.92 2964 |   -0.75 2344 |  -25.55 3017 |  UC Riverside
2862  Kenedie Haruna            =  -2.67      243  |   -1.09 2523 |   -1.58 2883 |  -19.92 2833 |  Niagara
2863  Anistan Leu               =  -2.67      217  |   -2.18 3048 |   -0.50 2110 |  -18.75 2780 |  Omaha
2864  Nisaa Muhammad            =  -2.68      179  |   -2.25 3065 |   -0.43 2054 |  -10.96 2383 |  UT Arlington
2865  Sidney Smith              =  -2.68      179  |   -0.51 2041 |   -2.18 3070 |  -11.59 2431 |  Elon
2866  Kyleigh Brown             =  -2.68      392  |   -0.26 1800 |   -2.43 3123 |  -20.38 2845 |  Portland St.
2867  Yasmine Djibril           =  -2.69      316  |   -2.15 3038 |   -0.54 2152 |  -11.15 2401 |  Canisius
2868  Savannah Rowland          =  -2.70      171  |   -1.95 2979 |   -0.74 2331 |  -33.33 3136 |  Bellarmine
2869  Grace Okih                =  -2.70      177  |   -1.00 2441 |   -1.70 2926 |  -26.46 3043 |  Wright St.
2870  Dylande Innocent          =  -2.70      145  |   -0.78 2276 |   -1.91 3003 |  -25.09 3004 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Ava Sollenne              =  -2.70      185  |   -0.68 2188 |   -2.02 3028 |  -14.07 2555 |  Quinnipiac
2872  Safiyah Sugapong          =  -2.70      105  |   -2.00 2993 |   -0.71 2295 |  -25.71 3022 |  Denver
2873  Lihi Azouri               =  -2.71      211  |   -0.44 1981 |   -2.27 3099 |  -19.23 2799 |  Saint Mary's (CA)
2874  Isys Dunphy               =  -2.71      139  |   -1.57 2785 |   -1.14 2669 |  -24.81 2997 |  Central Conn. St.
2875  Yasmeen Brightwell        =  -2.71      139  |   -0.98 2422 |   -1.73 2938 |  -26.45 3040 |  Presbyterian
2876  Alexa Washington          =  -2.71      283  |   -1.78 2908 |   -0.94 2528 |  -10.24 2327 |  North Florida
2877  Maya Anderson             =  -2.72      261  |   -1.81 2920 |   -0.91 2508 |  -12.13 2461 |  Detroit Mercy
2878  Shun'teria Anumele        =  -2.72      144  |   -1.79 2912 |   -0.93 2522 |  -29.32 3093 |  Alabama A&M
2879  Cristen Carter            =  -2.72      246  |   -1.91 2960 |   -0.81 2402 |  -22.07 2903 |  Penn St.
2880  Taziya Harris             =  -2.72      194  |   -1.40 2710 |   -1.33 2775 |  -26.29 3037 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Kara Bartels              =  -2.72      235  |   -2.33 3084 |   -0.40 2012 |  -26.22 3035 |  Central Mich.
2882  London Gamble             =  -2.73      251  |   -1.94 2970 |   -0.79 2384 |  -19.63 2820 |  UC Riverside
2883  Aaliyah Broadus           =  -2.73      175  |   -1.69 2852 |   -1.05 2614 |  -10.66 2354 |  Wichita St.
2884  Raven LeXander            =  -2.75      183  |   -2.01 3002 |   -0.74 2332 |  -22.06 2902 |  Stetson
2885  Leah Middleton            =  -2.75      442  |   -1.03 2467 |   -1.73 2933 |  -10.32 2333 |  NIU
2886  Bella Edwards             =  -2.76      115  |   -1.00 2444 |   -1.76 2948 |  -20.44 2847 |  Kansas City
2887  Cassidy Gladney           =  -2.76      253  |   -1.17 2572 |   -1.59 2893 |  -19.29 2806 |  Jackson St.
2888  Arene Iyekekpolor         =  -2.76      153  |   -1.16 2567 |   -1.60 2896 |  -35.57 3156 |  Alcorn
2889  Anaja Hall                =  -2.76      117  |   -2.05 3013 |   -0.71 2298 |  -47.32 3202 |  Southern U.
2890  Krystal Haddock           =  -2.77      227  |   -1.95 2976 |   -0.82 2412 |  -22.32 2914 |  Presbyterian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Sydney Pettis             =  -2.78      121  |   -1.85 2940 |   -0.93 2524 |  -41.75 3192 |  Texas Southern
2892  Shaniyah McCarthy         =  -2.78      152  |   -0.60 2120 |   -2.19 3073 |  -27.34 3064 |  Florida A&M
2893  Naima Diawara             =  -2.79      309  |   -1.19 2589 |   -1.60 2897 |   -9.92 2298 |  Detroit Mercy
2894  Madeline Gibbs            =  -2.80      185  |   -1.54 2769 |   -1.26 2746 |   -4.35 1898 |  Eastern Wash.
2895  Mya Mayberry              =  -2.80      133  |   -1.28 2644 |   -1.52 2866 |  -21.24 2874 |  North Florida
2896  Liana Salamone            =  -2.80      343  |   -1.68 2849 |   -1.12 2658 |  -17.00 2702 |  Central Conn. St.
2897  Ebony Taylor-Smith        =  -2.81      269  |   -0.59 2116 |   -2.22 3084 |  -19.75 2826 |  Long Beach St.
2898  Tocarra Johnson           =  -2.81      146  |   -1.98 2987 |   -0.83 2414 |  -16.70 2685 |  Winthrop
2899  Lila Posthuma             =  -2.81      275  |   -0.58 2104 |   -2.23 3087 |   -9.75 2288 |  Bradley
2900  Breayah Jefferson         =  -2.82      163  |   -1.36 2691 |   -1.46 2839 |  -30.04 3103 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Jadaya Branch             =  -2.83      366  |   -1.16 2565 |   -1.67 2917 |  -23.84 2968 |  LSU New Orleans
2902  Zala Srot                 =  -2.83      239  |   -1.58 2796 |   -1.24 2732 |   -9.16 2255 |  Fordham
2903  Aaliyah Baldwin           =  -2.83      350  |   -2.07 3017 |   -0.77 2360 |  -18.00 2742 |  Georgia St.
2904  Lillian Merow             =  -2.83      145  |   -0.62 2140 |   -2.21 3082 |  -30.61 3108 |  Southeastern La.
2905  Dariasia Pitts            =  -2.84      231  |   -2.36 3091 |   -0.49 2105 |  -19.96 2835 |  UNC Asheville
2906  Jahzara Leamon            =  -2.85      146  |   -1.82 2928 |   -1.03 2601 |  -36.27 3159 |  Morgan St.
2907  Jasmine Felton            =  -2.85      459  |   -0.85 2331 |   -2.00 3025 |  -16.78 2689 |  Campbell
2908  Carlota Rey Martinez      =  -2.85      156  |   -1.90 2956 |   -0.95 2533 |  -15.22 2617 |  Bradley
2909  Aloni Oliver              =  -2.86      159  |   -0.62 2142 |   -2.24 3089 |  -24.62 2991 |  CSU Bakersfield
2910  Peyton Wohlford           =  -2.87      179  |   -1.35 2686 |   -1.51 2863 |  -22.26 2912 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Haley Poser               =  -2.87      285  |   -1.08 2515 |   -1.79 2957 |  -16.24 2663 |  Lafayette
2912  Corynne Hauser            =  -2.87      156  |   -1.04 2480 |   -1.83 2972 |  -18.63 2772 |  Kent St.
2913  Anja Bukvic               =  -2.88      171  |   -1.03 2471 |   -1.85 2980 |  -10.55 2349 |  Northeastern
2914  Aretha Linger             =  -2.88      275  |   -1.34 2678 |   -1.54 2871 |  -20.81 2859 |  Presbyterian
2915  Hailey Buckman            =  -2.89      376  |   -0.82 2314 |   -2.07 3040 |  -20.55 2853 |  Southeast Mo. St.
2916  Amber Howard              =  -2.90      255  |   -1.30 2652 |   -1.59 2894 |  -23.19 2940 |  Coppin St.
2917  Lily Ba                   =  -2.90      108  |   -1.75 2893 |   -1.15 2678 |  -21.31 2877 |  Wichita St.
2918  Jolie Mantz               =  -2.90      232  |   -2.50 3124 |   -0.40 2017 |  -20.52 2852 |  South Alabama
2919  Ebere Egbirika            =  -2.90      191  |   -1.69 2855 |   -1.22 2717 |  -25.70 3021 |  Saint Peter's
2920  Grace Lanier              =  -2.92      425  |   -1.00 2446 |   -1.92 3007 |  -16.75 2686 |  Georgia St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Londyn Walker             =  -2.93      276  |   -2.50 3123 |   -0.44 2057 |  -17.15 2710 |  Alabama St.
2922  Oliwia Pelka              =  -2.94      302  |   -1.04 2479 |   -1.90 3000 |  -15.76 2639 |  Eastern Mich.
2923  Kendal Moxey              =  -2.95      311  |   -0.54 2074 |   -2.40 3118 |  -19.75 2825 |  Le Moyne
2924  Da'Naya Ross              =  -2.95      389  |   -0.08 1628 |   -2.87 3170 |  -24.35 2982 |  Grambling
2925  Dallas Pierce             =  -2.95      106  |   -1.94 2968 |   -1.01 2586 |  -33.42 3137 |  Delaware St.
2926  Jayla Koser               =  -2.95      316  |   -2.15 3041 |   -0.80 2394 |  -24.53 2986 |  Mount St. Mary's
2927  Emilie Sorensen           =  -2.96      383  |   -1.94 2971 |   -1.03 2602 |  -11.17 2403 |  NIU
2928  Morgan Boyd               =  -2.97      166  |   -0.24 1784 |   -2.73 3159 |  -21.96 2897 |  McNeese
2929  Caroline Eaglin           =  -2.97      225  |   -2.06 3015 |   -0.90 2503 |  -26.47 3045 |  Northern Ky.
2930  Gianna Ericksen           =  -2.97      253  |   -1.72 2882 |   -1.25 2740 |  -29.75 3100 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Nyah Hardy                =  -2.97      167  |   -1.98 2983 |   -1.00 2567 |  -24.60 2989 |  Eastern Ill.
2932  Ruzgar Christina Boyle    =  -2.97      136  |   -2.12 3032 |   -0.86 2460 |  -18.54 2763 |  Manhattan
2933  Alecia Doyle              =  -2.98      269  |   -2.18 3049 |   -0.80 2387 |  -12.48 2477 |  NIU
2934  Mikayla Taborn            =  -2.98      188  |   -2.22 3057 |   -0.76 2355 |  -22.38 2915 |  Campbell
2935  Alexis Swillis            =  -2.98      340  |   -1.47 2745 |   -1.51 2861 |  -13.31 2521 |  Nevada
2936  Ashley Buragas            =  -3.00      309  |   -2.01 3001 |   -0.99 2562 |  -18.95 2786 |  Le Moyne
2937  Lily Espelet              =  -3.00      310  |   -0.86 2340 |   -2.14 3052 |  -18.99 2788 |  UT Martin
2938  Raegan Starks             =  -3.00      317  |   -1.42 2718 |   -1.58 2884 |  -18.58 2768 |  Tennessee St.
2939  Armanda Sindalawa         =  -3.01      279  |   -2.08 3021 |   -0.93 2519 |   -8.33 2208 |  UTEP
2940  Braelynn Barnett          =  -3.01      140  |   -1.79 2916 |   -1.21 2714 |  -12.75 2495 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Giselle Dogan             =  -3.01      142  |   -1.19 2594 |   -1.82 2968 |  -19.36 2810 |  SIUE
2942  Nikki Stanic              =  -3.01      227  |   -1.17 2570 |   -1.85 2983 |  -17.59 2723 |  Houston Christian
2943  Kaelyn Flowers            =  -3.02      326  |   -1.02 2460 |   -1.99 3021 |  -15.13 2612 |  Kennesaw St.
2944  Dessirae Ulmer            =  -3.02      137  |   -1.54 2774 |   -1.48 2848 |  -29.49 3096 |  Cal Poly
2945  Mercy Lasu                =  -3.03      123  |   -1.92 2965 |   -1.11 2649 |  -38.86 3183 |  Morgan St.
2946  Selenay Tanik             =  -3.03      355  |   -0.89 2363 |   -2.14 3050 |  -23.22 2942 |  Charleston So.
2947  Kendall Dykstra           =  -3.03      234  |   -0.82 2308 |   -2.22 3083 |  -19.31 2808 |  Utah Tech
2948  Mariah Jones              =  -3.04      183  |   -1.13 2553 |   -1.91 3001 |  -31.76 3124 |  Delaware St.
2949  Indiya Bowen              =  -3.04      369  |   -1.20 2595 |   -1.84 2978 |  -17.51 2720 |  Ark.-Pine Bluff
2950  Regan Juenemann           =  -3.05      104  |   -1.90 2954 |   -1.15 2674 |  -30.21 3104 |  Omaha


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Kristen Kelly             =  -3.05      382  |   -1.46 2738 |   -1.59 2892 |  -22.21 2908 |  Merrimack
2952  Allia von Schlegell       =  -3.05      410  |   -0.95 2407 |   -2.10 3044 |  -13.32 2522 |  Valparaiso
2953  Kayla Hopson              =  -3.05      298  |   -1.31 2656 |   -1.75 2942 |  -12.84 2500 |  Quinnipiac
2954  Olivia Smith              =  -3.06      422  |   -0.79 2280 |   -2.27 3101 |  -18.57 2766 |  UT Martin
2955  Tyler Jones               =  -3.07      246  |   -1.47 2742 |   -1.60 2895 |  -25.57 3019 |  UT Martin
2956  Yazmin Edwards            =  -3.07      174  |   -2.70 3149 |   -0.37 1986 |  -13.50 2528 |  UMass Lowell
2957  Noemi Arvai               =  -3.08      297  |   -1.62 2811 |   -1.45 2830 |  -22.44 2919 |  Long Beach St.
2958  Solene Jackson            =  -3.08      177  |   -2.02 3003 |   -1.06 2623 |  -16.61 2683 |  Jacksonville St.
2959  Erin Henry                =  -3.08      314  |   -2.07 3020 |   -1.01 2580 |  -16.28 2665 |  ULM
2960  Sara Basaran              =  -3.10      325  |   -1.31 2659 |   -1.79 2958 |  -24.90 3000 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Jamaria Freeman           =  -3.10      323  |   -2.29 3076 |   -0.81 2396 |  -17.74 2728 |  UNC Asheville
2962  Molly Masingale           =  -3.11      288  |   -1.80 2918 |   -1.31 2770 |  -14.08 2556 |  Wofford
2963  Camryn Golston            =  -3.11      321  |   -0.58 2106 |   -2.53 3134 |  -19.40 2812 |  South Alabama
2964  Simone Lewis              =  -3.11      161  |   -2.45 3114 |   -0.66 2261 |  -18.75 2781 |  Holy Cross
2965  Mireia Jurado             =  -3.11      218  |   -1.24 2622 |   -1.88 2991 |  -16.25 2664 |  Loyola Chicago
2966  Kailey Kalet              =  -3.12      213  |   -1.01 2454 |   -2.11 3047 |  -14.26 2565 |  Loyola Maryland
2967  Abby Price                =  -3.13      249  |   -1.70 2866 |   -1.43 2821 |  -19.89 2831 |  Maine
2968  Keelie Kronberger         =  -3.14      289  |   -0.99 2433 |   -2.14 3055 |  -17.51 2721 |  Oral Roberts
2969  Lakresha Edwards          =  -3.14      376  |   -2.22 3055 |   -0.92 2516 |   -3.09 1777 |  Fordham
2970  Eli Clark                 =  -3.15      367  |   -1.69 2861 |   -1.46 2835 |  -18.63 2771 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Eryn McKinzie             =  -3.15      288  |   -1.67 2846 |   -1.48 2849 |  -24.21 2979 |  Southeastern La.
2972  Sophia Georgiades         =  -3.16      349  |   -1.71 2873 |   -1.45 2828 |  -10.35 2337 |  Boston U.
2973  Paula Acin                =  -3.16      168  |   -3.05 3175 |   -0.11 1745 |  -11.42 2416 |  FIU
2974  Merit Innocent            =  -3.17      348  |   -1.25 2630 |   -1.92 3005 |  -26.88 3053 |  Morgan St.
2975  Amaya Shaw                =  -3.17      253  |   -1.36 2690 |   -1.81 2964 |  -21.29 2876 |  UNC Asheville
2976  Yar Manyiel               =  -3.17      179  |   -2.67 3145 |   -0.51 2116 |  -24.16 2975 |  Southeast Mo. St.
2977  Aunyai' Deere             =  -3.18      304  |   -1.23 2612 |   -1.95 3014 |  -23.78 2962 |  Chicago St.
2978  Elena Bertrand            =  -3.18      206  |   -2.44 3110 |   -0.74 2329 |  -18.35 2753 |  Lipscomb
2979  Daniella Matus            =  -3.18      165  |   -1.18 2582 |   -2.00 3024 |  -17.84 2737 |  Delaware
2980  Lanae Riley               =  -3.18      330  |   -0.65 2164 |   -2.53 3135 |  -22.23 2910 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Shania Nichols            =  -3.18      182  |   -1.34 2676 |   -1.85 2982 |  -18.65 2775 |  Kennesaw St.
2982  Madison Bush-Lewis        =  -3.19      348  |   -3.49 3195 |   +0.30 1297 |  -10.71 2356 |  Winthrop
2983  Maya McCorkle             =  -3.19      371  |   -2.38 3094 |   -0.82 2406 |  -26.91 3056 |  Delaware St.
2984  Asia Keels                =  -3.19      288  |   -1.58 2788 |   -1.62 2901 |  -23.48 2949 |  Norfolk St.
2985  Sydney Thomas             =  -3.20      100  |   -0.92 2376 |   -2.28 3102 |  -43.80 3198 |  Prairie View
2986  Alexiz Graise             =  -3.20      106  |   -2.41 3102 |   -0.79 2383 |  -38.75 3181 |  Morgan St.
2987  Nicora Patrick            =  -3.20      164  |   -1.79 2913 |   -1.41 2812 |  -23.89 2970 |  Central Conn. St.
2988  Stella Sgro               =  -3.20      150  |   -2.12 3034 |   -1.08 2632 |  -38.35 3178 |  Wagner
2989  Kaylynn Janes             =  -3.21      191  |   -3.00 3172 |   -0.21 1840 |  -19.83 2829 |  UNI
2990  Kayla Sullivan            =  -3.21      149  |   -1.47 2740 |   -1.75 2944 |  -23.99 2971 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Aliza Murray              =  -3.23      156  |   -2.42 3106 |   -0.81 2399 |  -30.31 3107 |  UMES
2992  Ella Pelletier            =  -3.23      347  |   -1.29 2650 |   -1.94 3012 |  -24.01 2972 |  Stonehill
2993  Ella Wedin                =  -3.23      204  |   -1.77 2903 |   -1.46 2838 |  -22.50 2924 |  Saint Mary's (CA)
2994  Natalie Barnes            =  -3.24      246  |   -1.63 2822 |   -1.61 2900 |  -16.77 2687 |  Samford
2995  Kenadi Banks              =  -3.25      138  |   -1.34 2675 |   -1.91 3004 |  -42.54 3193 |  N.C. Central
2996  Reese Roggenburk          =  -3.27      250  |   -2.39 3098 |   -0.88 2476 |  -26.25 3036 |  Stonehill
2997  Iva Medugorac             =  -3.28      368  |   -1.83 2931 |   -1.45 2834 |  -24.03 2973 |  Charleston So.
2998  Olivia Alvarez            =  -3.29      421  |   -2.01 2999 |   -1.28 2752 |  -13.80 2542 |  Maine
2999  JADORE.HAYES.HAYES        =  -3.29      319  |   -1.08 2510 |   -2.21 3079 |  -14.73 2598 |  South Carolina St.
3000  Kate Allard               =  -3.30      375  |   -0.53 2071 |   -2.77 3164 |   -9.91 2296 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Aliyah Collins            =  -3.30      361  |   -1.00 2443 |   -2.30 3106 |  -21.84 2896 |  Southeastern La.
3002  Neta Mayshar              =  -3.31      121  |   -1.84 2936 |   -1.47 2841 |  -16.54 2676 |  Vermont
3003  Laila Hankerson           =  -3.32      241  |   -2.12 3033 |   -1.20 2709 |  -16.47 2671 |  Colgate
3004  Naiya Carney              =  -3.32      248  |   -3.24 3186 |   -0.09 1715 |  -22.95 2937 |  A&M-Corpus Christi
3005  Zaria Hurston             =  -3.33      246  |   -2.21 3053 |   -1.12 2656 |  -38.98 3184 |  Southern U.
3006  Jailynn Clayton           =  -3.33      288  |   -2.62 3140 |   -0.71 2297 |  -23.82 2965 |  UMES
3007  Molly Corcoran            =  -3.34      114  |   -0.85 2330 |   -2.49 3130 |  -25.28 3007 |  Colgate
3008  Janiya Murphy             =  -3.34      181  |   -1.89 2951 |   -1.45 2831 |  -34.15 3147 |  Prairie View
3009  Julieta Ceja              =  -3.36      411  |   -3.57 3197 |   +0.20 1402 |  -17.80 2735 |  South Alabama
3010  Clara Glad                =  -3.37      441  |   -1.99 2991 |   -1.38 2798 |  -19.25 2802 |  Eastern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Lenora Nkangwen           =  -3.38      196  |   -2.62 3139 |   -0.75 2348 |  -30.62 3109 |  Mount St. Mary's
3012  Karmen McDuffie           =  -3.38      105  |   -1.71 2870 |   -1.67 2918 |  -40.84 3190 |  Mount St. Mary's
3013  Laynee Torres-Kahapea     =  -3.38      345  |   -1.35 2683 |   -2.03 3030 |  -21.80 2892 |  Portland St.
3014  Praise Matthews           =  -3.40      147  |   -2.39 3097 |   -1.01 2578 |  -28.56 3084 |  Le Moyne
3015  Joy Osigwe                =  -3.41      136  |   -1.23 2617 |   -2.17 3068 |  -21.20 2872 |  Fordham
3016  Hillary Offing            =  -3.41      181  |   -1.58 2790 |   -1.83 2970 |  -19.96 2836 |  Valparaiso
3017  Kendal Robinson           =  -3.41      200  |   -1.50 2755 |   -1.91 3002 |  -10.34 2335 |  Wichita St.
3018  Kennedy Coles             =  -3.42      188  |   -1.85 2938 |   -1.57 2880 |  -28.40 3081 |  Niagara
3019  Makayla Legette           =  -3.42      329  |   -2.47 3118 |   -0.95 2534 |  -21.11 2869 |  Gardner-Webb
3020  Natalie Huff              =  -3.42      315  |   -1.27 2638 |   -2.16 3060 |  -23.21 2941 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Corniya Clay              =  -3.43      253  |   -1.73 2888 |   -1.70 2925 |  -14.85 2604 |  Canisius
3022  Chloe Sisco               =  -3.44      214  |   -2.42 3104 |   -1.03 2600 |  -27.58 3072 |  Chicago St.
3023  Phoena Dadson             =  -3.45      124  |   -1.99 2992 |   -1.45 2832 |  -35.08 3153 |  Stonehill
3024  Katie Leonard             =  -3.45      259  |   -1.62 2805 |   -1.83 2974 |  -14.54 2585 |  Cornell
3025  Nyaluak Dak               =  -3.46      194  |   -1.22 2608 |   -2.24 3091 |  -22.61 2929 |  Omaha
3026  Emma Dasovich             =  -3.47      268  |   -1.67 2841 |   -1.80 2962 |  -24.29 2981 |  Northern Ariz.
3027  Bailey Burns              =  -3.47      190  |   -2.45 3111 |   -1.03 2603 |  -43.74 3197 |  Texas Southern
3028  Ahmani Klabunde           =  -3.49      271  |   -0.75 2250 |   -2.74 3161 |  -14.54 2583 |  Queens (NC)
3029  Mimi Lazarevic            =  -3.49      143  |   -0.45 1987 |   -3.04 3183 |  -28.62 3087 |  UT Martin
3030  Julia Webster             =  -3.51      269  |   -2.27 3072 |   -1.24 2729 |  -27.10 3060 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Nahia Esnaola             =  -3.51      193  |   -1.63 2816 |   -1.88 2992 |  -36.54 3163 |  Wagner
3032  Annika Corcoran           =  -3.52      193  |   -2.74 3152 |   -0.78 2368 |  -13.75 2540 |  Cleveland St.
3033  Sophie Chard Peloquin     =  -3.52      123  |   -0.93 2387 |   -2.59 3145 |  -32.90 3132 |  UT Martin
3034  Kayla Martin              =  -3.52      273  |   -2.80 3157 |   -0.72 2312 |  -22.77 2934 |  Gardner-Webb
3035  Nina Višnjevac            =  -3.53      212  |   -0.38 1928 |   -3.15 3187 |  -19.26 2803 |  American
3036  Ava Smith                 =  -3.53      302  |   -1.75 2894 |   -1.78 2956 |  -17.60 2724 |  Utah Tech
3037  Taylor Donaldson          =  -3.53      309  |   -1.37 2693 |   -2.16 3063 |  -20.62 2855 |  Wyoming
3038  Zoe Newland               =  -3.53      320  |   -1.88 2948 |   -1.66 2911 |  -22.26 2913 |  Southeast Mo. St.
3039  Megan Sias                =  -3.54      270  |   -1.31 2668 |   -2.22 3085 |  -29.69 3098 |  Stonehill
3040  Maren McKenna             =  -3.54      119  |   -2.17 3046 |   -1.38 2796 |  -21.82 2894 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jade Brown                =  -3.54      245  |   -3.25 3188 |   -0.30 1917 |  -19.68 2822 |  Omaha
3042  Ella Meabon               =  -3.56      307  |   -2.38 3096 |   -1.17 2689 |  -14.49 2579 |  Colgate
3043  Lena Most                 =  -3.57      122  |   -0.68 2192 |   -2.88 3173 |  -31.13 3113 |  Cal Poly
3044  Rylan Buschell            =  -3.57      257  |   -2.97 3170 |   -0.60 2202 |  -28.56 3085 |  Central Mich.
3045  Amy Pateman               =  -3.59      124  |   -1.74 2889 |   -1.85 2986 |  -30.88 3110 |  UC Riverside
3046  Izabella Asp              =  -3.60      173  |   -0.95 2402 |   -2.65 3155 |  -14.70 2596 |  UMass Lowell
3047  Cadence Johnson           =  -3.60      159  |   -2.41 3103 |   -1.19 2698 |  -21.73 2890 |  UAlbany
3048  Payton Miller             =  -3.61      357  |   -2.11 3029 |   -1.50 2855 |  -19.13 2796 |  Northwestern St.
3049  Marianah Achol            =  -3.61      265  |   -1.90 2952 |   -1.72 2931 |  -37.54 3171 |  Texas Southern
3050  Triniti Ralston           =  -3.62      284  |   -2.33 3088 |   -1.29 2755 |  -26.62 3047 |  Bellarmine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Talia Harris              =  -3.62      312  |   -1.19 2591 |   -2.44 3124 |  -21.08 2868 |  Kent St.
3052  Janae Tyler               =  -3.63      177  |   -1.58 2791 |   -2.05 3035 |  -27.98 3074 |  Kent St.
3053  Katarina Veljovic         =  -3.63      274  |   -1.95 2978 |   -1.68 2921 |  -26.71 3048 |  Niagara
3054  Kailyn Berry              =  -3.63      279  |   -1.63 2815 |   -2.00 3023 |  -22.49 2923 |  Long Beach St.
3055  Danaeja Romero- Ah Sam    =  -3.63      286  |   -1.31 2669 |   -2.32 3109 |  -24.57 2987 |  Georgia St.
3056  Dezuray McGill            =  -3.64      225  |   -2.25 3066 |   -1.38 2801 |  -16.06 2650 |  North Florida
3057  Caitlin Lord              =  -3.65      107  |   -2.19 3051 |   -1.46 2840 |  -37.10 3167 |  A&M-Corpus Christi
3058  Jaela Smith               =  -3.66      192  |   -2.23 3060 |   -1.43 2818 |  -37.56 3172 |  Alcorn
3059  Janessa Williams          =  -3.66      343  |   -1.78 2907 |   -1.88 2993 |  -16.95 2700 |  LIU
3060  Vanessa Wimberly          =  -3.66      294  |   -1.98 2986 |   -1.68 2922 |  -23.83 2966 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Kristen Johnson           =  -3.67      236  |   -1.58 2793 |   -2.08 3042 |  -22.70 2932 |  Florida A&M
3062  Michaela Bogans           =  -3.67      328  |   -3.26 3189 |   -0.41 2030 |  -34.25 3151 |  Texas Southern
3063  Faye Williams             =  -3.68      253  |   -2.60 3134 |   -1.08 2633 |  -26.14 3030 |  Southeast Mo. St.
3064  Sidney Skrobot            =  -3.68      147  |   -3.15 3183 |   -0.53 2139 |  -26.19 3034 |  Western Ill.
3065  Breana Delaney            =  -3.70      284  |   -2.19 3050 |   -1.51 2862 |  -26.97 3057 |  Stonehill
3066  Jaida Helm                =  -3.73      281  |   -1.18 2586 |   -2.54 3137 |  -30.27 3105 |  Delaware St.
3067  Sierra Chambers           =  -3.73      385  |   -1.84 2934 |   -1.89 2996 |  -12.07 2459 |  Nevada
3068  DeAvion Wilson            =  -3.73      344  |   -1.79 2917 |   -1.93 3010 |  -33.53 3139 |  Texas Southern
3069  Sophia Zufelt             =  -3.74      287  |   -1.56 2781 |   -2.17 3069 |  -18.81 2782 |  Utah Tech
3070  Alana Shields             =  -3.75      199  |   -1.69 2856 |   -2.06 3039 |  -37.71 3174 |  Prairie View


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Asia Wilson               =  -3.76      325  |   -1.23 2618 |   -2.53 3133 |  -14.47 2578 |  Buffalo
3072  Briana Young              =  -3.76      198  |   -2.22 3058 |   -1.54 2870 |  -19.07 2792 |  Buffalo
3073  Demya Porter              =  -3.77      219  |   -2.26 3070 |   -1.51 2856 |  -37.62 3173 |  Southern U.
3074  Payton Futch              =  -3.77      188  |   -2.27 3073 |   -1.49 2853 |  -23.57 2953 |  Little Rock
3075  Princess Anderson         =  -3.79      346  |   -2.17 3047 |   -1.62 2902 |  -27.47 3067 |  Grambling
3076  Sophia Ross               =  -3.79      146  |   -2.57 3131 |   -1.22 2719 |  -27.84 3073 |  UNC Asheville
3077  Mackenzie Joseph          =  -3.80      169  |   -2.08 3022 |   -1.71 2930 |  -34.23 3150 |  LSU New Orleans
3078  Sana'a Garrett            =  -3.81      305  |   -1.70 2864 |   -2.11 3045 |  -24.65 2993 |  Norfolk St.
3079  TRINITY.BUTLER            =  -3.81      272  |   -2.23 3059 |   -1.58 2885 |  -16.04 2649 |  South Carolina St.
3080  Gaia Castelli             =  -3.83      261  |   -1.67 2847 |   -2.15 3058 |  -27.48 3068 |  Northern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Persais Williams          =  -3.83      235  |   -2.45 3113 |   -1.38 2800 |  -25.09 3005 |  Florida A&M
3082  Laura Ring                =  -3.84      258  |   -1.70 2867 |   -2.14 3053 |  -13.85 2545 |  Manhattan
3083  Maja Dilen                =  -3.84      240  |   -1.59 2797 |   -2.25 3094 |  -24.68 2994 |  Wright St.
3084  Nihoa Dunn                =  -3.85      314  |   -0.65 2165 |   -3.20 3190 |  -23.83 2967 |  Portland St.
3085  Kati Ollilainen           =  -3.85      346  |   -3.11 3181 |   -0.74 2330 |  -19.24 2800 |  Wyoming
3086  Kiyla Fowler              =  -3.86      225  |   -1.55 2775 |   -2.32 3110 |  -28.54 3083 |  Mount St. Mary's
3087  Noelle Hubert             =  -3.89      364  |   -2.45 3112 |   -1.44 2824 |  -25.62 3020 |  Northern Ky.
3088  Sarah Hurley              =  -3.89      251  |   -1.66 2835 |   -2.23 3088 |  -13.69 2536 |  Cleveland St.
3089  Lamaria Estridge          =  -3.91      245  |   -1.31 2667 |   -2.60 3147 |  -23.74 2961 |  Saint Peter's
3090  Amira Ofunniyin           =  -3.91      207  |   -2.46 3115 |   -1.45 2833 |  -25.83 3023 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Jade Campbell             =  -3.92      146  |   -1.99 2989 |   -1.93 3011 |  -38.79 3182 |  Niagara
3092  Lucia Chico Fernandez     =  -3.92      128  |   -1.72 2883 |   -2.20 3077 |  -36.47 3161 |  Long Beach St.
3093  Aaliyah Youngblood        =  -3.94      390  |   -0.26 1811 |   -3.67 3203 |   -8.70 2228 |  Indiana St.
3094  Favour Anyaele            =  -3.95      282  |   -3.34 3191 |   -0.61 2215 |  -22.74 2933 |  Stetson
3095  Bray'ana Miles            =  -3.96      495  |   -2.52 3127 |   -1.44 2825 |  -23.54 2951 |  Coppin St.
3096  Blessing Teamer           =  -3.99      162  |   -2.42 3107 |   -1.57 2879 |  -33.21 3133 |  Little Rock
3097  Mia Smith                 =  -4.02      175  |   -1.88 2950 |   -2.14 3051 |  -28.07 3076 |  Lipscomb
3098  Chrishunti Walker         =  -4.02      116  |   -2.51 3126 |   -1.51 2858 |  -47.44 3203 |  Alcorn
3099  Taryn Thompson            =  -4.02      210  |   -2.67 3147 |   -1.35 2784 |  -27.06 3059 |  Gardner-Webb
3100  Lauren Nelson             =  -4.04      190  |   -1.87 2945 |   -2.17 3067 |  -39.65 3186 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Ixana Winters             =  -4.05      357  |   -2.16 3045 |   -1.89 2994 |  -25.08 3003 |  Mississippi Val.
3102  Marina Artero             =  -4.05      436  |   -2.70 3150 |   -1.35 2783 |  -23.67 2959 |  Evansville
3103  Tacko Sy                  =  -4.05      144  |   -1.87 2944 |   -2.19 3072 |  -40.57 3188 |  Bellarmine
3104  Dejah Morris              =  -4.05      219  |   -1.91 2959 |   -2.15 3056 |  -37.49 3170 |  Texas Southern
3105  Leigha Acoff              =  -4.05      211  |   -1.65 2829 |   -2.41 3119 |  -33.24 3134 |  Bellarmine
3106  Terren Coffil             =  -4.06      359  |   -1.26 2636 |   -2.80 3167 |  -20.42 2846 |  South Alabama
3107  Jazlyn Johnson            =  -4.06      119  |   -1.64 2828 |   -2.42 3121 |  -47.10 3201 |  Alcorn
3108  Jordan Jackson            =  -4.06      384  |   -0.56 2089 |   -3.50 3199 |  -18.02 2744 |  Houston Christian
3109  Jamie Kent                =  -4.07      374  |   -1.63 2814 |   -2.44 3126 |  -23.34 2945 |  Merrimack
3110  Madison Holden            =  -4.07      351  |   -0.77 2260 |   -3.31 3195 |  -26.00 3025 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Samari Taylor             =  -4.10      371  |   -1.84 2935 |   -2.25 3095 |  -27.03 3058 |  Coppin St.
3112  Mazzy O'Brien             =  -4.11      213  |   -2.81 3159 |   -1.30 2765 |  -29.11 3091 |  Chicago St.
3113  Tajenae Gooden            =  -4.13      350  |   -0.48 2013 |   -3.65 3202 |  -31.17 3114 |  LSU New Orleans
3114  Violeta Rojas             =  -4.14      279  |   -2.31 3079 |   -1.84 2976 |  -27.13 3062 |  Niagara
3115  Micah Cooper              =  -4.16      240  |   -1.09 2519 |   -3.06 3185 |  -32.72 3131 |  Southeastern La.
3116  Leekaya Burke Perryman    =  -4.16      137  |   -1.62 2809 |   -2.53 3136 |  -35.36 3154 |  Omaha
3117  Addison Melton            =  -4.16      364  |   -1.35 2685 |   -2.81 3169 |  -20.70 2857 |  Tennessee St.
3118  Rosie Akot                =  -4.16      164  |   -3.23 3185 |   -0.93 2525 |  -31.67 3122 |  Long Beach St.
3119  LaNicia Parker            =  -4.18      326  |   -1.80 2919 |   -2.38 3117 |  -20.98 2864 |  UNC Asheville
3120  Annarose Tyre             =  -4.18      400  |   -1.02 2456 |   -3.17 3189 |  -15.16 2614 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Alana Powell              =  -4.21      399  |   -2.66 3144 |   -1.54 2872 |  -23.79 2963 |  Mount St. Mary's
3122  Keona McGee               =  -4.21      383  |   -1.56 2780 |   -2.65 3152 |  -25.45 3013 |  Chicago St.
3123  Mariam Alowonle           =  -4.23      159  |   -2.07 3018 |   -2.16 3064 |  -43.39 3196 |  Grambling
3124  Becca Milon               =  -4.26      288  |   -2.06 3014 |   -2.20 3078 |  -23.40 2947 |  Northwestern St.
3125  Sylia Vigka               =  -4.27      105  |   -2.11 3028 |   -2.16 3061 |  -50.20 3204 |  Wagner
3126  Gabrielle Edo             =  -4.28      241  |   -2.81 3158 |   -1.47 2844 |  -33.98 3145 |  LSU New Orleans
3127  Layla Mapp                =  -4.28      124  |   -1.72 2881 |   -2.57 3142 |  -46.12 3200 |  Wagner
3128  Coumba Keita              =  -4.29      224  |   -3.69 3202 |   -0.60 2205 |  -31.64 3120 |  Bellarmine
3129  Shiriah Harris            =  -4.33      227  |   -2.75 3153 |   -1.58 2889 |  -26.41 3039 |  Gardner-Webb
3130  Nseije Ortiz              =  -4.37      276  |   -3.08 3178 |   -1.28 2753 |  -20.89 2861 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Johari Hall               =  -4.37      156  |   -1.58 2787 |   -2.80 3168 |  -31.53 3118 |  Lafayette
3132  Zara Sestan               =  -4.39      403  |   -3.57 3198 |   -0.81 2404 |  -26.38 3038 |  Charleston So.
3133  Sille-Liis Mölder         =  -4.40      253  |   -2.26 3068 |   -2.14 3054 |  -23.74 2960 |  A&M-Corpus Christi
3134  CHASE.THOMAS              =  -4.41      534  |   -2.31 3080 |   -2.09 3043 |  -12.59 2484 |  South Carolina St.
3135  Jada Landers              =  -4.41      209  |   -2.87 3161 |   -1.55 2873 |  -38.66 3180 |  Texas Southern
3136  Avani Tella               =  -4.42      246  |   -3.55 3196 |   -0.87 2470 |  -12.50 2479 |  Mercer
3137  Dacarra Ward              =  -4.45      277  |   -2.11 3030 |   -2.34 3113 |  -25.30 3008 |  Southeast Mo. St.
3138  Jah'Nae Stevens           =  -4.45      145  |   -1.82 2926 |   -2.63 3150 |  -32.54 3129 |  Central Conn. St.
3139  Rhian Comery              =  -4.46      401  |   -0.27 1819 |   -4.19 3207 |  -27.12 3061 |  LSU New Orleans
3140  Abigail Shoff             =  -4.48      331  |   -2.26 3069 |   -2.22 3086 |  -20.45 2848 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Olivia Borsutzki          =  -4.50      294  |   -2.75 3156 |   -1.75 2943 |  -28.12 3078 |  Merrimack
3142  Jordan Brooks             =  -4.51      225  |   -2.49 3122 |   -2.02 3027 |  -26.91 3055 |  Gardner-Webb
3143  Dzenifera Rieksta         =  -4.53      244  |   -2.11 3027 |   -2.42 3122 |  -31.75 3123 |  Northern Ky.
3144  Courtney Swider           =  -4.57      179  |   -2.12 3035 |   -2.45 3127 |  -25.51 3014 |  Wofford
3145  Agatha Agba               =  -4.58      190  |   -2.42 3105 |   -2.17 3065 |  -39.67 3187 |  Wagner
3146  Valentina Vrcan           =  -4.59      323  |   -2.02 3006 |   -2.57 3141 |  -20.82 2860 |  Central Conn. St.
3147  Taylor Crawford           =  -4.59      138  |   -1.72 2884 |   -2.87 3171 |  -37.10 3168 |  Mississippi Val.
3148  Amanda Baumgarte          =  -4.61      326  |   -2.66 3142 |   -1.95 3013 |  -14.43 2574 |  Manhattan
3149  Talia Zurinskas           =  -4.65      118  |   -1.86 2942 |   -2.79 3166 |  -36.63 3164 |  Lafayette
3150  Alaina Nettles            =  -4.65      133  |   -1.77 2905 |   -2.88 3172 |  -43.24 3194 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Eboni Clay                =  -4.66      444  |   -3.66 3199 |   -1.00 2568 |  -27.35 3065 |  N.C. Central
3152  Valentina Saric           =  -4.67      340  |   -3.47 3194 |   -1.20 2708 |  -26.07 3027 |  Mount St. Mary's
3153  Sophie Locatelli          =  -4.67      415  |   -2.96 3169 |   -1.71 2928 |  -20.17 2839 |  Stetson
3154  Asha Walker               =  -4.67      171  |   -2.55 3129 |   -2.13 3049 |  -31.87 3126 |  A&M-Corpus Christi
3155  Genesis Schneeberg        =  -4.67      303  |   -2.30 3078 |   -2.37 3116 |  -23.60 2955 |  Campbell
3156  Zainab Olalekan           =  -4.68      192  |   -1.77 2904 |   -2.91 3174 |  -19.24 2801 |  UTEP
3157  Alisha Nunley             =  -4.68      226  |   -3.32 3190 |   -1.36 2791 |  -43.30 3195 |  Southern U.
3158  Niah Rhodes               =  -4.69      317  |   -0.74 2234 |   -3.95 3204 |  -23.12 2939 |  Florida A&M
3159  Chloe Crawford            =  -4.69      206  |   -2.13 3036 |   -2.56 3140 |  -36.26 3158 |  N.C. Central
3160  Jayden Scott              =  -4.71      398  |   -1.44 2727 |   -3.27 3194 |  -22.59 2928 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Mahogany Cottingham       =  -4.74      280  |   -3.85 3204 |   -0.89 2490 |  -32.61 3130 |  Delaware St.
3162  Delaney Cooper            =  -4.76      205  |   -2.57 3130 |   -2.19 3074 |  -33.31 3135 |  Coppin St.
3163  Kayce Hyman               =  -4.77      293  |   -2.75 3155 |   -2.01 3026 |  -29.75 3099 |  Bellarmine
3164  Diamond Fields            =  -4.77      188  |   -2.66 3143 |   -2.11 3046 |  -15.27 2621 |  St. Bonaventure
3165  Telynn Lee-Rose           =  -4.79      360  |   -2.94 3168 |   -1.84 2979 |  -28.12 3079 |  Mississippi Val.
3166  Kaylie Carr               =  -4.81      261  |   -2.49 3121 |   -2.32 3111 |  -35.93 3157 |  Prairie View
3167  Jayla Cornelius           =  -4.83      322  |   -2.21 3054 |   -2.62 3149 |  -37.40 3169 |  Texas Southern
3168  Rylee Sagester            =  -4.87      336  |   -1.55 2777 |   -3.32 3196 |  -24.51 2985 |  Wright St.
3169  Janai Jordan              =  -4.90      313  |   -2.83 3160 |   -2.07 3041 |  -18.82 2783 |  West Florida
3170  Emerson Thompson          =  -4.92      295  |   -2.65 3141 |   -2.27 3100 |  -23.88 2969 |  Campbell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Destinie Gordon           =  -4.92      407  |   -2.51 3125 |   -2.41 3120 |  -27.22 3063 |  LSU New Orleans
3172  Jailenn Green             =  -4.93      231  |   -2.27 3074 |   -2.65 3157 |  -33.71 3142 |  Central Mich.
3173  Saray White               =  -5.02      171  |   -2.24 3062 |   -2.78 3165 |  -25.00 3002 |  CSUN
3174  Jacque Giron              =  -5.03      213  |   -3.25 3187 |   -1.78 2954 |  -40.68 3189 |  Prairie View
3175  Joi Williams              =  -5.08      339  |   -3.35 3192 |   -1.73 2939 |  -26.14 3029 |  Merrimack
3176  Ja'la Douglas             =  -5.10      317  |   -2.46 3116 |   -2.64 3151 |  -31.02 3111 |  Mississippi Val.
3177  Gabby Sweeney             =  -5.10      204  |   -3.07 3177 |   -2.03 3032 |  -17.01 2704 |  Rider
3178  Sierra Patricio           =  -5.10      286  |   -2.94 3167 |   -2.17 3066 |  -26.77 3051 |  Saint Peter's
3179  Jada Johnson              =  -5.11      121  |   -1.54 2771 |   -3.57 3200 |  -51.14 3206 |  Wagner
3180  Iva Cholakoska            =  -5.12      239  |   -2.46 3117 |   -2.66 3158 |  -34.17 3148 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Skye Pepp                 =  -5.15      383  |   -3.15 3184 |   -2.00 3022 |  -30.00 3102 |  Delaware St.
3182  Sophia Edwin              =  -5.22      462  |   -3.02 3173 |   -2.20 3075 |  -26.47 3044 |  LSU New Orleans
3183  Bryana Block              =  -5.33      412  |   -3.67 3200 |   -1.66 2914 |  -28.46 3082 |  Mississippi Val.
3184  Mihjae Hayes              =  -5.39      435  |   -2.04 3010 |   -3.35 3197 |  -30.27 3106 |  Morgan St.
3185  Sydnei Marshall           =  -5.40      383  |   -1.81 2921 |   -3.59 3201 |  -29.50 3097 |  Mississippi Val.
3186  Sofia Ekh                 =  -5.43      387  |   -3.12 3182 |   -2.31 3107 |  -28.07 3077 |  Charleston So.
3187  Grace Strickland          =  -5.52      286  |   -2.99 3171 |   -2.52 3132 |  -39.64 3185 |  Texas Southern
3188  Eva Andrews               =  -5.53      328  |   -2.32 3081 |   -3.21 3191 |  -28.60 3086 |  Mount St. Mary's
3189  Alyssa Febres             =  -5.56      277  |   -2.48 3119 |   -3.08 3186 |  -26.90 3054 |  Presbyterian
3190  Victoria Morris           =  -5.57      544  |   -2.92 3165 |   -2.65 3156 |  -26.46 3041 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Alivia Landy              =  -5.58      279  |   -4.58 3205 |   -1.00 2572 |  -37.77 3175 |  Wagner
3192  Jalyn Moore               =  -5.60      366  |   -2.69 3148 |   -2.91 3176 |  -26.14 3031 |  Niagara
3193  Lauren Cummings           =  -5.68      241  |   -2.43 3108 |   -3.25 3193 |  -36.63 3165 |  Charleston So.
3194  Kenya Ramsey              =  -5.76      150  |   -3.11 3180 |   -2.65 3154 |  -51.87 3207 |  Morgan St.
3195  Jada Morgan               =  -5.78      178  |   -2.87 3162 |   -2.91 3175 |  -45.77 3199 |  Alcorn
3196  Chardae Rumph             =  -5.93      250  |   -2.93 3166 |   -3.01 3181 |  -38.12 3176 |  Morgan St.
3197  Skylah Kemp               =  -6.09      281  |   -2.10 3025 |   -3.99 3205 |  -36.37 3160 |  Delaware St.
3198  Mia Carter                =  -6.09      266  |   -3.09 3179 |   -3.01 3180 |  -32.24 3127 |  Chicago St.
3199  Sami Mancini              =  -6.12      242  |   -1.99 2990 |   -4.13 3206 |  -33.74 3143 |  Utah St.
3200  Jisca Bila                =  -6.18      222  |   -2.72 3151 |   -3.45 3198 |  -38.60 3179 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Joyce Mulumba             =  -6.23      254  |   -3.06 3176 |   -3.17 3188 |  -38.12 3177 |  Mississippi Val.
3202  Jillian Dingler           =  -6.26      442  |   -3.71 3203 |   -2.55 3138 |  -21.77 2891 |  Central Conn. St.
3203  Kaiden Kreinhagen         =  -6.27      473  |   -3.05 3174 |   -3.22 3192 |  -25.56 3018 |  Evansville
3204  Shrouq Amer               =  -6.38      373  |   -3.46 3193 |   -2.92 3177 |  -33.86 3144 |  N.C. Central
3205  Janna Dauer               =  -6.42      166  |   -3.69 3201 |   -2.73 3160 |  -50.79 3205 |  Wagner
3206  Lana Beslic               =  -7.26      292  |   -4.61 3206 |   -2.65 3153 |  -41.46 3191 |  Wagner
3207  Marisa Gant               =  -7.31      322  |   -4.70 3207 |   -2.61 3148 |  -33.59 3141 |  Chicago St.
```
