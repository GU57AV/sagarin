# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-09. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 09 Wednesday, 1693 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 81+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.8 points
per 40 minutes; pace = 71.6 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.82      374  |   +5.80    1 |   +4.02    2 |  +53.19    4 |  LSU
   2  JuJu Watkins              =  +9.37      317  |   +4.82   15 |   +4.55    1 |  +37.89   42 |  Southern California
   3  Jada Williams             =  +8.41      372  |   +4.88   13 |   +3.53   10 |  +50.52    6 |  LSU
   4  Olivia Olson              =  +8.26      306  |   +4.91   12 |   +3.36   16 |  +45.52   12 |  Michigan
   5  Ajsa Sivka                =  +8.17      293  |   +4.68   16 |   +3.49   12 |  +43.11   22 |  Kentucky
   6  Syla Swords               =  +8.14      313  |   +5.04   10 |   +3.10   24 |  +44.60   13 |  Michigan
   7  Dallas Loughridge         =  +8.01      304  |   +5.46    3 |   +2.56   69 |  +44.18   15 |  Michigan
   8  Zamareya Jones            =  +7.96      359  |   +4.88   14 |   +3.08   26 |  +35.77   58 |  Louisville
   9  Aubrey Galvan             =  +7.82      384  |   +5.31    6 |   +2.51   72 |  +34.18   76 |  Vanderbilt
  10  Bryanna Preston           =  +7.82      266  |   +5.36    4 |   +2.46   81 |  +39.09   37 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Grace Knox                =  +7.79      286  |   +4.00   37 |   +3.78    5 |  +56.12    1 |  LSU
  12  Tessa Johnson             =  +7.49      338  |   +4.56   17 |   +2.92   37 |  +28.78  152 |  South Carolina
  13  Breya Cunningham          =  +7.48      229  |   +5.53    2 |   +1.96  201 |  +43.83   17 |  Texas
  14  ZaKiyah Johnson           =  +7.12      296  |   +3.92   41 |   +3.19   21 |  +54.19    3 |  LSU
  15  Jadyn Wooten              =  +7.08      347  |   +4.35   26 |   +2.73   59 |  +35.83   57 |  TCU
  16  Te'Yala Delfosse          =  +7.08      292  |   +4.94   11 |   +2.14  139 |  +43.67   20 |  Michigan
  17  Jayda Clark               =  +7.01      282  |   +4.21   30 |   +2.81   50 |  +35.90   56 |  Texas
  18  Jenica Lewis              =  +6.95      301  |   +5.33    5 |   +1.62  320 |  +31.08  112 |  Notre Dame
  19  Hannah Hidalgo            =  +6.94      378  |   +4.55   18 |   +2.39   95 |  +28.87  147 |  Notre Dame
  20  Berry Wallace             =  +6.93      238  |   +5.29    7 |   +1.65  315 |  +42.85   25 |  Illinois


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Saniyah Hall              =  +6.90      285  |   +4.01   35 |   +2.89   42 |  +35.71   59 |  Southern California
  22  Tianna Thompson           =  +6.80      306  |   +4.46   22 |   +2.34  104 |  +39.45   35 |  Baylor
  23  Jaloni Cambridge          =  +6.74      326  |   +4.41   25 |   +2.34  105 |  +26.46  204 |  Ohio St.
  24  Jazzy Davidson            =  +6.71      310  |   +5.21    9 |   +1.51  362 |  +34.05   79 |  Southern California
  25  Joyce Edwards             =  +6.67      284  |   +3.95   39 |   +2.72   61 |  +30.05  129 |  South Carolina
  26  Tajianna Roberts          =  +6.65      359  |   +4.50   21 |   +2.15  136 |  +31.56  107 |  Louisville
  27  Laila Reynolds            =  +6.64      262  |   +3.07   98 |   +3.57    8 |  +49.81    8 |  LSU
  28  Monique Bobongie          =  +6.62      282  |   +3.29   80 |   +3.33   18 |  +36.25   55 |  Michigan St.
  29  Sarah Strong              =  +6.56      358  |   +3.54   62 |   +3.02   30 |  +15.45  504 |  UConn
  30  Clara Strack              =  +6.55      256  |   +3.31   75 |   +3.24   19 |  +43.17   21 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Yuting Deng               =  +6.54      292  |   +5.27    8 |   +1.28  467 |  +30.07  128 |  Oklahoma St.
  32  Gal Raviv                 =  +6.49      358  |   +3.72   53 |   +2.77   51 |  +29.53  138 |  Miami (FL)
  33  Imari Berry               =  +6.42      315  |   +4.50   20 |   +1.92  212 |  +35.02   69 |  Louisville
  34  Sienna Betts              =  +6.30      243  |   +2.54  169 |   +3.76    6 |  +30.43  119 |  UCLA
  35  Kendall Dudley            =  +6.28      258  |   +3.88   46 |   +2.40   92 |  +43.83   16 |  Michigan
  36  Gabby Minus               =  +6.25      249  |   +3.36   71 |   +2.89   41 |  +38.18   40 |  Tennessee
  37  Donovyn Hunter            =  +6.23      278  |   +3.22   88 |   +3.02   31 |  +27.97  166 |  UCLA
  38  Amiah Hargrove            =  +6.21      215  |   +2.36  204 |   +3.85    3 |  +41.13   31 |  Nebraska
  39  Agot Makeer               =  +6.19      280  |   +4.51   19 |   +1.68  304 |  +25.70  217 |  South Carolina
  40  Kaylene Smikle            =  +6.16      309  |   +3.74   52 |   +2.42   90 |  +32.58   98 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Avery Howell              =  +6.15      272  |   +4.34   27 |   +1.81  248 |  +30.02  133 |  Washington
  42  Sahara Williams           =  +6.12      349  |   +3.28   82 |   +2.85   46 |  +28.80  151 |  Oklahoma
  43  Kate Koval                =  +6.05      309  |   +4.01   36 |   +2.04  178 |  +36.61   53 |  Baylor
  44  Madison Booker            =  +6.05      289  |   +3.80   49 |   +2.24  118 |  +33.23   91 |  Texas
  45  Chloe Kitts               =  +6.05      239  |   +3.23   86 |   +2.81   49 |  +28.57  157 |  South Carolina
  46  Trinity Turner            =  +6.04      354  |   +3.91   42 |   +2.13  142 |  +34.57   73 |  Baylor
  47  Mikayla Blakes            =  +6.04      402  |   +3.65   55 |   +2.39   96 |  +30.31  125 |  Vanderbilt
  48  KK Arnold                 =  +6.00      306  |   +3.28   81 |   +2.72   60 |  +17.19  449 |  UConn
  49  Kennedy Smith             =  +5.95      298  |   +3.93   40 |   +2.03  180 |  +31.96  102 |  Southern California
  50  Ashlynn Shade             =  +5.88      322  |   +4.23   28 |   +1.65  312 |  +16.03  484 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  LeeLee Bell               =  +5.78      304  |   +2.44  187 |   +3.34   17 |  +29.70  134 |  Oklahoma
  52  Samyha Suffren            =  +5.77      285  |   +3.81   48 |   +1.96  198 |  +29.22  144 |  Virginia Tech
  53  Addy Nyemchek             =  +5.77      327  |   +4.10   33 |   +1.67  307 |  +26.67  195 |  Indiana
  54  MiLaysia Fulwiley         =  +5.76      248  |   +2.34  212 |   +3.43   13 |  +49.91    7 |  LSU
  55  Jovana Popovic            =  +5.68      355  |   +2.94  109 |   +2.75   55 |  +13.65  577 |  UConn
  56  Grace Grocholski          =  +5.68      333  |   +3.26   84 |   +2.42   89 |  +24.75  241 |  Minnesota
  57  Diana Collins             =  +5.64      255  |   +2.58  159 |   +3.07   27 |  +39.58   34 |  Kentucky
  58  Gretchen Dolan            =  +5.62      196  |   +3.90   43 |   +1.72  293 |  +42.45   26 |  Illinois
  59  Emely Rodriguez           =  +5.62      269  |   +1.83  353 |   +3.79    4 |  +21.24  335 |  Syracuse
  60  Mackenly Randolph         =  +5.60      229  |   +4.43   23 |   +1.17  528 |  +33.85   84 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Jerzy Robinson            =  +5.58      221  |   +3.56   60 |   +2.03  181 |  +30.75  114 |  South Carolina
  62  Jade Tillman              =  +5.56      194  |   +3.50   64 |   +2.06  170 |  +33.57   87 |  Ole Miss
  63  Asia Boone                =  +5.55      278  |   +3.31   76 |   +2.24  122 |  +38.13   41 |  Kentucky
  64  Britt Prince              =  +5.54      280  |   +3.31   78 |   +2.23  123 |  +34.50   74 |  Nebraska
  65  Chazadi Wright            =  +5.53      368  |   +3.29   79 |   +2.24  119 |  +22.18  307 |  Iowa
  66  Kennedy Blair             =  +5.53      310  |   +3.22   89 |   +2.31  109 |  +32.12  101 |  Michigan St.
  67  Kylee Kitts               =  +5.51      263  |   +2.66  142 |   +2.85   44 |  +27.82  168 |  Ohio St.
  68  Destiny Jackson           =  +5.48      128  |   +3.38   69 |   +2.09  158 |  +54.71    2 |  Illinois
  69  Tara Daye                 =  +5.47      374  |   +3.77   51 |   +1.69  298 |  +24.21  256 |  Rutgers
  70  Milou van Vliet           =  +5.45      156  |   +2.86  117 |   +2.59   67 |  +29.26  143 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Taylor Stremlow           =  +5.44      235  |   +3.58   58 |   +1.87  229 |  +27.43  179 |  Iowa
  72  Jordyn Jackson            =  +5.44      179  |   +3.13   97 |   +2.31  108 |  +35.16   66 |  Maryland
  73  Favour Nwaedozi           =  +5.42      262  |   +3.35   72 |   +2.06  169 |  +28.57  156 |  Mississippi St.
  74  Jessica Dimaro            =  +5.37      260  |   +2.41  191 |   +2.96   32 |  +30.50  117 |  Virginia Tech
  75  Talaysia Cooper           =  +5.32      251  |   +1.63  436 |   +3.69    7 |  +27.59  175 |  Ole Miss
  76  Liv McGill                =  +5.29      265  |   +3.19   92 |   +2.10  154 |  +30.33  123 |  Oklahoma St.
  77  Sayvia Sellers            =  +5.29      258  |   +4.10   34 |   +1.19  512 |  +28.81  150 |  Washington
  78  Riley Nelson              =  +5.28      211  |   +1.90  327 |   +3.38   14 |  +24.21  257 |  Duke
  79  Taliyah Henderson         =  +5.27      263  |   +2.21  241 |   +3.06   28 |  +27.06  187 |  Clemson
  80  Kathy-Emma Otto           =  +5.27      200  |   +2.33  213 |   +2.93   36 |  +36.92   49 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Naomi White               =  +5.26      279  |   +3.41   66 |   +1.85  237 |  +29.37  142 |  Tennessee
  82  Savannah Swords           =  +5.25      257  |   +3.31   77 |   +1.94  208 |  +36.29   54 |  Kentucky
  83  Aaliyah Crump             =  +5.24      227  |   +2.39  197 |   +2.85   45 |  +23.24  279 |  Duke
  84  Madison St. Rose          =  +5.23      325  |   +4.42   24 |   +0.81  768 |  +27.87  167 |  Notre Dame
  85  Addi Mack                 =  +5.20      291  |   +2.75  136 |   +2.46   82 |  +25.47  227 |  Maryland
  86  Leila Wells               =  +5.12      316  |   +2.38  203 |   +2.74   56 |  +26.70  194 |  Virginia Tech
  87  Tilda Trygger             =  +5.11      216  |   +3.47   65 |   +1.64  317 |  +30.66  116 |  Washington
  88  Gisella Maul              =  +5.08      283  |   +2.81  128 |   +2.27  114 |  +26.41  206 |  California
  89  Jacy Abii                 =  +5.08      309  |   +2.84  123 |   +2.24  120 |  +28.01  165 |  Notre Dame
  90  Alayna West               =  +5.07      300  |   +3.00  102 |   +2.07  165 |  +32.60   97 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Amarachi Kimpson          =  +5.07      328  |   +2.54  171 |   +2.53   71 |  +28.32  160 |  Miami (FL)
  92  Theryn Hallock            =  +5.06      276  |   +2.56  164 |   +2.50   75 |  +31.84  103 |  Michigan St.
  93  Kate Sears                =  +5.05      271  |   +2.81  127 |   +2.24  121 |  +28.06  164 |  Virginia Tech
  94  Sara Sambolic             =  +5.05      138  |   +2.58  158 |   +2.47   78 |  +44.58   14 |  Michigan St.
  95  Clara Bielefeld           =  +5.04      221  |   +2.22  239 |   +2.82   48 |  +37.80   44 |  TCU
  96  Courtney Ogden            =  +5.04      194  |   +1.92  319 |   +3.12   22 |  +43.77   19 |  Michigan
  97  McKenna Woliczko          =  +5.04      286  |   +4.14   32 |   +0.91  684 |  +25.07  234 |  Iowa
  98  Elif Istanbulluoglu       =  +5.04      238  |   +2.13  266 |   +2.91   39 |  +34.61   72 |  Louisville
  99  Kate Harpring             =  +5.02      348  |   +2.53  172 |   +2.49   76 |  +14.47  538 |  North Carolina
 100  Uche Izoje                =  +5.00      321  |   +2.38  202 |   +2.62   66 |  +19.24  389 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Oluchi Okananwa           =  +5.00      255  |   +3.39   68 |   +1.61  324 |  +25.26  231 |  Maryland
 102  Shaila Nde                =  +4.99      382  |   +2.62  150 |   +2.37   99 |  +19.88  368 |  Kansas St.
 103  Clara Silva               =  +4.96      289  |   +3.00  103 |   +1.95  203 |  +32.76   94 |  TCU
 104  Rashunda Jones            =  +4.95      308  |   +2.86  119 |   +2.09  159 |  +28.41  158 |  Arizona St.
 105  Amari Whiting             =  +4.93      280  |   +1.73  389 |   +3.20   20 |  +24.22  254 |  Iowa
 106  Lanie Grant               =  +4.92      293  |   +4.18   31 |   +0.74  821 |  +31.63  106 |  TCU
 107  Libby Fandel              =  +4.86      329  |   +3.21   90 |   +1.65  310 |  +14.45  542 |  Kansas
 108  Daniela Abies             =  +4.83      272  |   +2.78  131 |   +2.05  174 |  +19.96  366 |  St. John's (NY)
 109  Jessie-May Hall           =  +4.78      276  |   +4.23   29 |   +0.55  999 |  +31.68  105 |  TCU
 110  Ahnay Adams               =  +4.77      319  |   +2.48  184 |   +2.28  113 |  +27.55  177 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Ava Heiden                =  +4.76      276  |   +1.72  396 |   +3.04   29 |  +24.38  253 |  Iowa
 112  Laci Steele               =  +4.72      223  |   +1.35  547 |   +3.37   15 |  +24.74  242 |  Wisconsin
 113  Zahirah Walton            =  +4.71      282  |   +2.34  210 |   +2.36  101 |  +19.48  380 |  West Virginia
 114  Anovia Sheals             =  +4.70      420  |   +2.96  106 |   +1.74  282 |  +10.62  709 |  George Mason
 115  Fadima Tall               =  +4.69      348  |   +3.40   67 |   +1.29  456 |  +11.59  657 |  Princeton
 116  KK Bransford              =  +4.67      243  |   +2.16  252 |   +2.51   73 |  +25.08  233 |  UCLA
 117  Desiree Wooten            =  +4.65      396  |   +2.70  140 |   +1.94  207 |  +14.87  520 |  NC State
 118  Solè Williams             =  +4.64      304  |   +3.14   95 |   +1.50  364 |  +20.10  363 |  Florida St.
 119  Tamar Singer              =  +4.61      360  |   +1.09  673 |   +3.52   11 |  +26.84  190 |  Butler
 120  Jada Eads                 =  +4.56      249  |   +2.08  275 |   +2.47   79 |  +27.59  176 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Toby Fournier             =  +4.55      198  |   +2.39  199 |   +2.16  130 |  +22.40  300 |  Duke
 122  Gia Cooke                 =  +4.53      318  |   +3.13   96 |   +1.40  406 |  +18.47  406 |  West Virginia
 123  Jordan Lee                =  +4.53      313  |   +2.40  194 |   +2.13  146 |  +23.79  263 |  South Carolina
 124  Jess-Mine Zodia           =  +4.49      184  |   +2.41  192 |   +2.08  162 |  +34.14   77 |  Miami (FL)
 125  Aniya Trent               =  +4.47      269  |   +2.31  219 |   +2.16  133 |  +26.83  191 |  Virginia Tech
 126  Timea Gardiner            =  +4.44      223  |   +2.57  161 |   +1.88  224 |  +26.61  199 |  UCLA
 127  Aaliyah Chavez            =  +4.44      283  |   +1.71  401 |   +2.73   57 |  +21.73  318 |  Oklahoma
 128  Brooklyn Meyer            =  +4.43      250  |   +3.98   38 |   +0.45 1102 |   +8.91  809 |  South Dakota St.
 129  Brooklyn Stewart          =  +4.42      247  |   +2.47  185 |   +1.96  202 |  +30.31  124 |  Oklahoma
 130  Lara Somfai               =  +4.40      266  |   +2.59  155 |   +1.81  251 |  +33.82   86 |  TCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Karlee White              =  +4.38      385  |   +3.32   74 |   +1.06  594 |   +8.31  839 |  Harvard
 132  Devin Coppinger           =  +4.37      258  |   +3.64   57 |   +0.74  828 |  +26.20  212 |  Washington
 133  Aaliyah Guyton            =  +4.37      191  |   +3.37   70 |   +1.01  622 |  +38.46   38 |  Illinois
 134  Sienna Harvey             =  +4.37      343  |   +2.13  263 |   +2.23  124 |  +19.62  376 |  Iowa St.
 135  McKinna Brackens          =  +4.37      288  |   +3.20   91 |   +1.16  532 |  +27.78  169 |  Arizona St.
 136  Lena Girardi              =  +4.36      292  |   +3.03  100 |   +1.33  444 |  +21.53  327 |  Utah
 137  Camille Williams          =  +4.35      108  |   +3.24   85 |   +1.11  561 |  +50.87    5 |  TCU
 138  Aaliyah Moore             =  +4.33      209  |   +2.17  250 |   +2.16  132 |  +30.04  130 |  Tennessee
 139  Mykelle Richards          =  +4.30      183  |   +1.35  549 |   +2.95   33 |  +37.06   48 |  Alabama
 140  Blanca Quinonez           =  +4.27      259  |   +1.18  627 |   +3.09   25 |  +13.33  589 |  UConn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Maddi Stewart             =  +4.25      150  |   +1.31  569 |   +2.93   35 |  +41.54   30 |  Nebraska
 142  Brihanna Crittendon       =  +4.24      153  |   +1.13  646 |   +3.11   23 |  +36.80   51 |  Texas
 143  Zakiya Stephenson         =  +4.24      316  |   +1.46  496 |   +2.77   52 |  +14.23  551 |  James Madison
 144  Reese Beaty               =  +4.23      303  |   +2.49  183 |   +1.75  276 |  +23.28  275 |  Mississippi St.
 145  Maddie Webber             =  +4.23      162  |   +2.51  175 |   +1.71  294 |  +40.70   32 |  Illinois
 146  Taissa Queiroz            =  +4.22      228  |   +1.66  421 |   +2.55   70 |  +20.19  361 |  North Carolina
 147  Zya Vann                  =  +4.21      201  |   +2.85  121 |   +1.36  430 |  +33.19   93 |  Texas
 148  Reese Ross                =  +4.19      304  |   +2.26  228 |   +1.93  210 |  +34.05   80 |  Baylor
 149  Allison Weidner           =  +4.19      199  |   +2.07  283 |   +2.13  147 |  +35.38   61 |  Nebraska
 150  Ashlyn Watkins            =  +4.17      213  |   +2.32  217 |   +1.86  235 |  +26.92  189 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Mia Woolfolk              =  +4.16      315  |   +2.09  274 |   +2.07  167 |  +29.39  140 |  Vanderbilt
 152  Alicia Tournebize         =  +4.13      108  |   +1.63  435 |   +2.50   74 |  +42.22   27 |  South Carolina
 153  Chloe Briggs              =  +4.13      319  |   +2.14  259 |   +1.99  187 |  +14.46  540 |  California Baptist
 154  Jada Richard              =  +4.12      278  |   +1.76  377 |   +2.36  102 |  +23.30  274 |  Ole Miss
 155  Brinley Cannon            =  +4.12      298  |   +2.42  189 |   +1.70  295 |  +20.53  355 |  BYU
 156  Sara Okeke                =  +4.11      223  |   +3.88   45 |   +0.23 1316 |  +33.88   82 |  Southern California
 157  Giselle Janowski          =  +4.09      182  |   +1.77  375 |   +2.33  106 |  +24.12  260 |  Wisconsin
 158  Taylor Feldman            =  +4.09      158  |   +2.13  261 |   +1.96  200 |  +25.59  221 |  High Point
 159  Lucia Yenes               =  +4.09      210  |   +2.87  116 |   +1.22  495 |  +19.29  386 |  San Francisco
 160  Kailey Woolston           =  +4.04      324  |   +1.99  298 |   +2.05  173 |  +19.56  378 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Rylie Theuerkauf          =  +4.04      268  |   +2.26  230 |   +1.78  260 |  +29.55  136 |  Tennessee
 162  Shawnee Nordstrom         =  +4.04      254  |   +2.70  141 |   +1.34  441 |  +17.28  443 |  LMU (CA)
 163  Meredith Venner           =  +4.04      171  |   +2.93  110 |   +1.10  564 |  +37.84   43 |  Pittsburgh
 164  Adriana Díaz              =  +4.03      172  |   +3.90   44 |   +0.13 1426 |  +28.83  148 |  Ohio St.
 165  Janeya Grant              =  +4.02      263  |   +1.76  379 |   +2.26  115 |  +19.19  390 |  St. John's (NY)
 166  Edina Strausz             =  +4.02      252  |   +1.92  317 |   +2.10  156 |  +24.54  246 |  Tulane
 167  Naomi Jones               =  +4.02      243  |   +2.56  166 |   +1.46  377 |  +28.98  145 |  Alabama
 168  Madison Greene            =  +4.02      248  |   +1.92  316 |   +2.09  160 |  +31.12  111 |  Vanderbilt
 169  Kennedy Simpson           =  +4.01      169  |   +2.15  254 |   +1.86  233 |  +34.06   78 |  Tulane
 170  Laila Hull                =  +4.00      211  |   +2.04  289 |   +1.97  196 |  +20.18  362 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Elodie Lutbert            =  +4.00      278  |   +2.93  111 |   +1.08  574 |  +24.69  245 |  Houston
 172  Meredith Mayes            =  +3.98      154  |   +2.38  201 |   +1.60  325 |  +24.73  244 |  Abilene Christian
 173  Maya Makalusky            =  +3.98      254  |   +2.54  170 |   +1.44  388 |  +28.35  159 |  Indiana
 174  Lety Vasconcelos          =  +3.97      109  |   +1.71  398 |   +2.26  116 |  +48.58    9 |  Illinois
 175  Tori Oehrlein             =  +3.96      197  |   +3.53   63 |   +0.43 1118 |  +27.69  173 |  Minnesota
 176  Malia Samuels             =  +3.96      332  |   +2.13  265 |   +1.83  240 |  +23.41  270 |  Indiana
 177  Jana Sallman              =  +3.95      194  |   +1.50  474 |   +2.45   84 |  +16.79  460 |  Grand Canyon
 178  Taliah Scott              =  +3.95      356  |   +3.18   93 |   +0.77  795 |  +30.30  126 |  Baylor
 179  Kiyomi McMiller           =  +3.94      283  |   +2.39  200 |   +1.55  340 |  +12.64  618 |  Florida
 180  Ace Austin                =  +3.94      394  |   +2.63  146 |   +1.31  452 |  +25.63  219 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Taryn Barbot              =  +3.93      339  |   +2.72  138 |   +1.21  499 |  +27.17  182 |  Pittsburgh
 182  Chyra Evans               =  +3.93      257  |   +2.30  221 |   +1.63  318 |  +21.79  313 |  Utah
 183  Tjasa Turnsek             =  +3.92      306  |   +1.88  334 |   +2.04  177 |  +20.00  365 |  Iowa St.
 184  Julia Scott               =  +3.91      150  |   +2.04  288 |   +1.86  230 |  +33.20   92 |  Clemson
 185  Nunu Agara                =  +3.90      253  |   +1.70  404 |   +2.20  127 |  +23.25  277 |  Maryland
 186  Marta Llompart            =  +3.89      342  |   +2.51  176 |   +1.38  416 |  +21.72  319 |  Houston
 187  Delaney Thomas            =  +3.87      195  |   +1.78  372 |   +2.10  157 |  +21.55  326 |  Duke
 188  Lola Lampley              =  +3.87      187  |   +1.76  380 |   +2.11  152 |  +43.81   18 |  LSU
 189  Tianna Chambers           =  +3.87      285  |   +2.10  271 |   +1.77  267 |  +29.54  137 |  Alabama
 190  Qadence Samuels           =  +3.86      359  |   +3.01  101 |   +0.85  729 |  +13.48  582 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Rainey Welson             =  +3.83      198  |   +1.37  533 |   +2.47   80 |  +27.69  172 |  Maryland
 192  Nene Ndiaye               =  +3.83      333  |   +2.83  125 |   +1.00  626 |  +23.20  282 |  Oklahoma St.
 193  Me'Arah O'Neal            =  +3.83      242  |   +1.43  509 |   +2.40   91 |  +37.26   46 |  Kentucky
 194  Cearah Parchment          =  +3.81      166  |   +2.57  162 |   +1.24  488 |  +38.32   39 |  Illinois
 195  Mackenzie Nelson          =  +3.79      334  |   +0.23 1307 |   +3.56    9 |  +20.71  347 |  Clemson
 196  Khamil Pierre             =  +3.79      367  |   +2.80  129 |   +0.99  628 |  +13.86  567 |  NC State
 197  Natalie Potts             =  +3.79      205  |   +2.35  208 |   +1.44  387 |  +34.03   81 |  Nebraska
 198  Isimenme Ozzy-Momodu      =  +3.78      196  |   +2.53  173 |   +1.25  477 |  +29.39  141 |  Oklahoma
 199  Ashlyn Koupal             =  +3.78      204  |   +2.56  167 |   +1.23  494 |  +33.33   90 |  Nebraska
 200  Madison Francis           =  +3.77      281  |   +2.75  135 |   +1.03  612 |  +22.88  290 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Taryn Sides               =  +3.77      425  |   +1.01  731 |   +2.76   53 |  +17.13  452 |  Kansas St.
 202  Vernell Atamah            =  +3.77      193  |   +1.99  299 |   +1.78  261 |  +37.69   45 |  Vanderbilt
 203  Audi Crooks               =  +3.77      296  |   +2.58  156 |   +1.18  522 |  +24.48  249 |  Oklahoma St.
 204  Alex-Anne Bessette        =  +3.72      218  |   +2.85  120 |   +0.86  720 |  +22.38  303 |  Iowa St.
 205  Sophia Vital              =  +3.72      302  |   +2.23  236 |   +1.49  370 |  +14.51  537 |  Rhode Island
 206  Natalie Kussow            =  +3.71      319  |   +2.89  114 |   +0.82  759 |  +21.82  312 |  Minnesota
 207  Ryann Bennett             =  +3.71      186  |   +2.98  105 |   +0.73  837 |  +31.23  109 |  Southern California
 208  Autumn Fleary             =  +3.70      210  |   +1.89  331 |   +1.81  250 |  +19.47  381 |  Duke
 209  Melissa Guillet           =  +3.70      221  |   +2.94  108 |   +0.76  800 |  +24.48  250 |  Mississippi St.
 210  Ashley Sofilkanich        =  +3.69      166  |   +1.90  328 |   +1.79  255 |  +43.05   24 |  Michigan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Avary Cain                =  +3.69      308  |   +3.06   99 |   +0.63  921 |  +18.02  422 |  Oregon
 212  Bella Hines               =  +3.69      212  |   +2.08  279 |   +1.61  323 |  +34.29   75 |  TCU
 213  Kymora Johnson            =  +3.68      386  |   +3.56   59 |   +0.12 1443 |  +11.63  656 |  Virginia
 214  Trinity Jones             =  +3.67      227  |   +1.69  410 |   +1.98  189 |  +22.89  289 |  Maryland
 215  Mara Braun                =  +3.66      326  |   +2.56  163 |   +1.10  566 |  +21.34  331 |  Minnesota
 216  Kennedy Fauntleroy        =  +3.63      290  |   +2.78  130 |   +0.85  730 |  +25.29  230 |  Tennessee
 217  Mary Moses Amaniyo        =  +3.63      225  |   +1.18  626 |   +2.45   83 |  +13.84  568 |  UTEP
 218  Kennedy Sanders           =  +3.62      236  |   +1.78  371 |   +1.84  239 |  +18.79  399 |  Colorado
 219  Ari Long                  =  +3.61      368  |   +2.55  168 |   +1.06  591 |  +15.75  495 |  Oregon
 220  Achol Akot                =  +3.61      269  |   +2.01  293 |   +1.60  326 |  +14.72  529 |  North Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Diawna Carter-Hartley     =  +3.59      233  |   +2.60  154 |   +0.99  629 |  +14.40  547 |  Xavier
 222  Ruby Whitehorn            =  +3.57      281  |   +1.78  367 |   +1.79  256 |  +26.64  197 |  Arizona St.
 223  Leah Macy                 =  +3.57      350  |   +1.99  297 |   +1.58  331 |  +23.35  272 |  Notre Dame
 224  Ava Watson                =  +3.56      290  |   +1.45  498 |   +2.11  153 |  +19.70  375 |  Ohio St.
 225  Jordan Speiser            =  +3.56      316  |   +2.19  246 |   +1.37  424 |  +23.45  269 |  Oklahoma
 226  Divine Tumba              =  +3.56      174  |   +2.07  282 |   +1.49  369 |  +23.16  283 |  West Virginia
 227  Kenzie Hare               =  +3.55      357  |   +2.29  223 |   +1.26  475 |  +22.05  309 |  Indiana
 228  Filipa Barros             =  +3.55      309  |   +2.31  220 |   +1.24  487 |  +18.30  414 |  Utah
 229  Trista Fayta              =  +3.54      316  |   +2.33  214 |   +1.21  502 |  +18.37  412 |  Illinois St.
 230  Addison Bjorn             =  +3.53      143  |   +2.86  118 |   +0.67  880 |  +35.68   60 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Emilee Fox                =  +3.52      245  |   +3.69   54 |   -0.17 1754 |   +7.70  878 |  South Dakota St.
 232  Judit Valero              =  +3.52      296  |   +0.86  819 |   +2.66   63 |  +27.07  186 |  Butler
 233  Claire O'Connor           =  +3.52      176  |   +1.94  313 |   +1.58  332 |  +22.73  295 |  Colorado
 234  Kylie Torrence            =  +3.52      242  |   +1.29  573 |   +2.22  126 |  +30.42  121 |  Alabama
 235  Anna Minaeva              =  +3.51      199  |   +2.00  296 |   +1.51  361 |  +42.04   28 |  LSU
 236  Olivia Vukosa             =  +3.50      168  |   +0.76  887 |   +2.73   58 |  +16.77  461 |  UConn
 237  Olivia Hutcherson         =  +3.50      307  |   +1.55  453 |   +1.95  205 |   +9.44  776 |  Princeton
 238  Nevaeh Jackson            =  +3.49      341  |   +1.67  419 |   +1.81  247 |  +25.55  222 |  Butler
 239  Laia Conesa               =  +3.48      261  |   +2.62  149 |   +0.86  725 |  +20.05  364 |  Utah
 240  Hilke Feldrappe           =  +3.46      325  |   +0.71  938 |   +2.76   54 |   +9.24  791 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Ja'Mia Harris             =  +3.45      276  |   +1.15  637 |   +2.30  110 |  +14.64  534 |  Auburn
 242  Erin Woodson              =  +3.44      214  |   +2.58  157 |   +0.86  721 |  +17.55  435 |  Abilene Christian
 243  Jade Weathersby           =  +3.44      204  |   +2.05  286 |   +1.39  413 |  +13.35  588 |  Florida
 244  Claire Johnson            =  +3.44      250  |   +1.89  330 |   +1.55  343 |  +14.71  530 |  Murray St.
 245  Mia Pauldo                =  +3.44      444  |   +2.88  115 |   +0.56  992 |  +18.41  409 |  Rutgers
 246  Anaya Hardy               =  +3.43      280  |   +1.39  521 |   +2.04  176 |  +24.76  240 |  Notre Dame
 247  Carys Baker               =  +3.41      265  |   +1.84  346 |   +1.57  335 |  +30.45  118 |  Louisville
 248  Addison Baxter            =  +3.41      246  |   +0.97  750 |   +2.44   86 |  +19.17  391 |  Miami (OH)
 249  Alana Obianozie           =  +3.41      224  |   +1.65  430 |   +1.76  271 |  +19.71  374 |  Louisiana Tech
 250  Kennedy Klick             =  +3.40      160  |   +2.49  180 |   +0.91  680 |  +28.06  163 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Sofia Ceppellotti         =  +3.39      318  |   +2.08  280 |   +1.32  447 |  +23.38  271 |  Texas St.
 252  Kennedy Cambridge         =  +3.39      314  |   +0.45 1133 |   +2.94   34 |  +19.29  385 |  Ohio St.
 253  Rusne Augustinaite        =  +3.38      236  |   +1.36  538 |   +2.02  182 |  +23.69  265 |  Clemson
 254  Macie Phifer              =  +3.38      222  |   +1.21  609 |   +2.16  131 |  +21.58  325 |  Mississippi St.
 255  Meeyah Green              =  +3.36      151  |   +1.85  341 |   +1.51  360 |  +30.03  131 |  Clemson
 256  Kalysta Martin            =  +3.35      169  |   +1.65  427 |   +1.70  297 |  +14.27  550 |  North Texas
 257  Alexia Weaver             =  +3.34      284  |   +1.79  365 |   +1.56  339 |  +15.84  492 |  Louisiana Tech
 258  Lulu Twidale              =  +3.34      330  |   +2.09  273 |   +1.25  482 |  +20.62  351 |  California
 259  Kennedie Shuler           =  +3.33      294  |   +2.40  196 |   +0.94  658 |   +7.91  865 |  Oregon St.
 260  Tzoana Tampakou           =  +3.33      218  |   +1.33  564 |   +2.01  185 |  +21.72  320 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Tatum Greene              =  +3.33      256  |   +1.45  500 |   +1.88  225 |  +20.62  352 |  Florida St.
 262  Bri McDaniel              =  +3.33      218  |   +1.96  308 |   +1.37  425 |  +18.37  411 |  Maryland
 263  Kennadi Williams          =  +3.32      198  |   +0.84  829 |   +2.48   77 |  +32.22  100 |  Nebraska
 264  Danyella Mporokoso        =  +3.31      281  |   +3.54   61 |   -0.23 1818 |  +18.92  398 |  Illinois St.
 265  Gina Garcia               =  +3.31      375  |   +2.34  209 |   +0.96  643 |  +17.12  453 |  Kansas St.
 266  Ehis Etute                =  +3.31      349  |   +3.64   56 |   -0.33 1938 |  +15.99  487 |  Oregon
 267  Jessica Peterson          =  +3.30      281  |   +0.88  809 |   +2.43   88 |  +14.23  552 |  Auburn
 268  Ambrosia Cole             =  +3.30      328  |   +0.94  767 |   +2.37  100 |  +15.98  488 |  Texas Tech
 269  Keanna Salave'a           =  +3.30      194  |   +1.16  633 |   +2.14  141 |  +20.57  354 |  Idaho
 270  Lainie Douglas            =  +3.29      245  |   +1.70  402 |   +1.59  328 |  +12.14  636 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Fatou Diakite             =  +3.28      273  |   +2.61  151 |   +0.66  886 |  +15.01  515 |  South Fla.
 272  Ruby Perkins              =  +3.27      316  |   +1.09  670 |   +2.18  128 |  +21.04  341 |  California
 273  Nuria Jurjo               =  +3.27      214  |   +1.36  542 |   +1.91  214 |  +21.96  310 |  Miami (OH)
 274  Jacy Weisbrod             =  +3.25      104  |   +1.10  664 |   +2.16  134 |  +36.91   50 |  Butler
 275  Brooke Quarles-Daniels    =  +3.25       86  |   +1.38  525 |   +1.88  227 |  +40.43   33 |  South Carolina
 276  Saniya Jackson            =  +3.25      296  |   +1.37  529 |   +1.88  226 |  +25.53  225 |  Butler
 277  Ella Uriarte              =  +3.23      249  |   +1.69  411 |   +1.55  342 |  +17.52  438 |  Idaho
 278  Madison Morson            =  +3.22      210  |   +1.26  593 |   +1.96  197 |  +26.60  200 |  Arizona St.
 279  Elsa Lemmilä              =  +3.21      253  |   +0.38 1182 |   +2.83   47 |  +20.45  356 |  Ohio St.
 280  Gianna Corbitt            =  +3.21      234  |   +1.49  480 |   +1.72  292 |  +26.58  202 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Amori Jarrett             =  +3.21      189  |   +1.47  492 |   +1.74  283 |  +17.74  429 |  Rhode Island
 282  Keziah Lofton             =  +3.21       99  |   +1.08  685 |   +2.13  144 |  +46.56   11 |  Oklahoma
 283  Nya Smith                 =  +3.20      335  |   +1.75  384 |   +1.45  378 |  +16.16  477 |  Georgia
 284  Skye Belker               =  +3.20      341  |   +1.15  638 |   +2.05  171 |   +9.53  767 |  Princeton
 285  Katie Collins             =  +3.19      311  |   +2.63  144 |   +0.55  998 |  +10.29  723 |  Penn
 286  Mecailin Marshall         =  +3.18      219  |   +1.40  519 |   +1.79  258 |  +18.10  419 |  Colorado
 287  Ayanna-Sarai Darrington   =  +3.17      165  |   +1.91  323 |   +1.26  476 |  +30.21  127 |  Arizona St.
 288  Meghan Andersen           =  +3.16      289  |   +1.66  422 |   +1.50  365 |  +10.52  716 |  Fairfield
 289  EJ Bender                 =  +3.16      158  |   +2.75  133 |   +0.41 1137 |  +10.71  704 |  Villanova
 290  Hope Hassmann             =  +3.16      246  |   +2.20  244 |   +0.96  648 |  +17.41  441 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Macie Arzner              =  +3.15      174  |   +1.68  417 |   +1.47  374 |  +30.68  115 |  Pittsburgh
 292  Rachel Thatcher           =  +3.14      315  |   +2.19  247 |   +0.96  650 |  +10.53  715 |  Penn
 293  Olivia Jones              =  +3.13      378  |   +2.39  198 |   +0.74  819 |   +6.99  923 |  Harvard
 294  Cali Smallwood            =  +3.12      165  |   +2.63  145 |   +0.49 1061 |  +27.23  181 |  Mississippi St.
 295  Shania James              =  +3.12      326  |   +0.99  743 |   +2.13  143 |  +10.92  691 |  SMU
 296  Fliss Henderson           =  +3.11      295  |   +1.53  462 |   +1.59  329 |   +7.62  885 |  Columbia
 297  Logan Nissley             =  +3.10      144  |   +2.23  237 |   +0.87  712 |  +31.74  104 |  Nebraska
 298  Ellie Muller              =  +3.10      190  |   +2.83  126 |   +0.28 1262 |  +21.94  311 |  Missouri
 299  Hannah Chicken            =  +3.10      273  |   +1.20  615 |   +1.89  219 |  +18.46  407 |  Illinois St.
 300  Saniyah Craig             =  +3.08      293  |   +1.85  343 |   +1.24  491 |  +11.12  679 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Fatmata Janneh            =  +3.08      244  |   +2.17  249 |   +0.91  681 |  +26.29  210 |  Tennessee
 302  Pania Davis               =  +3.07      117  |   +2.27  226 |   +0.81  771 |  +36.65   52 |  Southern California
 303  Shannon Dowell            =  +3.07      281  |   +1.87  337 |   +1.20  505 |  +20.38  358 |  California
 304  Erica Gribble             =  +3.06       92  |   +2.22  240 |   +0.85  734 |  +33.40   88 |  Virginia
 305  Jana El Alfy              =  +3.05      129  |   +1.29  572 |   +1.75  274 |  +21.19  338 |  UConn
 306  Albina Syla               =  +3.02      211  |   +1.73  388 |   +1.29  457 |  +25.61  220 |  California
 307  Taylor Barbot             =  +3.02      297  |   +2.29  222 |   +0.72  841 |  +26.67  196 |  Pittsburgh
 308  Mya Babbitt               =  +3.01      259  |   +2.26  229 |   +0.75  810 |  +19.84  370 |  Iowa St.
 309  Cassie Gallagher          =  +3.00      288  |   +2.25  232 |   +0.75  809 |   +5.45 1024 |  Marshall
 310  Anya McKenzie             =  +2.99      159  |   +1.81  356 |   +1.18  519 |  +19.39  383 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Jasmine Bascoe            =  +2.99      401  |   +2.43  188 |   +0.56  990 |   +2.91 1221 |  Villanova
 312  Milan Brown               =  +2.99      320  |   +0.08 1442 |   +2.91   38 |  +15.11  513 |  Georgia
 313  Clare Coyle               =  +2.98      328  |   +1.23  602 |   +1.75  275 |  +13.15  595 |  Furman
 314  Ariyana Cradle            =  +2.98      197  |   +1.26  592 |   +1.72  290 |  +28.58  154 |  Louisville
 315  Nevaeh Thomas             =  +2.98      319  |   +2.07  281 |   +0.90  688 |  +16.67  464 |  Illinois St.
 316  Arisa Ihara               =  +2.96      298  |   +2.31  218 |   +0.65  904 |  +16.52  467 |  Richmond
 317  Lay Fantroy               =  +2.95      270  |   +1.16  634 |   +1.80  253 |  +23.23  280 |  Texas St.
 318  Shay Bollin               =  +2.94      181  |   +1.98  301 |   +0.96  645 |  +21.17  339 |  Wisconsin
 319  Anete Adler               =  +2.94      106  |   +1.92  321 |   +1.02  615 |  +27.09  185 |  Colorado
 320  Stailee Heard             =  +2.93      340  |   +2.35  207 |   +0.58  972 |  +21.19  337 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Marya Boiko               =  +2.92      108  |   +1.14  643 |   +1.77  263 |  +35.24   64 |  Maryland
 322  Zoe Borter                =  +2.91      246  |   +1.21  610 |   +1.70  296 |  +14.03  557 |  UC Santa Barbara
 323  Aiyana Mitchell           =  +2.91      223  |   +1.50  472 |   +1.40  403 |  +28.17  162 |  Vanderbilt
 324  Martina Borrellas         =  +2.90      229  |   +2.32  216 |   +0.59  966 |  +14.83  522 |  Rhode Island
 325  Zennia Thomas             =  +2.90      243  |   +2.24  233 |   +0.66  889 |  +23.24  278 |  Rutgers
 326  Ky'She Lunan              =  +2.90      298  |   +0.96  756 |   +1.93  209 |  +15.25  509 |  NC State
 327  Milena Lund               =  +2.90      151  |   +1.83  348 |   +1.06  592 |  +19.15  392 |  UMass Lowell
 328  Madalena Amaro            =  +2.90      292  |   +0.61 1024 |   +2.29  112 |  +11.93  644 |  Monmouth
 329  Amber Tretter             =  +2.89      196  |   +0.90  786 |   +1.98  192 |  +22.30  304 |  Miami (OH)
 330  Savannah Catalon          =  +2.88      379  |   +0.76  889 |   +2.12  150 |   +2.16 1288 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Brynn McGaughy            =  +2.88      223  |   +2.06  285 |   +0.82  760 |  +25.15  232 |  Washington
 332  Josephine Fontana         =  +2.87      264  |   +1.79  366 |   +1.09  569 |  +18.08  420 |  Richmond
 333  Kaylah Turner             =  +2.87      303  |   +2.75  134 |   +0.12 1435 |  +10.03  736 |  Temple
 334  Samantha Voll             =  +2.87      157  |   +1.46  497 |   +1.40  402 |  +12.55  622 |  St. Thomas (MN)
 335  Rhyan Mogel               =  +2.87      217  |   +1.01  729 |   +1.85  236 |  +16.00  486 |  Portland
 336  Nikki Kerstein            =  +2.86      157  |   +1.12  656 |   +1.74  277 |  +25.69  218 |  Wisconsin
 337  Maya Hernandez            =  +2.86      240  |   +1.48  487 |   +1.38  418 |  +14.38  548 |  LMU (CA)
 338  Jill Jekot                =  +2.86      263  |   +2.15  256 |   +0.71  845 |   +1.81 1317 |  Saint Joseph's
 339  Mailien Rolf              =  +2.86      306  |   +1.62  438 |   +1.23  492 |  +10.61  711 |  SMU
 340  Zoe Best                  =  +2.85      277  |   +0.97  753 |   +1.89  221 |   +4.10 1129 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Ciara Byars               =  +2.85       84  |   +1.44  505 |   +1.42  397 |  +47.38   10 |  Michigan
 342  Clarence Djuela           =  +2.85       94  |   +1.06  694 |   +1.79  257 |  +28.81  149 |  Georgetown
 343  Katie Fiso                =  +2.85      407  |   +3.86   47 |   -1.01 2539 |  +13.62  578 |  Oregon
 344  Gigi Bower                =  +2.85      123  |   +1.55  456 |   +1.30  453 |  +13.94  561 |  Ohio
 345  Phoenix Stotijn           =  +2.84      259  |   +1.03  722 |   +1.82  246 |  +14.68  531 |  Auburn
 346  Taylor Barnes             =  +2.84      320  |   +1.57  448 |   +1.27  468 |  +20.65  350 |  California
 347  Nevaeh Foster             =  +2.83      276  |   +1.50  478 |   +1.33  445 |  +11.18  676 |  UIC
 348  Jacey Boesel              =  +2.83      174  |   +1.29  576 |   +1.55  344 |  +19.24  388 |  Idaho
 349  Aga Makurat               =  +2.83      320  |   +1.84  344 |   +0.98  632 |  +16.48  468 |  Florida St.
 350  Ny'Ceara Pryor            =  +2.83      311  |   +1.68  416 |   +1.15  543 |  +14.73  526 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Jasmine Brown-Hagger      =  +2.83      175  |   +2.60  153 |   +0.22 1319 |  +34.94   70 |  Illinois
 352  Khady Leye                =  +2.82      287  |   +3.79   50 |   -0.97 2510 |  +12.83  612 |  NC State
 353  Savannah Henderson        =  +2.82      254  |   +2.65  143 |   +0.18 1369 |  +19.51  379 |  Florida St.
 354  Lauren Olsen              =  +2.81      294  |   +2.92  112 |   -0.12 1690 |  +11.56  659 |  California Baptist
 355  Kyndal Walker             =  +2.79      143  |   +1.47  494 |   +1.32  449 |   +6.41  956 |  Georgia Tech
 356  Mafalda Monteiro          =  +2.78      174  |   +0.79  874 |   +1.99  188 |  +13.01  602 |  Bowling Green
 357  Lola Donez                =  +2.77      217  |   +0.81  863 |   +1.97  194 |  +16.10  480 |  Fresno St.
 358  Emma Broliron             =  +2.77      145  |   +0.70  942 |   +2.07  166 |  +29.48  139 |  Michigan St.
 359  Saniya Burks              =  +2.77      313  |   +1.68  414 |   +1.08  570 |  +22.21  306 |  Texas St.
 360  Delaney Gibb              =  +2.76      297  |   +2.12  269 |   +0.64  907 |  +18.57  403 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Adeang Ring               =  +2.76      173  |   +1.69  409 |   +1.07  580 |  +15.87  489 |  Virginia
 362  Natassja Kolff            =  +2.75       83  |   +1.07  692 |   +1.69  303 |  +39.14   36 |  Rutgers
 363  Destiny Agubata           =  +2.75      318  |   +2.63  147 |   +0.13 1429 |   +9.31  785 |  Georgetown
 364  Grace McCallop            =  +2.75      199  |   +0.82  847 |   +1.93  211 |  +21.64  323 |  Arkansas
 365  Journey Houston           =  +2.75      209  |   +2.15  255 |   +0.60  952 |  +20.33  359 |  Iowa
 366  Emily Fisher              =  +2.74      150  |   +0.71  933 |   +2.03  179 |  +31.30  108 |  Nebraska
 367  Candy Edokpaigbe          =  +2.74      316  |   +1.05  703 |   +1.69  301 |  +11.91  647 |  San Francisco
 368  Kelsey Joens              =  +2.73      277  |   +1.29  574 |   +1.43  391 |   +3.77 1153 |  Villanova
 369  Halle Vice                =  +2.72       97  |   +1.28  579 |   +1.44  383 |  +25.93  214 |  Marquette
 370  Mary Ashley Stevenson     =  +2.72      298  |   +0.95  762 |   +1.77  269 |   +8.22  845 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Aneisha Scott             =  +2.71      350  |   +2.51  177 |   +0.20 1343 |  +14.64  533 |  Richmond
 372  Jordan Marshall           =  +2.70      253  |   +0.55 1073 |   +2.15  135 |  +16.16  478 |  Louisiana Tech
 373  Lilly Williams            =  +2.69      116  |   +1.64  434 |   +1.06  595 |  +33.85   83 |  Michigan St.
 374  Camdyn Nelson             =  +2.69      337  |   +2.40  195 |   +0.29 1252 |   +6.31  963 |  Northwestern
 375  Bree Robinson             =  +2.68      365  |   +0.55 1067 |   +2.13  145 |   +9.79  750 |  James Madison
 376  Aurora Sørbye             =  +2.68      287  |   +2.41  193 |   +0.27 1269 |  +13.67  575 |  Wake Forest
 377  Natasa Tausova            =  +2.67      172  |   +1.87  335 |   +0.80  777 |  +17.16  451 |  San Francisco
 378  Laura Williams            =  +2.67      154  |   +0.85  822 |   +1.83  241 |  +27.73  171 |  Southern California
 379  Kassie Ingram             =  +2.67      235  |   +0.72  925 |   +1.95  204 |   +7.48  893 |  Marshall
 380  Lourdes Da Silva Costa    =  +2.67      339  |   +0.81  864 |   +1.86  232 |   +9.21  793 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Ellie Brueggemann         =  +2.66      174  |   +3.15   94 |   -0.49 2092 |  +24.20  258 |  Oklahoma St.
 382  Maysen Hill               =  +2.66      240  |   +2.08  276 |   +0.58  980 |  +28.58  155 |  Pittsburgh
 383  Delanie Hill              =  +2.66      275  |   +2.32  215 |   +0.34 1209 |  +13.07  597 |  Rhode Island
 384  Addison Deal              =  +2.65      275  |   +3.27   83 |   -0.61 2200 |  +15.86  490 |  Wisconsin
 385  Jhai Johnson              =  +2.65      192  |   +1.27  591 |   +1.39  414 |  +30.42  120 |  Vanderbilt
 386  Tori Schlagel             =  +2.65      263  |   +1.22  608 |   +1.43  395 |   +9.91  742 |  South Dakota
 387  Sydney Benally            =  +2.65      288  |   +1.30  571 |   +1.35  435 |  +18.43  408 |  BYU
 388  Zawadi Ogot               =  +2.65      183  |   +0.91  779 |   +1.73  285 |  +17.53  437 |  Fresno St.
 389  Jocelyn Faison            =  +2.64      180  |   +0.82  846 |   +1.82  245 |  +21.01  343 |  Iowa
 390  LA Sneed                  =  +2.63      206  |   +2.71  139 |   -0.07 1646 |  +26.96  188 |  Oklahoma St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Evalyse Cole              =  +2.63      259  |   +0.57 1055 |   +2.07  168 |   +5.21 1044 |  Toledo
 392  Addison Harris            =  +2.63      158  |   -0.07 1579 |   +2.70   62 |   +7.25  910 |  Montana St.
 393  Lainey Spear              =  +2.63      180  |   +1.65  431 |   +0.98  633 |  +17.40  442 |  Portland
 394  Reychel Douglas           =  +2.63      142  |   +0.90  785 |   +1.72  287 |  +22.72  297 |  Rice
 395  Maddyn Greenway           =  +2.63      172  |   +1.33  560 |   +1.30  455 |  +35.29   63 |  Kentucky
 396  Kaniya Boyd               =  +2.63      277  |   +0.94  768 |   +1.69  299 |  +14.80  525 |  Texas A&M
 397  Sitaya Fagan              =  +2.63      149  |   +2.14  257 |   +0.49 1070 |  +32.47   99 |  Southern California
 398  Bralyah Miller            =  +2.63       92  |   +1.96  309 |   +0.67  881 |  +21.29  333 |  North Texas
 399  Mariam Traore             =  +2.62      121  |   +2.18  248 |   +0.44 1105 |  +26.46  205 |  BYU
 400  Zoey Ward                 =  +2.62      380  |   +2.35  205 |   +0.27 1272 |  +10.96  688 |  DePaul


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Aaliyah Roberson          =  +2.62      277  |   +2.49  181 |   +0.13 1428 |  +26.30  209 |  Alabama
 402  Sophie Burrows            =  +2.62      208  |   +2.99  104 |   -0.37 1980 |  +16.55  466 |  North Carolina
 403  Olivia Jones              =  +2.61      315  |   +1.68  418 |   +0.93  661 |  +25.05  235 |  Vanderbilt
 404  Charnelle Hoof            =  +2.61      232  |   +0.52 1091 |   +2.09  161 |   +4.80 1076 |  Nicholls
 405  Jayda Brown               =  +2.60      211  |   -0.04 1553 |   +2.65   64 |  +24.88  238 |  Tulane
 406  Brooke Coffey             =  +2.60      103  |   +0.48 1113 |   +2.12  151 |  +41.68   29 |  Alabama
 407  Dakota Howard             =  +2.59      220  |   +0.45 1134 |   +2.15  138 |  +17.69  430 |  Georgia
 408  Grace Ezebilo             =  +2.59      365  |   +0.73  919 |   +1.86  231 |   +8.25  841 |  SMU
 409  Mataya Gayle              =  +2.59      308  |   +2.61  152 |   -0.01 1576 |   +9.01  804 |  Penn
 410  Cyanne Coe                =  +2.59      222  |   +0.82  850 |   +1.77  265 |  +11.92  646 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Kambree Taylor            =  +2.59      217  |   +1.19  621 |   +1.40  405 |  +18.99  394 |  BYU
 412  Riley Makalusky           =  +2.58      168  |   +1.44  502 |   +1.14  548 |  +26.14  213 |  Tennessee
 413  Niamya Holloway           =  +2.58      210  |   +0.18 1341 |   +2.40   94 |   +8.89  811 |  Creighton
 414  Bonnie Deas               =  +2.57      186  |   +0.61 1022 |   +1.96  199 |  +21.24  336 |  UCLA
 415  Grace Oliver              =  +2.57      251  |   +1.95  311 |   +0.62  935 |   +7.87  869 |  Boston College
 416  Ahrray Young              =  +2.56      201  |   +0.84  830 |   +1.72  288 |   +9.62  761 |  UC Irvine
 417  Alisa Williams            =  +2.56      182  |   +1.71  399 |   +0.85  736 |  +24.41  252 |  Indiana
 418  Ines Goryanova            =  +2.55      169  |   +1.96  307 |   +0.59  964 |  +34.76   71 |  Baylor
 419  Maggie Mendelson          =  +2.55      240  |   -0.03 1542 |   +2.58   68 |   +7.25  911 |  Pepperdine
 420  Aliyahna Morris           =  +2.55      285  |   +1.59  442 |   +0.96  646 |   +6.45  952 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Blessing Adebanjo         =  +2.54      173  |   +0.17 1360 |   +2.38   97 |  +19.85  369 |  Georgia
 422  Mia Moore                 =  +2.54      318  |   +1.02  726 |   +1.53  354 |  +17.18  450 |  Clemson
 423  Ines Noguero              =  +2.54      241  |   +1.72  392 |   +0.82  758 |   +7.75  876 |  Georgia Tech
 424  Ja'Kyah Smith             =  +2.53      247  |   +0.75  895 |   +1.79  259 |  +22.83  291 |  Tulane
 425  Callin Hake               =  +2.53      263  |   +0.95  764 |   +1.59  327 |  +20.92  344 |  Oklahoma St.
 426  Sophie Glancey            =  +2.53      276  |   +2.74  137 |   -0.21 1797 |   +9.84  746 |  Santa Clara
 427  Esmeralda Enriquez        =  +2.53      327  |   +2.14  258 |   +0.39 1159 |  +19.84  371 |  Houston
 428  Ana Pinheiro              =  +2.51      205  |   +1.50  477 |   +1.01  621 |  +18.20  417 |  Idaho
 429  Ally Sweeney              =  +2.51      376  |   +2.52  174 |   -0.01 1573 |  +13.72  573 |  Richmond
 430  Alyssa Ervin              =  +2.51      332  |   +1.82  354 |   +0.68  871 |  +12.39  630 |  Furman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Tayla Thomas              =  +2.51      182  |   +1.86  339 |   +0.65  901 |  +23.21  281 |  Minnesota
 432  Olivia Anderson           =  +2.50      139  |   +0.59 1032 |   +1.91  215 |  +18.68  401 |  UC Santa Barbara
 433  Jamison Philip            =  +2.49      153  |   +0.67  975 |   +1.82  244 |   +8.68  824 |  Montana St.
 434  Stefanie Ingram           =  +2.49      337  |   +1.84  345 |   +0.65  902 |  +12.00  640 |  South Fla.
 435  Rhema Collins             =  +2.49      193  |   +1.72  395 |   +0.77  790 |  +16.06  481 |  Texas Tech
 436  Gracie Grzesk             =  +2.49      175  |   +2.78  132 |   -0.29 1884 |  +10.28  724 |  Green Bay
 437  Reniya Kelly              =  +2.49      292  |   +1.83  351 |   +0.66  894 |  +10.26  725 |  North Carolina
 438  Vittoria Blasigh          =  +2.48      450  |   +2.13  267 |   +0.35 1192 |  +11.18  675 |  UCF
 439  Alancia Ramsey            =  +2.47      251  |   +1.69  406 |   +0.78  784 |  +25.49  226 |  Pittsburgh
 440  Emily McDonald            =  +2.47      168  |   +2.29  224 |   +0.18 1361 |  +33.85   85 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Bella Flemings            =  +2.46      193  |   +1.47  493 |   +0.99  627 |  +15.81  493 |  Duke
 442  Emilee Skinner            =  +2.46      163  |   +1.17  628 |   +1.29  458 |  +17.27  444 |  Duke
 443  Jadyn Donovan             =  +2.46       95  |   +0.58 1047 |   +1.88  222 |  +25.54  223 |  Duke
 444  Kimora Fields             =  +2.46      166  |   +1.33  558 |   +1.12  553 |  +24.22  255 |  Clemson
 445  Amiya Joyner              =  +2.45      191  |   +1.94  312 |   +0.51 1041 |  +28.67  153 |  Louisville
 446  Gracie Merkle             =  +2.45      195  |   +1.53  460 |   +0.92  674 |  +22.81  292 |  Minnesota
 447  Gabby Grantham-Medley     =  +2.45      257  |   +2.50  179 |   -0.05 1618 |  +11.05  683 |  Duquesne
 448  Shayla Smith              =  +2.45      306  |   +1.08  680 |   +1.37  427 |   +9.80  748 |  Temple
 449  Kayla Nelms               =  +2.45      176  |   +2.47  186 |   -0.02 1587 |  +31.19  110 |  Baylor
 450  Martina Anyango           =  +2.44      194  |   +1.71  400 |   +0.74  825 |  +17.08  455 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Mikaia Litza              =  +2.44      398  |   +2.57  160 |   -0.13 1707 |  +10.81  699 |  DePaul
 452  Tiara Thompson            =  +2.44      154  |   +0.22 1318 |   +2.23  125 |  +17.82  427 |  UNCW
 453  Alicia Newell             =  +2.44      302  |   +1.53  461 |   +0.91  683 |   +5.96  989 |  George Washington
 454  Logyn Greer               =  +2.44      230  |   +1.09  671 |   +1.35  433 |  +16.04  483 |  Colorado
 455  Maggie Warpus             =  +2.43      169  |   +0.66  979 |   +1.77  268 |  +10.67  707 |  Oregon St.
 456  Grace Kingery             =  +2.43      364  |   +1.10  662 |   +1.32  446 |   -1.93 1623 |  Ball St.
 457  Zania Socka-Nguemen       =  +2.42      259  |   +0.98  748 |   +1.44  385 |  +22.21  305 |  Indiana
 458  Kendall Bennett           =  +2.42      400  |   +1.69  408 |   +0.73  838 |   +1.83 1315 |  Binghamton
 459  Talexa Weeter             =  +2.42      152  |   +0.43 1149 |   +1.98  190 |  +27.46  178 |  Oklahoma St.
 460  LaNae' Corbett            =  +2.41      200  |   +0.01 1507 |   +2.40   93 |   +8.98  807 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Laniah Wills              =  +2.41      165  |   +2.62  148 |   -0.22 1807 |  +26.21  211 |  Butler
 462  Shailyn Pinkney           =  +2.40      105  |   +1.02  723 |   +1.38  419 |  +13.54  581 |  Seton Hall
 463  Adaline Sheplee           =  +2.40      261  |   +2.20  243 |   +0.20 1347 |  +14.40  546 |  Wisconsin
 464  Mary Carter               =  +2.40      329  |   +1.52  469 |   +0.88  703 |  +10.19  728 |  Wake Forest
 465  Saniyah King              =  +2.39      256  |   -0.06 1565 |   +2.44   85 |   +3.72 1156 |  Seton Hall
 466  Maya Anderson             =  +2.38      102  |   +0.28 1271 |   +2.10  155 |  +30.03  132 |  Ole Miss
 467  Addy Brown                =  +2.37      206  |   +1.33  557 |   +1.04  606 |  +19.08  393 |  UCLA
 468  Kierra Morrow             =  +2.36      200  |   +0.31 1239 |   +2.05  172 |   +6.74  934 |  Elon
 469  Chloe Sotell              =  +2.35       95  |   +1.52  464 |   +0.83  749 |  +35.18   65 |  Maryland
 470  Kylee Fox                 =  +2.35      249  |   +2.84  124 |   -0.49 2089 |  +10.61  710 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Dionna Gray               =  +2.35      157  |   -0.56 2070 |   +2.91   40 |  +12.96  607 |  Arizona
 472  Emily McElmurry           =  +2.35      238  |   +1.74  387 |   +0.60  949 |   +6.55  944 |  Eastern Wash.
 473  Tiffany Barbosa           =  +2.35      113  |   +2.02  291 |   +0.33 1221 |  +22.39  302 |  Portland
 474  Johanna Potter            =  +2.34      191  |   +0.02 1500 |   +2.32  107 |  +10.85  698 |  Stony Brook
 475  Taya Ellis                =  +2.34      194  |   +0.58 1043 |   +1.76  270 |  +25.41  228 |  Butler
 476  Skylar Forbes             =  +2.34      286  |   +1.74  386 |   +0.59  961 |  +15.02  514 |  West Virginia
 477  Chrysta Narcisse          =  +2.33      251  |   +0.35 1206 |   +1.98  191 |  +14.04  556 |  Southern Miss.
 478  Maia Jones                =  +2.33      250  |   +3.23   87 |   -0.90 2443 |  +10.21  726 |  Santa Clara
 479  Leah Harmon               =  +2.33      226  |   +1.51  470 |   +0.81  762 |  +21.75  316 |  Minnesota
 480  Meadow Roland             =  +2.33      248  |   +1.29  575 |   +1.04  607 |   +2.54 1251 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Morgan Stewart            =  +2.32      279  |   +1.85  342 |   +0.47 1080 |  +17.21  448 |  Florida St.
 482  Jaeden Pratt              =  +2.32      217  |   +1.21  611 |   +1.11  560 |  +18.54  404 |  Illinois St.
 483  Jailyn Banks              =  +2.32      231  |   +0.24 1300 |   +2.08  164 |  +14.41  545 |  Georgia
 484  Amayah Garcia             =  +2.32      177  |   +1.94  315 |   +0.38 1170 |  +23.48  268 |  Washington
 485  Kate Clarke               =  +2.31      376  |   +1.49  484 |   +0.83  754 |  +11.59  658 |  DePaul
 486  Dora Toman                =  +2.31      254  |   +1.35  550 |   +0.97  641 |  +17.45  440 |  Tulsa
 487  Jaliya Davis              =  +2.31      296  |   +1.74  385 |   +0.57  987 |  +11.28  667 |  Kansas
 488  Alyssa Sand               =  +2.31      183  |   +0.97  754 |   +1.34  437 |   +9.25  790 |  St. Thomas (MN)
 489  Alexa Kinas               =  +2.31      329  |   +0.67  977 |   +1.64  316 |  +16.84  459 |  Tulsa
 490  Jillian Huerter           =  +2.30      235  |   +1.49  479 |   +0.81  765 |   +9.37  780 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Karina Bystry             =  +2.30      203  |   +1.14  640 |   +1.16  538 |  +24.00  261 |  Butler
 492  Yu Han Lin                =  +2.29      268  |   +1.65  426 |   +0.64  910 |   +3.46 1176 |  Marquette
 493  Deb Okechukwu             =  +2.29       95  |   +1.57  449 |   +0.72  843 |  +19.96  367 |  Stony Brook
 494  Dyani Ananiev             =  +2.28      196  |   +1.18  625 |   +1.11  562 |  +13.35  587 |  Portland
 495  Danielle Osho             =  +2.28      263  |   +1.11  660 |   +1.18  526 |  +12.35  631 |  Auburn
 496  Aina Cargol               =  +2.28      328  |   +0.62 1017 |   +1.66  308 |  +11.36  664 |  San Francisco
 497  Brooke Moore              =  +2.28      134  |   +0.80  866 |   +1.47  373 |  +22.73  296 |  St. John's (NY)
 498  Aryss Macktoon            =  +2.27      158  |   +0.83  838 |   +1.44  386 |  +22.50  299 |  Mississippi St.
 499  Payton Hull               =  +2.27      210  |   +1.23  601 |   +1.04  608 |  +14.84  521 |  Abilene Christian
 500  Olivia Tucker             =  +2.27       93  |   +1.35  548 |   +0.92  671 |  +27.66  174 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Sintija Aukštikalnytė     =  +2.27      165  |   +1.67  420 |   +0.60  956 |  +17.69  432 |  Virginia
 502  Evelina Otto              =  +2.26      158  |   +1.78  368 |   +0.48 1078 |  +19.28  387 |  Utah
 503  Madison O'Connor          =  +2.26      124  |   +0.29 1259 |   +1.97  195 |   +8.52  830 |  Montana St.
 504  Raina Tomasicka           =  +2.25      240  |   +0.36 1203 |   +1.90  218 |  +12.78  614 |  New Mexico St.
 505  Gabby Spink               =  +2.25      184  |   +0.51 1095 |   +1.74  281 |  +13.04  598 |  Saint Louis
 506  Aniah Smith               =  +2.25      178  |   +2.56  165 |   -0.31 1918 |   +2.21 1281 |  Jacksonville
 507  Peyton Gerdes             =  +2.24      308  |   +0.90  793 |   +1.34  440 |  +11.67  654 |  High Point
 508  Leah Brooks               =  +2.21      144  |   +0.44 1144 |   +1.78  262 |  +32.64   96 |  Alabama
 509  Khyala Ngodu              =  +2.21      237  |   +0.56 1057 |   +1.65  313 |  +15.68  497 |  West Virginia
 510  Ja'Quoia Jones-Brown      =  +2.21      203  |   +1.34  556 |   +0.87  713 |  +13.79  571 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Crystal Henderson         =  +2.21      329  |   +1.57  446 |   +0.64  917 |  +20.71  348 |  Texas St.
 512  Brittani Wells            =  +2.21      280  |   +1.37  530 |   +0.84  743 |  +14.46  541 |  Louisiana Tech
 513  Maya Foz                  =  +2.20      232  |   +1.14  641 |   +1.06  593 |   +9.39  779 |  Grand Canyon
 514  Mekhia Chase              =  +2.20      239  |   +1.75  383 |   +0.45 1096 |  +13.91  563 |  Fresno St.
 515  Caliyah DeVillasee        =  +2.19      327  |   +1.50  475 |   +0.69  863 |   +6.34  961 |  Cincinnati
 516  Aubrey Beckham            =  +2.19      244  |   +0.12 1402 |   +2.08  163 |  +17.24  447 |  Georgia
 517  Doneelah Washington       =  +2.19      212  |   +0.91  780 |   +1.28  465 |  +21.75  315 |  Ole Miss
 518  Kennedy Austin            =  +2.19      254  |   +1.43  507 |   +0.76  807 |  +11.69  653 |  UMBC
 519  Tanja Valancic            =  +2.18      272  |   +1.52  466 |   +0.66  885 |   -0.47 1504 |  Washington St.
 520  Sophie Swanson            =  +2.18      304  |   +2.34  211 |   -0.16 1744 |   +4.31 1106 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Olivia Hamlin             =  +2.18      328  |   +2.23  238 |   -0.05 1623 |  +16.41  472 |  BYU
 522  Thalia Shepard            =  +2.17      230  |   +0.04 1483 |   +2.14  140 |   +1.96 1303 |  Towson
 523  Hila Karsh                =  +2.17      158  |   +1.49  483 |   +0.68  874 |  +12.61  619 |  Xavier
 524  Johnea Donahue            =  +2.17      307  |   +2.51  178 |   -0.34 1944 |   +8.74  820 |  Georgetown
 525  Breona Hurd               =  +2.17      312  |   +1.98  304 |   +0.19 1353 |   +9.64  759 |  Virginia
 526  Nylah Wilson              =  +2.16      151  |   +0.91  778 |   +1.25  483 |  +18.98  395 |  West Virginia
 527  Jaylah Lampley            =  +2.16      344  |   +1.07  689 |   +1.09  568 |  +18.51  405 |  Rutgers
 528  Ayanna Patterson          =  +2.15       84  |   +1.55  455 |   +0.61  945 |  +43.09   23 |  Kentucky
 529  Kailyn Fields             =  +2.15      233  |   +1.04  709 |   +1.11  559 |   +4.29 1109 |  Radford
 530  Jalynn Bristow            =  +2.15      310  |   +0.15 1373 |   +2.00  186 |  +12.88  611 |  Texas Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Natalia Chavez            =  +2.15      117  |   +1.57  447 |   +0.58  973 |  +18.15  418 |  Abilene Christian
 532  Rylee Little              =  +2.14      189  |   +1.41  514 |   +0.73  835 |  +20.92  345 |  Utah
 533  Jordin Blackmon           =  +2.14      235  |   +0.94  765 |   +1.20  506 |  +17.59  434 |  Rice
 534  Marley Washenitz          =  +2.14      194  |   +1.98  303 |   +0.16 1390 |   +4.70 1081 |  UNLV
 535  Jess Ross                 =  +2.13      228  |   +1.22  606 |   +0.91  678 |   +2.76 1231 |  Massachusetts
 536  Mariah Clayton            =  +2.13      235  |   +1.63  437 |   +0.50 1048 |  +14.43  544 |  Southern Miss.
 537  Laura Vilcinskas          =  +2.12      119  |   +1.64  433 |   +0.49 1066 |  +35.36   62 |  TCU
 538  Kaelyn Hamilton           =  +2.12      260  |   +2.09  272 |   +0.03 1538 |  +18.96  397 |  Houston
 539  Hailey Adams              =  +2.12      330  |   -0.13 1634 |   +2.25  117 |  +14.03  558 |  Rice
 540  Rachael Okokoh            =  +2.12      142  |   -0.24 1742 |   +2.36  103 |  +25.76  215 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Alisha Peavy              =  +2.11      252  |   +0.86  818 |   +1.25  478 |  +17.46  439 |  Tulsa
 542  Jasia Ross                =  +2.11      130  |   -0.18 1677 |   +2.29  111 |  +18.30  413 |  Austin Peay
 543  Eve Alexander             =  +2.11      143  |   +0.92  776 |   +1.19  515 |   +7.51  891 |  FGCU
 544  Emma Troxell              =  +2.11      140  |   +1.17  632 |   +0.94  659 |  +17.09  454 |  Abilene Christian
 545  Carter McCray             =  +2.10      103  |   +1.02  724 |   +1.08  571 |  +33.36   89 |  Michigan St.
 546  Leia Edwards              =  +2.10      207  |   +1.56  450 |   +0.53 1018 |   +1.07 1373 |  Lehigh
 547  Maddie Cox                =  +2.08       90  |   +0.57 1053 |   +1.51  359 |  +24.14  259 |  NC State
 548  Elisabeth Aegisdottir     =  +2.08      182  |   +0.95  761 |   +1.13  550 |   +2.71 1236 |  Liberty
 549  Jenessa Cotton            =  +2.08      130  |   +0.07 1451 |   +2.01  183 |  +14.73  527 |  Sacramento St.
 550  Sharni Reisinger          =  +2.08      224  |   +0.40 1165 |   +1.68  305 |   +8.08  851 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Aniah Alexis              =  +2.08      317  |   +0.54 1080 |   +1.54  348 |  +14.46  539 |  Rice
 552  Leah Philpotts            =  +2.07      198  |   -0.80 2289 |   +2.88   43 |  +10.67  706 |  Stony Brook
 553  Libby Hutton              =  +2.07      238  |   +2.49  182 |   -0.42 2023 |   +7.04  919 |  Boise St.
 554  Natalie Wetzel            =  +2.06      170  |   +1.54  457 |   +0.52 1031 |  +26.48  203 |  Miami (FL)
 555  Heidi Williams            =  +2.05      286  |   +0.90  792 |   +1.16  540 |  +10.39  720 |  UMBC
 556  Journee Hampton           =  +2.05      211  |   +1.13  648 |   +0.93  669 |   +6.32  962 |  UT Arlington
 557  Tutu Clayton              =  +2.05      295  |   +1.12  657 |   +0.93  663 |   +9.34  783 |  UIC
 558  Alexia Bujold             =  +2.05      304  |   +1.19  623 |   +0.86  722 |   +7.40  896 |  UAlbany
 559  Mary-Anna Asare           =  +2.04      383  |   +2.11  270 |   -0.07 1643 |   +8.71  823 |  Virginia
 560  Safi Kolliegbo            =  +2.04      253  |   +1.34  552 |   +0.70  854 |   +3.61 1168 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Ashanti Fox               =  +2.04      295  |   +1.52  465 |   +0.52 1035 |   +3.86 1146 |  Elon
 562  Averie Lower              =  +2.03      165  |   +1.12  649 |   +0.91  682 |  +24.82  239 |  Arizona St.
 563  Ashley Knox               =  +2.03       89  |   +1.58  444 |   +0.45 1095 |  +21.26  334 |  Auburn
 564  Dani Carnegie             =  +2.02      286  |   +1.36  536 |   +0.66  896 |  +17.81  428 |  Iowa
 565  Adja Kane                 =  +2.02      327  |   +1.52  468 |   +0.50 1053 |   +9.26  789 |  SMU
 566  Kendall Puryear           =  +2.01      277  |   +0.76  888 |   +1.25  480 |  +10.13  729 |  South Fla.
 567  Kamora Pruitt             =  +2.01      201  |   +0.27 1276 |   +1.74  279 |  +12.20  633 |  NC State
 568  Adora Nwude               =  +2.01      178  |   +0.48 1114 |   +1.53  353 |  +13.00  604 |  Wake Forest
 569  Khia Miller               =  +2.01      319  |   +1.91  325 |   +0.10 1461 |   +9.54  766 |  Georgetown
 570  Lili Krasovec             =  +2.01      254  |   +0.09 1422 |   +1.91  213 |  +23.86  262 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Nyadieng Yiech            =  +2.01      299  |   +1.27  588 |   +0.74  827 |   +7.48  892 |  Grand Canyon
 572  Channah Gannon            =  +2.01      148  |   +0.27 1275 |   +1.74  284 |   -3.28 1718 |  Southern Ind.
 573  Kaety L'Amoreaux          =  +2.01      336  |   +1.59  443 |   +0.42 1131 |   +7.55  889 |  Fairfield
 574  Jianna Morris             =  +2.00      346  |   +2.41  190 |   -0.41 2015 |  +12.60  621 |  Arkansas
 575  Alice Veilleux            =  +2.00      319  |   +1.47  490 |   +0.53 1024 |   +2.17 1286 |  Bradley
 576  Kinley Asp                =  +2.00      311  |   +1.51  471 |   +0.49 1063 |   +2.85 1224 |  Marquette
 577  Kristina Ouimette         =  +2.00      221  |   +2.13  264 |   -0.13 1717 |   +5.79 1004 |  Green Bay
 578  Tootie Lockett            =  +1.99      228  |   +1.07  690 |   +0.92  672 |  +18.05  421 |  Mississippi St.
 579  Divine Dibula             =  +1.99      252  |   +1.37  532 |   +0.62  933 |   +9.74  754 |  Monmouth
 580  Natalya Hodge             =  +1.99      220  |   +0.45 1128 |   +1.53  351 |  +15.33  506 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Blair Baugus              =  +1.98      348  |   +0.32 1227 |   +1.66  309 |   +6.10  980 |  Middle Tenn.
 582  Júlia Garcia Roig         =  +1.98      282  |   +0.47 1122 |   +1.52  358 |   +6.50  947 |  Drexel
 583  Brooklynn Haywood         =  +1.97      249  |   +1.83  349 |   +0.14 1412 |  +13.97  560 |  Oregon
 584  Knisha Godfrey            =  +1.97      153  |   +0.76  890 |   +1.21  500 |  +26.64  198 |  Ole Miss
 585  Kejia Ran                 =  +1.97      181  |   +0.28 1270 |   +1.69  300 |  +12.68  617 |  Xavier
 586  Jamisyn Stinson           =  +1.96      205  |   +1.78  370 |   +0.18 1363 |   +4.14 1125 |  North Florida
 587  Breanna Williams          =  +1.95      164  |   +2.27  225 |   -0.32 1924 |  +10.96  689 |  Arizona
 588  Allie Turner              =  +1.95      356  |   +0.83  833 |   +1.12  554 |   +4.27 1112 |  Gonzaga
 589  Taylee Chirrick           =  +1.95      207  |   +0.57 1054 |   +1.38  415 |   +3.21 1199 |  Montana St.
 590  Daniela López             =  +1.95      246  |   +0.20 1328 |   +1.74  278 |   +6.18  974 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Clare Valentine           =  +1.94      245  |   +0.38 1183 |   +1.56  338 |   +7.30  907 |  Idaho St.
 592  Lani Smallwood            =  +1.94      115  |   +0.69  953 |   +1.25  481 |  +25.31  229 |  Mississippi St.
 593  Marley Bell               =  +1.94      129  |   +1.77  376 |   +0.17 1378 |   +9.42  778 |  Bethune-Cookman
 594  Addison Carr              =  +1.93      118  |   +1.05  708 |   +0.89  696 |  +26.82  193 |  Texas St.
 595  Alyssa Jackson            =  +1.93      187  |   +1.42  510 |   +0.51 1044 |   +9.46  773 |  San Diego St.
 596  Tateyoina Harris          =  +1.93      204  |   +1.34  551 |   +0.59  965 |   +4.83 1071 |  Coastal Carolina
 597  Abigail Wright            =  +1.93      349  |   +1.04  712 |   +0.89  695 |   +5.08 1051 |  Harvard
 598  Madison Naro              =  +1.92      235  |   +0.78  877 |   +1.15  542 |  +11.53  660 |  UC Santa Barbara
 599  Florence Dallow           =  +1.92      144  |   +0.57 1049 |   +1.35  434 |  +17.83  426 |  Portland
 600  Katie Vasecka             =  +1.92      253  |   +2.16  251 |   -0.24 1831 |   +2.54 1250 |  South Dakota St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Allison Heathcock         =  +1.92      257  |   +0.11 1404 |   +1.80  252 |   +5.38 1033 |  Creighton
 602  Sa'Myah Smith             =  +1.92      230  |   +1.44  504 |   +0.48 1076 |  +22.96  287 |  Oklahoma
 603  Manuella Alves            =  +1.91       97  |   +0.73  917 |   +1.18  521 |  +37.10   47 |  Illinois
 604  Taylor Wilson             =  +1.91      263  |   +0.66  981 |   +1.25  484 |   +4.94 1060 |  Army West Point
 605  Orlagh Gormley            =  +1.91      330  |   +1.66  423 |   +0.25 1296 |   -1.93 1625 |  Providence
 606  Gianna Smith              =  +1.91       97  |   +1.37  527 |   +0.53 1010 |  +21.69  321 |  Colorado St.
 607  London Weaver             =  +1.90      153  |   +0.35 1210 |   +1.55  341 |  +15.67  499 |  Chattanooga
 608  Emma Briggs               =  +1.89      303  |   +0.71  937 |   +1.19  516 |  +12.82  613 |  Furman
 609  Latazia Williamson        =  +1.89      239  |   +0.99  742 |   +0.90  687 |   +9.00  805 |  South Dakota
 610  Ella Weaver               =  +1.89      282  |   +0.50 1102 |   +1.39  408 |   +3.63 1167 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Ayanna Franks             =  +1.89      278  |   +1.33  562 |   +0.56  995 |   +2.04 1297 |  Massachusetts
 612  Brooke Zartman            =  +1.89      137  |   -0.12 1622 |   +2.01  184 |  +23.15  284 |  Miami (OH)
 613  Eva Ruse                  =  +1.89      280  |   +2.20  245 |   -0.31 1909 |   +6.57  943 |  San Diego
 614  Molly Lavin               =  +1.89      216  |   +0.93  771 |   +0.96  649 |   +8.07  852 |  Drexel
 615  Jordan Hunter             =  +1.89      266  |   +1.12  651 |   +0.76  797 |   +3.85 1147 |  Memphis
 616  GiGi Battle               =  +1.88      160  |   +1.69  405 |   +0.19 1359 |  +25.05  237 |  Indiana
 617  Louann Battiston          =  +1.88      340  |   +0.02 1498 |   +1.86  234 |  +13.48  583 |  Rice
 618  Isi Etute                 =  +1.88      179  |   +1.27  585 |   +0.60  950 |  +25.05  236 |  Texas
 619  Taylor Young              =  +1.87      287  |   +1.86  340 |   +0.01 1551 |   +4.64 1087 |  Oregon St.
 620  Lauryn Madsen             =  +1.86      204  |   +0.83  841 |   +1.03  610 |   +6.37  959 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Emma Risch                =  +1.86      228  |   +1.68  412 |   +0.17 1375 |  +14.57  536 |  Florida St.
 622  MacKenzie Givens          =  +1.86      237  |   +1.78  369 |   +0.08 1486 |   +4.71 1080 |  Marquette
 623  Emilija Dakic             =  +1.86      115  |   +0.89  805 |   +0.97  640 |  +22.39  301 |  Iowa St.
 624  Tabitha Betson            =  +1.85      194  |   +0.96  755 |   +0.89  700 |  +27.75  170 |  Michigan St.
 625  Ksenija Scepanovic        =  +1.85      284  |   +0.58 1042 |   +1.27  469 |   +3.64 1165 |  Seton Hall
 626  Anna Shreeve              =  +1.85      204  |   -0.58 2088 |   +2.43   87 |   +7.86  870 |  Utah Valley
 627  Julianna LaMendola        =  +1.84      232  |   +1.49  485 |   +0.36 1187 |  +16.02  485 |  Miami (OH)
 628  Tyreona Sibley            =  +1.84      187  |   +1.26  594 |   +0.58  970 |  +17.03  457 |  Georgia
 629  Abbey Schreacke           =  +1.84      153  |   +1.68  413 |   +0.15 1399 |  +15.42  505 |  Missouri
 630  Alli Zajac                =  +1.84      136  |   +1.91  322 |   -0.08 1649 |   -3.83 1766 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Rebecca Donnelly          =  +1.84      249  |   +1.99  300 |   -0.15 1738 |   +4.67 1082 |  UC Davis
 632  Kate Hollifield           =  +1.83      218  |   +0.91  781 |   +0.93  668 |  +12.93  608 |  Western Caro.
 633  McKenzie Mathurin         =  +1.83      327  |   +2.95  107 |   -1.12 2622 |  +11.14  678 |  Missouri
 634  Asani Ceaser              =  +1.83      204  |   +1.36  539 |   +0.47 1087 |   +6.08  981 |  Harvard
 635  Dymonique Maxie           =  +1.83      179  |   +1.05  706 |   +0.78  785 |   +7.90  866 |  UC San Diego
 636  Halli Poock               =  +1.82      326  |   +2.92  113 |   -1.10 2600 |   +9.04  803 |  Murray St.
 637  Myanna Hatchette          =  +1.82      300  |   +0.73  921 |   +1.10  565 |   +4.88 1063 |  Siena
 638  Queen Ikhiuwu             =  +1.81      157  |   +0.04 1477 |   +1.77  264 |  +15.23  510 |  Rhode Island
 639  Eva Hamlil                =  +1.81      184  |   +0.90  797 |   +0.91  679 |  +11.93  645 |  New Mexico St.
 640  Brilee Price              =  +1.81      125  |   +0.74  904 |   +1.07  588 |  +17.03  456 |  Austin Peay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Alexis Bordas             =  +1.81      103  |   +0.41 1160 |   +1.39  410 |  +27.10  184 |  West Virginia
 642  Kaylinn Bethea            =  +1.80      198  |   +2.06  284 |   -0.26 1850 |   +0.43 1430 |  Saint Joseph's
 643  Sarah Rambus              =  +1.80      270  |   +0.98  744 |   +0.82  761 |  +13.65  576 |  Syracuse
 644  Riley Weiss               =  +1.80      369  |   +2.00  295 |   -0.20 1790 |   +5.36 1037 |  Columbia
 645  Mallory Heyer             =  +1.80      319  |   +1.89  329 |   -0.10 1671 |  +14.16  555 |  Oregon
 646  Whitley Rogers            =  +1.79      232  |   +1.88  332 |   -0.09 1662 |  +13.45  586 |  Arkansas
 647  Lauren Johnson            =  +1.79      227  |   -0.03 1544 |   +1.83  242 |   +5.02 1056 |  Utah Valley
 648  Juliann Woodard           =  +1.79      368  |   +0.36 1200 |   +1.43  394 |   +9.45  775 |  High Point
 649  Brooklynn Renn            =  +1.79      201  |   +1.49  481 |   +0.30 1240 |  +10.95  690 |  Kansas
 650  Caitlin Kramer            =  +1.79      300  |   +1.09  672 |   +0.70  855 |  +14.97  518 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Sina Höllerl              =  +1.78      152  |   +1.08  682 |   +0.70  856 |  +28.20  161 |  Oklahoma
 652  Leyre Urdiain             =  +1.78       87  |   +0.86  816 |   +0.92  675 |  +25.75  216 |  Georgia Tech
 653  Chelby Jordan             =  +1.77      299  |   +1.87  336 |   -0.10 1668 |   -5.22 1867 |  Belmont
 654  Alana Reddy               =  +1.77      218  |   +0.10 1414 |   +1.67  306 |   -0.37 1498 |  Lehigh
 655  Lily Zeinstra             =  +1.77      321  |   +1.40  517 |   +0.37 1171 |   -0.22 1485 |  FGCU
 656  Yasmeen Schmidt           =  +1.77      160  |   +1.24  599 |   +0.53 1021 |  +12.43  629 |  Grand Canyon
 657  Paloma Garcia Rosado      =  +1.76      199  |   +0.19 1336 |   +1.57  333 |   +2.82 1226 |  Hofstra
 658  Riley Grohman             =  +1.76      156  |   +1.08  674 |   +0.67  877 |  +13.09  596 |  Abilene Christian
 659  Ella Riggs                =  +1.76      132  |   +0.84  831 |   +0.92  673 |   -2.02 1633 |  Oakland
 660  Daejah Richmond           =  +1.75      261  |   +0.68  959 |   +1.07  579 |   +5.13 1047 |  Memphis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Makena Christian          =  +1.75      120  |   +0.68  960 |   +1.07  576 |  +25.54  224 |  Minnesota
 662  Lauryn Swann              =  +1.75      143  |   +0.23 1308 |   +1.52  356 |  +26.83  192 |  Rutgers
 663  Kyla Abraham              =  +1.75      127  |   +0.53 1084 |   +1.22  497 |  +29.56  135 |  Baylor
 664  Olivia Klanac             =  +1.75      232  |   +2.85  122 |   -1.10 2604 |   +3.44 1179 |  Coastal Carolina
 665  Chloe Spreen              =  +1.75      135  |   +0.54 1079 |   +1.21  501 |  +16.41  471 |  Illinois St.
 666  Mady Cartwright           =  +1.74      267  |   +0.77  882 |   +0.97  638 |  +16.33  475 |  Tulsa
 667  Harissoum Coulibaly       =  +1.74      197  |   +1.24  598 |   +0.50 1045 |  +22.11  308 |  Tennessee
 668  Caitlyn Kramer            =  +1.74      285  |   +0.92  773 |   +0.81  763 |   +1.80 1319 |  Brown
 669  Lala Woods                =  +1.74      171  |   +1.27  587 |   +0.46 1090 |   +7.00  922 |  Maine
 670  GiGi Gamble               =  +1.74      316  |   +1.36  543 |   +0.38 1167 |   +8.06  854 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Julia Dalan               =  +1.73      172  |   +0.47 1117 |   +1.26  473 |  +15.27  508 |  Portland
 672  Nyla Brooks               =  +1.73      362  |   +2.13  262 |   -0.40 2008 |   +8.95  808 |  North Carolina
 673  Edessa Noyan              =  +1.73      121  |   +1.79  361 |   -0.06 1632 |  +30.80  113 |  Nebraska
 674  Gina Davorija             =  +1.73      278  |   +3.34   73 |   -1.61 2880 |  +11.97  643 |  DePaul
 675  Allison Kaminski          =  +1.72       96  |   +1.55  452 |   +0.17 1376 |   -2.01 1630 |  FDU
 676  Amy Terrian               =  +1.72      224  |   +0.19 1338 |   +1.54  350 |  +22.81  293 |  Michigan St.
 677  Zoe Brooks                =  +1.72      222  |   +1.28  582 |   +0.45 1101 |  +11.21  673 |  NC State
 678  Heather Baymon            =  +1.72      218  |   +1.66  424 |   +0.06 1501 |   +0.32 1444 |  Northern Colo.
 679  Ava Uhrich                =  +1.71      294  |   +1.20  617 |   +0.51 1038 |   +1.56 1333 |  Southern Utah
 680  Savi Mi                   =  +1.70      166  |   +1.47  491 |   +0.23 1308 |  +13.22  592 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Kylie Buckley             =  +1.70      182  |   +1.07  687 |   +0.63  925 |   +8.27  840 |  St. Bonaventure
 682  Caya Smith                =  +1.70      257  |   +1.40  515 |   +0.29 1248 |  +23.78  264 |  Oklahoma
 683  Brianna McDermott         =  +1.69      193  |   +0.97  752 |   +0.73  839 |   +0.73 1406 |  Holy Cross
 684  Dally Moreno              =  +1.69      115  |   +1.14  645 |   +0.56  996 |   +9.78  752 |  Howard
 685  Blanca Thomas             =  +1.69      146  |   +0.82  851 |   +0.87  711 |  +13.87  564 |  North Carolina
 686  Alaina Williams           =  +1.69      197  |   +1.05  702 |   +0.63  919 |  +13.00  603 |  UMBC
 687  Isaline Alexander         =  +1.68       91  |   +0.81  856 |   +0.87  716 |  +35.07   68 |  Michigan St.
 688  Lauren Whittaker          =  +1.68      288  |   +0.81  857 |   +0.88  709 |   +4.55 1091 |  Gonzaga
 689  Mya Pauldo                =  +1.68      238  |   +0.03 1487 |   +1.65  314 |  +17.69  431 |  Rutgers
 690  Jaleesa Molina            =  +1.68      199  |   +0.40 1175 |   +1.29  460 |  +12.60  620 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Hayleigh Breland          =  +1.68      292  |   +1.55  454 |   +0.13 1425 |  +11.80  650 |  Southern Miss.
 692  NYA.ROBERTSON             =  +1.68      145  |   +1.15  636 |   +0.53 1022 |  +26.33  208 |  Tennessee
 693  Lydia Chatira             =  +1.68      375  |   +1.40  516 |   +0.27 1268 |   +4.80 1075 |  Harvard
 694  Emma Schoen               =  +1.68      145  |   +1.71  397 |   -0.04 1607 |  +18.25  416 |  Richmond
 695  Laine McGurk              =  +1.67      288  |   +0.41 1163 |   +1.27  470 |   +5.39 1032 |  Drexel
 696  TaTianna Stovall          =  +1.67      173  |   +1.36  544 |   +0.32 1229 |  +11.97  642 |  Chattanooga
 697  Skylar Jones              =  +1.67      209  |   +1.83  350 |   -0.16 1748 |  +24.50  248 |  Baylor
 698  Aniya Hooker              =  +1.66      260  |   +2.12  268 |   -0.46 2059 |   +8.61  827 |  Santa Clara
 699  Ella Bobe                 =  +1.66      144  |   +1.10  663 |   +0.56  991 |   -3.89 1770 |  Southern Ind.
 700  Mya Moore                 =  +1.66      266  |   +0.81  859 |   +0.85  727 |   +5.09 1050 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Ja'Kahla Craft            =  +1.66      321  |   +0.64  999 |   +1.02  616 |   +1.43 1349 |  Seton Hall
 702  Taliyah Logwood           =  +1.66      171  |   +1.77  374 |   -0.11 1687 |  +11.69  652 |  Temple
 703  Moriah Murray             =  +1.65      286  |   +1.65  428 |   +0.00 1564 |   +6.72  935 |  Florida
 704  Landon Forbes             =  +1.65      166  |   +1.35  546 |   +0.30 1239 |  +11.22  672 |  Missouri St.
 705  Cristina Parrella         =  +1.65      125  |   +0.25 1294 |   +1.41  400 |  +10.77  702 |  Princeton
 706  Lizzy Spaight             =  +1.65      101  |   +0.60 1028 |   +1.05  600 |  +27.27  180 |  Texas
 707  Sylvie Jackson            =  +1.65      101  |   +0.16 1370 |   +1.49  367 |  +12.44  628 |  Davidson
 708  S'Mya Nichols             =  +1.65      291  |   +0.93  769 |   +0.71  846 |   +8.45  833 |  Kansas
 709  Maddy Skorupski           =  +1.65      320  |   +1.95  310 |   -0.31 1907 |   +3.75 1154 |  Green Bay
 710  Ivana Krajina             =  +1.65      105  |   +0.20 1326 |   +1.44  382 |  +21.09  340 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Kaleo Anderson            =  +1.64      192  |   +0.14 1384 |   +1.50  363 |  +19.57  377 |  Virginia Tech
 712  Desrae Kyles              =  +1.64      143  |   +0.51 1097 |   +1.13  551 |  +18.97  396 |  Ole Miss
 713  Koko Akridge              =  +1.64      320  |   -0.27 1771 |   +1.91  216 |   +7.37  902 |  Sacramento St.
 714  Amaya Stewart             =  +1.64      216  |   +1.50  476 |   +0.14 1418 |  +11.25  670 |  Rhode Island
 715  Alonya Waldon             =  +1.63      136  |   +2.08  277 |   -0.45 2047 |   +5.88  994 |  North Florida
 716  Ja'naya Meyers            =  +1.63      159  |   +1.27  589 |   +0.36 1180 |  -13.34 2423 |  Morgan St.
 717  Jasmyn Cooper-Derba       =  +1.63      336  |   +2.35  206 |   -0.72 2299 |   +4.52 1092 |  Northwestern
 718  Kayla King                =  +1.63      174  |   +0.49 1106 |   +1.14  546 |  +16.73  462 |  Houston
 719  Jayda McNabb              =  +1.63      340  |   +0.70  941 |   +0.93  667 |   +5.24 1042 |  Air Force
 720  Rhian Stokes              =  +1.63      127  |   -0.10 1592 |   +1.72  289 |   +2.27 1275 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Lucile Jerome             =  +1.62      338  |   +2.27  227 |   -0.64 2230 |   +6.26  967 |  Xavier
 722  Tyi Skinner               =  +1.62      242  |   +1.18  624 |   +0.44 1109 |  +13.03  600 |  Syracuse
 723  Maya Braxton-Young        =  +1.62      264  |   +0.62 1018 |   +1.00  623 |   +9.19  795 |  New Hampshire
 724  Kyiah Prestridge          =  +1.62      231  |   +1.80  360 |   -0.18 1766 |  +14.83  523 |  Arkansas
 725  Kyla Bryant               =  +1.61      213  |   +0.66  980 |   +0.95  655 |   +7.37  901 |  Ga. Southern
 726  Camryn Runner             =  +1.61      294  |   +1.31  566 |   +0.30 1246 |  +13.79  572 |  Colorado St.
 727  Samirah Mamoudou          =  +1.61      197  |   +1.69  407 |   -0.08 1653 |   -1.42 1590 |  Jacksonville
 728  Baylee Lowder             =  +1.61      178  |   +0.86  815 |   +0.74  814 |   +4.22 1119 |  Coastal Carolina
 729  Molly Rullo               =  +1.61      290  |   +1.03  718 |   +0.58  978 |   +4.95 1059 |  Drexel
 730  Michaela Fairwell         =  +1.60      118  |   +1.96  306 |   -0.36 1962 |  +14.18  554 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Lily Carmody              =  +1.60      323  |   +1.37  526 |   +0.23 1317 |   +5.10 1048 |  Northwestern
 732  Kathy Kersaint            =  +1.60      278  |   +0.67  976 |   +0.93  662 |   +7.82  872 |  Monmouth
 733  Ann Zachariah             =  +1.60      256  |   +1.20  616 |   +0.40 1150 |  +11.20  674 |  VCU
 734  Alyssa Latham             =  +1.59      206  |   +1.08  677 |   +0.51 1042 |  +17.88  425 |  Virginia Tech
 735  Camryn Tade               =  +1.59      303  |   +1.34  554 |   +0.25 1292 |   +4.07 1132 |  Army West Point
 736  Inia Jones                =  +1.58      261  |   +2.02  292 |   -0.44 2040 |   +5.08 1052 |  Bradley
 737  Mary Hollensteiner        =  +1.57      165  |   +0.53 1087 |   +1.05  605 |   +8.67  825 |  Harvard
 738  Macie Mays                =  +1.57      249  |   +0.76  892 |   +0.81  764 |   +7.64  883 |  Missouri St.
 739  Aaliyah Blanchard         =  +1.57      289  |   +0.25 1288 |   +1.32  450 |   +5.60 1015 |  Middle Tenn.
 740  Deborah Davenport         =  +1.56      134  |   -0.56 2067 |   +2.12  148 |  +23.68  266 |  Arizona St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Daniah Trammell           =  +1.56      193  |   +0.16 1361 |   +1.40  404 |  +15.14  512 |  Arkansas
 742  Hannah Wickstrom          =  +1.56      327  |   +1.88  333 |   -0.31 1921 |   +6.60  942 |  Purdue
 743  Teigh Yeast               =  +1.56      333  |   +0.36 1201 |   +1.20  507 |   +4.20 1120 |  Robert Morris
 744  Ramiah Augurson           =  +1.55      185  |   -0.06 1571 |   +1.62  321 |  +13.80  570 |  Southern Miss.
 745  Joy Egbuna                =  +1.55       91  |   +0.91  784 |   +0.64  908 |  +24.52  247 |  Florida St.
 746  Ariel Little              =  +1.54      228  |   +0.20 1330 |   +1.34  436 |   +7.88  868 |  Stony Brook
 747  Kierra Merchant           =  +1.54      166  |   +0.64  998 |   +0.90  689 |   +4.24 1117 |  UTSA
 748  Katie Donovan             =  +1.54      276  |   +0.35 1205 |   +1.19  518 |   +1.37 1351 |  Davidson
 749  Erin Condron              =  +1.54      218  |   +0.25 1290 |   +1.29  461 |   +3.75 1155 |  UC San Diego
 750  Prasayus Notoa            =  +1.54      258  |   +1.28  581 |   +0.26 1282 |  +15.63  502 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Alicia Courthiau          =  +1.54      266  |   +1.76  378 |   -0.23 1817 |  +11.87  649 |  Wisconsin
 752  Vanessa McManus           =  +1.53      189  |   +1.22  604 |   +0.31 1233 |  +10.69  705 |  Monmouth
 753  Taliyah Parker            =  +1.52      141  |   +0.28 1269 |   +1.24  486 |   +8.25  843 |  Florida
 754  Kortney Doman             =  +1.52      306  |   +0.28 1267 |   +1.24  489 |   +1.06 1375 |  Southern Utah
 755  Miyah Verse               =  +1.52      265  |   +0.49 1105 |   +1.03  611 |  +12.92  610 |  Texas A&M
 756  Karisma Flores            =  +1.52      163  |   +0.23 1306 |   +1.28  464 |  +11.98  641 |  UC Santa Barbara
 757  Lilyana Fontcha           =  +1.52      162  |   +0.03 1484 |   +1.48  371 |  +12.45  627 |  New Mexico St.
 758  Jami Hill                 =  +1.52      156  |   +1.54  458 |   -0.02 1590 |  +26.34  207 |  Pittsburgh
 759  Harmonie Ware             =  +1.51      141  |   +0.45 1130 |   +1.07  587 |  +16.21  476 |  Georgia
 760  Bryn Martin               =  +1.51      131  |   +1.08  676 |   +0.43 1124 |  +22.74  294 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Raegan McCowan            =  +1.51      356  |   +2.03  290 |   -0.53 2122 |  +16.04  482 |  Houston
 762  Awa Fane                  =  +1.50      133  |   +0.36 1199 |   +1.15  544 |  +10.89  696 |  Stony Brook
 763  Jocelyn Land              =  +1.50      151  |   +1.36  537 |   +0.14 1413 |   +2.15 1291 |  Montana
 764  Fiona Hastick             =  +1.50      274  |   +0.62 1012 |   +0.88  706 |   +3.98 1137 |  Army West Point
 765  Malia Ruud                =  +1.50      185  |   -0.04 1552 |   +1.54  349 |   -0.49 1508 |  Washington St.
 766  Sa'Mya Wyatt              =  +1.50      227  |   +1.32  565 |   +0.18 1364 |  +14.83  524 |  St. John's (NY)
 767  Nadia Moore               =  +1.49      312  |   +1.37  535 |   +0.13 1430 |   +9.10  800 |  Duquesne
 768  Destiny Thomas            =  +1.49      123  |   +2.08  278 |   -0.59 2181 |  +15.18  511 |  Murray St.
 769  Avery Wagner              =  +1.49      252  |   +0.54 1078 |   +0.95  653 |   +3.39 1181 |  Purdue Fort Wayne
 770  Angelica Velez            =  +1.49      165  |   +0.88  810 |   +0.61  940 |  +14.64  532 |  Syracuse


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Darrionna Howard          =  +1.49      159  |   +1.08  684 |   +0.41 1142 |   -4.65 1827 |  N.C. A&T
 772  Jordan Ode                =  +1.48      312  |   +1.70  403 |   -0.22 1812 |   +4.99 1058 |  Georgia Tech
 773  Magdalena Winter          =  +1.48      193  |   -0.10 1600 |   +1.58  330 |   +9.65  757 |  UIC
 774  Carleigh Wenzel           =  +1.48      197  |   +0.52 1088 |   +0.95  651 |  +23.59  267 |  Virginia Tech
 775  Evie Bruce                =  +1.47      104  |   +0.71  930 |   +0.76  801 |  +17.67  433 |  Chattanooga
 776  Jaecy Eggers              =  +1.47      272  |   +1.86  338 |   -0.39 1998 |   +3.38 1184 |  Eastern Wash.
 777  Zachara Perkins           =  +1.47      385  |   +1.49  482 |   -0.02 1588 |  +14.97  517 |  Rutgers
 778  Ashlinn James             =  +1.47      153  |   +0.85  823 |   +0.62  930 |  +22.70  298 |  Indiana
 779  Ainaya Williams           =  +1.47      198  |   +0.42 1159 |   +1.05  604 |   +4.82 1073 |  Memphis
 780  Elisa Mevius              =  +1.46      303  |   +1.29  577 |   +0.18 1368 |   +3.55 1170 |  Green Bay


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Brooke Bender             =  +1.46       97  |   +0.60 1029 |   +0.87  718 |  +10.80  701 |  Villanova
 782  Layla Davis               =  +1.45       91  |   +1.04  711 |   +0.41 1135 |   -5.40 1884 |  Northern Ariz.
 783  Marissa Gingrich          =  +1.45      114  |   +0.04 1481 |   +1.41  399 |  +15.54  503 |  NJIT
 784  Sinai Douglas             =  +1.44      229  |   +1.53  459 |   -0.09 1663 |   -1.63 1603 |  FGCU
 785  Key Roseby                =  +1.44      350  |   +1.80  359 |   -0.36 1968 |  +11.09  682 |  UCF
 786  Dominique Nesland         =  +1.44      177  |   +1.56  451 |   -0.12 1697 |   +0.45 1427 |  Montana
 787  Brooke Walker             =  +1.43      117  |   +0.68  962 |   +0.76  803 |  +18.73  400 |  Colorado
 788  Anne Bair                 =  +1.43      264  |   +1.03  719 |   +0.40 1146 |   +4.38 1100 |  George Washington
 789  Marie Outlay              =  +1.43      262  |   +0.90  796 |   +0.53 1017 |   +1.74 1322 |  Detroit Mercy
 790  Ivona Djikanovic          =  +1.43      254  |   +1.06  698 |   +0.37 1176 |   +5.51 1022 |  St. Bonaventure


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Cassidy Geddes            =  +1.43      225  |   -0.52 2023 |   +1.94  206 |   +6.46  951 |  William & Mary
 792  Raevin Washington         =  +1.43      248  |   +1.42  512 |   +0.01 1553 |   +9.97  738 |  Duquesne
 793  Saroiya Ajomale           =  +1.42      292  |   +1.33  561 |   +0.09 1476 |   +4.65 1085 |  Indiana St.
 794  Trystan James             =  +1.42      218  |   +1.72  391 |   -0.31 1905 |   +0.31 1448 |  UNLV
 795  Dani Ceseretti            =  +1.41      308  |   +1.82  355 |   -0.41 2014 |   +1.56 1334 |  Villanova
 796  Gift Ezekiel              =  +1.41      116  |   +1.03  714 |   +0.38 1166 |  +21.65  322 |  Iowa St.
 797  Meri Kanerva              =  +1.41      359  |   +0.56 1061 |   +0.85  731 |   +6.12  977 |  Xavier
 798  Caitlyn Martin            =  +1.40      145  |   -0.42 1932 |   +1.82  243 |  +11.43  663 |  Fordham
 799  Keslyn Secrist            =  +1.40      280  |   +1.64  432 |   -0.24 1830 |   +9.29  786 |  Murray St.
 800  Sammie Wagner             =  +1.40      260  |   +2.00  294 |   -0.61 2196 |   +5.39 1030 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  La'Nya Foster             =  +1.40      259  |   +2.25  231 |   -0.86 2413 |   +9.28  788 |  Georgia Tech
 802  Jailynn Brill             =  +1.39      207  |   +0.44 1146 |   +0.95  652 |   +0.69 1408 |  East Texas A&M
 803  Rayna Williams            =  +1.39      152  |   -0.79 2277 |   +2.18  129 |   -3.00 1701 |  A&M-Corpus Christi
 804  Paris Gilmore             =  +1.39      105  |   +0.68  964 |   +0.71  849 |   +8.05  855 |  Marshall
 805  Lilly Taulelei            =  +1.38      160  |   +0.65  986 |   +0.73  836 |  +15.77  494 |  Rice
 806  Xamiya Walton             =  +1.38      180  |   +1.33  559 |   +0.05 1507 |   +5.28 1039 |  Northwestern
 807  Hadley Thul               =  +1.38      230  |   +2.16  253 |   -0.78 2347 |   +0.74 1402 |  South Dakota St.
 808  Candace Kpetikou          =  +1.38      313  |   +0.91  782 |   +0.47 1083 |  +11.45  661 |  UCF
 809  Tish Blackwood            =  +1.38      159  |   -0.31 1814 |   +1.69  302 |  +12.98  606 |  Austin Peay
 810  Ava Miles                 =  +1.38      129  |   +1.04  710 |   +0.34 1206 |  +28.94  146 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  McKenna Johnson           =  +1.38      222  |   +1.37  528 |   +0.00 1559 |   +4.32 1104 |  Green Bay
 812  Maddy Potts               =  +1.38      174  |   +0.22 1317 |   +1.16  536 |   -1.80 1612 |  Saint Joseph's
 813  Martina Boba              =  +1.38      195  |   +0.62 1016 |   +0.76  805 |  +11.44  662 |  Bryant
 814  Bri Robinson              =  +1.37      194  |   +0.77  881 |   +0.60  951 |  +10.86  697 |  South Dakota
 815  Kamie Ellis               =  +1.37      138  |   +1.45  501 |   -0.08 1655 |   +5.83  999 |  Ohio
 816  Dee Alexander             =  +1.36      208  |   +1.45  499 |   -0.10 1667 |   +7.29  908 |  Cincinnati
 817  Ni'Kiah Chesterfield      =  +1.34      192  |   +1.19  620 |   +0.15 1402 |   +7.10  917 |  Marshall
 818  Arianna Roberson          =  +1.34      156  |   +0.70  943 |   +0.64  911 |  +12.92  609 |  Duke
 819  Olivia Downs              =  +1.34      232  |   +0.55 1074 |   +0.79  780 |   +7.55  888 |  South Dakota
 820  Carmen Morales Romero     =  +1.33      175  |   +1.52  467 |   -0.18 1771 |  +11.74  651 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Loghan Johnson            =  +1.33      171  |   +0.64 1000 |   +0.69  861 |  +12.74  615 |  UNCW
 822  Paulina Hernandez         =  +1.33      191  |   +1.06  701 |   +0.27 1266 |   +4.65 1086 |  Youngstown St.
 823  McKenna Murphy            =  +1.33      283  |   +1.25  595 |   +0.07 1489 |  +13.03  599 |  Colorado St.
 824  Sara Mangan               =  +1.32      220  |   +1.61  439 |   -0.29 1886 |   +9.83  747 |  Portland
 825  Taylor Henderson          =  +1.32      294  |   +1.98  302 |   -0.66 2239 |   +5.98  986 |  Purdue
 826  Syvannah Dawson           =  +1.32      178  |   +1.00  737 |   +0.32 1223 |  +13.93  562 |  St. John's (NY)
 827  Jada Kendrick             =  +1.32      183  |   -0.57 2076 |   +1.89  220 |   +5.62 1013 |  Howard
 828  Michelle Ugwah            =  +1.32      161  |   -0.05 1556 |   +1.37  426 |   +5.83 1001 |  Eastern Ky.
 829  De'Naya Rippey            =  +1.32      204  |   +1.65  425 |   -0.34 1945 |  +10.39  721 |  Duquesne
 830  Destiny Bynum-Johnson     =  +1.31      236  |   +1.00  734 |   +0.31 1232 |   +0.20 1453 |  Howard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Kendall Hendrix           =  +1.31      210  |   +0.18 1353 |   +1.14  549 |   -1.84 1617 |  Loyola Chicago
 832  Adriana Robles            =  +1.31      220  |   +0.70  944 |   +0.61  943 |   +1.22 1361 |  UTSA
 833  McKinley Willardson       =  +1.31      188  |   -0.84 2317 |   +2.15  137 |   +9.63  760 |  California Baptist
 834  Trinity Moore             =  +1.30      257  |   +0.57 1052 |   +0.73  832 |   +7.68  880 |  James Madison
 835  Louis Volker              =  +1.30      333  |   +1.92  320 |   -0.62 2209 |  +10.44  717 |  DePaul
 836  Lauren Bailey             =  +1.30      128  |   +0.04 1473 |   +1.25  479 |  +17.54  436 |  Furman
 837  Shelley Duchemin          =  +1.30      167  |   -0.06 1568 |   +1.36  431 |   +2.16 1290 |  Seattle U
 838  Kennedy Umeh              =  +1.29       94  |   +0.10 1415 |   +1.19  510 |   +3.48 1174 |  Stanford
 839  Kinley Lewis              =  +1.29      156  |   -0.08 1584 |   +1.37  423 |   +9.61  763 |  James Madison
 840  Aubrey Shaw               =  +1.29      173  |   +0.03 1489 |   +1.26  474 |   +6.49  948 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Grace Slaughter           =  +1.29      366  |   +2.14  260 |   -0.85 2408 |   +9.59  764 |  Missouri
 842  Addie Biel                =  +1.28      153  |   +1.05  705 |   +0.23 1309 |   +4.77 1078 |  App State
 843  Taija Sta. Maria          =  +1.28      262  |   -0.28 1782 |   +1.56  337 |   +3.04 1211 |  Pepperdine
 844  Carmen Richardson         =  +1.28      211  |   -1.35 2669 |   +2.64   65 |   +5.01 1057 |  ETSU
 845  Karina Gordon             =  +1.28      194  |   +0.92  774 |   +0.36 1185 |   +1.62 1330 |  FGCU
 846  Eva Agba                  =  +1.28      245  |   +0.83  837 |   +0.45 1097 |   +9.36  781 |  New Mexico St.
 847  Lucía Martínez López      =  +1.28      160  |   +0.68  956 |   +0.60  958 |  +15.64  500 |  Miami (OH)
 848  Viki Matulevicius         =  +1.28      133  |   +0.69  949 |   +0.58  968 |   +3.01 1215 |  Towson
 849  Ashleigh Battle           =  +1.28      200  |   -0.26 1767 |   +1.54  347 |   -7.43 2038 |  Charleston So.
 850  Elina Aarnisalo           =  +1.27      183  |   +1.50  473 |   -0.23 1823 |  +13.19  594 |  UCLA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Asha Sra                  =  +1.27      167  |   -0.62 2122 |   +1.90  217 |  +19.41  382 |  Tulane
 852  Devin Cosgriff            =  +1.27       82  |   +0.98  745 |   +0.29 1253 |  +35.07   67 |  Michigan
 853  Emily Robinson            =  +1.27      378  |   +1.28  580 |   -0.01 1578 |  +11.28  668 |  Arkansas
 854  Jocelyn Schiller          =  +1.26      207  |   +0.71  932 |   +0.55 1000 |   +1.47 1344 |  North Dakota St.
 855  Maggie Hutka              =  +1.26      204  |   +0.38 1184 |   +0.88  702 |   +5.25 1041 |  Idaho St.
 856  Torin Rogers              =  +1.26      218  |   -0.15 1650 |   +1.41  398 |   +0.33 1443 |  App State
 857  Kylie Ray                 =  +1.26      340  |   +1.43  506 |   -0.18 1761 |   +4.24 1114 |  San Diego
 858  Courtenay Lee             =  +1.25      103  |   +0.07 1447 |   +1.18  523 |   -7.53 2047 |  Southeast Mo. St.
 859  Anna Liepina              =  +1.25      135  |   +0.91  783 |   +0.34 1204 |  +23.27  276 |  Miami (FL)
 860  Lynn Peters               =  +1.25      103  |   +1.03  715 |   +0.21 1328 |   +5.88  995 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Natalie Picton            =  +1.25      323  |   -0.09 1590 |   +1.34  438 |   +6.69  938 |  Sacramento St.
 862  Amanda Muse               =  +1.25       88  |   +0.55 1065 |   +0.69  864 |  +21.59  324 |  UCLA
 863  Stella Lockhart           =  +1.24      124  |   +0.73  915 |   +0.51 1036 |   +9.79  751 |  Georgetown
 864  Emilie Bessell            =  +1.24      232  |   +0.81  855 |   +0.43 1121 |   +5.43 1027 |  Davidson
 865  McKynnlie Dalan           =  +1.24      171  |   +0.35 1211 |   +0.89  693 |   +6.12  978 |  Gonzaga
 866  Amandine Amorich          =  +1.24      201  |   -0.42 1928 |   +1.65  311 |   +3.66 1163 |  Loyola Maryland
 867  Elena Alvarez Castellanos =  +1.23      240  |   +0.18 1340 |   +1.05  601 |   +3.29 1191 |  Davidson
 868  Jasmyn Lott               =  +1.23      283  |   +0.85  821 |   +0.38 1162 |   -1.03 1558 |  UNLV
 869  Keiara Curtis             =  +1.23      158  |   +0.49 1110 |   +0.74  820 |   +1.11 1370 |  New Mexico
 870  Gerda Raulusaityte        =  +1.23      215  |   +0.56 1056 |   +0.66  887 |   +3.49 1173 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Jessica Petrie            =  +1.22      188  |   +0.46 1124 |   +0.76  799 |  +15.67  498 |  Indiana
 872  Ella Johnson              =  +1.22      140  |   -0.28 1777 |   +1.50  366 |   +1.53 1336 |  Montana St.
 873  Claudia Acin              =  +1.22      113  |   +1.92  318 |   -0.70 2287 |   +2.47 1257 |  Liberty
 874  Zara Russell              =  +1.22      164  |   +1.00  736 |   +0.22 1325 |  +16.88  458 |  California
 875  Natalia Martinez          =  +1.22      354  |   +0.44 1145 |   +0.78  786 |   +3.53 1171 |  San Diego St.
 876  London Caldwell           =  +1.21      142  |   +1.09  667 |   +0.12 1433 |   +4.32 1105 |  Delaware
 877  Hodaya Kabada             =  +1.21      119  |   +0.64  994 |   +0.57  986 |   +4.12 1127 |  CSUN
 878  Amber Bullard             =  +1.21      222  |   +0.36 1193 |   +0.84  737 |   +5.51 1021 |  Cincinnati
 879  Ashlyn Rean               =  +1.21      198  |   +0.56 1058 |   +0.64  906 |  +12.54  624 |  Fresno St.
 880  Kayla Cooper              =  +1.21      354  |   +1.08  678 |   +0.12 1432 |   +7.39  898 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Talayah Walker            =  +1.20      323  |   +1.31  568 |   -0.11 1683 |   +4.81 1074 |  Georgia Tech
 882  Jasleen Green             =  +1.20      254  |   +1.97  305 |   -0.77 2343 |   +4.06 1133 |  Arizona
 883  Sienna Wolfe              =  +1.20      143  |   +1.65  429 |   -0.45 2045 |   +2.79 1228 |  Wofford
 884  Brooke Carlson            =  +1.20      131  |   +0.94  766 |   +0.26 1283 |  +21.38  330 |  Washington
 885  Aniss Tagayi              =  +1.20      253  |   +0.93  772 |   +0.27 1267 |   -2.34 1655 |  Ball St.
 886  Lyriq Mastin              =  +1.20      174  |   +0.06 1458 |   +1.14  547 |   +2.29 1274 |  Tennessee Tech
 887  Yohana Fami               =  +1.20      133  |   -0.37 1877 |   +1.57  334 |  +16.64  465 |  St. John's (NY)
 888  Nasi Simmons              =  +1.19      162  |   +0.46 1127 |   +0.74  823 |   +7.12  916 |  Columbia
 889  Kynnedi Davis             =  +1.19      266  |   +1.37  534 |   -0.17 1759 |   +7.58  887 |  Southern Ill.
 890  Grace McDonough           =  +1.19      254  |   +0.89  801 |   +0.30 1243 |   +8.71  822 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Grace Ndubueze            =  +1.19      105  |   -0.34 1843 |   +1.53  355 |  +21.32  332 |  Mississippi St.
 892  Keira Lindemans           =  +1.18      107  |   +1.21  612 |   -0.03 1598 |   +5.23 1043 |  Oregon St.
 893  Laylah Reese              =  +1.17      232  |   -0.21 1707 |   +1.39  412 |   -2.59 1672 |  Central Ark.
 894  Marta Guilera             =  +1.17      178  |   -0.01 1527 |   +1.18  524 |   +0.36 1441 |  Winthrop
 895  E'Marriha Johnson         =  +1.16      127  |   +1.40  518 |   -0.23 1825 |  +13.54  580 |  Louisiana Tech
 896  Atlee Vanesko             =  +1.16       98  |   +0.90  791 |   +0.26 1279 |  +26.59  201 |  Ohio St.
 897  Maliyah Meeks             =  +1.16      126  |   +0.67  968 |   +0.48 1072 |   -0.49 1507 |  Troy
 898  Amiya Moses               =  +1.16      183  |   +0.38 1180 |   +0.77  788 |   -2.61 1675 |  La Salle
 899  Kam Herring               =  +1.16       92  |   +1.12  652 |   +0.03 1532 |   +9.65  758 |  Marquette
 900  Tessa Grady               =  +1.16      231  |   +1.52  463 |   -0.37 1979 |   +1.92 1308 |  Coastal Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Trynce Taylor             =  +1.15      188  |   -0.97 2415 |   +2.12  149 |  +11.01  685 |  James Madison
 902  Jordana Codio             =  +1.15      189  |   +0.27 1277 |   +0.88  701 |  +14.44  543 |  Georgia
 903  Oshauna Holland           =  +1.15      241  |   +1.90  326 |   -0.75 2329 |   +8.78  818 |  Wake Forest
 904  Ella Trinkaus             =  +1.15      159  |   +0.07 1445 |   +1.07  582 |   +6.12  979 |  St. Bonaventure
 905  Kailyn Gilbert            =  +1.15      353  |   +0.07 1448 |   +1.07  578 |  +12.18  634 |  Texas A&M
 906  Emmie Streams-Stevens     =  +1.14      204  |   +1.05  707 |   +0.10 1468 |   -3.08 1710 |  Maine
 907  Rylie Hite                =  +1.14      185  |   +1.27  583 |   -0.13 1718 |   -2.01 1632 |  East Carolina
 908  Ava Leroux                =  +1.14      203  |   +1.08  675 |   +0.05 1504 |   +4.33 1103 |  Robert Morris
 909  Summer Yancy              =  +1.14      335  |   +0.31 1243 |   +0.83  750 |   +4.87 1065 |  George Mason
 910  Imani Lester              =  +1.14      183  |   -0.31 1813 |   +1.44  384 |  +15.85  491 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Gabriella Kelley          =  +1.13      127  |   +0.63 1007 |   +0.50 1047 |   +9.54  765 |  Penn
 912  Kate Novik                =  +1.13      256  |   +0.17 1355 |   +0.96  644 |  +10.43  719 |  South Fla.
 913  Jahda Denis               =  +1.13      346  |   +1.68  415 |   -0.55 2149 |   +7.02  920 |  Saint Louis
 914  Stephanie Okechukwu       =  +1.13      160  |   -0.21 1699 |   +1.34  443 |  +15.70  496 |  Texas Tech
 915  Erica Finney              =  +1.13      156  |   +1.49  486 |   -0.36 1960 |   +9.00  806 |  LMU (CA)
 916  Tierney Madigan           =  +1.12      295  |   +1.81  357 |   -0.68 2263 |   -3.02 1703 |  Milwaukee
 917  Ashlynn Brooke            =  +1.12      191  |   +0.95  763 |   +0.17 1372 |   +1.93 1307 |  NIU
 918  Gabbie Grooms             =  +1.12      197  |   +0.73  918 |   +0.39 1152 |  +10.97  686 |  Chattanooga
 919  Nohealani Stores          =  +1.12       92  |   -0.10 1591 |   +1.22  498 |  +11.65  655 |  UC Irvine
 920  Grace Mbugua              =  +1.12      123  |   +0.71  935 |   +0.41 1139 |  +27.13  183 |  Louisville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Maren Westin              =  +1.12      126  |   +0.44 1139 |   +0.68  875 |   +7.77  873 |  Green Bay
 922  Emma Leon                 =  +1.12      108  |   +0.99  741 |   +0.13 1421 |   +3.43 1180 |  Liberty
 923  Hannah Kohn               =  +1.12      313  |   +1.08  686 |   +0.04 1519 |  +10.08  733 |  South Fla.
 924  Kendall Carruthers        =  +1.12      222  |   +0.04 1476 |   +1.07  575 |   +0.99 1382 |  Toledo
 925  Camryn Collins            =  +1.11      216  |   +0.58 1039 |   +0.53 1011 |   +4.45 1096 |  Northeastern
 926  Ava Schmidt               =  +1.11      109  |   +0.58 1038 |   +0.53 1014 |  +16.43  470 |  Santa Clara
 927  Mikayla Werner            =  +1.11      188  |   -0.73 2230 |   +1.84  238 |   +5.28 1038 |  St. Thomas (MN)
 928  Teryn Gardner             =  +1.11      293  |   +2.24  234 |   -1.13 2627 |   +3.02 1214 |  Gonzaga
 929  Kaliyah Sain              =  +1.11      303  |   +1.08  681 |   +0.03 1539 |   -3.97 1777 |  Maine
 930  Katie Reed                =  +1.11      146  |   +0.89  802 |   +0.22 1321 |  +13.46  585 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Lilah Moore               =  +1.11      120  |   +0.03 1490 |   +1.08  573 |   +0.37 1440 |  Northern Colo.
 932  Ellie McDermid            =  +1.10      352  |   +0.04 1479 |   +1.07  585 |   +1.04 1378 |  Bradley
 933  Alexis Cortez             =  +1.10      301  |   +0.86  817 |   +0.24 1300 |   +4.59 1089 |  Air Force
 934  Sophia Gregory            =  +1.10      200  |   -0.70 2197 |   +1.79  254 |   -0.60 1521 |  Liberty
 935  Jade Jones                =  +1.10      255  |   -0.51 2019 |   +1.61  322 |   +6.26  968 |  Cincinnati
 936  Kristen McMillan          =  +1.10      237  |   +0.35 1204 |   +0.75  813 |   +5.56 1017 |  Indiana St.
 937  Reyleigh Hess             =  +1.10      228  |   +0.86  814 |   +0.23 1310 |  +10.09  732 |  California Baptist
 938  Praise Egharevba          =  +1.10      117  |   +0.55 1069 |   +0.55 1001 |   +5.87  997 |  UTSA
 939  Amiyah Reynolds           =  +1.10      128  |   +0.77  880 |   +0.32 1222 |   +2.41 1264 |  UT Arlington
 940  Chloe Dix                 =  +1.10      142  |   +1.00  733 |   +0.09 1472 |   +5.68 1010 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Tessa Liggio              =  +1.10      267  |   +1.39  520 |   -0.29 1890 |   +2.51 1253 |  Bucknell
 942  Alyssa Koerkenmeier       =  +1.10      270  |   -0.02 1537 |   +1.11  556 |   +7.76  875 |  Saint Louis
 943  Heloisa Carrera           =  +1.09      213  |   +0.29 1261 |   +0.81  772 |  +21.75  314 |  Arizona St.
 944  Theresa Hagans            =  +1.09      401  |   -0.12 1621 |   +1.21  503 |   +5.80 1003 |  SMU
 945  Olivia Johnston           =  +1.09      217  |   -0.11 1614 |   +1.20  504 |   -0.92 1543 |  Lehigh
 946  Quanirah Montague         =  +1.09      191  |   +0.24 1301 |   +0.85  733 |   +8.01  860 |  Auburn
 947  Amelia Pfeiffer           =  +1.09      125  |   +0.36 1192 |   +0.72  842 |   +6.29  966 |  Tennessee Tech
 948  Zyanna Walker             =  +1.08      249  |   +0.10 1417 |   +0.98  631 |  +12.47  626 |  Colorado
 949  Ayala Oren                =  +1.08      327  |   +0.67  966 |   +0.40 1148 |   +8.35  837 |  Duquesne
 950  Brooke McLeod             =  +1.08      249  |   -0.10 1593 |   +1.17  527 |   +2.30 1273 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Izzie Harms               =  +1.07       89  |   -0.15 1644 |   +1.22  496 |  +11.24  671 |  Boise St.
 952  Trinity Holsinger         =  +1.07       94  |   +1.23  603 |   -0.16 1743 |   +5.93  991 |  Liberty
 953  Raiane Dos Santos         =  +1.06      158  |   +0.83  842 |   +0.24 1303 |   +4.87 1064 |  Stony Brook
 954  Kobe Johnson              =  +1.06      112  |   +0.69  951 |   +0.37 1174 |   +5.45 1025 |  UTEP
 955  Elli Guiney               =  +1.06      310  |   -0.34 1841 |   +1.39  409 |   +1.36 1352 |  Pepperdine
 956  Bergan Kinnebrew          =  +1.05      221  |   +0.48 1116 |   +0.57  982 |   -1.45 1591 |  UNLV
 957  Elyn Bowers               =  +1.04      270  |   +1.72  390 |   -0.68 2264 |   +2.66 1240 |  Eastern Wash.
 958  Eleonora Villa            =  +1.04      301  |   -0.03 1545 |   +1.07  577 |   -4.43 1809 |  Washington St.
 959  Noa Morro                 =  +1.04      149  |   -0.33 1839 |   +1.37  422 |  +32.71   95 |  LSU
 960  Tiara Bellamy             =  +1.04      211  |   +0.44 1140 |   +0.60  960 |  +10.11  730 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Teagan Mallegni           =  +1.04      261  |   +0.66  983 |   +0.38 1169 |  +11.88  648 |  Wisconsin
 962  Shannon Blacher           =  +1.03      210  |   +0.10 1411 |   +0.93  664 |   -9.49 2190 |  Southern Ind.
 963  Kaitlin Cassidy           =  +1.03      175  |   +0.96  758 |   +0.08 1485 |   -2.06 1639 |  SIUE
 964  Jaida Civil               =  +1.03      236  |   +0.14 1380 |   +0.89  697 |  +16.71  463 |  Ole Miss
 965  Nile Muguira Orbe         =  +1.03      108  |   +0.25 1287 |   +0.78  787 |   +2.65 1241 |  Western Mich.
 966  Izzy Sullivan             =  +1.03      133  |   +0.55 1071 |   +0.48 1077 |   -3.05 1706 |  Nevada
 967  Ines Garcia Monje         =  +1.03      145  |   +0.28 1264 |   +0.74  815 |   +5.43 1028 |  Davidson
 968  Nicole Torresani          =  +1.03      328  |   +0.14 1381 |   +0.89  699 |   +7.85  871 |  VCU
 969  Aspen Caldwell            =  +1.02      314  |   +0.32 1232 |   +0.71  851 |   +4.31 1107 |  Idaho St.
 970  Haven Ford                =  +1.02      288  |   +2.21  242 |   -1.19 2662 |   +7.63  884 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Terrayah McCoy            =  +1.02      197  |   +1.77  373 |   -0.75 2330 |   -2.08 1641 |  East Texas A&M
 972  Aima Ofunrein             =  +1.01      246  |   +1.31  567 |   -0.30 1898 |   +1.34 1354 |  Brown
 973  Anaiah Jenkins            =  +1.01      118  |   +0.06 1459 |   +0.95  654 |   +2.03 1298 |  Radford
 974  Caitlin Staley            =  +1.01      116  |   +1.14  644 |   -0.13 1706 |  +30.34  122 |  Alabama
 975  Aimee Michel              =  +1.01      304  |   +0.72  923 |   +0.28 1257 |   +7.65  881 |  New Mexico St.
 976  Kayla Mount               =  +1.01      158  |   +0.84  828 |   +0.16 1383 |  +11.34  665 |  Western Caro.
 977  Angela Williams           =  +1.00      220  |   +0.67  965 |   +0.33 1216 |   +8.49  832 |  UMBC
 978  Alayna Rocco              =  +1.00      151  |   +0.30 1253 |   +0.71  850 |   +5.36 1035 |  Harvard
 979  Rieyan DeSouze            =  +1.00      154  |   +0.09 1430 |   +0.91  677 |  +14.72  528 |  Texas A&M
 980  Nastja Claessens          =  +1.00      417  |   -0.39 1901 |   +1.40  407 |  +12.99  605 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Vanessa Harris            =  +1.00      289  |   +0.32 1233 |   +0.68  870 |   +4.83 1069 |  Florida
 982  Lauren Jacobs             =  +1.00      146  |   +0.34 1219 |   +0.66  884 |  +19.83  372 |  Ole Miss
 983  Brooke Wilson             =  +1.00      235  |   -0.02 1539 |   +1.02  613 |   +3.64 1166 |  Army West Point
 984  Olivia Schmitt            =  +1.00       97  |   +0.27 1274 |   +0.72  840 |  +17.95  424 |  Syracuse
 985  Jayden McBride            =  +0.99      144  |   +1.12  650 |   -0.13 1709 |   +3.06 1209 |  App State
 986  Francie Morris            =  +0.99      212  |   +0.26 1279 |   +0.73  834 |   -5.83 1920 |  Samford
 987  Anala Nelson              =  +0.99      251  |   +0.16 1364 |   +0.83  747 |   +4.65 1084 |  ETSU
 988  Naomy Zonzon-Huyghe       =  +0.99      174  |   -0.41 1925 |   +1.40  401 |   +8.32  838 |  UC Santa Barbara
 989  Ashleigh Connor           =  +0.99      287  |   +0.64  997 |   +0.35 1196 |  +12.49  625 |  Iowa St.
 990  Edie Clarke               =  +0.99      224  |   -0.55 2061 |   +1.54  346 |  +13.47  584 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Jada Hunter               =  +0.98      193  |   -0.46 1960 |   +1.45  381 |   +9.93  740 |  Fresno St.
 992  Ava Andrews               =  +0.98      224  |   +0.79  873 |   +0.19 1351 |   +0.17 1456 |  Delaware
 993  J'Niya Weaver             =  +0.98      167  |   +1.20  618 |   -0.21 1804 |   -1.41 1589 |  Jacksonville
 994  Xiao Zhang                =  +0.98      157  |   +0.45 1131 |   +0.53 1013 |  +15.00  516 |  Iowa St.
 995  Monet Dance               =  +0.98      175  |   +0.33 1225 |   +0.65  897 |   +6.24  970 |  William & Mary
 996  Tahira Muhammad           =  +0.98      141  |   +0.75  901 |   +0.23 1313 |   +6.97  925 |  Dartmouth
 997  Lydia Ledford             =  +0.98      181  |   -0.75 2238 |   +1.72  291 |  +10.91  693 |  Chattanooga
 998  Nataliyah Gray            =  +0.98      170  |   -0.10 1596 |   +1.07  581 |  +17.25  446 |  Tulane
 999  Sara Caetano              =  +0.97      214  |   +1.12  655 |   -0.15 1732 |   +3.69 1159 |  Bowling Green
1000  Princess Okafor Nweze     =  +0.97      142  |   +0.64 1003 |   +0.33 1210 |   +0.80 1393 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Julia Coleman             =  +0.97      257  |   +1.61  440 |   -0.64 2221 |   +8.00  861 |  UIC
1002  Jada Gay                  =  +0.97      170  |   -0.22 1715 |   +1.19  513 |  +10.96  687 |  Southern Miss.
1003  Gabby White               =  +0.97      224  |   +1.01  728 |   -0.05 1619 |  +10.66  708 |  North Carolina
1004  Gina Nikola Pirjak        =  +0.97      223  |   -0.60 2112 |   +1.57  336 |  +15.63  501 |  Tulsa
1005  Asha Nightingale          =  +0.97      130  |   +0.42 1156 |   +0.54 1005 |   +6.63  939 |  Davidson
1006  Amaia Jackson             =  +0.96       91  |   +1.19  622 |   -0.22 1814 |  +20.61  353 |  Clemson
1007  Jalayah Ingram            =  +0.96      154  |   +1.23  600 |   -0.28 1868 |  +14.38  549 |  Texas Tech
1008  Abby Tuttle               =  +0.96      243  |   +0.92  775 |   +0.04 1524 |  -11.86 2338 |  UNI
1009  Jazzy Wilkerson           =  +0.95      193  |   -0.40 1910 |   +1.35  432 |   +5.09 1049 |  Idaho St.
1010  Lana McCarthy             =  +0.95      146  |   +0.08 1440 |   +0.88  710 |   +7.52  890 |  Fairfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Believe Tshibangu         =  +0.95      169  |   +0.51 1094 |   +0.44 1113 |   -7.52 2045 |  Eastern Mich.
1012  Spela Brecelj             =  +0.95      267  |   +0.74  908 |   +0.21 1333 |   +9.18  796 |  California Baptist
1013  Evyn Carrier              =  +0.94      143  |   +1.17  630 |   -0.23 1819 |   +9.87  743 |  UIC
1014  Sydney Bass               =  +0.94      199  |   +0.10 1408 |   +0.84  739 |   +3.09 1207 |  Loyola Maryland
1015  Kennedy Henry             =  +0.94      358  |   +1.91  324 |   -0.97 2515 |   -0.56 1516 |  Villanova
1016  Vivian Iwuchukwu          =  +0.93      269  |   +1.38  523 |   -0.45 2049 |   +3.93 1139 |  Florida
1017  Kennedy Langham           =  +0.93      106  |   -0.41 1918 |   +1.34  442 |   +3.03 1213 |  Southern Miss.
1018  Hayven Smith              =  +0.93      191  |   +1.25  596 |   -0.32 1930 |   +3.14 1205 |  Western Ky.
1019  Brianna Mead              =  +0.93      189  |   +0.90  790 |   +0.03 1543 |   +1.12 1369 |  North Florida
1020  Gabriela Escorial Ferrero =  +0.92      145  |   +0.18 1350 |   +0.75  812 |   +4.66 1083 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Sela Klein                =  +0.92       83  |   +0.19 1334 |   +0.73  831 |   +3.66 1162 |  Brown
1022  Ella Ryan                 =  +0.92      128  |   -0.15 1653 |   +1.08  572 |  +23.01  286 |  Arizona St.
1023  Piper Engelby             =  +0.92      292  |   -0.25 1750 |   +1.17  529 |   +5.73 1007 |  NJIT
1024  Regan Williams            =  +0.92      144  |   +0.72  928 |   +0.20 1345 |   +8.13  848 |  Kansas
1025  Stella Szabo              =  +0.91      169  |   +1.19  619 |   -0.28 1876 |   -5.30 1874 |  Pacific
1026  Sofia Munoz               =  +0.91      141  |   +1.12  653 |   -0.21 1805 |  +11.10  681 |  Georgia Tech
1027  Deniya Prawl              =  +0.91      127  |   -0.36 1862 |   +1.27  472 |  +22.91  288 |  Louisville
1028  Daniele Paunksnyte        =  +0.90      341  |   +0.64 1001 |   +0.26 1278 |   +3.78 1150 |  Boston College
1029  Cerina Rolle              =  +0.90      294  |   +0.95  759 |   -0.05 1625 |   -1.11 1568 |  FGCU
1030  Alicia Mitchell           =  +0.90      100  |   +0.70  945 |   +0.20 1348 |   +8.85  813 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Nicole Ogun               =  +0.90      255  |   +0.23 1304 |   +0.66  890 |   -9.09 2165 |  Utah St.
1032  Maria Konstantinidou      =  +0.89      100  |   +0.30 1252 |   +0.60  957 |   +5.87  996 |  San Diego St.
1033  Heidur Karlsdottir        =  +0.89      156  |   +0.82  845 |   +0.07 1493 |  +14.58  535 |  Colorado St.
1034  Idara Udo                 =  +0.89      197  |   +0.03 1493 |   +0.86  724 |   +0.27 1449 |  UTSA
1035  Kloe Froebe               =  +0.89      292  |   +1.09  668 |   -0.20 1795 |  +13.25  591 |  Colorado St.
1036  Casey Harter              =  +0.88      355  |   +2.05  287 |   -1.17 2653 |   +2.46 1259 |  Northwestern
1037  Kiera Pemberton           =  +0.88      244  |   +0.73  914 |   +0.15 1401 |   +5.72 1008 |  San Diego
1038  Ashley Redd               =  +0.88      208  |   -0.56 2065 |   +1.44  390 |   +1.61 1331 |  Binghamton
1039  Jadyn Atchison            =  +0.87      200  |   +1.42  513 |   -0.54 2142 |   -1.23 1578 |  App State
1040  Reganne Reardon           =  +0.87      215  |   +1.02  725 |   -0.15 1729 |   +2.71 1238 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Joanie Quinn              =  +0.87      237  |   +0.31 1238 |   +0.56  994 |   -5.20 1863 |  La Salle
1042  Caterina Piatti           =  +0.87      297  |   +1.34  553 |   -0.47 2068 |   +8.10  849 |  Virginia
1043  Haeli Tart                =  +0.87      108  |   -0.18 1675 |   +1.05  603 |   +8.82  815 |  Southern Ill.
1044  Miriley Simon             =  +0.87      160  |   +0.89  803 |   -0.02 1585 |   +1.21 1363 |  North Dakota St.
1045  Kate Wernli               =  +0.87      191  |   +0.84  826 |   +0.02 1544 |   -0.99 1551 |  New Mexico
1046  Courtney Smith            =  +0.87      156  |   +1.01  730 |   -0.15 1728 |   -5.17 1860 |  Morehead St.
1047  Madison Howard            =  +0.86      185  |   +1.14  642 |   -0.28 1874 |   +9.08  801 |  Syracuse
1048  Sofia Alonso              =  +0.86      318  |   +1.94  314 |   -1.08 2591 |   +8.02  857 |  California Baptist
1049  Delilah Soltys            =  +0.86      253  |   -0.33 1838 |   +1.19  509 |   +6.50  946 |  James Madison
1050  Justice Tramble           =  +0.85      184  |   +1.38  524 |   -0.52 2118 |   +4.86 1066 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Mauriana Hashemian-Orr    =  +0.85       90  |   +0.22 1315 |   +0.63  922 |  +14.03  559 |  UC Santa Barbara
1052  Jenna Lawrence            =  +0.85       89  |   +0.87  813 |   -0.01 1577 |  +18.39  410 |  Clemson
1053  Hilary Behrens            =  +0.85       95  |   +1.38  522 |   -0.53 2131 |   +3.37 1185 |  South Dakota St.
1054  Tamya Smith               =  +0.85      197  |   +1.75  382 |   -0.90 2445 |   +1.22 1362 |  Memphis
1055  Krista Lukasevica         =  +0.85      160  |   +0.24 1298 |   +0.60  953 |   +4.86 1067 |  UTEP
1056  Jelena Bulajic            =  +0.85      312  |   +1.10  665 |   -0.25 1838 |   +5.90  993 |  Purdue
1057  Vivien Nejašmić           =  +0.85      211  |   -0.59 2097 |   +1.43  392 |   -2.38 1657 |  La Salle
1058  Stella Sakalas            =  +0.84      101  |   +1.57  445 |   -0.73 2314 |  +18.28  415 |  BYU
1059  Shakira Gresham           =  +0.84      156  |   -0.22 1713 |   +1.05  599 |   -2.19 1643 |  Longwood
1060  Kate Amelotte             =  +0.83      134  |   -0.63 2132 |   +1.47  375 |   +3.70 1158 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Maggie Taylor             =  +0.83      104  |   +0.40 1172 |   +0.43 1115 |   -3.08 1708 |  Drake
1062  Anna Gooden               =  +0.83      210  |   +0.23 1311 |   +0.60  954 |   +9.20  794 |  Kansas
1063  Ashley Singhateh          =  +0.83      314  |   +0.80  867 |   +0.03 1535 |   +1.80 1318 |  Indiana St.
1064  Pien Steenbergen          =  +0.83      156  |   -0.03 1540 |   +0.85  726 |  +11.27  669 |  Texas A&M
1065  CJ Latta                  =  +0.82      173  |   +0.97  749 |   -0.15 1740 |   +3.47 1175 |  Boise St.
1066  Naya Ojukwu               =  +0.82      133  |   +0.70  946 |   +0.12 1440 |  +16.13  479 |  California
1067  Alannah Nerocker          =  +0.82      140  |   -1.05 2465 |   +1.87  228 |   -0.46 1502 |  Bethune-Cookman
1068  Brianne Bailey            =  +0.81      100  |   +0.43 1148 |   +0.38 1168 |   -0.67 1526 |  Montana St.
1069  Amirah Anderson           =  +0.81      278  |   +1.79  364 |   -0.97 2517 |  +21.03  342 |  Alabama
1070  Amourie Porter            =  +0.81      268  |   +0.64  990 |   +0.16 1387 |   +8.03  856 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Janessa Kelley            =  +0.81      136  |   -0.02 1535 |   +0.82  756 |   -9.18 2176 |  Alabama A&M
1072  Tyonna Bailey             =  +0.80      333  |   +0.61 1020 |   +0.19 1357 |   +6.47  949 |  Saint Louis
1073  Shakara McCline           =  +0.80      211  |   -0.16 1654 |   +0.96  647 |   +8.25  844 |  Southern Ill.
1074  Sarah Owona               =  +0.80      224  |   +0.65  989 |   +0.16 1395 |   +8.89  810 |  Chattanooga
1075  Molly Ladwig              =  +0.80      159  |   +0.06 1454 |   +0.74  829 |   +8.51  831 |  Arizona
1076  Josie Agnew               =  +0.80      272  |   -0.39 1899 |   +1.19  511 |   +6.97  926 |  California Baptist
1077  Bella Hasan               =  +0.80      142  |   +0.74  905 |   +0.06 1503 |   +1.25 1359 |  Southern Utah
1078  Natalie Fox               =  +0.80      189  |   -0.69 2194 |   +1.49  368 |   +4.85 1068 |  William & Mary
1079  Jim'Miyah Branton         =  +0.80      187  |   -0.48 1987 |   +1.28  466 |   +9.91  741 |  Austin Peay
1080  Danae Powell              =  +0.79      207  |   -1.58 2808 |   +2.37   98 |   +8.59  829 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Tristen Taylor            =  +0.79      265  |   +0.49 1108 |   +0.31 1234 |   +6.84  931 |  Temple
1082  Jovi Lefotu               =  +0.79      208  |   -0.64 2137 |   +1.43  393 |   -3.46 1741 |  Hawaii
1083  Macy Spencer              =  +0.79      360  |   -0.37 1872 |   +1.16  535 |   +6.69  937 |  VCU
1084  Juliana Rodger            =  +0.78      166  |   +1.83  352 |   -1.05 2572 |   -1.93 1624 |  Morehead St.
1085  Brooke Winchester         =  +0.78      145  |   +0.42 1158 |   +0.36 1182 |   +1.36 1353 |  North Florida
1086  Kya Hurt                  =  +0.78      119  |   +1.09  666 |   -0.31 1913 |  +13.81  569 |  UCF
1087  Francesca Baldassarre     =  +0.78       84  |   +0.12 1399 |   +0.66  895 |  +24.46  251 |  Virginia Tech
1088  Marisa Frost              =  +0.77      215  |   +1.61  441 |   -0.83 2394 |   -0.48 1506 |  North Dakota St.
1089  Jessica Ajayi             =  +0.77      135  |   +0.73  910 |   +0.04 1525 |   +8.00  862 |  San Diego
1090  Tatum Woodson             =  +0.77      173  |   +0.00 1515 |   +0.77  793 |   -6.16 1945 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Kyra Anderson             =  +0.77      193  |   +0.79  871 |   -0.02 1589 |  +19.30  384 |  Texas St.
1092  Kyndal Graham             =  +0.77      141  |   +0.37 1188 |   +0.39 1153 |   +6.41  955 |  North Texas
1093  Kendall Perry             =  +0.76      119  |   -0.25 1748 |   +1.01  619 |  +12.11  637 |  Georgetown
1094  Angeliki Ziaka            =  +0.76      268  |   -0.39 1903 |   +1.16  537 |   +1.51 1339 |  UC Davis
1095  Reagan Wilson             =  +0.76      151  |   +0.68  963 |   +0.08 1480 |   +2.59 1247 |  Toledo
1096  Salma Khedr               =  +0.76      222  |   -0.43 1938 |   +1.19  514 |   +7.25  912 |  UIC
1097  Yakiya Milton             =  +0.75       89  |   +0.43 1150 |   +0.32 1226 |  +18.01  423 |  Clemson
1098  Tatum West                =  +0.75      201  |   +0.34 1215 |   +0.41 1141 |   -2.19 1644 |  Northern Colo.
1099  Savanna Creal             =  +0.75      212  |   +0.65  987 |   +0.10 1464 |   +1.91 1309 |  Vermont
1100  Belle Ratliff             =  +0.75      172  |   +0.39 1177 |   +0.36 1181 |   -0.23 1486 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  JaNyla Bush               =  +0.75      192  |   -0.99 2434 |   +1.74  280 |   +5.67 1011 |  Missouri St.
1102  Jayci Rath                =  +0.75      128  |   -0.32 1817 |   +1.06  590 |   +6.41  957 |  St. Thomas (MN)
1103  McKayla Hosley            =  +0.75      165  |   +0.69  955 |   +0.06 1499 |   -2.61 1674 |  Longwood
1104  Taylah Murtagh            =  +0.75      200  |   +0.10 1416 |   +0.65  903 |   -2.05 1636 |  Manhattan
1105  Lilli Onnela              =  +0.75      228  |   +0.22 1319 |   +0.53 1020 |   -1.84 1616 |  Davidson
1106  Melicia Nelson            =  +0.74      156  |   +0.24 1297 |   +0.50 1052 |   +0.76 1398 |  Southern Utah
1107  Peris Smith               =  +0.74      140  |   +0.09 1429 |   +0.65  898 |   -3.46 1740 |  Campbell
1108  Shadasia Brackens         =  +0.74      234  |   +0.71  934 |   +0.03 1540 |   -1.49 1595 |  Old Dominion
1109  Neleigh Gessert           =  +0.74      206  |   +0.60 1027 |   +0.14 1416 |   +1.53 1335 |  Creighton
1110  Kaemyn Bekemeier          =  +0.74      294  |   -0.70 2200 |   +1.44  389 |   +4.83 1070 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Amani Jenkins             =  +0.73       89  |   +0.16 1366 |   +0.57  983 |  +23.33  273 |  Virginia Tech
1112  Kayla Jones               =  +0.73      239  |   +0.45 1136 |   +0.28 1256 |   +8.60  828 |  LMU (CA)
1113  Mia Kalich                =  +0.73      209  |   +0.33 1222 |   +0.39 1154 |   +3.71 1157 |  Youngstown St.
1114  Payton Muma               =  +0.72      165  |   +1.34  555 |   -0.61 2199 |   -6.31 1952 |  Wyoming
1115  Ashna Tambe               =  +0.72       82  |   +0.35 1212 |   +0.38 1165 |   +8.20  846 |  Penn
1116  Allie Daniels             =  +0.72      196  |   +1.36  540 |   -0.64 2222 |   -8.79 2137 |  Wright St.
1117  J'Adore Young             =  +0.72      285  |   +1.12  658 |   -0.39 2000 |   -3.87 1769 |  Providence
1118  Mariyah Noel              =  +0.72      151  |   -0.70 2204 |   +1.42  396 |   +5.04 1055 |  Kansas
1119  Morgan Trigueiro          =  +0.72      145  |   +0.43 1151 |   +0.29 1254 |   +3.13 1206 |  Southern Utah
1120  Lia Anderson              =  +0.72      131  |   +0.31 1242 |   +0.41 1138 |   +6.41  958 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Brittany Harshaw          =  +0.72      275  |   +0.35 1208 |   +0.37 1173 |   +9.46  774 |  Kansas
1122  TeSani Green              =  +0.71       85  |   +0.13 1394 |   +0.58  971 |   -0.67 1525 |  Lamar University
1123  Reese Zemitis             =  +0.71      290  |   +0.90  795 |   -0.19 1777 |   +1.00 1381 |  Bucknell
1124  Claire Fraser             =  +0.71      278  |   +0.83  844 |   -0.12 1694 |   +0.75 1401 |  Seattle U
1125  Anyla Herbert             =  +0.71      261  |   +0.83  836 |   -0.13 1705 |   -0.07 1472 |  Iona
1126  Delaney White             =  +0.71      160  |   -0.40 1909 |   +1.10  563 |   +4.24 1115 |  UC Irvine
1127  Maria Burliga             =  +0.70      234  |   -0.53 2032 |   +1.23  493 |   +9.48  771 |  San Francisco
1128  Saniya Jackson            =  +0.70      182  |   +1.37  531 |   -0.67 2251 |   -7.60 2051 |  Troy
1129  Janae Kent                =  +0.70      285  |   +0.03 1488 |   +0.67  882 |  +10.58  714 |  Texas A&M
1130  Shamira Morton            =  +0.70      157  |   +1.42  511 |   -0.73 2304 |   -0.33 1496 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Nia Scott                 =  +0.70      242  |   -0.23 1731 |   +0.93  665 |   +8.73  821 |  Bryant
1132  Rebecca Osei-Owusu        =  +0.70      273  |   +0.50 1103 |   +0.20 1349 |   -7.94 2076 |  FDU
1133  Mia Broom                 =  +0.70      350  |   +0.50 1104 |   +0.20 1344 |   +4.09 1131 |  Columbia
1134  Emmah McAmis              =  +0.69      254  |   +1.11  659 |   -0.41 2020 |   +3.28 1192 |  ETSU
1135  Aniyah Ruddock            =  +0.69      170  |   +0.55 1066 |   +0.14 1415 |   +2.20 1283 |  Arkansas St.
1136  Shelby Bowman             =  +0.69      170  |   +0.69  954 |   +0.00 1558 |   -2.52 1668 |  Western Ill.
1137  Jordan Barnes             =  +0.69       96  |   +0.83  834 |   -0.15 1735 |   +5.53 1020 |  Rider
1138  Autumn McCall             =  +0.69      128  |   +0.00 1516 |   +0.68  873 |   +3.86 1145 |  St. Thomas (MN)
1139  Sanaa Tripp               =  +0.68      131  |   -0.14 1640 |   +0.82  755 |  +13.86  565 |  St. John's (NY)
1140  Olivia O'Meally           =  +0.68      115  |   -0.39 1893 |   +1.06  589 |   +6.92  929 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Shay Ijiwoye              =  +0.68      379  |   +0.84  824 |   -0.16 1750 |   -3.27 1717 |  Stanford
1142  Mya Kone                  =  +0.68      299  |   -0.80 2283 |   +1.48  372 |   +2.45 1261 |  Middle Tenn.
1143  Julia Corsentino          =  +0.68      186  |   +1.02  727 |   -0.34 1947 |   -1.05 1561 |  Marist
1144  Marta Moscarella          =  +0.68      142  |   +0.82  848 |   -0.14 1727 |   +8.40  836 |  Xavier
1145  Olivia Olson              =  +0.67      267  |   +0.32 1230 |   +0.35 1194 |   +1.68 1327 |  Marshall
1146  Tahys Da Silva            =  +0.67      238  |   -0.38 1882 |   +1.05  602 |  +10.43  718 |  Texas Tech
1147  Kimora Hughes             =  +0.67      157  |   -1.21 2571 |   +1.88  223 |   -2.40 1662 |  Troy
1148  Ariella Henigan           =  +0.67      291  |   -0.48 1973 |   +1.14  545 |   -0.16 1481 |  Howard
1149  Millie Pearson            =  +0.66      121  |   +0.62 1013 |   +0.04 1522 |   -6.96 1998 |  Morehead St.
1150  Xai Whitfield             =  +0.66      206  |   +0.00 1520 |   +0.66  892 |   +2.44 1262 |  Middle Tenn.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Nevaeh Parrish            =  +0.66      109  |   +1.06  699 |   -0.40 2009 |   +4.40 1098 |  Eastern Wash.
1152  Isla Juffermans           =  +0.66      168  |   +0.25 1289 |   +0.41 1144 |   -1.82 1615 |  Col. of Charleston
1153  Anastasija Veljovic       =  +0.66      260  |   -1.39 2690 |   +2.05  175 |   +1.91 1310 |  Fordham
1154  Macey Fegan               =  +0.66      272  |   +1.05  704 |   -0.39 2001 |   -8.55 2120 |  Akron
1155  Layla Hays                =  +0.66       84  |   -0.25 1751 |   +0.91  685 |  +20.39  357 |  Iowa
1156  Kennedy Harris            =  +0.66      213  |   +0.32 1229 |   +0.33 1213 |  +12.18  635 |  West Virginia
1157  Kirston Verhulst          =  +0.65      273  |   +0.24 1303 |   +0.42 1128 |   +1.67 1328 |  Middle Tenn.
1158  Jorey Buwalda             =  +0.65      151  |   +0.65  988 |   +0.01 1555 |   +2.40 1266 |  Green Bay
1159  Karolina Padilla          =  +0.65      134  |   -0.74 2233 |   +1.39  411 |   -9.38 2184 |  Denver
1160  Gia Vukona                =  +0.65      107  |   -0.18 1673 |   +0.83  751 |   +3.44 1177 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Morgan Hawkins            =  +0.65      148  |   +0.77  885 |   -0.12 1693 |  -17.11 2595 |  Northern Ariz.
1162  Karrington Asp            =  +0.65      200  |   +0.38 1185 |   +0.27 1271 |   -0.92 1544 |  North Dakota St.
1163  Ally Hollifield           =  +0.65      239  |   -0.28 1776 |   +0.93  666 |   +9.23  792 |  Western Caro.
1164  Destinee Hooks            =  +0.65      287  |   +0.07 1449 |   +0.58  976 |  +10.90  695 |  Texas Tech
1165  Raven Preston             =  +0.65      196  |   +0.83  839 |   -0.18 1772 |   -0.17 1482 |  App State
1166  Jordin Richardson         =  +0.64      130  |   -0.41 1921 |   +1.06  596 |   -2.27 1651 |  Radford
1167  Camryn O'Neil             =  +0.64      162  |   +0.18 1345 |   +0.46 1089 |   -6.56 1965 |  Jackson St.
1168  Meghan Schultz            =  +0.64      158  |   -0.22 1719 |   +0.87  717 |   +3.90 1142 |  Green Bay
1169  Dakota Nap                =  +0.64      151  |   -0.28 1783 |   +0.92  670 |   +6.21  972 |  Weber St.
1170  Eris Lester               =  +0.64       99  |   +0.81  858 |   -0.17 1756 |  +14.88  519 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Allie Ziebell             =  +0.64      146  |   +0.81  860 |   -0.17 1755 |   +7.38  900 |  UConn
1172  Kamryn Doty               =  +0.64      220  |   -0.55 2052 |   +1.18  520 |   +0.31 1445 |  Elon
1173  Trinity Rowe              =  +0.64      236  |   +1.22  607 |   -0.58 2178 |   +2.54 1252 |  Western Ky.
1174  Antonicia Moultrie        =  +0.64      143  |   -0.22 1710 |   +0.85  728 |   -0.46 1503 |  Ohio
1175  Aubree Hupp               =  +0.63      216  |   -0.20 1690 |   +0.83  748 |   -1.41 1588 |  Canisius
1176  Mackenzie Wright-Rawls    =  +0.63      233  |   -0.24 1745 |   +0.88  707 |   +5.91  992 |  NJIT
1177  Milana Nenadic            =  +0.63      108  |   +1.28  578 |   -0.65 2236 |   +0.72 1407 |  Seattle U
1178  Averi Aaron               =  +0.63      234  |   +0.68  957 |   -0.05 1629 |   +5.97  987 |  Purdue
1179  Amit Arieli               =  +0.63      169  |   +0.75  893 |   -0.12 1699 |   -4.93 1847 |  Campbell
1180  Tanyuel Welch             =  +0.62      232  |   +1.27  584 |   -0.65 2233 |   +8.61  826 |  Missouri


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Kameryn Dorsey            =  +0.62      253  |   -0.21 1709 |   +0.84  740 |   +0.60 1416 |  Binghamton
1182  Jocelyne Grier            =  +0.62      380  |   +0.28 1272 |   +0.34 1203 |   +3.18 1200 |  Boston College
1183  Taliah Cornish            =  +0.61       87  |   +0.36 1196 |   +0.25 1289 |   +3.15 1204 |  Charlotte
1184  Luisa Vydrova             =  +0.61      252  |   -0.46 1958 |   +1.07  584 |   +2.63 1245 |  Yale
1185  Ava Sawi                  =  +0.61      182  |   -0.27 1772 |   +0.88  704 |  +10.20  727 |  Furman
1186  Gabby Casey               =  +0.61      302  |   +0.90  798 |   -0.29 1887 |   -3.86 1767 |  Saint Joseph's
1187  Mearah Whitehead          =  +0.61      271  |   +0.80  868 |   -0.19 1776 |   -3.55 1745 |  Wofford
1188  Aolani Woldai             =  +0.61      201  |   -0.68 2177 |   +1.28  463 |   +5.54 1019 |  UTEP
1189  Alex Couch                =  +0.61       81  |   +0.88  807 |   -0.28 1872 |   -0.96 1549 |  Drake
1190  Angelina Hodgens          =  +0.60       95  |   -0.22 1718 |   +0.82  757 |   -8.37 2106 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Aryelle Stevens           =  +0.60      165  |   +0.90  789 |   -0.30 1896 |  -11.08 2285 |  Georgia St.
1192  Justice Zimmerman         =  +0.60      100  |   -0.57 2077 |   +1.17  531 |  +12.55  623 |  Western Caro.
1193  Avery Sussex              =  +0.60      290  |   +0.67  970 |   -0.07 1648 |   +1.10 1371 |  UC Davis
1194  Katie Diao                =  +0.60      132  |   +0.59 1033 |   +0.01 1557 |   +4.49 1095 |  Yale
1195  Madisyn Jordan            =  +0.60      113  |   -0.07 1575 |   +0.67  883 |   +9.14  798 |  Wake Forest
1196  Shorna Preston            =  +0.59      112  |   -1.14 2525 |   +1.73  286 |   +5.78 1005 |  FIU
1197  Kimmie Hicks              =  +0.59      131  |   +0.56 1062 |   +0.03 1530 |  +11.33  666 |  UNCW
1198  Cambree Blackham          =  +0.59      262  |   -0.70 2198 |   +1.29  459 |   +0.10 1464 |  Utah Valley
1199  Jaidyn Gunter             =  +0.59      125  |   -0.17 1665 |   +0.76  802 |   +6.25  969 |  Cincinnati
1200  Sienna Dauer              =  +0.59      181  |   -0.39 1896 |   +0.98  635 |   +9.06  802 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Mahli Abdouch             =  +0.59      242  |   +1.09  669 |   -0.50 2100 |   -1.00 1552 |  South Dakota St.
1202  Laia Crespin Pastor       =  +0.59      295  |   +0.80  865 |   -0.22 1810 |   +5.70 1009 |  VCU
1203  PATIENCE JOHN             =  +0.58      113  |   +0.37 1189 |   +0.21 1329 |  -11.18 2290 |  UMES
1204  Mason Quinn               =  +0.58      229  |   +1.43  508 |   -0.85 2405 |   +4.19 1121 |  Boise St.
1205  Sophia Mindermann         =  +0.58      195  |   -0.11 1610 |   +0.70  857 |   -5.74 1914 |  Pacific
1206  Vienna Murray             =  +0.58      102  |   +0.78  876 |   -0.20 1787 |  +24.74  243 |  Oklahoma
1207  Bella Pucci               =  +0.58      424  |   +0.08 1441 |   +0.50 1046 |   -0.94 1546 |  Binghamton
1208  Addisen Mastriano         =  +0.58       92  |   +0.10 1421 |   +0.48 1073 |   -3.31 1720 |  Detroit Mercy
1209  Kyra Bruyndoncx           =  +0.58      256  |   +0.10 1419 |   +0.48 1075 |   -0.11 1476 |  Davidson
1210  Aiyanna Perkins           =  +0.58      254  |   -0.40 1907 |   +0.98  636 |   -0.71 1530 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Sadie Sin                 =  +0.58      212  |   +1.04  713 |   -0.46 2057 |   +4.16 1124 |  UC San Diego
1212  Arianna Jackson           =  +0.57      304  |   -0.00 1522 |   +0.58  979 |  +12.35  632 |  Iowa St.
1213  Whitney Hart              =  +0.57      165  |   +0.84  825 |   -0.27 1860 |   +8.80  816 |  Southern Miss.
1214  Kaitlyn Duhon             =  +0.57      245  |   +0.64  996 |   -0.07 1642 |   +7.39  897 |  Auburn
1215  Sharnecce Currie-Jelks    =  +0.57      281  |   +1.11  661 |   -0.54 2136 |   +6.70  936 |  Murray St.
1216  Kamille Brown             =  +0.57      200  |   +1.48  488 |   -0.92 2462 |   +1.79 1320 |  Western Ky.
1217  Anna Foley                =  +0.57      170  |   +0.30 1251 |   +0.27 1275 |   +0.74 1405 |  Villanova
1218  Maya Aguilar              =  +0.57      122  |   +0.32 1228 |   +0.24 1298 |   -1.65 1605 |  Mercyhurst
1219  Reagan Hurst              =  +0.57      187  |   +1.21  613 |   -0.64 2225 |   +1.33 1355 |  Massachusetts
1220  Caroline Dotsey           =  +0.57      244  |   +0.89  806 |   -0.32 1926 |   -0.94 1547 |  Massachusetts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Mackenzie Pettinelli      =  +0.56      226  |   +0.38 1187 |   +0.19 1358 |   +4.10 1130 |  St. Bonaventure
1222  Brecken Snotherly         =  +0.56      359  |   +0.13 1395 |   +0.44 1112 |   +7.73  877 |  High Point
1223  Erica Moon                =  +0.56      262  |   +0.15 1376 |   +0.42 1133 |   +3.91 1141 |  Georgia Tech
1224  Ada Toribio               =  +0.56      349  |   +0.51 1096 |   +0.05 1508 |   +7.42  895 |  VCU
1225  Taja Bennett              =  +0.56       86  |   +0.26 1281 |   +0.30 1247 |   +3.15 1203 |  SFA
1226  Zoe Shaw                  =  +0.56       85  |   +0.26 1280 |   +0.29 1249 |  +16.38  474 |  UC Santa Barbara
1227  Mahogany Chandler-Roberts =  +0.56      433  |   +1.36  541 |   -0.80 2371 |   +8.02  858 |  UCF
1228  Athena Tomlinson          =  +0.55      371  |   -0.21 1700 |   +0.76  804 |   +3.34 1188 |  Boston College
1229  Soma Okolo                =  +0.55      100  |   +0.18 1344 |   +0.37 1175 |  +23.03  285 |  Miami (FL)
1230  Chaney Spencer            =  +0.55      167  |   +0.05 1470 |   +0.50 1050 |  +16.40  473 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Ariana Meriedy            =  +0.55      142  |   +0.77  883 |   -0.22 1816 |   +5.05 1054 |  Temple
1232  Sophie Hawkinson          =  +0.54      179  |   +0.74  907 |   -0.19 1780 |   -1.33 1584 |  North Dakota St.
1233  Theresa Biladi            =  +0.54      268  |   +0.64  995 |   -0.10 1674 |   -7.28 2025 |  FDU
1234  Addy Horsley              =  +0.54      119  |   -0.08 1581 |   +0.62  936 |   -2.69 1679 |  Utah St.
1235  Hailee Swain              =  +0.54      396  |   +0.38 1181 |   +0.15 1397 |   -3.60 1751 |  Stanford
1236  Jyah LoVett               =  +0.54      253  |   +0.08 1434 |   +0.46 1094 |   +0.05 1466 |  Toledo
1237  Ande'a Cherisier          =  +0.54       92  |   +0.28 1265 |   +0.25 1288 |  +21.50  328 |  Pittsburgh
1238  Alyse Aby                 =  +0.54      174  |   -0.01 1523 |   +0.55 1002 |   +1.97 1301 |  Eastern Wash.
1239  E'Zaria Adams             =  +0.54      166  |   +1.81  358 |   -1.27 2712 |   +0.42 1432 |  IU Indy
1240  Greta Ramon               =  +0.53      122  |   -0.09 1588 |   +0.62  928 |   -4.22 1799 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Keiara Gregory            =  +0.53      112  |   -0.65 2152 |   +1.19  517 |   +3.78 1151 |  Bethune-Cookman
1242  Kira Reynolds             =  +0.53      145  |   -0.38 1891 |   +0.92  676 |  +12.04  638 |  Colorado
1243  Chelsea Bishop            =  +0.53      148  |   +0.64 1004 |   -0.11 1682 |   +1.18 1364 |  UT Arlington
1244  Krystal Arnason           =  +0.53      217  |   -0.09 1589 |   +0.62  934 |   +2.91 1220 |  Idaho St.
1245  Rose Simpson              =  +0.53      185  |   +0.73  916 |   -0.20 1793 |   +0.19 1455 |  UNC Greensboro
1246  Naylee Cortes             =  +0.52      141  |   -0.10 1599 |   +0.63  926 |   +9.72  755 |  UNCW
1247  Lea Bartelme              =  +0.52      192  |   +0.08 1438 |   +0.45 1100 |  +10.60  712 |  Maryland
1248  Miyah Brown               =  +0.52      261  |   +0.35 1209 |   +0.18 1370 |   +6.88  930 |  UIC
1249  Aurora Almón              =  +0.52       96  |   -0.32 1825 |   +0.85  735 |   +9.86  745 |  Florida
1250  Komari Booker             =  +0.52       91  |   +0.73  920 |   -0.21 1802 |   +4.29 1110 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Neenah George             =  +0.52      208  |   +1.06  697 |   -0.54 2145 |   -4.77 1838 |  Northern Colo.
1252  Talia Maxwell             =  +0.52      180  |   +1.72  394 |   -1.20 2669 |   -0.69 1528 |  Cal St. Fullerton
1253  Khloe Ford                =  +0.52      249  |   +1.33  563 |   -0.81 2374 |   +7.38  899 |  Missouri
1254  Evelyn Shane              =  +0.51      187  |   +0.67  972 |   -0.16 1746 |   +6.78  933 |  Saint Louis
1255  Paige Kohler              =  +0.51      209  |   -0.79 2281 |   +1.30  454 |   +4.36 1102 |  Fairfield
1256  Angela Carroll            =  +0.51      179  |   +0.47 1118 |   +0.03 1533 |   +1.01 1380 |  Arkansas St.
1257  Kayleigh Heckel           =  +0.50       84  |   -0.29 1794 |   +0.79  779 |   +2.50 1254 |  UConn
1258  Megan Hollingsworth       =  +0.50      282  |   -0.51 2015 |   +1.02  617 |   +2.77 1230 |  Boston College
1259  Kayla Greyvensteyn        =  +0.50       97  |   +0.98  746 |   -0.48 2075 |   -4.15 1795 |  American
1260  Cyriah Griffin            =  +0.50      216  |   -0.55 2057 |   +1.05  598 |   +6.94  927 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Samara Morrow             =  +0.50      145  |   +1.48  489 |   -0.98 2520 |  +10.81  700 |  Abilene Christian
1262  Amya Moody                =  +0.50       99  |   +0.31 1237 |   +0.18 1362 |   -1.65 1604 |  CSUN
1263  Raina McGowens            =  +0.50      289  |   +0.01 1512 |   +0.49 1068 |   +8.83  814 |  Furman
1264  Destiny Thomas            =  +0.50      217  |   +0.58 1046 |   -0.08 1654 |   +1.47 1345 |  Memphis
1265  Alexis Leyva              =  +0.49      303  |   -0.26 1764 |   +0.76  806 |   -2.92 1694 |  Wichita St.
1266  Aili Tanke                =  +0.49      295  |   -0.19 1688 |   +0.69  866 |   -8.09 2084 |  Nevada
1267  Chloe Oliver              =  +0.49      263  |   +0.73  922 |   -0.23 1824 |   +2.86 1223 |  Cleveland St.
1268  Cora Horvath              =  +0.49      208  |   +0.76  891 |   -0.27 1857 |   -2.31 1652 |  East Texas A&M
1269  Cate Carlson              =  +0.49      216  |   +0.06 1456 |   +0.43 1123 |   -1.29 1583 |  Radford
1270  Danni Scully              =  +0.49      103  |   +0.98  747 |   -0.49 2090 |   +3.05 1210 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Imani Daniel              =  +0.49      273  |   +0.07 1452 |   +0.42 1129 |   +1.03 1379 |  Louisiana
1272  Ivy Brown                 =  +0.48      191  |   -0.28 1790 |   +0.77  796 |   +9.43  777 |  Fresno St.
1273  Carmaya Bowman            =  +0.48      117  |   -0.22 1712 |   +0.70  859 |   -1.03 1556 |  Mercyhurst
1274  Taia McMechan             =  +0.48      153  |   +0.84  827 |   -0.36 1965 |   -1.81 1613 |  Sacred Heart
1275  Marta Fernandez           =  +0.48      191  |   +0.31 1246 |   +0.17 1377 |   +2.95 1218 |  Cincinnati
1276  Jala Wilson               =  +0.48      179  |   -0.64 2134 |   +1.11  558 |   +5.13 1046 |  Mercer
1277  Jeriyah Baines            =  +0.47       88  |   +0.50 1100 |   -0.03 1600 |   -4.53 1817 |  East Texas A&M
1278  Kyra Perkins              =  +0.47      162  |   +0.53 1082 |   -0.06 1635 |   +4.93 1062 |  Ga. Southern
1279  Quinn Vice                =  +0.47      230  |   +0.75  894 |   -0.28 1877 |   -5.47 1891 |  Drake
1280  Ericka Huggins            =  +0.47      107  |   +1.03  716 |   -0.56 2165 |   -0.75 1534 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Hannah Linthacum          =  +0.47      195  |   +0.49 1109 |   -0.02 1583 |   +5.37 1034 |  Missouri St.
1282  Mable Doumbia             =  +0.47      150  |   -0.07 1572 |   +0.53 1016 |   +1.51 1338 |  FIU
1283  Grace Sundback            =  +0.47      139  |   -0.33 1836 |   +0.80  778 |   +0.37 1439 |  Siena
1284  Abbey Vallance            =  +0.46      142  |   -1.52 2762 |   +1.98  193 |   +2.64 1243 |  St. Thomas (MN)
1285  Zoe Stewart               =  +0.46      352  |   +0.08 1439 |   +0.39 1160 |   +0.14 1461 |  Howard
1286  Elisha Dykstra            =  +0.46      105  |   -0.37 1869 |   +0.83  752 |   -3.81 1765 |  Lindenwood
1287  Kanija Daniel             =  +0.46      217  |   +0.12 1397 |   +0.33 1212 |  +16.46  469 |  Tulane
1288  Stella Mavuanga           =  +0.46      148  |   +0.25 1295 |   +0.21 1332 |   +5.97  988 |  Xavier
1289  Nila Giraud               =  +0.46      117  |   -0.33 1828 |   +0.78  782 |   +2.78 1229 |  Siena
1290  Jayla Hearp               =  +0.46      228  |   +0.79  869 |   -0.34 1942 |   -3.21 1714 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Meredith Tippner          =  +0.45      337  |   -0.16 1656 |   +0.62  937 |   +7.01  921 |  High Point
1292  Mary-Kate Tshibuabua      =  +0.45      261  |   +0.74  909 |   -0.28 1878 |   +4.13 1126 |  George Mason
1293  Claire Sheppard           =  +0.45      158  |   -0.07 1578 |   +0.53 1026 |   -0.72 1532 |  South Dakota St.
1294  Anna Stromberg            =  +0.45      110  |   +0.55 1070 |   -0.10 1677 |   -1.81 1614 |  NIU
1295  Ariadna Termis            =  +0.45      265  |   +0.18 1348 |   +0.27 1273 |   +2.41 1265 |  Georgia Tech
1296  Isabella Wesley           =  +0.45      265  |   +0.55 1075 |   -0.10 1672 |   -0.90 1542 |  Brown
1297  Markayla Holland          =  +0.45      274  |   -0.43 1937 |   +0.87  714 |   +2.25 1277 |  Ga. Southern
1298  Vera Söderblom            =  +0.44      147  |   -0.11 1608 |   +0.55  997 |   +1.46 1347 |  USC Upstate
1299  Grace Galbavy             =  +0.44      222  |   -1.33 2650 |   +1.77  266 |   +6.46  950 |  Wake Forest
1300  Kamari Sims               =  +0.44      225  |   +0.72  929 |   -0.28 1870 |   +3.18 1202 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Akeelah Lafleur           =  +0.44       92  |   -0.29 1801 |   +0.74  826 |   +0.74 1403 |  Towson
1302  Saniya Jones              =  +0.44       85  |   +0.31 1240 |   +0.13 1419 |   +1.44 1348 |  Howard
1303  Jaelynn Housey            =  +0.44      254  |   -0.45 1951 |   +0.89  698 |   -3.35 1723 |  Fla. Atlantic
1304  Brianna Byars             =  +0.44      361  |   +1.17  631 |   -0.73 2307 |   +3.88 1143 |  Georgetown
1305  Zeryhia Aokuso            =  +0.44      217  |   +0.89  804 |   -0.45 2051 |   +2.56 1249 |  Gonzaga
1306  Jordyn DeVaughn           =  +0.44      302  |   +0.56 1060 |   -0.12 1702 |   +2.81 1227 |  Air Force
1307  Gracyn Lovette            =  +0.44      343  |   +0.34 1216 |   +0.09 1470 |   -4.62 1825 |  Lehigh
1308  Diamond Watters           =  +0.43      134  |   +0.79  875 |   -0.35 1953 |   -0.66 1523 |  Towson
1309  Caroline Mullins          =  +0.43      170  |   +1.00  735 |   -0.57 2167 |   +0.94 1384 |  Coastal Carolina
1310  Tristan Rickenbacker      =  +0.43      143  |   +0.44 1143 |   -0.01 1571 |   -3.38 1729 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Haven Joseph              =  +0.43      134  |   -0.54 2048 |   +0.97  637 |  -14.98 2503 |  Oral Roberts
1312  Cherie Spencer            =  +0.43      224  |   +0.12 1398 |   +0.30 1235 |   +5.81 1002 |  North Texas
1313  Sydney White              =  +0.43      204  |   -0.12 1616 |   +0.54 1004 |   +3.99 1136 |  Weber St.
1314  Ines Zounia               =  +0.43      123  |   +0.75  900 |   -0.32 1925 |   +3.25 1197 |  Grand Canyon
1315  Layla-J Cameron           =  +0.42       94  |   +0.16 1365 |   +0.26 1280 |   -4.08 1787 |  Central Ark.
1316  Kayl Petersen             =  +0.42      263  |   +0.83  843 |   -0.41 2013 |   +0.92 1387 |  Marquette
1317  Anna Kunzwiler            =  +0.42      203  |   -0.08 1580 |   +0.50 1054 |   +0.67 1411 |  Bucknell
1318  Natalie Ramsey            =  +0.41       85  |   -0.22 1720 |   +0.63  918 |   +7.30  906 |  South Dakota
1319  Opal Bird                 =  +0.41      282  |   -0.22 1725 |   +0.64  916 |   +6.13  976 |  Wake Forest
1320  Celeste Harper            =  +0.41      185  |   +0.08 1436 |   +0.33 1217 |   -1.48 1593 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Lizzy Gruber              =  +0.41      270  |   +1.14  639 |   -0.74 2320 |   -2.82 1689 |  Maine
1322  Breauna Ware              =  +0.41      273  |   -0.11 1606 |   +0.51 1037 |   +6.03  983 |  Wake Forest
1323  Solenne Olenga            =  +0.40      187  |   +0.53 1083 |   -0.13 1708 |   -6.01 1934 |  Lamar University
1324  Kaylah Thornton           =  +0.39      205  |   -0.10 1597 |   +0.49 1062 |   -9.68 2202 |  Akron
1325  Jaeda Murphy              =  +0.38      292  |   -0.33 1829 |   +0.71  848 |   -4.02 1782 |  Milwaukee
1326  Sophia Askew-Goncalves    =  +0.38      115  |   +0.58 1044 |   -0.20 1783 |  -11.01 2280 |  Grambling
1327  Taryn Campbell            =  +0.38      227  |   +0.57 1050 |   -0.19 1779 |   -6.71 1978 |  Central Conn. St.
1328  Kyndall Hunter            =  +0.38      304  |   +0.82  852 |   -0.44 2038 |   +5.39 1031 |  Purdue
1329  Alexandra Cummins         =  +0.38      190  |   +0.51 1099 |   -0.13 1715 |   +2.14 1292 |  UC San Diego
1330  Elizabeth Gentry          =  +0.38      236  |   -1.44 2716 |   +1.81  249 |   +1.18 1366 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Emma Blair                =  +0.37      160  |   -0.26 1761 |   +0.63  920 |   +0.86 1390 |  USC Upstate
1332  Lamiracle Lebon           =  +0.37      145  |   -0.14 1638 |   +0.51 1040 |   -5.00 1848 |  Pacific
1333  Dayana Mendes             =  +0.37      149  |   +0.63 1008 |   -0.26 1852 |  +20.68  349 |  Miami (FL)
1334  Jada Williams             =  +0.36      168  |   +0.75  897 |   -0.39 1996 |   -6.46 1963 |  Milwaukee
1335  Chauncey Andersen         =  +0.36      160  |   -0.48 1979 |   +0.83  745 |   +8.86  812 |  UC Santa Barbara
1336  Micah O'Dell              =  +0.35      264  |   -1.10 2493 |   +1.45  380 |   +3.26 1194 |  Mercer
1337  Reagan Bender             =  +0.35      113  |   +0.16 1363 |   +0.19 1354 |  +19.78  373 |  Louisville
1338  Morgan Maldonado          =  +0.35      207  |   +0.63 1011 |   -0.27 1862 |   +4.28 1111 |  Boise St.
1339  Sumayah Sugapong          =  +0.35      287  |   +0.40 1170 |   -0.05 1622 |   +3.37 1186 |  Arizona
1340  Grace Foster              =  +0.35      208  |   +0.38 1186 |   -0.03 1602 |   +4.23 1118 |  Boise St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Madison Lepley            =  +0.34      131  |   -0.20 1692 |   +0.54 1006 |   -2.02 1634 |  Purdue Fort Wayne
1342  Diann Jackson             =  +0.34      172  |   +0.61 1019 |   -0.27 1858 |   -5.17 1859 |  Buffalo
1343  Anna Wypych               =  +0.34      103  |   -0.19 1683 |   +0.53 1015 |  +20.23  360 |  Michigan St.
1344  Makayla Presser-Palmer    =  +0.34      234  |   -0.05 1560 |   +0.39 1156 |   +0.89 1388 |  Arizona
1345  Lucia France              =  +0.34      153  |   +0.21 1323 |   +0.13 1422 |   +3.04 1212 |  ETSU
1346  Ilse de Vries             =  +0.34      155  |   +0.18 1343 |   +0.16 1391 |   -1.94 1626 |  Stanford
1347  Monajah Ford              =  +0.34      272  |   -0.56 2072 |   +0.90  692 |   -2.94 1697 |  South Carolina St.
1348  Brooke Suttle             =  +0.34      311  |   +0.54 1081 |   -0.20 1789 |   +4.50 1093 |  Penn
1349  Caitie Gingras            =  +0.34       93  |   +1.06  695 |   -0.73 2305 |   -1.76 1610 |  Eastern Wash.
1350  Macie Taylor              =  +0.34      280  |   +0.67  973 |   -0.33 1936 |   +2.47 1258 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Hilary Fuller             =  +0.34      118  |   -0.68 2175 |   +1.01  618 |  +11.01  684 |  Oregon
1352  Claudia Clement Marsan    =  +0.33       86  |   +0.70  948 |   -0.37 1972 |   -0.06 1471 |  Marist
1353  Indiah Hutchinson         =  +0.33       89  |   +0.58 1037 |   -0.25 1837 |   -0.86 1538 |  Howard
1354  Emmy Stout                =  +0.33      199  |   -0.67 2171 |   +1.00  624 |   -3.61 1752 |  Liberty
1355  Seleh Harmon              =  +0.33      244  |   +1.08  683 |   -0.75 2324 |   +1.04 1377 |  Pepperdine
1356  Chinenye Odenigbo         =  +0.33      200  |   +0.22 1316 |   +0.11 1450 |   -0.09 1473 |  Massachusetts
1357  Avery Mier                =  +0.33       99  |   -0.70 2207 |   +1.03  609 |   -1.86 1618 |  Central Ark.
1358  Jaidyn Harper             =  +0.33       87  |   -0.73 2227 |   +1.05  597 |   +4.24 1116 |  ETSU
1359  Fanta Kone                =  +0.33      197  |   -0.48 1982 |   +0.81  770 |   -2.75 1682 |  Sam Houston
1360  Winner Bartholomew        =  +0.33      187  |   +0.74  902 |   -0.42 2027 |   +5.98  985 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Jasmynne Gibson           =  +0.33      221  |   +0.52 1089 |   -0.20 1782 |   +9.97  739 |  UCF
1362  Georgia Simonsen          =  +0.32      200  |   -0.17 1669 |   +0.50 1059 |   -1.87 1619 |  Radford
1363  Mackenzie Shivers         =  +0.32      106  |   +0.10 1420 |   +0.22 1318 |   +7.70  879 |  Oregon St.
1364  Doyinsola Modesayor Lijir =  +0.32      203  |   +1.72  393 |   -1.40 2781 |   +6.99  924 |  DePaul
1365  Tamia Watkins             =  +0.31      251  |   +0.40 1164 |   -0.09 1660 |   -0.31 1495 |  Elon
1366  AVERY.HURST               =  +0.31      255  |   +0.67  969 |   -0.36 1959 |   -9.71 2206 |  Kansas City
1367  Ari Woodard               =  +0.31      244  |   +1.03  721 |   -0.71 2292 |   -1.07 1562 |  Seton Hall
1368  Amor Harris               =  +0.31      155  |   +0.31 1244 |   +0.00 1563 |   +2.87 1222 |  George Washington
1369  Shirel Nahum              =  +0.31      199  |   +0.44 1138 |   -0.13 1719 |   +3.09 1208 |  UC Irvine
1370  Anisa Akinola             =  +0.31      181  |   -1.45 2725 |   +1.76  272 |   -2.97 1699 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Angelina Pelayo           =  +0.31      126  |   -0.26 1760 |   +0.56  989 |   -4.02 1783 |  Wofford
1372  Keira Scott               =  +0.30      190  |   -0.35 1855 |   +0.66  893 |  +12.02  639 |  Syracuse
1373  Laura Hauge               =  +0.30      142  |   -0.02 1536 |   +0.32 1225 |   +2.71 1237 |  St. Thomas (MN)
1374  Madison Eddings           =  +0.30      117  |   +0.23 1305 |   +0.07 1492 |   -6.74 1984 |  Jackson St.
1375  Jasmine Timmerson         =  +0.30      134  |   +0.07 1446 |   +0.23 1315 |   +2.59 1248 |  Davidson
1376  Olivia Leung              =  +0.30      329  |   +0.42 1155 |   -0.12 1701 |   +0.84 1392 |  Dayton
1377  Maja Rohkohl              =  +0.30      127  |   -0.01 1526 |   +0.31 1230 |   +7.92  864 |  Duquesne
1378  Esther Rodellar           =  +0.30      166  |   +0.18 1346 |   +0.12 1437 |   -3.72 1760 |  Sam Houston
1379  Amaya Williams            =  +0.30      129  |   -0.29 1796 |   +0.58  969 |  +18.60  402 |  Arizona St.
1380  Delainey Miller           =  +0.29      217  |   +0.57 1051 |   -0.28 1875 |   +3.88 1144 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Alexis Hess               =  +0.29      156  |   -0.48 1977 |   +0.77  789 |   +5.49 1023 |  Sacramento St.
1382  Adrianna Gonzalez         =  +0.29      292  |   +1.15  635 |   -0.86 2415 |   -0.38 1499 |  Iona
1383  Cate MacDonald            =  +0.29      243  |   +0.58 1045 |   -0.29 1883 |   +1.96 1305 |  Dartmouth
1384  Nilah Rivera              =  +0.29       90  |   +0.02 1496 |   +0.26 1277 |   -3.92 1775 |  Hampton
1385  Stanislava Kabernick      =  +0.29       90  |   +0.25 1286 |   +0.03 1534 |   +3.80 1149 |  Middle Tenn.
1386  Grace Booth               =  +0.28      247  |   +0.32 1234 |   -0.03 1603 |   +0.86 1391 |  USC Upstate
1387  Silvia Gonzalez           =  +0.28      220  |   +1.07  688 |   -0.79 2361 |   +3.77 1152 |  Cleveland St.
1388  Abigail Casper            =  +0.28      163  |   +0.02 1501 |   +0.26 1281 |   -3.22 1715 |  Holy Cross
1389  Bailey Timmons            =  +0.28      227  |   -0.59 2105 |   +0.88  708 |   +1.15 1368 |  Louisiana
1390  Mia James                 =  +0.28      170  |   +0.24 1302 |   +0.04 1515 |   -3.60 1750 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Alyvia McCorkle           =  +0.28      230  |   +1.06  696 |   -0.78 2349 |  +12.69  616 |  Houston
1392  Ella Wigal                =  +0.28      162  |   -1.19 2557 |   +1.47  376 |   -5.20 1864 |  Winthrop
1393  Anjanae Richardson        =  +0.28      272  |   +0.89  800 |   -0.62 2205 |   +0.31 1446 |  Memphis
1394  Timberlynn Yeast          =  +0.28      103  |   +0.68  961 |   -0.40 2012 |   +2.31 1271 |  Robert Morris
1395  Evelyn McKnight           =  +0.27      204  |   +0.62 1015 |   -0.35 1951 |   +1.98 1300 |  Youngstown St.
1396  Carrington Jones          =  +0.27      291  |   +0.40 1169 |   -0.13 1711 |  -14.98 2504 |  Southeast Mo. St.
1397  Liv Collins               =  +0.27       96  |   +0.24 1299 |   +0.03 1541 |   -8.69 2126 |  Portland St.
1398  Whitney Stafford          =  +0.27      255  |   -0.17 1666 |   +0.44 1110 |  -11.03 2282 |  Kent St.
1399  Aubrey Hishaw             =  +0.27      168  |   +0.01 1511 |   +0.26 1285 |  -12.99 2405 |  Oral Roberts
1400  Paris Santacaterina       =  +0.27      149  |   -0.80 2292 |   +1.07  583 |   -4.10 1789 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Veronaye Charlton         =  +0.27      160  |   -0.48 1988 |   +0.75  811 |   +6.35  960 |  Austin Peay
1402  Adama Badjie Coly         =  +0.27      133  |   +0.28 1268 |   -0.01 1575 |   -0.26 1492 |  FIU
1403  Jovana Jevtovic           =  +0.27      115  |   +0.45 1132 |   -0.18 1770 |  +14.21  553 |  California
1404  Rayne Wright              =  +0.26      184  |   +1.83  347 |   -1.57 2857 |   +9.12  799 |  Richmond
1405  Zaniyah Williams          =  +0.26       97  |   -0.15 1651 |   +0.41 1136 |   +4.39 1099 |  Auburn
1406  Crislyn Rose              =  +0.26      335  |   +0.66  984 |   -0.40 2007 |   -1.09 1564 |  Arkansas St.
1407  Jorah Eppley              =  +0.25      223  |   +0.01 1508 |   +0.24 1301 |  -10.95 2276 |  Stetson
1408  Sara Schmerbach           =  +0.25      137  |   +0.73  912 |   -0.48 2080 |   +2.64 1242 |  Santa Clara
1409  Khadee Hession            =  +0.25      210  |   +0.20 1329 |   +0.05 1511 |  +15.28  507 |  Tulane
1410  Lanaijha Johnson          =  +0.25      165  |   -0.16 1657 |   +0.41 1140 |   -4.74 1834 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Izzy McPherson            =  +0.25      244  |   -0.25 1752 |   +0.50 1057 |   +7.30  905 |  Chattanooga
1412  Nevaeh Lucious            =  +0.25      153  |   -0.65 2140 |   +0.89  694 |   +4.01 1135 |  Missouri St.
1413  Avory DeCoite             =  +0.24       82  |   +0.14 1388 |   +0.11 1451 |   +0.37 1436 |  Montana
1414  Grace Hintz               =  +0.24      203  |   +0.82  849 |   -0.58 2174 |   +1.99 1299 |  Weber St.
1415  Larissa Hubbard           =  +0.24      102  |   -1.14 2523 |   +1.38  417 |   +0.56 1420 |  Lamar University
1416  Jazmyne Jackson           =  +0.24      269  |   +1.27  586 |   -1.03 2561 |   +0.20 1451 |  Louisiana
1417  Lev Feiman                =  +0.24      221  |   -0.39 1897 |   +0.63  923 |   +3.67 1161 |  UC San Diego
1418  Emily Eadie               =  +0.24      183  |   +0.09 1431 |   +0.15 1400 |   +2.31 1272 |  Princeton
1419  Taelar Felton             =  +0.23      124  |   -0.13 1631 |   +0.36 1179 |  -23.47 2837 |  Southern U.
1420  Sydney Huber              =  +0.23      237  |   +1.79  362 |   -1.56 2852 |   +7.35  903 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Madison Austin            =  +0.23      117  |   +0.97  751 |   -0.74 2321 |  +10.60  713 |  Illinois St.
1422  Jordan Jones              =  +0.23      145  |   -0.34 1842 |   +0.57  988 |   +5.95  990 |  Florida
1423  Savannah White            =  +0.23      251  |   +0.18 1352 |   +0.05 1505 |  -12.29 2366 |  Penn St.
1424  Shay Shippen              =  +0.23      129  |   +0.58 1048 |   -0.35 1950 |   -4.30 1803 |  Montana
1425  Kaleigh Thompson          =  +0.23      160  |   +0.68  958 |   -0.46 2055 |  +10.05  734 |  Louisiana Tech
1426  Maggie Cavanaugh          =  +0.23      332  |   -0.21 1704 |   +0.44 1111 |   +5.17 1045 |  New Hampshire
1427  Marta Forsline            =  +0.23      249  |   +0.32 1226 |   -0.10 1673 |   +0.20 1454 |  UC Davis
1428  Skye Owen                 =  +0.22      133  |   +0.11 1407 |   +0.12 1444 |   +2.76 1232 |  Florida
1429  Kennedy Holman            =  +0.22      114  |   -1.14 2528 |   +1.36  428 |  +10.91  692 |  Oregon
1430  Savannah Curry            =  +0.22      177  |   -0.35 1854 |   +0.57  981 |   +9.28  787 |  South Fla.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Kylie Diaz                =  +0.22      157  |   +0.06 1463 |   +0.16 1385 |   +3.31 1189 |  UMass Lowell
1432  Bailey Flavell            =  +0.22      305  |   +0.13 1393 |   +0.09 1474 |   -5.36 1880 |  Hawaii
1433  Jocelyn Tate              =  +0.22      162  |   -0.32 1819 |   +0.53 1009 |  -21.93 2784 |  Southern U.
1434  Ava Card                  =  +0.22      130  |   +0.81  862 |   -0.59 2183 |   +9.86  744 |  Chattanooga
1435  Izzy Adams                =  +0.22      223  |   -0.18 1672 |   +0.39 1155 |   +7.61  886 |  Bryant
1436  Geren Hawthorne           =  +0.22       86  |   -0.38 1878 |   +0.59  962 |   -6.58 1966 |  Jacksonville
1437  Jade Rucker               =  +0.22      142  |   -1.09 2491 |   +1.31  451 |   +9.48  772 |  Austin Peay
1438  Rylee Bess                =  +0.21      268  |   -1.41 2702 |   +1.62  319 |   +7.18  914 |  High Point
1439  D'Myjah Bolds             =  +0.21      294  |   +1.47  495 |   -1.25 2700 |   +5.58 1016 |  Saint Louis
1440  Yanniah Boyd              =  +0.21      378  |   +0.99  739 |   -0.78 2351 |   -1.95 1628 |  Binghamton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Johanna Flores            =  +0.21      182  |   -0.15 1645 |   +0.36 1184 |   -3.43 1737 |  Iona
1442  Alden Yergey              =  +0.21      179  |   +0.59 1036 |   -0.38 1984 |   +6.92  928 |  UMBC
1443  Ayse Melek Demirer        =  +0.21       84  |   -0.38 1888 |   +0.59  963 |  +20.85  346 |  Louisville
1444  Joniyah Bland-Fitzpatrick =  +0.21      211  |   -0.26 1762 |   +0.47 1085 |   +2.06 1296 |  Bowling Green
1445  Audrey Annee              =  +0.21       98  |   -0.41 1924 |   +0.62  932 |   +3.25 1196 |  Army West Point
1446  Madison Roman             =  +0.20      273  |   +0.19 1335 |   +0.02 1548 |   +4.25 1113 |  UAlbany
1447  Eva Levingston            =  +0.20      160  |   +0.39 1178 |   -0.18 1769 |   -0.23 1488 |  Robert Morris
1448  Jayla Constant            =  +0.20      260  |   -0.01 1528 |   +0.22 1326 |   -3.73 1761 |  UNLV
1449  Cori Allen                =  +0.20      192  |   +0.31 1245 |   -0.10 1679 |   -0.11 1474 |  Dayton
1450  Maria Sánchez Pitarch     =  +0.20      248  |   -0.15 1652 |   +0.35 1191 |   -4.18 1797 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Avery Waddington          =  +0.20      194  |   +0.90  788 |   -0.70 2286 |   -5.78 1915 |  Montana
1452  Makenzie Luehring         =  +0.20      225  |   +0.71  931 |   -0.52 2113 |   -6.75 1986 |  Oakland
1453  Ashley Chea               =  +0.19      316  |   +1.35  545 |   -1.16 2648 |   +3.30 1190 |  Princeton
1454  Marisa Chapman            =  +0.19      241  |   -1.35 2668 |   +1.54  345 |   +1.69 1326 |  Yale
1455  Simone Pelish             =  +0.19      172  |   +0.74  903 |   -0.55 2154 |   +0.93 1386 |  Villanova
1456  Dionne Madjo              =  +0.19      189  |   +0.26 1283 |   -0.07 1641 |   +4.38 1101 |  San Diego St.
1457  Julia Leach               =  +0.19      216  |   -0.93 2389 |   +1.12  552 |   +2.25 1276 |  Air Force
1458  Kennedy Lee               =  +0.19      187  |   -0.45 1956 |   +0.64  909 |   +1.96 1306 |  San Diego St.
1459  Filippa Tilliander        =  +0.19       88  |   -1.35 2665 |   +1.53  352 |   +8.10  850 |  Oregon
1460  SaBreya Monsanto          =  +0.18      141  |   -1.27 2616 |   +1.45  379 |   -0.29 1493 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Julia Karpell             =  +0.18      118  |   +0.40 1167 |   -0.22 1809 |   +2.07 1295 |  Rider
1462  Torri James               =  +0.18      188  |   +0.90  787 |   -0.72 2301 |   +1.70 1324 |  Western Ky.
1463  Savannah Stricker         =  +0.18      133  |   +0.07 1450 |   +0.11 1449 |   -3.03 1705 |  New Mexico
1464  Isabella Casey            =  +0.18      207  |   +1.13  647 |   -0.95 2494 |   +1.96 1304 |  Bucknell
1465  Ellie Richardson          =  +0.18      205  |   +0.23 1310 |   -0.05 1626 |   +9.33  784 |  Western Caro.
1466  Emma Haan                 =  +0.17      281  |   +1.44  503 |   -1.27 2710 |   -0.15 1479 |  Vermont
1467  Amaya Redd                =  +0.17      183  |   -0.43 1941 |   +0.60  947 |   -0.47 1505 |  Tennessee Tech
1468  Alexandra Eschmeyer       =  +0.17      291  |   -0.06 1569 |   +0.23 1307 |   -3.86 1768 |  Stanford
1469  Ines Bettencourt          =  +0.17      299  |   -0.36 1858 |   +0.52 1028 |   +0.56 1422 |  Gonzaga
1470  Kassidy Thompson          =  +0.17      192  |   -0.11 1607 |   +0.28 1260 |   +6.00  984 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Audrey Shindelar          =  +0.17      197  |   +0.39 1176 |   -0.22 1813 |   -2.24 1646 |  South Dakota St.
1472  Zhen Craft                =  +0.17      141  |   -0.05 1559 |   +0.22 1323 |  +21.42  329 |  Tennessee
1473  Norah Gessert             =  +0.17      172  |   -0.36 1861 |   +0.52 1029 |   +2.16 1289 |  Creighton
1474  Ruke Ogbevire             =  +0.16      100  |   +0.06 1461 |   +0.11 1458 |   -3.66 1756 |  Sam Houston
1475  Aubrie Kierscht           =  +0.16      147  |   -0.74 2234 |   +0.90  691 |   +3.44 1178 |  USC Upstate
1476  Pahlyss Hokianga          =  +0.16      144  |   +0.03 1492 |   +0.13 1420 |   +7.77  874 |  Portland
1477  Lara Alonso               =  +0.15      196  |   +0.00 1519 |   +0.15 1398 |   +0.88 1389 |  Oregon St.
1478  Sania Richardson          =  +0.15      247  |   -1.00 2438 |   +1.16  539 |   +5.54 1018 |  Auburn
1479  Ava Persichetti           =  +0.15      315  |   +1.07  693 |   -0.91 2458 |   +9.79  749 |  Richmond
1480  Ava Zediker               =  +0.15      300  |   +0.46 1123 |   -0.31 1917 |   +1.50 1340 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Madison Huhn              =  +0.15      106  |   +0.77  884 |   -0.62 2207 |  -11.22 2295 |  UTRGV
1482  Daria Shishkina           =  +0.15      268  |   -0.20 1693 |   +0.35 1199 |   +2.24 1278 |  UAlbany
1483  Ava Raymond               =  +0.15      187  |   +0.04 1482 |   +0.11 1452 |   +1.23 1360 |  UT Arlington
1484  Zoli Khalil               =  +0.14      217  |   -0.11 1609 |   +0.26 1286 |   -3.76 1763 |  Towson
1485  Mia Bergstrom             =  +0.14      287  |   +0.00 1517 |   +0.14 1410 |   +4.72 1079 |  Saint Louis
1486  Brynn Lusby               =  +0.14       96  |   +0.27 1278 |   -0.13 1703 |   -6.60 1971 |  North Ala.
1487  Lilli Barnes              =  +0.14      293  |   +0.83  835 |   -0.70 2276 |   -5.16 1858 |  Ball St.
1488  Rubi Gray                 =  +0.14      188  |   -0.31 1812 |   +0.44 1106 |   +9.35  782 |  Fresno St.
1489  Mariah Cross              =  +0.13      178  |   +0.56 1059 |   -0.43 2035 |   +3.59 1169 |  Temple
1490  Cail Jahnke               =  +0.13       84  |   -0.28 1779 |   +0.41 1134 |  +13.86  566 |  Colorado


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Nayli Padilla             =  +0.13      240  |   +0.08 1433 |   +0.05 1512 |   +1.46 1346 |  San Diego St.
1492  Claudia Lazaro            =  +0.13      234  |   -0.34 1844 |   +0.47 1082 |   -5.25 1870 |  New Haven
1493  Nicole Steiner            =  +0.13      154  |   +0.45 1135 |   -0.32 1922 |   +7.65  882 |  UC Santa Barbara
1494  Emilia Coleman            =  +0.13      201  |   -0.48 1980 |   +0.61  944 |   -6.43 1961 |  La Salle
1495  Eleecia Carter            =  +0.13      170  |   +0.17 1357 |   -0.04 1612 |   +0.45 1428 |  UAB
1496  Alyssa Berry              =  +0.12      158  |   +0.66  985 |   -0.53 2133 |   -0.25 1489 |  Purdue Fort Wayne
1497  Jamila Ray                =  +0.12       98  |   +0.18 1351 |   -0.06 1633 |   -1.71 1606 |  Western Ky.
1498  Lizzie Holder             =  +0.11      177  |   +0.03 1494 |   +0.09 1475 |   -5.09 1855 |  Navy
1499  Olivia Ostoni             =  +0.11      164  |   -0.10 1595 |   +0.21 1331 |   -4.70 1830 |  La Salle
1500  Kate Schat                =  +0.11      161  |   +0.59 1031 |   -0.48 2081 |   +3.97 1138 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Ema Rychtecka             =  +0.11      175  |   +0.89  799 |   -0.78 2352 |   -2.06 1638 |  Delaware
1502  Kayla Cleaveland          =  +0.11      288  |   -0.22 1726 |   +0.33 1214 |   +1.53 1337 |  Ga. Southern
1503  Yana Karamfilova          =  +0.11      147  |   -0.25 1749 |   +0.35 1189 |   -6.72 1982 |  Pacific
1504  Maria Messling            =  +0.10      172  |   +0.36 1198 |   -0.26 1846 |   -3.10 1711 |  Western Ill.
1505  Elizabeth Johnson         =  +0.10      136  |   -0.66 2161 |   +0.76  798 |   -8.16 2089 |  CSU Bakersfield
1506  Olivia Medford            =  +0.10      178  |   -0.80 2286 |   +0.90  690 |   -7.93 2075 |  Tarleton St.
1507  Tierney Kelsey            =  +0.10      247  |   +1.03  717 |   -0.94 2476 |   +0.15 1460 |  Memphis
1508  Sophie Nascimento         =  +0.10      243  |   -0.15 1642 |   +0.24 1299 |   -7.52 2046 |  Sacred Heart
1509  Emma Lizotte              =  +0.10       90  |   -0.55 2056 |   +0.65  905 |   -1.94 1627 |  Holy Cross
1510  Kenley McCarn             =  +0.09      307  |   +0.41 1162 |   -0.31 1914 |   -8.95 2153 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Mary Amoateng             =  +0.09      413  |   -0.11 1615 |   +0.20 1338 |   +3.38 1183 |  George Mason
1512  Ritorya Tamilo            =  +0.09      265  |   -0.17 1661 |   +0.26 1287 |   -6.03 1937 |  Hawaii
1513  Jahzara Green             =  +0.09       93  |   -0.66 2158 |   +0.74  817 |   -5.29 1873 |  Saint Joseph's
1514  Gabby Reynolds            =  +0.08      278  |   +0.54 1076 |   -0.46 2061 |   +1.87 1313 |  George Washington
1515  Jestiny Dixon             =  +0.08      161  |   -0.93 2380 |   +1.01  620 |  -22.79 2817 |  Southern U.
1516  Crystal Hardy             =  +0.08      103  |   -0.73 2229 |   +0.81  767 |   -8.37 2107 |  N.C. A&T
1517  Maya Chocano              =  +0.08      131  |   -0.60 2113 |   +0.68  872 |   -1.01 1554 |  Arkansas St.
1518  Sara Lewis                =  +0.07      292  |   +0.44 1147 |   -0.36 1964 |   +1.69 1325 |  George Washington
1519  Maya Linton               =  +0.07      110  |   +0.03 1495 |   +0.05 1509 |   -2.76 1684 |  UTSA
1520  Chelsy Singleton          =  +0.07      139  |   -0.35 1852 |   +0.42 1126 |   -6.06 1940 |  A&M-Corpus Christi


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Jordan Thomas             =  +0.07      133  |   +0.05 1466 |   +0.02 1546 |  +10.30  722 |  Georgia
1522  Olivia Rodrigues          =  +0.07      203  |   -0.53 2036 |   +0.60  955 |   -4.93 1846 |  Providence
1523  Kylee Hunt                =  +0.07      253  |   -1.09 2492 |   +1.16  534 |   -4.29 1802 |  ULM
1524  Dorja Zaja                =  +0.06      113  |   -0.28 1780 |   +0.35 1200 |   +8.43  835 |  Wisconsin
1525  NaTallia Urlacher         =  +0.06      227  |   -0.78 2266 |   +0.84  741 |   -9.09 2166 |  Saint Mary's (CA)
1526  Mya Nicholson             =  +0.06      173  |   -0.68 2185 |   +0.74  816 |  -13.81 2439 |  UNI
1527  Maeva GAUFFRENET          =  +0.06      157  |   -0.23 1733 |   +0.29 1250 |   +1.49 1341 |  Idaho St.
1528  Kayte-Madison Bjornstad   =  +0.06      212  |   +0.72  927 |   -0.66 2241 |   -9.33 2183 |  Samford
1529  Carletta Bennett          =  +0.06      316  |   +0.40 1174 |   -0.34 1941 |   -1.18 1575 |  Binghamton
1530  Abby Jegede               =  +0.06      152  |   -0.87 2335 |   +0.93  660 |   -2.32 1654 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Grace Nelson              =  +0.06      174  |   -0.13 1632 |   +0.19 1355 |   +9.52  768 |  Illinois St.
1532  Brynn Smith               =  +0.06      114  |   -0.28 1775 |   +0.33 1215 |   +9.49  770 |  Portland
1533  Julianna Almeida          =  +0.06      280  |   +1.75  381 |   -1.70 2912 |   -4.13 1793 |  Navy
1534  Emma Hart                 =  +0.05      162  |   -0.63 2129 |   +0.69  868 |  -14.46 2475 |  Denver
1535  Jenna Villa               =  +0.05      287  |   +0.52 1090 |   -0.47 2067 |   +0.75 1400 |  Oregon St.
1536  Holland Harris            =  +0.05      135  |   -0.44 1946 |   +0.49 1060 |  +10.90  694 |  Clemson
1537  Da'Brya Clark             =  +0.05      196  |   -0.20 1689 |   +0.25 1294 |   -1.34 1585 |  Charlotte
1538  Erica King                =  +0.05      213  |   +0.10 1412 |   -0.05 1627 |   +0.80 1395 |  Youngstown St.
1539  Aleah Snead               =  +0.05      233  |   +0.17 1354 |   -0.13 1704 |   -5.21 1865 |  Saint Joseph's
1540  Olivia Brown              =  +0.04      228  |   +0.63 1009 |   -0.59 2182 |  -11.42 2303 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Savannah Scott            =  +0.04      104  |   +0.26 1284 |   -0.22 1808 |   +5.41 1029 |  Auburn
1542  Mackenzie Chatfield       =  +0.04      327  |   +0.70  940 |   -0.67 2246 |   -5.13 1856 |  Washington St.
1543  Norah Clark               =  +0.04      252  |   -0.59 2098 |   +0.62  927 |  -10.17 2231 |  Wyoming
1544  Taliah Lee                =  +0.03      177  |   +0.59 1030 |   -0.56 2161 |   -9.77 2210 |  Lipscomb
1545  Oralye Kiefer             =  +0.03      212  |   +0.23 1312 |   -0.20 1784 |   -6.08 1941 |  Sacred Heart
1546  Morgan Sieper             =  +0.03      255  |   +0.30 1249 |   -0.27 1859 |   -5.46 1890 |  Tennessee Tech
1547  Jorynn Ross               =  +0.03      118  |   +0.13 1396 |   -0.10 1669 |  +13.02  601 |  Houston
1548  Cha Gardner               =  +0.03      138  |   -0.54 2046 |   +0.57  985 |   -5.62 1904 |  SFA
1549  Brynna Pukis              =  +0.02      166  |   -1.24 2596 |   +1.27  471 |   +8.74  819 |  Idaho
1550  Summah Hanson             =  +0.02      157  |   -0.69 2191 |   +0.71  844 |   +2.37 1269 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Neso Anisiobi             =  +0.02      205  |   +0.34 1217 |   -0.31 1919 |   -8.97 2154 |  Little Rock
1552  Anna Habra                =  +0.02      247  |   -0.78 2271 |   +0.81  774 |  -12.06 2349 |  Eastern Mich.
1553  Alanna Benoit             =  +0.02      159  |   -0.40 1912 |   +0.42 1125 |   -5.88 1925 |  Quinnipiac
1554  Janyah Bohanon            =  +0.02      310  |   +0.58 1041 |   -0.56 2162 |  -12.73 2389 |  Eastern Ill.
1555  KaMyra Barber             =  +0.02      191  |   +0.05 1469 |   -0.03 1597 |   +2.69 1239 |  North Texas
1556  Jordyn Dyer               =  +0.02      216  |   -0.47 1967 |   +0.49 1069 |   -6.71 1979 |  Pacific
1557  Emani Bennett             =  +0.01      340  |   +1.12  654 |   -1.11 2614 |   -8.09 2086 |  Kansas City
1558  Cortney Howell            =  +0.01      132  |   -0.73 2228 |   +0.74  824 |   -3.36 1725 |  Manhattan
1559  Halle Dolliver            =  +0.01      280  |   +0.77  886 |   -0.76 2335 |   -4.74 1835 |  Omaha
1560  Amani Williams            =  +0.01       92  |   -0.03 1543 |   +0.04 1521 |   -6.75 1985 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Mya Moore                 =  +0.01      123  |   -0.67 2166 |   +0.67  879 |   +3.38 1182 |  Xavier
1562  Emma Zuccon               =  +0.00      151  |   +0.52 1092 |   -0.52 2111 |   -1.76 1611 |  UAlbany
1563  Teagan Erickson           =  +0.00       96  |   +0.40 1171 |   -0.40 2002 |   -5.84 1922 |  Montana St.
1564  Julia Wilson              =  -0.00      106  |   +0.79  872 |   -0.79 2362 |   +2.64 1244 |  Gonzaga
1565  Aniyah Riddell            =  -0.01      100  |   +0.49 1107 |   -0.50 2097 |   +7.20  913 |  Idaho
1566  Anika Hyland              =  -0.01      112  |   -0.36 1864 |   +0.35 1195 |   -5.94 1929 |  SFA
1567  Eunicia Salgado           =  -0.02      311  |   +0.34 1214 |   -0.36 1970 |   +2.22 1279 |  Boston College
1568  Olivia McGhee             =  -0.02      160  |   -0.38 1880 |   +0.36 1186 |   +6.31  965 |  Virginia
1569  Joy Madison-Key           =  -0.02      207  |   -0.18 1679 |   +0.16 1384 |   +8.07  853 |  Louisiana Tech
1570  Idaysia Mercer            =  -0.02      139  |   -0.16 1659 |   +0.14 1414 |   -3.67 1757 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Francesca Schiro          =  -0.03      363  |   +0.30 1250 |   -0.33 1933 |   +0.20 1452 |  Siena
1572  Zuri Ransom               =  -0.03      178  |   -0.86 2327 |   +0.83  753 |   -2.13 1642 |  Western Mich.
1573  Carol Silva               =  -0.03      225  |   -0.01 1525 |   -0.02 1592 |   +1.89 1311 |  Bowling Green
1574  Helen Holley              =  -0.04      166  |   -0.04 1548 |   -0.00 1568 |   -7.41 2036 |  Ball St.
1575  Zamyra Goode              =  -0.04       82  |   +0.22 1320 |   -0.25 1835 |   -4.48 1812 |  North Ala.
1576  Giana Hoddinott           =  -0.04      151  |   -0.52 2029 |   +0.48 1074 |   -1.23 1577 |  Rider
1577  Aliyah Green              =  -0.04      137  |   -0.51 2017 |   +0.47 1081 |  -10.04 2226 |  North Dakota
1578  Janna Vogelaar            =  -0.04      204  |   +0.13 1389 |   -0.17 1757 |   -3.76 1762 |  Col. of Charleston
1579  Luna Ueda                 =  -0.04      275  |   -0.54 2040 |   +0.49 1065 |   +0.27 1450 |  Eastern Ky.
1580  Frances Ulysse            =  -0.04      205  |   +1.22  605 |   -1.26 2709 |   -1.75 1609 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Aicha Bah                 =  -0.05      192  |   -0.19 1686 |   +0.14 1408 |   -5.21 1866 |  Washington St.
1582  Madison Fitzgibbon        =  -0.05      279  |   +0.55 1072 |   -0.60 2193 |   -4.75 1836 |  Milwaukee
1583  Layla Gold                =  -0.05      194  |   -0.43 1943 |   +0.38 1163 |   -8.81 2140 |  Oakland
1584  Beautiful Waheed          =  -0.05      209  |   -0.74 2235 |   +0.69  867 |   +7.96  863 |  Arkansas
1585  Gianna Angiolet           =  -0.05      198  |   +0.05 1468 |   -0.11 1680 |   -9.72 2207 |  UTRGV
1586  Cherish Haywood           =  -0.05      192  |   -0.59 2093 |   +0.53 1012 |   -1.61 1602 |  Radford
1587  Lucia Sotelo Miguez       =  -0.06       87  |   -0.64 2139 |   +0.58  967 |   +0.61 1414 |  VCU
1588  Olivia Stephens           =  -0.06      106  |   +0.14 1382 |   -0.20 1794 |   +0.55 1423 |  Utah Valley
1589  Alex Newson               =  -0.07      210  |   +0.36 1195 |   -0.43 2034 |   +6.22  971 |  Rhode Island
1590  Sophie Lentfer            =  -0.07      199  |   -0.80 2284 |   +0.73  830 |   -0.56 1515 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Marina Radocaj            =  -0.07       97  |   -0.67 2172 |   +0.60  948 |   -8.68 2125 |  Pacific
1592  Nevaeh Caffey             =  -0.08      357  |   +0.93  770 |   -1.01 2540 |   +6.61  941 |  Missouri
1593  Morgan Borgstadt          =  -0.08      227  |   -1.83 2909 |   +1.75  273 |   -6.11 1942 |  UIW
1594  Elizabeth Lavoie          =  -0.08      136  |   -0.14 1641 |   +0.07 1496 |   +3.18 1201 |  New Hampshire
1595  Nyla McFadden             =  -0.08      190  |   -0.04 1549 |   -0.05 1615 |   +7.27  909 |  UCF
1596  Kirstine Munk             =  -0.09      194  |   -0.51 2009 |   +0.42 1132 |  -12.51 2381 |  Portland St.
1597  Jacklynn Hosier           =  -0.09      263  |   +1.27  590 |   -1.36 2757 |   -0.15 1480 |  Vermont
1598  Madyson Elliott           =  -0.09      125  |   +0.16 1368 |   -0.25 1833 |   -7.00 2004 |  Kennesaw St.
1599  Talasia Thomas            =  -0.09      152  |   -0.03 1541 |   -0.07 1637 |   -7.45 2040 |  Kansas City
1600  T'yana Todd               =  -0.09      259  |   +0.72  924 |   -0.82 2377 |   +2.98 1216 |  Grand Canyon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Yahmani McKayle           =  -0.10      311  |   -0.18 1678 |   +0.08 1479 |   -2.83 1691 |  Massachusetts
1602  Toni Smith                =  -0.10       95  |   +0.60 1026 |   -0.70 2288 |   -5.95 1930 |  American
1603  Karis Thomas              =  -0.10      212  |   +0.21 1325 |   -0.31 1910 |   -0.53 1512 |  Purdue Fort Wayne
1604  Alexis Eberz              =  -0.10      182  |   +0.90  794 |   -1.00 2533 |   -0.45 1501 |  Villanova
1605  Mylea Monahan             =  -0.10      279  |   -0.94 2394 |   +0.84  738 |   -5.80 1916 |  Drake
1606  Mar'Cyah Willis           =  -0.11       89  |   +0.09 1426 |   -0.20 1791 |  -10.51 2252 |  Sam Houston
1607  Sarah Taub                =  -0.11       92  |   -0.81 2295 |   +0.70  858 |  -10.11 2228 |  McNeese
1608  Aliyah Duval              =  -0.11      151  |   +0.31 1235 |   -0.43 2032 |  -16.75 2582 |  Oral Roberts
1609  Ally Timm                 =  -0.11      340  |   +0.92  777 |   -1.03 2559 |   +6.44  953 |  DePaul
1610  Josie Gilvin              =  -0.11      226  |   -0.21 1705 |   +0.10 1462 |   -0.78 1536 |  Western Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Kya Smith                 =  -0.12      265  |   -0.15 1648 |   +0.03 1528 |   +0.76 1399 |  Army West Point
1612  Magda Freire              =  -0.12      113  |   -0.18 1671 |   +0.06 1502 |   -0.51 1510 |  Dartmouth
1613  Dany Diaz                 =  -0.12      154  |   -0.82 2306 |   +0.70  853 |   +0.15 1459 |  Siena
1614  Kiaya Davis               =  -0.12      139  |   +0.59 1034 |   -0.71 2293 |   -7.73 2058 |  Campbell
1615  Valencia Fontenelle-Posso =  -0.12      251  |   -0.30 1804 |   +0.17 1373 |  -13.58 2434 |  McNeese
1616  Mia Mancini               =  -0.12      266  |   -0.17 1667 |   +0.05 1510 |   +6.31  964 |  Bryant
1617  Anna Bassett              =  -0.13      175  |   -0.34 1840 |   +0.21 1335 |   -0.78 1535 |  UC Davis
1618  Kennedy Hall              =  -0.13       98  |   -0.33 1833 |   +0.20 1341 |   -7.13 2014 |  Hampton
1619  Clara Koulibaly           =  -0.13      134  |   -0.22 1711 |   +0.08 1478 |   -3.01 1702 |  Wichita St.
1620  Brooke Nichelson          =  -0.13      132  |   -0.07 1576 |   -0.06 1634 |   +0.37 1438 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Kaylee Yarbrough          =  -0.14      220  |   -0.35 1849 |   +0.21 1334 |  -10.24 2235 |  Samford
1622  Hannah Robbins            =  -0.14      193  |   -0.26 1758 |   +0.12 1436 |   +2.33 1270 |  Weber St.
1623  Maayan Cohen              =  -0.14      199  |   +0.15 1372 |   -0.29 1882 |   +5.06 1053 |  Middle Tenn.
1624  Desireck Nieves           =  -0.14      241  |   -0.44 1945 |   +0.30 1244 |  -12.61 2387 |  Stetson
1625  Anja Ekstrom              =  -0.14      162  |   +1.01  732 |   -1.14 2635 |   -9.13 2171 |  McNeese
1626  Myriam Traore             =  -0.14      238  |   -0.49 1993 |   +0.35 1197 |   -0.23 1487 |  Robert Morris
1627  Brenna Burk               =  -0.14      251  |   -0.51 2013 |   +0.37 1177 |   -9.45 2186 |  Little Rock
1628  Sidney Quinn              =  -0.15       85  |   -0.40 1913 |   +0.26 1284 |   -4.25 1801 |  Navy
1629  Marya Hudgins             =  -0.15      108  |   -0.38 1887 |   +0.24 1305 |  +13.27  590 |  West Virginia
1630  Destiny Lewis             =  -0.15       87  |   -0.93 2386 |   +0.79  781 |  -19.24 2693 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Kayla Washington          =  -0.15      107  |   +0.83  832 |   -0.98 2523 |   -6.99 2003 |  Longwood
1632  Yirsy Quéliz              =  -0.15      242  |   -0.75 2248 |   +0.61  946 |   +0.74 1404 |  Northeastern
1633  Daisia Mitchell           =  -0.15      208  |   -1.51 2756 |   +1.36  429 |   -2.59 1673 |  App State
1634  Kobi Barnes               =  -0.15      194  |   +1.07  691 |   -1.22 2684 |   +2.47 1256 |  West Ga.
1635  Leah West                 =  -0.15       84  |   +0.79  870 |   -0.94 2481 |  -11.02 2281 |  Belmont
1636  Ave Odegard               =  -0.15      130  |   +0.40 1166 |   -0.55 2155 |  -10.22 2234 |  Saint Mary's (CA)
1637  Tiani Ellison             =  -0.16      141  |   -0.11 1612 |   -0.04 1611 |   -5.50 1893 |  Central Ark.
1638  Shelcie LeBlanc           =  -0.16      139  |   -0.18 1674 |   +0.02 1545 |   +0.06 1465 |  Nicholls
1639  Chikae Desdunes           =  -0.16      152  |   -1.13 2518 |   +0.98  634 |  +10.02  737 |  Rutgers
1640  Gabby Mundy               =  -0.16      148  |   +0.22 1313 |   -0.38 1989 |   -5.40 1886 |  Wofford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Kamryn Mafua              =  -0.16       82  |   +0.48 1115 |   -0.64 2227 |   +5.86  998 |  Utah
1642  Charia Smith              =  -0.16      327  |   +0.81  854 |   -0.98 2518 |   +0.16 1457 |  Bradley
1643  Ella Brow                 =  -0.16       84  |   +0.13 1391 |   -0.29 1892 |  +17.26  445 |  Baylor
1644  Hope Counts               =  -0.16      185  |   +0.20 1327 |   -0.36 1971 |  -10.84 2272 |  Lipscomb
1645  Miya Giles-Jones          =  -0.16      156  |   -0.01 1533 |   -0.15 1734 |  -10.04 2225 |  Florida A&M
1646  Kat Righeimer             =  -0.16      144  |   +2.23  235 |   -2.40 3057 |   +0.44 1429 |  Northwestern
1647  Celena Grant              =  -0.16      173  |   +0.37 1190 |   -0.53 2132 |   -5.39 1882 |  Canisius
1648  Quinn Boettinger          =  -0.17      174  |   -0.04 1546 |   -0.13 1712 |   -4.58 1823 |  Navy
1649  Lily Graves               =  -0.17      129  |   -0.84 2314 |   +0.67  878 |  -11.80 2333 |  Southern Ind.
1650  Mary Copple               =  -0.17       98  |   -1.23 2588 |   +1.07  586 |   -5.01 1849 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Shariah Gailes            =  -0.17      190  |   +1.08  679 |   -1.25 2703 |   -5.25 1871 |  Canisius
1652  Camri Hobbs               =  -0.17      145  |   +0.31 1241 |   -0.48 2078 |   +7.35  904 |  Western Caro.
1653  Hanna Medina Kajevic      =  -0.17      118  |   -1.29 2629 |   +1.12  555 |   +3.24 1198 |  Cleveland St.
1654  Kimora Jenkins            =  -0.17      105  |   +0.14 1378 |   -0.32 1923 |   -2.91 1693 |  Mercer
1655  Aliya McIver              =  -0.17      246  |   -0.81 2298 |   +0.64  914 |   -1.11 1569 |  Rider
1656  Caia Rose                 =  -0.18      173  |   -0.48 1972 |   +0.30 1241 |   +9.51  769 |  Wisconsin
1657  Joi Williams              =  -0.18      281  |   +0.72  926 |   -0.90 2441 |   -2.97 1700 |  App State
1658  Denza Allen               =  -0.18      182  |   -0.28 1785 |   +0.10 1460 |   -6.71 1980 |  Valparaiso
1659  Princess Moody            =  -0.18      309  |   -1.43 2711 |   +1.25  485 |   -4.76 1837 |  Providence
1660  Wilma Tuomi               =  -0.18      226  |   -0.46 1961 |   +0.28 1258 |   -0.93 1545 |  Iona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Jelena Savic              =  -0.18      205  |   -0.59 2095 |   +0.41 1143 |   +4.56 1090 |  Sacramento St.
1662  Nevaeh Scott              =  -0.19      244  |   -0.13 1627 |   -0.06 1631 |   -3.89 1773 |  ULM
1663  Rita Nazario              =  -0.19      196  |   +0.05 1465 |   -0.24 1829 |   -5.08 1853 |  CSUN
1664  Angelina Nice             =  -0.19      249  |   -0.89 2346 |   +0.70  852 |   -4.01 1781 |  Radford
1665  Emma Zuniga               =  -0.19      232  |   +0.87  811 |   -1.06 2586 |  -11.89 2341 |  Portland St.
1666  Kendal Brueggen           =  -0.19      164  |   -0.22 1717 |   +0.03 1536 |   +2.14 1293 |  Missouri St.
1667  Sienna Papanastasiou-Thom =  -0.19      239  |   +1.25  597 |   -1.44 2797 |   -0.69 1527 |  Vermont
1668  Karissa Antoine           =  -0.20      191  |   +0.21 1321 |   -0.41 2016 |   -0.54 1514 |  Siena
1669  Skylie Barker             =  -0.20       83  |   +0.75  896 |   -0.94 2482 |   -3.43 1736 |  Idaho St.
1670  Inés Sotelo Míguez        =  -0.20      353  |   -0.30 1810 |   +0.11 1456 |   -5.09 1854 |  Stanford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Alana Rouser              =  -0.20      150  |   +0.03 1491 |   -0.23 1822 |   -3.18 1713 |  Charlotte
1672  Kyraha Parnell            =  -0.20      125  |   +0.07 1443 |   -0.28 1871 |   +7.06  918 |  Furman
1673  Peyton Jones              =  -0.20      203  |   +0.06 1455 |   -0.27 1856 |   +9.72  756 |  Utah
1674  Georgi Buzzetti           =  -0.21      101  |   -0.02 1538 |   -0.18 1774 |   -4.00 1779 |  North Florida
1675  Fatima Ibrahim            =  -0.21      137  |   +0.29 1257 |   -0.50 2098 |   +4.79 1077 |  Dayton
1676  Angel Jones               =  -0.21      246  |   -1.49 2750 |   +1.29  462 |   -3.39 1733 |  Hofstra
1677  Deja Evans                =  -0.21      241  |   +0.09 1423 |   -0.30 1903 |   -5.86 1924 |  Saint Joseph's
1678  Mary Carden               =  -0.21       90  |   -0.24 1746 |   +0.03 1527 |   -0.54 1513 |  Cincinnati
1679  Grace O'Sullivan          =  -0.21      277  |   +0.66  978 |   -0.87 2426 |   +2.45 1260 |  Princeton
1680  Carla Viegas              =  -0.21      316  |   +0.61 1023 |   -0.82 2387 |   +4.19 1122 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Maria Serrano             =  -0.22      125  |   -0.70 2208 |   +0.49 1067 |  -15.69 2534 |  Evansville
1682  Klarissa Goode            =  -0.22      135  |   +0.75  898 |   -0.97 2509 |   -3.35 1724 |  Binghamton
1683  Keelie O'Hollaren         =  -0.22      326  |   -0.05 1557 |   -0.17 1753 |   +1.65 1329 |  Air Force
1684  Madilyn Dogs              =  -0.22      235  |   -1.09 2482 |   +0.86  719 |   +2.22 1280 |  NJIT
1685  Kiarra McElrath           =  -0.22      242  |   -1.60 2817 |   +1.38  420 |   -6.67 1975 |  Hampton
1686  Jaidyn Elam               =  -0.23       82  |   -0.80 2291 |   +0.58  975 |   -2.92 1695 |  Arkansas St.
1687  Katlin Kangur             =  -0.23       92  |   +0.37 1191 |   -0.60 2189 |   +5.61 1014 |  Idaho
1688  ZaRihanna Rudolph         =  -0.23      184  |   +0.47 1119 |   -0.70 2279 |   -4.80 1841 |  Jacksonville
1689  Isabel Joao               =  -0.23      235  |   -0.58 2091 |   +0.35 1193 |   +1.88 1312 |  UTEP
1690  Morgan Matthews           =  -0.23      228  |   -0.17 1663 |   -0.07 1638 |   +0.53 1424 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Caitlin Frost             =  -0.23      191  |   -0.10 1604 |   -0.13 1714 |   +1.87 1314 |  Stony Brook
1692  Hillary Dawson            =  -0.24      141  |   -0.10 1598 |   -0.14 1722 |   +7.90  867 |  Louisiana Tech
1693  Taylor Smith              =  -0.24      287  |   +0.64  992 |   -0.88 2433 |   -0.18 1483 |  Gonzaga
1694  Cristina Osazuwa          =  -0.24      162  |   -0.17 1662 |   -0.07 1647 |   +8.44  834 |  Kansas St.
1695  Jing Xuan Zheng           =  -0.24      285  |   -0.55 2060 |   +0.31 1231 |  -11.81 2334 |  Tennessee St.
1696  Eanae Dagons              =  -0.24      240  |   -0.88 2339 |   +0.64  913 |   +0.78 1397 |  Indiana St.
1697  Peyton White              =  -0.25       99  |   -0.69 2196 |   +0.45 1098 |   -5.50 1895 |  Towson
1698  Samantha Serrano          =  -0.25      145  |   -0.67 2168 |   +0.42 1130 |   -7.81 2063 |  East Texas A&M
1699  Joi Johnson               =  -0.25       94  |   +0.02 1497 |   -0.27 1865 |  -11.30 2300 |  Jackson St.
1700  Caroline Lyles            =  -0.25      185  |   -0.87 2331 |   +0.61  938 |   -9.78 2212 |  Tarleton St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Mya Wardle                =  -0.25      383  |   -1.09 2487 |   +0.83  746 |   -1.27 1582 |  Bradley
1702  Maya Woodson              =  -0.25      159  |   -0.76 2249 |   +0.50 1049 |   -7.60 2050 |  Hampton
1703  Amber Scalia              =  -0.26      187  |   -0.72 2223 |   +0.46 1092 |   +9.78  753 |  Miami (OH)
1704  Maya Thompson             =  -0.26      132  |   +1.79  363 |   -2.04 2999 |   -6.28 1950 |  New Mexico
1705  Maren Schmotzer           =  -0.26      168  |   -0.72 2217 |   +0.46 1093 |  -12.56 2385 |  UNI
1706  Kenleigh Woods            =  -0.26      276  |   -0.66 2163 |   +0.40 1147 |   -0.73 1533 |  Eastern Ky.
1707  Clearia Peterson          =  -0.26      131  |   -1.06 2476 |   +0.80  776 |   +5.25 1040 |  Austin Peay
1708  Dora Kastl                =  -0.26      174  |   +0.06 1457 |   -0.33 1932 |   +0.60 1417 |  Yale
1709  Eva Wilkerson             =  -0.27      202  |   -1.27 2619 |   +1.00  625 |   -4.55 1820 |  Towson
1710  Emerie Bohanon            =  -0.27       96  |   -0.01 1530 |   -0.26 1845 |   -2.26 1650 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Liv Yergensen             =  -0.27      127  |   -1.24 2598 |   +0.97  639 |   -6.91 1997 |  Pacific
1712  Braxcynn Baker            =  -0.27      284  |   -0.76 2254 |   +0.49 1064 |   +3.66 1164 |  Southern Ill.
1713  Mya Skoff                 =  -0.28      303  |   +0.46 1126 |   -0.73 2315 |   -3.57 1747 |  Omaha
1714  Celaine Ricco             =  -0.28      115  |   -0.80 2285 |   +0.53 1027 |  +11.12  680 |  Syracuse
1715  Chloe Vasquez             =  -0.28      314  |   -0.38 1879 |   +0.10 1467 |   -1.71 1607 |  Iona
1716  Paris Lauro               =  -0.28      115  |   +0.44 1141 |   -0.72 2297 |   +1.05 1376 |  Weber St.
1717  Gabby Wilke               =  -0.28      158  |   -0.56 2063 |   +0.28 1261 |   -7.32 2031 |  Loyola Chicago
1718  JaKayla Thompson          =  -0.28      173  |   -1.46 2734 |   +1.18  525 |   -6.01 1933 |  Liberty
1719  Jayla McClinton           =  -0.28      174  |   +0.63 1010 |   -0.91 2457 |   -8.28 2096 |  SIUE
1720  Isobel Bunyan             =  -0.28      100  |   -0.81 2300 |   +0.53 1019 |   -5.92 1927 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Alaina Dadzie             =  -0.28      106  |   +0.99  740 |   -1.28 2715 |   -0.36 1497 |  Bucknell
1722  Makayla Jackson           =  -0.29      316  |   -0.65 2149 |   +0.36 1178 |   -4.13 1794 |  Detroit Mercy
1723  Tina Njike                =  -0.29      262  |   -0.46 1959 |   +0.17 1374 |   +2.37 1267 |  Penn
1724  Sydney-James Desroches    =  -0.29      215  |   -0.90 2357 |   +0.61  939 |   -0.20 1484 |  ETSU
1725  Blayke Brackens           =  -0.30      114  |   -0.48 1985 |   +0.19 1360 |   -7.02 2006 |  East Texas A&M
1726  Carolina Williams         =  -0.30      248  |   -0.48 1976 |   +0.18 1367 |   +4.03 1134 |  New Hampshire
1727  Shakirah Edwards          =  -0.30      222  |   -0.75 2239 |   +0.45 1099 |   -7.88 2070 |  Troy
1728  Naia Tanuvasa             =  -0.30      195  |   -0.61 2116 |   +0.30 1236 |   -0.12 1477 |  Utah Valley
1729  Hayden Hearst             =  -0.31       99  |   +0.50 1101 |   -0.81 2376 |  +13.60  579 |  Texas St.
1730  Quinn Eubank              =  -0.31      289  |   -0.27 1768 |   -0.05 1616 |   -9.53 2192 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Trinity Massenberg        =  -0.31      190  |   +0.01 1513 |   -0.32 1928 |   +0.05 1467 |  George Mason
1732  Olivia Fleming            =  -0.31      271  |   -0.55 2058 |   +0.24 1302 |   -5.70 1913 |  Lehigh
1733  Stacy Chovino             =  -0.32      235  |   -0.42 1927 |   +0.10 1469 |   +4.10 1128 |  New Mexico St.
1734  Chloe Mann                =  -0.32      249  |   -0.45 1953 |   +0.13 1423 |   +1.07 1374 |  Grand Canyon
1735  Kendall Barnes            =  -0.32      110  |   -0.30 1803 |   -0.02 1593 |   -5.49 1892 |  Milwaukee
1736  Paige Engels              =  -0.32      156  |   -0.20 1696 |   -0.12 1698 |   -6.22 1947 |  Cornell
1737  Makayla Johnson           =  -0.33      248  |   -1.20 2567 |   +0.88  705 |   +1.29 1356 |  George Mason
1738  Aoibhe Gormley            =  -0.33      146  |   +0.16 1362 |   -0.49 2084 |   -4.20 1798 |  Boston U.
1739  Johlana Tatum             =  -0.33      143  |   -0.95 2406 |   +0.62  929 |  -13.15 2415 |  Grambling
1740  Jalyn Brown               =  -0.33      223  |   +0.87  812 |   -1.21 2673 |   -1.73 1608 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Rosa Smith                =  -0.33      176  |   -0.85 2321 |   +0.52 1033 |   +0.68 1409 |  UC San Diego
1742  Rezia Castillo            =  -0.33      232  |   -0.30 1808 |   -0.03 1601 |   -4.52 1816 |  East Texas A&M
1743  Katelyn Field             =  -0.34       90  |   +0.22 1314 |   -0.56 2159 |   +2.20 1284 |  Oregon St.
1744  Lorena Awou               =  -0.34      116  |   +0.08 1435 |   -0.42 2030 |  +21.74  317 |  Baylor
1745  Claudia Fiel              =  -0.34      231  |   -0.86 2322 |   +0.51 1039 |   +0.79 1396 |  Iona
1746  Sofia Vitucci             =  -0.35      252  |   +1.06  700 |   -1.41 2783 |   -4.54 1819 |  Canisius
1747  Milagros Morell           =  -0.35      176  |   +0.34 1213 |   -0.70 2277 |   -7.07 2009 |  Oakland
1748  Sydney Mobley             =  -0.35      150  |   -0.12 1618 |   -0.24 1827 |  +13.22  593 |  Ohio St.
1749  Khloe Lemon               =  -0.35      194  |   -0.50 2004 |   +0.15 1404 |   +4.93 1061 |  High Point
1750  Paula Pique               =  -0.35      303  |   -0.05 1563 |   -0.30 1902 |   +1.47 1343 |  Cleveland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Maddie Heiss              =  -0.36      280  |   +0.18 1342 |   -0.54 2137 |   -7.28 2027 |  Wofford
1752  Shyla Montgomery          =  -0.36      300  |   -0.93 2379 |   +0.57  984 |   +1.77 1321 |  UAlbany
1753  Destinee Salgado          =  -0.36      119  |   +0.29 1260 |   -0.64 2232 |   -3.39 1734 |  Charlotte
1754  Olivia Shaughnessy        =  -0.36      143  |   -1.70 2852 |   +1.34  439 |   -0.58 1518 |  Loyola Maryland
1755  Carla Ramirez             =  -0.36      339  |   -1.02 2447 |   +0.66  888 |   -6.83 1991 |  New Haven
1756  Sanai Tyler               =  -0.36      100  |   -0.33 1831 |   -0.03 1599 |   +0.80 1394 |  Monmouth
1757  Sam Wills                 =  -0.36      110  |   +0.03 1486 |   -0.39 1999 |   -4.68 1829 |  Harvard
1758  Mary Gibbons              =  -0.36      243  |   -0.60 2108 |   +0.24 1304 |   -5.86 1923 |  Navy
1759  Keyarah Rainey            =  -0.36       88  |   +0.64 1005 |   -1.00 2529 |   -3.68 1758 |  Towson
1760  Jamiria Jones             =  -0.36      205  |   -0.90 2352 |   +0.54 1007 |   +0.48 1426 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Addison Rhodes            =  -0.36      176  |   -0.52 2027 |   +0.16 1396 |   +2.44 1263 |  Fairfield
1762  Grace Carstensen          =  -0.37      122  |   -1.23 2584 |   +0.86  723 |   -8.04 2082 |  Fla. Atlantic
1763  Aidan Langley             =  -0.37      201  |   -0.27 1773 |   -0.10 1675 |   -1.49 1594 |  Loyola Maryland
1764  Chloe Escanillas          =  -0.37      170  |   +0.43 1154 |   -0.80 2365 |   -5.18 1861 |  Marist
1765  Mikayla Johnson           =  -0.37      127  |   +0.18 1347 |   -0.55 2153 |   +9.15  797 |  UCF
1766  Karis Finley              =  -0.38      159  |   -0.72 2225 |   +0.35 1198 |   -5.51 1896 |  Drake
1767  AISSATOU.KEITA            =  -0.38       87  |   -0.68 2178 |   +0.30 1242 |   +2.62 1246 |  New Mexico St.
1768  Bolanle Yussuf            =  -0.38      108  |   -0.68 2184 |   +0.30 1237 |  +11.16  677 |  BYU
1769  Charlotte Tuhy            =  -0.38      117  |   +0.08 1437 |   -0.46 2060 |   -5.66 1909 |  Stanford
1770  Alexandra Eldredge        =  -0.38      147  |   -1.62 2828 |   +1.24  490 |   +0.37 1437 |  Dartmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Drew Jordon               =  -0.39      144  |   -1.41 2699 |   +1.02  614 |   -7.18 2018 |  New Mexico
1772  Carsyn Swaney             =  -0.39      170  |   -0.37 1875 |   -0.02 1579 |   -3.45 1738 |  Middle Tenn.
1773  Elizabeth Abiara          =  -0.39      172  |   +0.43 1152 |   -0.82 2380 |   +3.35 1187 |  Sacramento St.
1774  Emily Bratton             =  -0.39      189  |   +0.25 1293 |   -0.63 2220 |   -2.40 1663 |  Marshall
1775  Karsen Marshall           =  -0.39      199  |   -0.88 2340 |   +0.50 1056 |   +0.40 1435 |  Indiana St.
1776  Fernanda Ovalle           =  -0.39      270  |   -0.22 1716 |   -0.17 1758 |  -13.46 2431 |  Eastern Mich.
1777  Olivia Kulyk              =  -0.39      191  |   -1.34 2654 |   +0.94  656 |   -2.39 1659 |  Fordham
1778  Kiara Croskey             =  -0.39      189  |   -1.55 2785 |   +1.16  533 |   +5.73 1006 |  Austin Peay
1779  Logan Luebbers Palmer     =  -0.40      167  |   -0.04 1551 |   -0.36 1956 |   -5.07 1852 |  Radford
1780  Yaiza Paredes Diaz        =  -0.40      138  |   -0.56 2066 |   +0.16 1389 |   +4.82 1072 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Kiyoko Proctor            =  -0.40      311  |   -0.73 2231 |   +0.33 1211 |   -7.11 2011 |  SIUE
1782  Jadeah Marshall           =  -0.40      113  |   -0.35 1851 |   -0.05 1624 |   -5.90 1926 |  Buffalo
1783  Aurelie Vanderstraeten    =  -0.40      151  |   -0.65 2147 |   +0.25 1290 |   -2.24 1648 |  Bowling Green
1784  Caylee Simpson            =  -0.40      139  |   -1.06 2473 |   +0.66  891 |  -13.51 2433 |  Alabama St.
1785  Emma Najjuma              =  -0.40      133  |   -0.34 1845 |   -0.06 1630 |   +1.15 1367 |  Santa Clara
1786  Emma Deste                =  -0.40      106  |   -0.65 2150 |   +0.25 1295 |  -16.83 2585 |  North Ala.
1787  Jaeda Wilson              =  -0.41      192  |   -0.14 1636 |   -0.27 1854 |   -1.19 1576 |  George Washington
1788  Ella Mahaffey             =  -0.41      198  |   +0.09 1427 |   -0.50 2095 |   -5.50 1894 |  Colgate
1789  Destini Craig             =  -0.41      257  |   +1.03  720 |   -1.44 2793 |   -1.89 1620 |  IU Indy
1790  Arynn Finley              =  -0.41      188  |   -1.56 2792 |   +1.15  541 |   -1.92 1622 |  Arizona


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  D'Asia Thomas-Harris      =  -0.41      221  |   -0.23 1737 |   -0.18 1764 |   +8.78  817 |  Arkansas
1792  Nina Horvath              =  -0.42      109  |   -0.82 2304 |   +0.40 1145 |   -4.71 1831 |  East Texas A&M
1793  Tegan Young               =  -0.42      122  |   -0.13 1635 |   -0.29 1881 |   -3.64 1754 |  UC Davis
1794  Amiyah Buchanan           =  -0.42      160  |   +0.24 1296 |   -0.67 2247 |  -14.30 2460 |  Southern Ind.
1795  Aisha Dabo                =  -0.42      133  |   -0.53 2035 |   +0.11 1457 |   -1.45 1592 |  Drexel
1796  Briana Rivera             =  -0.42      261  |   -0.58 2087 |   +0.16 1394 |  -10.36 2240 |  Samford
1797  Asa Wolfram               =  -0.43      147  |   -0.32 1818 |   -0.11 1685 |   +1.48 1342 |  Idaho St.
1798  Denver Carlton            =  -0.43      174  |   -0.24 1740 |   -0.19 1778 |   +1.25 1358 |  William & Mary
1799  Mallory McQuietor         =  -0.43      222  |   -0.23 1732 |   -0.20 1792 |  -12.73 2390 |  Denver
1800  Jada Kennedy              =  -0.43      116  |   +0.96  757 |   -1.40 2777 |   +6.18  975 |  Portland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Hannah Coons              =  -0.44      148  |   +0.69  950 |   -1.13 2629 |  -17.53 2612 |  Oral Roberts
1802  Laura Silva               =  -0.44      227  |   -1.20 2568 |   +0.77  794 |   -5.69 1910 |  Winthrop
1803  Tamar Bargal              =  -0.44       87  |   -0.15 1649 |   -0.29 1885 |   -7.78 2061 |  San Jose St.
1804  Audreonia Benson          =  -0.44      158  |   -1.21 2570 |   +0.77  792 |   -3.37 1727 |  Arkansas St.
1805  Malaya Jones              =  -0.44      315  |   -1.15 2531 |   +0.71  847 |   -1.12 1571 |  Louisiana
1806  Lina Falk                 =  -0.45      272  |   -0.91 2366 |   +0.47 1088 |   -1.35 1586 |  Pepperdine
1807  Kodee Williams-Sefo       =  -0.45      148  |   -0.56 2069 |   +0.11 1448 |   +2.12 1294 |  Xavier
1808  Alayna Kraus              =  -0.45      177  |   -0.41 1917 |   -0.04 1608 |   -0.14 1478 |  San Diego St.
1809  Charish Thompson          =  -0.46      190  |   -0.52 2028 |   +0.06 1497 |   -3.40 1735 |  Charlotte
1810  Chanel Ndi                =  -0.46       97  |   -0.10 1594 |   -0.36 1961 |   -8.40 2109 |  Col. of Charleston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Sarah Miller              =  -0.46      147  |   -0.96 2408 |   +0.50 1051 |   -1.11 1570 |  UC Irvine
1812  Jaida Mcdonald            =  -0.46      137  |   -1.09 2481 |   +0.62  931 |   -8.28 2095 |  Old Dominion
1813  Liz Freihofer             =  -0.46      316  |   -0.66 2164 |   +0.20 1346 |   -0.66 1524 |  Eastern Ky.
1814  Tyana Walker              =  -0.46      233  |   -0.20 1698 |   -0.26 1851 |   +1.29 1357 |  Elon
1815  Sophia Loden              =  -0.47      194  |   +0.19 1332 |   -0.66 2240 |  -15.30 2518 |  Southern Ind.
1816  Lexi Carlsen              =  -0.47      192  |   +0.69  952 |   -1.16 2647 |   -8.23 2091 |  Drake
1817  Emerald Parker            =  -0.47      223  |   -0.59 2092 |   +0.12 1441 |  +10.09  731 |  Texas A&M
1818  Abigail Holtman           =  -0.47      244  |   -0.57 2074 |   +0.10 1465 |   +1.18 1365 |  Mercer
1819  Finley van Bree           =  -0.47      115  |   -0.30 1811 |   -0.17 1751 |   +4.62 1088 |  Western Caro.
1820  Aniya Palmer              =  -0.47      127  |   -1.46 2731 |   +0.99  630 |   -9.45 2187 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Zaniah Zellous            =  -0.47       86  |   -0.39 1898 |   -0.08 1656 |   -8.83 2144 |  East Carolina
1822  Linda Amaning             =  -0.47      144  |   -0.51 2014 |   +0.04 1526 |   -6.12 1943 |  Central Ark.
1823  Maria Mejia               =  -0.48      101  |   -0.48 1978 |   +0.00 1565 |  -12.96 2404 |  UC Riverside
1824  Peyton Hoblock            =  -0.48      137  |   -0.91 2364 |   +0.43 1116 |   -0.26 1491 |  Dartmouth
1825  Ofek Talker               =  -0.48      128  |   +0.17 1358 |   -0.65 2234 |   +5.64 1012 |  DePaul
1826  Madison Carlton           =  -0.48      176  |   +0.13 1390 |   -0.61 2204 |  +10.03  735 |  Houston
1827  Abbie Boutilier           =  -0.48      204  |   -1.86 2920 |   +1.38  421 |  -14.76 2490 |  Eastern Ill.
1828  Antil Snoddy              =  -0.49      109  |   -0.52 2026 |   +0.03 1531 |   +2.73 1233 |  Missouri St.
1829  Jada Graves               =  -0.49      141  |   -1.27 2618 |   +0.78  783 |  -11.45 2307 |  Lamar University
1830  Emory Klatt               =  -0.49      202  |   +0.70  947 |   -1.19 2660 |  -11.81 2335 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Gracie Gallegos           =  -0.49      243  |   -0.49 1991 |   -0.00 1570 |   +0.31 1447 |  UC Irvine
1832  Nalyce Dudley             =  -0.49      253  |   -1.18 2551 |   +0.69  869 |   -9.05 2160 |  Sacred Heart
1833  Maddie Rice               =  -0.49      229  |   +0.49 1111 |   -0.98 2522 |   +4.30 1108 |  UMass Lowell
1834  Precious Omoshola         =  -0.50      159  |   -0.47 1970 |   -0.03 1594 |   -1.26 1581 |  Fordham
1835  Jacei Denley              =  -0.50      227  |   -0.63 2131 |   +0.13 1424 |   -7.88 2071 |  Lamar University
1836  JoJo Nworie               =  -0.50      164  |   -0.29 1800 |   -0.21 1799 |  -11.63 2322 |  Pacific
1837  Esther Kursite            =  -0.50      171  |   -0.67 2165 |   +0.16 1386 |   -8.66 2124 |  South Alabama
1838  Sophia LeGoullon          =  -0.50       84  |   -0.65 2144 |   +0.14 1407 |   -2.41 1664 |  William & Mary
1839  Ava Markowski             =  -0.51      215  |   -0.36 1866 |   -0.14 1726 |   -5.94 1928 |  Omaha
1840  Zoe Shanahan              =  -0.51       95  |   -0.20 1695 |   -0.31 1911 |   -5.38 1881 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Ella Wickstrom            =  -0.51      198  |   -0.09 1587 |   -0.42 2031 |   -6.25 1949 |  Buffalo
1842  Vanessa Sepulveda         =  -0.51      149  |   -0.68 2181 |   +0.17 1379 |   -6.97 2000 |  Old Dominion
1843  Constanza Aravena         =  -0.51      146  |   -0.50 2003 |   -0.01 1574 |   -7.30 2030 |  Valparaiso
1844  Dagny Slomack             =  -0.51      167  |   +0.01 1510 |   -0.53 2121 |   +6.81  932 |  UMBC
1845  Alex Pirog                =  -0.52      130  |   -0.58 2083 |   +0.06 1498 |   -8.24 2092 |  Northern Colo.
1846  Kirsten Lewis-Williams    =  -0.52      272  |   -0.36 1860 |   -0.16 1749 |   -1.00 1553 |  Eastern Ky.
1847  Olivia Moore              =  -0.52      171  |   +0.35 1207 |   -0.87 2423 |  -16.87 2588 |  Northern Ariz.
1848  Elise Horne               =  -0.52       97  |   +0.07 1444 |   -0.60 2192 |  -13.99 2444 |  UTRGV
1849  Helena Danielewicz        =  -0.53      181  |   -0.04 1550 |   -0.49 2088 |   +4.49 1094 |  Wake Forest
1850  Jarahle Daniels           =  -0.53      188  |   -0.91 2370 |   +0.39 1161 |   -1.15 1572 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Vivian Onugha             =  -0.54      175  |   -0.66 2154 |   +0.12 1438 |   -7.12 2012 |  Fla. Atlantic
1852  Paula Lopez               =  -0.54      354  |   -0.06 1567 |   -0.48 2074 |   -3.32 1721 |  Detroit Mercy
1853  Hannah Griffin            =  -0.54      280  |   +0.81  861 |   -1.35 2750 |   -6.72 1981 |  Holy Cross
1854  Kylie Marshall            =  -0.54      158  |   -1.12 2511 |   +0.58  974 |   +7.14  915 |  Southern Miss.
1855  Madison Ruff              =  -0.55      211  |   -0.85 2320 |   +0.30 1238 |   -6.60 1970 |  Winthrop
1856  Casey Vyverman            =  -0.55      172  |   -0.99 2433 |   +0.44 1103 |   -3.11 1712 |  Western Mich.
1857  Tessa Towers              =  -0.55      251  |   +0.54 1077 |   -1.09 2598 |   -7.13 2013 |  Ball St.
1858  Elle Blatchford           =  -0.55      187  |   +0.31 1236 |   -0.87 2418 |   -3.96 1776 |  North Florida
1859  Deborah Orianegbena       =  -0.55      258  |   +0.60 1025 |   -1.16 2645 |   -9.07 2162 |  South Alabama
1860  Erin Sellers              =  -0.55      145  |   -0.17 1664 |   -0.38 1990 |   -4.82 1842 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Karsyn Norman             =  -0.55      334  |   +0.61 1021 |   -1.17 2649 |   -8.78 2136 |  Ball St.
1862  Jada Leonard              =  -0.56      142  |   -0.42 1926 |   -0.14 1725 |   -1.15 1573 |  Youngstown St.
1863  Mia Hammonds              =  -0.56      208  |   -0.60 2106 |   +0.04 1520 |   -4.00 1780 |  UTSA
1864  Giselle Grant             =  -0.56      154  |   -1.40 2698 |   +0.85  732 |   -4.17 1796 |  Iona
1865  Addison Godby             =  -0.56      191  |   -1.36 2674 |   +0.81  773 |  -13.12 2413 |  Stetson
1866  KK Brodie                 =  -0.56      206  |   -0.83 2312 |   +0.27 1263 |  -11.45 2308 |  Belmont
1867  Jessie Joaquim            =  -0.56      251  |   -1.09 2484 |   +0.53 1023 |   -9.61 2196 |  Akron
1868  Da’Nae Jefferson          =  -0.56       93  |   -0.44 1948 |   -0.12 1689 |   -9.08 2164 |  Northern Colo.
1869  Emilie Brzoňová           =  -0.56      126  |   -0.26 1766 |   -0.30 1895 |   -1.53 1598 |  Virginia
1870  Ma'Riya Vincent           =  -0.56      250  |   -0.48 1984 |   -0.08 1651 |   -5.61 1903 |  Wichita St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Felicia Jacobs            =  -0.57      163  |   -1.53 2771 |   +0.96  642 |   -5.05 1850 |  Hofstra
1872  Tatiana Collazo           =  -0.57      132  |   -1.26 2611 |   +0.69  862 |   -2.05 1635 |  UTEP
1873  Dylan Philip              =  -0.57      111  |   -0.71 2215 |   +0.15 1405 |  -10.15 2230 |  Montana St.
1874  Elyse MacDonough          =  -0.57      241  |   -0.91 2365 |   +0.34 1202 |   +0.59 1418 |  St. Bonaventure
1875  Britiya Curtis            =  -0.57      296  |   -0.58 2081 |   +0.01 1554 |   -2.77 1685 |  Nicholls
1876  Sophi Hutchison           =  -0.57      104  |   -1.10 2501 |   +0.53 1008 |   -7.89 2073 |  La Salle
1877  Elyse Mitchell            =  -0.57      151  |   -0.93 2385 |   +0.36 1183 |  -11.99 2347 |  CSU Bakersfield
1878  Kate Holmquist            =  -0.57       86  |   -0.77 2263 |   +0.20 1342 |   -8.47 2116 |  Montana
1879  Laila Abdurraqib          =  -0.57      190  |   +0.46 1125 |   -1.03 2563 |   -7.67 2054 |  New Mexico
1880  Gabby Scott               =  -0.57      101  |   +0.78  878 |   -1.35 2753 |   +1.10 1372 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Millie Perry              =  -0.57      122  |   +0.04 1480 |   -0.61 2202 |   -2.73 1681 |  Rider
1882  Colleen Phiri             =  -0.57      253  |   -0.75 2241 |   +0.18 1371 |   -6.45 1962 |  Holy Cross
1883  Alena Fusetti             =  -0.58      177  |   -0.32 1822 |   -0.26 1848 |   -6.21 1946 |  Mercyhurst
1884  Brooklyn Hall             =  -0.58      215  |   -0.22 1722 |   -0.35 1955 |   -2.24 1647 |  Marquette
1885  Isabella Miljkovic        =  -0.58       82  |   -0.49 1990 |   -0.09 1665 |   -5.30 1875 |  Western Mich.
1886  Lianna Baxter             =  -0.58      164  |   -1.02 2444 |   +0.43 1117 |   -4.03 1784 |  Oakland
1887  Kyaija Stewart            =  -0.58      113  |   -0.54 2042 |   -0.04 1613 |  -14.28 2458 |  Presbyterian
1888  Elizabeth Archer          =  -0.58      163  |   +0.53 1086 |   -1.11 2619 |   -9.88 2216 |  American
1889  Erin Rodgers              =  -0.59      178  |   -0.57 2075 |   -0.02 1591 |   -6.40 1957 |  Fla. Atlantic
1890  Meghan Murray             =  -0.59      214  |   +0.86  820 |   -1.45 2801 |   +0.40 1434 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Jaety Mandaquit           =  -0.59      121  |   -0.69 2187 |   +0.09 1473 |   +0.66 1412 |  Sacramento St.
1892  Cora Olsen                =  -0.60      158  |   -1.16 2534 |   +0.56  993 |   -5.43 1887 |  Omaha
1893  Promise Njoku             =  -0.60      103  |   -1.79 2892 |   +1.19  508 |   +2.72 1234 |  UNCW
1894  Justine Mouyokolo         =  -0.60      102  |   +0.19 1339 |   -0.78 2355 |   +3.26 1195 |  New Mexico St.
1895  Kimora Smith              =  -0.60       85  |   -0.68 2180 |   +0.08 1481 |  -11.46 2312 |  South Carolina St.
1896  Tyler Edwards             =  -0.60      172  |   -0.33 1826 |   -0.28 1873 |   -2.44 1666 |  Loyola Maryland
1897  Osadebamwen Igbinedion Om =  -0.60      182  |   -0.82 2302 |   +0.22 1327 |   -9.53 2193 |  Valparaiso
1898  Peyton Hill               =  -0.60      316  |   +0.53 1085 |   -1.13 2631 |  -13.39 2425 |  Eastern Mich.
1899  Reagan Sipla              =  -0.60      263  |   -0.13 1633 |   -0.47 2070 |   -3.50 1743 |  IU Indy
1900  Trinity Jones             =  -0.61      125  |   +0.36 1202 |   -0.96 2504 |   +0.13 1463 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Caitlyn Jones             =  -0.61      434  |   +0.59 1035 |   -1.19 2665 |   +6.62  940 |  UCF
1902  Mia Gaines                =  -0.61      116  |   -0.65 2142 |   +0.04 1518 |   -0.11 1475 |  Southern Ill.
1903  Anja Djukic               =  -0.61      181  |   -0.63 2133 |   +0.03 1537 |   -4.50 1814 |  Coastal Carolina
1904  Janie Bachmann            =  -0.61      247  |   -0.72 2216 |   +0.11 1453 |   -7.35 2032 |  Holy Cross
1905  Tkiyah Nelson             =  -0.61      301  |   +0.21 1324 |   -0.82 2378 |   +4.17 1123 |  Southern Ill.
1906  Noelle Anthon             =  -0.61       82  |   -0.62 2123 |   +0.01 1550 |   +0.43 1431 |  Marquette
1907  Denver Anderson           =  -0.61      191  |   -1.37 2676 |   +0.76  808 |   -4.79 1840 |  Southern Utah
1908  Alanna Tatum              =  -0.61      115  |   -1.42 2707 |   +0.80  775 |   -4.36 1805 |  ETSU
1909  Madison Ohm               =  -0.61      283  |   +0.14 1387 |   -0.75 2327 |   -6.05 1938 |  Marist
1910  Shanaii Gamble            =  -0.61      220  |   -0.66 2157 |   +0.04 1516 |  -18.22 2649 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Erica Carr                =  -0.61      177  |   -0.14 1637 |   -0.48 2072 |  -19.54 2709 |  Northwestern St.
1912  Noa Lopez Tallon          =  -0.62      201  |   -0.36 1859 |   -0.26 1847 |   -2.49 1667 |  UAlbany
1913  Mia Galbraith             =  -0.62      148  |   -0.10 1601 |   -0.51 2109 |   -8.13 2087 |  Northern Colo.
1914  Aaryn Battle              =  -0.62      214  |   -1.45 2724 |   +0.83  744 |   -9.08 2163 |  Hampton
1915  London Harvey             =  -0.62      163  |   -1.46 2729 |   +0.84  742 |   -6.98 2002 |  Longwood
1916  Makiah Asidanya           =  -0.62      110  |   -0.87 2333 |   +0.25 1293 |   -3.59 1748 |  UC Irvine
1917  Nuria Mucongo             =  -0.62       96  |   -0.96 2413 |   +0.34 1205 |  -11.69 2326 |  ULM
1918  Cheyanne Kemp             =  -0.62      139  |   -0.33 1835 |   -0.29 1893 |   -5.15 1857 |  Central Ark.
1919  Ineivi Plata              =  -0.62      209  |   -0.46 1962 |   -0.16 1747 |  -17.72 2622 |  Saint Peter's
1920  Mia Moore                 =  -0.63      158  |   -2.15 3008 |   +1.52  357 |   -9.87 2214 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Jasmine Nivar             =  -0.63      156  |   -0.70 2203 |   +0.07 1488 |   +3.84 1148 |  Florida St.
1922  Lexi Sepulveda            =  -0.63      166  |   -0.40 1911 |   -0.23 1820 |  -14.56 2478 |  Southern Ind.
1923  Deena Holmes              =  -0.63       84  |   -0.11 1605 |   -0.53 2119 |  -23.81 2850 |  Southeastern La.
1924  Myah Hazelton             =  -0.64      130  |   -1.37 2677 |   +0.73  833 |   +8.25  842 |  Rice
1925  Melissa Odom              =  -0.64      125  |   -0.30 1809 |   -0.34 1943 |   +5.36 1036 |  Florida St.
1926  Ava Locklear              =  -0.64      293  |   -1.25 2599 |   +0.61  941 |   +2.37 1268 |  NJIT
1927  Keke Butler               =  -0.64      184  |   -0.81 2293 |   +0.17 1381 |   -7.29 2029 |  Fla. Atlantic
1928  Dylan Mogel               =  -0.64       83  |   -0.15 1643 |   -0.49 2093 |   -0.90 1540 |  Seattle U
1929  McKenna Johnson           =  -0.64       89  |   -0.72 2221 |   +0.08 1487 |   -6.68 1976 |  North Dakota St.
1930  Sahnya Jah                =  -0.64      155  |   -0.62 2121 |   -0.02 1584 |   -3.06 1707 |  Cincinnati


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Rachel Kaus               =  -0.65      264  |   -0.16 1655 |   -0.49 2086 |   -5.57 1900 |  Cornell
1932  Sa'lah Hemingway          =  -0.65      188  |   -0.04 1554 |   -0.60 2195 |   -2.34 1656 |  Howard
1933  Amy Jakpa                 =  -0.65      140  |   -1.03 2450 |   +0.38 1164 |   -8.27 2094 |  UNC Greensboro
1934  Anilys Rolon              =  -0.65      172  |   -0.65 2153 |   +0.00 1560 |   -5.70 1912 |  Col. of Charleston
1935  Maia Rhay                 =  -0.65      103  |   -0.24 1739 |   -0.41 2022 |  -11.61 2319 |  Utah Tech
1936  Nia Coleman               =  -0.65      253  |   +0.30 1248 |   -0.96 2500 |  -11.88 2340 |  West Florida
1937  Elizaveta Filchagina      =  -0.65       91  |   +0.27 1273 |   -0.93 2469 |  -10.99 2279 |  Washington St.
1938  Kearra Jones              =  -0.66      172  |   -0.51 2012 |   -0.15 1733 |   -2.65 1678 |  Howard
1939  Arionna Patterson         =  -0.66      141  |   -0.29 1798 |   -0.37 1975 |   -3.59 1749 |  Louisiana
1940  Kyara Champagne           =  -0.66      141  |   +0.11 1405 |   -0.77 2341 |  -23.77 2848 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Karma Wynn                =  -0.66      159  |   -0.33 1834 |   -0.33 1935 |  -17.89 2630 |  Northwestern St.
1942  Meghan Gentile            =  -0.66      232  |   +0.44 1142 |   -1.10 2605 |   +1.43 1350 |  West Ga.
1943  Terryauna Griffin         =  -0.66       86  |   -0.50 2005 |   -0.16 1745 |   -4.50 1815 |  UAB
1944  Jermesha Frierson         =  -0.66      258  |   -0.65 2151 |   -0.01 1572 |   -2.96 1698 |  Arkansas St.
1945  Justus Fitzgerald         =  -0.67      111  |   -0.79 2275 |   +0.12 1434 |   -7.82 2065 |  Hampton
1946  Grace Koepke              =  -0.67      149  |   -0.99 2431 |   +0.32 1224 |  -11.57 2317 |  American
1947  Sophie Sene               =  -0.67      120  |   -1.10 2497 |   +0.43 1120 |   +6.42  954 |  Colorado St.
1948  Ariana Williams           =  -0.67       88  |   -0.22 1723 |   -0.45 2042 |   -9.00 2157 |  IU Indy
1949  Rose Azmoudeh             =  -0.67      255  |   +0.02 1502 |   -0.69 2271 |   -6.59 1969 |  Boston U.
1950  Anaya Karriem             =  -0.67      138  |   -0.63 2125 |   -0.04 1610 |  -14.26 2456 |  N.C. A&T


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Alli Carlson              =  -0.67      208  |   -1.84 2912 |   +1.17  530 |   -3.89 1771 |  Western Mich.
1952  Grace O'Gara              =  -0.67      308  |   +0.43 1153 |   -1.10 2607 |   +2.16 1287 |  West Ga.
1953  Kayden Clark              =  -0.67      187  |   +0.23 1309 |   -0.90 2451 |  -12.40 2372 |  Le Moyne
1954  Lanelle Wright            =  -0.68      163  |   -0.23 1736 |   -0.44 2041 |   -0.59 1520 |  Grand Canyon
1955  Mackenzie Blackford       =  -0.68      260  |   -0.47 1968 |   -0.21 1800 |   -1.53 1597 |  Robert Morris
1956  Chloe Parker              =  -0.68      127  |   -0.28 1789 |   -0.40 2005 |   -1.03 1557 |  Air Force
1957  Zaviyana Madison          =  -0.68      174  |   -0.90 2359 |   +0.22 1320 |   -8.80 2138 |  UIW
1958  Isa Grant                 =  -0.69      113  |   +0.63 1006 |   -1.32 2735 |   -8.51 2117 |  Navy
1959  Amy Kurkowski             =  -0.69      204  |   -0.75 2247 |   +0.07 1495 |   -9.05 2161 |  North Ala.
1960  N'na Konate               =  -0.69      130  |   -0.54 2044 |   -0.15 1731 |   -2.23 1645 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Avery Cooper              =  -0.69       83  |   +0.32 1231 |   -1.01 2537 |   -5.33 1878 |  Creighton
1962  Maiesha Washington        =  -0.69      195  |   -1.09 2486 |   +0.40 1151 |   -0.58 1519 |  Missouri St.
1963  Cristina Sánchez Cerqueir =  -0.69      209  |   -1.34 2657 |   +0.65  899 |  -11.46 2309 |  San Jose St.
1964  Alisha Murray             =  -0.69      156  |   -1.12 2514 |   +0.43 1119 |  -13.41 2426 |  Alabama A&M
1965  Kailah Correa             =  -0.69      123  |   -0.79 2280 |   +0.10 1466 |   -0.25 1490 |  Monmouth
1966  Skyla Tuthill             =  -0.70      273  |   -0.14 1639 |   -0.56 2156 |   -6.83 1990 |  Fla. Atlantic
1967  Channing Williams         =  -0.70      187  |   -0.93 2388 |   +0.24 1306 |  -17.18 2598 |  Delaware St.
1968  Isabella Ragone           =  -0.70       91  |   -0.09 1586 |   -0.62 2206 |  +13.69  574 |  Notre Dame
1969  Carly Sweazie             =  -0.70      112  |   -0.55 2059 |   -0.15 1736 |   -2.01 1631 |  NJIT
1970  Micaela Carter            =  -0.70      330  |   +0.47 1120 |   -1.17 2656 |   -9.68 2203 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Kali Barrett              =  -0.71       94  |   -1.20 2566 |   +0.50 1055 |   -1.04 1560 |  Cincinnati
1972  Amina Traore              =  -0.71      244  |   +0.19 1331 |   -0.90 2447 |   -2.58 1671 |  Marquette
1973  Jade Crook                =  -0.71      169  |   -0.36 1867 |   -0.34 1948 |   +8.02  859 |  Colorado
1974  Colleena Bryant           =  -0.71      127  |   +0.70  939 |   -1.42 2786 |   -6.89 1995 |  Detroit Mercy
1975  Ella Kreuzer              =  -0.71      210  |   +0.05 1471 |   -0.76 2334 |   -3.78 1764 |  Bucknell
1976  Izzy Pugh                 =  -0.71      228  |   +0.14 1386 |   -0.85 2407 |   -7.41 2037 |  Milwaukee
1977  Shaine Parker             =  -0.71      151  |   -1.52 2767 |   +0.81  766 |  -22.80 2818 |  Southeastern La.
1978  Lydia Cajuste             =  -0.72      142  |   -0.19 1687 |   -0.53 2123 |   -8.75 2134 |  SFA
1979  Kamryn Kitchen            =  -0.72      219  |   +0.64  991 |   -1.37 2760 |   -2.76 1683 |  Coastal Carolina
1980  Kinley Paterson           =  -0.72      127  |   -0.19 1681 |   -0.53 2134 |   -2.39 1661 |  USC Upstate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Zoey Rixter               =  -0.72      165  |   -1.25 2601 |   +0.53 1025 |  -10.31 2238 |  Hampton
1982  Alena Cofield             =  -0.73      129  |   -0.30 1805 |   -0.43 2033 |   -4.37 1806 |  Rider
1983  Nia Chima                 =  -0.73      218  |   -0.83 2313 |   +0.11 1454 |   +1.96 1302 |  UMass Lowell
1984  Allyson Ferguson          =  -0.73      132  |   -1.50 2751 |   +0.77  791 |   -5.62 1905 |  Arkansas St.
1985  Breah Franks              =  -0.73       97  |   -1.00 2436 |   +0.27 1270 |  -11.99 2346 |  Queens (NC)
1986  Christa Ramos             =  -0.73       89  |   -0.35 1850 |   -0.39 1993 |  -14.41 2469 |  Central Conn. St.
1987  Miriam Diala              =  -0.73       88  |   +0.56 1064 |   -1.29 2722 |   -9.58 2195 |  Toledo
1988  Sophia Dignadice          =  -0.73       91  |   +0.41 1161 |   -1.14 2634 |  -12.29 2365 |  CSUN
1989  Sira Diarra               =  -0.74       92  |   -0.95 2402 |   +0.21 1330 |   -2.82 1690 |  Robert Morris
1990  Arly Zapata               =  -0.74      130  |   -0.47 1966 |   -0.27 1855 |  -18.75 2669 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  A'Maya Holton             =  -0.74      199  |   -0.52 2024 |   -0.22 1811 |   -9.76 2209 |  UIW
1992  Alexis Riggs              =  -0.74      136  |   -0.60 2110 |   -0.14 1723 |   -2.58 1670 |  VCU
1993  Cloe Vecina               =  -0.74      284  |   +0.16 1367 |   -0.90 2442 |   -0.06 1470 |  Yale
1994  Braylee Winfrey           =  -0.74      198  |   +0.04 1478 |   -0.78 2350 |   -8.73 2131 |  SFA
1995  Ella Corry                =  -0.74      291  |   +0.51 1098 |   -1.25 2702 |   -7.19 2019 |  Buffalo
1996  MELONEY.THAMES            =  -0.74      191  |   +0.04 1474 |   -0.79 2359 |   +6.08  982 |  Southern Miss.
1997  Sophia Pearl              =  -0.75      290  |   +0.67  974 |   -1.41 2785 |   +6.52  945 |  Furman
1998  Aubrey Cook               =  -0.75       92  |   -1.07 2477 |   +0.32 1227 |  -14.43 2471 |  Utah Tech
1999  Brooklyn Fely             =  -0.75      246  |   -0.28 1778 |   -0.47 2066 |   -3.91 1774 |  Southern Utah
2000  Alanna Neale              =  -0.75      291  |   -0.00 1521 |   -0.75 2328 |   -2.38 1658 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Ashlynn Chlarson          =  -0.75      135  |   -0.24 1741 |   -0.51 2108 |   +0.15 1458 |  Grand Canyon
2002  Maeve McErlane            =  -0.75       91  |   -0.38 1881 |   -0.38 1985 |   +4.45 1097 |  Colorado
2003  Mame Kane                 =  -0.76      135  |   -0.86 2329 |   +0.11 1455 |  -30.36 3007 |  Texas Southern
2004  Molly O'Riordan           =  -0.76      251  |   -0.91 2361 |   +0.15 1403 |   -2.64 1677 |  Dayton
2005  Cam Ward                  =  -0.76      170  |   +0.55 1068 |   -1.32 2734 |  -10.04 2224 |  Jacksonville St.
2006  Amina Gray                =  -0.76      311  |   -0.65 2146 |   -0.11 1686 |   -2.62 1676 |  Arkansas St.
2007  Camille Wiley             =  -0.76      118  |   -1.10 2499 |   +0.34 1208 |  -24.21 2864 |  LIU
2008  Danielle Bennett          =  -0.77      127  |   -0.49 1997 |   -0.27 1863 |   -4.22 1800 |  Nicholls
2009  Malvina Haziri            =  -0.77      123  |   -0.40 1908 |   -0.37 1977 |   -9.89 2217 |  Washington St.
2010  Mia Gestosani             =  -0.77      310  |   -1.31 2643 |   +0.55 1003 |   +2.71 1235 |  NJIT


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Allie Roden               =  -0.77       88  |   -0.12 1624 |   -0.65 2235 |   +3.52 1172 |  Colorado St.
2012  Indya Davis               =  -0.77      215  |   -1.20 2562 |   +0.43 1122 |  -20.90 2755 |  Central Mich.
2013  Ny'Keria Flowers          =  -0.77      103  |   +0.18 1349 |   -0.95 2493 |  -14.88 2498 |  Alabama St.
2014  Mariah Sain               =  -0.78      259  |   -0.39 1900 |   -0.39 1997 |   -3.48 1742 |  Charlotte
2015  SAMIAH.PUCKETT            =  -0.79       99  |   -0.48 1981 |   -0.31 1908 |  -10.69 2263 |  South Carolina St.
2016  Aniya Hubbard             =  -0.79      253  |   -0.32 1823 |   -0.47 2064 |   -9.25 2179 |  Troy
2017  Nora Ezike                =  -0.79      278  |   +0.16 1369 |   -0.95 2488 |   -6.65 1973 |  Stanford
2018  Kaylea Lacey              =  -0.79      238  |   -0.22 1727 |   -0.57 2168 |   -5.34 1879 |  Wichita St.
2019  Leah Crosby               =  -0.79      326  |   -0.78 2268 |   -0.02 1582 |  -11.42 2304 |  FDU
2020  Jaida Redwine             =  -0.80      240  |   -1.26 2614 |   +0.47 1086 |   -9.55 2194 |  South Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Gabriella Morales         =  -0.80      114  |   -0.54 2043 |   -0.26 1842 |  -10.81 2270 |  Jacksonville St.
2022  Lucia Moreno              =  -0.80       96  |   -0.90 2349 |   +0.10 1463 |  -15.90 2539 |  UC Riverside
2023  MORGAN.COCHRAN            =  -0.80      124  |   -1.89 2932 |   +1.10  567 |   -6.85 1993 |  South Carolina St.
2024  Maria Anais Rodriguez     =  -0.80      197  |   -0.69 2188 |   -0.11 1688 |   -0.39 1500 |  Xavier
2025  Kali Fortson              =  -0.80       89  |   -2.12 2999 |   +1.32  448 |   -7.16 2016 |  Bradley
2026  LaReesha Cawthorn         =  -0.80      198  |   +0.30 1255 |   -1.10 2603 |   -8.90 2149 |  Tennessee Tech
2027  Rylie Whitehair           =  -0.81      133  |   +0.30 1247 |   -1.11 2616 |  -14.46 2476 |  UTRGV
2028  Tracey Bershers           =  -0.81      158  |   -0.12 1625 |   -0.68 2267 |  -10.02 2222 |  Kennesaw St.
2029  CJ Wilson                 =  -0.81      305  |   -0.84 2316 |   +0.03 1529 |   -8.99 2156 |  South Alabama
2030  Samari Bankhead           =  -0.81      209  |   +1.00  738 |   -1.80 2936 |   -7.51 2043 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Aysia Hinton              =  -0.81      219  |   -0.71 2214 |   -0.10 1670 |  -24.27 2866 |  N.C. Central
2032  Jana Falsdottir           =  -0.81      218  |   -0.05 1562 |   -0.76 2337 |   -6.43 1960 |  Cal St. Fullerton
2033  Rita Gomes                =  -0.81      106  |   -0.08 1585 |   -0.73 2310 |  -10.86 2273 |  Milwaukee
2034  Eva DeChent               =  -0.81      283  |   -0.56 2064 |   -0.26 1844 |   -0.49 1509 |  San Diego St.
2035  Sa'Mahn Johnson           =  -0.81      207  |   +0.66  982 |   -1.47 2815 |   -5.44 1888 |  NIU
2036  Taylor Derkack            =  -0.82      128  |   +0.13 1392 |   -0.95 2483 |   -6.51 1964 |  Massachusetts
2037  Amiyah Donaldson          =  -0.82      114  |   -1.47 2739 |   +0.65  900 |   -8.88 2146 |  Hampton
2038  Otaifo Esenabhalu         =  -0.83      184  |   -0.83 2310 |   -0.00 1566 |   +1.60 1332 |  North Texas
2039  Reagan Jackson            =  -0.83      166  |   -0.69 2189 |   -0.14 1724 |   -1.02 1555 |  Cincinnati
2040  Genevive Wedemeyer        =  -0.83      188  |   -0.62 2120 |   -0.21 1798 |   +2.93 1219 |  Bryant


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Viktoria Ranisavljevic    =  -0.83      189  |   -0.80 2288 |   -0.03 1595 |   -5.52 1897 |  UAB
2042  Colleen Besachio          =  -0.83      131  |   -0.38 1883 |   -0.45 2054 |   -4.57 1821 |  Rider
2043  Destiny Macharia          =  -0.83      103  |   -0.52 2025 |   -0.31 1920 |  +10.75  703 |  Butler
2044  Myka Perry                =  -0.84      215  |   -0.48 1974 |   -0.36 1966 |   -8.73 2130 |  SFA
2045  Avery Gordon              =  -0.84      149  |   -0.36 1857 |   -0.48 2082 |   +0.56 1421 |  Purdue
2046  Marley Long               =  -0.84      134  |   -0.33 1827 |   -0.51 2110 |   -3.02 1704 |  William & Mary
2047  Kira-May Filemu           =  -0.84      216  |   -0.52 2030 |   -0.32 1929 |   -6.70 1977 |  CSUN
2048  Ava Marr                  =  -0.85      188  |   -0.19 1682 |   -0.66 2242 |   +5.45 1026 |  Fresno St.
2049  Zeynep Ozel               =  -0.85      258  |   -0.67 2169 |   -0.18 1763 |   -0.95 1548 |  Dartmouth
2050  Hannah Moss               =  -0.85      147  |   +0.02 1499 |   -0.87 2420 |   +3.28 1193 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Catherine Gilwee          =  -0.85      287  |   +1.31  570 |   -2.16 3018 |   -2.39 1660 |  Vermont
2052  Olivia Flynn              =  -0.85      199  |   +0.17 1356 |   -1.02 2545 |   -3.99 1778 |  IU Indy
2053  Laura Molnárová           =  -0.85      119  |   +0.10 1409 |   -0.95 2499 |  -18.95 2684 |  LIU
2054  Allison Schwertner        =  -0.85      217  |   -0.31 1815 |   -0.54 2139 |   -6.78 1988 |  Boston U.
2055  Jayla Williams            =  -0.85      122  |   -1.13 2516 |   +0.28 1259 |   -6.03 1936 |  Creighton
2056  Caydence Hadley           =  -0.85      301  |   +0.47 1121 |   -1.32 2737 |   -0.83 1537 |  Siena
2057  Nika Lokica               =  -0.85      299  |   +0.73  911 |   -1.59 2866 |   -2.80 1688 |  Purdue Fort Wayne
2058  Aiyanna Culver            =  -0.86      114  |   +0.01 1509 |   -0.87 2422 |   -8.37 2105 |  ULM
2059  Jadyn Fife                =  -0.86      172  |   -0.55 2054 |   -0.31 1916 |   -6.15 1944 |  East Texas A&M
2060  Jada Cook                 =  -0.86      170  |   +0.14 1383 |   -1.00 2535 |   -2.89 1692 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Ari Turla                 =  -0.86       97  |   +0.04 1472 |   -0.91 2456 |  -10.61 2262 |  FGCU
2062  Kayanna Cox               =  -0.86      197  |   -0.26 1756 |   -0.61 2197 |   -8.26 2093 |  UIW
2063  Parris Parham             =  -0.86      272  |   -0.89 2345 |   +0.03 1542 |   +1.83 1316 |  West Ga.
2064  Savannah McGowan          =  -0.86       93  |   -0.59 2102 |   -0.27 1861 |   -7.01 2005 |  St. Thomas (MN)
2065  Jasmine Mckay             =  -0.87      247  |   -0.98 2428 |   +0.12 1439 |   -9.97 2220 |  New Haven
2066  Stephie Salumu            =  -0.87      195  |   -1.13 2519 |   +0.27 1274 |  -20.37 2738 |  Northwestern St.
2067  Nyaluak Dak               =  -0.87      128  |   -0.47 1969 |   -0.40 2006 |   -9.74 2208 |  Omaha
2068  Leyocha Marigney          =  -0.87      126  |   -1.35 2661 |   +0.48 1079 |   -8.28 2097 |  Marshall
2069  Nicole Melious            =  -0.87      355  |   +0.64  993 |   -1.52 2832 |   -0.31 1494 |  Siena
2070  Anaya Harris              =  -0.87      141  |   -0.01 1532 |   -0.86 2414 |   -7.04 2008 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Jailah Pelly              =  -0.88      246  |   +0.14 1377 |   -1.02 2550 |  -17.42 2606 |  Ark.-Pine Bluff
2072  Lexi Blue                 =  -0.89      230  |   -0.01 1529 |   -0.87 2424 |   +0.35 1442 |  Northwestern
2073  Inieye Oruh               =  -0.89      130  |   -1.15 2532 |   +0.27 1276 |   -7.71 2055 |  Seton Hall
2074  Rory Conboy               =  -0.89      112  |   -0.64 2135 |   -0.25 1839 |  -12.95 2402 |  SIUE
2075  Bailey Barnhard           =  -0.89      284  |   -0.52 2031 |   -0.37 1976 |   -0.99 1550 |  San Diego St.
2076  Nadia Bernard             =  -0.90      155  |   -0.77 2258 |   -0.13 1710 |   -7.75 2059 |  CSUN
2077  Maeva Fotsa               =  -0.90       99  |   -0.07 1573 |   -0.83 2393 |   -7.28 2026 |  Robert Morris
2078  Allison Clarke            =  -0.90      222  |   +0.73  913 |   -1.63 2888 |   +2.85 1225 |  LMU (CA)
2079  Kaiya Rain Tucker         =  -0.90      302  |   -0.81 2301 |   -0.09 1661 |   -1.53 1596 |  Siena
2080  Christina Liggio          =  -0.91      153  |   -1.02 2446 |   +0.11 1447 |   -6.40 1958 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Achol Agok                =  -0.91      268  |   -1.19 2559 |   +0.28 1255 |   +0.96 1383 |  UMass Lowell
2082  Teyahna Bond              =  -0.91      155  |   +0.04 1475 |   -0.96 2501 |  -12.44 2378 |  Hawaii
2083  Nuria Ausaverri           =  -0.92      104  |   +0.02 1503 |   -0.93 2474 |   -0.70 1529 |  Boston College
2084  Dylan Tse                 =  -0.92       82  |   -1.52 2760 |   +0.60  959 |  -15.04 2507 |  UC Riverside
2085  Ayianna Johnson           =  -0.92      148  |   -0.22 1721 |   -0.70 2280 |   +5.83 1000 |  Arkansas
2086  Mirembe Twehamye Montanan =  -0.92      227  |   +0.40 1168 |   -1.32 2739 |  -17.23 2600 |  Utah St.
2087  Danielle Cameron          =  -0.93      249  |   -0.28 1786 |   -0.64 2229 |   -1.04 1559 |  Youngstown St.
2088  Zy Thompson               =  -0.93      128  |   -0.05 1561 |   -0.88 2428 |   -5.83 1919 |  McNeese
2089  Teriyah McFadden          =  -0.93      287  |   -1.87 2923 |   +0.94  657 |  -12.07 2351 |  LIU
2090  Aina Grane Torres         =  -0.93      184  |   -1.20 2563 |   +0.27 1265 |   -8.42 2113 |  Boston U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Jenna Cook                =  -0.93       82  |   -0.53 2039 |   -0.40 2003 |  -14.22 2454 |  Central Ark.
2092  Breasia Coit              =  -0.93       86  |   -0.06 1566 |   -0.87 2427 |  -18.13 2644 |  Florida A&M
2093  Tali Fa'i                 =  -0.93      127  |   -1.06 2474 |   +0.13 1427 |   -0.58 1517 |  Sacramento St.
2094  Emma Bryant               =  -0.93      118  |   -2.05 2977 |   +1.11  557 |   -4.59 1824 |  Idaho St.
2095  Elauni Bennett            =  -0.94      253  |   +0.10 1413 |   -1.04 2566 |  -10.55 2257 |  Kansas City
2096  Takeira Ramey             =  -0.94      143  |   -1.26 2608 |   +0.32 1228 |   -5.81 1917 |  Loyola Maryland
2097  Sierra Carson             =  -0.94      170  |   -1.28 2625 |   +0.34 1201 |   -1.37 1587 |  Dartmouth
2098  Ema Karim                 =  -0.94      205  |   -0.25 1755 |   -0.69 2270 |   -4.12 1790 |  Hofstra
2099  Maxine Sutisna            =  -0.94       91  |   +0.10 1410 |   -1.05 2573 |   -8.38 2108 |  Cal St. Fullerton
2100  Brianna Hill              =  -0.94      125  |   -1.28 2622 |   +0.34 1207 |  -24.62 2878 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Cece McNair               =  -0.94      166  |   -0.20 1694 |   -0.75 2325 |   -8.62 2122 |  Milwaukee
2102  Ellery Minch              =  -0.94       89  |   -0.21 1708 |   -0.73 2311 |   -8.54 2118 |  Western Ky.
2103  Hayden Kaut               =  -0.95      101  |   +0.25 1291 |   -1.20 2666 |   -9.10 2167 |  Montana
2104  Alex Covill               =  -0.95      206  |   -0.50 2002 |   -0.45 2046 |   -9.15 2173 |  Washington St.
2105  Kennedy Herrig            =  -0.95      102  |   -0.20 1697 |   -0.74 2323 |  -12.58 2386 |  Western Ill.
2106  Emilie Beggs              =  -0.95       99  |   +0.45 1129 |   -1.40 2780 |   +0.41 1433 |  San Francisco
2107  Ada Anamekwe              =  -0.95      229  |   -0.97 2417 |   +0.02 1547 |   -0.52 1511 |  Mercer
2108  Lucy Aherne               =  -0.95      133  |   -0.62 2118 |   -0.33 1940 |  -14.39 2468 |  Saint Mary's (CA)
2109  Tiarna Chambers-Desmond   =  -0.95      142  |   -1.03 2452 |   +0.08 1484 |   -6.30 1951 |  UNC Greensboro
2110  Justine Henry             =  -0.95      314  |   +0.33 1220 |   -1.29 2717 |   -6.96 1999 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Unique Horton             =  -0.95      184  |   -0.70 2206 |   -0.25 1834 |   -3.37 1726 |  Ga. Southern
2112  Keshia Vitalicio          =  -0.96      113  |   -0.41 1916 |   -0.55 2148 |   -7.22 2022 |  Lehigh
2113  Cameron McNamara          =  -0.96      228  |   -0.49 1998 |   -0.46 2063 |   +3.92 1140 |  Bryant
2114  Zyriah Price              =  -0.96      137  |   -0.43 1935 |   -0.53 2128 |   -8.82 2141 |  Hawaii
2115  Taler Thornton            =  -0.96      174  |   -0.28 1781 |   -0.68 2260 |  -12.77 2393 |  Jackson St.
2116  Azalia Hoover             =  -0.96       89  |   -0.60 2109 |   -0.36 1963 |  -21.61 2781 |  Grambling
2117  Taylor Barner             =  -0.96      136  |   -0.23 1735 |   -0.73 2308 |   -8.55 2121 |  Providence
2118  Helena Keane              =  -0.96      140  |   -0.89 2347 |   -0.07 1640 |   -1.60 1600 |  Yale
2119  Gwendlyn McGrew           =  -0.96      227  |   -0.29 1793 |   -0.68 2257 |   -8.89 2147 |  UIW
2120  Jasmine Matthews          =  -0.96      187  |   +0.05 1464 |   -1.02 2543 |   -4.43 1810 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Nal'La Bennett            =  -0.97      225  |   -1.77 2886 |   +0.81  769 |   -8.03 2081 |  Longwood
2122  Lauren Wright             =  -0.97      184  |   -0.79 2278 |   -0.18 1765 |   -9.67 2201 |  American
2123  Tyja Beans                =  -0.97      115  |   -0.15 1646 |   -0.82 2388 |  -10.55 2256 |  Col. of Charleston
2124  Ava Gugliuzza             =  -0.97      304  |   -0.13 1629 |   -0.84 2401 |   -8.09 2085 |  SIUE
2125  Camille Nesmith           =  -0.97      127  |   -0.95 2398 |   -0.03 1596 |   +2.21 1282 |  SMU
2126  Lucia Navarro             =  -0.98      111  |   -0.93 2383 |   -0.05 1621 |  -15.67 2533 |  Tarleton St.
2127  Ally Pape                 =  -0.98      156  |   -1.14 2526 |   +0.16 1393 |   -8.46 2115 |  Cornell
2128  Jessica Wangolo           =  -0.98      119  |   -0.37 1870 |   -0.61 2203 |  -15.21 2511 |  Le Moyne
2129  Bailey Tabeling           =  -0.99      187  |   -0.40 1905 |   -0.59 2185 |   -6.76 1987 |  Ohio
2130  Akilah Shelton            =  -1.00      182  |   -1.44 2720 |   +0.44 1107 |   -5.05 1851 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Bria Watkins              =  -1.00      247  |   -0.58 2085 |   -0.42 2025 |   -0.65 1522 |  Drexel
2132  Dani Guedet               =  -1.00      202  |   -0.11 1611 |   -0.89 2436 |   -9.12 2170 |  Valparaiso
2133  Ari Mercado               =  -1.00       96  |   -1.33 2649 |   +0.33 1220 |   -5.20 1862 |  William & Mary
2134  Stephany Goncalves        =  -1.00      161  |   -0.94 2390 |   -0.07 1639 |  -12.88 2399 |  Tarleton St.
2135  Jayda Holiman             =  -1.00       88  |   -0.41 1915 |   -0.60 2188 |  -14.80 2491 |  East Carolina
2136  Clarke Jackson            =  -1.01      269  |   -0.43 1940 |   -0.58 2173 |   -6.03 1935 |  Cornell
2137  Tea Cleante               =  -1.01      177  |   -1.45 2723 |   +0.44 1108 |   +8.20  847 |  Kansas St.
2138  Jade Clack                =  -1.01      220  |   -0.50 2007 |   -0.51 2101 |   +9.61  762 |  Tulsa
2139  Maya Layton               =  -1.01      183  |   -1.53 2769 |   +0.52 1034 |  -24.23 2865 |  Northern Ky.
2140  Audrey Bhesania           =  -1.01      154  |   -0.49 1999 |   -0.52 2114 |  -13.04 2410 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Shaena Brew               =  -1.02      296  |   +0.29 1263 |   -1.30 2730 |  -12.49 2379 |  Akron
2142  Naomi Benson              =  -1.02       90  |   -0.88 2341 |   -0.13 1716 |   -1.60 1601 |  Cincinnati
2143  April Edwards             =  -1.02      206  |   -0.33 1837 |   -0.68 2268 |   -4.72 1832 |  Howard
2144  Madison Ayers             =  -1.02      249  |   -0.05 1564 |   -0.97 2511 |  -16.48 2569 |  Southeast Mo. St.
2145  Mimi Moon                 =  -1.02       91  |   -0.55 2050 |   -0.48 2076 |  -10.49 2249 |  Cal St. Fullerton
2146  Mia Davis                 =  -1.02      243  |   -0.26 1757 |   -0.77 2344 |   -6.74 1983 |  Old Dominion
2147  Mya Jones                 =  -1.02      171  |   +0.29 1262 |   -1.31 2731 |   -0.71 1531 |  West Ga.
2148  Tayla Barros              =  -1.02      182  |   -1.03 2454 |   +0.01 1552 |  -10.26 2236 |  Troy
2149  Mikayla Parks             =  -1.03      247  |   +0.29 1256 |   -1.32 2736 |   +7.47  894 |  Kansas St.
2150  Audrey Shields            =  -1.03      141  |   -0.67 2167 |   -0.36 1967 |   -7.46 2041 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Madison Hall              =  -1.03       90  |   +0.09 1432 |   -1.12 2621 |   -9.30 2181 |  Vermont
2152  Milly Sharp               =  -1.03      120  |   -0.12 1626 |   -0.91 2454 |   -2.01 1629 |  Boise St.
2153  Ruth Banjoko              =  -1.03      171  |   +0.10 1418 |   -1.13 2628 |  -20.40 2740 |  Ark.-Pine Bluff
2154  Lilly Thomas              =  -1.03      211  |   +0.78  879 |   -1.81 2937 |  -10.37 2241 |  Quinnipiac
2155  Victoria Rivera           =  -1.04      209  |   -1.14 2524 |   +0.10 1459 |  -11.26 2299 |  Pacific
2156  Alyssa Bartlett           =  -1.04      162  |   -1.13 2515 |   +0.09 1471 |   -3.30 1719 |  South Dakota
2157  Sravya Janapati           =  -1.04      154  |   -0.38 1884 |   -0.66 2244 |   -7.36 2033 |  Brown
2158  Sara Barhoum              =  -1.04      206  |   -0.35 1848 |   -0.70 2278 |  -15.32 2519 |  Portland St.
2159  Zia-Daye Anderson         =  -1.04      253  |   +0.52 1093 |   -1.56 2853 |   -1.57 1599 |  Boise St.
2160  Khloe Miller              =  -1.04      142  |   -0.66 2155 |   -0.39 1994 |   -2.32 1653 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Damara Allen              =  -1.05      181  |   -0.92 2371 |   -0.13 1720 |   -6.00 1932 |  UTSA
2162  Jada Mills                =  -1.05      137  |   -0.95 2404 |   -0.10 1678 |  -19.29 2696 |  Saint Peter's
2163  Dekyra Mitchell           =  -1.06       98  |   -0.23 1729 |   -0.83 2392 |  -24.88 2889 |  Alcorn
2164  Jenna Twedt               =  -1.06      189  |   +0.33 1223 |   -1.39 2775 |  -20.05 2730 |  UNI
2165  Va'Nyah Otey              =  -1.06      181  |   -0.48 1975 |   -0.58 2176 |  -12.32 2367 |  Central Conn. St.
2166  Jasmine Fearne            =  -1.06      136  |   +0.62 1014 |   -1.68 2907 |  -11.48 2314 |  Wright St.
2167  Jayda Queeley             =  -1.06       98  |   -0.64 2138 |   -0.42 2026 |   -1.17 1574 |  San Francisco
2168  Tatum Brown               =  -1.06      192  |   +0.09 1425 |   -1.15 2641 |   -7.51 2044 |  Jacksonville
2169  Zanai Barnett-Gay         =  -1.06      333  |   -0.16 1658 |   -0.90 2444 |   -5.97 1931 |  Navy
2170  Fabiana Poindujour        =  -1.06      267  |   -0.51 2020 |   -0.55 2150 |   -8.33 2101 |  LIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Taylor Ross               =  -1.06      139  |   +0.19 1337 |   -1.25 2699 |   -7.39 2035 |  UTSA
2172  Madison Williams          =  -1.07      147  |   +0.00 1518 |   -1.07 2587 |  -10.53 2254 |  UIW
2173  Rissi Smith               =  -1.07       97  |   -0.12 1620 |   -0.95 2495 |  -19.50 2708 |  Stonehill
2174  Jizelle James             =  -1.07      122  |   -1.70 2853 |   +0.63  924 |  -11.46 2310 |  Norfolk St.
2175  Maraja Pass               =  -1.07      151  |   -0.54 2047 |   -0.53 2129 |  -15.79 2538 |  N.C. A&T
2176  Bailey Hape               =  -1.07      110  |   -1.19 2554 |   +0.11 1446 |  -18.07 2641 |  Samford
2177  Mari Milton               =  -1.07      319  |   -1.06 2469 |   -0.02 1581 |   -6.63 1972 |  Wichita St.
2178  Amelia Hobson             =  -1.08      211  |   +0.49 1112 |   -1.56 2854 |   -7.18 2017 |  FGCU
2179  Mackenzie Mori            =  -1.08       87  |   -0.82 2307 |   -0.25 1836 |  -16.98 2592 |  Maine
2180  Aina Perez Mesquida       =  -1.08      174  |   -0.92 2375 |   -0.16 1742 |   -3.63 1753 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Skyler Walker             =  -1.08      131  |   -1.47 2737 |   +0.39 1158 |  -16.84 2586 |  Stonehill
2182  Ciniya Moore              =  -1.08      217  |   +0.05 1467 |   -1.14 2632 |   -1.11 1566 |  Yale
2183  Kamryn Corporan           =  -1.08      205  |   -0.23 1730 |   -0.85 2409 |   -9.20 2177 |  Jacksonville St.
2184  Enjulina Gonzalez         =  -1.09      264  |   +0.82  853 |   -1.90 2964 |  -16.49 2570 |  Penn St.
2185  Anna McCarn               =  -1.09      129  |   -1.23 2585 |   +0.14 1409 |  -16.32 2563 |  Lindenwood
2186  Olivia Smith              =  -1.09      282  |   -1.06 2468 |   -0.04 1604 |   -4.87 1844 |  IU Indy
2187  Kailee Beaudion-Foliaki   =  -1.09      184  |   +0.26 1282 |   -1.36 2755 |   -2.77 1686 |  Northeastern
2188  Kendall Scott             =  -1.10      135  |   -0.53 2033 |   -0.57 2169 |  -15.70 2535 |  Delaware
2189  Olivia Tredrea            =  -1.10      115  |   -0.40 1906 |   -0.70 2283 |  -10.43 2244 |  North Ala.
2190  Savanna Jones             =  -1.11      124  |   -0.80 2290 |   -0.30 1901 |   -4.39 1807 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Angela Le Faou            =  -1.11      173  |   -0.44 1947 |   -0.66 2245 |  -11.98 2345 |  Loyola Chicago
2192  Savannah Robinson-Holmes  =  -1.11      184  |   -1.36 2671 |   +0.24 1297 |   -6.05 1939 |  UNC Greensboro
2193  Delaney Arredondo         =  -1.12      134  |   -0.90 2354 |   -0.21 1806 |  -11.74 2330 |  Nevada
2194  Yves Cox                  =  -1.12      123  |   -0.49 1992 |   -0.63 2215 |  -15.93 2540 |  N.C. A&T
2195  Maddison Krug             =  -1.12      116  |   -1.49 2748 |   +0.37 1172 |  -10.54 2255 |  Lafayette
2196  Zahra King                =  -1.12      268  |   -0.66 2162 |   -0.46 2056 |   +0.93 1385 |  SMU
2197  Sarah Deng                =  -1.12      196  |   -1.17 2545 |   +0.05 1506 |   +0.13 1462 |  LMU (CA)
2198  Molly Mescall             =  -1.12      127  |   -1.61 2821 |   +0.48 1071 |   -8.83 2143 |  Canisius
2199  Olivia Owens              =  -1.13      199  |   -0.27 1770 |   -0.86 2412 |   -2.25 1649 |  San Diego
2200  Anica Skrivan             =  -1.13       91  |   -0.60 2111 |   -0.52 2117 |  -29.13 2983 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  KP Parr                   =  -1.13       99  |   -0.50 2000 |   -0.63 2216 |  -31.37 3016 |  Northwestern St.
2202  Ali'a Matavao             =  -1.13      110  |   -1.33 2653 |   +0.20 1340 |   -3.39 1732 |  LMU (CA)
2203  Kam'Ren Rhodes            =  -1.13      104  |   -0.01 1524 |   -1.12 2624 |  -18.02 2638 |  Akron
2204  Mya Hamilton              =  -1.13      167  |   -0.66 2156 |   -0.48 2073 |   -7.85 2066 |  Winthrop
2205  Deborah Ogayemi           =  -1.13      200  |   -1.35 2666 |   +0.22 1324 |   -7.76 2060 |  Sam Houston
2206  Juliana Aragon            =  -1.14      232  |   +1.17  629 |   -2.31 3044 |   -6.37 1956 |  Cal St. Fullerton
2207  Hildur Gunnsteinsdóttir   =  -1.14      210  |   -0.77 2261 |   -0.36 1969 |   -7.87 2068 |  Boston U.
2208  Anya George               =  -1.14      231  |   -1.46 2736 |   +0.33 1218 |  -19.47 2706 |  Coppin St.
2209  Ryann Jennings            =  -1.14      307  |   +0.11 1406 |   -1.24 2695 |   -7.29 2028 |  Lehigh
2210  Brooklyn Vaughn           =  -1.14      258  |   +0.12 1401 |   -1.26 2705 |   -9.48 2188 |  Loyola Chicago


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Reese Downey              =  -1.14      362  |   -1.54 2777 |   +0.40 1149 |  -11.34 2301 |  FDU
2212  Ify Nwaobi                =  -1.14      201  |   -1.00 2440 |   -0.14 1721 |   -7.25 2023 |  Liberty
2213  Marckalia Celestine       =  -1.14      111  |   -1.02 2449 |   -0.12 1692 |   -8.55 2119 |  North Ala.
2214  Erin Edmonds              =  -1.14      246  |   -0.88 2338 |   -0.27 1853 |   +2.19 1285 |  New Hampshire
2215  Mia Nicastro              =  -1.14      263  |   +0.07 1453 |   -1.21 2675 |   -8.41 2111 |  Western Ill.
2216  Carys Roy                 =  -1.15      178  |   -0.32 1824 |   -0.82 2385 |  -17.16 2597 |  Saint Peter's
2217  Kennedy Younkin           =  -1.15      158  |   -1.84 2914 |   +0.70  860 |  -22.48 2808 |  Northern Ky.
2218  Aikaterini Sotiria Yfanto =  -1.15       97  |   -0.70 2205 |   -0.45 2043 |  -26.57 2934 |  Georgia St.
2219  Cassidy Gladney           =  -1.15      159  |   -0.43 1936 |   -0.72 2303 |  -14.32 2462 |  Jackson St.
2220  Keileen Thompson-Edwards  =  -1.15      105  |   -1.37 2679 |   +0.22 1322 |  -33.75 3041 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Kamryn Wilson             =  -1.15      251  |   -0.77 2264 |   -0.38 1988 |   -9.16 2174 |  Lamar University
2222  Tia Bryant                =  -1.16      100  |   -0.44 1944 |   -0.73 2306 |  -22.71 2815 |  Gardner-Webb
2223  Nikola Zdenkova           =  -1.17      111  |   -0.33 1830 |   -0.84 2397 |  -19.37 2701 |  Saint Peter's
2224  Naomi Wilson              =  -1.17       95  |   -2.07 2983 |   +0.91  686 |  -25.88 2922 |  Merrimack
2225  Mildred Dibua             =  -1.17      227  |   -0.48 1986 |   -0.68 2266 |   -6.88 1994 |  East Carolina
2226  MADDIE.LEACH              =  -1.17      149  |   -0.63 2124 |   -0.54 2140 |   +1.70 1323 |  James Madison
2227  Trinity Vance             =  -1.17      271  |   +0.29 1258 |   -1.46 2808 |   -6.34 1953 |  Old Dominion
2228  Tiana Thompson            =  -1.17      235  |   -0.21 1701 |   -0.96 2505 |   -9.78 2213 |  La Salle
2229  Maya Robinson             =  -1.17       97  |   -0.81 2299 |   -0.36 1958 |  -12.42 2376 |  Winthrop
2230  Maddie Fitzpatrick        =  -1.17      361  |   -0.76 2251 |   -0.41 2021 |   -7.81 2064 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Tess Wiczek               =  -1.17      185  |   +0.36 1194 |   -1.54 2840 |  -14.73 2488 |  Lipscomb
2232  Alma Rashelbach           =  -1.17      129  |   -1.81 2904 |   +0.64  912 |  -24.53 2875 |  Northern Ky.
2233  Lucy Hood                 =  -1.18      131  |   -0.17 1670 |   -1.00 2532 |   -4.34 1804 |  ETSU
2234  Alexica Murphy            =  -1.18      201  |   +0.11 1403 |   -1.29 2721 |   -9.62 2197 |  South Carolina St.
2235  Ashley Garner             =  -1.18      185  |   -1.39 2687 |   +0.21 1336 |   -6.59 1967 |  UAB
2236  Kelyn Johnson             =  -1.18      115  |   -0.30 1807 |   -0.88 2430 |  -18.78 2672 |  Evansville
2237  Chloe Chard Peloquin      =  -1.18      142  |   -0.77 2260 |   -0.41 2018 |  -19.87 2727 |  UT Martin
2238  Destiny Robinson          =  -1.18      146  |   -0.42 1931 |   -0.76 2339 |   -6.85 1992 |  Toledo
2239  Faith McCallop            =  -1.18      130  |   -0.98 2427 |   -0.20 1786 |  -11.25 2298 |  Central Ark.
2240  Amaya Williams            =  -1.18      113  |   -0.50 2006 |   -0.68 2261 |   -5.64 1907 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Mya Zaccagnini            =  -1.18      119  |   +0.75  899 |   -1.93 2972 |  -14.84 2493 |  Iona
2242  Jameela James             =  -1.18      119  |   -0.73 2232 |   -0.45 2050 |   -4.77 1839 |  Saint Louis
2243  Breaunna Ward             =  -1.19      131  |   -1.48 2744 |   +0.29 1251 |   -8.43 2114 |  FIU
2244  Amiyah Ferguson           =  -1.19      137  |   -1.34 2655 |   +0.15 1406 |   -3.45 1739 |  Bethune-Cookman
2245  Sydne Tolbert             =  -1.19      274  |   -0.28 1784 |   -0.91 2459 |   +0.60 1415 |  West Ga.
2246  Mariyah Brown             =  -1.20       86  |   -0.07 1574 |   -1.13 2630 |  -19.13 2687 |  Jacksonville
2247  Siena Guttadauro          =  -1.21      156  |   +0.64 1002 |   -1.85 2945 |   -4.09 1788 |  Weber St.
2248  Dru Carlton               =  -1.21      228  |   +1.21  614 |   -2.42 3059 |  -25.20 2906 |  Morgan St.
2249  Malia Tharpe              =  -1.21      122  |   +0.56 1063 |   -1.77 2928 |   -4.89 1845 |  FIU
2250  Amaya Robinson            =  -1.21      132  |   +0.95  760 |   -2.16 3021 |   -3.89 1772 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Meegan Fahy               =  -1.22      230  |   -0.46 1957 |   -0.76 2333 |   -3.65 1755 |  Purdue Fort Wayne
2252  Tabi Clark                =  -1.22      134  |   -1.74 2874 |   +0.52 1032 |   -5.45 1889 |  Utah Valley
2253  ALEX.CROUSE               =  -1.22      176  |   -0.29 1799 |   -0.93 2468 |  -10.42 2243 |  SFA
2254  Asianae Nicholson         =  -1.22      160  |   -0.60 2107 |   -0.62 2210 |  -22.91 2824 |  Alabama A&M
2255  Julia Hall                =  -1.22      248  |   -0.20 1691 |   -1.02 2551 |   -5.52 1898 |  IU Indy
2256  Kiyah Lewis               =  -1.22       84  |   -0.78 2269 |   -0.45 2044 |   -4.58 1822 |  Ga. Southern
2257  Lili Harrison             =  -1.22      101  |   -1.69 2848 |   +0.46 1091 |  -13.45 2429 |  Wichita St.
2258  Meioshe Mason             =  -1.23      181  |   -0.23 1728 |   -1.00 2536 |  -15.34 2520 |  Eastern Ill.
2259  Eve Blagrove              =  -1.23      188  |   -0.31 1816 |   -0.92 2463 |  -14.70 2486 |  San Jose St.
2260  Jasmine Davis             =  -1.23      239  |   -0.59 2103 |   -0.64 2223 |  -19.73 2717 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Mylee Guinn               =  -1.23      132  |   -1.53 2770 |   +0.30 1245 |   +6.19  973 |  Rice
2262  Lexi Carnegie             =  -1.23      143  |   -0.65 2143 |   -0.58 2179 |   -2.56 1669 |  Monmouth
2263  Ryiah Wilson              =  -1.23      136  |   -1.35 2667 |   +0.12 1442 |  -10.97 2277 |  Winthrop
2264  Ellie Taylor              =  -1.23      126  |   -0.21 1706 |   -1.02 2547 |  -16.55 2574 |  Utah Tech
2265  Amijah Price              =  -1.24      209  |   -0.19 1685 |   -1.04 2570 |   -3.37 1728 |  Louisiana
2266  Kensley Feltner           =  -1.24      342  |   +0.01 1514 |   -1.25 2698 |  -12.79 2394 |  Morehead St.
2267  Evelyn Martyn             =  -1.24       89  |   -0.21 1702 |   -1.03 2562 |  -11.63 2323 |  Pepperdine
2268  Taryn Bond                =  -1.25      149  |   -1.23 2586 |   -0.02 1580 |  -12.39 2371 |  Hawaii
2269  Kiera Neal                =  -1.25      103  |   -1.52 2768 |   +0.27 1264 |   -7.81 2062 |  Bethune-Cookman
2270  Nya Burns                 =  -1.25      214  |   -1.05 2463 |   -0.21 1796 |   -5.60 1902 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Charlotte Abraham         =  -1.26      261  |   -0.76 2253 |   -0.50 2094 |   -8.29 2098 |  Washington St.
2272  Maya Anderson             =  -1.26      214  |   -1.11 2502 |   -0.15 1739 |   -8.74 2132 |  Detroit Mercy
2273  Emilie Sorensen           =  -1.26      257  |   -0.86 2326 |   -0.40 2011 |   -4.73 1833 |  NIU
2274  Katie Fox                 =  -1.26      112  |   -1.11 2505 |   -0.16 1741 |  -12.27 2364 |  SFA
2275  Callie Levin              =  -1.26      279  |   +0.71  936 |   -1.97 2978 |  -16.21 2557 |  UNI
2276  Ne'vaeh Buntley           =  -1.27      169  |   +0.09 1428 |   -1.35 2754 |  -14.03 2446 |  Jackson St.
2277  Raven Sims                =  -1.27      232  |   +0.88  808 |   -2.15 3017 |  -13.44 2428 |  UT Martin
2278  Lena Walz                 =  -1.27      239  |   -1.43 2712 |   +0.16 1388 |   -7.07 2010 |  Mercyhurst
2279  Faith Walker              =  -1.27      173  |   -0.19 1680 |   -1.08 2592 |   -9.91 2219 |  Ball St.
2280  Molly Driscoll            =  -1.27      258  |   -0.27 1769 |   -1.00 2534 |  -10.45 2245 |  American


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Kendall Eddy              =  -1.27      279  |   -0.49 1989 |   -0.79 2357 |   -8.01 2079 |  Holy Cross
2282  Sofia Wilson              =  -1.27      217  |   -0.81 2294 |   -0.47 2065 |   -8.14 2088 |  Mercyhurst
2283  Aminata Sowe              =  -1.28      269  |   -0.71 2210 |   -0.57 2172 |   -3.38 1730 |  Louisiana
2284  Violet McNece             =  -1.28      248  |   -1.75 2879 |   +0.47 1084 |  -12.42 2377 |  Lindenwood
2285  Malohni Warren            =  -1.28      160  |   -0.91 2360 |   -0.37 1983 |  -14.88 2497 |  CSU Bakersfield
2286  Tylissa Henderson         =  -1.28      220  |   -0.08 1583 |   -1.20 2668 |  -16.41 2567 |  Grambling
2287  Alejandra Rioja           =  -1.28      146  |   +0.30 1254 |   -1.58 2859 |  -22.85 2821 |  Niagara
2288  Mikaylah Manley           =  -1.28      111  |   -0.58 2086 |   -0.70 2284 |   -8.34 2104 |  Louisiana
2289  Laila Tull                =  -1.28      177  |   -1.14 2522 |   -0.15 1730 |  -17.37 2604 |  Gardner-Webb
2290  Bojana Radnjic            =  -1.28      220  |   -1.72 2866 |   +0.44 1114 |   -1.11 1567 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Samiya Jones              =  -1.28      133  |   -0.28 1788 |   -1.00 2531 |  -12.10 2356 |  Belmont
2292  Lara Langermann           =  -1.29      325  |   -0.75 2242 |   -0.54 2143 |   -0.90 1541 |  UAlbany
2293  Jenna Hopp                =  -1.30      149  |   -1.09 2483 |   -0.21 1801 |   -3.08 1709 |  South Dakota
2294  Abby Duchscherer          =  -1.30      102  |   -0.41 1923 |   -0.88 2434 |  -19.86 2725 |  North Dakota
2295  Angel Wilkinson           =  -1.30      225  |   -2.05 2978 |   +0.74  818 |  -13.21 2417 |  Grambling
2296  Lea Vukic                 =  -1.31      204  |   -1.70 2855 |   +0.39 1157 |   -1.08 1563 |  Yale
2297  Cire Worley               =  -1.31      210  |   -1.27 2617 |   -0.04 1609 |  -14.33 2464 |  Norfolk St.
2298  Kourtney Grossman         =  -1.31      188  |   -0.36 1865 |   -0.95 2486 |   -2.93 1696 |  Eastern Wash.
2299  Bailey Breen              =  -1.31      127  |   -1.19 2556 |   -0.12 1700 |  -17.97 2635 |  Maine
2300  Katarina Knezevic         =  -1.31       93  |   -0.75 2240 |   -0.56 2166 |   +0.57 1419 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  NyAsia McKelvey           =  -1.31      205  |   -1.99 2963 |   +0.67  876 |  -11.67 2325 |  Central Conn. St.
2302  Kitali Youmans            =  -1.32      133  |   -1.24 2590 |   -0.08 1650 |  -18.45 2655 |  Chicago St.
2303  Kasey Bretones            =  -1.32      254  |   -0.21 1703 |   -1.11 2617 |   -7.53 2048 |  Marist
2304  Susan Fahnbulleh          =  -1.32      186  |   -0.84 2318 |   -0.47 2071 |  -24.81 2888 |  Southeastern La.
2305  Preslee Hartsock          =  -1.32      216  |   -0.39 1895 |   -0.94 2475 |  -18.29 2651 |  Oral Roberts
2306  Giselle Eke               =  -1.33      102  |   +0.40 1173 |   -1.72 2916 |  -18.80 2675 |  West Florida
2307  Kaylen Reed               =  -1.33      285  |   +0.03 1485 |   -1.36 2759 |   -8.72 2129 |  Western Ill.
2308  Taylor Spencer            =  -1.33       90  |   -0.04 1547 |   -1.30 2727 |  -13.23 2418 |  Sam Houston
2309  Lisa Thompson             =  -1.33      212  |   -0.24 1744 |   -1.09 2594 |  -16.54 2573 |  Utah St.
2310  Laryn Scott               =  -1.33      220  |   -0.83 2309 |   -0.51 2104 |   -4.13 1792 |  Nicholls


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Sanyiah Littlejohn        =  -1.34      128  |   +0.12 1400 |   -1.45 2804 |  -12.53 2382 |  Delaware
2312  Taylor Johnson            =  -1.34      121  |   -0.78 2267 |   -0.56 2163 |  -23.58 2840 |  Central Mich.
2313  Jordanna Schrecker        =  -1.34      217  |   -1.91 2939 |   +0.58  977 |  -11.74 2329 |  Sacred Heart
2314  Laia Izquierdo Altimira   =  -1.34      177  |   -1.55 2782 |   +0.21 1337 |   -7.87 2069 |  Manhattan
2315  Emma Heaney               =  -1.34      128  |   -1.39 2691 |   +0.05 1513 |  -10.18 2232 |  Lafayette
2316  Ongolea Afu               =  -1.35      151  |   -0.01 1531 |   -1.33 2743 |   -1.25 1580 |  West Ga.
2317  Zhen Verburgt             =  -1.35      226  |   -0.96 2410 |   -0.39 1995 |  -10.73 2266 |  Ball St.
2318  Fantasia James            =  -1.35      163  |   -1.42 2709 |   +0.07 1494 |  -10.29 2237 |  FIU
2319  Naiya Carney              =  -1.35      151  |   -1.52 2761 |   +0.17 1380 |  -17.08 2594 |  A&M-Corpus Christi
2320  Payton Dulin              =  -1.35      173  |   -0.11 1613 |   -1.24 2693 |  -12.41 2374 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Kristian Hieskill         =  -1.35      116  |   -0.24 1743 |   -1.11 2613 |  -17.78 2625 |  Tarleton St.
2322  Payton Rechlicz           =  -1.35      346  |   -0.48 1983 |   -0.87 2421 |   -7.89 2074 |  Milwaukee
2323  Teaira Kelley             =  -1.36      326  |   -0.42 1930 |   -0.94 2477 |  -10.73 2265 |  New Haven
2324  Erika Mace                =  -1.36      298  |   -0.53 2034 |   -0.83 2390 |  -11.71 2328 |  San Jose St.
2325  MD Ntambue                =  -1.36      306  |   -1.24 2591 |   -0.12 1696 |  -10.50 2251 |  Loyola Chicago
2326  Rania Curry               =  -1.36      123  |   -0.26 1763 |   -1.10 2602 |  -18.44 2654 |  N.C. A&T
2327  Maliyah Lofton            =  -1.36      170  |   -1.57 2803 |   +0.20 1339 |   -0.89 1539 |  Mercer
2328  Chania Price              =  -1.36      214  |   -0.41 1920 |   -0.95 2498 |   +0.02 1468 |  North Texas
2329  Rachael Chilicki          =  -1.36      141  |   -0.53 2037 |   -0.83 2396 |  -22.71 2814 |  Mount St. Mary's
2330  Milee Smith               =  -1.37      132  |   -1.11 2507 |   -0.25 1840 |   -4.04 1785 |  Dayton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Laura Frances Willis      =  -1.37      161  |   -1.31 2639 |   -0.06 1636 |  -15.21 2512 |  A&M-Corpus Christi
2332  Averie Harding            =  -1.38      152  |   -0.12 1619 |   -1.26 2707 |   -2.43 1665 |  New Hampshire
2333  Alahnna Simpson           =  -1.38      182  |   -0.17 1668 |   -1.21 2674 |  -17.24 2601 |  Eastern Ill.
2334  LAKIARA ALEXANDER         =  -1.38      234  |   -0.69 2193 |   -0.69 2272 |  -13.89 2441 |  Tennessee St.
2335  Karris Allen              =  -1.38      285  |   +0.14 1385 |   -1.52 2835 |  -17.54 2613 |  Southeast Mo. St.
2336  Leah Middleton            =  -1.39      308  |   +0.28 1266 |   -1.67 2900 |   -5.40 1885 |  NIU
2337  Joya Crawford             =  -1.39      214  |   +0.14 1379 |   -1.53 2839 |   -2.06 1637 |  Cincinnati
2338  Diamond Hunter            =  -1.39      101  |   -1.31 2641 |   -0.08 1652 |  -35.76 3066 |  Southern U.
2339  Tiauna King               =  -1.40      176  |   -1.16 2535 |   -0.24 1828 |  -10.80 2269 |  Troy
2340  Matilde Motta             =  -1.40      185  |   -1.47 2738 |   +0.07 1490 |  -16.11 2551 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Riley Milausnic           =  -1.40      113  |   -1.54 2776 |   +0.14 1411 |  -18.16 2646 |  UNC Asheville
2342  Kayla Lorenz              =  -1.40      197  |   -0.66 2159 |   -0.74 2322 |  -12.88 2398 |  San Jose St.
2343  Amanda Ajobiewe           =  -1.40      237  |   -0.81 2297 |   -0.59 2186 |   +0.66 1413 |  Georgetown
2344  My'Asia Young             =  -1.40      165  |   -0.67 2170 |   -0.73 2313 |   +2.48 1255 |  Western Caro.
2345  McKenna Hoyt              =  -1.41       86  |   -0.45 1952 |   -0.96 2502 |  -16.19 2556 |  Longwood
2346  Noelia Mourino            =  -1.41      137  |   -0.71 2213 |   -0.70 2281 |   -1.09 1565 |  San Francisco
2347  Olivia Austin             =  -1.41      195  |   -2.10 2994 |   +0.69  865 |   -3.24 1716 |  Dartmouth
2348  Elana Weisman             =  -1.42      266  |   -0.63 2126 |   -0.79 2358 |   -4.07 1786 |  Bucknell
2349  Juju Leroux               =  -1.42      238  |   -1.24 2597 |   -0.18 1760 |   -8.92 2152 |  Fla. Atlantic
2350  Finley Kennedy            =  -1.42      242  |   -0.37 1874 |   -1.05 2576 |  -14.39 2467 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Chrishawn Coleman         =  -1.42      269  |   -0.56 2068 |   -0.86 2416 |  -12.50 2380 |  Kansas City
2352  Aeris Macon               =  -1.42      173  |   -1.12 2510 |   -0.30 1899 |  -17.56 2616 |  Grambling
2353  Kayla Lee                 =  -1.43       89  |   -1.06 2475 |   -0.37 1974 |  -13.36 2424 |  Bethune-Cookman
2354  Gloria Tony               =  -1.43      215  |   -1.14 2521 |   -0.29 1894 |   -6.90 1996 |  UNC Greensboro
2355  Maddie Moody              =  -1.43      167  |   +0.15 1371 |   -1.58 2863 |   -8.85 2145 |  Marshall
2356  Kaylyn Lelie              =  -1.43       97  |   -1.17 2546 |   -0.26 1849 |  -31.73 3023 |  Bellarmine
2357  Nevaeh Wingate            =  -1.44      142  |   -2.17 3016 |   +0.74  822 |  -10.88 2274 |  NIU
2358  Alex Brown                =  -1.44      121  |   -1.24 2595 |   -0.20 1781 |   -5.24 1869 |  Stony Brook
2359  Riley Smith               =  -1.44       96  |   -1.67 2842 |   +0.23 1312 |  -27.22 2945 |  Central Mich.
2360  Ni'Rah Clark              =  -1.44      148  |   -0.51 2010 |   -0.93 2471 |  -14.80 2492 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Mya Alston                =  -1.44      128  |   -0.51 2011 |   -0.93 2473 |  -13.15 2414 |  Quinnipiac
2362  Emily Monson              =  -1.45      194  |   -0.55 2051 |   -0.90 2448 |  -10.56 2259 |  Jacksonville St.
2363  Skylar Durley             =  -1.45      169  |   -0.55 2055 |   -0.90 2446 |  -17.59 2619 |  Penn St.
2364  Kelian Cedano             =  -1.45      204  |   -0.43 1934 |   -1.03 2552 |   -7.86 2067 |  Hofstra
2365  Sarah Baker               =  -1.45      160  |   -0.94 2392 |   -0.51 2105 |   -4.54 1818 |  Youngstown St.
2366  Riley Stack               =  -1.45      262  |   +0.83  840 |   -2.28 3040 |   -8.40 2110 |  Old Dominion
2367  Keira Hudson              =  -1.45      187  |   -1.57 2802 |   +0.11 1445 |   -5.55 1899 |  USC Upstate
2368  Leyla Minor               =  -1.46      216  |   -1.16 2537 |   -0.30 1897 |   -6.66 1974 |  UNC Greensboro
2369  Jolie Mantz               =  -1.46      174  |   -1.38 2682 |   -0.08 1657 |  -12.41 2375 |  South Alabama
2370  Tyra Robinson             =  -1.47      151  |   -1.28 2624 |   -0.19 1775 |  -11.49 2315 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Liana Salamone            =  -1.47      287  |   -1.02 2445 |   -0.45 2052 |  -10.73 2264 |  Central Conn. St.
2372  Feryal Defne Atli         =  -1.47      203  |   +0.33 1224 |   -1.80 2934 |   -8.80 2139 |  App State
2373  Emma Kirby                =  -1.48      226  |   -1.10 2500 |   -0.37 1982 |  -10.95 2275 |  Sacred Heart
2374  Hailey Smith              =  -1.48      187  |   -0.94 2391 |   -0.54 2135 |   -9.43 2185 |  IU Indy
2375  Shariah Baynes            =  -1.48      199  |   -0.93 2381 |   -0.55 2151 |   +0.68 1410 |  UMBC
2376  Kaila Francis             =  -1.48      127  |   -1.66 2838 |   +0.18 1366 |  -12.07 2352 |  Colgate
2377  Janette Aarnio            =  -1.48      325  |   +0.34 1218 |   -1.82 2940 |  -14.29 2459 |  UTRGV
2378  Kendall Lacoste           =  -1.48      116  |   -0.92 2374 |   -0.56 2164 |  -17.88 2629 |  West Florida
2379  Sophia Rampulla           =  -1.48      113  |   -0.37 1876 |   -1.11 2615 |  -14.32 2463 |  Milwaukee
2380  Carley Hamilton           =  -1.49      132  |   -0.15 1647 |   -1.34 2745 |  -21.53 2776 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Emmanuelle Kaldjob        =  -1.49      147  |   -0.86 2328 |   -0.63 2212 |  -24.48 2873 |  Chicago St.
2382  Yolanda Floyd             =  -1.49      204  |   -0.56 2071 |   -0.93 2470 |  -16.56 2576 |  Presbyterian
2383  Addison Klosterbuer       =  -1.49      160  |   -0.83 2308 |   -0.67 2248 |  -15.22 2514 |  North Dakota
2384  Alli Harness              =  -1.49      104  |   -1.17 2539 |   -0.33 1934 |  -11.16 2288 |  Western Mich.
2385  Tasha Chudy               =  -1.50      163  |   +0.25 1292 |   -1.75 2924 |  -14.07 2448 |  Lafayette
2386  Anna Lassan               =  -1.50      110  |   -1.19 2560 |   -0.30 1904 |  -14.17 2451 |  Detroit Mercy
2387  Jazlyn Powell             =  -1.50       88  |   -0.63 2128 |   -0.87 2425 |  -21.43 2774 |  Lindenwood
2388  Da'Naya Ross              =  -1.50      314  |   +0.58 1040 |   -2.08 3005 |  -17.46 2607 |  Grambling
2389  Autumn Simon              =  -1.51      132  |   -1.69 2847 |   +0.18 1365 |  -24.29 2867 |  Delaware St.
2390  Evangelia Paulk           =  -1.51      104  |   -0.22 1714 |   -1.29 2725 |   -0.01 1469 |  Iowa St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Evelyn Freeman            =  -1.51      176  |   -0.41 1919 |   -1.10 2606 |  -10.76 2267 |  Tennessee Tech
2392  Makayla Minshall          =  -1.51      162  |   -0.56 2073 |   -0.95 2496 |  -18.21 2648 |  Queens (NC)
2393  Breayah Jefferson         =  -1.52      118  |   -0.47 1964 |   -1.05 2579 |  -24.03 2857 |  Morehead St.
2394  Katie Duncan              =  -1.52      184  |   -0.67 2173 |   -0.85 2403 |  -11.13 2286 |  New Mexico
2395  Mariah Knight             =  -1.52      129  |   -0.92 2372 |   -0.60 2194 |  -26.60 2938 |  Georgia St.
2396  Mya Cotto                 =  -1.52      280  |   -1.61 2820 |   +0.08 1477 |  -13.01 2408 |  Little Rock
2397  Anyra Wilson              =  -1.52      285  |   -1.09 2485 |   -0.44 2039 |   -4.83 1843 |  Nicholls
2398  Hillary Offing            =  -1.52      141  |   -0.42 1929 |   -1.11 2611 |  -12.13 2359 |  Valparaiso
2399  Maci Rhoades              =  -1.53      172  |   -0.75 2243 |   -0.77 2346 |  -15.34 2521 |  Valparaiso
2400  Amany Lopez               =  -1.53      130  |   -1.57 2804 |   +0.04 1517 |  -17.52 2611 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Morane Dossou             =  -1.53      175  |   -0.19 1684 |   -1.34 2744 |   -6.59 1968 |  UT Arlington
2402  Carlotta Cocuzza          =  -1.53      163  |   -0.59 2096 |   -0.94 2480 |   -9.77 2211 |  CSUN
2403  Summer Faleafa            =  -1.53      226  |   -1.53 2774 |   -0.00 1567 |  -10.08 2227 |  ULM
2404  Monica Williams           =  -1.53      160  |   -2.40 3053 |   +0.87  715 |   -8.97 2155 |  Ohio
2405  Ashari Cassell            =  -1.54      148  |   -0.46 1963 |   -1.07 2590 |  -11.03 2283 |  Cal St. Fullerton
2406  Chelsea Dike              =  -1.54       83  |   -0.96 2409 |   -0.58 2175 |  -18.38 2653 |  East Carolina
2407  Kennedi Alexander         =  -1.54      205  |   -0.25 1754 |   -1.29 2718 |  -12.79 2395 |  Lamar University
2408  Meg Lucas                 =  -1.54      328  |   -0.59 2100 |   -0.95 2490 |   -8.76 2135 |  Buffalo
2409  Ella Averill              =  -1.54      161  |   -1.58 2810 |   +0.04 1523 |   -6.81 1989 |  Fordham
2410  Brenae Jones-Grant        =  -1.55      175  |   -1.54 2779 |   -0.00 1569 |  -14.46 2474 |  Queens (NC)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Talia Kemp                =  -1.55      262  |   -0.79 2276 |   -0.76 2338 |  -13.74 2436 |  Little Rock
2412  Norah Moo                 =  -1.55      228  |   -0.76 2255 |   -0.78 2353 |   -8.92 2150 |  UNLV
2413  Kayla Stidham             =  -1.55      119  |   -0.88 2337 |   -0.67 2254 |   -5.64 1906 |  Bowling Green
2414  Savannah Stoker           =  -1.55      222  |   +0.67  971 |   -2.22 3030 |  -14.92 2500 |  Utah Tech
2415  Haya Abdel Aal            =  -1.55      120  |   -1.33 2651 |   -0.22 1815 |  -28.09 2965 |  Bellarmine
2416  Kristina Rakotobe         =  -1.55      201  |   -0.94 2396 |   -0.61 2198 |   -7.38 2034 |  UNC Greensboro
2417  Graecyn Parahi            =  -1.56      205  |   -1.22 2579 |   -0.33 1939 |  -14.92 2499 |  UC Riverside
2418  Hailee Brennen            =  -1.56       94  |   -0.93 2384 |   -0.63 2214 |  -11.21 2294 |  IU Indy
2419  Valerie Norwood           =  -1.56      114  |   -1.29 2628 |   -0.28 1867 |  -13.42 2427 |  New Mexico
2420  Jesstynie Scott           =  -1.56      215  |   -1.15 2533 |   -0.41 2017 |   -9.14 2172 |  Longwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Klea Kaci                 =  -1.57      102  |   -1.32 2647 |   -0.24 1832 |  -13.10 2412 |  Wichita St.
2422  Peyton Bradley            =  -1.57      186  |   -0.51 2018 |   -1.06 2581 |   -8.02 2080 |  UAB
2423  Inés Monteagudo           =  -1.57      104  |   -0.06 1570 |   -1.51 2828 |  -15.42 2524 |  Boston U.
2424  Avery Knapp               =  -1.57      101  |   -0.98 2425 |   -0.60 2190 |  -26.19 2931 |  Cal Poly
2425  Elise Hill                =  -1.57      182  |   -2.07 2982 |   +0.50 1058 |   -3.57 1746 |  SMU
2426  Ari Mason                 =  -1.58       97  |   -1.08 2480 |   -0.49 2091 |  -23.78 2849 |  LSU New Orleans
2427  Jovana Spasovski          =  -1.58      118  |   -1.56 2787 |   -0.02 1586 |  -19.59 2713 |  Tarleton St.
2428  Maleyni Tolliver          =  -1.58      162  |   -0.58 2089 |   -1.00 2528 |  -17.57 2617 |  San Jose St.
2429  Molly Joyce               =  -1.58      296  |   -1.21 2572 |   -0.37 1978 |   +0.51 1425 |  South Dakota
2430  Carley Voce               =  -1.58       95  |   -1.38 2685 |   -0.20 1788 |  -17.83 2628 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Keandra Koorits           =  -1.58      166  |   -0.49 1996 |   -1.09 2596 |   -5.40 1883 |  Pepperdine
2432  Paris Bass                =  -1.58      112  |   -1.77 2887 |   +0.19 1352 |  -20.75 2748 |  Chicago St.
2433  Desi Taylor               =  -1.58      204  |   -1.03 2451 |   -0.56 2157 |  -20.42 2741 |  UMES
2434  NiYonna Asbelle           =  -1.59      282  |   -1.06 2471 |   -0.53 2124 |  -15.61 2532 |  UNC Asheville
2435  Laynee Torres-Kahapea     =  -1.59      298  |   -0.87 2332 |   -0.72 2295 |  -15.78 2537 |  Portland St.
2436  Jenna Van Schaik          =  -1.59       82  |   -0.80 2287 |   -0.78 2356 |   -1.91 1621 |  Illinois St.
2437  Laniah Davis              =  -1.59      134  |   -1.26 2613 |   -0.32 1931 |  -11.43 2306 |  NIU
2438  Presly Samz               =  -1.59      138  |   -1.30 2632 |   -0.29 1891 |  -18.84 2677 |  Lipscomb
2439  Na-kyah Williams          =  -1.59      188  |   -1.95 2948 |   +0.36 1188 |  -13.09 2411 |  Central Conn. St.
2440  Audrey Chen               =  -1.59      196  |   -0.63 2130 |   -0.96 2506 |   -9.99 2221 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Anise Geiger              =  -1.60      133  |   +0.67  967 |   -2.27 3036 |  -30.45 3008 |  Delaware St.
2442  MADDIE.PENNEY             =  -1.60      194  |   -0.40 1904 |   -1.20 2671 |  -17.94 2632 |  UT Martin
2443  Ashley Buragas            =  -1.60      223  |   -0.65 2145 |   -0.95 2492 |  -15.21 2513 |  Le Moyne
2444  Lilly Amor                =  -1.60      235  |   +0.74  906 |   -2.34 3049 |   -2.72 1680 |  San Diego
2445  Mani Piljevic             =  -1.60      223  |   -0.89 2344 |   -0.72 2294 |   -9.00 2158 |  Fla. Atlantic
2446  Ysabella Von Seipler      =  -1.60      121  |   -0.52 2022 |   -1.09 2593 |  -27.77 2960 |  Cal Poly
2447  Madison Bob               =  -1.61      211  |   -0.25 1747 |   -1.36 2758 |   -3.69 1759 |  George Mason
2448  Ana Zesati                =  -1.61      178  |   -0.61 2117 |   -1.00 2530 |  -10.18 2233 |  Manhattan
2449  Macy Wike                 =  -1.61      102  |   -0.02 1534 |   -1.59 2868 |   -8.41 2112 |  USC Upstate
2450  Sidni Middleton           =  -1.61      194  |   -0.91 2367 |   -0.70 2285 |  -16.01 2543 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Lexi Primus               =  -1.61      225  |   -0.36 1863 |   -1.25 2704 |  -16.05 2546 |  Lipscomb
2452  Kailey Starks             =  -1.62      200  |   -0.45 1955 |   -1.17 2650 |   -7.73 2057 |  Western Mich.
2453  Amarah Streiff            =  -1.62      204  |   -0.63 2127 |   -0.99 2526 |   -9.63 2198 |  Colgate
2454  MG Talle                  =  -1.62      243  |   -1.55 2784 |   -0.07 1644 |   -4.48 1813 |  Dayton
2455  Kayla Solomon             =  -1.62      262  |   -0.93 2382 |   -0.69 2275 |   -1.25 1579 |  UMass Lowell
2456  Evelini Smith             =  -1.62      145  |   +0.42 1157 |   -2.05 3000 |   -6.34 1954 |  Oregon St.
2457  Faith Acker               =  -1.63      116  |   -0.37 1871 |   -1.26 2708 |  -15.23 2516 |  SFA
2458  Kamrah Banks              =  -1.63      114  |   -1.71 2863 |   +0.08 1483 |  -22.81 2819 |  Penn St.
2459  Shiloh Kalenga            =  -1.63      213  |   -0.26 1759 |   -1.38 2770 |  -14.42 2470 |  Kansas City
2460  Shaneka Campbell          =  -1.65       91  |   -0.13 1630 |   -1.52 2833 |   -5.65 1908 |  Richmond


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Ava Miller                =  -1.65      104  |   -2.16 3011 |   +0.51 1043 |   -7.20 2021 |  South Dakota
2462  Caroline Thiel            =  -1.65       83  |   -0.72 2222 |   -0.93 2472 |  -15.03 2506 |  Charlotte
2463  Ryan Oldaker              =  -1.65      199  |   -1.52 2766 |   -0.13 1713 |   -9.71 2205 |  Marist
2464  Sydnie Rodriguez          =  -1.66      230  |   -0.79 2279 |   -0.86 2417 |  -13.03 2409 |  San Jose St.
2465  Grecia Ferrer Leal        =  -1.66      266  |   -2.29 3043 |   +0.64  915 |   -5.59 1901 |  FIU
2466  Alanah Pooler             =  -1.66      161  |   -0.99 2429 |   -0.67 2255 |  -17.65 2620 |  Alabama St.
2467  Venla Ulander             =  -1.66      168  |   -1.39 2688 |   -0.27 1866 |  -14.86 2495 |  North Ala.
2468  N'Kiyah Burge             =  -1.66      108  |   -0.98 2423 |   -0.69 2269 |  -18.06 2640 |  UIW
2469  Lily Espelet              =  -1.67      210  |   -0.49 1994 |   -1.18 2657 |  -16.93 2590 |  UT Martin
2470  Eva Love                  =  -1.67      152  |   -1.19 2558 |   -0.48 2077 |   -4.39 1808 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Jessica Borders           =  -1.67       98  |   -0.83 2311 |   -0.85 2402 |  -22.37 2804 |  UTRGV
2472  Kaylani Polk              =  -1.68      195  |   -0.72 2224 |   -0.95 2497 |  -16.00 2542 |  UC Riverside
2473  Petra Bozan               =  -1.68      272  |   +0.01 1506 |   -1.69 2910 |  -17.07 2593 |  Penn St.
2474  Jordan Meulemans          =  -1.68      300  |   -0.07 1577 |   -1.61 2876 |   -5.32 1877 |  Marquette
2475  Jolie Bonderer            =  -1.68      198  |   -1.88 2926 |   +0.20 1350 |  -21.09 2763 |  Southeast Mo. St.
2476  Denika Lightbourne        =  -1.68      233  |   -0.57 2079 |   -1.11 2618 |   -9.17 2175 |  FGCU
2477  Olivia Grgicevich Lassey  =  -1.68      257  |   -1.17 2541 |   -0.52 2112 |   -8.72 2128 |  Manhattan
2478  Maddie Kiper              =  -1.69       89  |   -1.51 2757 |   -0.18 1762 |  -23.27 2833 |  Kent St.
2479  Cristina Jones            =  -1.69      322  |   -0.25 1753 |   -1.44 2796 |   -3.51 1744 |  Seattle U
2480  Skylar White              =  -1.70       81  |   -1.22 2581 |   -0.47 2069 |  -31.75 3024 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Senoj Jones               =  -1.71      279  |   -1.75 2882 |   +0.05 1514 |  -12.53 2384 |  Little Rock
2482  Kimora Berry              =  -1.71      122  |   -0.66 2160 |   -1.05 2574 |  -20.90 2756 |  Niagara
2483  Lexi Castator             =  -1.71      181  |   -0.68 2179 |   -1.03 2558 |   -5.84 1921 |  USC Upstate
2484  Amber Furch               =  -1.71      124  |   -0.68 2183 |   -1.03 2554 |  -24.12 2860 |  Long Beach St.
2485  Mahaila Harrison          =  -1.71      266  |   -0.04 1555 |   -1.67 2901 |  -12.89 2400 |  Nevada
2486  Dylan Swindle             =  -1.72      239  |   +0.26 1285 |   -1.97 2980 |   -8.04 2083 |  Cal St. Fullerton
2487  Sini Luukkonen            =  -1.72      238  |   -0.28 1791 |   -1.44 2794 |  -15.61 2531 |  Kent St.
2488  Kylah Silver              =  -1.72      187  |   -1.21 2573 |   -0.51 2107 |   -7.62 2052 |  Providence
2489  Ava Lamonica              =  -1.73      343  |   -0.93 2378 |   -0.80 2370 |   -9.10 2168 |  Buffalo
2490  Karson Martin             =  -1.73      349  |   -0.36 1868 |   -1.37 2761 |   -7.47 2042 |  Tennessee Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Leila Nunez               =  -1.73      342  |   -1.17 2547 |   -0.56 2160 |  -11.91 2342 |  LIU
2492  Devyn Quigley             =  -1.73      296  |   +0.21 1322 |   -1.95 2975 |  -18.09 2642 |  Penn St.
2493  Jayci Allen               =  -1.74      270  |   -0.32 1821 |   -1.42 2789 |   -3.33 1722 |  Indiana St.
2494  Kenaya Klintman           =  -1.74      255  |   -0.75 2246 |   -0.99 2525 |  -17.75 2623 |  Georgia St.
2495  Tuana Coskun              =  -1.75      248  |   -1.17 2538 |   -0.58 2177 |   -8.18 2090 |  East Carolina
2496  Kate McGinnis             =  -1.75      155  |   +0.15 1374 |   -1.89 2963 |  -14.15 2450 |  Belmont
2497  Mathis Dritz              =  -1.75       89  |   -0.91 2368 |   -0.84 2398 |  -12.53 2383 |  Columbia
2498  Paulina Reichenauer       =  -1.75       95  |   -1.11 2503 |   -0.64 2231 |  -19.23 2692 |  Queens (NC)
2499  Alexa Hocevar             =  -1.75      243  |   -0.38 1890 |   -1.37 2762 |   -2.78 1687 |  Cleveland St.
2500  Kendall Sneed             =  -1.76      216  |   -0.99 2432 |   -0.77 2342 |   -9.87 2215 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Emmanuelle Broude         =  -1.76      141  |   -1.41 2704 |   -0.35 1949 |  -14.70 2485 |  Wofford
2502  Yasmine Djibril           =  -1.76      224  |   -1.90 2936 |   +0.14 1417 |   -9.04 2159 |  Canisius
2503  Makylah Moore             =  -1.77      289  |   -0.39 1902 |   -1.37 2767 |  -18.86 2679 |  UMES
2504  Brooke Murrell            =  -1.77      233  |   -1.04 2458 |   -0.74 2316 |  -17.41 2605 |  Denver
2505  Chazlyn Dettor            =  -1.78      158  |   -1.09 2488 |   -0.69 2273 |  -16.55 2575 |  UTRGV
2506  Maya Summerville          =  -1.78      120  |   -1.74 2873 |   -0.04 1614 |  -10.14 2229 |  Northeastern
2507  Zoe Richardson            =  -1.78      100  |   -1.74 2877 |   -0.04 1606 |  -13.98 2443 |  USC Upstate
2508  Saniah Tyler              =  -1.79      225  |   -1.70 2856 |   -0.09 1659 |  -14.43 2472 |  Lindenwood
2509  Diana Szakolczi           =  -1.79      210  |   -0.85 2319 |   -0.94 2479 |  -24.34 2869 |  Southeastern La.
2510  Katie Ledden              =  -1.80       81  |   -1.65 2835 |   -0.15 1737 |  -20.01 2729 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Elise Jaeger              =  -1.80      241  |   -0.67 2174 |   -1.12 2626 |  -18.93 2683 |  UNI
2512  Rylie Beers               =  -1.80      116  |   -1.62 2827 |   -0.18 1767 |  -19.33 2698 |  Belmont
2513  Lana Korićanac            =  -1.80      113  |   -1.15 2530 |   -0.66 2238 |  -17.80 2626 |  Eastern Ill.
2514  Anistan Leu               =  -1.80      158  |   -1.23 2587 |   -0.57 2170 |  -12.32 2369 |  Omaha
2515  Missy Nuku                =  -1.80      196  |   -2.25 3031 |   +0.44 1104 |  -13.65 2435 |  Sacred Heart
2516  Katie Criswell            =  -1.80      218  |   -1.06 2470 |   -0.75 2326 |  -13.00 2407 |  Belmont
2517  Monet Witherspoon         =  -1.81       87  |   -1.09 2490 |   -0.72 2298 |  -14.68 2484 |  Brown
2518  Rachel Griffin            =  -1.81      111  |   -1.47 2741 |   -0.34 1946 |  -23.63 2843 |  Alabama St.
2519  Pearson McVay             =  -1.81      114  |   -1.73 2870 |   -0.09 1658 |  -22.24 2798 |  Little Rock
2520  Rhianna Battles           =  -1.82      110  |   -1.29 2631 |   -0.52 2115 |  -20.81 2750 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Arissa Jenkins            =  -1.82       88  |   -0.71 2212 |   -1.11 2612 |  -19.85 2723 |  Kennesaw St.
2522  Cece Bonner               =  -1.82      228  |   -0.47 1971 |   -1.34 2748 |  -12.13 2358 |  Oakland
2523  Liv Blomkvist             =  -1.82      180  |   -0.91 2369 |   -0.91 2452 |  -16.23 2560 |  Wyoming
2524  Rebecca Moors             =  -1.82      231  |   -0.38 1885 |   -1.44 2795 |  -11.24 2297 |  Hawaii
2525  Imani Warren              =  -1.82      224  |   -1.72 2864 |   -0.11 1681 |   -2.08 1640 |  UTEP
2526  Trista Whitney            =  -1.83       96  |   -0.30 1802 |   -1.53 2838 |  -23.31 2834 |  UMES
2527  Braelynn Barnett          =  -1.83      109  |   -1.28 2626 |   -0.55 2147 |   -8.33 2102 |  San Diego
2528  Angie Smith               =  -1.83      205  |   -1.46 2733 |   -0.37 1981 |  -13.89 2440 |  Oakland
2529  Rosalie Mercille          =  -1.84      287  |   -0.12 1617 |   -1.72 2915 |  -12.08 2353 |  Loyola Chicago
2530  Cici Hernandez            =  -1.84      236  |   -0.24 1738 |   -1.60 2870 |   -8.83 2142 |  Mercyhurst


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Jayden Terry              =  -1.84      252  |   +0.44 1137 |   -2.28 3039 |  -16.04 2544 |  Wright St.
2532  Madison Davis             =  -1.84      241  |   -0.34 1846 |   -1.49 2820 |   -9.50 2191 |  Western Ill.
2533  Mya Crawford              =  -1.84      235  |   -0.96 2412 |   -0.88 2429 |  -13.00 2406 |  Drake
2534  Nykira Arrington          =  -1.84      115  |   -1.44 2719 |   -0.40 2010 |  -18.77 2671 |  Queens (NC)
2535  Jade Brown                =  -1.84      184  |   -2.20 3021 |   +0.35 1190 |  -10.98 2278 |  Omaha
2536  Sophie Chard Peloquin     =  -1.84       84  |   -0.05 1558 |   -1.79 2932 |  -26.59 2936 |  UT Martin
2537  Charlotte Adams-Lopez     =  -1.85      323  |   -0.34 1847 |   -1.50 2824 |   -6.35 1955 |  Brown
2538  Danijela Kujovic          =  -1.85      158  |   -0.43 1942 |   -1.42 2787 |  -22.34 2802 |  Long Beach St.
2539  Nevaeh Williams           =  -1.85      175  |   -1.56 2793 |   -0.29 1888 |  -23.03 2826 |  Central Mich.
2540  Fleur Gamal               =  -1.86      166  |   -1.47 2740 |   -0.38 1992 |  -11.95 2343 |  Colgate


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Ugne Sirtautaite          =  -1.86      214  |   -1.22 2577 |   -0.64 2224 |   -8.00 2078 |  Fordham
2542  Brooklin Dailey           =  -1.86      231  |   -1.40 2695 |   -0.46 2062 |  -10.42 2242 |  Drake
2543  Page Greenburg            =  -1.86      148  |   -0.65 2141 |   -1.22 2681 |   -7.16 2015 |  Robert Morris
2544  Carla Baguda              =  -1.87      113  |   -1.82 2907 |   -0.05 1617 |  -22.45 2806 |  Samford
2545  Liem Bastekar             =  -1.87       88  |   -1.23 2582 |   -0.64 2226 |  -29.77 2996 |  Niagara
2546  Zoe Mesuch                =  -1.87      358  |   +0.15 1375 |   -2.01 2990 |   -7.26 2024 |  Navy
2547  Alondra Lizama            =  -1.87       90  |   -0.28 1787 |   -1.59 2864 |  -29.31 2988 |  Northern Ariz.
2548  Olivia Young              =  -1.87      376  |   -1.59 2814 |   -0.28 1869 |   -5.69 1911 |  Brown
2549  Kaylin Jackson            =  -1.87      168  |   -1.75 2883 |   -0.12 1691 |   -4.12 1791 |  SMU
2550  Hayley Johnson            =  -1.87       86  |   -1.45 2727 |   -0.42 2028 |  -21.54 2777 |  Wyoming


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Madeline Gibbs            =  -1.88      130  |   +0.33 1221 |   -2.21 3029 |   -8.33 2103 |  Eastern Wash.
2552  Hailey Jackson            =  -1.88      228  |   -0.71 2209 |   -1.17 2654 |   -6.42 1959 |  UAB
2553  Emily VanTimmeren         =  -1.88      136  |   -1.06 2466 |   -0.82 2383 |  -12.00 2348 |  Western Mich.
2554  Kateri Poole              =  -1.88      151  |   -1.35 2662 |   -0.53 2126 |   +2.97 1217 |  Arkansas
2555  Karly Fischer             =  -1.88      196  |   -1.56 2788 |   -0.32 1927 |  -11.17 2289 |  Marist
2556  Brenna Rucker             =  -1.88      260  |   -1.70 2854 |   -0.18 1773 |  -14.34 2465 |  Lindenwood
2557  Madison Johnson           =  -1.88      173  |   -2.07 2984 |   +0.19 1356 |  -19.79 2721 |  CSU Bakersfield
2558  Arlisha Boston            =  -1.89       99  |   -1.18 2553 |   -0.71 2289 |  -18.34 2652 |  Hampton
2559  Kamryn Grant              =  -1.89      205  |   -1.35 2663 |   -0.54 2141 |  -16.84 2587 |  Florida A&M
2560  Kennedy Horton            =  -1.89      126  |   -0.38 1892 |   -1.50 2825 |  -23.10 2827 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Avani Tella               =  -1.89      138  |   -2.50 3064 |   +0.61  942 |   -6.23 1948 |  Mercer
2562  Alexis Davis              =  -1.89      149  |   -2.14 3004 |   +0.25 1291 |  -17.55 2615 |  Norfolk St.
2563  Anna Becker               =  -1.89      252  |   -1.30 2633 |   -0.59 2184 |  -10.45 2247 |  Drake
2564  Hannah Smith              =  -1.89      224  |   -0.43 1939 |   -1.46 2809 |  -14.04 2447 |  Troy
2565  Hana Predojevic           =  -1.90      249  |   +0.39 1179 |   -2.28 3038 |  -15.70 2536 |  Campbell
2566  Ashanti Dias              =  -1.90      173  |   -0.95 2405 |   -0.95 2485 |  -22.54 2810 |  Long Beach St.
2567  Taliah Martin             =  -1.90       87  |   -1.55 2783 |   -0.35 1954 |  -23.73 2845 |  Troy
2568  Mydrea Moore              =  -1.90      210  |   -1.65 2836 |   -0.26 1843 |  -16.62 2578 |  CSU Bakersfield
2569  Kennedy Moore             =  -1.91       96  |   -0.94 2395 |   -0.96 2503 |  -22.29 2801 |  Montana
2570  Kailani Merrell           =  -1.91      120  |   -1.74 2875 |   -0.17 1752 |   -8.92 2151 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Aaliyah Gayles            =  -1.91      278  |   -0.22 1724 |   -1.68 2908 |  -19.27 2695 |  Utah St.
2572  Megan Campbell            =  -1.91      115  |   +0.09 1424 |   -2.00 2984 |  -16.40 2566 |  Wright St.
2573  Ava Black                 =  -1.91      265  |   -0.70 2199 |   -1.21 2678 |  -16.78 2584 |  Penn St.
2574  Lilah Turnbull            =  -1.92      178  |   -2.44 3056 |   +0.52 1030 |  -26.47 2932 |  Central Mich.
2575  Abby Eller                =  -1.92      101  |   -1.50 2752 |   -0.42 2029 |  -17.22 2599 |  Wofford
2576  Isis Johnson-Musah        =  -1.92      175  |   -1.09 2489 |   -0.83 2391 |   -9.89 2218 |  Charlotte
2577  Dylande Innocent          =  -1.93      106  |   -0.13 1628 |   -1.80 2933 |  -23.81 2851 |  Presbyterian
2578  Jessica Woods             =  -1.93      297  |   -0.69 2192 |   -1.24 2692 |  -14.02 2445 |  Campbell
2579  Eszter Turi               =  -1.93      127  |   -0.90 2355 |   -1.03 2553 |  -28.96 2980 |  Saint Peter's
2580  Ciona Wells               =  -1.93      179  |   -1.93 2944 |   +0.00 1562 |  -16.09 2548 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Niylia Wilkins            =  -1.93       96  |   -1.05 2464 |   -0.88 2431 |  -25.12 2900 |  Norfolk St.
2582  Makayla Roberson          =  -1.94      238  |   -1.26 2609 |   -0.68 2259 |  -14.36 2466 |  Samford
2583  Dresha Moore              =  -1.94      227  |   -0.89 2342 |   -1.05 2578 |  -16.23 2558 |  CSU Bakersfield
2584  Shayla Cordis             =  -1.94      124  |   -1.14 2520 |   -0.80 2372 |  -24.99 2894 |  Northern Ariz.
2585  Kayla Hopson              =  -1.94      234  |   -0.90 2350 |   -1.04 2569 |  -11.79 2332 |  Quinnipiac
2586  Keiryn McGuff             =  -1.94       87  |   -0.97 2414 |   -0.98 2521 |   -7.63 2053 |  San Francisco
2587  Atreonia Garner           =  -1.95      110  |   -1.61 2823 |   -0.33 1937 |  -22.15 2794 |  Little Rock
2588  Mariah Jones              =  -1.95       96  |   -1.41 2701 |   -0.55 2146 |  -25.96 2924 |  Delaware St.
2589  Hannah Richardson         =  -1.96      110  |   -0.44 1949 |   -1.51 2830 |  -23.85 2852 |  Lipscomb
2590  Raimi McCrary             =  -1.96       84  |   +0.17 1359 |   -2.13 3014 |   -9.48 2189 |  Abilene Christian


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Amaya Harris              =  -1.96      227  |   -1.04 2462 |   -0.91 2461 |  -24.38 2871 |  N.C. Central
2592  Paige Lofing              =  -1.96      166  |   -0.59 2099 |   -1.37 2763 |  -13.77 2437 |  Montana
2593  Shaila Forman             =  -1.96      220  |   -0.81 2296 |   -1.16 2646 |  -16.09 2549 |  Lamar University
2594  Lexi Salazar              =  -1.96      221  |   -0.37 1873 |   -1.59 2869 |  -11.46 2311 |  American
2595  Kylie Morris              =  -1.96      162  |   -0.74 2236 |   -1.22 2687 |  -16.53 2572 |  LIU
2596  Kylani Rookstool          =  -1.97      332  |   -0.58 2084 |   -1.39 2773 |  -18.03 2639 |  Utah St.
2597  Ebba Zalamans             =  -1.97      162  |   -0.76 2250 |   -1.21 2672 |  -18.61 2660 |  West Florida
2598  Londyn Walker             =  -1.97      186  |   -1.34 2658 |   -0.62 2211 |  -18.92 2682 |  Alabama St.
2599  Olivia Johnson            =  -1.97      133  |   -1.68 2845 |   -0.29 1889 |  -19.76 2719 |  UNC Asheville
2600  Sol Depetris              =  -1.97      138  |   -0.17 1660 |   -1.80 2935 |   -9.28 2180 |  Bowling Green


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Samaria Taylor            =  -1.97       94  |   -1.48 2743 |   -0.49 2087 |  -29.28 2986 |  Morehead St.
2602  London Gamble             =  -1.97      194  |   -1.30 2635 |   -0.67 2250 |  -16.77 2583 |  UC Riverside
2603  Kelsey Langston           =  -1.97      230  |   -2.20 3022 |   +0.23 1314 |  -11.70 2327 |  Cornell
2604  Amaris Timmons            =  -1.97       97  |   -1.25 2600 |   -0.72 2302 |  -14.27 2457 |  Purdue Fort Wayne
2605  Maddie Vejsicky           =  -1.97      194  |   -0.95 2403 |   -1.02 2549 |  -13.45 2430 |  Valparaiso
2606  Zoe Guice                 =  -1.97      240  |   -0.68 2182 |   -1.29 2723 |  -18.45 2656 |  Eastern Mich.
2607  Azjah Reeves              =  -1.98      175  |   -0.87 2334 |   -1.10 2608 |  -19.85 2722 |  Presbyterian
2608  Payton Dunbar             =  -1.98      192  |   -0.32 1820 |   -1.66 2896 |  -10.45 2246 |  Providence
2609  Audia Young               =  -1.98       86  |   -0.45 1950 |   -1.53 2837 |  -19.16 2689 |  Charlotte
2610  Sara Menendez             =  -1.98      103  |   -0.65 2148 |   -1.33 2741 |  -22.81 2820 |  Gardner-Webb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Ana Oliveira Dias         =  -1.98      166  |   -0.35 1856 |   -1.63 2885 |  -21.70 2782 |  Georgia St.
2612  Jesslynn Jalomo           =  -1.98      165  |   -0.93 2387 |   -1.05 2575 |  -14.85 2494 |  UTRGV
2613  Brooke Paquette           =  -1.98      247  |   -1.08 2479 |   -0.91 2455 |  -18.58 2659 |  Stonehill
2614  Kyla Hayes                =  -1.99      207  |   +0.02 1504 |   -2.00 2985 |   -4.66 1828 |  St. Bonaventure
2615  Jah'Naesia Spiers         =  -1.99       82  |   -1.46 2728 |   -0.53 2127 |  -18.83 2676 |  Mercer
2616  Ophir Weintraub           =  -1.99      145  |   -1.87 2922 |   -0.12 1695 |  -25.06 2898 |  FDU
2617  Kailani Lindsey           =  -1.99      173  |   -1.11 2506 |   -0.88 2432 |   -7.19 2020 |  Eastern Ky.
2618  Lila Posthuma             =  -1.99      204  |   -0.77 2265 |   -1.22 2682 |   -7.43 2039 |  Bradley
2619  Kyra Taylor               =  -1.99       98  |   -1.92 2941 |   -0.07 1645 |  -16.56 2577 |  Winthrop
2620  Adriana Blazquez          =  -2.00      271  |   -0.78 2272 |   -1.21 2676 |  -10.55 2258 |  SIUE


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Savannah Rowland          =  -2.00      158  |   -1.59 2811 |   -0.41 2019 |  -31.43 3018 |  Bellarmine
2622  Reneyia Pickering         =  -2.00      223  |   -0.57 2078 |   -1.44 2792 |  -11.20 2293 |  Lafayette
2623  Dalanna Carter            =  -2.00      289  |   -0.50 2008 |   -1.50 2823 |   -8.64 2123 |  Old Dominion
2624  Yasmeen Brightwell        =  -2.01      119  |   -1.00 2435 |   -1.01 2541 |  -24.07 2858 |  Presbyterian
2625  Natiah Nelson             =  -2.01      218  |   -1.50 2753 |   -0.51 2103 |   -8.32 2100 |  Toledo
2626  Janavia Gage              =  -2.01      118  |   -1.96 2953 |   -0.05 1628 |  -14.18 2452 |  Charlotte
2627  Charlese McClendon        =  -2.01      167  |   -1.30 2637 |   -0.71 2290 |  -19.64 2714 |  Alabama St.
2628  Jarius Powers             =  -2.01      211  |   -1.90 2937 |   -0.11 1684 |  -14.60 2480 |  Lindenwood
2629  Riley Stoker              =  -2.01       96  |   -0.47 1965 |   -1.54 2845 |  -14.23 2455 |  App State
2630  Lanae Riley               =  -2.02      269  |   -0.29 1792 |   -1.73 2921 |  -15.96 2541 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Paula Acin                =  -2.02      126  |   -2.04 2974 |   +0.01 1549 |  -12.73 2391 |  FIU
2632  Laura Di Stefano          =  -2.03      141  |   -2.03 2972 |   +0.01 1556 |   +3.68 1160 |  Tulsa
2633  Riley Rismiller           =  -2.03      181  |   -1.31 2640 |   -0.72 2296 |  -20.07 2732 |  Kent St.
2634  Julia Webster             =  -2.03      178  |   -1.25 2604 |   -0.78 2348 |  -20.30 2736 |  Stonehill
2635  Nyah Hardy                =  -2.03      145  |   -1.78 2888 |   -0.26 1841 |  -21.13 2765 |  Eastern Ill.
2636  Ashley Childers           =  -2.03      175  |   -0.97 2418 |   -1.06 2585 |  -11.08 2284 |  Cornell
2637  Elliott Jessup            =  -2.04      130  |   -1.38 2683 |   -0.66 2243 |  -20.37 2739 |  Alabama St.
2638  Alia Cordone              =  -2.04       99  |   -1.95 2949 |   -0.09 1664 |   -9.64 2200 |  New Hampshire
2639  Sidney Smith              =  -2.04      128  |   -0.26 1765 |   -1.78 2930 |  -16.14 2552 |  Elon
2640  Jaela Smith               =  -2.04      133  |   -0.97 2421 |   -1.07 2588 |  -29.54 2993 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Anna Campanelli           =  -2.04      153  |   -2.00 2965 |   -0.05 1620 |  -21.49 2775 |  Kent St.
2642  Jalei Pillow              =  -2.05      196  |   -0.18 1676 |   -1.86 2950 |  -12.88 2397 |  FGCU
2643  Amerie Flowers            =  -2.05      170  |   -0.90 2351 |   -1.15 2639 |   -8.72 2127 |  Indiana St.
2644  Ava Stoller               =  -2.05      348  |   -0.86 2324 |   -1.20 2667 |  -16.50 2571 |  Eastern Ill.
2645  Stephanie Utomi           =  -2.06      246  |   -1.30 2634 |   -0.76 2331 |   -8.31 2099 |  Detroit Mercy
2646  Nalah Smith               =  -2.06      189  |   -1.78 2891 |   -0.27 1864 |  -12.06 2350 |  Brown
2647  Kaitlyn Adams             =  -2.06      239  |   -1.37 2680 |   -0.68 2265 |  -34.89 3059 |  Texas Southern
2648  Gia Powell                =  -2.06      284  |   -1.33 2652 |   -0.73 2312 |   -7.72 2056 |  Brown
2649  Ava Sollenne              =  -2.06      103  |   -1.17 2542 |   -0.89 2438 |  -17.50 2610 |  Quinnipiac
2650  Claudia Crespo Sanchez    =  -2.07      161  |   -1.18 2552 |   -0.89 2435 |  -25.47 2911 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Hannah Wallace            =  -2.07      127  |   -1.43 2715 |   -0.63 2218 |  -16.68 2581 |  Sam Houston
2652  Lily Esparza              =  -2.07      101  |   -1.22 2580 |   -0.85 2404 |  -27.88 2962 |  Denver
2653  Wesleigh Fergsuon         =  -2.07      122  |   -0.72 2226 |   -1.35 2751 |  -25.95 2923 |  Mount St. Mary's
2654  Jasmine Perry             =  -2.07      187  |   -0.23 1734 |   -1.84 2942 |  -15.22 2515 |  Loyola Chicago
2655  Naima Diawara             =  -2.08      228  |   -0.59 2104 |   -1.49 2818 |   -8.90 2148 |  Detroit Mercy
2656  Terren Coffil             =  -2.08      283  |   -0.45 1954 |   -1.63 2886 |  -13.27 2422 |  South Alabama
2657  Aaliyah Broadus           =  -2.08      160  |   -1.18 2550 |   -0.90 2450 |  -11.20 2292 |  Wichita St.
2658  Saoirse Smart             =  -2.08       99  |   -1.41 2700 |   -0.67 2256 |  -25.36 2910 |  Presbyterian
2659  Gentry Baldwin            =  -2.09      320  |   -0.51 2016 |   -1.58 2858 |  -20.17 2735 |  Oral Roberts
2660  Kamryn McLaurin           =  -2.09      201  |   -1.72 2867 |   -0.37 1973 |  -19.24 2694 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Carla Subirats            =  -2.09      209  |   -1.86 2919 |   -0.23 1826 |   -6.97 2001 |  UMass Lowell
2662  Lauren Gerken             =  -2.09      275  |   -0.72 2220 |   -1.37 2768 |   -3.38 1731 |  Bowling Green
2663  Shun'teria Anumele        =  -2.09      117  |   -1.36 2672 |   -0.74 2317 |  -24.61 2877 |  Alabama A&M
2664  Sumer Lee                 =  -2.10      168  |   -0.90 2358 |   -1.19 2664 |  -22.86 2822 |  Cal Poly
2665  Mylee Stiefel             =  -2.10      124  |   -1.31 2638 |   -0.80 2369 |  -18.73 2667 |  Western Ill.
2666  Acacia Hayes              =  -2.10      218  |   -1.43 2713 |   -0.67 2253 |  -22.50 2809 |  Utah St.
2667  Maya Zilbershlag          =  -2.11      123  |   -1.10 2495 |   -1.01 2538 |   -7.04 2007 |  Purdue
2668  Kenedie Haruna            =  -2.11      196  |   -1.44 2717 |   -0.67 2252 |  -19.73 2718 |  Niagara
2669  Gemma Wichmann            =  -2.11      208  |   -1.62 2825 |   -0.49 2085 |  -14.72 2487 |  Loyola Chicago
2670  Nandinkhusel Nyamjav      =  -2.11      247  |   -0.10 1603 |   -2.00 2988 |  -17.98 2636 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Skyla Mastronardi         =  -2.12      127  |   -1.26 2612 |   -0.86 2411 |  -10.03 2223 |  William & Mary
2672  Karen Nimo                =  -2.12      267  |   -1.18 2548 |   -0.94 2478 |  -21.23 2769 |  Coppin St.
2673  Merit Innocent            =  -2.12      230  |   -0.10 1602 |   -2.02 2991 |  -28.14 2967 |  Morgan St.
2674  Ashantay Noble            =  -2.13      193  |   -2.19 3018 |   +0.06 1500 |  -17.48 2609 |  Queens (NC)
2675  Kristen Johnson           =  -2.13      183  |   -0.89 2343 |   -1.24 2694 |  -18.79 2673 |  Florida A&M
2676  Nevaeh Dickman            =  -2.13      377  |   -0.79 2273 |   -1.35 2749 |  -16.23 2559 |  Eastern Ill.
2677  Draya Wacker              =  -2.14      111  |   -0.27 1774 |   -1.86 2953 |  -11.58 2318 |  Weber St.
2678  Kaliya Perry              =  -2.14      266  |   -0.90 2353 |   -1.24 2691 |  -20.95 2758 |  UMES
2679  Aaliyah Grant             =  -2.14      241  |   -1.82 2908 |   -0.31 1915 |  -26.65 2939 |  N.C. Central
2680  Jayden Sonnenberg         =  -2.14       90  |   -1.03 2453 |   -1.10 2609 |  -24.78 2885 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Olivia Poulivaati         =  -2.14      251  |   -0.54 2045 |   -1.60 2872 |  -14.96 2502 |  Nevada
2682  Gianna Nichols            =  -2.15      254  |   -0.33 1832 |   -1.82 2939 |  -16.38 2565 |  Le Moyne
2683  Madisyn Moore-Nicholson   =  -2.15      158  |   -1.25 2605 |   -0.90 2439 |  -15.12 2508 |  American
2684  Arene Iyekekpolor         =  -2.15      110  |   -1.11 2508 |   -1.04 2564 |  -30.76 3010 |  Alcorn
2685  Jana Nogues               =  -2.15      277  |   -1.38 2684 |   -0.77 2345 |  -11.63 2321 |  Valparaiso
2686  Riley Talbert             =  -2.15      214  |   -0.50 2001 |   -1.66 2895 |  -15.56 2529 |  Kennesaw St.
2687  Ava Thomas                =  -2.15      199  |   -0.53 2038 |   -1.62 2883 |  -13.48 2432 |  Quinnipiac
2688  Kyera Thornsbury          =  -2.15      201  |   -0.61 2114 |   -1.55 2847 |  -12.76 2392 |  Jacksonville St.
2689  London Harris             =  -2.16      146  |   -1.25 2602 |   -0.91 2453 |  -17.96 2633 |  North Dakota
2690  Kyra Webb                 =  -2.16      152  |   -1.87 2925 |   -0.28 1879 |  -12.40 2373 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Claire Gregwer            =  -2.16      323  |   -0.69 2190 |   -1.47 2814 |   -5.31 1876 |  Purdue Fort Wayne
2692  Kamora Morgan             =  -2.16      222  |   -1.13 2517 |   -1.03 2557 |  -17.76 2624 |  Morehead St.
2693  Cadence Dykstra           =  -2.16      277  |   -2.12 3000 |   -0.04 1605 |  -14.57 2479 |  Lindenwood
2694  Zala Srot                 =  -2.16      214  |   -0.82 2303 |   -1.34 2747 |   -9.64 2199 |  Fordham
2695  Jayla Koser               =  -2.16      213  |   -1.11 2509 |   -1.05 2577 |  -25.76 2917 |  Mount St. Mary's
2696  Kellyn Hunter             =  -2.17       92  |   -1.32 2646 |   -0.85 2406 |  -35.50 3062 |  Bellarmine
2697  Delora Pricop             =  -2.17       97  |   -0.76 2252 |   -1.40 2782 |  -36.10 3069 |  Northwestern St.
2698  Alyssa Bowen              =  -2.17      143  |   -0.68 2176 |   -1.49 2819 |  -19.59 2712 |  Utah Tech
2699  Voldie Basana             =  -2.17      128  |   -1.99 2961 |   -0.18 1768 |  -15.51 2527 |  Providence
2700  Madison Watts             =  -2.17      195  |   -1.58 2806 |   -0.60 2187 |  -24.34 2870 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Jordyn Coleman            =  -2.18      113  |   -1.44 2721 |   -0.74 2319 |  -18.79 2674 |  Delaware
2702  Corniya Clay              =  -2.18      184  |   -1.21 2569 |   -0.97 2516 |  -11.23 2296 |  Canisius
2703  Nisaa Muhammad            =  -2.18      101  |   -1.57 2799 |   -0.61 2201 |  -14.62 2481 |  UT Arlington
2704  Mecca Alexander           =  -2.19      109  |   -0.92 2373 |   -1.27 2713 |  -28.09 2966 |  Cal Poly
2705  Meja Jägerskog            =  -2.19      101  |   +0.02 1505 |   -2.21 3028 |  -12.81 2396 |  Vermont
2706  Falon Bedke               =  -2.20       82  |   -2.53 3067 |   +0.33 1219 |   -9.10 2169 |  Chattanooga
2707  Laura Vera Ramirez        =  -2.20      321  |   -1.55 2780 |   -0.65 2237 |   -9.69 2204 |  New Haven
2708  Nyodie Guerard            =  -2.20      234  |   -2.20 3024 |   +0.00 1561 |  -24.92 2890 |  Mount St. Mary's
2709  Asiah Baxter              =  -2.20      160  |   -1.28 2623 |   -0.92 2465 |  -12.65 2388 |  Ohio
2710  Kendall Dykstra           =  -2.21      166  |   -1.04 2455 |   -1.17 2652 |  -19.10 2686 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Mireia Mustaros           =  -2.21      235  |   -1.01 2442 |   -1.20 2670 |  -19.86 2726 |  Evansville
2712  Teresa Kiewiet            =  -2.22      170  |   -1.67 2841 |   -0.55 2152 |  -15.19 2510 |  Lafayette
2713  Persais Williams          =  -2.22      182  |   -1.45 2726 |   -0.76 2340 |  -20.47 2742 |  Florida A&M
2714  Emma Dasovich             =  -2.22      192  |   -1.27 2620 |   -0.95 2484 |  -25.03 2896 |  Northern Ariz.
2715  Frode Flos van der Schans =  -2.22      109  |   -1.92 2940 |   -0.30 1900 |  -18.85 2678 |  FIU
2716  Mason Borcherding         =  -2.22      119  |   -1.26 2610 |   -0.96 2507 |  -11.38 2302 |  Boise St.
2717  Bella Edwards             =  -2.22       89  |   -0.77 2257 |   -1.46 2806 |  -22.75 2816 |  Kansas City
2718  Sophie Alexander          =  -2.23       91  |   -1.85 2917 |   -0.38 1987 |  -13.24 2419 |  Bowling Green
2719  Summer Henderson          =  -2.23       96  |   -1.71 2858 |   -0.53 2120 |  -20.86 2754 |  Winthrop
2720  Ane Valle                 =  -2.23      284  |   -1.81 2905 |   -0.42 2024 |  -12.09 2354 |  FDU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Claudia Marina Gonzalez   =  -2.23      218  |   -0.91 2362 |   -1.32 2738 |  -20.77 2749 |  Merrimack
2722  Mia Jordan                =  -2.24      167  |   -1.81 2901 |   -0.43 2037 |  -13.16 2416 |  Fla. Atlantic
2723  Mariah Hardy              =  -2.24      154  |   -1.56 2794 |   -0.68 2262 |  -10.84 2271 |  Bucknell
2724  Lina Fimbo                =  -2.25      222  |   -1.22 2578 |   -1.03 2555 |  -19.41 2702 |  UTRGV
2725  Chasity Wilson            =  -2.25      191  |   -1.40 2697 |   -0.85 2410 |  -25.16 2905 |  UMES
2726  Comari Mitchell           =  -2.26      132  |   -2.49 3063 |   +0.23 1311 |  -12.32 2368 |  Hofstra
2727  Mariah Reed-Jones         =  -2.26      139  |   -1.44 2718 |   -0.82 2384 |  -25.82 2921 |  Mississippi Val.
2728  Kayla Sullivan            =  -2.26       96  |   -0.72 2219 |   -1.54 2844 |  -23.73 2846 |  Kennesaw St.
2729  Sumayah McIntosh          =  -2.26      116  |   -2.05 2979 |   -0.21 1803 |  -23.99 2856 |  Alabama A&M
2730  McKayla Miller            =  -2.27      252  |   -1.24 2594 |   -1.03 2560 |  -17.68 2621 |  Lipscomb


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Kendal Robinson           =  -2.27      146  |   -1.20 2564 |   -1.07 2589 |  -12.13 2357 |  Wichita St.
2732  Dianna Blake              =  -2.27      169  |   -1.76 2884 |   -0.51 2106 |  -34.97 3060 |  N.C. Central
2733  Miracle Akpotayobo        =  -2.27       87  |   -1.73 2871 |   -0.54 2144 |  -31.19 3015 |  Alabama A&M
2734  Jawelle Daquin            =  -2.28      141  |   -1.70 2857 |   -0.57 2171 |  -30.09 3003 |  Central Mich.
2735  Genesis Harris            =  -2.28      159  |   -2.08 2988 |   -0.20 1785 |  -20.60 2746 |  Tennessee St.
2736  Alexa Washington          =  -2.28      213  |   -1.29 2630 |   -0.99 2524 |   -7.97 2077 |  North Florida
2737  Ryan Davis                =  -2.28      164  |   -0.94 2393 |   -1.34 2746 |  -19.36 2700 |  Queens (NC)
2738  Niveya Henley             =  -2.28      172  |   +0.06 1460 |   -2.34 3048 |  -19.56 2710 |  Saint Mary's (CA)
2739  Taniya Lawson             =  -2.29      168  |   -1.80 2895 |   -0.48 2083 |  -33.84 3043 |  Southern U.
2740  Kimora Fagan              =  -2.29       92  |   -0.41 1922 |   -1.87 2957 |  -22.24 2799 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Josefine Enander          =  -2.29      197  |   -0.84 2315 |   -1.45 2800 |  -13.27 2421 |  McNeese
2742  Jakyra Jackson            =  -2.29      208  |   -0.82 2305 |   -1.47 2813 |  -24.16 2862 |  Ark.-Pine Bluff
2743  Kyleigh Brown             =  -2.29      326  |   -0.38 1889 |   -1.91 2965 |  -17.16 2596 |  Portland St.
2744  Dezuray McGill            =  -2.30      157  |   -1.68 2846 |   -0.62 2208 |  -12.21 2363 |  North Florida
2745  Sophie Buzzard            =  -2.30      237  |   -1.20 2565 |   -1.10 2601 |   -5.23 1868 |  Seattle U
2746  Kyori Lloyd               =  -2.30      113  |   -1.51 2754 |   -0.79 2364 |  -23.23 2832 |  UC Riverside
2747  Avery Simmons             =  -2.30      105  |   -0.75 2245 |   -1.55 2850 |  -14.32 2461 |  Loyola Maryland
2748  Danyelle London           =  -2.31       89  |   -1.29 2627 |   -1.02 2548 |   -9.33 2182 |  UIC
2749  Rayne Durant              =  -2.31      233  |   -1.34 2659 |   -0.97 2512 |   -7.89 2072 |  Howard
2750  Celina Vilcinskas         =  -2.31      172  |   -2.48 3061 |   +0.17 1382 |  -26.12 2928 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Sille-Liis Mölder         =  -2.32      152  |   -1.57 2796 |   -0.76 2332 |  -17.90 2631 |  A&M-Corpus Christi
2752  Kailey Kalet              =  -2.32      172  |   -0.97 2422 |   -1.35 2752 |   -8.75 2133 |  Loyola Maryland
2753  Avril Smith               =  -2.32      241  |   -0.30 1806 |   -2.03 2994 |  -11.62 2320 |  Omaha
2754  Erica Hall                =  -2.32      225  |   -0.41 1914 |   -1.92 2968 |  -12.94 2401 |  Mercyhurst
2755  Jaida Cameron             =  -2.33      180  |   -1.06 2472 |   -1.27 2711 |  -22.65 2812 |  UMES
2756  Jayda Maves               =  -2.33      228  |   -1.84 2910 |   -0.50 2096 |  -16.27 2562 |  North Dakota
2757  Hailey Buckman            =  -2.34      325  |   -0.72 2218 |   -1.63 2884 |  -20.83 2752 |  Southeast Mo. St.
2758  Dalayja Hurt-Floyd        =  -2.34      147  |   -1.58 2809 |   -0.76 2336 |  -37.94 3076 |  Southern U.
2759  Ava Smith                 =  -2.34      204  |   -0.97 2419 |   -1.37 2766 |  -17.47 2608 |  Utah Tech
2760  Yazmin Edwards            =  -2.34      141  |   -2.43 3055 |   +0.08 1482 |  -10.47 2248 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Tanavia Turpin            =  -2.35      303  |   -1.99 2964 |   -0.36 1957 |  -11.79 2331 |  New Haven
2762  Simone Lewis              =  -2.35      118  |   -1.04 2461 |   -1.31 2732 |  -19.13 2688 |  Holy Cross
2763  Kate Donovan              =  -2.36      203  |   -1.43 2714 |   -0.92 2467 |   -4.65 1826 |  NJIT
2764  Ana Conde                 =  -2.36      133  |   -0.74 2237 |   -1.62 2881 |  -25.15 2903 |  Denver
2765  Dariasia Pitts            =  -2.36      192  |   -2.52 3065 |   +0.16 1392 |  -19.17 2690 |  UNC Asheville
2766  Haley Poser               =  -2.36      251  |   -1.24 2593 |   -1.12 2625 |  -12.09 2355 |  Lafayette
2767  Caroline Eaglin           =  -2.36      175  |   -1.70 2850 |   -0.67 2249 |  -25.58 2913 |  Northern Ky.
2768  Tyla Heard                =  -2.36      284  |   -1.52 2765 |   -0.84 2400 |  -15.45 2526 |  Akron
2769  Irene Asensio Mañosa      =  -2.37      116  |   -1.46 2730 |   -0.91 2460 |  -17.58 2618 |  Ohio
2770  Heidi Smith               =  -2.37      317  |   -1.55 2781 |   -0.83 2389 |  -15.39 2523 |  Morehead St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Yonta Vaughn              =  -2.38      280  |   -0.52 2021 |   -1.86 2952 |  -29.07 2981 |  Morgan St.
2772  Chloe Donnell             =  -2.38      174  |   -0.92 2377 |   -1.46 2807 |  -30.10 3004 |  Northwestern St.
2773  Sana'a Garrett            =  -2.38      183  |   -1.36 2673 |   -1.02 2544 |  -19.92 2728 |  Norfolk St.
2774  Jayleen Jones             =  -2.38      201  |   -0.29 1795 |   -2.09 3007 |  -22.71 2813 |  Coppin St.
2775  Liz Udeze                 =  -2.38      138  |   -0.12 1623 |   -2.26 3032 |  -17.35 2603 |  Hawaii
2776  TRINITY.BUTLER            =  -2.39      163  |   -1.34 2656 |   -1.04 2567 |  -11.64 2324 |  South Carolina St.
2777  Haylie Adamski            =  -2.39      272  |   -1.80 2897 |   -0.58 2180 |  -11.97 2344 |  Lafayette
2778  Jaida Helm                =  -2.39      193  |   -1.24 2592 |   -1.15 2643 |  -24.64 2881 |  Delaware St.
2779  Mercy Lasu                =  -2.39       92  |   -1.85 2918 |   -0.54 2138 |  -42.20 3101 |  Morgan St.
2780  Eryn McKinzie             =  -2.40      204  |   -1.10 2496 |   -1.30 2728 |  -29.20 2984 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Elle Snyder               =  -2.40      253  |   -2.29 3044 |   -0.10 1676 |  -12.20 2362 |  Quinnipiac
2782  Simran Williams           =  -2.41      106  |   -1.78 2889 |   -0.63 2217 |  -38.40 3078 |  Morgan St.
2783  Sydney Pettis             =  -2.41      106  |   -1.62 2824 |   -0.80 2366 |  -43.19 3104 |  Texas Southern
2784  Oliwia Pelka              =  -2.42      237  |   -0.64 2136 |   -1.78 2931 |  -18.74 2668 |  Eastern Mich.
2785  Deniya Thornton           =  -2.42      175  |   -1.89 2930 |   -0.53 2130 |  -34.79 3057 |  Southern U.
2786  Aretha Linger             =  -2.43      226  |   -0.95 2401 |   -1.48 2817 |  -20.06 2731 |  Presbyterian
2787  Kiara Williams            =  -2.43      191  |   -1.61 2822 |   -0.82 2382 |  -15.44 2525 |  La Salle
2788  Peyton Wohlford           =  -2.43      120  |   -1.62 2826 |   -0.81 2375 |  -20.97 2759 |  Wyoming
2789  Iriona Gravley            =  -2.43      157  |   -0.96 2407 |   -1.48 2816 |  -24.70 2882 |  FDU
2790  Lily Deng Lual            =  -2.45      104  |   -1.94 2947 |   -0.50 2099 |  -36.60 3071 |  Niagara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Kaylee Ward               =  -2.45      156  |   -0.61 2115 |   -1.85 2944 |  -26.50 2933 |  Oral Roberts
2792  Savannah Davis            =  -2.45      305  |   +0.19 1333 |   -2.64 3083 |  -10.49 2250 |  Tennessee Tech
2793  Carlota Rey Martinez      =  -2.46      103  |   -1.93 2945 |   -0.53 2125 |  -14.44 2473 |  Bradley
2794  Sydney Piekny             =  -2.46      199  |   -0.91 2363 |   -1.55 2851 |  -18.65 2662 |  North Dakota
2795  Olivia Borsutzki          =  -2.47      240  |   -2.12 2997 |   -0.35 1952 |  -22.07 2789 |  Merrimack
2796  Giselle Dogan             =  -2.47      132  |   -1.00 2437 |   -1.47 2812 |  -19.35 2699 |  SIUE
2797  Tre'Miyah Berry           =  -2.47      139  |   -1.75 2880 |   -0.72 2300 |  -21.17 2767 |  UNC Asheville
2798  Layke Fields              =  -2.48      116  |   -2.60 3076 |   +0.13 1431 |  -16.04 2545 |  Mercyhurst
2799  Tahjae Hawes              =  -2.48      141  |   -0.90 2356 |   -1.58 2860 |  -13.25 2420 |  Bethune-Cookman
2800  Gracie Kelsey             =  -2.48      204  |   -0.08 1582 |   -2.40 3058 |  -12.96 2403 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Taylor Swanson            =  -2.48      173  |   -1.81 2898 |   -0.68 2258 |  -19.70 2716 |  UC Riverside
2802  Kaelyn Flowers            =  -2.48      218  |   -0.56 2062 |   -1.93 2971 |  -14.88 2496 |  Kennesaw St.
2803  Madison Butcher           =  -2.49      116  |   -1.52 2764 |   -0.97 2514 |  -29.82 2997 |  Cal Poly
2804  Isys Dunphy               =  -2.50      114  |   -1.44 2722 |   -1.05 2580 |  -22.96 2825 |  Central Conn. St.
2805  Kailee Bransford          =  -2.50      169  |   -1.60 2816 |   -0.90 2449 |  -19.33 2697 |  Akron
2806  Addison Melton            =  -2.51      251  |   +0.36 1197 |   -2.87 3100 |  -17.35 2602 |  Tennessee St.
2807  Alexis Swillis            =  -2.52      262  |   -1.37 2678 |   -1.15 2640 |  -15.54 2528 |  Nevada
2808  Olivia Smith              =  -2.52      295  |   -0.55 2053 |   -1.97 2979 |  -18.21 2647 |  UT Martin
2809  Adlee Blacklock           =  -2.52      289  |   -0.79 2274 |   -1.74 2922 |  -14.47 2477 |  San Jose St.
2810  Ana Milanovic             =  -2.53      103  |   -1.72 2865 |   -0.81 2373 |  -13.79 2438 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Jailyn Williams           =  -2.53      230  |   -1.74 2876 |   -0.79 2360 |   -5.82 1918 |  Ga. Southern
2812  Allia von Schlegell       =  -2.53      290  |   -0.95 2400 |   -1.58 2861 |  -11.84 2337 |  Valparaiso
2813  Raegan Starks             =  -2.53      205  |   -0.54 2049 |   -1.99 2981 |  -18.00 2637 |  Tennessee St.
2814  Anja Bukvic               =  -2.53      135  |   -1.02 2448 |   -1.51 2829 |  -11.19 2291 |  Northeastern
2815  Simone Pugh-Greaves       =  -2.54      100  |   -2.31 3048 |   -0.23 1821 |  -24.63 2879 |  New Haven
2816  Tyra Taylor               =  -2.54      222  |   -1.39 2694 |   -1.15 2637 |  -23.35 2835 |  Ark.-Pine Bluff
2817  Teagan Colvin             =  -2.55      319  |   -1.32 2645 |   -1.23 2690 |  -18.09 2643 |  Portland St.
2818  Tove Caesar               =  -2.55      229  |   -0.95 2399 |   -1.61 2875 |  -23.95 2855 |  Houston Christian
2819  Natalia Williams          =  -2.56      158  |   -0.29 1797 |   -2.27 3033 |  -12.14 2360 |  Indiana St.
2820  Myla Benton               =  -2.56      125  |   -0.96 2411 |   -1.60 2871 |  -10.53 2253 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Armanda Sindalawa         =  -2.56      204  |   -1.51 2755 |   -1.06 2582 |   -7.57 2049 |  UTEP
2822  Hana Abdel Aal            =  -2.57      149  |   -1.20 2561 |   -1.37 2764 |  -33.85 3044 |  Bellarmine
2823  Teniesha Clarke           =  -2.59      182  |   -1.04 2460 |   -1.55 2849 |  -19.03 2685 |  Akron
2824  Selenay Tanik             =  -2.60      299  |   -0.57 2080 |   -2.02 2992 |  -21.10 2764 |  Charleston So.
2825  Iva Medugorac             =  -2.60      302  |   -1.64 2831 |   -0.97 2508 |  -21.28 2772 |  Charleston So.
2826  Ella Meabon               =  -2.60      253  |   -1.81 2899 |   -0.80 2367 |  -11.42 2305 |  Colgate
2827  Peyton Olufson            =  -2.61      116  |   -0.68 2186 |   -1.93 2970 |  -10.35 2239 |  Saint Louis
2828  Remy Hearn                =  -2.61      194  |   -1.47 2742 |   -1.14 2633 |  -27.47 2951 |  Houston Christian
2829  CC Quigley                =  -2.62       99  |   -2.17 3015 |   -0.45 2053 |  -26.02 2926 |  Lipscomb
2830  Lakresha Edwards          =  -2.63      330  |   -1.71 2861 |   -0.92 2466 |   -5.26 1872 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Ella Wedin                =  -2.63      163  |   -1.04 2459 |   -1.59 2867 |  -21.97 2786 |  Saint Mary's (CA)
2832  Kendal Moxey              =  -2.64      215  |   -0.78 2270 |   -1.86 2949 |  -19.42 2704 |  Le Moyne
2833  Chloe Gannon              =  -2.65      163  |   -0.98 2424 |   -1.67 2902 |  -23.72 2844 |  Southern Ind.
2834  Praise Matthews           =  -2.65      120  |   -2.28 3039 |   -0.38 1986 |  -25.53 2912 |  Le Moyne
2835  Johari Hall               =  -2.66      127  |   -0.97 2420 |   -1.68 2906 |  -20.62 2747 |  Lafayette
2836  Amira Ofunniyin           =  -2.66      154  |   -2.16 3010 |   -0.51 2102 |  -21.34 2773 |  Gardner-Webb
2837  Aliyah Collins            =  -2.67      270  |   -0.80 2282 |   -1.87 2955 |  -25.79 2918 |  Southeastern La.
2838  Avery Blue                =  -2.67      105  |   -1.85 2916 |   -0.82 2381 |  -35.77 3067 |  Wagner
2839  Kayla Martin              =  -2.67      205  |   -2.15 3005 |   -0.52 2116 |  -20.36 2737 |  Gardner-Webb
2840  Mya Mayberry              =  -2.67      110  |   -1.24 2589 |   -1.44 2791 |  -19.43 2705 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Madison Bush-Lewis        =  -2.67      246  |   -2.58 3075 |   -0.10 1666 |  -11.48 2313 |  Winthrop
2842  Diamond Fields            =  -2.68      145  |   -1.49 2747 |   -1.19 2663 |  -10.78 2268 |  St. Bonaventure
2843  Aloni Oliver              =  -2.68      126  |   -0.58 2082 |   -2.10 3009 |  -25.13 2901 |  CSU Bakersfield
2844  Tyler Jones               =  -2.69      172  |   -1.30 2636 |   -1.39 2774 |  -25.34 2909 |  UT Martin
2845  Summer Davis              =  -2.69      259  |   -1.89 2931 |   -0.80 2368 |  -24.95 2891 |  Central Mich.
2846  Keanna Coburn             =  -2.70      137  |   -1.59 2812 |   -1.10 2610 |  -29.50 2992 |  Mississippi Val.
2847  Mireia Jurado             =  -2.70      208  |   -1.00 2439 |   -1.69 2911 |  -14.99 2505 |  Loyola Chicago
2848  Demya Porter              =  -2.70      152  |   -1.48 2745 |   -1.22 2685 |  -32.67 3036 |  Southern U.
2849  Konstantina Mantziori     =  -2.71      189  |   -1.41 2705 |   -1.30 2729 |  -18.49 2658 |  Lindenwood
2850  Victoria Baker            =  -2.72      306  |   -0.87 2336 |   -1.85 2946 |  -18.15 2645 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Samari Taylor             =  -2.73      278  |   -1.01 2443 |   -1.71 2914 |  -23.87 2853 |  Coppin St.
2852  Candela Garcia-Escribano  =  -2.73      265  |   -2.80 3086 |   +0.07 1491 |  -19.48 2707 |  Stetson
2853  Rylan Buschell            =  -2.73      197  |   -2.45 3057 |   -0.28 1880 |  -29.29 2987 |  Central Mich.
2854  Ebony Taylor-Smith        =  -2.74      192  |   -0.70 2202 |   -2.04 2997 |  -24.14 2861 |  Long Beach St.
2855  Safiyah Sugapong          =  -2.74       96  |   -1.85 2915 |   -0.90 2440 |  -28.81 2979 |  Denver
2856  Kyla Cantey               =  -2.74       81  |   -1.42 2706 |   -1.33 2740 |  -27.65 2958 |  UNC Greensboro
2857  Anna Hamilton             =  -2.75      221  |   -1.52 2763 |   -1.23 2689 |  -26.58 2935 |  Northern Ky.
2858  Hannah Fields             =  -2.76      241  |   -2.06 2980 |   -0.70 2282 |  -25.01 2895 |  Houston Christian
2859  Aaliyah Smith             =  -2.76      219  |   -0.69 2195 |   -2.06 3003 |  -24.33 2868 |  Northern Ariz.
2860  Evelyn Tounkara           =  -2.76      307  |   -1.25 2607 |   -1.51 2827 |  -16.25 2561 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Sophia Georgiades         =  -2.76      284  |   -1.64 2834 |   -1.12 2623 |  -10.57 2260 |  Boston U.
2862  Anna Rodgers              =  -2.76      207  |   -1.65 2837 |   -1.12 2620 |  -29.37 2989 |  Bellarmine
2863  Avary Brewer              =  -2.78       92  |   -1.81 2903 |   -0.97 2513 |  -31.00 3014 |  Samford
2864  Kristen Kelly             =  -2.78      284  |   -1.99 2962 |   -0.79 2363 |  -20.82 2751 |  Merrimack
2865  Maren McKenna             =  -2.78       97  |   -1.73 2869 |   -1.06 2583 |  -20.57 2745 |  Utah Valley
2866  Dallas Pierce             =  -2.79       98  |   -1.57 2797 |   -1.22 2686 |  -30.84 3012 |  Delaware St.
2867  Anaja Hall                =  -2.80      105  |   -1.98 2960 |   -0.82 2386 |  -47.88 3113 |  Southern U.
2868  Olivia Alvarez            =  -2.81      358  |   -1.64 2832 |   -1.17 2651 |  -11.56 2316 |  Maine
2869  Laura Martinez            =  -2.81      206  |   -0.42 1933 |   -2.38 3056 |  -22.17 2796 |  McNeese
2870  Chloe Sisco               =  -2.82      165  |   -1.87 2924 |   -0.95 2489 |  -27.59 2956 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Jada Bates                =  -2.82      212  |   -1.37 2675 |   -1.45 2805 |  -18.89 2680 |  N.C. A&T
2872  Kambili Nelson            =  -2.84      115  |   -1.57 2800 |   -1.27 2714 |  -29.92 2999 |  Mississippi Val.
2873  Eli Clark                 =  -2.84      259  |   -1.11 2504 |   -1.73 2919 |  -17.96 2634 |  Le Moyne
2874  Nseije Ortiz              =  -2.85      201  |   -1.66 2839 |   -1.19 2661 |  -18.89 2681 |  CSU Bakersfield
2875  Mikayla Taborn            =  -2.86      130  |   -1.88 2927 |   -0.98 2519 |  -22.87 2823 |  Campbell
2876  Katarina Veljovic         =  -2.86      216  |   -1.53 2773 |   -1.33 2742 |  -27.41 2950 |  Niagara
2877  Jasmine Felton            =  -2.87      334  |   -0.77 2259 |   -2.10 3008 |  -15.16 2509 |  Campbell
2878  Yasmyn Palmer             =  -2.87      221  |   -1.35 2664 |   -1.52 2834 |  -24.42 2872 |  Ark.-Pine Bluff
2879  Emerson Thompson          =  -2.87      215  |   -1.01 2441 |   -1.86 2951 |  -18.66 2663 |  Campbell
2880  Sydney Postell            =  -2.88       93  |   -1.23 2583 |   -1.65 2892 |  -34.12 3048 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  LeAire Nicks              =  -2.88      125  |   -2.15 3007 |   -0.73 2309 |  -25.69 2914 |  Norfolk St.
2882  Noemi Arvai               =  -2.90      256  |   -1.72 2868 |   -1.17 2655 |  -23.45 2836 |  Long Beach St.
2883  ADENA.WEBSTER             =  -2.90      335  |   -1.35 2670 |   -1.54 2843 |  -11.84 2336 |  South Carolina St.
2884  Morgan Boyd               =  -2.90      151  |   -0.39 1894 |   -2.52 3072 |  -24.81 2887 |  McNeese
2885  Ebere Egbirika            =  -2.90      165  |   -1.27 2615 |   -1.64 2889 |  -27.63 2957 |  Saint Peter's
2886  Dasia Hyams               =  -2.91      284  |   -1.14 2529 |   -1.76 2927 |  -23.50 2838 |  Houston Christian
2887  Maria Kealy               =  -2.91      170  |   -0.59 2094 |   -2.32 3046 |  -16.47 2568 |  Quinnipiac
2888  Princess Anderson         =  -2.91      291  |   -1.86 2921 |   -1.04 2571 |  -22.13 2791 |  Grambling
2889  Abby Price                =  -2.91      199  |   -2.02 2969 |   -0.89 2437 |  -18.63 2661 |  Maine
2890  Payton Miller             =  -2.92      235  |   -1.60 2819 |   -1.31 2733 |  -25.75 2916 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Kiyla Fowler              =  -2.93      172  |   -1.49 2749 |   -1.44 2798 |  -26.95 2942 |  Mount St. Mary's
2892  Janiya Murphy             =  -2.94      132  |   -1.92 2942 |   -1.01 2542 |  -33.80 3042 |  Prairie View
2893  Lauren Nelson             =  -2.95      125  |   -1.28 2621 |   -1.67 2899 |  -35.42 3061 |  Alcorn
2894  Kalise Hill               =  -2.95      255  |   -0.49 1995 |   -2.46 3062 |  -23.57 2839 |  UMES
2895  Paris Locke               =  -2.96      200  |   -1.57 2805 |   -1.38 2772 |  -20.15 2733 |  N.C. A&T
2896  Lea Nadolny               =  -2.96      227  |   -2.65 3079 |   -0.31 1906 |  -16.17 2555 |  ULM
2897  Briana Young              =  -2.96      157  |   -1.75 2878 |   -1.21 2677 |  -16.10 2550 |  Buffalo
2898  Kayten Donley             =  -2.96      347  |   -0.97 2416 |   -1.99 2983 |  -21.19 2768 |  Oral Roberts
2899  Tacko Sy                  =  -2.97      114  |   -1.69 2849 |   -1.29 2719 |  -39.90 3085 |  Bellarmine
2900  Favour Anyaele            =  -2.97      182  |   -2.53 3068 |   -0.45 2048 |  -23.11 2828 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Elena Bertrand            =  -2.98      153  |   -2.13 3003 |   -0.84 2399 |  -21.23 2771 |  Lipscomb
2902  JADORE.HAYES.HAYES        =  -2.98      185  |   -1.10 2498 |   -1.88 2959 |  -15.38 2522 |  South Carolina St.
2903  Stella Allison            =  -2.98      222  |   -2.16 3013 |   -0.82 2379 |  -28.51 2971 |  Northwestern St.
2904  Laia Monclova             =  -2.98      321  |   -1.39 2692 |   -1.59 2865 |  -18.25 2650 |  Denver
2905  Solene Jackson            =  -2.98      119  |   -2.34 3050 |   -0.64 2228 |  -22.19 2797 |  Jacksonville St.
2906  Camryn Golston            =  -2.99      231  |   +0.06 1462 |   -3.04 3107 |  -16.64 2580 |  South Alabama
2907  Annika Corcoran           =  -2.99      151  |   -1.95 2951 |   -1.04 2565 |  -12.15 2361 |  Cleveland St.
2908  Grace Okih                =  -3.00      122  |   -0.99 2430 |   -2.01 2989 |  -29.10 2982 |  Wright St.
2909  Nikki Stanic              =  -3.00      162  |   -1.49 2746 |   -1.51 2831 |  -25.14 2902 |  Houston Christian
2910  Karrell Greene            =  -3.02       82  |   -1.40 2696 |   -1.62 2882 |  -35.70 3065 |  Alabama St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Somah Kamara              =  -3.03      307  |   -0.75 2244 |   -2.27 3037 |  -19.21 2691 |  Tennessee St.
2912  Ella Pelletier            =  -3.04      268  |   -0.86 2323 |   -2.19 3023 |  -21.03 2762 |  Stonehill
2913  Phoena Dadson             =  -3.05      111  |   -1.80 2896 |   -1.25 2697 |  -35.69 3064 |  Stonehill
2914  Erin Maguire              =  -3.05      149  |   -1.51 2758 |   -1.54 2841 |  -25.82 2919 |  UTRGV
2915  Sydney Huskey             =  -3.05       83  |   -1.39 2689 |   -1.66 2898 |  -41.33 3094 |  LIU
2916  Sara Basaran              =  -3.05      246  |   -1.16 2536 |   -1.89 2962 |  -27.33 2949 |  Northern Ky.
2917  Corynne Hauser            =  -3.06      156  |   -0.86 2330 |   -2.20 3025 |  -18.66 2664 |  Kent St.
2918  Daniella Matus            =  -3.07      130  |   -1.12 2513 |   -1.94 2974 |  -20.51 2743 |  Delaware
2919  Tocarra Johnson           =  -3.08      105  |   -2.02 2968 |   -1.06 2584 |  -22.25 2800 |  Winthrop
2920  Talia Zurinskas           =  -3.08       93  |   -1.38 2686 |   -1.70 2913 |  -26.59 2937 |  Lafayette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Aaliyah Youngblood        =  -3.08      310  |   -0.59 2101 |   -2.49 3067 |   -4.48 1811 |  Indiana St.
2922  Kati Ollilainen           =  -3.09      275  |   -2.26 3033 |   -0.83 2395 |  -16.38 2564 |  Wyoming
2923  Valentina Vrcan           =  -3.09      245  |   -1.25 2603 |   -1.84 2943 |  -14.68 2483 |  Central Conn. St.
2924  Nahia Esnaola             =  -3.10      132  |   -1.56 2795 |   -1.53 2836 |  -34.17 3049 |  Wagner
2925  Leah Bullard              =  -3.10      127  |   -2.10 2993 |   -0.99 2527 |  -30.85 3013 |  Northern Ariz.
2926  Nicole Willardson         =  -3.11      179  |   -1.56 2791 |   -1.55 2846 |   -9.25 2178 |  Weber St.
2927  Lenora Nkangwen           =  -3.11      138  |   -1.56 2790 |   -1.55 2848 |  -34.72 3056 |  Mount St. Mary's
2928  Kenadi Banks              =  -3.11      137  |   -1.19 2555 |   -1.92 2969 |  -42.02 3100 |  N.C. Central
2929  Lauren Walker             =  -3.12      119  |   -1.70 2851 |   -1.42 2788 |  -28.64 2975 |  UNI
2930  Megan Sias                =  -3.12      185  |   -0.62 2119 |   -2.50 3068 |  -27.26 2946 |  Stonehill


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Janessa Williams          =  -3.12      321  |   -1.67 2843 |   -1.45 2802 |  -14.95 2501 |  LIU
2932  Jade Campbell             =  -3.13      130  |   -1.67 2844 |   -1.45 2803 |  -36.64 3072 |  Niagara
2933  Avery Kelley              =  -3.13      286  |   -1.17 2543 |   -1.96 2977 |  -20.99 2760 |  Evansville
2934  Dejah Morris              =  -3.13      165  |   -1.62 2829 |   -1.51 2826 |  -41.81 3098 |  Texas Southern
2935  Amber Howard              =  -3.14      187  |   -1.46 2735 |   -1.67 2904 |  -25.15 2904 |  Coppin St.
2936  Alecia Doyle              =  -3.14      216  |   -1.90 2934 |   -1.25 2696 |  -11.87 2339 |  NIU
2937  Jailynn Clayton           =  -3.14      265  |   -2.28 3038 |   -0.87 2419 |  -23.20 2831 |  UMES
2938  Asha Walker               =  -3.15      101  |   -2.12 2998 |   -1.03 2556 |  -30.83 3011 |  A&M-Corpus Christi
2939  Hedda Hakanson            =  -3.15      121  |   -2.13 3001 |   -1.02 2546 |  -14.65 2482 |  UMass Lowell
2940  Jade Hamilton-Gill        =  -3.15      143  |   -1.46 2732 |   -1.69 2909 |  -34.83 3058 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Ruzgar Christina Boyle    =  -3.16      113  |   -1.91 2938 |   -1.25 2701 |  -20.91 2757 |  Manhattan
2942  Reese Roggenburk          =  -3.16      202  |   -2.01 2966 |   -1.15 2642 |  -24.72 2884 |  Stonehill
2943  Aliza Murray              =  -3.17      152  |   -2.57 3073 |   -0.60 2191 |  -29.92 2998 |  UMES
2944  Jamie Kent                =  -3.17      284  |   -1.04 2457 |   -2.13 3015 |  -21.54 2779 |  Merrimack
2945  Amaya Shaw                =  -3.17      192  |   -1.95 2950 |   -1.22 2683 |  -22.57 2811 |  UNC Asheville
2946  Maddy Tauro               =  -3.17       85  |   -2.08 2989 |   -1.09 2599 |  -45.52 3109 |  Cal Poly
2947  Taylor Donaldson          =  -3.19      212  |   -1.43 2710 |   -1.76 2926 |  -19.78 2720 |  Wyoming
2948  Raven LeXander            =  -3.19      149  |   -2.48 3060 |   -0.71 2291 |  -24.53 2874 |  Stetson
2949  Cristen Carter            =  -3.19      191  |   -2.55 3070 |   -0.63 2219 |  -24.96 2893 |  Penn St.
2950  CHASE.THOMAS              =  -3.20      347  |   -2.11 2995 |   -1.09 2595 |  -10.59 2261 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Amy Pateman               =  -3.20       98  |   -1.59 2815 |   -1.61 2877 |  -30.47 3009 |  UC Riverside
2952  Olivia Hilliard           =  -3.20      154  |   -1.17 2540 |   -2.04 2995 |  -16.63 2579 |  East Carolina
2953  Jamaria Freeman           =  -3.20      262  |   -2.29 3041 |   -0.92 2464 |  -18.68 2666 |  UNC Asheville
2954  Grace Lanier              =  -3.21      296  |   -0.95 2397 |   -2.26 3031 |  -22.15 2795 |  Georgia St.
2955  Sophia Zufelt             =  -3.21      201  |   -1.31 2642 |   -1.89 2961 |  -20.54 2744 |  Utah Tech
2956  Kaylynn Janes             =  -3.23      146  |   -2.61 3077 |   -0.63 2213 |  -27.07 2943 |  UNI
2957  Marley Jeffers            =  -3.24      216  |   -2.86 3089 |   -0.38 1991 |  -28.69 2976 |  UMES
2958  Michaela Bogans           =  -3.24      264  |   -2.93 3092 |   -0.31 1912 |  -37.49 3074 |  Texas Southern
2959  Asia Wilson               =  -3.25      284  |   -1.59 2813 |   -1.65 2894 |  -12.36 2370 |  Buffalo
2960  Lena Most                 =  -3.25       87  |   -0.77 2262 |   -2.48 3065 |  -38.44 3079 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Gabrielle Edo             =  -3.26      191  |   -1.79 2893 |   -1.47 2811 |  -34.19 3050 |  LSU New Orleans
2962  Sophia Priestley          =  -3.26      155  |   -2.08 2987 |   -1.18 2658 |  -31.87 3026 |  Wagner
2963  Laila Hankerson           =  -3.27      191  |   -1.89 2933 |   -1.38 2771 |  -16.91 2589 |  Colgate
2964  Tajenae Gooden            =  -3.30      238  |   -0.38 1886 |   -2.92 3102 |  -34.54 3051 |  LSU New Orleans
2965  Lucia Chico Fernandez     =  -3.31      102  |   -1.39 2693 |   -1.91 2967 |  -39.34 3084 |  Long Beach St.
2966  Mariam Alowonle           =  -3.31      123  |   -2.16 3014 |   -1.15 2636 |  -38.15 3077 |  Grambling
2967  Mihjae Hayes              =  -3.32      316  |   -1.51 2759 |   -1.81 2938 |  -29.24 2985 |  Morgan St.
2968  Telynn Lee-Rose           =  -3.33      259  |   -1.88 2929 |   -1.44 2799 |  -26.10 2927 |  Mississippi Val.
2969  Katie Leonard             =  -3.33      223  |   -1.58 2807 |   -1.75 2925 |  -14.20 2453 |  Cornell
2970  Janae Tyler               =  -3.33      105  |   -1.96 2955 |   -1.37 2765 |  -35.94 3068 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Annarose Tyre             =  -3.35      290  |   -0.54 2041 |   -2.81 3092 |  -17.54 2614 |  West Florida
2972  Krystal Haddock           =  -3.35      227  |   -2.13 3002 |   -1.21 2679 |  -22.35 2803 |  Presbyterian
2973  Lihi Azouri               =  -3.35      183  |   -1.14 2527 |   -2.20 3027 |  -21.54 2778 |  Saint Mary's (CA)
2974  Faye Williams             =  -3.35      208  |   -2.06 2981 |   -1.29 2724 |  -28.59 2973 |  Southeast Mo. St.
2975  Marianah Achol            =  -3.35      226  |   -2.20 3023 |   -1.15 2638 |  -40.13 3086 |  Texas Southern
2976  Marina Artero             =  -3.36      302  |   -1.97 2959 |   -1.39 2776 |  -20.83 2753 |  Evansville
2977  Jah'Nae Stevens           =  -3.36      107  |   -1.07 2478 |   -2.30 3042 |  -28.01 2964 |  Central Conn. St.
2978  Cadence Johnson           =  -3.37      147  |   -1.78 2890 |   -1.58 2862 |  -19.85 2724 |  UAlbany
2979  Shaniyah McCarthy         =  -3.37      152  |   -0.86 2325 |   -2.51 3070 |  -27.69 2959 |  Florida A&M
2980  Jadaya Branch             =  -3.37      248  |   -0.77 2256 |   -2.61 3079 |  -29.70 2995 |  LSU New Orleans


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Karmen McDuffie           =  -3.38       92  |   -1.54 2778 |   -1.84 2941 |  -41.55 3095 |  Mount St. Mary's
2982  Julieta Ceja              =  -3.38      318  |   -2.95 3093 |   -0.43 2036 |  -14.75 2489 |  South Alabama
2983  Mahogany Cottingham       =  -3.39      178  |   -3.81 3114 |   +0.42 1127 |  -27.83 2961 |  Delaware St.
2984  Avari Berry               =  -3.40      356  |   -1.10 2494 |   -2.30 3043 |  -16.17 2554 |  McNeese
2985  Neta Mayshar              =  -3.40      111  |   -1.66 2840 |   -1.74 2923 |  -18.76 2670 |  Vermont
2986  Shania Nichols            =  -3.41      182  |   -1.54 2775 |   -1.87 2954 |  -18.68 2665 |  Kennesaw St.
2987  Breana Delaney            =  -3.43      215  |   -1.71 2860 |   -1.73 2917 |  -24.80 2886 |  Stonehill
2988  Kate Allard               =  -3.43      316  |   -0.71 2211 |   -2.73 3091 |  -11.13 2287 |  Boston U.
2989  Triniti Ralston           =  -3.44      184  |   -2.26 3035 |   -1.18 2659 |  -34.61 3053 |  Bellarmine
2990  Taziya Harris             =  -3.47      140  |   -1.17 2544 |   -2.30 3041 |  -28.61 2974 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Maya McCorkle             =  -3.52      265  |   -3.04 3097 |   -0.48 2079 |  -24.57 2876 |  Delaware St.
2992  Danaeja Romero- Ah Sam    =  -3.52      258  |   -1.84 2913 |   -1.68 2905 |  -26.89 2940 |  Georgia St.
2993  Makayla Legette           =  -3.53      249  |   -1.96 2956 |   -1.57 2856 |  -21.15 2766 |  Gardner-Webb
2994  Vanessa Wimberly          =  -3.55      223  |   -1.77 2885 |   -1.77 2929 |  -22.39 2805 |  Alabama A&M
2995  Sidney Skrobot            =  -3.56      124  |   -3.16 3102 |   -0.40 2004 |  -27.53 2953 |  Western Ill.
2996  Dessirae Ulmer            =  -3.56       97  |   -1.55 2786 |   -2.00 2986 |  -41.67 3096 |  Cal Poly
2997  Zoe Newland               =  -3.56      282  |   -1.71 2859 |   -1.85 2948 |  -24.17 2863 |  Southeast Mo. St.
2998  Asia Keels                =  -3.56      172  |   -2.28 3040 |   -1.28 2716 |  -23.93 2854 |  Norfolk St.
2999  Jordan Brooks             =  -3.57      158  |   -1.96 2957 |   -1.60 2873 |  -25.99 2925 |  Gardner-Webb
3000  Talia Harris              =  -3.57      211  |   -2.03 2971 |   -1.54 2842 |  -23.73 2847 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Lillian Merow             =  -3.58      103  |   -0.70 2201 |   -2.88 3101 |  -46.26 3112 |  Southeastern La.
3002  Kara Bartels              =  -3.58      189  |   -2.84 3087 |   -0.74 2318 |  -31.65 3022 |  Central Mich.
3003  Joy Osigwe                =  -3.58      126  |   -1.22 2575 |   -2.37 3055 |  -25.09 2899 |  Fordham
3004  Nicora Patrick            =  -3.59      135  |   -1.94 2946 |   -1.65 2893 |  -23.14 2830 |  Central Conn. St.
3005  Erin Henry                =  -3.61      232  |   -2.25 3032 |   -1.36 2756 |  -18.46 2657 |  ULM
3006  Aaliyah Baldwin           =  -3.61      253  |   -2.04 2975 |   -1.57 2855 |  -24.64 2880 |  Georgia St.
3007  Sophie Locatelli          =  -3.61      287  |   -3.06 3099 |   -0.56 2158 |  -19.68 2715 |  Stetson
3008  Clara Glad                =  -3.61      356  |   -1.95 2952 |   -1.66 2897 |  -19.59 2711 |  Eastern Ill.
3009  Natalie Huff              =  -3.62      244  |   -0.92 2376 |   -2.70 3089 |  -28.56 2972 |  Southeastern La.
3010  Kailyn Berry              =  -3.62      213  |   -1.57 2801 |   -2.06 3002 |  -27.15 2944 |  Long Beach St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Kennedy Coles             =  -3.62      188  |   -1.90 2935 |   -1.73 2918 |  -28.44 2968 |  Niagara
3012  Alana Shields             =  -3.63      120  |   -0.98 2426 |   -2.65 3084 |  -41.81 3097 |  Prairie View
3013  Taryn Thompson            =  -3.64      143  |   -2.34 3051 |   -1.29 2726 |  -27.49 2952 |  Gardner-Webb
3014  Delaney Cooper            =  -3.65      162  |   -2.05 2976 |   -1.60 2874 |  -30.25 3005 |  Coppin St.
3015  Gianna Ericksen           =  -3.66      203  |   -2.25 3030 |   -1.41 2784 |  -35.54 3063 |  LSU New Orleans
3016  Yar Manyiel               =  -3.66      134  |   -2.71 3081 |   -0.95 2491 |  -31.96 3028 |  Southeast Mo. St.
3017  Keelie Kronberger         =  -3.68      231  |   -1.41 2703 |   -2.27 3034 |  -24.95 2892 |  Oral Roberts
3018  Jordan Jackson            =  -3.71      275  |   -1.04 2456 |   -2.67 3086 |  -25.04 2897 |  Houston Christian
3019  Janna Dauer               =  -3.72       91  |   -2.09 2991 |   -1.63 2887 |  -44.49 3106 |  Wagner
3020  Gabby Sweeney             =  -3.73      174  |   -2.79 3085 |   -0.95 2487 |  -15.57 2530 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Rosie Akot                =  -3.75      138  |   -3.05 3098 |   -0.69 2274 |  -34.61 3054 |  Long Beach St.
3022  Blessing Teamer           =  -3.76      131  |   -2.29 3042 |   -1.46 2810 |  -29.37 2990 |  Little Rock
3023  Jada Landers              =  -3.76      187  |   -2.61 3078 |   -1.15 2644 |  -38.58 3081 |  Texas Southern
3024  Indiya Bowen              =  -3.76      281  |   -1.64 2833 |   -2.13 3012 |  -24.71 2883 |  Ark.-Pine Bluff
3025  Molly Masingale           =  -3.77      287  |   -2.16 3012 |   -1.61 2879 |  -14.10 2449 |  Wofford
3026  Izabella Asp              =  -3.78      150  |   -1.33 2648 |   -2.46 3061 |  -16.16 2553 |  UMass Lowell
3027  Jayden Scott              =  -3.78      314  |   -1.22 2574 |   -2.57 3077 |  -21.01 2761 |  Evansville
3028  Agatha Agba               =  -3.79      155  |   -1.84 2911 |   -1.95 2976 |  -34.69 3055 |  Wagner
3029  Mackenzie Joseph          =  -3.81      116  |   -2.55 3069 |   -1.26 2706 |  -42.96 3103 |  LSU New Orleans
3030  Maja Dilen                =  -3.83      172  |   -1.75 2881 |   -2.08 3004 |  -26.12 2929 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Laura Ring                =  -3.86      197  |   -1.32 2644 |   -2.54 3074 |  -16.06 2547 |  Manhattan
3032  Bailey Burns              =  -3.86      190  |   -2.57 3074 |   -1.29 2720 |  -43.80 3105 |  Texas Southern
3033  Bray'ana Miles            =  -3.86      367  |   -2.22 3025 |   -1.65 2891 |  -23.60 2841 |  Coppin St.
3034  Layla Mapp                =  -3.89       86  |   -1.88 2928 |   -2.00 2987 |  -46.01 3111 |  Wagner
3035  Mia Smith                 =  -3.89      136  |   -1.53 2772 |   -2.36 3053 |  -32.29 3033 |  Lipscomb
3036  Leigha Acoff              =  -3.89      158  |   -2.02 2967 |   -1.88 2958 |  -38.49 3080 |  Bellarmine
3037  Niah Rhodes               =  -3.90      243  |   -0.35 1853 |   -3.55 3117 |  -22.03 2788 |  Florida A&M
3038  Payton Futch              =  -3.91      188  |   -2.27 3036 |   -1.64 2890 |  -23.61 2842 |  Little Rock
3039  Jazlyn Johnson            =  -3.91       84  |   -1.71 2862 |   -2.20 3026 |  -50.04 3116 |  Alcorn
3040  Zaria Hurston             =  -3.92      193  |   -2.42 3054 |   -1.50 2822 |  -40.26 3087 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Noelle Hubert             =  -3.93      278  |   -2.19 3019 |   -1.73 2920 |  -28.71 2977 |  Northern Ky.
3042  Gaia Castelli             =  -3.94      245  |   -1.80 2894 |   -2.14 3016 |  -29.65 2994 |  Northern Ky.
3043  Sophia Ross               =  -3.95      107  |   -2.45 3058 |   -1.50 2821 |  -32.21 3030 |  UNC Asheville
3044  Nina Višnjevac            =  -3.96      181  |   -0.58 2090 |   -3.38 3115 |  -22.13 2790 |  American
3045  Kayla Lindsey             =  -3.97      214  |   -2.75 3083 |   -1.21 2680 |  -20.16 2734 |  ULM
3046  Chrishunti Walker         =  -3.99       89  |   -2.08 2990 |   -1.91 2966 |  -49.19 3114 |  Alcorn
3047  Madison Holden            =  -3.99      287  |   -1.18 2549 |   -2.82 3094 |  -22.15 2793 |  Grambling
3048  Nihoa Dunn                =  -4.01      268  |   -1.06 2467 |   -2.95 3105 |  -21.93 2785 |  Portland St.
3049  DeAvion Wilson            =  -4.02      304  |   -1.42 2708 |   -2.61 3078 |  -36.38 3070 |  Texas Southern
3050  Zainab Olalekan           =  -4.04      143  |   -1.56 2789 |   -2.48 3066 |  -19.41 2703 |  UTEP


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Ahmani Klabunde           =  -4.04      199  |   -1.35 2660 |   -2.70 3088 |  -21.74 2783 |  Queens (NC)
3052  Natalie Barnes            =  -4.05      197  |   -1.93 2943 |   -2.13 3013 |  -24.10 2859 |  Samford
3053  Lamaria Estridge          =  -4.06      213  |   -1.22 2576 |   -2.85 3098 |  -26.12 2930 |  Saint Peter's
3054  Rylee Sagester            =  -4.07      251  |   -0.90 2348 |   -3.18 3113 |  -22.14 2792 |  Wright St.
3055  Sarah Hurley              =  -4.08      188  |   -1.12 2512 |   -2.95 3104 |  -15.28 2517 |  Cleveland St.
3056  Janai Jordan              =  -4.09      217  |   -2.24 3028 |   -1.85 2947 |  -22.47 2807 |  West Florida
3057  Jailenn Green             =  -4.10      209  |   -1.63 2830 |   -2.46 3063 |  -31.84 3025 |  Central Mich.
3058  Aunyai' Deere             =  -4.12      248  |   -2.03 2973 |   -2.09 3006 |  -27.32 2948 |  Chicago St.
3059  Chloe Crawford            =  -4.12      164  |   -1.96 2954 |   -2.16 3020 |  -41.24 3092 |  N.C. Central
3060  LaNicia Parker            =  -4.12      266  |   -2.09 2992 |   -2.04 2996 |  -21.55 2780 |  UNC Asheville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Amanda Baumgarte          =  -4.17      269  |   -2.30 3045 |   -1.87 2956 |  -13.90 2442 |  Manhattan
3062  Jacque Giron              =  -4.17      118  |   -2.56 3072 |   -1.61 2878 |  -45.34 3108 |  Prairie View
3063  Zara Sestan               =  -4.19      342  |   -3.41 3110 |   -0.78 2354 |  -25.31 2908 |  Charleston So.
3064  Genesis Schneeberg        =  -4.20      215  |   -2.03 2970 |   -2.17 3022 |  -23.12 2829 |  Campbell
3065  Alisha Nunley             =  -4.29      186  |   -3.25 3106 |   -1.04 2568 |  -41.28 3093 |  Southern U.
3066  Ja'la Douglas             =  -4.29      231  |   -1.81 2906 |   -2.48 3064 |  -30.31 3006 |  Mississippi Val.
3067  Dzenifera Rieksta         =  -4.30      216  |   -2.18 3017 |   -2.12 3010 |  -33.28 3039 |  Northern Ky.
3068  Skye Pepp                 =  -4.31      289  |   -2.93 3091 |   -1.38 2769 |  -25.82 2920 |  Delaware St.
3069  Sierra Chambers           =  -4.31      279  |   -2.27 3037 |   -2.04 2998 |  -17.80 2627 |  Nevada
3070  Joi Williams              =  -4.38      256  |   -3.29 3108 |   -1.09 2597 |  -25.27 2907 |  Merrimack


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Keona McGee               =  -4.44      280  |   -1.60 2818 |   -2.83 3095 |  -28.49 2970 |  Chicago St.
3072  Alana Powell              =  -4.44      255  |   -2.24 3029 |   -2.20 3024 |  -29.45 2991 |  Mount St. Mary's
3073  Alivia Landy              =  -4.44      189  |   -3.99 3117 |   -0.46 2058 |  -33.27 3038 |  Wagner
3074  Kaylie Carr               =  -4.46      154  |   -2.47 3059 |   -1.99 2982 |  -39.00 3082 |  Prairie View
3075  Sydnei Marshall           =  -4.49      271  |   -1.81 2900 |   -2.68 3087 |  -30.03 3002 |  Mississippi Val.
3076  Mazzy O'Brien             =  -4.50      189  |   -3.10 3101 |   -1.40 2778 |  -31.40 3017 |  Chicago St.
3077  Dacarra Ward              =  -4.53      250  |   -1.97 2958 |   -2.56 3075 |  -27.54 2954 |  Southeast Mo. St.
3078  Destinie Gordon           =  -4.53      276  |   -1.57 2798 |   -2.96 3106 |  -32.25 3031 |  LSU New Orleans
3079  Abigail Shoff             =  -4.53      280  |   -2.37 3052 |   -2.16 3019 |  -21.23 2770 |  Saint Mary's (CA)
3080  Kaiden Kreinhagen         =  -4.53      325  |   -2.08 2985 |   -2.45 3060 |  -21.98 2787 |  Evansville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Micah Cooper              =  -4.54      239  |   -1.25 2606 |   -3.29 3114 |  -32.77 3037 |  Southeastern La.
3082  Jayla Cornelius           =  -4.55      258  |   -2.19 3020 |   -2.36 3051 |  -41.96 3099 |  Texas Southern
3083  Violeta Rojas             =  -4.56      227  |   -2.89 3090 |   -1.67 2903 |  -31.52 3020 |  Niagara
3084  Coumba Keita              =  -4.58      153  |   -3.18 3104 |   -1.40 2779 |  -42.46 3102 |  Bellarmine
3085  Taylor Crawford           =  -4.59      110  |   -1.73 2872 |   -2.86 3099 |  -41.15 3091 |  Mississippi Val.
3086  Shiriah Harris            =  -4.62      157  |   -2.73 3082 |   -1.89 2960 |  -29.98 3001 |  Gardner-Webb
3087  Eva Andrews               =  -4.64      222  |   -2.31 3047 |   -2.34 3047 |  -31.54 3021 |  Mount St. Mary's
3088  Jillian Dingler           =  -4.65      342  |   -3.22 3105 |   -1.43 2790 |  -16.96 2591 |  Central Conn. St.
3089  Iva Cholakoska            =  -4.66      226  |   -2.30 3046 |   -2.36 3054 |  -32.27 3032 |  Charleston So.
3090  Ixana Winters             =  -4.67      320  |   -2.31 3049 |   -2.35 3050 |  -27.29 2947 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Valentina Saric           =  -4.71      233  |   -3.49 3112 |   -1.23 2688 |  -31.48 3019 |  Mount St. Mary's
3092  Kayce Hyman               =  -4.72      204  |   -2.78 3084 |   -1.94 2973 |  -37.54 3075 |  Bellarmine
3093  Jahzara Leamon            =  -4.73      109  |   -2.22 3026 |   -2.51 3071 |  -50.45 3117 |  Morgan St.
3094  Becca Milon               =  -4.75      201  |   -2.11 2996 |   -2.64 3082 |  -33.91 3045 |  Northwestern St.
3095  Alyssa Febres             =  -4.77      218  |   -2.15 3006 |   -2.63 3080 |  -26.94 2941 |  Presbyterian
3096  Jada Morgan               =  -4.78      116  |   -2.66 3080 |   -2.12 3011 |  -45.97 3110 |  Alcorn
3097  Courtney Swider           =  -4.78      176  |   -2.26 3034 |   -2.52 3073 |  -25.75 2915 |  Wofford
3098  Lauren Cummings           =  -4.78      215  |   -2.15 3009 |   -2.63 3081 |  -33.98 3046 |  Charleston So.
3099  Skylah Kemp               =  -4.89      223  |   -1.81 2902 |   -3.08 3108 |  -32.05 3029 |  Delaware St.
3100  Shrouq Amer               =  -4.89      332  |   -2.52 3066 |   -2.36 3052 |  -34.10 3047 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Sami Mancini              =  -5.04      215  |   -2.22 3027 |   -2.82 3093 |  -32.30 3034 |  Utah St.
3102  Jalyn Moore               =  -5.05      300  |   -2.48 3062 |   -2.56 3076 |  -27.59 2955 |  Niagara
3103  Rhian Comery              =  -5.09      283  |   -1.37 2681 |   -3.72 3118 |  -33.57 3040 |  LSU New Orleans
3104  Saray White               =  -5.16      153  |   -2.08 2986 |   -3.08 3110 |  -27.92 2963 |  CSUN
3105  Sophia Edwin              =  -5.21      309  |   -2.56 3071 |   -2.65 3085 |  -31.94 3027 |  LSU New Orleans
3106  Bryana Block              =  -5.34      325  |   -3.29 3109 |   -2.05 3001 |  -28.71 2978 |  Mississippi Val.
3107  Kenya Ramsey              =  -5.39      114  |   -3.08 3100 |   -2.31 3045 |  -55.72 3118 |  Morgan St.
3108  Sierra Patricio           =  -5.55      253  |   -2.84 3088 |   -2.70 3090 |  -29.98 3000 |  Saint Peter's
3109  Mia Carter                =  -5.72      234  |   -3.45 3111 |   -2.27 3035 |  -32.37 3035 |  Chicago St.
3110  Sofia Ekh                 =  -5.81      359  |   -2.97 3095 |   -2.84 3097 |  -28.48 2969 |  Charleston So.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 09
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Jisca Bila                =  -6.04      193  |   -2.96 3094 |   -3.08 3109 |  -40.60 3089 |  Niagara
3112  Victoria Morris           =  -6.10      395  |   -3.26 3107 |   -2.84 3096 |  -34.60 3052 |  N.C. Central
3113  Chardae Rumph             =  -6.10      152  |   -3.16 3103 |   -2.94 3103 |  -49.68 3115 |  Morgan St.
3114  Joyce Mulumba             =  -6.15      188  |   -3.02 3096 |   -3.13 3112 |  -40.45 3088 |  Mississippi Val.
3115  Grace Strickland          =  -6.34      248  |   -3.83 3115 |   -2.51 3069 |  -45.33 3107 |  Texas Southern
3116  Eboni Clay                =  -6.53      314  |   -4.50 3118 |   -2.02 2993 |  -39.07 3083 |  N.C. Central
3117  Lana Beslic               =  -7.06      208  |   -3.96 3116 |   -3.10 3111 |  -40.94 3090 |  Wagner
3118  Marisa Gant               =  -7.08      251  |   -3.69 3113 |   -3.39 3116 |  -37.36 3073 |  Chicago St.
```
