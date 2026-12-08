# WINVAL-style women's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Men's D-I](WINVAL_MEN.md) · [College team ratings](README.md)

Through 2026-12-06. Regenerate with `python -m winval page --league womens --markdown > WINVAL_WOMEN.md`.

```
WINVAL-STYLE WOMEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 06 Sunday, 1596 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 76+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.9 points
per 40 minutes; pace = 71.6 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Mikaylah Williams         =  +9.78      374  |   +5.78    1 |   +4.00    3 |  +53.22    4 |  LSU
   2  JuJu Watkins              =  +8.82      287  |   +4.47   16 |   +4.35    1 |  +35.25   57 |  Southern California
   3  Ajsa Sivka                =  +8.51      228  |   +4.44   18 |   +4.07    2 |  +50.07    7 |  Kentucky
   4  Jada Williams             =  +8.36      371  |   +4.88    8 |   +3.49   12 |  +50.55    6 |  LSU
   5  Dallas Loughridge         =  +8.36      288  |   +5.68    2 |   +2.67   53 |  +42.57   18 |  Michigan
   6  Olivia Olson              =  +7.83      280  |   +4.75    9 |   +3.08   23 |  +42.45   19 |  Michigan
   7  Grace Knox                =  +7.74      286  |   +3.99   32 |   +3.75    6 |  +56.16    1 |  LSU
   8  Bryanna Preston           =  +7.73      265  |   +5.30    4 |   +2.43   75 |  +39.11   33 |  Texas
   9  Zamareya Jones            =  +7.60      297  |   +4.60   11 |   +2.99   27 |  +38.55   37 |  Louisville
  10  Tessa Johnson             =  +7.45      338  |   +4.58   13 |   +2.87   36 |  +28.80  138 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Aubrey Galvan             =  +7.44      319  |   +4.98    7 |   +2.46   70 |  +34.69   60 |  Vanderbilt
  12  Breya Cunningham          =  +7.43      229  |   +5.49    3 |   +1.93  186 |  +43.86   14 |  Texas
  13  ZaKiyah Johnson           =  +7.11      296  |   +3.92   34 |   +3.19   16 |  +54.22    2 |  LSU
  14  Jadyn Wooten              =  +7.10      347  |   +4.37   20 |   +2.73   48 |  +35.85   52 |  TCU
  15  Saniyah Hall              =  +6.96      257  |   +3.79   40 |   +3.17   17 |  +34.17   65 |  Southern California
  16  Jayda Clark               =  +6.95      282  |   +4.17   26 |   +2.78   45 |  +35.92   51 |  Texas
  17  Jenica Lewis              =  +6.82      275  |   +5.27    6 |   +1.55  321 |  +33.26   75 |  Notre Dame
  18  Clara Strack              =  +6.76      200  |   +3.67   47 |   +3.09   22 |  +48.83   11 |  Kentucky
  19  Jaloni Cambridge          =  +6.75      326  |   +4.45   17 |   +2.31   95 |  +26.48  190 |  Ohio St.
  20  Hannah Hidalgo            =  +6.67      342  |   +4.37   19 |   +2.30   97 |  +31.03   99 |  Notre Dame


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Syla Swords               =  +6.65      287  |   +3.85   37 |   +2.80   42 |  +39.46   30 |  Michigan
  22  Joyce Edwards             =  +6.64      283  |   +3.93   33 |   +2.71   51 |  +30.07  112 |  South Carolina
  23  Tianna Thompson           =  +6.62      283  |   +4.16   27 |   +2.45   71 |  +37.62   45 |  Baylor
  24  Laila Reynolds            =  +6.60      262  |   +3.05   95 |   +3.55   10 |  +49.84    9 |  LSU
  25  Kennedy Smith             =  +6.57      271  |   +4.18   25 |   +2.39   83 |  +31.39   97 |  Southern California
  26  Tajianna Roberts          =  +6.55      300  |   +4.50   15 |   +2.04  152 |  +33.90   68 |  Louisville
  27  Yuting Deng               =  +6.52      292  |   +5.27    5 |   +1.24  458 |  +30.09  110 |  Oklahoma St.
  28  Sarah Strong              =  +6.47      321  |   +3.31   69 |   +3.16   18 |  +17.99  419 |  UConn
  29  Gal Raviv                 =  +6.46      358  |   +3.73   45 |   +2.73   49 |  +29.55  127 |  Miami (FL)
  30  Amiah Hargrove            =  +6.37      198  |   +2.75  125 |   +3.63    8 |  +41.49   26 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Sienna Betts              =  +6.27      243  |   +2.52  166 |   +3.75    5 |  +30.45  105 |  UCLA
  32  Donovyn Hunter            =  +6.21      277  |   +3.19   83 |   +3.01   26 |  +27.99  149 |  UCLA
  33  Agot Makeer               =  +6.14      280  |   +4.51   14 |   +1.64  290 |  +25.72  207 |  South Carolina
  34  Sahara Williams           =  +6.12      322  |   +3.87   36 |   +2.25  107 |  +27.76  154 |  Oklahoma
  35  Avery Howell              =  +6.11      272  |   +4.34   21 |   +1.77  241 |  +30.04  116 |  Washington
  36  Te'Yala Delfosse          =  +6.10      270  |   +4.06   30 |   +2.04  153 |  +39.29   32 |  Michigan
  37  Jazzy Davidson            =  +6.09      281  |   +4.58   12 |   +1.51  341 |  +30.95  100 |  Southern California
  38  KK Arnold                 =  +6.08      270  |   +3.18   85 |   +2.89   33 |  +20.71  343 |  UConn
  39  Berry Wallace             =  +6.04      212  |   +4.74   10 |   +1.30  437 |  +38.34   42 |  Illinois
  40  Tara Daye                 =  +6.03      354  |   +3.74   44 |   +2.29   98 |  +26.22  197 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Chloe Kitts               =  +6.00      239  |   +3.24   79 |   +2.76   47 |  +28.58  143 |  South Carolina
  42  Madison Booker            =  +6.00      289  |   +3.76   43 |   +2.23  113 |  +33.25   77 |  Texas
  43  Kendall Dudley            =  +5.96      235  |   +3.78   42 |   +2.18  120 |  +40.98   27 |  Michigan
  44  Kate Koval                =  +5.85      284  |   +3.62   53 |   +2.23  114 |  +34.50   62 |  Baylor
  45  Monique Bobongie          =  +5.83      259  |   +3.13   88 |   +2.71   52 |  +33.66   70 |  Michigan St.
  46  Kaylene Smikle            =  +5.76      284  |   +3.48   58 |   +2.28   99 |  +29.45  130 |  Tennessee
  47  Jovana Popovic            =  +5.75      320  |   +2.80  119 |   +2.95   30 |  +16.17  477 |  UConn
  48  Addi Mack                 =  +5.70      268  |   +3.07   94 |   +2.63   58 |  +25.91  202 |  Maryland
  49  Theryn Hallock            =  +5.69      276  |   +2.62  149 |   +3.07   24 |  +31.86   92 |  Michigan St.
  50  MiLaysia Fulwiley         =  +5.69      248  |   +2.29  210 |   +3.39   13 |  +49.94    8 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Trinity Turner            =  +5.59      330  |   +3.64   51 |   +1.95  179 |  +31.89   90 |  Baylor
  52  Grace Grocholski          =  +5.57      311  |   +3.22   81 |   +2.35   87 |  +23.52  259 |  Minnesota
  53  Ashlynn Shade             =  +5.54      294  |   +3.73   46 |   +1.82  221 |  +17.58  432 |  UConn
  54  Jade Tillman              =  +5.54      194  |   +3.50   55 |   +2.03  154 |  +33.59   72 |  Ole Miss
  55  Jerzy Robinson            =  +5.53      221  |   +3.54   54 |   +2.00  162 |  +30.76  102 |  South Carolina
  56  Emely Rodriguez           =  +5.53      269  |   +1.76  360 |   +3.77    4 |  +21.26  332 |  Syracuse
  57  Gabby Minus               =  +5.53      226  |   +3.13   87 |   +2.39   84 |  +34.33   63 |  Tennessee
  58  Kylee Kitts               =  +5.51      263  |   +2.67  136 |   +2.84   37 |  +27.84  153 |  Ohio St.
  59  Mikayla Blakes            =  +5.49      333  |   +3.01  100 |   +2.47   68 |  +29.85  121 |  Vanderbilt
  60  Addy Nyemchek             =  +5.47      301  |   +4.25   22 |   +1.22  470 |  +24.95  227 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Chazadi Wright            =  +5.45      333  |   +3.29   71 |   +2.17  123 |  +23.07  278 |  Iowa
  62  Favour Nwaedozi           =  +5.41      262  |   +3.35   67 |   +2.06  147 |  +28.59  142 |  Mississippi St.
  63  Kate Harpring             =  +5.40      348  |   +2.73  129 |   +2.67   55 |  +14.48  528 |  North Carolina
  64  LeeLee Bell               =  +5.38      276  |   +2.25  222 |   +3.12   20 |  +27.96  151 |  Oklahoma
  65  Milou van Vliet           =  +5.37      132  |   +3.24   77 |   +2.13  127 |  +30.05  113 |  Fairfield
  66  Liv McGill                =  +5.32      265  |   +3.24   78 |   +2.09  137 |  +30.35  108 |  Oklahoma St.
  67  Imari Berry               =  +5.32      260  |   +4.00   31 |   +1.32  430 |  +35.40   54 |  Louisville
  68  Taliyah Henderson         =  +5.31      262  |   +2.25  221 |   +3.06   25 |  +27.07  169 |  Clemson
  69  Britt Prince              =  +5.30      255  |   +3.49   56 |   +1.81  226 |  +33.26   76 |  Nebraska
  70  Talaysia Cooper           =  +5.26      250  |   +1.61  422 |   +3.65    7 |  +27.61  156 |  Ole Miss


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Sayvia Sellers            =  +5.26      258  |   +4.11   28 |   +1.15  520 |  +28.83  137 |  Washington
  72  Riley Nelson              =  +5.24      211  |   +1.88  313 |   +3.35   15 |  +24.23  245 |  Duke
  73  Asia Boone                =  +5.20      216  |   +3.07   93 |   +2.13  128 |  +41.86   23 |  Kentucky
  74  Aaliyah Crump             =  +5.17      227  |   +2.36  194 |   +2.81   39 |  +23.26  269 |  Duke
  75  Jada Eads                 =  +5.11      249  |   +2.34  200 |   +2.77   46 |  +27.61  157 |  Tennessee
  76  Tilda Trygger             =  +5.08      216  |   +3.48   57 |   +1.59  308 |  +30.68  104 |  Washington
  77  Alayna West               =  +5.07      300  |   +3.01  101 |   +2.06  148 |  +32.62   83 |  Alabama
  78  Naomi White               =  +5.05      249  |   +3.43   63 |   +1.62  297 |  +26.76  181 |  Tennessee
  79  Clara Bielefeld           =  +5.04      221  |   +2.22  227 |   +2.82   38 |  +37.83   44 |  TCU
  80  Amarachi Kimpson          =  +5.02      328  |   +2.54  163 |   +2.48   67 |  +28.34  145 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Gretchen Dolan            =  +5.00      175  |   +3.46   61 |   +1.55  325 |  +38.36   40 |  Illinois
  82  Diana Collins             =  +4.99      201  |   +2.19  230 |   +2.80   40 |  +42.73   17 |  Kentucky
  83  Uche Izoje                =  +4.99      321  |   +2.37  190 |   +2.62   59 |  +19.25  386 |  Syracuse
  84  Clara Silva               =  +4.98      289  |   +3.02   98 |   +1.96  173 |  +32.78   80 |  TCU
  85  Samyha Suffren            =  +4.96      258  |   +3.10   91 |   +1.86  211 |  +26.04  199 |  Virginia Tech
  86  Lanie Grant               =  +4.95      293  |   +4.20   24 |   +0.75  816 |  +31.65   94 |  TCU
  87  Kennedy Blair             =  +4.94      286  |   +3.26   74 |   +1.69  278 |  +29.91  120 |  Michigan St.
  88  Jacy Abii                 =  +4.88      279  |   +2.92  106 |   +1.95  177 |  +29.97  118 |  Notre Dame
  89  Madison St. Rose          =  +4.84      297  |   +3.81   39 |   +1.02  597 |  +29.35  133 |  Notre Dame
  90  Libby Fandel              =  +4.81      329  |   +3.19   84 |   +1.63  291 |  +14.46  530 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Daniela Abies             =  +4.79      272  |   +2.78  121 |   +2.01  160 |  +19.98  363 |  St. John's (NY)
  92  Amari Whiting             =  +4.78      253  |   +1.86  323 |   +2.92   31 |  +25.03  226 |  Iowa
  93  Jessie-May Hall           =  +4.77      276  |   +4.23   23 |   +0.54 1007 |  +31.70   93 |  TCU
  94  McKenna Woliczko          =  +4.73      253  |   +4.09   29 |   +0.64  906 |  +25.76  206 |  Iowa
  95  Ahnay Adams               =  +4.73      319  |   +2.49  170 |   +2.25  109 |  +27.57  158 |  Miami (FL)
  96  Laci Steele               =  +4.70      223  |   +1.34  542 |   +3.36   14 |  +24.76  230 |  Wisconsin
  97  Taylor Stremlow           =  +4.65      210  |   +3.23   80 |   +1.42  385 |  +26.97  171 |  Iowa
  98  Zahirah Walton            =  +4.63      282  |   +2.31  207 |   +2.32   94 |  +19.49  375 |  West Virginia
  99  Savannah Swords           =  +4.62      206  |   +2.74  126 |   +1.89  200 |  +38.68   36 |  Kentucky
 100  Tamar Singer              =  +4.62      360  |   +1.11  649 |   +3.51   11 |  +26.85  177 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  KK Bransford              =  +4.61      243  |   +2.12  247 |   +2.49   66 |  +25.10  223 |  UCLA
 102  Alex-Anne Bessette        =  +4.60      195  |   +3.46   60 |   +1.14  524 |  +29.80  122 |  Iowa St.
 103  Shawnee Nordstrom         =  +4.60      231  |   +2.66  137 |   +1.94  182 |  +22.00  307 |  LMU (CA)
 104  Solè Williams             =  +4.60      304  |   +3.13   89 |   +1.47  362 |  +20.11  358 |  Florida St.
 105  Jessica Dimaro            =  +4.54      234  |   +2.02  275 |   +2.52   64 |  +26.90  174 |  Virginia Tech
 106  Brooklyn Stewart          =  +4.51      222  |   +2.62  150 |   +1.89  198 |  +29.91  119 |  Oklahoma
 107  Oluchi Okananwa           =  +4.49      234  |   +3.43   64 |   +1.06  569 |  +23.24  271 |  Maryland
 108  Jordan Lee                =  +4.48      313  |   +2.37  189 |   +2.11  129 |  +23.81  254 |  South Carolina
 109  Fadima Tall               =  +4.48      324  |   +3.10   90 |   +1.37  403 |  +10.47  701 |  Princeton
 110  Shaila Nde                =  +4.47      360  |   +2.45  178 |   +2.03  156 |  +16.81  456 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Ava Heiden                =  +4.47      246  |   +1.87  321 |   +2.60   61 |  +25.09  224 |  Iowa
 112  Jess-Mine Zodia           =  +4.47      183  |   +2.41  180 |   +2.06  149 |  +34.16   66 |  Miami (FL)
 113  Toby Fournier             =  +4.47      198  |   +2.37  192 |   +2.10  132 |  +22.41  294 |  Duke
 114  Jordyn Jackson            =  +4.46      151  |   +2.72  130 |   +1.74  262 |  +32.56   84 |  Maryland
 115  Gia Cooke                 =  +4.45      318  |   +3.10   92 |   +1.35  417 |  +18.49  408 |  West Virginia
 116  Kathy-Emma Otto           =  +4.44      179  |   +2.12  251 |   +2.32   92 |  +33.63   71 |  Michigan St.
 117  Destiny Jackson           =  +4.43      103  |   +2.73  128 |   +1.70  272 |  +49.44   10 |  Illinois
 118  Timea Gardiner            =  +4.43      223  |   +2.55  160 |   +1.88  206 |  +26.62  186 |  UCLA
 119  Leila Wells               =  +4.43      285  |   +2.02  276 |   +2.41   80 |  +23.84  253 |  Virginia Tech
 120  Gisella Maul              =  +4.42      263  |   +2.55  161 |   +1.87  209 |  +24.62  233 |  California


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Mackenly Randolph         =  +4.42      184  |   +3.79   41 |   +0.63  916 |  +33.48   73 |  Louisville
 122  Lara Somfai               =  +4.40      266  |   +2.60  154 |   +1.80  232 |  +33.84   69 |  TCU
 123  Blanca Quinonez           =  +4.39      239  |   +1.40  501 |   +2.99   28 |  +15.63  498 |  UConn
 124  Kate Sears                =  +4.36      241  |   +2.49  169 |   +1.87  210 |  +25.22  221 |  Virginia Tech
 125  Camille Williams          =  +4.35      107  |   +3.24   76 |   +1.11  538 |  +50.91    5 |  TCU
 126  Devin Coppinger           =  +4.34      258  |   +3.64   49 |   +0.70  857 |  +26.22  198 |  Washington
 127  Cearah Parchment          =  +4.33      166  |   +2.84  113 |   +1.48  355 |  +38.34   41 |  Illinois
 128  Allison Weidner           =  +4.32      180  |   +2.51  167 |   +1.81  223 |  +35.30   56 |  Nebraska
 129  Sara Sambolic             =  +4.32      116  |   +2.53  164 |   +1.79  237 |  +42.37   20 |  Michigan St.
 130  Karlee White              =  +4.32      385  |   +3.30   70 |   +1.02  596 |   +8.31  829 |  Harvard


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Me'Arah O'Neal            =  +4.32      199  |   +1.72  375 |   +2.59   62 |  +40.73   28 |  Kentucky
 132  Lena Girardi              =  +4.31      292  |   +3.02   99 |   +1.30  440 |  +21.55  322 |  Utah
 133  Mykelle Richards          =  +4.30      183  |   +1.34  543 |   +2.96   29 |  +37.08   47 |  Alabama
 134  Courtney Ogden            =  +4.28      175  |   +1.87  322 |   +2.41   77 |  +39.44   31 |  Michigan
 135  Desiree Wooten            =  +4.28      366  |   +2.62  148 |   +1.66  283 |  +13.57  572 |  NC State
 136  Vernell Atamah            =  +4.27      183  |   +2.33  204 |   +1.94  183 |  +38.98   34 |  Vanderbilt
 137  Ayla McDowell             =  +4.26       77  |   +1.99  284 |   +2.26  104 |  +53.47    3 |  South Carolina
 138  Anovia Sheals             =  +4.23      384  |   +3.04   96 |   +1.19  487 |  +10.17  716 |  George Mason
 139  Sienna Harvey             =  +4.23      312  |   +2.32  206 |   +1.91  192 |  +22.61  290 |  Iowa St.
 140  Reese Beaty               =  +4.22      303  |   +2.48  171 |   +1.74  263 |  +23.30  267 |  Mississippi St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Marta Llompart            =  +4.21      317  |   +2.96  102 |   +1.25  457 |  +24.37  241 |  Houston
 142  Brihanna Crittendon       =  +4.21      153  |   +1.10  654 |   +3.10   21 |  +36.83   49 |  Texas
 143  Aaliyah Guyton            =  +4.18      165  |   +3.45   62 |   +0.73  827 |  +35.92   50 |  Illinois
 144  Alicia Tournebize         =  +4.16      108  |   +1.65  409 |   +2.52   65 |  +42.25   21 |  South Carolina
 145  Zya Vann                  =  +4.16      201  |   +2.83  116 |   +1.33  427 |  +33.21   79 |  Texas
 146  Carys Baker               =  +4.15      234  |   +2.36  195 |   +1.79  233 |  +34.00   67 |  Louisville
 147  Ashley Sofilkanich        =  +4.14      149  |   +2.40  185 |   +1.74  264 |  +43.53   16 |  Michigan
 148  Rashunda Jones            =  +4.13      248  |   +2.15  242 |   +1.99  165 |  +26.89  175 |  Arizona St.
 149  Laila Hull                =  +4.13      190  |   +1.89  310 |   +2.24  111 |  +19.85  366 |  North Carolina
 150  Ashlyn Watkins            =  +4.13      213  |   +2.29  209 |   +1.84  217 |  +26.93  173 |  South Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Sara Okeke                =  +4.12      198  |   +3.66   48 |   +0.46 1093 |  +31.87   91 |  Southern California
 152  Jada Richard              =  +4.11      277  |   +1.78  354 |   +2.34   90 |  +23.32  266 |  Ole Miss
 153  Meredith Venner           =  +4.10      171  |   +2.95  103 |   +1.16  511 |  +37.86   43 |  Pittsburgh
 154  Giselle Janowski          =  +4.10      182  |   +1.78  355 |   +2.32   93 |  +24.14  247 |  Wisconsin
 155  Taylor Feldman            =  +4.09      157  |   +2.15  241 |   +1.94  181 |  +25.60  211 |  High Point
 156  Elif Istanbulluoglu       =  +4.09      186  |   +1.81  341 |   +2.28  100 |  +34.83   59 |  Louisville
 157  Khamil Pierre             =  +4.07      339  |   +2.91  110 |   +1.17  507 |  +13.60  570 |  NC State
 158  Maddie Webber             =  +4.07      138  |   +2.61  153 |   +1.46  365 |  +38.37   39 |  Illinois
 159  Kailey Woolston           =  +4.06      291  |   +2.14  243 |   +1.92  189 |  +20.67  347 |  BYU
 160  Tori Oehrlein             =  +4.05      176  |   +3.47   59 |   +0.58  974 |  +27.55  159 |  Minnesota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Naomi Jones               =  +4.03      243  |   +2.57  159 |   +1.46  364 |  +29.00  134 |  Alabama
 162  Adriana Díaz              =  +4.01      172  |   +3.89   35 |   +0.12 1433 |  +28.85  135 |  Ohio St.
 163  Janeya Grant              =  +4.00      263  |   +1.76  361 |   +2.24  110 |  +19.20  387 |  St. John's (NY)
 164  Meredith Mayes            =  +4.00      154  |   +2.40  186 |   +1.60  303 |  +24.75  231 |  Abilene Christian
 165  Tjasa Turnsek             =  +3.99      276  |   +2.02  277 |   +1.97  170 |  +23.70  256 |  Iowa St.
 166  Lucia Yenes               =  +3.98      185  |   +2.72  131 |   +1.26  453 |  +20.35  356 |  San Francisco
 167  Ace Austin                =  +3.97      394  |   +2.64  144 |   +1.33  426 |  +25.64  210 |  Alabama
 168  Taryn Barbot              =  +3.97      339  |   +2.76  123 |   +1.21  477 |  +27.19  165 |  Pittsburgh
 169  Malia Samuels             =  +3.96      309  |   +2.11  252 |   +1.85  215 |  +22.15  302 |  Indiana
 170  Julia Scott               =  +3.96      150  |   +2.08  264 |   +1.88  205 |  +33.22   78 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Aaliyah Chavez            =  +3.95      254  |   +1.99  286 |   +1.96  174 |  +18.97  396 |  Oklahoma
 172  Chloe Briggs              =  +3.95      284  |   +1.69  396 |   +2.27  103 |  +14.55  526 |  California Baptist
 173  Reese Ross                =  +3.93      283  |   +2.13  245 |   +1.80  231 |  +31.46   96 |  Baylor
 174  McKinna Brackens          =  +3.93      243  |   +2.69  135 |   +1.24  460 |  +26.76  182 |  Arizona St.
 175  Bri McDaniel              =  +3.92      204  |   +2.17  238 |   +1.75  252 |  +19.26  385 |  Maryland
 176  Kiyomi McMiller           =  +3.90      283  |   +2.40  187 |   +1.50  349 |  +12.65  609 |  Florida
 177  Brinley Cannon            =  +3.90      276  |   +2.35  197 |   +1.55  323 |  +20.71  344 |  BYU
 178  Brooklyn Meyer            =  +3.90      215  |   +3.64   50 |   +0.26 1296 |   +8.52  817 |  South Dakota St.
 179  Chyra Evans               =  +3.88      257  |   +2.29  211 |   +1.59  310 |  +21.80  315 |  Utah
 180  Lola Lampley              =  +3.87      187  |   +1.77  358 |   +2.10  131 |  +43.84   15 |  LSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Tianna Chambers           =  +3.86      284  |   +2.11  255 |   +1.76  247 |  +29.56  126 |  Alabama
 182  Jana Sallman              =  +3.86      176  |   +1.53  443 |   +2.33   91 |  +16.42  468 |  Grand Canyon
 183  Aniya Trent               =  +3.85      246  |   +1.86  324 |   +1.99  164 |  +23.67  257 |  Virginia Tech
 184  Mackenzie Nelson          =  +3.84      334  |   +0.26 1271 |   +3.57    9 |  +20.73  341 |  Clemson
 185  Taliah Scott              =  +3.83      332  |   +2.90  111 |   +0.94  658 |  +28.06  148 |  Baylor
 186  Mia Woolfolk              =  +3.82      264  |   +2.17  236 |   +1.65  287 |  +28.83  136 |  Vanderbilt
 187  Delaney Thomas            =  +3.81      195  |   +1.76  364 |   +2.05  151 |  +21.56  321 |  Duke
 188  Nene Ndiaye               =  +3.80      332  |   +2.83  115 |   +0.97  630 |  +23.22  272 |  Oklahoma St.
 189  Leah Macy                 =  +3.79      315  |   +1.90  309 |   +1.90  197 |  +25.92  201 |  Notre Dame
 190  Maya Makalusky            =  +3.79      223  |   +2.77  122 |   +1.02  599 |  +26.40  191 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Elodie Lutbert            =  +3.78      249  |   +2.73  127 |   +1.05  574 |  +26.97  172 |  Houston
 192  Nunu Agara                =  +3.77      237  |   +1.77  357 |   +2.00  163 |  +22.08  304 |  Maryland
 193  Madison Francis           =  +3.76      281  |   +2.76  124 |   +1.00  615 |  +22.90  283 |  Mississippi St.
 194  Audi Crooks               =  +3.72      296  |   +2.58  158 |   +1.14  522 |  +24.49  237 |  Oklahoma St.
 195  Bella Hines               =  +3.70      212  |   +2.08  263 |   +1.62  295 |  +34.31   64 |  TCU
 196  Achol Akot                =  +3.68      264  |   +2.12  248 |   +1.56  318 |  +14.25  541 |  North Carolina
 197  Avary Cain                =  +3.67      308  |   +3.03   97 |   +0.64  905 |  +18.03  417 |  Oregon
 198  Melissa Guillet           =  +3.67      221  |   +2.91  108 |   +0.76  802 |  +24.49  238 |  Mississippi St.
 199  Alana Obianozie           =  +3.66      195  |   +1.75  368 |   +1.92  191 |  +21.37  327 |  Louisiana Tech
 200  Trista Fayta              =  +3.66      289  |   +2.47  174 |   +1.19  488 |  +20.06  359 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Sophia Vital              =  +3.65      270  |   +2.14  244 |   +1.50  346 |  +13.28  582 |  Rhode Island
 202  Mia Pauldo                =  +3.64      410  |   +2.93  105 |   +0.71  852 |  +19.75  369 |  Rutgers
 203  Mary Moses Amaniyo        =  +3.63      224  |   +1.18  615 |   +2.44   74 |  +13.84  561 |  UTEP
 204  Ari Long                  =  +3.62      368  |   +2.53  165 |   +1.08  558 |  +15.76  489 |  Oregon
 205  Autumn Fleary             =  +3.62      210  |   +1.85  329 |   +1.76  243 |  +19.48  377 |  Duke
 206  Kennedy Sanders           =  +3.61      236  |   +1.78  350 |   +1.83  219 |  +18.81  398 |  Colorado
 207  Qadence Samuels           =  +3.60      333  |   +2.66  138 |   +0.94  650 |  +12.28  626 |  NC State
 208  Edina Strausz             =  +3.59      227  |   +1.78  347 |   +1.80  229 |  +23.20  274 |  Tulane
 209  Anaya Hardy               =  +3.59      251  |   +1.37  527 |   +2.22  116 |  +27.50  160 |  Notre Dame
 210  Maddi Stewart             =  +3.58      133  |   +0.87  798 |   +2.71   50 |  +38.84   35 |  Nebraska


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Diawna Carter-Hartley     =  +3.58      233  |   +2.60  156 |   +0.98  623 |  +14.41  535 |  Xavier
 212  Ashlyn Koupal             =  +3.58      183  |   +2.41  183 |   +1.17  503 |  +32.03   88 |  Nebraska
 213  Hannah Chicken            =  +3.57      239  |   +1.59  428 |   +1.98  166 |  +21.93  312 |  Illinois St.
 214  Ava Watson                =  +3.57      290  |   +1.49  459 |   +2.08  140 |  +19.71  370 |  Ohio St.
 215  Kennadi Williams          =  +3.56      183  |   +1.29  564 |   +2.27  102 |  +32.21   86 |  Nebraska
 216  Kylie Torrence            =  +3.55      242  |   +1.30  557 |   +2.26  106 |  +30.44  106 |  Alabama
 217  Addison Bjorn             =  +3.54      143  |   +2.86  112 |   +0.69  873 |  +35.70   53 |  Texas
 218  Judit Valero              =  +3.54      296  |   +0.89  784 |   +2.65   57 |  +27.09  168 |  Butler
 219  Zakiya Stephenson         =  +3.54      288  |   +1.16  628 |   +2.38   85 |  +12.85  600 |  James Madison
 220  Aaliyah Moore             =  +3.54      186  |   +1.93  301 |   +1.60  304 |  +24.30  243 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Danyella Mporokoso        =  +3.52      242  |   +3.26   73 |   +0.26 1292 |  +21.96  310 |  Illinois St.
 222  Divine Tumba              =  +3.52      174  |   +2.04  270 |   +1.47  359 |  +23.17  275 |  West Virginia
 223  Claire O'Connor           =  +3.51      176  |   +1.94  300 |   +1.57  316 |  +22.74  286 |  Colorado
 224  Natalie Potts             =  +3.50      184  |   +2.41  182 |   +1.10  547 |  +32.43   85 |  Nebraska
 225  Kymora Johnson            =  +3.50      322  |   +3.25   75 |   +0.25 1305 |  +11.46  655 |  Virginia
 226  Erin Woodson              =  +3.49      214  |   +2.61  151 |   +0.88  700 |  +17.56  433 |  Abilene Christian
 227  Sofia Ceppellotti         =  +3.49      318  |   +2.09  259 |   +1.40  393 |  +23.40  261 |  Texas St.
 228  Olivia Hutcherson         =  +3.49      286  |   +1.79  345 |   +1.70  274 |   +8.58  814 |  Princeton
 229  Nevaeh Jackson            =  +3.48      341  |   +1.69  392 |   +1.79  234 |  +25.56  212 |  Butler
 230  Filipa Barros             =  +3.48      308  |   +2.28  213 |   +1.20  484 |  +18.31  410 |  Utah


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Anna Minaeva              =  +3.47      198  |   +1.98  288 |   +1.49  352 |  +42.07   22 |  LSU
 232  Keanna Salave'a           =  +3.47      183  |   +1.20  607 |   +2.28  101 |  +20.70  345 |  Idaho
 233  Alexia Weaver             =  +3.47      251  |   +1.83  335 |   +1.64  289 |  +16.31  472 |  Louisiana Tech
 234  Laia Conesa               =  +3.47      261  |   +2.63  147 |   +0.84  737 |  +20.06  360 |  Utah
 235  Claire Johnson            =  +3.46      250  |   +1.89  312 |   +1.58  312 |  +14.72  520 |  Murray St.
 236  Jade Weathersby           =  +3.44      204  |   +2.07  266 |   +1.37  402 |  +13.36  579 |  Florida
 237  Addison Baxter            =  +3.42      245  |   +0.97  729 |   +2.45   73 |  +19.19  388 |  Miami (OH)
 238  Rusne Augustinaite        =  +3.42      236  |   +1.40  503 |   +2.02  157 |  +23.70  255 |  Clemson
 239  Justine Loubens           =  +3.41       77  |   +1.74  371 |   +1.67  281 |  +45.48   13 |  South Carolina
 240  Meeyah Green              =  +3.40      151  |   +1.88  317 |   +1.53  334 |  +30.05  114 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Macie Phifer              =  +3.39      222  |   +1.24  589 |   +2.16  125 |  +21.59  320 |  Mississippi St.
 242  Keziah Lofton             =  +3.38       99  |   +1.13  640 |   +2.25  108 |  +46.59   12 |  Oklahoma
 243  Kennedy Cambridge         =  +3.38      313  |   +0.47 1103 |   +2.91   32 |  +19.31  383 |  Ohio St.
 244  Ryann Bennett             =  +3.38      171  |   +2.94  104 |   +0.43 1122 |  +28.76  139 |  Southern California
 245  Kenzie Hare               =  +3.37      337  |   +2.28  215 |   +1.10  552 |  +20.63  350 |  Indiana
 246  Taissa Queiroz            =  +3.37      209  |   +1.18  613 |   +2.19  119 |  +16.67  461 |  North Carolina
 247  Kennedy Fauntleroy        =  +3.36      259  |   +2.60  157 |   +0.77  791 |  +21.82  314 |  Tennessee
 248  Rainey Welson             =  +3.36      181  |   +1.20  608 |   +2.17  122 |  +25.22  220 |  Maryland
 249  Meghan Andersen           =  +3.36      273  |   +1.71  386 |   +1.66  284 |   +9.67  752 |  Fairfield
 250  Amori Jarrett             =  +3.35      168  |   +1.61  423 |   +1.73  266 |  +17.65  430 |  Rhode Island


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Ruby Whitehorn            =  +3.33      220  |   +1.97  290 |   +1.36  413 |  +26.36  192 |  Arizona St.
 252  Shannon Dowell            =  +3.33      253  |   +1.97  291 |   +1.36  411 |  +21.68  317 |  California
 253  Natalie Kussow            =  +3.33      297  |   +2.65  142 |   +0.69  871 |  +19.83  368 |  Minnesota
 254  Mya Babbitt               =  +3.32      232  |   +2.60  155 |   +0.72  837 |  +24.72  232 |  Iowa St.
 255  Ja'Mia Harris             =  +3.32      276  |   +1.09  664 |   +2.24  112 |  +14.65  523 |  Auburn
 256  Nuria Jurjo               =  +3.32      214  |   +1.37  522 |   +1.95  180 |  +21.97  309 |  Miami (OH)
 257  Kalysta Martin            =  +3.31      169  |   +1.69  394 |   +1.63  293 |  +14.27  540 |  North Texas
 258  Kennedy Klick             =  +3.31      138  |   +2.45  177 |   +0.86  721 |  +27.47  162 |  Minnesota
 259  Ehis Etute                =  +3.31      349  |   +3.62   52 |   -0.32 1940 |  +16.00  484 |  Oregon
 260  Lourdes Da Silva Costa    =  +3.29      311  |   +1.20  606 |   +2.09  135 |  +10.46  703 |  George Mason


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Hilke Feldrappe           =  +3.29      300  |   +0.40 1150 |   +2.88   34 |   +9.86  734 |  Columbia
 262  Lainie Douglas            =  +3.29      245  |   +1.71  383 |   +1.58  313 |  +12.15  629 |  Missouri St.
 263  Isimenme Ozzy-Momodu      =  +3.27      173  |   +2.35  198 |   +0.93  665 |  +26.63  185 |  Oklahoma
 264  Brooke Quarles-Daniels    =  +3.27       86  |   +1.39  513 |   +1.88  202 |  +40.46   29 |  South Carolina
 265  Saniya Jackson            =  +3.27      296  |   +1.39  516 |   +1.88  203 |  +25.54  214 |  Butler
 266  Fatou Diakite             =  +3.26      273  |   +2.64  143 |   +0.62  937 |  +15.02  511 |  South Fla.
 267  Tatum Greene              =  +3.26      256  |   +1.42  485 |   +1.84  216 |  +20.63  349 |  Florida St.
 268  Ambrosia Cole             =  +3.26      328  |   +0.92  764 |   +2.34   89 |  +15.99  485 |  Texas Tech
 269  Rylie Theuerkauf          =  +3.25      244  |   +1.92  305 |   +1.33  425 |  +24.57  234 |  Tennessee
 270  Jacy Weisbrod             =  +3.23      104  |   +1.08  667 |   +2.14  126 |  +36.94   48 |  Butler


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Ayanna-Sarai Darrington   =  +3.21      135  |   +2.09  258 |   +1.12  531 |  +32.19   87 |  Arizona St.
 272  Gina Garcia               =  +3.21      356  |   +2.26  218 |   +0.95  648 |  +14.86  513 |  Kansas St.
 273  Jessica Peterson          =  +3.21      281  |   +0.83  832 |   +2.37   86 |  +14.24  542 |  Auburn
 274  Elsa Lemmilä              =  +3.21      253  |   +0.41 1149 |   +2.80   41 |  +20.46  354 |  Ohio St.
 275  Mecailin Marshall         =  +3.19      219  |   +1.40  499 |   +1.79  235 |  +18.11  414 |  Colorado
 276  Olivia Vukosa             =  +3.19      160  |   +0.52 1062 |   +2.67   54 |  +16.80  457 |  UConn
 277  Gianna Corbitt            =  +3.19      234  |   +1.50  452 |   +1.69  277 |  +26.60  188 |  Miami (FL)
 278  Kennedie Shuler           =  +3.19      294  |   +2.33  202 |   +0.85  724 |   +7.92  854 |  Oregon St.
 279  Nya Smith                 =  +3.19      335  |   +1.75  366 |   +1.43  377 |  +16.17  476 |  Georgia
 280  Macie Arzner              =  +3.18      174  |   +1.67  402 |   +1.50  345 |  +30.70  103 |  Pittsburgh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Nevaeh Thomas             =  +3.18      279  |   +1.99  285 |   +1.18  493 |  +19.05  393 |  Illinois St.
 282  Taryn Sides               =  +3.17      399  |   +0.71  914 |   +2.45   72 |  +13.96  552 |  Kansas St.
 283  Milena Lund               =  +3.15      125  |   +1.76  362 |   +1.39  397 |  +23.33  265 |  UMass Lowell
 284  Olivia Jones              =  +3.15      378  |   +2.39  188 |   +0.76  798 |   +6.99  924 |  Harvard
 285  Jocelyn Faison            =  +3.14      168  |   +1.25  581 |   +1.89  201 |  +23.89  251 |  Iowa
 286  Hope Hassmann             =  +3.14      234  |   +2.45  179 |   +0.69  868 |  +16.93  453 |  Idaho
 287  Skye Belker               =  +3.14      316  |   +1.41  492 |   +1.72  269 |   +8.54  816 |  Princeton
 288  Cali Smallwood            =  +3.13      164  |   +2.65  140 |   +0.48 1074 |  +27.24  164 |  Mississippi St.
 289  Trinity Jones             =  +3.12      202  |   +1.63  413 |   +1.49  353 |  +20.66  348 |  Maryland
 290  Ella Uriarte              =  +3.10      229  |   +1.92  306 |   +1.18  496 |  +16.78  458 |  Idaho


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Aiyana Mitchell           =  +3.09      182  |   +1.68  401 |   +1.41  388 |  +28.63  140 |  Vanderbilt
 292  Ellie Muller              =  +3.07      190  |   +2.81  118 |   +0.27 1281 |  +21.95  311 |  Missouri
 293  Journey Houston           =  +3.06      198  |   +2.12  249 |   +0.94  654 |  +22.20  299 |  Iowa
 294  Fatmata Janneh            =  +3.05      219  |   +2.22  228 |   +0.84  744 |  +23.38  262 |  Tennessee
 295  Madison Greene            =  +3.04      201  |   +1.07  677 |   +1.98  167 |  +29.67  123 |  Vanderbilt
 296  Taylor Barbot             =  +3.04      297  |   +2.31  208 |   +0.73  829 |  +26.69  183 |  Pittsburgh
 297  Emilee Fox                =  +3.04      212  |   +3.34   68 |   -0.31 1922 |   +7.19  908 |  South Dakota St.
 298  Alisa Williams            =  +3.01      170  |   +1.92  304 |   +1.09  553 |  +25.46  216 |  Indiana
 299  Mara Braun                =  +3.00      304  |   +2.12  250 |   +0.88  694 |  +18.67  406 |  Minnesota
 300  Maddyn Greenway           =  +3.00      150  |   +1.73  374 |   +1.27  450 |  +38.44   38 |  Kentucky


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Jayda Brown               =  +2.99      187  |   +0.19 1334 |   +2.79   43 |  +26.23  195 |  Tulane
 302  Jacey Boesel              =  +2.99      166  |   +1.47  473 |   +1.52  336 |  +19.47  378 |  Idaho
 303  Cassie Gallagher          =  +2.99      288  |   +2.25  223 |   +0.74  823 |   +5.45 1021 |  Marshall
 304  Lay Fantroy               =  +2.98      269  |   +1.14  637 |   +1.83  218 |  +23.25  270 |  Texas St.
 305  Lety Vasconcelos          =  +2.98       80  |   +1.20  603 |   +1.77  242 |  +41.85   24 |  Illinois
 306  Emily McDonald            =  +2.98      155  |   +2.18  233 |   +0.79  768 |  +35.13   58 |  Kentucky
 307  Mailien Rolf              =  +2.98      275  |   +1.67  405 |   +1.31  434 |  +12.93  596 |  SMU
 308  Shania James              =  +2.97      310  |   +1.05  692 |   +1.93  188 |  +11.66  650 |  SMU
 309  Anete Adler               =  +2.96      106  |   +1.95  297 |   +1.01  606 |  +27.10  167 |  Colorado
 310  Madalena Amaro            =  +2.96      291  |   +0.65  969 |   +2.31   96 |  +11.94  642 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Shay Bollin               =  +2.96      181  |   +2.01  278 |   +0.95  649 |  +21.19  335 |  Wisconsin
 312  Kambree Taylor            =  +2.96      199  |   +1.52  446 |   +1.44  372 |  +21.29  330 |  BYU
 313  Milan Brown               =  +2.96      320  |   +0.08 1435 |   +2.88   35 |  +15.12  509 |  Georgia
 314  Arisa Ihara               =  +2.93      276  |   +2.17  239 |   +0.76  794 |  +15.65  496 |  Richmond
 315  Nikki Kerstein            =  +2.93      157  |   +1.17  619 |   +1.76  246 |  +25.71  208 |  Wisconsin
 316  Amber Tretter             =  +2.92      196  |   +0.90  774 |   +2.02  159 |  +22.31  296 |  Miami (OH)
 317  Fliss Henderson           =  +2.92      273  |   +1.75  367 |   +1.17  508 |   +7.94  853 |  Columbia
 318  Zennia Thomas             =  +2.90      226  |   +2.35  196 |   +0.55 1001 |  +24.50  236 |  Rutgers
 319  Aneisha Scott             =  +2.89      321  |   +2.27  217 |   +0.63  922 |  +14.08  549 |  Richmond
 320  Katie Collins             =  +2.88      279  |   +2.65  139 |   +0.23 1316 |  +11.16  670 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Jana El Alfy              =  +2.88      118  |   +0.98  725 |   +1.90  195 |  +22.56  291 |  UConn
 322  Stailee Heard             =  +2.88      339  |   +2.33  201 |   +0.54 1006 |  +21.21  334 |  Oklahoma St.
 323  Lulu Twidale              =  +2.87      292  |   +1.76  363 |   +1.11  539 |  +20.04  362 |  California
 324  Ruby Perkins              =  +2.85      287  |   +1.04  693 |   +1.81  227 |  +20.05  361 |  California
 325  Katie Fiso                =  +2.85      407  |   +3.83   38 |   -0.99 2547 |  +13.63  568 |  Oregon
 326  Gigi Bower                =  +2.84      123  |   +1.54  440 |   +1.30  438 |  +13.94  554 |  Ohio
 327  Brynn McGaughy            =  +2.84      222  |   +2.04  271 |   +0.80  761 |  +25.17  222 |  Washington
 328  Rhyan Mogel               =  +2.84      217  |   +1.03  697 |   +1.81  228 |  +16.01  483 |  Portland
 329  Saniya Burks              =  +2.84      313  |   +1.68  398 |   +1.16  513 |  +22.22  298 |  Texas St.
 330  Rachel Thatcher           =  +2.83      296  |   +2.33  205 |   +0.50 1050 |  +10.93  679 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Samantha Voll             =  +2.83      157  |   +1.46  474 |   +1.36  414 |  +12.56  613 |  St. Thomas (MN)
 332  Nevaeh Foster             =  +2.82      276  |   +1.47  469 |   +1.35  418 |  +11.18  668 |  UIC
 333  Zoey Ward                 =  +2.82      343  |   +2.70  134 |   +0.12 1440 |  +13.19  585 |  DePaul
 334  Aga Makurat               =  +2.81      320  |   +1.84  333 |   +0.97  633 |  +16.49  465 |  Florida St.
 335  Tzoana Tampakou           =  +2.80      206  |   +0.87  799 |   +1.93  185 |  +18.16  413 |  Kansas St.
 336  Savannah Henderson        =  +2.80      254  |   +2.64  145 |   +0.16 1395 |  +19.53  372 |  Florida St.
 337  Ny'Ceara Pryor            =  +2.80      311  |   +1.68  399 |   +1.12  533 |  +14.74  518 |  St. John's (NY)
 338  Bree Robinson             =  +2.78      333  |   +0.55 1038 |   +2.22  115 |  +10.00  723 |  James Madison
 339  Kyndal Walker             =  +2.78      143  |   +1.45  481 |   +1.33  422 |   +6.41  951 |  Georgia Tech
 340  Saniyah Craig             =  +2.78      231  |   +1.88  314 |   +0.89  687 |  +12.00  637 |  Temple


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Tori Schlagel             =  +2.77      231  |   +1.22  597 |   +1.56  319 |  +11.80  646 |  South Dakota
 342  Lola Donez                =  +2.77      217  |   +0.80  851 |   +1.96  171 |  +16.11  479 |  Fresno St.
 343  Delaney Gibb              =  +2.77      297  |   +1.99  287 |   +0.78  777 |  +18.59  407 |  BYU
 344  Esmeralda Enriquez        =  +2.77      283  |   +2.05  268 |   +0.71  848 |  +23.21  273 |  Houston
 345  Grace McCallop            =  +2.76      198  |   +1.01  711 |   +1.75  251 |  +21.66  318 |  Arkansas
 346  Mafalda Monteiro          =  +2.74      174  |   +0.77  878 |   +1.97  169 |  +13.02  592 |  Bowling Green
 347  Mary Ashley Stevenson     =  +2.74      271  |   +0.98  723 |   +1.76  248 |   +9.34  774 |  Columbia
 348  Taylor Barnes             =  +2.73      289  |   +1.44  483 |   +1.29  443 |  +20.36  355 |  California
 349  Phoenix Stotijn           =  +2.73      259  |   +0.97  730 |   +1.75  253 |  +14.69  521 |  Auburn
 350  Jill Jekot                =  +2.72      200  |   +1.69  395 |   +1.04  584 |   +3.79 1165 |  Saint Joseph's


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Logan Nissley             =  +2.72      123  |   +1.71  380 |   +1.01  610 |  +29.66  124 |  Nebraska
 352  Camdyn Nelson             =  +2.72      337  |   +2.41  181 |   +0.31 1246 |   +6.31  959 |  Northwestern
 353  Aurora Sørbye             =  +2.71      287  |   +2.46  176 |   +0.26 1297 |  +13.68  566 |  Wake Forest
 354  Jhai Johnson              =  +2.70      164  |   +1.13  644 |   +1.57  315 |  +30.08  111 |  Vanderbilt
 355  Zawadi Ogot               =  +2.69      183  |   +0.95  745 |   +1.74  260 |  +17.54  434 |  Fresno St.
 356  Maysen Hill               =  +2.69      240  |   +2.09  260 |   +0.60  953 |  +28.60  141 |  Pittsburgh
 357  Ines Goryanova            =  +2.68      153  |   +1.87  319 |   +0.80  762 |  +34.61   61 |  Baylor
 358  Amiya Joyner              =  +2.67      179  |   +2.09  257 |   +0.57  979 |  +30.87  101 |  Louisville
 359  Halle Vice                =  +2.66       97  |   +1.26  579 |   +1.40  391 |  +25.94  200 |  Marquette
 360  Kassie Ingram             =  +2.66      234  |   +0.72  906 |   +1.94  184 |   +7.48  886 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Kennedy Simpson           =  +2.66      145  |   +1.50  451 |   +1.16  512 |  +29.55  128 |  Tulane
 362  Reychel Douglas           =  +2.66      142  |   +0.94  750 |   +1.72  270 |  +22.74  288 |  Rice
 363  Ellie Brueggemann         =  +2.66      174  |   +3.16   86 |   -0.50 2109 |  +24.22  246 |  Oklahoma St.
 364  Bralyah Miller            =  +2.64       92  |   +2.01  279 |   +0.63  918 |  +21.30  329 |  North Texas
 365  Addison Deal              =  +2.63      275  |   +3.27   72 |   -0.63 2235 |  +15.87  486 |  Wisconsin
 366  Madison Morson            =  +2.63      155  |   +1.17  618 |   +1.46  367 |  +24.87  228 |  Arizona St.
 367  LA Sneed                  =  +2.62      206  |   +2.72  132 |   -0.09 1674 |  +26.98  170 |  Oklahoma St.
 368  Johnea Donahue            =  +2.62      275  |   +2.63  146 |   -0.01 1588 |  +10.03  722 |  Georgetown
 369  Shailyn Pinkney           =  +2.62       93  |   +0.88  793 |   +1.75  257 |  +17.88  422 |  Seton Hall
 370  Mary-Anna Asare           =  +2.61      324  |   +2.11  254 |   +0.50 1047 |   +9.68  750 |  Virginia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Aaliyah Roberson          =  +2.61      277  |   +2.50  168 |   +0.11 1447 |  +26.31  194 |  Alabama
 372  Dakota Howard             =  +2.61      220  |   +0.45 1114 |   +2.16  124 |  +17.71  428 |  Georgia
 373  Charnelle Hoof            =  +2.61      232  |   +0.51 1073 |   +2.10  133 |   +4.80 1084 |  Nicholls
 374  Maggie Mendelson          =  +2.60      212  |   -0.18 1684 |   +2.78   44 |   +9.87  731 |  Pepperdine
 375  Lainey Spear              =  +2.60      180  |   +1.64  411 |   +0.96  636 |  +17.41  437 |  Portland
 376  Mataya Gayle              =  +2.60      272  |   +2.54  162 |   +0.05 1509 |  +10.48  700 |  Penn
 377  Aliyahna Morris           =  +2.60      261  |   +1.71  378 |   +0.88  693 |   +5.07 1058 |  Arizona
 378  Savannah Catalon          =  +2.59      350  |   +0.50 1081 |   +2.09  136 |   +2.49 1258 |  Seton Hall
 379  Evalyse Cole              =  +2.58      259  |   +0.52 1066 |   +2.06  144 |   +5.21 1045 |  Toledo
 380  Niamya Holloway           =  +2.58      209  |   +0.17 1351 |   +2.41   81 |   +8.90  803 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Brooke Coffey             =  +2.58      103  |   +0.48 1094 |   +2.10  134 |  +41.71   25 |  Alabama
 382  Blessing Adebanjo         =  +2.58      173  |   +0.18 1347 |   +2.40   82 |  +19.86  365 |  Georgia
 383  Maya Hernandez            =  +2.57      210  |   +1.48  465 |   +1.09  554 |  +17.37  438 |  LMU (CA)
 384  Ahrray Young              =  +2.57      201  |   +0.84  822 |   +1.73  268 |   +9.63  757 |  UC Irvine
 385  Mia Moore                 =  +2.57      317  |   +1.05  685 |   +1.52  339 |  +17.19  444 |  Clemson
 386  Candy Edokpaigbe          =  +2.56      277  |   +1.16  625 |   +1.40  394 |  +12.32  625 |  San Francisco
 387  Ky'She Lunan              =  +2.56      277  |   +1.00  714 |   +1.56  320 |  +13.91  557 |  NC State
 388  Mariam Traore             =  +2.55      107  |   +2.00  283 |   +0.55 1000 |  +27.99  150 |  BYU
 389  Khady Leye                =  +2.54      267  |   +3.40   65 |   -0.86 2441 |  +11.42  656 |  NC State
 390  Kaniya Boyd               =  +2.54      277  |   +0.89  780 |   +1.65  286 |  +14.81  516 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Ines Noguero              =  +2.54      241  |   +1.71  384 |   +0.83  746 |   +7.76  866 |  Georgia Tech
 392  Sydney Benally            =  +2.54      264  |   +1.29  562 |   +1.24  459 |  +18.91  397 |  BYU
 393  Lauren Olsen              =  +2.54      259  |   +2.47  172 |   +0.06 1498 |  +11.06  675 |  California Baptist
 394  Bonnie Deas               =  +2.54      186  |   +0.57 1022 |   +1.96  172 |  +21.25  333 |  UCLA
 395  Zoe Best                  =  +2.52      238  |   +0.97  731 |   +1.55  324 |   +4.92 1069 |  Charlotte
 396  Rhema Collins             =  +2.51      193  |   +1.73  373 |   +0.78  779 |  +16.07  480 |  Texas Tech
 397  Callin Hake               =  +2.51      263  |   +0.92  758 |   +1.59  311 |  +20.94  339 |  Oklahoma St.
 398  Gracie Grzesk             =  +2.51      175  |   +2.78  120 |   -0.28 1882 |  +10.29  712 |  Green Bay
 399  Josephine Fontana         =  +2.51      239  |   +1.71  379 |   +0.80  763 |  +16.31  471 |  Richmond
 400  Zoe Borter                =  +2.50      213  |   +0.75  889 |   +1.75  254 |  +12.80  603 |  UC Santa Barbara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Tiara Thompson            =  +2.50      154  |   +0.24 1287 |   +2.26  105 |  +17.83  424 |  UNCW
 402  Sophie Glancey            =  +2.49      276  |   +2.71  133 |   -0.22 1829 |   +9.85  735 |  Santa Clara
 403  Alancia Ramsey            =  +2.49      251  |   +1.71  385 |   +0.78  774 |  +25.50  215 |  Pittsburgh
 404  Kimora Fields             =  +2.48      166  |   +1.35  531 |   +1.13  528 |  +24.23  244 |  Clemson
 405  LaNae' Corbett            =  +2.46      200  |   +0.05 1465 |   +2.41   79 |   +8.99  798 |  Elon
 406  Stefanie Ingram           =  +2.46      337  |   +1.86  328 |   +0.60  952 |  +12.01  636 |  South Fla.
 407  Madison O'Connor          =  +2.45      104  |   +0.57 1025 |   +1.88  204 |  +11.60  652 |  Montana St.
 408  Emilee Skinner            =  +2.45      163  |   +1.16  626 |   +1.29  445 |  +17.28  440 |  Duke
 409  Talexa Weeter             =  +2.45      152  |   +0.47 1102 |   +1.97  168 |  +27.48  161 |  Oklahoma St.
 410  Johanna Potter            =  +2.44      167  |   +0.33 1203 |   +2.11  130 |  +11.50  654 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Asha Sra                  =  +2.44      145  |   +0.01 1498 |   +2.43   76 |  +24.81  229 |  Tulane
 412  Laniah Wills              =  +2.44      165  |   +2.65  141 |   -0.21 1815 |  +26.23  196 |  Butler
 413  Kierra Morrow             =  +2.44      200  |   +0.36 1189 |   +2.08  141 |   +6.75  931 |  Elon
 414  Jadyn Donovan             =  +2.43       95  |   +0.54 1044 |   +1.89  199 |  +25.56  213 |  Duke
 415  Grace Ezebilo             =  +2.43      338  |   +0.65  970 |   +1.78  239 |   +9.37  771 |  SMU
 416  Natasa Tausova            =  +2.43      148  |   +2.00  282 |   +0.43 1123 |  +18.10  415 |  San Francisco
 417  Logyn Greer               =  +2.43      229  |   +1.10  657 |   +1.33  424 |  +16.05  481 |  Colorado
 418  Sa'Myah Smith             =  +2.43      230  |   +1.68  400 |   +0.75  814 |  +22.98  282 |  Oklahoma
 419  Kendall Bennett           =  +2.41      360  |   +1.50  450 |   +0.91  676 |   +3.06 1214 |  Binghamton
 420  Bella Flemings            =  +2.41      193  |   +1.45  476 |   +0.95  643 |  +15.82  487 |  Duke


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Martina Anyango           =  +2.40      194  |   +1.69  389 |   +0.71  849 |  +17.10  447 |  Texas Tech
 422  Alisha Peavy              =  +2.40      229  |   +0.87  797 |   +1.53  333 |  +18.75  403 |  Tulsa
 423  Pania Davis               =  +2.40      103  |   +1.80  342 |   +0.59  961 |  +31.93   89 |  Southern California
 424  Mary Carter               =  +2.39      329  |   +1.55  439 |   +0.85  732 |  +10.20  715 |  Wake Forest
 425  Tiffany Barbosa           =  +2.38      113  |   +2.03  274 |   +0.35 1196 |  +22.40  295 |  Portland
 426  Breona Hurd               =  +2.38      257  |   +1.80  343 |   +0.58  975 |  +10.21  714 |  Virginia
 427  Leia Edwards              =  +2.37      180  |   +1.84  332 |   +0.52 1029 |   +6.35  956 |  Lehigh
 428  Martina Borrellas         =  +2.36      200  |   +1.82  336 |   +0.54 1015 |  +11.96  641 |  Rhode Island
 429  Emily Fisher              =  +2.36      142  |   +0.51 1070 |   +1.85  214 |  +28.56  144 |  Nebraska
 430  Adaline Sheplee           =  +2.36      261  |   +2.19  231 |   +0.17 1386 |  +14.41  534 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Addy Brown                =  +2.35      206  |   +1.31  552 |   +1.04  582 |  +19.09  391 |  UCLA
 432  Taya Ellis                =  +2.35      194  |   +0.59 1009 |   +1.75  250 |  +25.42  218 |  Butler
 433  Maya Anderson             =  +2.34      102  |   +0.28 1258 |   +2.06  146 |  +30.04  115 |  Ole Miss
 434  Jasmine Brown-Hagger      =  +2.34      151  |   +2.61  152 |   -0.27 1869 |  +30.31  109 |  Illinois
 435  Jordan Hunter             =  +2.34      239  |   +1.29  566 |   +1.05  576 |   +7.30  899 |  Memphis
 436  Maggie Warpus             =  +2.34      169  |   +0.61  998 |   +1.73  267 |  +10.68  691 |  Oregon St.
 437  Adeang Ring               =  +2.33      158  |   +1.21  599 |   +1.12  534 |  +14.37  537 |  Virginia
 438  Tanja Valancic            =  +2.33      248  |   +1.06  680 |   +1.27  449 |   +0.63 1413 |  Washington St.
 439  Riley Makalusky           =  +2.33      153  |   +1.48  467 |   +0.85  731 |  +22.62  289 |  Tennessee
 440  Daniela López             =  +2.32      228  |   +0.59 1011 |   +1.73  265 |   +7.15  911 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Karina Bystry             =  +2.32      202  |   +1.16  627 |   +1.16  510 |  +24.02  249 |  Butler
 442  Kamora Pruitt             =  +2.32      184  |   +0.81  846 |   +1.51  343 |  +12.41  620 |  NC State
 443  Kylee Fox                 =  +2.32      249  |   +2.83  117 |   -0.51 2121 |  +10.62  696 |  Santa Clara
 444  Jailyn Banks              =  +2.32      231  |   +0.24 1288 |   +2.08  143 |  +14.42  533 |  Georgia
 445  Payton Hull               =  +2.32      210  |   +1.26  578 |   +1.05  572 |  +14.85  514 |  Abilene Christian
 446  Morgan Stewart            =  +2.32      279  |   +1.85  331 |   +0.47 1090 |  +17.22  443 |  Florida St.
 447  Ariyana Cradle            =  +2.31      179  |   +0.90  775 |   +1.41  386 |  +26.87  176 |  Louisville
 448  Amayah Garcia             =  +2.31      177  |   +1.94  299 |   +0.37 1176 |  +23.49  260 |  Washington
 449  Albina Syla               =  +2.31      192  |   +1.45  480 |   +0.86  714 |  +23.07  277 |  California
 450  Natassja Kolff            =  +2.31       78  |   +0.79  864 |   +1.52  338 |  +37.42   46 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Tayla Thomas              =  +2.31      170  |   +1.90  307 |   +0.40 1145 |  +21.38  326 |  Minnesota
 452  Raina Tomasicka           =  +2.30      240  |   +0.39 1161 |   +1.92  190 |  +12.78  605 |  New Mexico St.
 453  Alyssa Sand               =  +2.30      183  |   +0.98  724 |   +1.32  429 |   +9.26  783 |  St. Thomas (MN)
 454  Alana Reddy               =  +2.30      179  |   +0.64  977 |   +1.65  285 |   +7.38  893 |  Lehigh
 455  Maia Jones                =  +2.29      250  |   +3.21   82 |   -0.91 2494 |  +10.22  713 |  Santa Clara
 456  Dani Carnegie             =  +2.29      271  |   +1.38  520 |   +0.92  671 |  +18.79  400 |  Iowa
 457  Mikaia Litza              =  +2.29      359  |   +2.29  212 |   +0.00 1571 |  +12.34  624 |  DePaul
 458  Kayla Nelms               =  +2.28      163  |   +2.41  184 |   -0.12 1718 |  +29.50  129 |  Baylor
 459  Clarence Djuela           =  +2.28       79  |   +0.66  961 |   +1.62  294 |  +28.16  147 |  Georgetown
 460  Meadow Roland             =  +2.28      248  |   +1.28  571 |   +1.00  614 |   +2.54 1254 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Jaliya Davis              =  +2.27      296  |   +1.72  376 |   +0.56  994 |  +11.29  662 |  Kansas
 462  Kelsey Joens              =  +2.27      244  |   +0.85  817 |   +1.43  380 |   +2.17 1281 |  Villanova
 463  Crystal Henderson         =  +2.27      329  |   +1.57  432 |   +0.70  859 |  +20.72  342 |  Texas St.
 464  Tabitha Betson            =  +2.27      183  |   +1.28  573 |   +1.00  618 |  +28.22  146 |  Michigan St.
 465  Delanie Hill              =  +2.27      246  |   +2.11  253 |   +0.16 1396 |  +10.86  684 |  Rhode Island
 466  Gracie Merkle             =  +2.27      177  |   +1.41  496 |   +0.86  715 |  +21.04  338 |  Minnesota
 467  Dyani Ananiev             =  +2.27      196  |   +1.21  600 |   +1.06  567 |  +13.36  578 |  Portland
 468  Evelina Otto              =  +2.26      158  |   +1.78  351 |   +0.48 1075 |  +19.29  384 |  Utah
 469  Saniyah King              =  +2.25      231  |   -0.40 1904 |   +2.65   56 |   +4.71 1090 |  Seton Hall
 470  Olivia Tucker             =  +2.25       93  |   +1.34  545 |   +0.91  673 |  +27.67  155 |  St. John's (NY)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Jillian Huerter           =  +2.25      217  |   +1.82  337 |   +0.43 1127 |   +7.74  868 |  Fairfield
 472  Gabby Spink               =  +2.24      183  |   +0.49 1086 |   +1.75  255 |  +13.05  589 |  Saint Louis
 473  Brooke Moore              =  +2.24      134  |   +0.78  870 |   +1.46  366 |  +22.74  287 |  St. John's (NY)
 474  Leah Brooks               =  +2.24      144  |   +0.43 1131 |   +1.81  225 |  +32.67   82 |  Alabama
 475  Lilly Williams            =  +2.24      104  |   +1.55  438 |   +0.69  869 |  +31.35   98 |  Michigan St.
 476  Skylar Forbes             =  +2.24      286  |   +1.69  391 |   +0.55  998 |  +15.03  510 |  West Virginia
 477  Jaylah Lampley            =  +2.24      327  |   +1.37  526 |   +0.87  706 |  +19.46  379 |  Rutgers
 478  Yu Han Lin                =  +2.23      267  |   +1.62  421 |   +0.61  939 |   +3.46 1192 |  Marquette
 479  Mekhia Chase              =  +2.22      239  |   +1.77  356 |   +0.45 1106 |  +13.92  556 |  Fresno St.
 480  Peyton Gerdes             =  +2.22      308  |   +0.93  753 |   +1.29  441 |  +11.68  649 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Jordan Speiser            =  +2.22      286  |   +1.13  643 |   +1.08  557 |  +19.17  389 |  Oklahoma
 482  Olivia Anderson           =  +2.21      116  |   +0.62  993 |   +1.59  309 |  +17.79  425 |  UC Santa Barbara
 483  Aryss Macktoon            =  +2.21      158  |   +0.78  873 |   +1.43  379 |  +22.52  292 |  Mississippi St.
 484  Aubrey Beckham            =  +2.21      243  |   +0.13 1384 |   +2.08  142 |  +17.26  442 |  Georgia
 485  Sophie Swanson            =  +2.21      304  |   +2.36  193 |   -0.16 1756 |   +4.31 1121 |  Dayton
 486  Averie Lower              =  +2.21      152  |   +1.31  551 |   +0.89  688 |  +25.68  209 |  Arizona St.
 487  Olivia Hamlin             =  +2.20      302  |   +2.33  203 |   -0.13 1724 |  +17.05  449 |  BYU
 488  Ana Pinheiro              =  +2.20      195  |   +1.41  493 |   +0.79  767 |  +16.87  454 |  Idaho
 489  Sharni Reisinger          =  +2.20      191  |   +0.12 1397 |   +2.08  138 |  +12.58  612 |  Davidson
 490  Ja'Quoia Jones-Brown      =  +2.20      182  |   +1.21  602 |   +1.00  617 |  +14.62  524 |  James Madison


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Natalia Chavez            =  +2.20      117  |   +1.59  427 |   +0.61  945 |  +18.16  412 |  Abilene Christian
 492  Kaelyn Hamilton           =  +2.20      220  |   +1.89  311 |   +0.31 1247 |  +22.24  297 |  Houston
 493  Allie Turner              =  +2.19      325  |   +0.79  868 |   +1.41  389 |   +7.61  880 |  Gonzaga
 494  Thalia Shepard            =  +2.19      229  |   -0.01 1525 |   +2.20  117 |   +1.96 1301 |  Towson
 495  Leah Harmon               =  +2.19      209  |   +1.47  472 |   +0.72  840 |  +19.92  364 |  Minnesota
 496  Doneelah Washington       =  +2.18      212  |   +0.91  766 |   +1.27  451 |  +21.76  316 |  Ole Miss
 497  Dora Toman                =  +2.18      223  |   +1.15  635 |   +1.03  591 |  +17.95  421 |  Tulsa
 498  Danielle Osho             =  +2.18      263  |   +1.06  679 |   +1.12  536 |  +12.36  623 |  Auburn
 499  Emily McElmurry           =  +2.18      200  |   +1.59  426 |   +0.58  966 |   +6.19  972 |  Eastern Wash.
 500  Alicia Newell             =  +2.18      282  |   +1.39  509 |   +0.79  773 |   +3.82 1163 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Inia Jones                =  +2.17      261  |   +2.26  220 |   -0.08 1652 |   +5.08 1057 |  Bradley
 502  Khyala Ngodu              =  +2.17      237  |   +0.56 1033 |   +1.61  298 |  +15.69  493 |  West Virginia
 503  Kailyn Fields             =  +2.17      233  |   +1.08  671 |   +1.10  549 |   +4.30 1123 |  Radford
 504  Hila Karsh                =  +2.17      157  |   +1.49  458 |   +0.68  877 |  +12.62  610 |  Xavier
 505  Jordin Blackmon           =  +2.16      235  |   +0.98  727 |   +1.18  494 |  +17.60  431 |  Rice
 506  Clare Coyle               =  +2.15      291  |   +0.73  899 |   +1.42  381 |   +8.94  799 |  Furman
 507  Anya McKenzie             =  +2.15      131  |   +1.41  491 |   +0.74  821 |  +17.27  441 |  New Hampshire
 508  Addison Harris            =  +2.15      136  |   -0.47 1981 |   +2.62   60 |   +5.89  991 |  Montana St.
 509  Caliyah DeVillasee        =  +2.14      326  |   +1.50  455 |   +0.65  901 |   +6.35  957 |  Cincinnati
 510  Ashanti Fox               =  +2.14      295  |   +1.58  429 |   +0.56  993 |   +3.86 1161 |  Elon


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  EJ Bender                 =  +2.14      137  |   +2.05  269 |   +0.09 1468 |   +6.18  973 |  Villanova
 512  Vittoria Blasigh          =  +2.13      423  |   +1.93  303 |   +0.20 1357 |   +9.06  795 |  UCF
 513  Marya Boiko               =  +2.12       90  |   +0.75  890 |   +1.38  400 |  +31.59   95 |  Maryland
 514  Kate Clarke               =  +2.12      343  |   +1.39  514 |   +0.74  824 |  +12.81  602 |  DePaul
 515  Destiny Agubata           =  +2.12      276  |   +2.34  199 |   -0.22 1831 |   +8.13  837 |  Georgetown
 516  Nylah Wilson              =  +2.12      151  |   +0.91  773 |   +1.21  476 |  +18.99  394 |  West Virginia
 517  Rylee Little              =  +2.12      189  |   +1.40  500 |   +0.72  841 |  +20.94  340 |  Utah
 518  Victoria Flores           =  +2.12       77  |   +0.50 1077 |   +1.62  296 |  +22.02  306 |  Rice
 519  Laura Vilcinskas          =  +2.12      119  |   +1.63  415 |   +0.49 1061 |  +35.39   55 |  TCU
 520  Hailey Adams              =  +2.11      330  |   -0.09 1592 |   +2.20  118 |  +14.04  550 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Rachael Okokoh            =  +2.11      142  |   -0.24 1730 |   +2.34   88 |  +25.78  204 |  Ole Miss
 522  Raegan McCowan            =  +2.11      317  |   +2.19  232 |   -0.08 1658 |  +19.33  381 |  Houston
 523  Latazia Williamson        =  +2.10      205  |   +1.11  648 |   +0.99  619 |  +11.32  661 |  South Dakota
 524  Emma Troxell              =  +2.10      140  |   +1.17  617 |   +0.93  662 |  +17.10  446 |  Abilene Christian
 525  Jaeden Pratt              =  +2.10      198  |   +1.27  574 |   +0.83  750 |  +19.50  374 |  Illinois St.
 526  Shayla Smith              =  +2.10      242  |   +0.95  743 |   +1.14  521 |  +10.06  721 |  Temple
 527  Marley Washenitz          =  +2.10      194  |   +1.96  295 |   +0.14 1418 |   +4.70 1092 |  UNLV
 528  Safi Kolliegbo            =  +2.09      253  |   +1.34  541 |   +0.75  810 |   +3.61 1185 |  Delaware
 529  Kaleo Anderson            =  +2.09      172  |   +0.21 1312 |   +1.88  207 |  +20.47  353 |  Virginia Tech
 530  Riley Weiss               =  +2.09      341  |   +2.03  272 |   +0.06 1504 |   +6.48  946 |  Columbia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Taliyah Logwood           =  +2.08      151  |   +1.86  325 |   +0.22 1334 |  +13.76  563 |  Temple
 532  Jamison Philip            =  +2.08      121  |   +0.47 1104 |   +1.61  300 |   +9.24  784 |  Montana St.
 533  Natalie Wetzel            =  +2.07      170  |   +1.55  437 |   +0.51 1042 |  +26.49  189 |  Miami (FL)
 534  Zania Socka-Nguemen       =  +2.06      237  |   +1.05  684 |   +1.01  607 |  +19.51  373 |  Indiana
 535  Jalynn Bristow            =  +2.06      310  |   +0.11 1406 |   +1.95  178 |  +12.89  599 |  Texas Tech
 536  Aniah Alexis              =  +2.06      317  |   +0.58 1019 |   +1.48  357 |  +14.47  529 |  Rice
 537  Alexa Kinas               =  +2.05      291  |   +0.38 1171 |   +1.68  279 |  +17.04  452 |  Tulsa
 538  Ann Zachariah             =  +2.04      226  |   +1.45  478 |   +0.59  962 |  +13.06  588 |  VCU
 539  Carleigh Wenzel           =  +2.04      197  |   +0.86  806 |   +1.18  492 |  +23.61  258 |  Virginia Tech
 540  Journee Hampton           =  +2.04      211  |   +1.12  645 |   +0.92  669 |   +6.32  958 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Jasmine Bascoe            =  +2.04      370  |   +2.22  226 |   -0.19 1792 |   +0.87 1390 |  Villanova
 542  Alyssa Latham             =  +2.04      193  |   +1.32  550 |   +0.72  844 |  +18.29  411 |  Virginia Tech
 543  Sydney Bass               =  +2.03      175  |   +0.66  954 |   +1.37  404 |   +9.99  724 |  Loyola Maryland
 544  Kristina Ouimette         =  +2.03      221  |   +2.15  240 |   -0.12 1709 |   +5.80 1001 |  Green Bay
 545  Bri Robinson              =  +2.03      166  |   +1.27  577 |   +0.76  795 |  +15.15  507 |  South Dakota
 546  Jenessa Cotton            =  +2.03      121  |   +0.24 1291 |   +1.79  236 |  +16.30  473 |  Sacramento St.
 547  Lili Krasovec             =  +2.03      254  |   +0.12 1396 |   +1.91  193 |  +23.87  252 |  Butler
 548  Libby Hutton              =  +2.03      238  |   +2.47  173 |   -0.44 2062 |   +7.05  918 |  Boise St.
 549  Brilee Price              =  +2.02      125  |   +0.79  867 |   +1.24  462 |  +17.04  450 |  Austin Peay
 550  Lauren Johnson            =  +2.02      200  |   -0.00 1515 |   +2.03  155 |   +4.92 1070 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Grace Kingery             =  +2.02      329  |   +0.92  759 |   +1.10  546 |   -4.71 1851 |  Ball St.
 552  Divine Dibula             =  +2.02      252  |   +1.37  523 |   +0.64  904 |   +9.74  742 |  Monmouth
 553  Alexia Bujold             =  +2.01      269  |   +0.86  810 |   +1.15  514 |   +6.30  960 |  UAlbany
 554  Adora Nwude               =  +2.01      178  |   +0.47 1099 |   +1.54  329 |  +13.01  593 |  Wake Forest
 555  Tutu Clayton              =  +2.00      295  |   +1.07  672 |   +0.93  661 |   +9.34  773 |  UIC
 556  Heidi Williams            =  +2.00      260  |   +1.15  636 |   +0.86  719 |   +8.92  800 |  UMBC
 557  Rachel Wirts              =  +2.00       81  |   +0.48 1092 |   +1.52  340 |  +13.07  587 |  Villanova
 558  Natalya Hodge             =  +1.99      220  |   +0.45 1118 |   +1.55  326 |  +15.34  503 |  Missouri
 559  Clare Valentine           =  +1.99      245  |   +0.38 1164 |   +1.61  301 |   +7.30  900 |  Idaho St.
 560  Jamisyn Stinson           =  +1.98      205  |   +1.78  348 |   +0.20 1358 |   +4.14 1138 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Brooklynn Haywood         =  +1.98      249  |   +1.82  339 |   +0.17 1388 |  +13.98  551 |  Oregon
 562  Tootie Lockett            =  +1.98      228  |   +1.07  675 |   +0.91  677 |  +18.06  416 |  Mississippi St.
 563  Kejia Ran                 =  +1.98      181  |   +0.28 1254 |   +1.69  276 |  +12.69  608 |  Xavier
 564  Ally Sweeney              =  +1.98      346  |   +2.18  235 |   -0.20 1798 |  +11.78  647 |  Richmond
 565  Dasha Biriuk              =  +1.97       79  |   +0.99  716 |   +0.98  625 |  +18.71  405 |  Grand Canyon
 566  Knisha Godfrey            =  +1.97      153  |   +0.77  881 |   +1.21  481 |  +26.65  184 |  Ole Miss
 567  Addison Carr              =  +1.97      118  |   +1.05  689 |   +0.92  668 |  +26.84  179 |  Texas St.
 568  Laura Williams            =  +1.97      137  |   +0.50 1079 |   +1.47  363 |  +22.89  284 |  Southern California
 569  Jordan Marshall           =  +1.97      226  |   +0.33 1212 |   +1.64  288 |  +14.19  543 |  Louisiana Tech
 570  Kinley Asp                =  +1.97      311  |   +1.47  470 |   +0.50 1055 |   +2.85 1227 |  Marquette


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Koko Akridge              =  +1.96      281  |   -0.10 1601 |   +2.06  145 |  +10.10  718 |  Sacramento St.
 572  Brooke Zartman            =  +1.96      137  |   -0.09 1596 |   +2.06  150 |  +23.17  276 |  Miami (OH)
 573  Maya Foz                  =  +1.96      208  |   +0.99  719 |   +0.97  629 |   +7.57  881 |  Grand Canyon
 574  Kaylah Turner             =  +1.96      236  |   +2.46  175 |   -0.50 2107 |   +9.17  787 |  Temple
 575  Aina Cargol               =  +1.96      288  |   +0.52 1065 |   +1.44  375 |  +11.33  660 |  San Francisco
 576  Carmen Richardson         =  +1.95      176  |   -1.19 2585 |   +3.14   19 |   +6.69  937 |  ETSU
 577  Sylvie Jackson            =  +1.95       87  |   +0.09 1421 |   +1.85  213 |  +19.08  392 |  Davidson
 578  Allison Heathcock         =  +1.95      257  |   +0.12 1398 |   +1.83  220 |   +5.39 1028 |  Creighton
 579  Marley Bell               =  +1.94      129  |   +1.78  353 |   +0.17 1385 |   +9.42  768 |  Bethune-Cookman
 580  Ashley Knox               =  +1.94       88  |   +1.54  441 |   +0.41 1142 |  +21.27  331 |  Auburn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Tateyoina Harris          =  +1.94      204  |   +1.35  534 |   +0.59  959 |   +4.83 1081 |  Coastal Carolina
 582  Kendall Puryear           =  +1.94      276  |   +0.74  894 |   +1.20  485 |  +10.13  717 |  South Fla.
 583  Lani Smallwood            =  +1.93      115  |   +0.69  935 |   +1.24  461 |  +25.33  219 |  Mississippi St.
 584  Kyiah Prestridge          =  +1.93      214  |   +1.62  418 |   +0.31 1239 |  +16.15  478 |  Arkansas
 585  Brianna McDermott         =  +1.92      173  |   +1.41  495 |   +0.51 1040 |   +3.60 1187 |  Holy Cross
 586  Lily Zeinstra             =  +1.92      280  |   +1.48  468 |   +0.44 1117 |   -0.39 1498 |  FGCU
 587  Cyanne Coe                =  +1.92      205  |   +0.55 1037 |   +1.37  408 |   +8.47  820 |  Fairfield
 588  London Weaver             =  +1.91      153  |   +0.31 1229 |   +1.59  307 |  +15.68  495 |  Chattanooga
 589  Kate Hollifield           =  +1.90      218  |   +0.96  742 |   +0.95  645 |  +12.94  595 |  Western Caro.
 590  Savi Mi                   =  +1.90      157  |   +1.34  546 |   +0.57  983 |  +14.19  544 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Jianna Morris             =  +1.90      305  |   +1.88  316 |   +0.02 1549 |  +12.70  607 |  Arkansas
 592  Channah Gannon            =  +1.90      148  |   +0.23 1298 |   +1.67  282 |   -3.29 1726 |  Southern Ind.
 593  Gianna Smith              =  +1.90       85  |   +1.07  676 |   +0.83  749 |  +22.12  303 |  Colorado St.
 594  Grace Mbugua              =  +1.89      109  |   +0.65  972 |   +1.24  463 |  +33.28   74 |  Louisville
 595  Yasmeen Schmidt           =  +1.89      134  |   +1.32  549 |   +0.57  984 |  +12.14  630 |  Grand Canyon
 596  Mariah Clayton            =  +1.89      212  |   +1.44  484 |   +0.45 1110 |  +13.36  580 |  Southern Miss.
 597  Emilie Bessell            =  +1.88      205  |   +0.88  791 |   +1.01  612 |  +10.43  706 |  Davidson
 598  Abigail Wright            =  +1.88      349  |   +1.01  708 |   +0.87  705 |   +5.09 1056 |  Harvard
 599  Taylor Wilson             =  +1.88      263  |   +0.66  956 |   +1.22  473 |   +4.95 1067 |  Army West Point
 600  Louann Battiston          =  +1.88      340  |   +0.07 1442 |   +1.81  224 |  +13.49  573 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Leah Philpotts            =  +1.88      162  |   -0.58 2079 |   +2.46   69 |  +10.64  694 |  Stony Brook
 602  MacKenzie Givens          =  +1.88      237  |   +1.79  346 |   +0.09 1470 |   +4.71 1089 |  Marquette
 603  Isi Etute                 =  +1.88      179  |   +1.27  576 |   +0.61  942 |  +25.07  225 |  Texas
 604  Nyadieng Yiech            =  +1.88      273  |   +1.16  623 |   +0.71  847 |   +6.13  976 |  Grand Canyon
 605  Gabby Grantham-Medley     =  +1.87      227  |   +2.28  214 |   -0.41 2021 |   +9.53  760 |  Duquesne
 606  Emma Broliron             =  +1.87      125  |   +0.43 1133 |   +1.44  376 |  +24.33  242 |  Michigan St.
 607  Ja'Kyah Smith             =  +1.87      224  |   +0.69  936 |   +1.18  499 |  +20.55  352 |  Tulane
 608  Breanna Williams          =  +1.86      150  |   +1.97  292 |   -0.11 1696 |   +9.52  761 |  Arizona
 609  Alyssa Ervin              =  +1.86      304  |   +1.39  510 |   +0.47 1087 |   +8.67  811 |  Furman
 610  GiGi Battle               =  +1.85      132  |   +1.96  296 |   -0.10 1687 |  +23.36  263 |  Indiana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Kinley Lewis              =  +1.85      145  |   +0.25 1280 |   +1.60  305 |  +12.79  604 |  James Madison
 612  Julianna LaMendola        =  +1.85      231  |   +1.49  462 |   +0.36 1186 |  +16.03  482 |  Miami (OH)
 613  Tyreona Sibley            =  +1.85      187  |   +1.28  570 |   +0.57  981 |  +17.04  451 |  Georgia
 614  Emma Risch                =  +1.84      228  |   +1.68  397 |   +0.16 1397 |  +14.57  525 |  Florida St.
 615  Lauryn Madsen             =  +1.84      204  |   +0.82  838 |   +1.02  598 |   +6.37  955 |  UC Irvine
 616  Myanna Hatchette          =  +1.84      300  |   +0.74  892 |   +1.10  550 |   +4.88 1071 |  Siena
 617  Aniah Smith               =  +1.84      152  |   +2.03  273 |   -0.19 1791 |   +4.73 1087 |  Jacksonville
 618  Queen Ikhiuwu             =  +1.84      140  |   +0.14 1379 |   +1.70  273 |  +14.44  532 |  Rhode Island
 619  Nyla Brooks               =  +1.84      331  |   +2.18  234 |   -0.35 1969 |   +7.61  879 |  North Carolina
 620  Rebecca Donnelly          =  +1.84      249  |   +2.01  280 |   -0.18 1774 |   +4.67 1095 |  UC Davis


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Ella Weaver               =  +1.84      282  |   +0.44 1128 |   +1.40  392 |   +3.63 1183 |  Toledo
 622  Florence Dallow           =  +1.83      143  |   +0.53 1059 |   +1.30  436 |  +17.84  423 |  Portland
 623  Halli Poock               =  +1.83      326  |   +2.91  109 |   -1.08 2612 |   +9.04  796 |  Murray St.
 624  Asani Ceaser              =  +1.83      204  |   +1.34  540 |   +0.49 1069 |   +6.08  979 |  Harvard
 625  Amaya Stewart             =  +1.82      196  |   +1.71  382 |   +0.12 1441 |  +10.56  699 |  Rhode Island
 626  Ksenija Scepanovic        =  +1.82      270  |   +0.61  996 |   +1.21  475 |   +3.95 1153 |  Seton Hall
 627  Abbey Schreacke           =  +1.82      153  |   +1.67  403 |   +0.15 1410 |  +15.43  502 |  Missouri
 628  Reniya Kelly              =  +1.81      272  |   +1.56  434 |   +0.25 1299 |   +7.35  897 |  North Carolina
 629  Olivia Jones              =  +1.81      267  |   +1.28  572 |   +0.54 1016 |  +22.05  305 |  Vanderbilt
 630  Dymonique Maxie           =  +1.81      179  |   +1.05  690 |   +0.76  796 |   +7.91  855 |  UC San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Ja'naya Meyers            =  +1.80      147  |   +1.39  508 |   +0.41 1138 |  -11.68 2326 |  Morgan St.
 632  Trynce Taylor             =  +1.80      171  |   -0.74 2232 |   +2.54   63 |  +13.81  562 |  James Madison
 633  Riley Grohman             =  +1.80      156  |   +1.11  652 |   +0.69  866 |  +13.10  586 |  Abilene Christian
 634  Molly Lavin               =  +1.79      197  |   +1.02  703 |   +0.78  783 |   +5.87  993 |  Drexel
 635  Eva Hamlil                =  +1.79      184  |   +0.88  789 |   +0.91  675 |  +11.94  643 |  New Mexico St.
 636  McKenzie Mathurin         =  +1.79      326  |   +2.92  107 |   -1.13 2652 |  +11.15  671 |  Missouri
 637  Lauryn Swann              =  +1.78      143  |   +0.34 1201 |   +1.45  370 |  +26.85  178 |  Rutgers
 638  Madison Naro              =  +1.78      203  |   +0.73  898 |   +1.04  579 |  +10.63  695 |  UC Santa Barbara
 639  Alexis Bordas             =  +1.77      103  |   +0.39 1159 |   +1.38  399 |  +27.11  166 |  West Virginia
 640  Zachara Perkins           =  +1.77      351  |   +1.45  477 |   +0.32 1231 |  +16.39  470 |  Rutgers


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Torin Rogers              =  +1.77      186  |   +0.06 1458 |   +1.71  271 |   +7.05  917 |  App State
 642  Samirah Mamoudou          =  +1.77      165  |   +1.62  419 |   +0.15 1408 |   +3.16 1209 |  Jacksonville
 643  Mallory Heyer             =  +1.77      319  |   +1.87  320 |   -0.11 1694 |  +14.17  547 |  Oregon
 644  Jess Ross                 =  +1.76      213  |   +1.00  713 |   +0.76  799 |   +0.67 1410 |  Massachusetts
 645  Leyre Urdiain             =  +1.76       87  |   +0.86  808 |   +0.90  684 |  +25.77  205 |  Georgia Tech
 646  Brooklynn Renn            =  +1.75      201  |   +1.49  460 |   +0.26 1284 |  +10.95  678 |  Kansas
 647  Dani Ceseretti            =  +1.75      276  |   +1.93  302 |   -0.18 1780 |   +1.74 1319 |  Villanova
 648  Sarah Rambus              =  +1.75      270  |   +0.94  748 |   +0.81  755 |  +13.66  567 |  Syracuse
 649  Juliann Woodard           =  +1.75      368  |   +0.38 1169 |   +1.37  406 |   +9.45  766 |  High Point
 650  GiGi Gamble               =  +1.75      316  |   +1.35  537 |   +0.40 1147 |   +8.06  845 |  Monmouth


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Daejah Richmond           =  +1.74      229  |   +0.55 1036 |   +1.19  489 |   +7.76  865 |  Memphis
 652  Kennedy Austin            =  +1.74      236  |   +1.19  612 |   +0.55 1002 |   +9.02  797 |  UMBC
 653  Olivia Klanac             =  +1.74      232  |   +2.84  114 |   -1.10 2629 |   +3.44 1195 |  Coastal Carolina
 654  Paloma Garcia Rosado      =  +1.73      199  |   +0.12 1391 |   +1.60  302 |   +2.82 1228 |  Hofstra
 655  Chelby Jordan             =  +1.72      299  |   +1.84  334 |   -0.12 1703 |   -5.22 1886 |  Belmont
 656  Taylor Young              =  +1.72      286  |   +1.79  344 |   -0.08 1648 |   +4.64 1099 |  Oregon St.
 657  Elisabeth Aegisdottir     =  +1.72      168  |   +0.58 1017 |   +1.13  527 |   +2.41 1267 |  Liberty
 658  Emilija Dakic             =  +1.72      114  |   +0.78  871 |   +0.93  659 |  +21.98  308 |  Iowa St.
 659  Dally Moreno              =  +1.71      114  |   +1.14  638 |   +0.56  987 |   +9.79  739 |  Howard
 660  Ella Riggs                =  +1.71      132  |   +0.80  857 |   +0.91  679 |   -2.02 1621 |  Oakland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Julia Dalan               =  +1.70      171  |   +0.46 1107 |   +1.23  464 |  +15.28  505 |  Portland
 662  Mya Moore                 =  +1.70      266  |   +0.80  861 |   +0.90  683 |   +5.09 1055 |  Creighton
 663  Aleah Snead               =  +1.70      184  |   +1.15  632 |   +0.54 1008 |   +1.01 1377 |  Saint Joseph's
 664  Jadyn Atchison            =  +1.69      167  |   +1.51  448 |   +0.18 1374 |   +7.12  913 |  App State
 665  Deborah Davenport         =  +1.69      104  |   +0.01 1496 |   +1.68  280 |  +25.81  203 |  Arizona St.
 666  Camryn Runner             =  +1.69      267  |   +1.29  568 |   +0.40 1146 |  +13.70  564 |  Colorado St.
 667  Landon Forbes             =  +1.69      166  |   +1.38  519 |   +0.31 1238 |  +11.23  666 |  Missouri St.
 668  Jasmyn Cooper-Derba       =  +1.68      336  |   +2.37  191 |   -0.68 2287 |   +4.52 1104 |  Northwestern
 669  Sophie Burrows            =  +1.68      182  |   +2.25  224 |   -0.57 2178 |  +12.07  633 |  North Carolina
 670  Taija Sta. Maria          =  +1.67      243  |   +0.17 1360 |   +1.51  344 |   +5.31 1033 |  Pepperdine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Elena Alvarez Castellanos =  +1.67      212  |   +0.20 1328 |   +1.47  358 |   +7.03  919 |  Davidson
 672  Caitlin Kramer            =  +1.67      265  |   +0.68  939 |   +0.99  622 |  +14.32  539 |  Colorado St.
 673  Emma Schoen               =  +1.66      126  |   +1.75  369 |   -0.08 1653 |  +17.42  436 |  Richmond
 674  Eve Alexander             =  +1.66      135  |   +0.79  869 |   +0.88  695 |   +5.65 1009 |  FGCU
 675  Maddy Skorupski           =  +1.66      319  |   +1.96  294 |   -0.30 1916 |   +3.75 1170 |  Green Bay
 676  Jasleen Green             =  +1.66      230  |   +1.94  298 |   -0.28 1884 |   +3.45 1193 |  Arizona
 677  Lily Carmody              =  +1.66      322  |   +1.40  502 |   +0.26 1288 |   +5.10 1053 |  Northwestern
 678  Jaleesa Molina            =  +1.66      199  |   +0.37 1178 |   +1.29  444 |  +12.61  611 |  Syracuse
 679  Sitaya Fagan              =  +1.65      128  |   +1.50  454 |   +0.15 1400 |  +26.80  180 |  Southern California
 680  Lizzy Spaight             =  +1.65      101  |   +0.60 1008 |   +1.05  571 |  +27.29  163 |  Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Kaety L'Amoreaux          =  +1.65      305  |   +1.71  381 |   -0.06 1632 |   +5.14 1048 |  Fairfield
 682  Heather Baymon            =  +1.65      218  |   +1.62  420 |   +0.03 1537 |   +0.32 1440 |  Northern Colo.
 683  Adja Kane                 =  +1.65      301  |   +1.54  442 |   +0.11 1445 |   +9.92  727 |  SMU
 684  Jasia Ross                =  +1.64      102  |   -0.06 1563 |   +1.70  275 |  +15.54  501 |  Austin Peay
 685  Desrae Kyles              =  +1.64      143  |   +0.52 1067 |   +1.12  532 |  +18.98  395 |  Ole Miss
 686  Lydia Chatira             =  +1.64      375  |   +1.39  511 |   +0.25 1300 |   +4.81 1083 |  Harvard
 687  Kathy Kersaint            =  +1.64      278  |   +0.69  932 |   +0.95  647 |   +7.82  857 |  Monmouth
 688  Dionna Gray               =  +1.63      133  |   -0.77 2260 |   +2.41   78 |   +8.35  826 |  Arizona
 689  Carmen Morales Romero     =  +1.63      144  |   +1.42  486 |   +0.21 1347 |  +14.74  517 |  Southern Ill.
 690  TaTianna Stovall          =  +1.63      173  |   +1.28  569 |   +0.34 1206 |  +11.98  639 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Aniya Hooker              =  +1.63      260  |   +2.10  256 |   -0.47 2086 |   +8.61  813 |  Santa Clara
 692  Avery Wagner              =  +1.62      252  |   +0.65  974 |   +0.97  627 |   +3.39 1196 |  Purdue Fort Wayne
 693  Lucile Jerome             =  +1.62      338  |   +2.27  216 |   -0.65 2251 |   +6.27  963 |  Xavier
 694  Moriah Murray             =  +1.62      286  |   +1.65  407 |   -0.03 1602 |   +6.73  933 |  Florida
 695  Baylee Lowder             =  +1.62      178  |   +0.87  801 |   +0.75  808 |   +4.23 1130 |  Coastal Carolina
 696  Alonya Waldon             =  +1.62      136  |   +2.07  267 |   -0.46 2068 |   +5.88  992 |  North Florida
 697  Ava Uhrich                =  +1.61      257  |   +1.23  593 |   +0.38 1168 |   +3.21 1207 |  Southern Utah
 698  Ella Bobe                 =  +1.61      144  |   +1.05  686 |   +0.56  990 |   -3.89 1776 |  Southern Ind.
 699  Ava Miles                 =  +1.60      112  |   +1.15  634 |   +0.45 1107 |  +29.41  132 |  Nebraska
 700  S'Mya Nichols             =  +1.60      291  |   +0.91  771 |   +0.69  872 |   +8.46  821 |  Kansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Allison Kaminski          =  +1.59       89  |   +1.39  505 |   +0.20 1361 |   -3.06 1716 |  FDU
 702  Tyi Skinner               =  +1.59      242  |   +1.16  629 |   +0.43 1125 |  +13.04  590 |  Syracuse
 703  Alice Veilleux            =  +1.58      280  |   +1.42  489 |   +0.17 1389 |   +1.03 1375 |  Bradley
 704  Michaela Fairwell         =  +1.58      118  |   +1.97  293 |   -0.38 2005 |  +14.19  545 |  UC San Diego
 705  Macie Mays                =  +1.58      249  |   +0.77  882 |   +0.81  756 |   +7.64  875 |  Missouri St.
 706  Tristen Taylor            =  +1.57      210  |   +0.80  860 |   +0.78  781 |   +9.76  741 |  Temple
 707  Edessa Noyan              =  +1.57      103  |   +1.37  524 |   +0.20 1356 |  +29.61  125 |  Nebraska
 708  Teigh Yeast               =  +1.57      332  |   +0.32 1220 |   +1.25  456 |   +4.20 1132 |  Robert Morris
 709  Rhian Stokes              =  +1.56      118  |   -0.18 1683 |   +1.74  261 |   +3.79 1164 |  Saint Joseph's
 710  Carter McCray             =  +1.56       87  |   +0.91  770 |   +0.65  898 |  +29.99  117 |  Michigan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Chloe Spreen              =  +1.56      121  |   +0.59 1013 |   +0.97  635 |  +17.06  448 |  Illinois St.
 712  Camryn Tade               =  +1.55      302  |   +1.34  544 |   +0.21 1342 |   +4.07 1143 |  Army West Point
 713  Kyla Bryant               =  +1.55      186  |   +0.77  877 |   +0.78  780 |   +3.61 1186 |  Ga. Southern
 714  Orlagh Gormley            =  +1.55      299  |   +1.50  449 |   +0.05 1519 |   -0.54 1514 |  Providence
 715  Erica Gribble             =  +1.54       77  |   +1.49  463 |   +0.06 1502 |  +24.38  240 |  Virginia
 716  Hannah Wickstrom          =  +1.54      327  |   +1.88  315 |   -0.34 1958 |   +6.60  941 |  Purdue
 717  Blair Baugus              =  +1.54      312  |   -0.00 1513 |   +1.54  328 |   +3.74 1172 |  Middle Tenn.
 718  Olivia Downs              =  +1.54      213  |   +0.50 1078 |   +1.04  588 |   +9.33  776 |  South Dakota
 719  Zoe Brooks                =  +1.53      190  |   +1.03  696 |   +0.50 1052 |   +9.30  777 |  NC State
 720  Júlia Garcia Roig         =  +1.53      249  |   +0.26 1270 |   +1.26  452 |   +3.68 1180 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Kayla King                =  +1.53      172  |   +0.42 1140 |   +1.10  540 |  +17.37  439 |  Houston
 722  Jami Hill                 =  +1.53      156  |   +1.52  445 |   +0.01 1561 |  +26.35  193 |  Pittsburgh
 723  De'Naya Rippey            =  +1.52      184  |   +1.50  456 |   +0.03 1536 |  +11.28  663 |  Duquesne
 724  Brooke Bender             =  +1.52       97  |   +0.64  980 |   +0.88  691 |  +10.81  687 |  Villanova
 725  Vanessa McManus           =  +1.52      189  |   +1.16  624 |   +0.36 1191 |  +10.69  690 |  Monmouth
 726  Harmonie Ware             =  +1.52      140  |   +0.46 1111 |   +1.06  565 |  +16.22  474 |  Georgia
 727  Caya Smith                =  +1.52      231  |   +1.23  595 |   +0.29 1259 |  +22.17  300 |  Oklahoma
 728  Saroiya Ajomale           =  +1.52      275  |   +1.17  620 |   +0.35 1201 |   +6.23  967 |  Indiana St.
 729  Taliyah Parker            =  +1.52      140  |   +0.29 1247 |   +1.22  469 |   +8.25  831 |  Florida
 730  Destiny Thomas            =  +1.52      123  |   +2.08  262 |   -0.56 2174 |  +15.19  506 |  Murray St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Joy Egbuna                =  +1.52       91  |   +0.89  781 |   +0.62  930 |  +24.53  235 |  Florida St.
 732  Ivana Krajina             =  +1.51      105  |   +0.17 1354 |   +1.34  421 |  +21.10  336 |  LMU (CA)
 733  Darrionna Howard          =  +1.51      159  |   +1.08  669 |   +0.43 1126 |   -4.66 1846 |  N.C. A&T
 734  Mady Cartwright           =  +1.51      231  |   +0.51 1069 |   +0.99  620 |  +16.62  463 |  Tulsa
 735  Jocelyn Land              =  +1.51      150  |   +1.39  512 |   +0.12 1436 |   +2.15 1287 |  Montana
 736  Louis Volker              =  +1.51      305  |   +1.81  340 |   -0.31 1929 |  +12.45  619 |  DePaul
 737  Aniss Tagayi              =  +1.51      230  |   +1.30  559 |   +0.21 1352 |   -3.43 1737 |  Ball St.
 738  Emmie Streams-Stevens     =  +1.50      179  |   +1.63  416 |   -0.12 1710 |   +0.66 1412 |  Maine
 739  Kierra Merchant           =  +1.50      166  |   +0.66  963 |   +0.85  735 |   +4.24 1128 |  UTSA
 740  Sammie Wagner             =  +1.50      246  |   +1.86  326 |   -0.36 1983 |   +4.88 1072 |  San Diego


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Lilyana Fontcha           =  +1.50      162  |   +0.05 1467 |   +1.45  369 |  +12.45  618 |  New Mexico St.
 742  Grace Oliver              =  +1.50      219  |   +1.20  604 |   +0.29 1256 |   +4.79 1085 |  Boston College
 743  Erin Condron              =  +1.50      218  |   +0.24 1289 |   +1.26  455 |   +3.75 1171 |  UC San Diego
 744  Emma Leon                 =  +1.50       88  |   +1.36  529 |   +0.13 1420 |   +7.74  867 |  Liberty
 745  Alyssa Jackson            =  +1.49      162  |   +1.08  670 |   +0.42 1135 |   +6.65  939 |  San Diego St.
 746  Evie Bruce                =  +1.49      104  |   +0.69  937 |   +0.81  759 |  +17.68  429 |  Chattanooga
 747  Marissa Gingrich          =  +1.49      114  |   +0.06 1447 |   +1.43  378 |  +15.55  500 |  NJIT
 748  Anna Shreeve              =  +1.49      170  |   -0.53 2040 |   +2.02  158 |   +5.97  985 |  Utah Valley
 749  Elisa Mevius              =  +1.49      303  |   +1.30  556 |   +0.19 1370 |   +3.55 1189 |  Green Bay
 750  Bryn Martin               =  +1.49      131  |   +1.07  674 |   +0.42 1136 |  +22.75  285 |  Ohio St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Kortney Doman             =  +1.49      267  |   +0.23 1305 |   +1.26  454 |   +2.86 1226 |  Southern Utah
 752  Gina Davorija             =  +1.48      262  |   +3.39   66 |   -1.91 2970 |  +12.37  621 |  DePaul
 753  Nasi Simmons              =  +1.48      149  |   +0.27 1268 |   +1.21  479 |   +9.28  782 |  Columbia
 754  Ashna Tambe               =  +1.48       77  |   +0.80  853 |   +0.68  879 |  +14.92  512 |  Penn
 755  Whitley Rogers            =  +1.48      193  |   +1.37  528 |   +0.11 1449 |  +13.39  577 |  Arkansas
 756  Fiona Hastick             =  +1.48      274  |   +0.64  982 |   +0.84  742 |   +3.98 1149 |  Army West Point
 757  Lala Woods                =  +1.48      171  |   +0.96  738 |   +0.52 1035 |   +7.00  923 |  Maine
 758  Erica Finney              =  +1.48      144  |   +1.66  406 |   -0.18 1783 |  +13.39  576 |  LMU (CA)
 759  Hayleigh Breland          =  +1.47      257  |   +1.40  504 |   +0.08 1483 |  +10.64  693 |  Southern Miss.
 760  Alicia Courthiau          =  +1.47      265  |   +1.74  370 |   -0.27 1873 |  +11.87  645 |  Wisconsin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Olivia Johnston           =  +1.47      188  |   +0.43 1134 |   +1.04  581 |   +4.86 1075 |  Lehigh
 762  Cassidy Geddes            =  +1.47      225  |   -0.46 1972 |   +1.93  187 |   +6.47  949 |  William & Mary
 763  Blanca Thomas             =  +1.46      134  |   +0.83  831 |   +0.63  919 |  +11.54  653 |  North Carolina
 764  Ariel Little              =  +1.46      195  |   -0.05 1562 |   +1.51  342 |   +7.98  852 |  Stony Brook
 765  Jordan Ode                =  +1.46      312  |   +1.69  390 |   -0.23 1840 |   +4.99 1064 |  Georgia Tech
 766  Sa'Mya Wyatt              =  +1.46      227  |   +1.31  554 |   +0.15 1406 |  +14.84  515 |  St. John's (NY)
 767  Dominique Nesland         =  +1.46      176  |   +1.58  430 |   -0.13 1723 |   +0.45 1424 |  Montana
 768  Angelica Velez            =  +1.45      165  |   +0.85  815 |   +0.61  948 |  +14.65  522 |  Syracuse
 769  Kristen McMillan          =  +1.45      210  |   +0.53 1058 |   +0.92  667 |   +8.22  834 |  Indiana St.
 770  Vivien Nejašmić           =  +1.44      181  |   -0.41 1920 |   +1.85  212 |   +1.23 1355 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Keslyn Secrist            =  +1.44      280  |   +1.65  410 |   -0.21 1813 |   +9.30  778 |  Murray St.
 772  Miyah Verse               =  +1.44      265  |   +0.46 1108 |   +0.97  628 |  +12.93  598 |  Texas A&M
 773  Lauren Whittaker          =  +1.44      265  |   +0.81  848 |   +0.63  923 |   +6.74  932 |  Gonzaga
 774  Marie Outlay              =  +1.43      262  |   +0.85  814 |   +0.58  967 |   +1.74 1320 |  Detroit Mercy
 775  Brooke Walker             =  +1.43      117  |   +0.68  942 |   +0.75  805 |  +18.74  404 |  Colorado
 776  Chrysta Narcisse          =  +1.43      221  |   +0.07 1438 |   +1.35  415 |  +11.12  673 |  Southern Miss.
 777  Rayna Williams            =  +1.42      152  |   -0.75 2241 |   +2.17  121 |   -3.00 1708 |  A&M-Corpus Christi
 778  Meri Kanerva              =  +1.42      359  |   +0.56 1028 |   +0.86  718 |   +6.13  977 |  Xavier
 779  Paulina Hernandez         =  +1.42      190  |   +1.09  660 |   +0.33 1218 |   +4.65 1098 |  Youngstown St.
 780  Ines Garcia Monje         =  +1.41      131  |   +0.53 1056 |   +0.88  692 |   +9.73  745 |  Davidson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Raiane Dos Santos         =  +1.41      138  |   +0.91  767 |   +0.50 1053 |   +6.40  953 |  Stony Brook
 782  Ainaya Williams           =  +1.41      174  |   +0.38 1165 |   +1.02  595 |   +7.09  915 |  Memphis
 783  Shelby Bowman             =  +1.40      154  |   +1.46  475 |   -0.06 1626 |   +4.46 1109 |  Western Ill.
 784  Xamiya Walton             =  +1.40      179  |   +1.34  538 |   +0.06 1501 |   +5.28 1039 |  Northwestern
 785  Magdalena Winter          =  +1.40      193  |   -0.14 1646 |   +1.54  327 |   +9.66  754 |  UIC
 786  Layla Davis               =  +1.40       91  |   +1.01  705 |   +0.38 1165 |   -5.41 1899 |  Northern Ariz.
 787  Eva Ruse                  =  +1.40      259  |   +1.87  318 |   -0.48 2088 |   +4.32 1120 |  San Diego
 788  Gift Ezekiel              =  +1.40      108  |   +1.03  699 |   +0.37 1179 |  +24.46  239 |  Iowa St.
 789  Cristina Parrella         =  +1.40      119  |   -0.08 1580 |   +1.47  360 |   +9.06  793 |  Princeton
 790  Loghan Johnson            =  +1.40      171  |   +0.68  940 |   +0.72  845 |  +12.75  606 |  UNCW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Mary Hollensteiner        =  +1.40      165  |   +0.44 1121 |   +0.95  642 |   +8.67  810 |  Harvard
 792  Martina Boba              =  +1.40      170  |   +0.33 1206 |   +1.07  563 |  +10.84  685 |  Bryant
 793  Molly Rullo               =  +1.39      256  |   +0.76  886 |   +0.64  909 |   +2.65 1244 |  Drexel
 794  Lilly Taulelei            =  +1.39      160  |   +0.70  924 |   +0.69  864 |  +15.78  488 |  Rice
 795  Kayla Cooper              =  +1.39      291  |   +0.87  796 |   +0.52 1031 |   +8.43  823 |  Southern Ill.
 796  La'Nya Foster             =  +1.39      258  |   +2.26  219 |   -0.87 2453 |   +9.28  781 |  Georgia Tech
 797  McKenna Murphy            =  +1.39      259  |   +1.38  518 |   +0.01 1560 |  +12.81  601 |  Colorado St.
 798  McKenna Johnson           =  +1.39      222  |   +1.38  521 |   +0.01 1556 |   +4.33 1118 |  Green Bay
 799  Raevin Washington         =  +1.39      229  |   +1.39  507 |   -0.00 1581 |   +9.94  725 |  Duquesne
 800  Heidur Karlsdottir        =  +1.38      146  |   +0.92  760 |   +0.46 1097 |  +16.42  467 |  Colorado St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Jaecy Eggers              =  +1.37      235  |   +1.47  471 |   -0.10 1678 |   +2.54 1253 |  Eastern Wash.
 802  Destiny Bynum-Johnson     =  +1.37      236  |   +1.04  694 |   +0.33 1219 |   +0.20 1454 |  Howard
 803  Theresa Hagans            =  +1.37      363  |   -0.11 1614 |   +1.48  356 |   +7.80  858 |  SMU
 804  Trystan James             =  +1.37      218  |   +1.71  387 |   -0.34 1965 |   +0.31 1443 |  UNLV
 805  Paris Gilmore             =  +1.36      105  |   +0.67  946 |   +0.69  867 |   +8.05  846 |  Marshall
 806  Anna Foley                =  +1.36      152  |   +0.83  834 |   +0.53 1018 |   +3.74 1173 |  Villanova
 807  Kamie Ellis               =  +1.36      138  |   +1.44  482 |   -0.09 1661 |   +5.83  999 |  Ohio
 808  Ja'Kahla Craft            =  +1.36      283  |   +0.16 1365 |   +1.19  486 |   +1.92 1305 |  Seton Hall
 809  Jailynn Brill             =  +1.35      207  |   +0.43 1135 |   +0.92  670 |   +0.69 1405 |  East Texas A&M
 810  Taylee Chirrick           =  +1.35      165  |   -0.14 1639 |   +1.48  354 |   +2.56 1252 |  Montana St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Kayla Jones               =  +1.34      212  |   +0.24 1290 |   +1.10  545 |  +12.97  594 |  LMU (CA)
 812  Kendall Hendrix           =  +1.34      209  |   +0.21 1316 |   +1.13  530 |   -1.84 1613 |  Loyola Chicago
 813  Caterina Piatti           =  +1.34      253  |   +1.51  447 |   -0.18 1776 |   +9.07  791 |  Virginia
 814  Dee Alexander             =  +1.33      208  |   +1.45  479 |   -0.11 1701 |   +7.30  901 |  Cincinnati
 815  Lucía Martínez López      =  +1.33      159  |   +0.70  926 |   +0.63  911 |  +15.65  497 |  Miami (OH)
 816  Maggie Hutka              =  +1.33      204  |   +0.40 1153 |   +0.93  660 |   +5.25 1041 |  Idaho St.
 817  Ni'Kiah Chesterfield      =  +1.33      192  |   +1.18  614 |   +0.14 1411 |   +7.10  914 |  Marshall
 818  Jada Kendrick             =  +1.33      183  |   -0.58 2074 |   +1.90  194 |   +5.62 1011 |  Howard
 819  Syvannah Dawson           =  +1.33      178  |   +1.01  709 |   +0.31 1233 |  +13.94  555 |  St. John's (NY)
 820  Fiona Madigan             =  +1.33       77  |   +0.39 1163 |   +0.94  653 |   +6.20  969 |  NIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Brittani Wells            =  +1.32      255  |   +1.24  588 |   +0.08 1476 |  +12.10  632 |  Louisiana Tech
 822  Arianna Roberson          =  +1.32      156  |   +0.70  922 |   +0.62  931 |  +12.93  597 |  Duke
 823  Malia Ruud                =  +1.32      165  |   -0.02 1535 |   +1.35  419 |   -0.64 1523 |  Washington St.
 824  Ashley Singhateh          =  +1.32      294  |   +1.09  661 |   +0.23 1320 |   +4.10 1142 |  Indiana St.
 825  Aubrey Shaw               =  +1.31      173  |   +0.04 1471 |   +1.27  448 |   +6.49  945 |  Harvard
 826  Keiara Curtis             =  +1.31      158  |   +0.56 1035 |   +0.75  809 |   +1.11 1370 |  New Mexico
 827  Shelley Duchemin          =  +1.30      167  |   -0.07 1571 |   +1.37  405 |   +2.16 1286 |  Seattle U
 828  Eva Agba                  =  +1.30      245  |   +0.84  828 |   +0.47 1089 |   +9.37  770 |  New Mexico St.
 829  Elina Aarnisalo           =  +1.30      183  |   +1.50  453 |   -0.20 1800 |  +13.20  584 |  UCLA
 830  Gabriella Kelley          =  +1.30      108  |   +0.57 1024 |   +0.73  834 |  +12.36  622 |  Penn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Taylor Henderson          =  +1.29      294  |   +1.98  289 |   -0.69 2290 |   +5.98  982 |  Purdue
 832  McKinley Willardson       =  +1.29      180  |   -0.71 2197 |   +2.00  161 |   +9.66  753 |  California Baptist
 833  Sara Mangan               =  +1.29      220  |   +1.62  417 |   -0.33 1951 |   +9.83  736 |  Portland
 834  Katie Vasecka             =  +1.29      219  |   +1.85  330 |   -0.56 2172 |   +0.95 1381 |  South Dakota St.
 835  Destiny Thomas            =  +1.29      199  |   +1.05  691 |   +0.24 1312 |   +5.62 1012 |  Memphis
 836  Kennedy Umeh              =  +1.29       94  |   +0.10 1412 |   +1.18  495 |   +3.48 1190 |  Stanford
 837  Lana McCarthy             =  +1.28      130  |   +0.50 1082 |   +0.78  776 |   +7.78  860 |  Fairfield
 838  Kanija Daniel             =  +1.28      205  |   +0.53 1053 |   +0.75  815 |  +18.77  402 |  Tulane
 839  Lyriq Mastin              =  +1.28      174  |   +0.11 1404 |   +1.17  509 |   +2.30 1276 |  Tennessee Tech
 840  Prasayus Notoa            =  +1.28      231  |   +1.31  553 |   -0.03 1603 |  +15.71  491 |  BYU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Skylar Jones              =  +1.28      191  |   +1.56  436 |   -0.28 1893 |  +21.40  324 |  Baylor
 842  Jessica Petrie            =  +1.27      188  |   +0.36 1191 |   +0.91  674 |  +15.68  494 |  Indiana
 843  Sienna Wolfe              =  +1.27      143  |   +1.65  408 |   -0.38 2006 |   +2.79 1230 |  Wofford
 844  Jocelyn Schiller          =  +1.27      207  |   +0.69  931 |   +0.57  980 |   +1.47 1338 |  North Dakota St.
 845  Viki Matulevicius         =  +1.26      133  |   +0.62  990 |   +0.64  910 |   +3.01 1218 |  Towson
 846  Adriana Robles            =  +1.26      220  |   +0.72  910 |   +0.54 1011 |   +1.22 1357 |  UTSA
 847  Sinai Douglas             =  +1.25      229  |   +1.35  533 |   -0.09 1672 |   -1.63 1602 |  FGCU
 848  Amanda Muse               =  +1.25       88  |   +0.54 1047 |   +0.71  846 |  +21.60  319 |  UCLA
 849  Kynnedi Davis             =  +1.25      212  |   +0.65  975 |   +0.60  950 |   +8.23  832 |  Southern Ill.
 850  Anna Liepina              =  +1.25      135  |   +0.93  754 |   +0.32 1225 |  +23.29  268 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Ayala Oren                =  +1.25      288  |   +0.80  859 |   +0.45 1108 |   +8.50  818 |  Duquesne
 852  Maliyah Meeks             =  +1.23      126  |   +0.72  913 |   +0.52 1034 |   -0.49 1508 |  Troy
 853  Kyla Abraham              =  +1.23      118  |   +0.29 1252 |   +0.94  651 |  +25.44  217 |  Baylor
 854  Ashlyn Rean               =  +1.23      198  |   +0.59 1015 |   +0.64  903 |  +12.55  615 |  Fresno St.
 855  Nataliyah Gray            =  +1.23      150  |   +0.21 1314 |   +1.02  602 |  +17.73  427 |  Tulane
 856  London Caldwell           =  +1.23      142  |   +1.08  668 |   +0.15 1409 |   +4.33 1119 |  Delaware
 857  Imani Lester              =  +1.22      162  |   -0.58 2075 |   +1.80  230 |  +17.13  445 |  Rutgers
 858  Tamya Smith               =  +1.22      171  |   +1.86  327 |   -0.63 2234 |   +4.69 1093 |  Memphis
 859  Kylie Buckley             =  +1.22      135  |   +0.85  812 |   +0.36 1185 |   +8.19  835 |  St. Bonaventure
 860  Maya Braxton-Young        =  +1.22      236  |   +0.66  958 |   +0.56  996 |   +8.10  840 |  New Hampshire


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Brooke Carlson            =  +1.21      131  |   +0.93  752 |   +0.27 1274 |  +21.39  325 |  Washington
 862  Spela Brecelj             =  +1.20      236  |   +0.86  803 |   +0.34 1212 |   +9.70  749 |  California Baptist
 863  Hodaya Kabada             =  +1.20      119  |   +0.62  994 |   +0.58  972 |   +4.13 1139 |  CSUN
 864  Ashlynn Brooke            =  +1.20      191  |   +0.97  732 |   +0.23 1324 |   +1.93 1304 |  NIU
 865  Amber Bullard             =  +1.20      221  |   +0.36 1188 |   +0.84  740 |   +5.51 1019 |  Cincinnati
 866  Grace Ndubueze            =  +1.19      105  |   -0.34 1834 |   +1.54  330 |  +21.33  328 |  Mississippi St.
 867  Maria Konstantinidou      =  +1.19       91  |   +0.54 1049 |   +0.66  891 |   +6.87  927 |  San Diego St.
 868  Tahira Muhammad           =  +1.19      128  |   +0.85  813 |   +0.34 1211 |   +8.88  804 |  Dartmouth
 869  Yohana Fami               =  +1.19      133  |   -0.38 1883 |   +1.57  317 |  +16.65  462 |  St. John's (NY)
 870  Maddie Cox                =  +1.19       76  |   +0.31 1227 |   +0.88  701 |  +17.78  426 |  NC State


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Harissoum Coulibaly       =  +1.19      174  |   +1.02  702 |   +0.17 1383 |  +16.77  459 |  Tennessee
 872  Talayah Walker            =  +1.18      323  |   +1.30  555 |   -0.12 1711 |   +4.82 1082 |  Georgia Tech
 873  Jasmyn Lott               =  +1.18      283  |   +0.84  829 |   +0.35 1202 |   -1.03 1552 |  UNLV
 874  Grace Slaughter           =  +1.18      366  |   +2.08  265 |   -0.90 2477 |   +9.60  759 |  Missouri
 875  Hadley Thul               =  +1.18      200  |   +1.72  377 |   -0.54 2145 |   +0.23 1449 |  South Dakota St.
 876  Daniah Trammell           =  +1.18      179  |   +0.01 1503 |   +1.17  504 |  +13.89  558 |  Arkansas
 877  Amy Terrian               =  +1.18      203  |   -0.00 1511 |   +1.18  501 |  +19.49  376 |  Michigan St.
 878  Karina Gordon             =  +1.18      171  |   +0.97  733 |   +0.21 1353 |   +1.14 1367 |  FGCU
 879  Ivona Djikanovic          =  +1.18      204  |   +1.30  561 |   -0.12 1707 |   +5.10 1052 |  St. Bonaventure
 880  Emily Robinson            =  +1.17      344  |   +0.96  740 |   +0.22 1338 |  +11.23  667 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Ava Schmidt               =  +1.17      109  |   +0.60 1004 |   +0.57  978 |  +16.44  466 |  Santa Clara
 882  Caitlyn Kramer            =  +1.17      264  |   +0.53 1061 |   +0.64  902 |   +1.19 1360 |  Brown
 883  Ashlinn James             =  +1.17      135  |   +0.96  741 |   +0.21 1344 |  +20.15  357 |  Indiana
 884  Katie Donovan             =  +1.17      274  |   +0.32 1217 |   +0.85  727 |   +1.23 1354 |  Davidson
 885  Atlee Vanesko             =  +1.16       98  |   +0.89  782 |   +0.27 1275 |  +26.61  187 |  Ohio St.
 886  Tessa Grady               =  +1.16      231  |   +1.53  444 |   -0.36 1986 |   +1.92 1306 |  Coastal Carolina
 887  Bella Toomey              =  +1.16       78  |   -0.37 1877 |   +1.53  331 |  +18.79  399 |  UNCW
 888  Ayanna Franks             =  +1.16      252  |   +0.88  788 |   +0.27 1272 |   -1.10 1557 |  Massachusetts
 889  Amelia Pfeiffer           =  +1.15      125  |   +0.42 1142 |   +0.73  828 |   +6.29  962 |  Tennessee Tech
 890  Nicole Torresani          =  +1.15      289  |   +0.14 1376 |   +1.01  608 |   +8.33  827 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Marta Guilera             =  +1.15      159  |   -0.20 1701 |   +1.35  420 |   +3.69 1179 |  Winthrop
 892  Sophia Gregory            =  +1.15      179  |   -0.35 1846 |   +1.50  350 |   +0.27 1447 |  Liberty
 893  Josie Agnew               =  +1.14      247  |   -0.41 1923 |   +1.55  322 |   +7.63  878 |  California Baptist
 894  Kayla Mount               =  +1.14      158  |   +0.91  768 |   +0.22 1328 |  +11.35  657 |  Western Caro.
 895  Kate Novik                =  +1.13      255  |   +0.20 1331 |   +0.94  655 |  +10.44  705 |  South Fla.
 896  Oshauna Holland           =  +1.13      240  |   +1.90  308 |   -0.77 2378 |   +8.79  807 |  Wake Forest
 897  Laylah Reese              =  +1.13      232  |   -0.17 1671 |   +1.30  439 |   -2.59 1674 |  Central Ark.
 898  Ava Leroux                =  +1.12      203  |   +1.06  681 |   +0.07 1497 |   +4.33 1117 |  Robert Morris
 899  Maren Westin              =  +1.12      126  |   +0.44 1126 |   +0.68  874 |   +7.78  861 |  Green Bay
 900  Jordana Codio             =  +1.12      189  |   +0.26 1274 |   +0.86  716 |  +14.45  531 |  Georgia


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Jahda Denis               =  +1.12      346  |   +1.64  412 |   -0.52 2128 |   +7.03  920 |  Saint Louis
 902  Nohealani Stores          =  +1.11       92  |   -0.10 1603 |   +1.22  474 |  +11.66  651 |  UC Irvine
 903  Stephanie Okechukwu       =  +1.11      160  |   -0.22 1712 |   +1.33  423 |  +15.71  492 |  Texas Tech
 904  Kam Herring               =  +1.11       92  |   +1.10  655 |   +0.01 1557 |   +9.65  755 |  Marquette
 905  Emmy Ersdala              =  +1.11       80  |   +0.38 1170 |   +0.73  831 |   +9.91  728 |  UC Davis
 906  Tierney Madigan           =  +1.11      273  |   +2.13  246 |   -1.02 2576 |   -0.44 1503 |  Milwaukee
 907  Ashleigh Battle           =  +1.11      200  |   -0.39 1897 |   +1.50  351 |   -7.43 2049 |  Charleston So.
 908  Manuella Alves            =  +1.10       79  |   +0.54 1046 |   +0.56  988 |  +29.44  131 |  Illinois
 909  Karisma Flores            =  +1.10      131  |   -0.13 1630 |   +1.23  465 |   +9.82  738 |  UC Santa Barbara
 910  Gabbie Grooms             =  +1.10      197  |   +0.65  966 |   +0.45 1112 |  +10.98  677 |  Chattanooga


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Alyssa Koerkenmeier       =  +1.10      269  |   -0.07 1572 |   +1.17  506 |   +7.76  864 |  Saint Louis
 912  Sintija Aukštikalnytė     =  +1.10      141  |   +0.99  718 |   +0.11 1448 |  +12.48  616 |  Virginia
 913  Awa Fane                  =  +1.10      109  |   +0.48 1096 |   +0.62  936 |   +9.49  764 |  Stony Brook
 914  Mikayla Werner            =  +1.09      188  |   -0.72 2217 |   +1.82  222 |   +5.28 1038 |  St. Thomas (MN)
 915  Brooke McLeod             =  +1.09      248  |   -0.09 1588 |   +1.18  500 |   +2.31 1275 |  Dayton
 916  Aspen Caldwell            =  +1.09      314  |   +0.34 1200 |   +0.75  813 |   +4.31 1122 |  Idaho St.
 917  Amiyah Reynolds           =  +1.09      128  |   +0.76  885 |   +0.33 1223 |   +2.42 1265 |  UT Arlington
 918  Tessa Liggio              =  +1.09      267  |   +1.38  517 |   -0.30 1914 |   +2.51 1256 |  Bucknell
 919  Summer Yancy              =  +1.08      305  |   +0.24 1292 |   +0.85  729 |   +4.57 1102 |  George Mason
 920  Praise Egharevba          =  +1.08      117  |   +0.56 1031 |   +0.52 1030 |   +5.87  995 |  UTSA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Hannah Kohn               =  +1.08      312  |   +1.09  665 |   -0.00 1580 |  +10.08  720 |  South Fla.
 922  Tish Blackwood            =  +1.08      133  |   -0.36 1857 |   +1.44  373 |  +10.46  702 |  Austin Peay
 923  Katie Reed                =  +1.08      145  |   +0.85  811 |   +0.22 1327 |  +13.46  575 |  Murray St.
 924  Zyanna Walker             =  +1.08      249  |   +0.09 1419 |   +0.98  624 |  +12.48  617 |  Colorado
 925  Aima Ofunrein             =  +1.07      222  |   +1.49  464 |   -0.41 2024 |   +2.37 1270 |  Brown
 926  Aaliyah Blanchard         =  +1.07      248  |   +0.00 1507 |   +1.07  560 |   +2.63 1248 |  Middle Tenn.
 927  Izzie Harms               =  +1.07       88  |   -0.14 1647 |   +1.22  471 |  +11.24  665 |  Boise St.
 928  Lilah Moore               =  +1.07      120  |   -0.00 1516 |   +1.08  559 |   +0.37 1434 |  Northern Colo.
 929  Keira Lindemans           =  +1.07      107  |   +1.15  631 |   -0.08 1657 |   +5.24 1043 |  Oregon St.
 930  Laine McGurk              =  +1.07      255  |   +0.02 1488 |   +1.05  577 |   +2.17 1282 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Kobe Johnson              =  +1.07      112  |   +0.70  929 |   +0.37 1178 |   +5.45 1022 |  UTEP
 932  McKynnlie Dalan           =  +1.06      161  |   +0.31 1232 |   +0.75  812 |   +7.50  884 |  Gonzaga
 933  Sina Höllerl              =  +1.05      128  |   +0.73  905 |   +0.33 1220 |  +23.95  250 |  Oklahoma
 934  Jade Jones                =  +1.05      255  |   -0.52 2026 |   +1.57  314 |   +6.26  964 |  Cincinnati
 935  Joanie Quinn              =  +1.05      211  |   +0.36 1181 |   +0.69  870 |   -3.01 1709 |  La Salle
 936  Raven Preston             =  +1.05      187  |   +1.05  682 |   -0.00 1578 |   +3.87 1159 |  App State
 937  Kailyn Gilbert            =  +1.05      353  |   +0.03 1477 |   +1.02  600 |  +12.18  627 |  Texas A&M
 938  Naomy Zonzon-Huyghe       =  +1.05      174  |   -0.36 1856 |   +1.40  390 |   +8.33  828 |  UC Santa Barbara
 939  Camryn Collins            =  +1.05      216  |   +0.60 1002 |   +0.44 1116 |   +4.46 1110 |  Northeastern
 940  Jazzy Gipson              =  +1.04       79  |   +1.32  548 |   -0.28 1889 |   +1.91 1308 |  Fla. Atlantic


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Alaina Williams           =  +1.04      186  |   +0.83  833 |   +0.21 1351 |   +9.67  751 |  UMBC
 942  Natalie Picton            =  +1.04      286  |   -0.27 1761 |   +1.31  433 |   +8.13  838 |  Sacramento St.
 943  Haven Ford                =  +1.04      288  |   +2.20  229 |   -1.16 2666 |   +7.64  876 |  Murray St.
 944  Gerda Raulusaityte        =  +1.04      198  |   +0.16 1366 |   +0.88  696 |   +1.14 1366 |  Arizona
 945  Teryn Gardner             =  +1.04      267  |   +2.17  237 |   -1.13 2647 |   +5.71 1005 |  Gonzaga
 946  Olivia Schmitt            =  +1.04       97  |   +0.30 1242 |   +0.74  822 |  +17.96  420 |  Syracuse
 947  Bergan Kinnebrew          =  +1.03      221  |   +0.48 1097 |   +0.56  992 |   -1.45 1586 |  UNLV
 948  Kendall Carruthers        =  +1.03      222  |   -0.03 1541 |   +1.06  566 |   +0.99 1379 |  Toledo
 949  Noa Morro                 =  +1.02      149  |   -0.36 1858 |   +1.38  398 |  +32.73   81 |  LSU
 950  Amaia Jackson             =  +1.02       91  |   +1.23  590 |   -0.21 1814 |  +20.62  351 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Khia Miller               =  +1.02      281  |   +1.29  567 |   -0.27 1870 |   +7.42  890 |  Georgetown
 952  Reyleigh Hess             =  +1.02      199  |   +0.65  973 |   +0.37 1181 |   +9.74  743 |  California Baptist
 953  Anala Nelson              =  +1.02      221  |   +0.15 1374 |   +0.87  711 |   +4.16 1137 |  ETSU
 954  Kylie Ray                 =  +1.02      305  |   +1.21  601 |   -0.19 1793 |   +2.37 1269 |  San Diego
 955  Nile Muguira Orbe         =  +1.01      108  |   +0.22 1306 |   +0.79  766 |   +2.65 1245 |  Western Mich.
 956  Alayna Rocco              =  +1.01      151  |   +0.29 1249 |   +0.72  842 |   +5.36 1030 |  Harvard
 957  Aniyah Ruddock            =  +1.01      138  |   +0.31 1226 |   +0.70  862 |   +6.80  929 |  Arkansas St.
 958  Kaliyah Sain              =  +1.01      275  |   +1.35  535 |   -0.34 1960 |   -1.90 1616 |  Maine
 959  Jaida Civil               =  +1.01      236  |   +0.15 1373 |   +0.86  720 |  +16.72  460 |  Ole Miss
 960  Cyriah Griffin            =  +1.01      202  |   -0.20 1698 |   +1.20  482 |   +8.88  805 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Hilary Behrens            =  +1.01       88  |   +1.49  461 |   -0.48 2095 |   +4.49 1107 |  South Dakota St.
 962  Edie Clarke               =  +1.01      224  |   -0.52 2025 |   +1.53  335 |  +13.48  574 |  Clemson
 963  Aimee Michel              =  +1.00      303  |   +0.72  907 |   +0.28 1262 |   +7.66  874 |  New Mexico St.
 964  Jada Hunter               =  +1.00      193  |   -0.45 1955 |   +1.45  368 |   +9.94  726 |  Fresno St.
 965  Anaiah Jenkins            =  +1.00      118  |   +0.07 1444 |   +0.94  657 |   +2.03 1298 |  Radford
 966  Lauren Jacobs             =  +1.00      146  |   +0.34 1198 |   +0.66  886 |  +19.84  367 |  Ole Miss
 967  Claudia Acin              =  +1.00      104  |   +1.60  424 |   -0.60 2201 |   +1.54 1328 |  Liberty
 968  Jelena Savic              =  +1.00      187  |   +0.21 1319 |   +0.79  771 |   +9.72  747 |  Sacramento St.
 969  Quanirah Montague         =  +0.99      190  |   +0.20 1325 |   +0.79  765 |   +8.01  849 |  Auburn
 970  Caitlin Staley            =  +0.99      116  |   +1.13  641 |   -0.14 1736 |  +30.36  107 |  Alabama


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Maddy Potts               =  +0.99      126  |   -0.45 1957 |   +1.44  371 |   -2.65 1680 |  Saint Joseph's
 972  Keonni Lewis              =  +0.99       78  |   +0.96  736 |   +0.03 1540 |   +5.62 1010 |  UNLV
 973  Brianna Mead              =  +0.99      189  |   +0.92  761 |   +0.07 1494 |   +1.12 1369 |  North Florida
 974  Monet Dance               =  +0.99      175  |   +0.35 1192 |   +0.63  913 |   +6.25  966 |  William & Mary
 975  Ella Ryan                 =  +0.99      109  |   -0.04 1549 |   +1.03  593 |  +24.10  248 |  Arizona St.
 976  Teagan Mallegni           =  +0.99      261  |   +0.64  985 |   +0.35 1199 |  +11.89  644 |  Wisconsin
 977  Evyn Carrier              =  +0.99      143  |   +1.18  616 |   -0.19 1795 |   +9.87  730 |  UIC
 978  Melicia Nelson            =  +0.98      131  |   +0.59 1010 |   +0.39 1155 |   +4.63 1100 |  Southern Utah
 979  Ava Andrews               =  +0.98      224  |   +0.77  883 |   +0.22 1339 |   +0.17 1457 |  Delaware
 980  Nadia Moore               =  +0.98      278  |   +1.33  547 |   -0.35 1977 |   +7.77  863 |  Duquesne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Brooke Wilson             =  +0.98      235  |   -0.02 1532 |   +1.00  616 |   +3.65 1182 |  Army West Point
 982  Summer Bostock            =  +0.98       78  |   -0.33 1822 |   +1.31  435 |   +7.63  877 |  Northeastern
 983  Aiyanna Perkins           =  +0.98      233  |   -0.12 1623 |   +1.10  543 |   -0.82 1537 |  Massachusetts
 984  Jazzy Wilkerson           =  +0.98      193  |   -0.39 1892 |   +1.36  410 |   +5.09 1054 |  Idaho St.
 985  Naya Ojukwu               =  +0.97      119  |   +0.69  934 |   +0.28 1268 |  +17.46  435 |  California
 986  Terrayah McCoy            =  +0.97      197  |   +1.77  359 |   -0.80 2396 |   -2.09 1631 |  East Texas A&M
 987  Rieyan DeSouze            =  +0.97      154  |   +0.08 1428 |   +0.89  689 |  +14.73  519 |  Texas A&M
 988  Trinity Holsinger         =  +0.97       79  |   +0.89  786 |   +0.08 1478 |   +6.10  978 |  Liberty
 989  Vanessa Harris            =  +0.97      289  |   +0.31 1233 |   +0.66  889 |   +4.84 1079 |  Florida
 990  Princess Okafor Nweze     =  +0.96      142  |   +0.60 1007 |   +0.37 1182 |   +0.80 1394 |  CSUN


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Winner Bartholomew        =  +0.96      173  |   +1.01  704 |   -0.05 1622 |   +8.10  841 |  Georgetown
 992  Lydia Ledford             =  +0.96      181  |   -0.82 2301 |   +1.78  240 |  +10.92  681 |  Chattanooga
 993  Casey Harter              =  +0.96      355  |   +2.08  261 |   -1.13 2645 |   +2.46 1263 |  Northwestern
 994  Jayda McNabb              =  +0.95      310  |   +0.20 1332 |   +0.75  804 |   +3.58 1188 |  Air Force
 995  Tiara Bellamy             =  +0.95      197  |   +0.22 1308 |   +0.73  832 |   +8.57  815 |  UMBC
 996  Mackenzie Pettinelli      =  +0.95      172  |   +0.99  721 |   -0.04 1609 |   +5.86  997 |  St. Bonaventure
 997  Macy Spencer              =  +0.94      314  |   -0.25 1743 |   +1.19  490 |   +7.16  910 |  VCU
 998  Alexis Cortez             =  +0.94      265  |   +0.81  847 |   +0.13 1427 |   +3.74 1174 |  Air Force
 999  Candace Kpetikou          =  +0.93      286  |   +0.47 1098 |   +0.46 1101 |   +8.50  819 |  UCF
1000  Gabriela Escorial Ferrero =  +0.93      145  |   +0.17 1357 |   +0.76  797 |   +4.67 1096 |  Seattle U


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Julia Coleman             =  +0.93      257  |   +1.58  431 |   -0.65 2257 |   +8.00  850 |  UIC
1002  Kate Wernli               =  +0.92      191  |   +0.91  772 |   +0.02 1550 |   -0.99 1548 |  New Mexico
1003  Ellie McDermid            =  +0.92      314  |   +0.09 1427 |   +0.84  745 |   +0.14 1462 |  Bradley
1004  ZaRihanna Rudolph         =  +0.92      164  |   +1.09  663 |   -0.17 1762 |   +1.96 1303 |  Jacksonville
1005  Whitney Stafford          =  +0.92      226  |   +0.02 1493 |   +0.90  680 |   -2.62 1676 |  Kent St.
1006  Shakira Gresham           =  +0.92      155  |   -0.19 1691 |   +1.11  537 |   -2.19 1636 |  Longwood
1007  Jalayah Ingram            =  +0.92      154  |   +1.21  598 |   -0.29 1909 |  +14.39  536 |  Texas Tech
1008  Gabby Casey               =  +0.92      238  |   +0.84  823 |   +0.08 1481 |   -2.41 1658 |  Saint Joseph's
1009  Emmy Stout                =  +0.92      175  |   -0.50 2008 |   +1.42  384 |   -0.61 1520 |  Liberty
1010  Vivian Iwuchukwu          =  +0.91      269  |   +1.39  515 |   -0.47 2083 |   +3.94 1154 |  Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Stella Szabo              =  +0.91      169  |   +1.20  605 |   -0.29 1904 |   -5.30 1889 |  Pacific
1012  Katie Diao                =  +0.91      117  |   +0.58 1020 |   +0.33 1217 |   +3.77 1168 |  Yale
1013  Lilli Onnela              =  +0.91      200  |   -0.05 1556 |   +0.95  641 |   +0.90 1386 |  Davidson
1014  Janessa Kelley            =  +0.91      136  |   +0.03 1476 |   +0.87  703 |   -9.19 2172 |  Alabama A&M
1015  Jenna Lawrence            =  +0.90       89  |   +0.90  778 |   +0.01 1563 |  +18.40  409 |  Clemson
1016  Sara Caetano              =  +0.90      214  |   +1.09  662 |   -0.19 1785 |   +3.69 1178 |  Bowling Green
1017  Claire Sheppard           =  +0.90      143  |   +0.44 1120 |   +0.46 1100 |   +1.42 1341 |  South Dakota St.
1018  Molly Ladwig              =  +0.90      137  |   +0.27 1264 |   +0.62  926 |   +6.71  935 |  Arizona
1019  Michelle Ugwah            =  +0.90      137  |   -0.46 1974 |   +1.36  409 |   +9.83  737 |  Eastern Ky.
1020  Kennedy Henry             =  +0.90      328  |   +1.74  372 |   -0.84 2429 |   -1.46 1588 |  Villanova


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Amaya Williams            =  +0.89      111  |   +0.31 1239 |   +0.59  964 |  +22.16  301 |  Arizona St.
1022  Elli Guiney               =  +0.89      271  |   -0.71 2200 |   +1.60  306 |   +2.75 1234 |  Pepperdine
1023  Sofia Munoz               =  +0.89      140  |   +1.10  658 |   -0.21 1816 |  +11.11  674 |  Georgia Tech
1024  Athena Tomlinson          =  +0.89      346  |   +0.13 1387 |   +0.76  801 |   +2.67 1242 |  Boston College
1025  Shannon Blacher           =  +0.89      210  |   +0.03 1482 |   +0.86  722 |   -9.49 2189 |  Southern Ind.
1026  Kate Amelotte             =  +0.89      133  |   -0.62 2108 |   +1.50  347 |   +3.70 1177 |  Creighton
1027  Mya Pauldo                =  +0.88      208  |   -0.86 2342 |   +1.74  259 |  +16.56  464 |  Rutgers
1028  Ella Johnson              =  +0.88      114  |   -0.40 1902 |   +1.27  447 |   +0.28 1446 |  Montana St.
1029  Hayven Smith              =  +0.88      191  |   +1.25  583 |   -0.38 1998 |   +3.14 1211 |  Western Ky.
1030  Amiya Moses               =  +0.87      162  |   +0.14 1380 |   +0.73  833 |   -2.65 1682 |  La Salle


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Piper Engelby             =  +0.86      266  |   -0.24 1734 |   +1.10  541 |   +5.93  988 |  NJIT
1032  Anne Bair                 =  +0.86      237  |   +1.19  609 |   -0.33 1952 |   +1.33 1345 |  George Washington
1033  Miriley Simon             =  +0.86      160  |   +0.86  807 |   -0.00 1577 |   +1.21 1359 |  North Dakota St.
1034  Caroline Dotsey           =  +0.86      229  |   +0.99  717 |   -0.13 1730 |   -1.19 1570 |  Massachusetts
1035  Jania Akins               =  +0.85       80  |   -0.28 1768 |   +1.14  526 |   -0.17 1480 |  Canisius
1036  Abby Tuttle               =  +0.85      217  |   +0.93  755 |   -0.07 1641 |   -9.27 2179 |  UNI
1037  Jelena Bulajic            =  +0.85      312  |   +1.11  650 |   -0.26 1860 |   +5.90  989 |  Purdue
1038  Kyra Anderson             =  +0.85      193  |   +0.81  849 |   +0.04 1526 |  +19.31  382 |  Texas St.
1039  Idara Udo                 =  +0.84      197  |   +0.05 1462 |   +0.79  769 |   +0.27 1448 |  UTSA
1040  Kendall Perry             =  +0.84      119  |   -0.19 1689 |   +1.03  590 |  +12.12  631 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Amirah Anderson           =  +0.84      278  |   +1.78  349 |   -0.94 2507 |  +21.04  337 |  Alabama
1042  Jayden McBride            =  +0.84      123  |   +0.85  819 |   -0.01 1584 |   +7.20  907 |  App State
1043  Krista Lukasevica         =  +0.84      160  |   +0.24 1285 |   +0.60  955 |   +4.86 1076 |  UTEP
1044  Gabby White               =  +0.84      198  |   +0.89  785 |   -0.05 1620 |   +8.40  825 |  North Carolina
1045  Anna Gooden               =  +0.84      210  |   +0.23 1296 |   +0.60  949 |   +9.20  786 |  Kansas
1046  Reganne Reardon           =  +0.84      215  |   +1.01  712 |   -0.17 1767 |   +2.71 1239 |  Army West Point
1047  Allie Ziebell             =  +0.83      137  |   +1.10  656 |   -0.27 1876 |   +9.63  756 |  UConn
1048  Grace McDonough           =  +0.83      233  |   +0.67  950 |   +0.16 1393 |   +7.46  888 |  James Madison
1049  Regan Williams            =  +0.83      144  |   +0.63  986 |   +0.19 1363 |   +8.14  836 |  Kansas
1050  Mia Kalich                =  +0.83      209  |   +0.38 1167 |   +0.45 1111 |   +3.71 1176 |  Youngstown St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Heloisa Carrera           =  +0.82      170  |   +0.11 1407 |   +0.72  843 |  +19.62  371 |  Arizona St.
1052  Jessica Ajayi             =  +0.82      135  |   +0.80  852 |   +0.02 1548 |   +8.00  851 |  San Diego
1053  Alannah Nerocker          =  +0.82      140  |   -1.05 2480 |   +1.87  208 |   -0.46 1504 |  Bethune-Cookman
1054  Justice Tramble           =  +0.82      184  |   +1.41  497 |   -0.59 2196 |   +4.87 1074 |  Northeastern
1055  Addie Biel                =  +0.82      134  |   +0.84  825 |   -0.02 1591 |   +6.71  934 |  App State
1056  Maggie Taylor             =  +0.82      104  |   +0.37 1176 |   +0.44 1114 |   -3.08 1719 |  Drake
1057  Sofia Alonso              =  +0.81      284  |   +2.01  281 |   -1.20 2688 |   +7.71  872 |  California Baptist
1058  Ramiah Augurson           =  +0.81      166  |   -0.32 1809 |   +1.13  529 |  +10.40  708 |  Southern Miss.
1059  Lucia France              =  +0.81      130  |   +0.39 1160 |   +0.42 1129 |   +4.28 1126 |  ETSU
1060  Rose Simpson              =  +0.81      163  |   +0.53 1054 |   +0.28 1267 |   +4.17 1134 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Jovi Lefotu               =  +0.81      208  |   -0.61 2104 |   +1.42  383 |   -3.47 1744 |  Hawaii
1062  Natalie Fox               =  +0.81      188  |   -0.67 2154 |   +1.47  361 |   +4.85 1077 |  William & Mary
1063  Taylah Murtagh            =  +0.80      200  |   +0.15 1371 |   +0.65  897 |   -2.05 1626 |  Manhattan
1064  Makena Christian          =  +0.80      101  |   +0.17 1356 |   +0.63  912 |  +19.34  380 |  Minnesota
1065  Amandine Amorich          =  +0.80      184  |   -0.24 1731 |   +1.04  583 |   +4.69 1094 |  Loyola Maryland
1066  Stella Sakalas            =  +0.80       88  |   +1.37  525 |   -0.57 2182 |  +19.13  390 |  BYU
1067  Madison Howard            =  +0.80      185  |   +1.08  666 |   -0.29 1901 |   +9.09  790 |  Syracuse
1068  Olivia Ostoni             =  +0.80      146  |   +0.28 1260 |   +0.52 1032 |   -0.92 1544 |  La Salle
1069  Shadasia Brackens         =  +0.80      234  |   +0.77  880 |   +0.03 1539 |   -1.49 1590 |  Old Dominion
1070  Key Roseby                =  +0.79      327  |   +1.56  433 |   -0.77 2375 |   +8.07  844 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Mauriana Hashemian-Orr    =  +0.79       77  |   +0.53 1052 |   +0.26 1291 |  +13.60  571 |  UC Santa Barbara
1072  Emilia Coleman            =  +0.79      175  |   -0.14 1638 |   +0.93  664 |   -2.96 1706 |  La Salle
1073  Layla Hays                =  +0.79       81  |   -0.08 1587 |   +0.87  702 |  +21.83  313 |  Iowa
1074  Morgan Trigueiro          =  +0.79      139  |   +0.75  891 |   +0.04 1523 |   +4.11 1140 |  Southern Utah
1075  Nastja Claessens          =  +0.79      394  |   -0.36 1867 |   +1.15  518 |  +10.30  711 |  Kansas St.
1076  Zara Russell              =  +0.78      149  |   +0.88  792 |   -0.09 1671 |  +15.62  499 |  California
1077  Pien Steenbergen          =  +0.78      156  |   -0.05 1558 |   +0.83  747 |  +11.28  664 |  Texas A&M
1078  Marisa Frost              =  +0.78      215  |   +1.60  425 |   -0.82 2413 |   -0.48 1507 |  North Dakota St.
1079  Brooke Winchester         =  +0.78      145  |   +0.43 1137 |   +0.35 1198 |   +1.36 1344 |  North Florida
1080  Lizzy Gruber              =  +0.78      247  |   +1.30  560 |   -0.52 2126 |   +0.32 1439 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Sarah Owona               =  +0.77      224  |   +0.56 1029 |   +0.21 1348 |   +8.90  802 |  Chattanooga
1082  Kiera Pemberton           =  +0.77      217  |   +0.54 1045 |   +0.23 1323 |   +4.22 1131 |  San Diego
1083  CJ Latta                  =  +0.77      173  |   +0.96  739 |   -0.19 1786 |   +3.47 1191 |  Boise St.
1084  Isaline Alexander         =  +0.77       77  |   +0.35 1195 |   +0.42 1131 |  +27.95  152 |  Michigan St.
1085  Yakiya Milton             =  +0.77       89  |   +0.43 1130 |   +0.33 1216 |  +18.02  418 |  Clemson
1086  Savanna Creal             =  +0.76      212  |   +0.64  976 |   +0.12 1438 |   +1.91 1307 |  Vermont
1087  JaNyla Bush               =  +0.76      192  |   -0.99 2438 |   +1.75  256 |   +5.68 1007 |  Missouri St.
1088  Angela Williams           =  +0.76      195  |   +0.45 1115 |   +0.31 1243 |   +5.68 1008 |  UMBC
1089  Salma Khedr               =  +0.75      221  |   -0.45 1960 |   +1.21  478 |   +7.25  903 |  UIC
1090  NYA.ROBERTSON             =  +0.75      117  |   +0.85  816 |   -0.10 1677 |  +16.18  475 |  Tennessee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Amourie Porter            =  +0.75      268  |   +0.64  981 |   +0.11 1444 |   +8.03  847 |  South Fla.
1092  Tyonna Bailey             =  +0.75      333  |   +0.53 1050 |   +0.22 1336 |   +6.48  947 |  Saint Louis
1093  Arianna Jackson           =  +0.75      277  |   -0.02 1533 |   +0.77  788 |  +15.28  504 |  Iowa St.
1094  Neleigh Gessert           =  +0.75      206  |   +0.61  995 |   +0.14 1416 |   +1.54 1331 |  Creighton
1095  Mackenzie Wright-Rawls    =  +0.75      214  |   -0.32 1810 |   +1.07  562 |   +6.66  938 |  NJIT
1096  Kameryn Dorsey            =  +0.75      233  |   -0.03 1540 |   +0.78  784 |   +1.91 1309 |  Binghamton
1097  Belle Ratliff             =  +0.75      171  |   +0.38 1168 |   +0.37 1184 |   -0.23 1482 |  North Florida
1098  Jayci Rath                =  +0.74      128  |   -0.31 1798 |   +1.05  573 |   +6.41  952 |  St. Thomas (MN)
1099  Chloe Dix                 =  +0.74      138  |   +0.81  850 |   -0.06 1633 |   +4.42 1112 |  Columbia
1100  Kyndal Graham             =  +0.74      141  |   +0.41 1146 |   +0.33 1222 |   +6.42  950 |  North Texas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Tatum Woodson             =  +0.74      173  |   -0.01 1521 |   +0.75  806 |   -6.16 1962 |  Belmont
1102  Reagan Wilson             =  +0.74      150  |   +0.64  983 |   +0.10 1461 |   +2.59 1250 |  Toledo
1103  Natalia Martinez          =  +0.74      320  |   +0.03 1474 |   +0.70  856 |   +1.14 1368 |  San Diego St.
1104  Lynn Peters               =  +0.74       90  |   +0.71  917 |   +0.03 1534 |   +2.70 1240 |  Liberty
1105  Ally Hollifield           =  +0.74      239  |   -0.22 1717 |   +0.96  640 |   +9.24  785 |  Western Caro.
1106  Angeliki Ziaka            =  +0.74      268  |   -0.38 1888 |   +1.12  535 |   +1.51 1333 |  UC Davis
1107  Saniya Jackson            =  +0.74      182  |   +1.41  498 |   -0.67 2274 |   -7.60 2056 |  Troy
1108  Cerina Rolle              =  +0.74      255  |   +1.12  647 |   -0.38 2004 |   -2.21 1638 |  FGCU
1109  Brittany Harshaw          =  +0.73      275  |   +0.35 1194 |   +0.38 1172 |   +9.47  765 |  Kansas
1110  Kaemyn Bekemeier          =  +0.72      293  |   -0.70 2193 |   +1.42  382 |   +4.83 1080 |  Missouri St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Peris Smith               =  +0.72      140  |   +0.06 1450 |   +0.66  890 |   -3.46 1743 |  Campbell
1112  Julia Corsentino          =  +0.72      162  |   +1.42  488 |   -0.70 2305 |   -0.49 1509 |  Marist
1113  Brooke Suttle             =  +0.71      277  |   +0.66  955 |   +0.05 1514 |   +6.20  970 |  Penn
1114  Allie Daniels             =  +0.71      196  |   +1.35  530 |   -0.64 2237 |   -8.79 2139 |  Wright St.
1115  Stella Lockhart           =  +0.71      113  |   +0.33 1208 |   +0.38 1163 |   +7.54  882 |  Georgetown
1116  Payton Muma               =  +0.70      165  |   +1.34  539 |   -0.64 2244 |   -6.31 1968 |  Wyoming
1117  Millie Pearson            =  +0.70      116  |   +0.92  757 |   -0.22 1830 |   -7.24 2040 |  Morehead St.
1118  Mariyah Noel              =  +0.70      151  |   -0.67 2159 |   +1.37  401 |   +5.04 1061 |  Kansas
1119  Reese Zemitis             =  +0.70      290  |   +0.92  756 |   -0.23 1837 |   +1.00 1378 |  Bucknell
1120  Delaney White             =  +0.70      160  |   -0.40 1908 |   +1.10  551 |   +4.24 1127 |  UC Irvine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Emma Briggs               =  +0.69      263  |   -0.15 1652 |   +0.84  736 |   +7.37  894 |  Furman
1122  Kaleigh Thompson          =  +0.69      156  |   +0.90  779 |   -0.20 1806 |  +11.34  659 |  Louisiana Tech
1123  Kimora Hughes             =  +0.69      157  |   -1.21 2597 |   +1.90  196 |   -2.40 1656 |  Troy
1124  Mya Kone                  =  +0.69      276  |   -0.70 2196 |   +1.39  396 |   +1.16 1364 |  Middle Tenn.
1125  Tatum West                =  +0.69      201  |   +0.29 1246 |   +0.39 1156 |   -2.19 1637 |  Northern Colo.
1126  Jordan Barnes             =  +0.69       96  |   +0.86  809 |   -0.17 1771 |   +5.53 1018 |  Rider
1127  Claire Fraser             =  +0.68      278  |   +0.80  854 |   -0.12 1704 |   +0.75 1400 |  Seattle U
1128  Izzy Sullivan             =  +0.68      121  |   +0.58 1021 |   +0.11 1454 |   -4.91 1867 |  Nevada
1129  Macey Fegan               =  +0.68      272  |   +1.05  683 |   -0.37 1994 |   -8.55 2124 |  Akron
1130  Brooke Nichelson          =  +0.68      116  |   +0.27 1263 |   +0.40 1144 |   +9.13  789 |  Eastern Ky.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Ella Wigal                =  +0.68      136  |   -1.08 2498 |   +1.76  249 |   +0.35 1435 |  Winthrop
1132  Delilah Soltys            =  +0.68      233  |   -0.36 1860 |   +1.04  585 |   +5.87  994 |  James Madison
1133  McKayla Hosley            =  +0.67      165  |   +0.64  979 |   +0.03 1531 |   -2.61 1675 |  Longwood
1134  Sanaa Tripp               =  +0.67      131  |   -0.14 1637 |   +0.81  758 |  +13.87  559 |  St. John's (NY)
1135  Anyla Herbert             =  +0.67      261  |   +0.82  843 |   -0.15 1747 |   -0.07 1470 |  Iona
1136  Aubrie Kierscht           =  +0.67      118  |   -0.70 2190 |   +1.37  407 |   +5.24 1042 |  USC Upstate
1137  Ella Trinkaus             =  +0.66      128  |   +0.29 1250 |   +0.37 1177 |   +4.48 1108 |  St. Bonaventure
1138  Reagan Bender             =  +0.66       97  |   -0.11 1613 |   +0.77  786 |  +23.34  264 |  Louisville
1139  Zeryhia Aokuso            =  +0.66      199  |   +0.89  787 |   -0.22 1832 |   +5.78 1004 |  Gonzaga
1140  Jada Williams             =  +0.66      144  |   +1.63  414 |   -0.97 2530 |   -0.79 1534 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Marta Moscarella          =  +0.66      142  |   +0.82  841 |   -0.16 1755 |   +8.41  824 |  Xavier
1142  Kamryn Doty               =  +0.66      220  |   -0.52 2027 |   +1.18  497 |   +0.32 1441 |  Elon
1143  Deniya Prawl              =  +0.66      112  |   -0.66 2144 |   +1.32  431 |  +23.06  279 |  Louisville
1144  Gia Vukona                =  +0.66      107  |   -0.18 1680 |   +0.84  741 |   +3.45 1194 |  Idaho St.
1145  Rylie Hite                =  +0.66      166  |   +0.88  794 |   -0.22 1822 |   -4.42 1822 |  East Carolina
1146  Meghan Schultz            =  +0.66      158  |   -0.21 1709 |   +0.87  704 |   +3.90 1157 |  Green Bay
1147  E'Marriha Johnson         =  +0.66      100  |   +0.99  722 |   -0.33 1946 |  +10.80  688 |  Louisiana Tech
1148  Lia Anderson              =  +0.66      122  |   +0.21 1313 |   +0.44 1115 |   +3.96 1152 |  Ga. Southern
1149  Shay Ijiwoye              =  +0.66      379  |   +0.86  805 |   -0.20 1807 |   -3.27 1725 |  Stanford
1150  Olivia Olson              =  +0.66      267  |   +0.32 1216 |   +0.33 1213 |   +1.68 1324 |  Marshall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Rebecca Osei-Owusu        =  +0.65      253  |   +0.60 1001 |   +0.05 1516 |   -8.45 2115 |  FDU
1152  Kimmie Hicks              =  +0.65      131  |   +0.58 1016 |   +0.07 1495 |  +11.34  658 |  UNCW
1153  Jada Gay                  =  +0.65      150  |   -0.37 1871 |   +1.01  603 |   +9.06  794 |  Southern Miss.
1154  Ashley Redd               =  +0.65      195  |   -0.42 1926 |   +1.07  561 |   +1.54 1330 |  Binghamton
1155  Karrington Asp            =  +0.65      200  |   +0.35 1193 |   +0.30 1255 |   -0.92 1545 |  North Dakota St.
1156  Sienna Dauer              =  +0.65      181  |   -0.36 1855 |   +1.00  613 |   +9.07  792 |  UNCW
1157  Xai Whitfield             =  +0.64      180  |   -0.39 1898 |   +1.04  587 |   +0.35 1437 |  Middle Tenn.
1158  Milana Nenadic            =  +0.64      107  |   +1.29  565 |   -0.65 2255 |   +0.72 1404 |  Seattle U
1159  Destinee Hooks            =  +0.64      287  |   +0.08 1434 |   +0.56  986 |  +10.90  683 |  Texas Tech
1160  Autumn McCall             =  +0.64      128  |   -0.01 1519 |   +0.65  900 |   +3.86 1160 |  St. Thomas (MN)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Aryelle Stevens           =  +0.64      165  |   +0.92  762 |   -0.28 1894 |  -11.09 2286 |  Georgia St.
1162  Francie Morris            =  +0.63      177  |   -0.58 2080 |   +1.22  472 |   -7.62 2058 |  Samford
1163  Ines Bettencourt          =  +0.63      269  |   -0.21 1710 |   +0.85  734 |   +4.51 1105 |  Gonzaga
1164  Kassidy Thompson          =  +0.63      171  |   +0.02 1490 |   +0.61  941 |   +7.73  871 |  New Hampshire
1165  Mearah Whitehead          =  +0.63      271  |   +0.78  875 |   -0.15 1746 |   -3.55 1749 |  Wofford
1166  Jorey Buwalda             =  +0.63      151  |   +0.63  988 |   +0.00 1572 |   +2.40 1268 |  Green Bay
1167  Shorna Preston            =  +0.63      112  |   -1.13 2550 |   +1.76  244 |   +5.78 1003 |  FIU
1168  Antonicia Moultrie        =  +0.63      143  |   -0.22 1714 |   +0.85  728 |   -0.46 1505 |  Ohio
1169  Dakota Nap                =  +0.63      151  |   -0.30 1788 |   +0.93  663 |   +6.22  968 |  Weber St.
1170  Kya Hurt                  =  +0.63      102  |   +1.02  700 |   -0.39 2012 |  +10.61  697 |  UCF


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Ariella Henigan           =  +0.63      291  |   -0.53 2033 |   +1.15  517 |   -0.16 1478 |  Howard
1172  Aili Tanke                =  +0.62      256  |   +0.10 1417 |   +0.53 1025 |   -7.79 2070 |  Nevada
1173  Trinity Rowe              =  +0.62      236  |   +1.25  582 |   -0.63 2231 |   +2.54 1255 |  Western Ky.
1174  Aubree Hupp               =  +0.62      216  |   -0.21 1706 |   +0.83  748 |   -1.41 1583 |  Canisius
1175  Averi Aaron               =  +0.62      234  |   +0.69  933 |   -0.07 1645 |   +5.98  983 |  Purdue
1176  Kennedy Harris            =  +0.62      212  |   +0.31 1237 |   +0.31 1236 |  +12.18  628 |  West Virginia
1177  Justice Zimmerman         =  +0.62      100  |   -0.56 2057 |   +1.18  502 |  +12.55  614 |  Western Caro.
1178  Chauncey Andersen         =  +0.62      143  |   +0.06 1449 |   +0.56  991 |   +9.39  769 |  UC Santa Barbara
1179  Haeli Tart                =  +0.62       81  |   +0.21 1317 |   +0.41 1140 |   +7.54  883 |  Southern Ill.
1180  Ada Toribio               =  +0.62      305  |   +0.51 1072 |   +0.10 1457 |   +7.83  856 |  VCU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Tahys Da Silva            =  +0.62      238  |   -0.39 1901 |   +1.01  609 |  +10.44  704 |  Texas Tech
1182  Krystal Arnason           =  +0.61      217  |   -0.05 1559 |   +0.66  885 |   +2.91 1221 |  Idaho St.
1183  Camryn O'Neil             =  +0.61      162  |   +0.19 1340 |   +0.42 1130 |   -6.56 1985 |  Jackson St.
1184  Janae Kent                =  +0.61      285  |   -0.01 1527 |   +0.62  925 |  +10.59  698 |  Texas A&M
1185  Aolani Woldai             =  +0.61      201  |   -0.67 2162 |   +1.28  446 |   +5.54 1017 |  UTEP
1186  Aicha Bah                 =  +0.61      159  |   +0.22 1307 |   +0.39 1162 |   -3.01 1710 |  Washington St.
1187  Amit Arieli               =  +0.61      169  |   +0.73  903 |   -0.12 1715 |   -4.94 1870 |  Campbell
1188  Nicole Ogun               =  +0.61      224  |   -0.12 1620 |   +0.73  835 |   -9.83 2207 |  Utah St.
1189  Jaidyn Gunter             =  +0.60      125  |   -0.15 1655 |   +0.76  803 |   +6.25  965 |  Cincinnati
1190  Kyara Champagne           =  +0.60      108  |   +0.93  751 |   -0.33 1953 |  -10.31 2234 |  Chicago St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Jordin Richardson         =  +0.58      130  |   -0.43 1932 |   +1.01  605 |   -2.27 1642 |  Radford
1192  Sophia Mindermann         =  +0.58      195  |   -0.10 1602 |   +0.68  875 |   -5.75 1929 |  Pacific
1193  Naylee Cortes             =  +0.58      140  |   -0.07 1577 |   +0.66  893 |   +9.73  746 |  UNCW
1194  Mahogany Chandler-Roberts =  +0.58      414  |   +1.35  532 |   -0.77 2373 |   +6.55  942 |  UCF
1195  Avery Sussex              =  +0.58      290  |   +0.70  925 |   -0.12 1713 |   +1.10 1371 |  UC Davis
1196  Sharnecce Currie-Jelks    =  +0.58      281  |   +1.10  659 |   -0.52 2131 |   +6.70  936 |  Murray St.
1197  Courtney Smith            =  +0.58      129  |   +0.70  923 |   -0.12 1717 |   -5.96 1945 |  Morehead St.
1198  Alex Couch                =  +0.58       81  |   +0.84  824 |   -0.26 1862 |   -0.96 1547 |  Drake
1199  Maya Aguilar              =  +0.58      121  |   +0.33 1207 |   +0.25 1306 |   -1.65 1604 |  Mercyhurst
1200  Morgan Hawkins            =  +0.57      148  |   +0.74  896 |   -0.17 1763 |  -17.12 2597 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Angelina Hodgens          =  +0.57       95  |   -0.25 1745 |   +0.82  753 |   -8.37 2106 |  Sacred Heart
1202  Kloe Froebe               =  +0.56      259  |   +0.80  858 |   -0.24 1841 |  +11.98  640 |  Colorado St.
1203  Kaitlyn Duhon             =  +0.56      245  |   +0.66  962 |   -0.10 1681 |   +7.40  891 |  Auburn
1204  Madisyn Jordan            =  +0.56      113  |   -0.06 1567 |   +0.62  938 |   +9.15  788 |  Wake Forest
1205  Isla Juffermans           =  +0.56      168  |   +0.23 1295 |   +0.32 1224 |   -1.83 1612 |  Col. of Charleston
1206  Tanyuel Welch             =  +0.56      232  |   +1.23  591 |   -0.68 2281 |   +8.62  812 |  Missouri
1207  Addisen Mastriano         =  +0.56       92  |   +0.08 1432 |   +0.48 1078 |   -3.31 1729 |  Detroit Mercy
1208  Emma Hart                 =  +0.56      153  |   -0.22 1713 |   +0.77  789 |  -14.17 2461 |  Denver
1209  Shamira Morton            =  +0.55      155  |   +1.56  435 |   -1.00 2556 |   -1.11 1558 |  Seton Hall
1210  Brecken Snotherly         =  +0.55      358  |   +0.16 1370 |   +0.40 1150 |   +7.73  870 |  High Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Ande'a Cherisier          =  +0.55       92  |   +0.29 1253 |   +0.26 1286 |  +21.51  323 |  Pittsburgh
1212  Sophie Hawkinson          =  +0.55      179  |   +0.71  915 |   -0.16 1761 |   -1.33 1579 |  North Dakota St.
1213  Greta Ramon               =  +0.55      122  |   -0.08 1585 |   +0.63  914 |   -4.22 1809 |  North Ala.
1214  Eleecia Carter            =  +0.55      145  |   +0.40 1155 |   +0.15 1403 |   +5.18 1047 |  UAB
1215  Mason Quinn               =  +0.55      229  |   +1.42  490 |   -0.87 2449 |   +4.19 1133 |  Boise St.
1216  Gracyn Lovette            =  +0.55      303  |   +0.58 1018 |   -0.03 1600 |   -0.60 1519 |  Lehigh
1217  Alicia Mitchell           =  +0.54       95  |   +0.30 1245 |   +0.25 1303 |   +7.24  904 |  Columbia
1218  Keiara Gregory            =  +0.54      112  |   -0.64 2133 |   +1.18  491 |   +3.78 1166 |  Bethune-Cookman
1219  Kaylinn Bethea            =  +0.54      149  |   +1.23  594 |   -0.69 2291 |   -2.68 1684 |  Saint Joseph's
1220  Chelsea Bishop            =  +0.54      148  |   +0.63  987 |   -0.09 1675 |   +1.18 1361 |  UT Arlington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Soma Okolo                =  +0.54      100  |   +0.18 1345 |   +0.36 1190 |  +23.05  280 |  Miami (FL)
1222  Shakara McCline           =  +0.54      166  |   -0.47 1976 |   +1.01  611 |   +7.74  869 |  Southern Ill.
1223  Eleonora Villa            =  +0.54      301  |   -0.07 1578 |   +0.61  940 |   -4.43 1824 |  Washington St.
1224  Luna Ueda                 =  +0.54      242  |   +0.06 1446 |   +0.47 1081 |   +7.20  906 |  Eastern Ky.
1225  Elisha Dykstra            =  +0.53      105  |   -0.34 1827 |   +0.87  708 |   -3.81 1773 |  Lindenwood
1226  Komari Booker             =  +0.53       90  |   +0.72  908 |   -0.19 1789 |   +4.29 1124 |  NIU
1227  Kira Reynolds             =  +0.53      145  |   -0.39 1894 |   +0.92  672 |  +12.05  634 |  Colorado
1228  Olivia O'Meally           =  +0.53      103  |   -0.44 1941 |   +0.97  631 |   +6.50  944 |  NJIT
1229  Jovana Jevtovic           =  +0.53      109  |   +0.32 1218 |   +0.21 1354 |  +15.73  490 |  California
1230  Chaney Spencer            =  +0.53      167  |   +0.05 1459 |   +0.47 1082 |  +16.41  469 |  Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Hailee Swain              =  +0.52      396  |   +0.39 1158 |   +0.13 1423 |   -3.60 1754 |  Stanford
1232  E'Zaria Adams             =  +0.52      162  |   +1.76  365 |   -1.24 2714 |   +1.17 1363 |  IU Indy
1233  Maggie Cavanaugh          =  +0.52      294  |   -0.06 1568 |   +0.58  970 |   +5.47 1020 |  New Hampshire
1234  Sadie Sin                 =  +0.52      212  |   +1.00  715 |   -0.48 2097 |   +4.16 1136 |  UC San Diego
1235  Taja Bennett              =  +0.52       86  |   +0.25 1277 |   +0.26 1285 |   +3.16 1210 |  SFA
1236  Izzy Adams                =  +0.52      190  |   -0.34 1828 |   +0.85  725 |   +7.14  912 |  Bryant
1237  Kamille Brown             =  +0.52      200  |   +1.48  466 |   -0.96 2525 |   +1.79 1317 |  Western Ky.
1238  Samara Morrow             =  +0.52      145  |   +1.49  457 |   -0.98 2534 |  +10.82  686 |  Abilene Christian
1239  Evelyn Shane              =  +0.52      187  |   +0.65  968 |   -0.14 1734 |   +6.78  930 |  Saint Louis
1240  Erica Moon                =  +0.52      262  |   +0.13 1385 |   +0.38 1167 |   +3.91 1156 |  Georgia Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Amya Moody                =  +0.51       99  |   +0.30 1241 |   +0.21 1345 |   -1.65 1603 |  CSUN
1242  Talia Maxwell             =  +0.51      180  |   +1.70  388 |   -1.19 2686 |   -0.69 1527 |  Cal St. Fullerton
1243  Ally Timm                 =  +0.50      299  |   +1.12  646 |   -0.62 2217 |   +9.62  758 |  DePaul
1244  Caitie Gingras            =  +0.50       93  |   +1.24  585 |   -0.74 2345 |   -1.76 1609 |  Eastern Wash.
1245  Trinity Moore             =  +0.50      232  |   +0.12 1395 |   +0.38 1170 |   +5.03 1062 |  James Madison
1246  Jayla Hearp               =  +0.50      202  |   +0.85  820 |   -0.35 1973 |   -3.77 1770 |  East Carolina
1247  Kyra Bruyndoncx           =  +0.50      239  |   +0.39 1162 |   +0.11 1446 |   +0.89 1387 |  Davidson
1248  Aurora Almón              =  +0.50       96  |   -0.33 1826 |   +0.83  751 |   +9.87  733 |  Florida
1249  Alyvia McCorkle           =  +0.50      204  |   +0.84  821 |   -0.35 1970 |  +15.13  508 |  Houston
1250  Julia Leach               =  +0.50      192  |   -0.73 2229 |   +1.23  466 |   +2.47 1262 |  Air Force


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Danae Powell              =  +0.49      183  |   -1.59 2845 |   +2.08  139 |  +10.38  709 |  LMU (CA)
1252  Alli Zajac                =  +0.49      116  |   +1.11  653 |   -0.61 2209 |  -10.40 2243 |  Eastern Mich.
1253  Holly Ensoll              =  +0.49       76  |   -0.38 1885 |   +0.87  709 |   +4.02 1145 |  UC Davis
1254  Ari Woodard               =  +0.49      232  |   +1.19  610 |   -0.70 2308 |   -0.28 1490 |  Seton Hall
1255  Angela Carroll            =  +0.49      165  |   +0.31 1235 |   +0.18 1375 |   +2.33 1272 |  Arkansas St.
1256  Khloe Ford                =  +0.49      249  |   +1.29  563 |   -0.81 2404 |   +7.39  892 |  Missouri
1257  Carletta Bennett          =  +0.49      287  |   +0.21 1321 |   +0.28 1265 |   +0.67 1411 |  Binghamton
1258  Miyah Brown               =  +0.48      261  |   +0.32 1221 |   +0.17 1390 |   +6.89  926 |  UIC
1259  Cambree Blackham          =  +0.48      229  |   -0.91 2383 |   +1.39  395 |   -1.55 1598 |  Utah Valley
1260  Danni Scully              =  +0.48      103  |   +0.97  728 |   -0.49 2104 |   +3.06 1215 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Taia McMechan             =  +0.48      153  |   +0.84  827 |   -0.36 1980 |   -1.81 1610 |  Sacred Heart
1262  Diamond Watters           =  +0.48      134  |   +0.78  874 |   -0.30 1921 |   -0.66 1525 |  Towson
1263  Marta Fernandez           =  +0.47      191  |   +0.31 1230 |   +0.16 1392 |   +2.95 1219 |  Cincinnati
1264  Hannah Linthacum          =  +0.47      195  |   +0.50 1080 |   -0.02 1598 |   +5.37 1029 |  Missouri St.
1265  Chloe Oliver              =  +0.47      262  |   +0.70  928 |   -0.22 1833 |   +2.86 1225 |  Cleveland St.
1266  Audrey Shindelar          =  +0.47      176  |   +0.74  897 |   -0.26 1864 |   -0.91 1543 |  South Dakota St.
1267  Anna Stromberg            =  +0.47      110  |   +0.57 1026 |   -0.10 1680 |   -1.81 1611 |  NIU
1268  Carmaya Bowman            =  +0.47      117  |   -0.22 1719 |   +0.69  865 |   -1.03 1550 |  Mercyhurst
1269  Nia Scott                 =  +0.47      207  |   -0.58 2071 |   +1.05  578 |   +6.97  925 |  Bryant
1270  Ericka Huggins            =  +0.47      107  |   +1.02  701 |   -0.55 2157 |   -0.75 1531 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Grace Sundback            =  +0.47      139  |   -0.31 1803 |   +0.78  778 |   +0.37 1433 |  Siena
1272  Abigail Casper            =  +0.47      150  |   +0.36 1190 |   +0.11 1450 |   -1.07 1556 |  Holy Cross
1273  Mable Doumbia             =  +0.47      150  |   -0.11 1610 |   +0.58  976 |   +1.51 1332 |  FIU
1274  Mahli Abdouch             =  +0.47      211  |   +0.90  776 |   -0.43 2055 |   -1.52 1591 |  South Dakota St.
1275  Ashleigh Connor           =  +0.47      257  |   +0.47 1100 |   -0.01 1583 |  +14.13  548 |  Iowa St.
1276  Jyah LoVett               =  +0.47      253  |   +0.05 1468 |   +0.42 1132 |   +0.05 1466 |  Toledo
1277  Neenah George             =  +0.46      207  |   +1.04  695 |   -0.58 2186 |   -4.77 1857 |  Northern Colo.
1278  Ivy Brown                 =  +0.46      191  |   -0.30 1783 |   +0.76  800 |   +9.44  767 |  Fresno St.
1279  Jeriyah Baines            =  +0.46       88  |   +0.50 1076 |   -0.05 1619 |   -4.53 1834 |  East Texas A&M
1280  J'Niya Weaver             =  +0.46      145  |   +1.15  630 |   -0.70 2302 |   -0.54 1515 |  Jacksonville


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Theresa Biladi            =  +0.45      252  |   +0.50 1083 |   -0.04 1610 |   -7.77 2068 |  FDU
1282  Vienna Murray             =  +0.45       85  |   +0.87  795 |   -0.42 2038 |  +22.50  293 |  Oklahoma
1283  Jordyn DeVaughn           =  +0.45      301  |   +0.54 1048 |   -0.09 1663 |   +2.81 1229 |  Air Force
1284  Quinn Vice                =  +0.45      230  |   +0.73  904 |   -0.28 1886 |   -5.47 1907 |  Drake
1285  Abbey Vallance            =  +0.45      142  |   -1.50 2797 |   +1.96  175 |   +2.64 1247 |  St. Thomas (MN)
1286  Grace Galbavy             =  +0.45      222  |   -1.31 2673 |   +1.76  245 |   +6.47  948 |  Wake Forest
1287  Caroline Mullins          =  +0.45      170  |   +1.01  706 |   -0.56 2175 |   +0.94 1383 |  Coastal Carolina
1288  Saniya Jones              =  +0.45       85  |   +0.32 1224 |   +0.13 1421 |   +1.44 1339 |  Howard
1289  Cate Carlson              =  +0.45      216  |   +0.05 1460 |   +0.39 1154 |   -1.29 1576 |  Radford
1290  Nila Giraud               =  +0.45      117  |   -0.32 1814 |   +0.77  792 |   +2.79 1232 |  Siena


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Stella Mavuanga           =  +0.44      148  |   +0.24 1284 |   +0.20 1359 |   +5.97  984 |  Xavier
1292  Zoe Stewart               =  +0.44      352  |   +0.06 1448 |   +0.38 1166 |   +0.14 1461 |  Howard
1293  Jala Wilson               =  +0.44      179  |   -0.66 2146 |   +1.10  542 |   +5.13 1049 |  Mercer
1294  Taryn Campbell            =  +0.44      200  |   +0.68  938 |   -0.24 1846 |   -5.73 1927 |  Central Conn. St.
1295  Alexis Leyva              =  +0.44      278  |   -0.34 1833 |   +0.78  775 |   -1.42 1584 |  Wichita St.
1296  Simone Pelish             =  +0.44      150  |   +0.74  895 |   -0.30 1911 |   +1.08 1372 |  Villanova
1297  Bella Pucci               =  +0.44      391  |   -0.09 1591 |   +0.53 1024 |   -0.38 1496 |  Binghamton
1298  Kirston Verhulst          =  +0.44      258  |   +0.25 1279 |   +0.19 1371 |   +0.21 1451 |  Middle Tenn.
1299  Cora Horvath              =  +0.44      208  |   +0.73  900 |   -0.30 1912 |   -2.31 1644 |  East Texas A&M
1300  Elizabeth Gentry          =  +0.44      211  |   -1.52 2804 |   +1.95  176 |   +0.28 1445 |  Utah Valley


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Luisa Vydrova             =  +0.43      231  |   -0.77 2253 |   +1.20  483 |   +0.04 1467 |  Yale
1302  Cherie Spencer            =  +0.43      224  |   +0.17 1358 |   +0.26 1287 |   +5.81 1000 |  North Texas
1303  Asha Nightingale          =  +0.43      124  |   +0.06 1451 |   +0.37 1175 |   +5.31 1034 |  Davidson
1304  Carla Viegas              =  +0.43      289  |   +0.71  918 |   -0.28 1892 |   +5.26 1040 |  Duquesne
1305  Claudia Clement Marsan    =  +0.42       82  |   +0.49 1088 |   -0.06 1634 |   +1.39 1342 |  Marist
1306  Anna Kunzwiler            =  +0.42      202  |   -0.07 1574 |   +0.49 1058 |   +0.67 1409 |  Bucknell
1307  Opal Bird                 =  +0.42      282  |   -0.21 1708 |   +0.63  917 |   +6.13  975 |  Wake Forest
1308  Meredith Tippner          =  +0.42      337  |   -0.13 1636 |   +0.55  997 |   +7.02  922 |  High Point
1309  Veronaye Charlton         =  +0.42      145  |   -0.40 1910 |   +0.82  752 |   +5.29 1036 |  Austin Peay
1310  JaKayla Thompson          =  +0.42      150  |   -1.21 2594 |   +1.63  292 |   -2.51 1665 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Emmah McAmis              =  +0.42      227  |   +0.99  720 |   -0.57 2179 |   +1.88 1312 |  ETSU
1312  Crislyn Rose              =  +0.41      301  |   +0.55 1040 |   -0.14 1735 |   +0.50 1421 |  Arkansas St.
1313  Ariadna Termis            =  +0.41      264  |   +0.16 1363 |   +0.25 1304 |   +2.41 1266 |  Georgia Tech
1314  Maria Burliga             =  +0.41      209  |   -0.69 2173 |   +1.10  544 |   +8.76  808 |  San Francisco
1315  Lauren Bailey             =  +0.41      101  |   -0.82 2303 |   +1.22  467 |  +10.40  707 |  Furman
1316  Sydney White              =  +0.40      204  |   -0.13 1633 |   +0.54 1012 |   +3.99 1148 |  Weber St.
1317  Kyndall Hunter            =  +0.40      304  |   +0.85  818 |   -0.44 2058 |   +5.40 1027 |  Purdue
1318  Kayleigh Heckel           =  +0.40       84  |   -0.30 1786 |   +0.70  854 |   +2.50 1257 |  UConn
1319  Celeste Harper            =  +0.40      185  |   +0.10 1415 |   +0.30 1248 |   -1.48 1589 |  Manhattan
1320  Dayana Mendes             =  +0.40      149  |   +0.67  952 |   -0.26 1866 |  +20.69  346 |  Miami (FL)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Emilie Brzoňová           =  +0.40       97  |   +0.31 1240 |   +0.09 1466 |   +1.28 1349 |  Virginia
1322  Addy Horsley              =  +0.39       88  |   -0.38 1889 |   +0.77  787 |   -1.03 1553 |  Utah St.
1323  Layla-J Cameron           =  +0.39       94  |   +0.17 1355 |   +0.22 1333 |   -4.09 1794 |  Central Ark.
1324  Anisa Akinola             =  +0.39      181  |   -1.39 2732 |   +1.78  238 |   -2.97 1707 |  Queens (NC)
1325  Xiao Zhang                =  +0.39      149  |   +0.19 1336 |   +0.20 1360 |  +13.95  553 |  Iowa St.
1326  Mia Broom                 =  +0.39      319  |   +0.19 1337 |   +0.20 1362 |   +4.01 1147 |  Columbia
1327  Olivia McGhee             =  +0.39      140  |   -0.36 1854 |   +0.74  818 |   +7.21  905 |  Virginia
1328  Khadee Hession            =  +0.39      185  |   +0.36 1186 |   +0.03 1543 |  +14.17  546 |  Tulane
1329  Diann Jackson             =  +0.38      172  |   +0.62  992 |   -0.24 1843 |   -5.18 1883 |  Buffalo
1330  Believe Tshibangu         =  +0.38      157  |   +0.20 1326 |   +0.18 1373 |  -10.12 2223 |  Eastern Mich.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Haven Joseph              =  +0.38      134  |   -0.56 2058 |   +0.94  652 |  -14.99 2509 |  Oral Roberts
1332  Avery Mier                =  +0.38       99  |   -0.64 2128 |   +1.02  601 |   -1.87 1614 |  Central Ark.
1333  Kayl Petersen             =  +0.38      263  |   +0.79  865 |   -0.41 2026 |   +0.92 1385 |  Marquette
1334  Lamiracle Lebon           =  +0.37      145  |   -0.14 1642 |   +0.52 1037 |   -5.00 1872 |  Pacific
1335  Tamia Watkins             =  +0.37      251  |   +0.44 1123 |   -0.07 1639 |   -0.31 1492 |  Elon
1336  Gina Nikola Pirjak        =  +0.37      194  |   -0.62 2110 |   +0.99  621 |  +14.37  538 |  Tulsa
1337  Breauna Ware              =  +0.37      273  |   -0.08 1586 |   +0.45 1109 |   +6.03  981 |  Wake Forest
1338  Akeelah Lafleur           =  +0.37       92  |   -0.35 1848 |   +0.72  838 |   +0.74 1401 |  Towson
1339  Macie Taylor              =  +0.37      280  |   +0.67  945 |   -0.31 1925 |   +2.47 1261 |  Cleveland St.
1340  Emily Eadie               =  +0.36      169  |   -0.19 1694 |   +0.56  995 |   +1.54 1329 |  Princeton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Caitlyn Martin            =  +0.36       84  |   -0.30 1792 |   +0.67  884 |   +4.41 1113 |  Fordham
1342  Bella Hasan               =  +0.36      128  |   +0.47 1106 |   -0.11 1692 |   -0.18 1481 |  Southern Utah
1343  Ines Zounia               =  +0.36      123  |   +0.65  965 |   -0.30 1910 |   +3.25 1204 |  Grand Canyon
1344  Fanta Kone                =  +0.35      197  |   -0.44 1943 |   +0.80  764 |   -2.75 1690 |  Sam Houston
1345  Grace Koepke              =  +0.35      136  |   -0.44 1935 |   +0.79  770 |   -4.37 1820 |  American
1346  Julia Wilson              =  +0.35      100  |   +0.97  735 |   -0.61 2213 |   +6.39  954 |  Gonzaga
1347  Kaylah Thornton           =  +0.35      205  |   -0.11 1611 |   +0.46 1098 |   -9.68 2198 |  Akron
1348  Madison Lepley            =  +0.34      131  |   -0.20 1699 |   +0.54 1009 |   -2.02 1622 |  Purdue Fort Wayne
1349  Raina McGowens            =  +0.34      259  |   +0.20 1329 |   +0.15 1407 |   +5.69 1006 |  Furman
1350  Hillary Dawson            =  +0.34      132  |   +0.18 1346 |   +0.16 1394 |   +9.91  729 |  Louisiana Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Madison Roman             =  +0.34      235  |   -0.03 1544 |   +0.37 1173 |   +2.88 1222 |  UAlbany
1352  Hilary Fuller             =  +0.34      118  |   -0.69 2171 |   +1.03  592 |  +11.02  676 |  Oregon
1353  Grace Booth               =  +0.34      210  |   -0.19 1697 |   +0.53 1017 |   -0.08 1471 |  USC Upstate
1354  Ebbony Wilson             =  +0.34       78  |   +0.47 1105 |   -0.13 1728 |  +10.65  692 |  UNCW
1355  Reagan Hurst              =  +0.34      165  |   +1.17  621 |   -0.83 2418 |   -1.17 1565 |  Massachusetts
1356  Paige Kohler              =  +0.34      190  |   -0.63 2121 |   +0.97  634 |   +2.08 1295 |  Fairfield
1357  Indiah Hutchinson         =  +0.34       89  |   +0.59 1012 |   -0.25 1857 |   -0.86 1539 |  Howard
1358  Morgan Maldonado          =  +0.34      207  |   +0.63  989 |   -0.29 1902 |   +4.29 1125 |  Boise St.
1359  Evelyn McKnight           =  +0.33      204  |   +0.65  967 |   -0.32 1942 |   +1.98 1300 |  Youngstown St.
1360  Nilah Rivera              =  +0.33       90  |   +0.06 1455 |   +0.28 1269 |   -3.92 1781 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Maja Rohkohl              =  +0.33      108  |   +0.03 1478 |   +0.30 1250 |   +7.42  889 |  Duquesne
1362  Lorena Awou               =  +0.33      101  |   +0.37 1174 |   -0.05 1617 |  +22.99  281 |  Baylor
1363  Alexandra Cummins         =  +0.33      190  |   +0.48 1095 |   -0.15 1754 |   +2.14 1289 |  UC San Diego
1364  J'Adore Young             =  +0.32      256  |   +0.82  840 |   -0.50 2106 |   -3.04 1715 |  Providence
1365  AVERY.HURST               =  +0.32      231  |   +0.74  893 |   -0.42 2040 |   -9.89 2212 |  Kansas City
1366  Elyn Bowers               =  +0.32      238  |   +0.95  746 |   -0.63 2227 |   +0.16 1458 |  Eastern Wash.
1367  Ilse de Vries             =  +0.32      155  |   +0.20 1330 |   +0.12 1431 |   -1.94 1619 |  Stanford
1368  Jim'Miyah Branton         =  +0.32      162  |   -0.77 2257 |   +1.09  555 |   +6.54  943 |  Austin Peay
1369  Grace Foster              =  +0.32      208  |   +0.36 1180 |   -0.05 1621 |   +4.24 1129 |  Boise St.
1370  Madison Austin            =  +0.31      110  |   +0.78  872 |   -0.47 2076 |  +12.00  638 |  Illinois St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Micah O'Dell              =  +0.31      264  |   -1.12 2546 |   +1.44  374 |   +3.26 1201 |  Mercer
1372  Eanae Dagons              =  +0.31      209  |   -0.33 1821 |   +0.64  908 |   +3.62 1184 |  Indiana St.
1373  Olivia Leung              =  +0.31      329  |   +0.44 1125 |   -0.13 1719 |   +0.84 1393 |  Dayton
1374  Esther Rodellar           =  +0.31      166  |   +0.19 1335 |   +0.12 1439 |   -3.72 1765 |  Sam Houston
1375  Grace Nelson              =  +0.31      149  |   -0.09 1597 |   +0.40 1148 |  +11.70  648 |  Illinois St.
1376  Madison Eddings           =  +0.30      117  |   +0.25 1276 |   +0.04 1522 |   -6.74 2001 |  Jackson St.
1377  Laia Crespin Pastor       =  +0.30      264  |   +0.66  957 |   -0.37 1989 |   +4.88 1073 |  VCU
1378  Keira Scott               =  +0.29      190  |   -0.35 1849 |   +0.65  899 |  +12.02  635 |  Syracuse
1379  Shirel Nahum              =  +0.29      199  |   +0.44 1127 |   -0.14 1742 |   +3.09 1212 |  UC Irvine
1380  Aubrey Hishaw             =  +0.29      167  |   +0.03 1485 |   +0.27 1282 |  -13.00 2411 |  Oral Roberts


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Georgia Simonsen          =  +0.29      200  |   -0.16 1662 |   +0.45 1104 |   -1.87 1615 |  Radford
1382  Laura Hauge               =  +0.29      142  |   -0.01 1528 |   +0.30 1249 |   +2.71 1238 |  St. Thomas (MN)
1383  Mackenzie Chatfield       =  +0.29      288  |   +0.55 1039 |   -0.27 1868 |   -4.44 1826 |  Washington St.
1384  Ava Card                  =  +0.29      130  |   +0.82  836 |   -0.54 2147 |   +9.87  732 |  Chattanooga
1385  Mary Amoateng             =  +0.28      377  |   -0.04 1555 |   +0.33 1221 |   +3.31 1199 |  George Mason
1386  Madison Fitzgibbon        =  +0.28      259  |   +0.84  826 |   -0.55 2161 |   -1.55 1596 |  Milwaukee
1387  Jazmyne Jackson           =  +0.28      241  |   +1.30  558 |   -1.01 2569 |   -0.26 1489 |  Louisiana
1388  Tristan Rickenbacker      =  +0.28      143  |   +0.43 1136 |   -0.15 1750 |   -3.38 1732 |  East Carolina
1389  Olivia Rodrigues          =  +0.28      183  |   -0.47 1987 |   +0.75  807 |   -2.45 1662 |  Providence
1390  Adama Badjie Coly         =  +0.27      133  |   +0.24 1286 |   +0.03 1532 |   -0.26 1488 |  FIU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Amaya Redd                =  +0.27      183  |   -0.36 1852 |   +0.62  929 |   -0.47 1506 |  Tennessee Tech
1392  Nevaeh Lucious            =  +0.27      153  |   -0.63 2122 |   +0.90  682 |   +4.01 1146 |  Missouri St.
1393  Aniyah Riddell            =  +0.27       94  |   +0.82  837 |   -0.56 2165 |   +8.08  842 |  Idaho
1394  Silvia Gonzalez           =  +0.26      220  |   +1.05  688 |   -0.78 2383 |   +3.77 1167 |  Cleveland St.
1395  Mackenzie Shivers         =  +0.26      106  |   +0.02 1494 |   +0.24 1307 |   +7.70  873 |  Oregon St.
1396  Paris Santacaterina       =  +0.26      149  |   -0.76 2250 |   +1.02  594 |   -4.10 1797 |  Central Ark.
1397  Joi Williams              =  +0.26      263  |   +0.92  763 |   -0.66 2263 |   +1.23 1352 |  App State
1398  Marisa Chapman            =  +0.26      230  |   -1.10 2524 |   +1.36  412 |   +0.20 1452 |  Yale
1399  Doyinsola Modesayor Lijir =  +0.26      183  |   +1.35  536 |   -1.09 2623 |   +8.22  833 |  DePaul
1400  Lanaijha Johnson          =  +0.26      165  |   -0.15 1656 |   +0.41 1139 |   -4.74 1856 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Avory DeCoite             =  +0.26       82  |   +0.15 1375 |   +0.11 1452 |   +0.37 1431 |  Montana
1402  Sydney Huber              =  +0.25      237  |   +1.78  352 |   -1.52 2849 |   +7.35  895 |  Murray St.
1403  Delainey Miller           =  +0.25      217  |   +0.56 1032 |   -0.31 1924 |   +3.88 1158 |  Santa Clara
1404  Gianna Angiolet           =  +0.25      179  |   +0.01 1502 |   +0.24 1314 |   -6.95 2017 |  UTRGV
1405  Timberlynn Yeast          =  +0.25      103  |   +0.68  941 |   -0.43 2050 |   +2.32 1274 |  Robert Morris
1406  Liv Collins               =  +0.25       96  |   +0.22 1311 |   +0.03 1535 |   -8.70 2130 |  Portland St.
1407  Grace O'Sullivan          =  +0.25      258  |   +0.96  737 |   -0.71 2319 |   +2.46 1264 |  Princeton
1408  Nayli Padilla             =  +0.25      222  |   +0.00 1508 |   +0.24 1308 |   +0.48 1423 |  San Diego St.
1409  Julia Karpell             =  +0.24      118  |   +0.43 1132 |   -0.19 1790 |   +2.07 1296 |  Rider
1410  Ellie Richardson          =  +0.24      205  |   +0.26 1273 |   -0.02 1589 |   +9.33  775 |  Western Caro.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Adrianna Gonzalez         =  +0.24      292  |   +1.13  642 |   -0.89 2474 |   -0.38 1497 |  Iona
1412  Angelina Pelayo           =  +0.23      126  |   -0.30 1789 |   +0.54 1014 |   -4.02 1789 |  Wofford
1413  SaBreya Monsanto          =  +0.23      136  |   -1.27 2642 |   +1.50  348 |   +0.38 1430 |  ETSU
1414  Naia Tanuvasa             =  +0.23      184  |   -0.67 2161 |   +0.90  681 |   +0.89 1388 |  Utah Valley
1415  Tierney Kelsey            =  +0.23      209  |   +1.03  698 |   -0.81 2405 |   +2.87 1223 |  Memphis
1416  Zaniyah Williams          =  +0.23       97  |   -0.16 1664 |   +0.39 1157 |   +4.39 1114 |  Auburn
1417  Shay Shippen              =  +0.23      129  |   +0.59 1014 |   -0.36 1987 |   -4.31 1817 |  Montana
1418  Ava Persichetti           =  +0.23      289  |   +1.14  639 |   -0.91 2497 |   +8.71  809 |  Richmond
1419  Eva Levingston            =  +0.22      159  |   +0.37 1175 |   -0.15 1748 |   -0.23 1484 |  Robert Morris
1420  Jorah Eppley              =  +0.22      223  |   +0.00 1505 |   +0.22 1337 |  -10.96 2280 |  Stetson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Joniyah Bland-Fitzpatrick =  +0.22      211  |   -0.25 1742 |   +0.47 1088 |   +2.06 1297 |  Bowling Green
1422  Nicole Steiner            =  +0.22      138  |   +0.33 1211 |   -0.11 1695 |   +7.48  885 |  UC Santa Barbara
1423  Grace Hintz               =  +0.22      203  |   +0.79  863 |   -0.58 2188 |   +1.99 1299 |  Weber St.
1424  Bailey Flavell            =  +0.22      305  |   +0.16 1362 |   +0.05 1511 |   -5.36 1895 |  Hawaii
1425  Kennedy Holman            =  +0.22      114  |   -1.14 2556 |   +1.35  416 |  +10.92  680 |  Oregon
1426  Skye Owen                 =  +0.22      133  |   +0.11 1405 |   +0.11 1455 |   +2.76 1233 |  Florida
1427  Rylee Bess                =  +0.21      268  |   -1.40 2735 |   +1.61  299 |   +7.18  909 |  High Point
1428  D'Myjah Bolds             =  +0.21      294  |   +1.42  487 |   -1.21 2698 |   +5.58 1015 |  Saint Louis
1429  Savannah Curry            =  +0.21      176  |   -0.33 1824 |   +0.53 1019 |   +9.29  779 |  South Fla.
1430  Ava Zediker               =  +0.21      300  |   +0.49 1087 |   -0.28 1895 |   +1.50 1334 |  Creighton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Izzy McPherson            =  +0.21      244  |   -0.36 1853 |   +0.56  989 |   +7.31  898 |  Chattanooga
1432  Cori Allen                =  +0.20      192  |   +0.30 1244 |   -0.09 1676 |   -0.11 1473 |  Dayton
1433  Marta Forsline            =  +0.20      249  |   +0.34 1202 |   -0.14 1731 |   +0.20 1455 |  UC Davis
1434  CJ Wilson                 =  +0.20      287  |   -0.04 1553 |   +0.24 1310 |   -4.25 1814 |  South Alabama
1435  Tkiyah Nelson             =  +0.20      253  |   +0.43 1138 |   -0.23 1835 |   +6.04  980 |  Southern Ill.
1436  Norah Gessert             =  +0.20      172  |   -0.35 1851 |   +0.55  999 |   +2.16 1285 |  Creighton
1437  Emma Haan                 =  +0.20      281  |   +1.41  494 |   -1.21 2700 |   -0.15 1475 |  Vermont
1438  Audrey Annee              =  +0.20       98  |   -0.41 1921 |   +0.61  946 |   +3.26 1203 |  Army West Point
1439  Alyssa Berry              =  +0.19      158  |   +0.72  912 |   -0.52 2135 |   -0.25 1486 |  Purdue Fort Wayne
1440  Savannah Stricker         =  +0.19      133  |   +0.10 1414 |   +0.09 1467 |   -3.03 1714 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Mya Nicholson             =  +0.19      148  |   -0.64 2137 |   +0.84  743 |   -9.99 2216 |  UNI
1442  Jocelyn Tate              =  +0.19      162  |   -0.30 1784 |   +0.49 1056 |  -21.94 2792 |  Southern U.
1443  Toni Smith                =  +0.19       85  |   +0.77  879 |   -0.58 2187 |   -1.46 1587 |  American
1444  Maria Sánchez Pitarch     =  +0.19      248  |   -0.15 1658 |   +0.34 1205 |   -4.18 1805 |  Canisius
1445  Johanna Flores            =  +0.19      182  |   -0.17 1666 |   +0.36 1192 |   -3.44 1739 |  Iona
1446  Gabby Reynolds            =  +0.19      255  |   +0.91  769 |   -0.72 2330 |   +0.15 1460 |  George Washington
1447  Madison Carlton           =  +0.19      149  |   +0.44 1124 |   -0.25 1854 |  +14.54  527 |  Houston
1448  Jordan Jones              =  +0.19      145  |   -0.34 1836 |   +0.53 1021 |   +5.95  986 |  Florida
1449  Kaylee Yarbrough          =  +0.19      190  |   -0.44 1936 |   +0.62  927 |  -10.37 2239 |  Samford
1450  Johlana Tatum             =  +0.19      126  |   -0.68 2170 |   +0.87  707 |   -7.29 2043 |  Grambling


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Mia James                 =  +0.18      170  |   +0.23 1304 |   -0.04 1611 |   -3.60 1753 |  Col. of Charleston
1452  Torri James               =  +0.18      188  |   +0.94  747 |   -0.76 2361 |   +1.70 1323 |  Western Ky.
1453  Isabella Wesley           =  +0.18      241  |   +0.56 1034 |   -0.38 2002 |   -1.03 1551 |  Brown
1454  Lev Feiman                =  +0.18      221  |   -0.42 1924 |   +0.59  956 |   +3.68 1181 |  UC San Diego
1455  Savannah White            =  +0.17      251  |   +0.16 1369 |   +0.02 1551 |  -12.30 2369 |  Penn St.
1456  Alexandra Eschmeyer       =  +0.17      291  |   -0.04 1552 |   +0.21 1340 |   -3.87 1775 |  Stanford
1457  Isabella Casey            =  +0.17      207  |   +1.11  651 |   -0.94 2505 |   +1.96 1302 |  Bucknell
1458  Filippa Tilliander        =  +0.17       88  |   -1.36 2706 |   +1.53  332 |   +8.10  839 |  Oregon
1459  Nyla McFadden             =  +0.17      190  |   +0.13 1388 |   +0.04 1529 |   +7.27  902 |  UCF
1460  Sara Schmerbach           =  +0.17      137  |   +0.70  930 |   -0.53 2138 |   +2.65 1246 |  Santa Clara


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Julianna Almeida          =  +0.17      247  |   +1.67  404 |   -1.50 2840 |   -3.56 1750 |  Navy
1462  Ava Raymond               =  +0.16      187  |   +0.04 1469 |   +0.12 1432 |   +1.23 1353 |  UT Arlington
1463  Rubi Gray                 =  +0.16      188  |   -0.28 1772 |   +0.45 1113 |   +9.35  772 |  Fresno St.
1464  Erica King                =  +0.16      212  |   +0.17 1353 |   -0.01 1586 |   +0.80 1396 |  Youngstown St.
1465  Ruke Ogbevire             =  +0.16      100  |   +0.06 1445 |   +0.10 1464 |   -3.66 1759 |  Sam Houston
1466  Avery Waddington          =  +0.16      194  |   +0.90  777 |   -0.74 2344 |   -5.78 1932 |  Montana
1467  Imani Daniel              =  +0.16      238  |   -0.49 1998 |   +0.64  907 |   -0.33 1493 |  Louisiana
1468  Yanniah Boyd              =  +0.16      339  |   +0.86  804 |   -0.71 2314 |   -1.24 1572 |  Binghamton
1469  Taelar Felton             =  +0.15      124  |   -0.16 1659 |   +0.31 1235 |  -23.48 2834 |  Southern U.
1470  Brianna Byars             =  +0.15      316  |   +1.07  678 |   -0.91 2496 |   +3.03 1217 |  Georgetown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Alexis Eberz              =  +0.15      176  |   +1.17  622 |   -1.02 2572 |   -0.25 1485 |  Villanova
1472  Rayne Wright              =  +0.15      165  |   +1.69  393 |   -1.54 2854 |   +7.48  887 |  Richmond
1473  Jaeda Murphy              =  +0.15      272  |   -0.47 1975 |   +0.62  934 |   -2.37 1653 |  Milwaukee
1474  Pahlyss Hokianga          =  +0.15      144  |   +0.03 1484 |   +0.12 1430 |   +7.78  862 |  Portland
1475  Tina Njike                =  +0.15      234  |   -0.36 1868 |   +0.51 1039 |   +4.17 1135 |  Penn
1476  Amanda Ajobiewe           =  +0.15      217  |   -0.07 1579 |   +0.22 1332 |   +4.97 1066 |  Georgetown
1477  Tyler Edwards             =  +0.14      154  |   +0.41 1148 |   -0.27 1880 |   +2.57 1251 |  Loyola Maryland
1478  Jayla Constant            =  +0.13      260  |   -0.03 1546 |   +0.17 1382 |   -3.73 1766 |  UNLV
1479  Monajah Ford              =  +0.13      240  |   -0.79 2278 |   +0.92  666 |   -2.18 1635 |  South Carolina St.
1480  Laura Silva               =  +0.13      208  |   -0.75 2240 |   +0.88  699 |   -1.54 1595 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Ariana Meriedy            =  +0.12      107  |   +0.40 1156 |   -0.27 1875 |   +2.27 1277 |  Temple
1482  Kyraha Parnell            =  +0.12      125  |   +0.27 1265 |   -0.15 1751 |   +7.07  916 |  Furman
1483  Makenzie Luehring         =  +0.12      224  |   +0.66  964 |   -0.53 2142 |   -6.75 2005 |  Oakland
1484  Ema Rychtecka             =  +0.12      175  |   +0.89  783 |   -0.77 2374 |   -2.06 1628 |  Delaware
1485  Jasmine Timmerson         =  +0.12      119  |   -0.45 1954 |   +0.57  982 |   +3.97 1151 |  Davidson
1486  Brynn Lusby               =  +0.12       96  |   +0.26 1272 |   -0.14 1741 |   -6.61 1988 |  North Ala.
1487  Yana Karamfilova          =  +0.12      147  |   -0.23 1729 |   +0.35 1200 |   -6.73 1999 |  Pacific
1488  Brianne Bailey            =  +0.12       78  |   -0.07 1576 |   +0.19 1369 |   -4.49 1829 |  Montana St.
1489  Chinenye Odenigbo         =  +0.11      178  |   -0.01 1517 |   +0.12 1434 |   -2.58 1672 |  Massachusetts
1490  Olivia Fleming            =  +0.11      249  |   -0.30 1780 |   +0.41 1137 |   -1.54 1594 |  Lehigh


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Kate Schat                =  +0.11      161  |   +0.60 1006 |   -0.49 2099 |   +3.97 1150 |  Santa Clara
1492  Destini Ward              =  +0.11       77  |   -0.30 1781 |   +0.41 1141 |   -7.62 2057 |  ULM
1493  Cail Jahnke               =  +0.11       84  |   -0.27 1762 |   +0.38 1171 |  +13.87  560 |  Colorado
1494  Claudia Lazaro            =  +0.10      206  |   -0.30 1782 |   +0.40 1149 |   -5.38 1896 |  New Haven
1495  Sophie Nascimento         =  +0.09      243  |   -0.17 1667 |   +0.26 1294 |   -7.53 2052 |  Sacred Heart
1496  Mia Bergstrom             =  +0.09      287  |   -0.08 1582 |   +0.17 1384 |   +4.72 1088 |  Saint Louis
1497  Zoli Khalil               =  +0.09      217  |   -0.17 1668 |   +0.26 1298 |   -3.76 1769 |  Towson
1498  Olivia Medford            =  +0.09      178  |   -0.80 2287 |   +0.89  690 |   -7.93 2079 |  Tarleton St.
1499  Sophia Askew-Goncalves    =  +0.08      108  |   +0.16 1361 |   -0.08 1655 |  -10.94 2278 |  Grambling
1500  Holland Harris            =  +0.08      135  |   -0.41 1916 |   +0.49 1063 |  +10.91  682 |  Clemson


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Crystal Hardy             =  +0.08      102  |   -0.73 2221 |   +0.81  757 |   -8.38 2107 |  N.C. A&T
1502  Chelsy Singleton          =  +0.08      139  |   -0.33 1823 |   +0.40 1143 |   -6.07 1953 |  A&M-Corpus Christi
1503  Jordan Thomas             =  +0.08      133  |   +0.07 1441 |   +0.01 1562 |  +10.30  710 |  Georgia
1504  Ritorya Tamilo            =  +0.07      264  |   -0.15 1654 |   +0.23 1326 |   -6.04 1951 |  Hawaii
1505  Janie Bachmann            =  +0.07      219  |   -0.41 1922 |   +0.49 1068 |   -4.04 1791 |  Holy Cross
1506  Liz Freihofer             =  +0.07      276  |   -0.60 2093 |   +0.67  880 |   +5.80 1002 |  Eastern Ky.
1507  Kylee Hunt                =  +0.07      253  |   -1.10 2520 |   +1.17  505 |   -4.29 1816 |  ULM
1508  Maeva GAUFFRENET          =  +0.06      157  |   -0.23 1725 |   +0.29 1258 |   +1.49 1335 |  Idaho St.
1509  Braxcynn Baker            =  +0.06      240  |   -0.61 2099 |   +0.67  881 |   +4.65 1097 |  Southern Ill.
1510  Lara Alonso               =  +0.06      196  |   -0.01 1524 |   +0.07 1490 |   +0.88 1389 |  Oregon St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Jamila Ray                =  +0.06       98  |   +0.17 1350 |   -0.11 1699 |   -1.71 1605 |  Western Ky.
1512  Taylor Smith              =  +0.06      260  |   +0.64  984 |   -0.58 2189 |   +3.19 1208 |  Gonzaga
1513  Jasmynne Gibson           =  +0.05      197  |   +0.20 1323 |   -0.15 1753 |   +6.86  928 |  UCF
1514  Mia Mancini               =  +0.05      232  |   -0.29 1776 |   +0.34 1207 |   +5.44 1024 |  Bryant
1515  PATIENCE JOHN             =  +0.05       92  |   +0.15 1372 |   -0.11 1689 |  -16.37 2572 |  UMES
1516  Karis Thomas              =  +0.05      212  |   +0.32 1215 |   -0.27 1881 |   -0.53 1512 |  Purdue Fort Wayne
1517  Anna Wypych               =  +0.05       92  |   -0.49 2001 |   +0.54 1013 |  +16.82  455 |  Michigan St.
1518  Jestiny Dixon             =  +0.04      161  |   -0.91 2387 |   +0.96  638 |  -22.81 2818 |  Southern U.
1519  Kenley McCarn             =  +0.04      307  |   +0.38 1173 |   -0.33 1956 |   -8.96 2154 |  Belmont
1520  Cortney Howell            =  +0.04      132  |   -0.70 2186 |   +0.74  820 |   -3.37 1731 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Sania Richardson          =  +0.04      246  |   -1.06 2487 |   +1.10  548 |   +5.55 1016 |  Auburn
1522  Maya Linton               =  +0.04      110  |   +0.03 1475 |   +0.00 1566 |   -2.77 1692 |  UTSA
1523  Nevaeh Parrish            =  +0.03       93  |   +0.64  978 |   -0.61 2205 |   +0.44 1425 |  Eastern Wash.
1524  Emani Bennett             =  +0.03      310  |   +1.25  584 |   -1.22 2701 |   -8.22 2094 |  Kansas City
1525  Jordyn Dyer               =  +0.03      216  |   -0.47 1978 |   +0.50 1054 |   -6.71 1997 |  Pacific
1526  Karsen Marshall           =  +0.02      183  |   -0.54 2044 |   +0.56  985 |   +2.67 1243 |  Indiana St.
1527  Jaelynn Housey            =  +0.02      240  |   -0.36 1865 |   +0.39 1161 |   -4.42 1823 |  Fla. Atlantic
1528  Brynn Smith               =  +0.02      114  |   -0.28 1769 |   +0.31 1242 |   +9.50  763 |  Portland
1529  Oralye Kiefer             =  +0.02      212  |   +0.20 1327 |   -0.18 1775 |   -6.08 1954 |  Sacred Heart
1530  Madison Ruff              =  +0.02      190  |   -0.46 1970 |   +0.48 1076 |   -2.05 1624 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Norah Clark               =  +0.02      252  |   -0.58 2078 |   +0.60  954 |  -10.17 2225 |  Wyoming
1532  Taliah Lee                =  +0.01      176  |   +0.60 1003 |   -0.59 2194 |   -9.77 2203 |  Lipscomb
1533  Chloe Mann                =  +0.01      232  |   +0.23 1299 |   -0.22 1824 |   +0.96 1380 |  Grand Canyon
1534  Summah Hanson             =  +0.01      157  |   -0.69 2177 |   +0.70  855 |   +2.37 1271 |  UC Irvine
1535  Amani Williams            =  +0.01       92  |   -0.03 1543 |   +0.05 1520 |   -6.75 2004 |  ULM
1536  Anna Habra                =  +0.01      214  |   -0.87 2346 |   +0.88  697 |  -12.59 2384 |  Eastern Mich.
1537  Daisia Mitchell           =  +0.01      193  |   -1.14 2560 |   +1.15  516 |   +1.22 1358 |  App State
1538  KaMyra Barber             =  +0.01      190  |   +0.11 1403 |   -0.11 1693 |   +2.69 1241 |  North Texas
1539  Sumayah Sugapong          =  +0.00      252  |   +0.06 1453 |   -0.05 1623 |   +0.19 1456 |  Arizona
1540  Caitlin Frost             =  +0.00      163  |   -0.17 1672 |   +0.18 1377 |   +2.27 1278 |  Stony Brook


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Abby Jegede               =  +0.00      152  |   -0.86 2340 |   +0.87  712 |   -2.33 1646 |  Col. of Charleston
1542  Morgan Sieper             =  +0.00      255  |   +0.29 1251 |   -0.28 1898 |   -5.46 1905 |  Tennessee Tech
1543  Anjanae Richardson        =  +0.00      239  |   +0.80  855 |   -0.80 2400 |   +1.71 1322 |  Memphis
1544  Zhen Craft                =  -0.00      133  |   -0.31 1805 |   +0.31 1237 |  +18.78  401 |  Tennessee
1545  Olivia Brown              =  -0.00      228  |   +0.61  997 |   -0.61 2208 |  -11.43 2305 |  Wright St.
1546  Aidan Langley             =  -0.00      179  |   +0.12 1392 |   -0.13 1722 |   +1.91 1310 |  Loyola Maryland
1547  Mya Moore                 =  -0.01      123  |   -0.67 2155 |   +0.66  888 |   +3.39 1197 |  Xavier
1548  Cha Gardner               =  -0.01      138  |   -0.53 2041 |   +0.52 1027 |   -5.62 1919 |  SFA
1549  Alexis Hess               =  -0.01      138  |   -0.53 2034 |   +0.51 1038 |   +5.62 1013 |  Sacramento St.
1550  Whitney Hart              =  -0.01      140  |   +0.46 1113 |   -0.47 2081 |   +5.23 1044 |  Southern Miss.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Solenne Olenga            =  -0.01      164  |   +0.01 1499 |   -0.02 1597 |  -11.69 2327 |  Lamar University
1552  T'yana Todd               =  -0.02      229  |   +0.72  911 |   -0.73 2340 |   +1.60 1325 |  Grand Canyon
1553  Dorja Zaja                =  -0.02      113  |   -0.32 1819 |   +0.31 1241 |   +8.43  822 |  Wisconsin
1554  Frances Ulysse            =  -0.02      205  |   +1.23  596 |   -1.25 2719 |   -1.75 1608 |  Delaware
1555  Savannah Scott            =  -0.02      104  |   +0.23 1297 |   -0.25 1856 |   +5.42 1025 |  Auburn
1556  Jaidyn Elam               =  -0.02       77  |   -0.68 2165 |   +0.65  894 |   -0.52 1510 |  Arkansas St.
1557  Daria Shishkina           =  -0.02      241  |   -0.22 1715 |   +0.19 1364 |   +0.29 1444 |  UAlbany
1558  Ave Odegard               =  -0.03      117  |   +0.51 1075 |   -0.54 2144 |   -9.00 2156 |  Saint Mary's (CA)
1559  Keelie O'Hollaren         =  -0.03      292  |   +0.02 1487 |   -0.05 1625 |   +1.32 1346 |  Air Force
1560  Kayte-Madison Bjornstad   =  -0.03      176  |   +0.38 1166 |   -0.41 2033 |  -10.82 2272 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Kenleigh Woods            =  -0.04      239  |   -0.90 2376 |   +0.86  713 |   +5.35 1032 |  Eastern Ky.
1562  Karolina Padilla          =  -0.04      101  |   -1.00 2443 |   +0.96  639 |  -18.31 2659 |  Denver
1563  Amy Jakpa                 =  -0.04      117  |   -0.99 2433 |   +0.95  646 |   -2.55 1668 |  UNC Greensboro
1564  Kamari Sims               =  -0.04      205  |   +0.61  999 |   -0.65 2250 |   -0.41 1501 |  George Washington
1565  Giana Hoddinott           =  -0.04      151  |   -0.51 2022 |   +0.47 1079 |   -1.23 1571 |  Rider
1566  Alanna Benoit             =  -0.04      159  |   -0.39 1893 |   +0.35 1203 |   -5.89 1940 |  Quinnipiac
1567  Francesca Schiro          =  -0.04      362  |   +0.28 1262 |   -0.32 1941 |   +0.20 1453 |  Siena
1568  Juliana Rodger            =  -0.05      132  |   +1.26  580 |   -1.31 2747 |   -4.25 1813 |  Morehead St.
1569  Anika Hyland              =  -0.05      112  |   -0.37 1873 |   +0.32 1226 |   -5.94 1944 |  SFA
1570  Zamyra Goode              =  -0.05       82  |   +0.21 1318 |   -0.26 1859 |   -4.49 1827 |  North Ala.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Destini Craig             =  -0.05      241  |   +1.24  587 |   -1.30 2741 |   +0.49 1422 |  IU Indy
1572  Layla Gold                =  -0.06      194  |   -0.45 1951 |   +0.39 1158 |   -8.81 2141 |  Oakland
1573  Gabby Mundy               =  -0.06      148  |   +0.27 1269 |   -0.33 1947 |   -5.41 1901 |  Wofford
1574  Elizabeth Johnson         =  -0.06      109  |   -0.25 1741 |   +0.18 1372 |  -11.15 2288 |  CSU Bakersfield
1575  Marina Radocaj            =  -0.06       97  |   -0.67 2158 |   +0.61  944 |   -8.69 2129 |  Pacific
1576  Cherish Haywood           =  -0.06      192  |   -0.58 2077 |   +0.52 1036 |   -1.61 1601 |  Radford
1577  Kylie Diaz                =  -0.07      138  |   -0.14 1645 |   +0.08 1488 |   +2.09 1294 |  UMass Lowell
1578  Kennedy Hall              =  -0.07       98  |   -0.29 1777 |   +0.22 1329 |   -7.13 2033 |  Hampton
1579  Carol Silva               =  -0.07      224  |   -0.03 1545 |   -0.04 1608 |   +1.89 1311 |  Bowling Green
1580  Madison Huhn              =  -0.08       94  |   +1.01  710 |   -1.08 2619 |  -11.46 2313 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Elizaveta Filchagina      =  -0.08       86  |   +0.82  835 |   -0.90 2486 |   -6.53 1980 |  Washington St.
1582  Jacklynn Hosier           =  -0.08      263  |   +1.24  586 |   -1.32 2754 |   -0.15 1477 |  Vermont
1583  Morgan Borgstadt          =  -0.08      227  |   -1.82 2927 |   +1.74  258 |   -6.12 1957 |  UIW
1584  Anastasija Veljovic       =  -0.08      193  |   -1.17 2571 |   +1.09  556 |   -3.89 1778 |  Fordham
1585  Eunicia Salgado           =  -0.08      283  |   +0.23 1294 |   -0.31 1935 |   +1.04 1374 |  Boston College
1586  Channing Williams         =  -0.08      166  |   -0.76 2246 |   +0.68  878 |  -15.56 2528 |  Delaware St.
1587  Aliyah Green              =  -0.08      118  |   -0.34 1837 |   +0.26 1290 |   -6.48 1979 |  North Dakota
1588  Aeris Macon               =  -0.08      131  |   -0.44 1937 |   +0.36 1188 |   -6.54 1983 |  Grambling
1589  Zuri Ransom               =  -0.08      178  |   -0.90 2370 |   +0.81  754 |   -2.14 1633 |  Western Mich.
1590  Mar'Cyah Willis           =  -0.08       88  |   +0.11 1400 |   -0.20 1799 |  -10.51 2253 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Sophie Lentfer            =  -0.09      199  |   -0.79 2268 |   +0.69  863 |   -0.56 1517 |  UC Davis
1592  Skylie Barker             =  -0.09       83  |   +0.80  856 |   -0.90 2480 |   -3.43 1738 |  Idaho St.
1593  Erin Rodgers              =  -0.10      150  |   -0.18 1682 |   +0.08 1485 |   -4.28 1815 |  Fla. Atlantic
1594  Emma Zuccon               =  -0.10      141  |   +0.52 1063 |   -0.63 2226 |   -3.38 1734 |  UAlbany
1595  Daniele Paunksnyte        =  -0.11      315  |   -0.13 1627 |   +0.02 1547 |   +0.68 1407 |  Boston College
1596  Jenna Villa               =  -0.11      286  |   +0.44 1122 |   -0.55 2156 |   +0.75 1399 |  Oregon St.
1597  Magda Freire              =  -0.11       82  |   -0.13 1626 |   +0.02 1552 |   +0.68 1408 |  Dartmouth
1598  D'Asia Thomas-Harris      =  -0.11      209  |   -0.13 1634 |   +0.02 1546 |   +9.73  744 |  Arkansas
1599  Sarah Taub                =  -0.11       92  |   -0.72 2213 |   +0.61  947 |  -10.12 2222 |  McNeese
1600  Anja Ekstrom              =  -0.12      133  |   +0.72  909 |   -0.84 2424 |   -9.86 2210 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Hanna Medina Kajevic      =  -0.12      118  |   -1.27 2638 |   +1.15  515 |   +3.25 1205 |  Cleveland St.
1602  Madyson Elliott           =  -0.12      125  |   +0.12 1394 |   -0.24 1845 |   -7.00 2023 |  Kennesaw St.
1603  Kirstine Munk             =  -0.12      194  |   -0.51 2017 |   +0.39 1159 |  -12.52 2382 |  Portland St.
1604  Lanelle Wright            =  -0.12      152  |   -0.10 1600 |   -0.02 1595 |   +0.93 1384 |  Grand Canyon
1605  Hannah Robbins            =  -0.12      193  |   -0.24 1733 |   +0.11 1442 |   +2.33 1273 |  Weber St.
1606  Maya Chocano              =  -0.12      119  |   -0.75 2239 |   +0.62  924 |   -1.12 1562 |  Arkansas St.
1607  Mary Gibbons              =  -0.13      212  |   -0.28 1771 |   +0.16 1399 |   -5.18 1884 |  Navy
1608  Jorynn Ross               =  -0.13      118  |   +0.09 1426 |   -0.21 1819 |  +13.03  591 |  Houston
1609  Vera Söderblom            =  -0.13      127  |   -0.16 1663 |   +0.04 1530 |   -2.56 1669 |  USC Upstate
1610  Kiarra McElrath           =  -0.13      242  |   -1.54 2813 |   +1.41  387 |   -6.67 1992 |  Hampton


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Dany Diaz                 =  -0.13      154  |   -0.83 2314 |   +0.70  860 |   +0.15 1459 |  Siena
1612  Aysia Hinton              =  -0.13      177  |   -0.32 1815 |   +0.19 1367 |  -16.64 2583 |  N.C. Central
1613  Anna Bassett              =  -0.13      175  |   -0.31 1799 |   +0.17 1380 |   -0.78 1532 |  UC Davis
1614  Mylea Monahan             =  -0.13      279  |   -0.98 2430 |   +0.85  726 |   -5.80 1935 |  Drake
1615  Kiaya Davis               =  -0.14      139  |   +0.57 1023 |   -0.71 2317 |   -7.74 2064 |  Campbell
1616  Jayla McClinton           =  -0.14      126  |   +0.42 1143 |   -0.56 2167 |   -5.97 1947 |  SIUE
1617  Aliyah Duval              =  -0.14      150  |   +0.30 1243 |   -0.43 2054 |  -16.76 2585 |  Oral Roberts
1618  Aliya McIver              =  -0.14      246  |   -0.76 2249 |   +0.62  932 |   -1.11 1560 |  Rider
1619  Katlin Kangur             =  -0.14       92  |   +0.36 1183 |   -0.51 2115 |   +5.61 1014 |  Idaho
1620  Kya Smith                 =  -0.14      265  |   -0.15 1648 |   +0.00 1569 |   +0.76 1398 |  Army West Point


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Sienna Papanastasiou-Thom =  -0.15      239  |   +1.23  592 |   -1.38 2778 |   -0.69 1526 |  Vermont
1622  Shelcie LeBlanc           =  -0.15      139  |   -0.17 1674 |   +0.03 1544 |   +0.06 1465 |  Nicholls
1623  Kaleigh Heywood           =  -0.15       78  |   -0.14 1644 |   -0.01 1585 |  -14.73 2494 |  Alabama St.
1624  Kobi Barnes               =  -0.15      193  |   +1.07  673 |   -1.22 2705 |   +2.48 1260 |  West Ga.
1625  Kat Righeimer             =  -0.15      144  |   +2.24  225 |   -2.39 3058 |   +0.44 1426 |  Northwestern
1626  Desireck Nieves           =  -0.16      241  |   -0.44 1942 |   +0.29 1261 |  -12.62 2385 |  Stetson
1627  Brynna Pukis              =  -0.16      149  |   -1.21 2593 |   +1.05  575 |   +7.03  921 |  Idaho
1628  Janna Vogelaar            =  -0.16      204  |   +0.11 1402 |   -0.27 1879 |   -3.76 1768 |  Col. of Charleston
1629  Kamryn Mafua              =  -0.16       82  |   +0.46 1110 |   -0.62 2219 |   +5.87  996 |  Utah
1630  Tiani Ellison             =  -0.16      141  |   -0.07 1575 |   -0.09 1666 |   -5.50 1910 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Allison Clarke            =  -0.16      192  |   +1.39  506 |   -1.55 2859 |   +8.08  843 |  LMU (CA)
1632  Mya Skoff                 =  -0.16      270  |   +0.82  845 |   -0.98 2537 |   -4.15 1803 |  Omaha
1633  Idaysia Mercer            =  -0.17      139  |   -0.21 1705 |   +0.04 1527 |   -3.67 1761 |  Longwood
1634  Camri Hobbs               =  -0.17      145  |   +0.31 1231 |   -0.48 2090 |   +7.35  896 |  Western Caro.
1635  Nevaeh Caffey             =  -0.17      356  |   +0.88  790 |   -1.05 2598 |   +6.62  940 |  Missouri
1636  Mary-Kate Tshibuabua      =  -0.17      241  |   +0.60 1005 |   -0.77 2369 |   +2.11 1293 |  George Mason
1637  Celena Grant              =  -0.17      173  |   +0.37 1179 |   -0.54 2148 |   -5.39 1898 |  Canisius
1638  Josie Gilvin              =  -0.17      226  |   -0.20 1702 |   +0.03 1541 |   -0.78 1533 |  Western Ky.
1639  Jing Xuan Zheng           =  -0.17      284  |   -0.51 2015 |   +0.33 1215 |  -11.82 2335 |  Tennessee St.
1640  Nevaeh Scott              =  -0.18      243  |   -0.13 1632 |   -0.04 1614 |   -3.90 1779 |  ULM


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Leah West                 =  -0.18       83  |   +0.78  876 |   -0.95 2518 |  -11.03 2282 |  Belmont
1642  Emma Blair                =  -0.18      129  |   -0.58 2070 |   +0.40 1151 |   -2.90 1700 |  USC Upstate
1643  Caia Rose                 =  -0.18      173  |   -0.48 1990 |   +0.29 1257 |   +9.51  762 |  Wisconsin
1644  Hope Counts               =  -0.18      185  |   +0.21 1320 |   -0.39 2009 |  -10.85 2275 |  Lipscomb
1645  Kendal Brueggen           =  -0.18      164  |   -0.22 1722 |   +0.04 1525 |   +2.14 1291 |  Missouri St.
1646  Mary Copple               =  -0.19       98  |   -1.24 2620 |   +1.06  564 |   -5.01 1873 |  Canisius
1647  Karissa Antoine           =  -0.19      191  |   +0.23 1303 |   -0.41 2034 |   -0.54 1516 |  Siena
1648  Denza Allen               =  -0.19      181  |   -0.29 1774 |   +0.10 1458 |   -6.72 1998 |  Valparaiso
1649  Kayla Washington          =  -0.19      107  |   +0.82  842 |   -1.00 2560 |   -6.99 2021 |  Longwood
1650  Ali'a Matavao             =  -0.19       97  |   -0.95 2412 |   +0.77  793 |   +5.12 1050 |  LMU (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Kimora Jenkins            =  -0.19      105  |   +0.13 1390 |   -0.32 1936 |   -2.91 1701 |  Mercer
1652  Shariah Gailes            =  -0.19      190  |   +1.05  687 |   -1.24 2715 |   -5.25 1888 |  Canisius
1653  Deja Evans                =  -0.19      188  |   -0.02 1531 |   -0.18 1773 |   -5.55 1915 |  Saint Joseph's
1654  Feryal Defne Atli         =  -0.19      175  |   +0.71  916 |   -0.91 2490 |   -0.40 1500 |  App State
1655  Maddie Rice               =  -0.19      209  |   +0.41 1147 |   -0.61 2204 |   +5.29 1037 |  UMass Lowell
1656  Cate MacDonald            =  -0.19      215  |   +0.37 1177 |   -0.56 2171 |   +1.28 1350 |  Dartmouth
1657  Angel Jones               =  -0.20      246  |   -1.52 2803 |   +1.32  428 |   -3.39 1736 |  Hofstra
1658  Aoibhe Gormley            =  -0.20      146  |   +0.13 1383 |   -0.33 1950 |   -4.20 1806 |  Boston U.
1659  Olivia Shaughnessy        =  -0.20      122  |   -0.94 2406 |   +0.74  819 |   +3.22 1206 |  Loyola Maryland
1660  Angelina Nice             =  -0.20      249  |   -0.88 2357 |   +0.68  876 |   -4.01 1787 |  Radford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Georgi Buzzetti           =  -0.20      101  |   -0.02 1534 |   -0.18 1779 |   -4.00 1785 |  North Florida
1662  Fatima Ibrahim            =  -0.20      137  |   +0.31 1238 |   -0.51 2123 |   +4.79 1086 |  Dayton
1663  Kaylea Lacey              =  -0.20      225  |   +0.05 1464 |   -0.26 1858 |   -2.46 1663 |  Wichita St.
1664  Quinn Boettinger          =  -0.20      152  |   -0.16 1660 |   -0.05 1616 |   -4.20 1807 |  Navy
1665  Marya Hudgins             =  -0.20      107  |   -0.43 1934 |   +0.23 1319 |  +13.28  581 |  West Virginia
1666  Yirsy Quéliz              =  -0.21      242  |   -0.73 2226 |   +0.52 1028 |   +0.74 1402 |  Northeastern
1667  Myriam Traore             =  -0.21      238  |   -0.52 2024 |   +0.31 1245 |   -0.23 1483 |  Robert Morris
1668  Wilma Tuomi               =  -0.21      226  |   -0.47 1983 |   +0.26 1293 |   -0.93 1546 |  Iona
1669  Emerie Bohanon            =  -0.21       96  |   +0.06 1452 |   -0.27 1874 |   -2.26 1641 |  Central Ark.
1670  Alanna Tatum              =  -0.21      107  |   -1.23 2605 |   +1.01  604 |   -2.35 1650 |  ETSU


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Maria Serrano             =  -0.21      125  |   -0.71 2198 |   +0.49 1059 |  -15.70 2534 |  Evansville
1672  Inés Sotelo Míguez        =  -0.22      352  |   -0.30 1778 |   +0.08 1482 |   -5.09 1881 |  Stanford
1673  Trinity Massenberg        =  -0.22      173  |   -0.00 1512 |   -0.22 1823 |   -0.14 1474 |  George Mason
1674  Princess Moody            =  -0.22      294  |   -1.45 2769 |   +1.22  468 |   -3.58 1751 |  Providence
1675  Peyton Jones              =  -0.22      203  |   +0.09 1422 |   -0.31 1934 |   +9.72  748 |  Utah
1676  Hayden Hearst             =  -0.22       99  |   +0.53 1055 |   -0.75 2354 |  +13.61  569 |  Texas St.
1677  Clara Koulibaly           =  -0.23      134  |   -0.22 1718 |   -0.00 1579 |   -3.01 1711 |  Wichita St.
1678  Amber Scalia              =  -0.23      187  |   -0.71 2206 |   +0.49 1065 |   +9.78  740 |  Miami (OH)
1679  Maya Woodson              =  -0.23      159  |   -0.73 2228 |   +0.51 1044 |   -7.60 2055 |  Hampton
1680  Keileen Thompson-Edwards  =  -0.23       77  |   -0.71 2201 |   +0.48 1073 |  -22.95 2825 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Rita Nazario              =  -0.23      196  |   +0.02 1492 |   -0.25 1849 |   -5.08 1880 |  CSUN
1682  Alana Rouser              =  -0.23      138  |   +0.08 1429 |   -0.31 1931 |   -2.92 1702 |  Charlotte
1683  Maya Thompson             =  -0.23      132  |   +1.82  338 |   -2.05 3001 |   -6.28 1967 |  New Mexico
1684  Peyton White              =  -0.24       99  |   -0.72 2211 |   +0.48 1070 |   -5.51 1911 |  Towson
1685  Maria Stefancova          =  -0.24       77  |   -1.13 2553 |   +0.90  685 |  -17.43 2611 |  North Ala.
1686  Mary Carden               =  -0.24       90  |   -0.25 1746 |   +0.01 1554 |   -0.54 1513 |  Cincinnati
1687  Isabel Joao               =  -0.24      234  |   -0.58 2082 |   +0.34 1204 |   +1.88 1313 |  UTEP
1688  Gabby Wilke               =  -0.24      157  |   -0.51 2020 |   +0.27 1276 |   -7.32 2045 |  Loyola Chicago
1689  Jada Graves               =  -0.24      141  |   -1.14 2557 |   +0.90  686 |  -11.46 2310 |  Lamar University
1690  Joi Johnson               =  -0.25       94  |   +0.03 1480 |   -0.28 1890 |  -11.30 2300 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Talasia Thomas            =  -0.25      143  |   +0.08 1436 |   -0.32 1945 |   -8.47 2116 |  Kansas City
1692  Kirsten Lewis-Williams    =  -0.26      238  |   -0.75 2237 |   +0.49 1057 |   +4.99 1065 |  Eastern Ky.
1693  Emma Zuniga               =  -0.26      232  |   +0.87  802 |   -1.12 2641 |  -11.90 2344 |  Portland St.
1694  Shakirah Edwards          =  -0.26      221  |   -0.72 2216 |   +0.46 1094 |   -7.88 2077 |  Troy
1695  Celaine Ricco             =  -0.26      115  |   -0.79 2270 |   +0.53 1022 |  +11.13  672 |  Syracuse
1696  Eva Wilkerson             =  -0.26      202  |   -1.32 2676 |   +1.06  568 |   -4.55 1837 |  Towson
1697  Lily Graves               =  -0.26      129  |   -0.89 2359 |   +0.62  928 |  -11.80 2334 |  Southern Ind.
1698  Kaitlin Cassidy           =  -0.26      141  |   +0.48 1093 |   -0.75 2347 |   -5.38 1897 |  SIUE
1699  Valencia Fontenelle-Posso =  -0.27      242  |   +0.05 1466 |   -0.32 1937 |  -14.09 2457 |  McNeese
1700  NaTallia Urlacher         =  -0.27      207  |   -0.85 2324 |   +0.58  973 |   -9.33 2183 |  Saint Mary's (CA)


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Ally Pape                 =  -0.27      134  |   -0.86 2341 |   +0.59  958 |   -6.94 2016 |  Cornell
1702  Lizzie Holder             =  -0.27      146  |   -0.03 1542 |   -0.24 1844 |   -6.44 1976 |  Navy
1703  Samantha Serrano          =  -0.27      145  |   -0.66 2152 |   +0.39 1153 |   -7.82 2072 |  East Texas A&M
1704  Liv Yergensen             =  -0.27      127  |   -1.26 2632 |   +0.98  626 |   -6.91 2013 |  Pacific
1705  Ma'Riya Vincent           =  -0.27      217  |   -0.74 2234 |   +0.47 1084 |   -2.93 1703 |  Wichita St.
1706  Mariah Cross              =  -0.28      146  |   -0.21 1711 |   -0.06 1630 |   +1.37 1343 |  Temple
1707  Morgan Matthews           =  -0.28      228  |   -0.13 1635 |   -0.14 1740 |   +0.53 1420 |  Northeastern
1708  Caroline Lyles            =  -0.28      185  |   -0.86 2343 |   +0.59  965 |   -9.78 2205 |  Tarleton St.
1709  Tyana Walker              =  -0.28      233  |   -0.11 1609 |   -0.17 1764 |   +1.29 1348 |  Elon
1710  Rylie Whitehair           =  -0.28      121  |   +0.70  921 |   -0.98 2542 |  -10.61 2259 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Alaina Dadzie             =  -0.28      106  |   +0.98  726 |   -1.26 2727 |   -0.36 1495 |  Bucknell
1712  Seleh Harmon              =  -0.29      217  |   +0.47 1101 |   -0.76 2359 |   +0.58 1416 |  Pepperdine
1713  Da'Brya Clark             =  -0.29      180  |   -0.03 1537 |   -0.26 1863 |   -2.36 1651 |  Charlotte
1714  Emory Klatt               =  -0.29      182  |   +0.73  902 |   -1.02 2578 |   -5.89 1941 |  Kent St.
1715  Ashley Garner             =  -0.29      147  |   -0.91 2386 |   +0.62  933 |   -0.74 1530 |  UAB
1716  Michaela Hodge            =  -0.29       81  |   -0.24 1737 |   -0.05 1624 |   -4.62 1842 |  Hofstra
1717  Ava Sawi                  =  -0.30      162  |   -0.82 2308 |   +0.53 1023 |   +4.37 1116 |  Furman
1718  Reagan Sipla              =  -0.30      245  |   -0.17 1676 |   -0.12 1716 |   -1.31 1578 |  IU Indy
1719  Paige Engels              =  -0.30      115  |   -0.44 1938 |   +0.14 1413 |   -9.80 2206 |  Cornell
1720  Alden Yergey              =  -0.30      158  |   +0.20 1322 |   -0.50 2112 |   +2.79 1231 |  UMBC


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Makayla Jackson           =  -0.30      315  |   -0.69 2174 |   +0.39 1160 |   -4.14 1801 |  Detroit Mercy
1722  Paris Lauro               =  -0.30      115  |   +0.42 1144 |   -0.72 2324 |   +1.05 1373 |  Weber St.
1723  Kyra Perkins              =  -0.31      138  |   +0.00 1510 |   -0.31 1927 |   -2.68 1685 |  Ga. Southern
1724  Aniya Palmer              =  -0.31      127  |   -1.36 2709 |   +1.06  570 |   -9.46 2186 |  Alabama A&M
1725  Chikae Desdunes           =  -0.31      138  |   -1.17 2572 |   +0.86  717 |   +9.28  780 |  Rutgers
1726  Cece McNair               =  -0.31      158  |   -0.05 1560 |   -0.26 1861 |   -4.02 1788 |  Milwaukee
1727  Chloe Vasquez             =  -0.32      313  |   -0.39 1895 |   +0.07 1493 |   -1.72 1606 |  Iona
1728  Mia Nicastro              =  -0.32      235  |   +0.10 1418 |   -0.41 2032 |   -2.12 1632 |  Western Ill.
1729  Carla Ramirez             =  -0.32      308  |   -0.86 2344 |   +0.54 1005 |   -6.75 2003 |  New Haven
1730  Brenna Burk               =  -0.32      229  |   -0.36 1869 |   +0.05 1521 |  -10.18 2228 |  Little Rock


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Megan Hollingsworth       =  -0.32      257  |   -1.27 2639 |   +0.95  644 |   -0.02 1469 |  Boston College
1732  Ella Mahaffey             =  -0.32      162  |   -0.27 1764 |   -0.05 1618 |   -3.17 1724 |  Colgate
1733  Destiny Whitaker          =  -0.32       77  |   -0.47 1986 |   +0.15 1401 |   -7.63 2059 |  UIW
1734  Tessa Towers              =  -0.32      231  |   +0.43 1129 |   -0.76 2357 |   -8.39 2109 |  Ball St.
1735  Ashley Chea               =  -0.32      291  |   +0.70  920 |   -1.02 2580 |   +0.85 1392 |  Princeton
1736  Vivian Onugha             =  -0.32      150  |   -0.55 2051 |   +0.23 1325 |   -6.48 1978 |  Fla. Atlantic
1737  Jade Rucker               =  -0.33      121  |   -1.37 2710 |   +1.04  586 |   +5.03 1063 |  Austin Peay
1738  Katelyn Field             =  -0.33       90  |   +0.23 1300 |   -0.56 2169 |   +2.20 1280 |  Oregon St.
1739  Ryann Jennings            =  -0.34      271  |   +0.56 1030 |   -0.90 2478 |   -2.03 1623 |  Lehigh
1740  Blayke Brackens           =  -0.34      114  |   -0.50 2010 |   +0.17 1391 |   -7.03 2026 |  East Texas A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Ofek Talker               =  -0.34      119  |   +0.25 1283 |   -0.59 2193 |   +7.78  859 |  DePaul
1742  Alexandra Eldredge        =  -0.34      147  |   -1.63 2859 |   +1.29  442 |   +0.37 1432 |  Dartmouth
1743  Paula Pique               =  -0.34      303  |   -0.06 1565 |   -0.28 1897 |   +1.47 1337 |  Cleveland St.
1744  Jalyn Brown               =  -0.34      222  |   +0.87  800 |   -1.21 2699 |   -1.73 1607 |  UT Arlington
1745  Sydney Mobley             =  -0.34      150  |   -0.10 1606 |   -0.24 1847 |  +13.22  583 |  Ohio St.
1746  Carolina Williams         =  -0.34      248  |   -0.48 1993 |   +0.13 1419 |   +4.03 1144 |  New Hampshire
1747  Grace Knutson             =  -0.35       79  |   -0.28 1765 |   -0.07 1638 |   -7.00 2022 |  Drake
1748  Grace Carstensen          =  -0.35      122  |   -1.22 2603 |   +0.88  698 |   -8.04 2084 |  Fla. Atlantic
1749  Ava Locklear              =  -0.35      270  |   -1.05 2484 |   +0.70  858 |   +3.04 1216 |  NJIT
1750  Alyse Aby                 =  -0.35      157  |   -0.17 1673 |   -0.18 1778 |   -2.64 1678 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Drew Jordon               =  -0.36      144  |   -1.39 2729 |   +1.03  589 |   -7.19 2036 |  New Mexico
1752  AISSATOU.KEITA            =  -0.36       87  |   -0.67 2160 |   +0.31 1234 |   +2.63 1249 |  New Mexico St.
1753  Khloe Lemon               =  -0.36      193  |   -0.49 1999 |   +0.13 1428 |   +4.93 1068 |  High Point
1754  Sara Lewis                =  -0.36      272  |   +0.32 1225 |   -0.68 2284 |   -1.30 1577 |  George Washington
1755  Makayla Presser-Palmer    =  -0.37      210  |   -0.33 1825 |   -0.04 1606 |   -3.38 1733 |  Arizona
1756  Quinn Eubank              =  -0.37      288  |   -0.30 1785 |   -0.07 1636 |   -9.54 2192 |  Belmont
1757  Charlotte Tuhy            =  -0.37      117  |   +0.10 1411 |   -0.47 2079 |   -5.66 1922 |  Stanford
1758  Carsyn Swaney             =  -0.37      169  |   -0.31 1801 |   -0.06 1628 |   -3.45 1741 |  Middle Tenn.
1759  Maddie Heiss              =  -0.37      279  |   +0.14 1377 |   -0.51 2120 |   -7.29 2042 |  Wofford
1760  Stacy Chovino             =  -0.37      235  |   -0.45 1950 |   +0.08 1484 |   +4.10 1141 |  New Mexico St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Janyah Bohanon            =  -0.37      285  |   +0.51 1071 |   -0.88 2469 |  -16.23 2565 |  Eastern Ill.
1762  Elizabeth Archer          =  -0.37      134  |   +0.49 1085 |   -0.86 2445 |   -5.51 1912 |  American
1763  Eva Bradshaw              =  -0.37       76  |   -0.09 1595 |   -0.28 1888 |   -5.86 1938 |  Stetson
1764  Rosa Smith                =  -0.37      176  |   -0.86 2338 |   +0.49 1066 |   +0.68 1406 |  UC San Diego
1765  Finley van Bree           =  -0.37      115  |   -0.25 1748 |   -0.12 1706 |   +4.62 1101 |  Western Caro.
1766  Keyarah Rainey            =  -0.38       88  |   +0.61 1000 |   -0.98 2540 |   -3.68 1763 |  Towson
1767  Milagros Morell           =  -0.38      176  |   +0.33 1209 |   -0.70 2306 |   -7.07 2030 |  Oakland
1768  Rezia Castillo            =  -0.38      232  |   -0.30 1794 |   -0.07 1644 |   -4.52 1832 |  East Texas A&M
1769  Mya Wardle                =  -0.38      342  |   -1.10 2521 |   +0.72  836 |   -2.34 1648 |  Bradley
1770  Sofia Vitucci             =  -0.38      252  |   +1.01  707 |   -1.39 2786 |   -4.54 1836 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Roge'Ne' Hillard          =  -0.39       80  |   -0.93 2394 |   +0.54 1010 |  -12.15 2360 |  ULM
1772  Logan Luebbers Palmer     =  -0.39      167  |   -0.01 1526 |   -0.38 1999 |   -5.07 1878 |  Radford
1773  Emily Bratton             =  -0.39      189  |   +0.25 1278 |   -0.65 2249 |   -2.41 1657 |  Marshall
1774  Fernanda Ovalle           =  -0.39      235  |   -0.08 1581 |   -0.32 1938 |  -14.11 2458 |  Eastern Mich.
1775  Caylee Simpson            =  -0.39      139  |   -1.06 2492 |   +0.67  883 |  -13.52 2438 |  Alabama St.
1776  Sanai Tyler               =  -0.40      100  |   -0.35 1845 |   -0.04 1612 |   +0.80 1395 |  Monmouth
1777  Alma Rashelbach           =  -0.40      122  |   -1.44 2759 |   +1.04  580 |  -19.68 2714 |  Northern Ky.
1778  Bolanle Yussuf            =  -0.40      108  |   -0.71 2207 |   +0.32 1229 |  +11.17  669 |  BYU
1779  Makayla Johnson           =  -0.40      248  |   -1.30 2665 |   +0.91  678 |   +1.29 1347 |  George Mason
1780  Terryauna Griffin         =  -0.40       80  |   -0.46 1965 |   +0.06 1503 |   -0.80 1536 |  UAB


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Bailey Timmons            =  -0.40      210  |   -1.13 2555 |   +0.73  826 |   -1.44 1585 |  Louisiana
1782  MADDIE.LEACH              =  -0.40      142  |   -0.22 1721 |   -0.18 1777 |   +4.84 1078 |  James Madison
1783  Asa Wolfram               =  -0.40      147  |   -0.30 1795 |   -0.10 1683 |   +1.48 1336 |  Idaho St.
1784  Dionne Madjo              =  -0.41      160  |   -0.32 1816 |   -0.08 1660 |   +0.21 1450 |  San Diego St.
1785  Klarissa Goode            =  -0.41      115  |   +0.40 1152 |   -0.81 2408 |   -3.69 1764 |  Binghamton
1786  Peyton Hoblock            =  -0.41      117  |   -0.85 2333 |   +0.44 1118 |   +0.62 1414 |  Dartmouth
1787  Claudia Fiel              =  -0.41      231  |   -0.89 2362 |   +0.48 1077 |   +0.79 1397 |  Iona
1788  Clearia Peterson          =  -0.41      112  |   -0.93 2391 |   +0.51 1041 |   +2.15 1288 |  Austin Peay
1789  Tali Fa'i                 =  -0.41      119  |   -0.71 2205 |   +0.30 1253 |   +2.74 1235 |  Sacramento St.
1790  Karis Finley              =  -0.42      159  |   -0.75 2242 |   +0.34 1210 |   -5.52 1913 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Bailey Barnhard           =  -0.42      268  |   -0.12 1617 |   -0.30 1917 |   -1.24 1573 |  San Diego St.
1792  Audrey Bhesania           =  -0.42      128  |   -0.52 2028 |   +0.10 1459 |  -10.39 2242 |  Saint Mary's (CA)
1793  Denver Carlton            =  -0.42      174  |   -0.20 1704 |   -0.21 1818 |   +1.25 1351 |  William & Mary
1794  Jadeah Marshall           =  -0.42      113  |   -0.38 1890 |   -0.04 1604 |   -5.91 1943 |  Buffalo
1795  Beautiful Waheed          =  -0.42      181  |   -1.01 2454 |   +0.59  963 |   +6.29  961 |  Arkansas
1796  Tamar Bargal              =  -0.42       87  |   -0.13 1625 |   -0.29 1906 |   -7.78 2069 |  San Jose St.
1797  Yahmani McKayle           =  -0.42      287  |   -0.19 1692 |   -0.23 1839 |   -5.02 1874 |  Massachusetts
1798  Kennedy Herrig            =  -0.42       84  |   -0.30 1787 |   -0.12 1708 |   -4.88 1865 |  Western Ill.
1799  Joy Madison-Key           =  -0.42      180  |   -0.70 2182 |   +0.27 1273 |   +5.90  990 |  Louisiana Tech
1800  Inieye Oruh               =  -0.42      118  |   -1.01 2453 |   +0.58  968 |   -4.93 1869 |  Seton Hall


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Emma Deste                =  -0.42      106  |   -0.66 2149 |   +0.24 1315 |  -16.84 2589 |  North Ala.
1802  Yaiza Paredes Diaz        =  -0.43      118  |   +0.05 1461 |   -0.48 2091 |   +5.06 1059 |  Southern Ill.
1803  Emma Najjuma              =  -0.43      133  |   -0.36 1863 |   -0.07 1635 |   +1.15 1365 |  Santa Clara
1804  Emma Lizotte              =  -0.43       76  |   -0.69 2176 |   +0.26 1289 |   -4.83 1861 |  Holy Cross
1805  Aurelie Vanderstraeten    =  -0.43      151  |   -0.66 2150 |   +0.23 1318 |   -2.24 1640 |  Bowling Green
1806  Emma Pique                =  -0.43       77  |   -1.08 2506 |   +0.65  896 |   +8.91  801 |  Texas St.
1807  Hannah Coons              =  -0.44      148  |   +0.70  919 |   -1.14 2654 |  -17.54 2620 |  Oral Roberts
1808  Kodee Williams-Sefo       =  -0.44      148  |   -0.56 2053 |   +0.12 1437 |   +2.12 1292 |  Xavier
1809  Dagny Slomack             =  -0.44      151  |   +0.03 1483 |   -0.47 2078 |   +5.94  987 |  UMBC
1810  Amina Gray                =  -0.44      275  |   -0.76 2244 |   +0.32 1230 |   -0.61 1521 |  Arkansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Charia Smith              =  -0.44      291  |   +0.67  949 |   -1.11 2634 |   -1.19 1568 |  Bradley
1812  Zahra King                =  -0.44      247  |   -0.47 1980 |   +0.03 1538 |   +3.73 1175 |  SMU
1813  Tatum Brown               =  -0.44      174  |   +0.22 1309 |   -0.67 2270 |   -3.44 1740 |  Jacksonville
1814  Nina Horvath              =  -0.45      109  |   -0.83 2311 |   +0.38 1169 |   -4.71 1852 |  East Texas A&M
1815  Sydney-James Desroches    =  -0.45      203  |   -0.92 2389 |   +0.47 1086 |   -0.86 1540 |  ETSU
1816  Maayan Cohen              =  -0.45      164  |   +0.03 1473 |   -0.48 2096 |   +1.22 1356 |  Middle Tenn.
1817  Jada Kennedy              =  -0.45      116  |   +0.97  734 |   -1.42 2797 |   +6.18  974 |  Portland
1818  Taylor Barner             =  -0.45      112  |   -0.04 1548 |   -0.41 2030 |   -3.66 1760 |  Providence
1819  Antil Snoddy              =  -0.45      109  |   -0.51 2014 |   +0.06 1505 |   +2.73 1236 |  Missouri St.
1820  Sini Luukkonen            =  -0.45      211  |   -0.04 1550 |   -0.41 2027 |   -5.90 1942 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Noa Lopez Tallon          =  -0.45      183  |   -0.35 1839 |   -0.10 1688 |   -3.62 1755 |  UAlbany
1822  Allie Roden               =  -0.45       87  |   +0.08 1431 |   -0.53 2141 |   +5.41 1026 |  Colorado St.
1823  Alayna Kraus              =  -0.46      167  |   -0.38 1886 |   -0.08 1651 |   -1.41 1582 |  San Diego St.
1824  Sarah Deng                =  -0.46      170  |   -1.11 2533 |   +0.65  895 |   +5.05 1060 |  LMU (CA)
1825  Madilyn Dogs              =  -0.46      210  |   -1.24 2612 |   +0.78  782 |   +1.57 1327 |  NJIT
1826  Madison Ohm               =  -0.47      255  |   +0.32 1222 |   -0.78 2385 |   -5.74 1928 |  Marist
1827  Larissa Hubbard           =  -0.47       78  |   -0.94 2405 |   +0.47 1080 |  -11.01 2281 |  Lamar University
1828  Vanessa Sepulveda         =  -0.47      149  |   -0.62 2109 |   +0.15 1402 |   -6.98 2019 |  Old Dominion
1829  Maria Mejia               =  -0.47      101  |   -0.45 1956 |   -0.02 1590 |  -12.97 2410 |  UC Riverside
1830  Abigail Holtman           =  -0.47      244  |   -0.58 2069 |   +0.11 1456 |   +1.18 1362 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Sarah Miller              =  -0.47      147  |   -0.96 2415 |   +0.49 1064 |   -1.11 1561 |  UC Irvine
1832  Jaida Mcdonald            =  -0.47      137  |   -1.07 2494 |   +0.59  960 |   -8.28 2100 |  Old Dominion
1833  Constanza Aravena         =  -0.48      145  |   -0.47 1988 |   -0.00 1575 |   -7.30 2044 |  Valparaiso
1834  Chanel Ndi                =  -0.48       97  |   -0.10 1599 |   -0.38 2001 |   -8.40 2112 |  Col. of Charleston
1835  Tegan Young               =  -0.48      122  |   -0.15 1650 |   -0.33 1948 |   -3.64 1757 |  UC Davis
1836  Nalyce Dudley             =  -0.48      253  |   -1.18 2580 |   +0.71  853 |   -9.05 2159 |  Sacred Heart
1837  Lina Falk                 =  -0.48      236  |   -1.14 2559 |   +0.66  887 |   +0.11 1464 |  Pepperdine
1838  MELONEY.THAMES            =  -0.48      165  |   +0.05 1463 |   -0.54 2143 |   +5.84  998 |  Southern Miss.
1839  Halle Dolliver            =  -0.48      254  |   +0.75  888 |   -1.24 2716 |   -6.78 2008 |  Omaha
1840  Dora Kastl                =  -0.48      157  |   -0.19 1696 |   -0.29 1903 |   -2.63 1677 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Ella Wickstrom            =  -0.49      198  |   -0.08 1584 |   -0.40 2017 |   -6.26 1965 |  Buffalo
1842  Lexi Carlsen              =  -0.49      192  |   +0.67  947 |   -1.16 2664 |   -8.23 2095 |  Drake
1843  Sam Wills                 =  -0.49      110  |   -0.04 1551 |   -0.45 2064 |   -4.69 1848 |  Harvard
1844  Casey Vyverman            =  -0.49      172  |   -1.00 2444 |   +0.51 1045 |   -3.11 1721 |  Western Mich.
1845  Linda Amaning             =  -0.49      144  |   -0.48 1996 |   -0.01 1582 |   -6.12 1958 |  Central Ark.
1846  Jada Leonard              =  -0.49      142  |   -0.40 1914 |   -0.09 1665 |   -1.15 1564 |  Youngstown St.
1847  Alex Newson               =  -0.49      190  |   +0.02 1489 |   -0.51 2124 |   +3.08 1213 |  Rhode Island
1848  Maren Schmotzer           =  -0.49      159  |   -0.85 2327 |   +0.35 1194 |  -11.61 2319 |  UNI
1849  JoJo Nworie               =  -0.50      164  |   -0.28 1767 |   -0.21 1817 |  -11.64 2322 |  Pacific
1850  Markayla Holland          =  -0.50      246  |   -1.00 2451 |   +0.50 1048 |   -3.84 1774 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Helena Danielewicz        =  -0.50      181  |   -0.00 1514 |   -0.49 2103 |   +4.49 1106 |  Wake Forest
1852  Jayda Holiman             =  -0.51       77  |   -0.14 1643 |   -0.36 1988 |  -12.78 2401 |  East Carolina
1853  Miya Giles-Jones          =  -0.51      122  |   +0.02 1486 |   -0.53 2140 |  -12.88 2403 |  Florida A&M
1854  Alex Covill               =  -0.51      185  |   -0.63 2124 |   +0.13 1426 |   -7.77 2067 |  Washington St.
1855  Sophia LeGoullon          =  -0.51       83  |   -0.63 2125 |   +0.13 1425 |   -2.41 1659 |  William & Mary
1856  Kimora Smith              =  -0.51       79  |   -0.63 2120 |   +0.12 1429 |  -10.87 2276 |  South Carolina St.
1857  Amiyah Buchanan           =  -0.51      160  |   +0.19 1339 |   -0.70 2307 |  -14.31 2471 |  Southern Ind.
1858  Gracie Gallegos           =  -0.52      243  |   -0.49 2003 |   -0.02 1594 |   +0.31 1442 |  UC Irvine
1859  Elizabeth Lavoie          =  -0.52      117  |   -0.37 1874 |   -0.15 1744 |   -0.33 1494 |  New Hampshire
1860  Ify Nwaobi                =  -0.52      173  |   -0.79 2281 |   +0.28 1270 |   -4.94 1871 |  Liberty


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Paula Lopez               =  -0.52      354  |   -0.09 1598 |   -0.42 2043 |   -3.32 1730 |  Detroit Mercy
1862  Shyla Montgomery          =  -0.52      270  |   -1.12 2540 |   +0.60  951 |   -0.15 1476 |  UAlbany
1863  Neso Anisiobi             =  -0.52      186  |   +0.11 1409 |   -0.62 2223 |  -11.22 2293 |  Little Rock
1864  Charlotte Abraham         =  -0.52      228  |   -0.44 1944 |   -0.08 1650 |   -6.53 1982 |  Washington St.
1865  Jermesha Frierson         =  -0.53      228  |   -0.82 2307 |   +0.30 1254 |   -1.19 1569 |  Arkansas St.
1866  Jarahle Daniels           =  -0.53      188  |   -0.90 2373 |   +0.37 1174 |   -1.15 1563 |  Bethune-Cookman
1867  Ava Gugliuzza             =  -0.53      239  |   +0.09 1425 |   -0.62 2215 |   -5.42 1903 |  SIUE
1868  Cora Olsen                =  -0.53      147  |   -0.99 2441 |   +0.46 1095 |   -6.38 1973 |  Omaha
1869  Millie Perry              =  -0.53      121  |   +0.08 1433 |   -0.61 2210 |   -2.73 1689 |  Rider
1870  Laila Abdurraqib          =  -0.53      190  |   +0.50 1084 |   -1.03 2583 |   -7.67 2061 |  New Mexico


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Alisha Murray             =  -0.54      155  |   -1.04 2477 |   +0.51 1043 |  -13.42 2429 |  Alabama A&M
1872  Justine Mouyokolo         =  -0.54      102  |   +0.21 1315 |   -0.75 2348 |   +3.26 1202 |  New Mexico St.
1873  Emerald Parker            =  -0.54      222  |   -0.61 2105 |   +0.07 1492 |  +10.09  719 |  Texas A&M
1874  Kendall Barnes            =  -0.54      110  |   -0.47 1982 |   -0.07 1640 |   -5.50 1909 |  Milwaukee
1875  Elle Blatchford           =  -0.54      187  |   +0.31 1228 |   -0.86 2440 |   -3.96 1784 |  North Florida
1876  Kali Fortson              =  -0.54       83  |   -1.86 2942 |   +1.31  432 |   -6.75 2002 |  Bradley
1877  Erin Sellers              =  -0.55      145  |   -0.18 1681 |   -0.37 1990 |   -4.82 1860 |  Seattle U
1878  Kiyoko Proctor            =  -0.55      246  |   -0.60 2088 |   +0.05 1513 |   -5.87 1939 |  SIUE
1879  Ari Turla                 =  -0.55       95  |   +0.12 1393 |   -0.67 2276 |   -8.76 2136 |  FGCU
1880  Alex Pirog                =  -0.55      130  |   -0.60 2089 |   +0.05 1518 |   -8.25 2097 |  Northern Colo.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Aaryn Battle              =  -0.55      214  |   -1.41 2744 |   +0.86  723 |   -9.08 2162 |  Hampton
1882  Felicia Jacobs            =  -0.55      163  |   -1.52 2806 |   +0.97  632 |   -5.05 1876 |  Hofstra
1883  Maria Messling            =  -0.56      172  |   +0.09 1420 |   -0.65 2261 |   -3.11 1720 |  Western Ill.
1884  Tatiana Collazo           =  -0.56      132  |   -1.26 2635 |   +0.70  861 |   -2.05 1625 |  UTEP
1885  Promise Njoku             =  -0.56      103  |   -1.77 2913 |   +1.21  480 |   +2.72 1237 |  UNCW
1886  Lianna Baxter             =  -0.56      164  |   -1.00 2447 |   +0.44 1120 |   -4.03 1790 |  Oakland
1887  Anya George               =  -0.56      189  |   -1.29 2655 |   +0.73  825 |  -19.08 2693 |  Coppin St.
1888  Carrington Jones          =  -0.56      237  |   +0.32 1214 |   -0.89 2470 |  -16.62 2582 |  Southeast Mo. St.
1889  Charish Thompson          =  -0.57      160  |   -0.73 2220 |   +0.16 1398 |   -3.31 1728 |  Charlotte
1890  Cheyanne Kemp             =  -0.57      139  |   -0.26 1754 |   -0.31 1926 |   -5.16 1882 |  Central Ark.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Meghan Murray             =  -0.57      214  |   +0.82  844 |   -1.39 2781 |   +0.40 1429 |  Robert Morris
1892  Keandra Koorits           =  -0.57      157  |   +0.00 1509 |   -0.57 2183 |   -0.79 1535 |  Pepperdine
1893  Osadebamwen Igbinedion Om =  -0.57      182  |   -0.81 2296 |   +0.24 1313 |   -9.54 2193 |  Valparaiso
1894  Alena Fusetti             =  -0.57      177  |   -0.29 1775 |   -0.28 1891 |   -6.22 1963 |  Mercyhurst
1895  Britiya Curtis            =  -0.57      295  |   -0.59 2083 |   +0.01 1555 |   -2.77 1693 |  Nicholls
1896  Giselle Grant             =  -0.57      154  |   -1.41 2749 |   +0.84  739 |   -4.17 1804 |  Iona
1897  Da’Nae Jefferson          =  -0.57       93  |   -0.46 1968 |   -0.11 1700 |   -9.08 2163 |  Northern Colo.
1898  Teriyah McFadden          =  -0.58      248  |   -1.71 2892 |   +1.14  525 |  -13.65 2442 |  LIU
1899  Addison Godby             =  -0.58      191  |   -1.35 2700 |   +0.78  785 |  -13.12 2417 |  Stetson
1900  Izzy Pugh                 =  -0.58      208  |   +0.32 1219 |   -0.90 2483 |   -4.64 1843 |  Milwaukee


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Sofia Moschen             =  -0.58       76  |   -0.79 2273 |   +0.21 1350 |  -17.24 2604 |  Stetson
1902  Sophia Rampulla           =  -0.58       97  |   +0.19 1333 |   -0.77 2381 |   -5.84 1937 |  Milwaukee
1903  KK Brodie                 =  -0.58      206  |   -0.85 2329 |   +0.27 1278 |  -11.46 2311 |  Belmont
1904  Niera Stevens             =  -0.59       78  |   -1.34 2688 |   +0.75  811 |   -6.61 1989 |  Mercyhurst
1905  Sophia Loden              =  -0.59      193  |   +0.12 1399 |   -0.71 2312 |  -15.31 2523 |  Southern Ind.
1906  Peyton Bradley            =  -0.59      156  |   -0.15 1649 |   -0.44 2059 |   -2.37 1652 |  UAB
1907  Jessie Joaquim            =  -0.59      251  |   -1.09 2512 |   +0.50 1049 |   -9.61 2196 |  Akron
1908  Kate Holmquist            =  -0.59       86  |   -0.77 2256 |   +0.18 1376 |   -8.47 2117 |  Montana
1909  Kennedy Lee               =  -0.59      172  |   -1.02 2461 |   +0.43 1124 |   -2.52 1666 |  San Diego St.
1910  Elizabeth Abiara          =  -0.59      172  |   +0.28 1257 |   -0.88 2461 |   +3.35 1198 |  Sacramento St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Sophia Pearl              =  -0.59      259  |   +0.66  959 |   -1.25 2724 |   +3.91 1155 |  Furman
1912  Brooklyn Hall             =  -0.60      215  |   -0.25 1749 |   -0.34 1966 |   -2.24 1639 |  Marquette
1913  Anja Djukic               =  -0.60      181  |   -0.65 2138 |   +0.05 1515 |   -4.50 1830 |  Coastal Carolina
1914  Brianna Hill              =  -0.60      102  |   -1.06 2490 |   +0.46 1092 |  -17.47 2613 |  Chicago St.
1915  Kyaija Stewart            =  -0.60      113  |   -0.52 2030 |   -0.07 1646 |  -14.29 2470 |  Presbyterian
1916  Leah Crosby               =  -0.60      301  |   -0.82 2304 |   +0.22 1330 |  -11.67 2324 |  FDU
1917  Mia Hammonds              =  -0.60      208  |   -0.58 2072 |   -0.02 1593 |   -4.01 1786 |  UTSA
1918  Isabella Miljkovic        =  -0.60       82  |   -0.52 2023 |   -0.08 1659 |   -5.31 1890 |  Western Mich.
1919  Ava Markowski             =  -0.61      198  |   -0.35 1850 |   -0.25 1855 |   -7.07 2029 |  Omaha
1920  Olivia Moore              =  -0.61      171  |   +0.33 1210 |   -0.94 2506 |  -16.89 2591 |  Northern Ariz.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Justus Fitzgerald         =  -0.61      111  |   -0.75 2243 |   +0.14 1412 |   -7.82 2073 |  Hampton
1922  Sophie Sene               =  -0.61      103  |   -0.96 2422 |   +0.35 1195 |   +5.21 1046 |  Colorado St.
1923  Keke Butler               =  -0.61      158  |   -1.09 2511 |   +0.48 1072 |   -7.50 2051 |  Fla. Atlantic
1924  Caitlyn Jones             =  -0.61      399  |   +0.52 1064 |   -1.13 2651 |   +4.39 1115 |  UCF
1925  Dylan Mogel               =  -0.62       83  |   -0.14 1641 |   -0.48 2087 |   -0.90 1542 |  Seattle U
1926  London Harvey             =  -0.62      162  |   -1.46 2777 |   +0.85  733 |   -6.99 2020 |  Longwood
1927  Da'Naya Ross              =  -0.62      249  |   +0.25 1275 |   -0.87 2458 |  -10.79 2269 |  Grambling
1928  Jasmine Nivar             =  -0.62      155  |   -0.71 2203 |   +0.09 1473 |   +3.84 1162 |  Florida St.
1929  Noelle Anthon             =  -0.62       82  |   -0.63 2116 |   +0.00 1567 |   +0.43 1427 |  Marquette
1930  Myah Hazelton             =  -0.62      130  |   -1.34 2693 |   +0.72  839 |   +8.26  830 |  Rice


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Nuria Mucongo             =  -0.63       96  |   -0.97 2423 |   +0.34 1208 |  -11.70 2329 |  ULM
1932  Mariah Sain               =  -0.63      237  |   -0.11 1616 |   -0.51 2125 |   -3.02 1712 |  Charlotte
1933  Nuria Ausaverri           =  -0.63      104  |   +0.23 1301 |   -0.86 2442 |   -0.70 1528 |  Boston College
1934  Makiah Asidanya           =  -0.63      110  |   -0.87 2351 |   +0.24 1309 |   -3.59 1752 |  UC Irvine
1935  Malaya Jones              =  -0.63      289  |   -1.12 2538 |   +0.49 1067 |   -2.16 1634 |  Louisiana
1936  Mia Moore                 =  -0.64      158  |   -2.16 3017 |   +1.52  337 |   -9.87 2211 |  Queens (NC)
1937  Nia Coleman               =  -0.64      253  |   +0.31 1234 |   -0.95 2513 |  -11.89 2343 |  West Florida
1938  Kearra Jones              =  -0.64      172  |   -0.51 2021 |   -0.13 1720 |   -2.66 1683 |  Howard
1939  McKenna Johnson           =  -0.65       89  |   -0.73 2227 |   +0.09 1472 |   -6.68 1994 |  North Dakota St.
1940  Meghan Gentile            =  -0.65      232  |   +0.45 1116 |   -1.10 2626 |   +1.43 1340 |  West Ga.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Maia Rhay                 =  -0.65      103  |   -0.25 1744 |   -0.40 2013 |  -11.62 2320 |  Utah Tech
1942  Ni'Rah Clark              =  -0.65      119  |   -0.23 1727 |   -0.42 2041 |  -11.68 2325 |  Eastern Mich.
1943  Sahnya Jah                =  -0.65      155  |   -0.61 2103 |   -0.04 1615 |   -3.07 1717 |  Cincinnati
1944  Chloe Escanillas          =  -0.66      149  |   +0.51 1074 |   -1.16 2668 |   -6.46 1977 |  Marist
1945  Jocelyne Grier            =  -0.66      348  |   -0.47 1985 |   -0.18 1782 |   -0.16 1479 |  Boston College
1946  Kali Barrett              =  -0.66       94  |   -1.18 2575 |   +0.52 1033 |   -1.04 1555 |  Cincinnati
1947  Deborah Orianegbena       =  -0.66      232  |   +0.53 1057 |   -1.19 2684 |   -5.77 1931 |  South Alabama
1948  Jaeda Wilson              =  -0.66      175  |   +0.03 1481 |   -0.69 2295 |   -4.24 1811 |  George Washington
1949  Zoey Rixter               =  -0.66      164  |   -1.21 2596 |   +0.55 1003 |  -10.32 2235 |  Hampton
1950  Aisha Dabo                =  -0.66      116  |   -0.56 2056 |   -0.11 1690 |   -4.85 1864 |  Drexel


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Anaya Karriem             =  -0.66      138  |   -0.64 2134 |   -0.02 1592 |  -14.27 2468 |  N.C. A&T
1952  Nya Burns                 =  -0.67      186  |   -0.72 2208 |   +0.05 1517 |   -1.27 1575 |  UAB
1953  Avery Cooper              =  -0.67       83  |   +0.33 1205 |   -1.00 2554 |   -5.34 1893 |  Creighton
1954  Mackenzie Blackford       =  -0.67      259  |   -0.50 2006 |   -0.17 1770 |   -1.53 1593 |  Robert Morris
1955  Mia Galbraith             =  -0.67      148  |   -0.13 1629 |   -0.54 2151 |   -8.14 2089 |  Northern Colo.
1956  Melissa Odom              =  -0.67      125  |   -0.30 1790 |   -0.37 1992 |   +5.36 1031 |  Florida St.
1957  Isobel Bunyan             =  -0.67       85  |   -1.15 2562 |   +0.47 1083 |   -9.02 2157 |  Montana St.
1958  Aniya Hubbard             =  -0.67      253  |   -0.26 1755 |   -0.41 2025 |   -9.26 2178 |  Troy
1959  Grace O'Gara              =  -0.67      308  |   +0.43 1139 |   -1.10 2628 |   +2.16 1283 |  West Ga.
1960  Helen Holley              =  -0.68      146  |   -0.12 1621 |   -0.56 2164 |  -13.35 2427 |  Ball St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Deena Holmes              =  -0.68       76  |   -0.18 1677 |   -0.50 2110 |  -25.17 2903 |  Southeastern La.
1962  Lilli Barnes              =  -0.68      262  |   +0.46 1109 |   -1.14 2659 |   -9.62 2197 |  Ball St.
1963  Kamryn Kitchen            =  -0.68      219  |   +0.67  951 |   -1.35 2767 |   -2.76 1691 |  Coastal Carolina
1964  Isabella Ragone           =  -0.68       91  |   -0.04 1547 |   -0.65 2254 |  +13.70  565 |  Notre Dame
1965  Karma Wynn                =  -0.68      159  |   -0.31 1804 |   -0.37 1995 |  -17.90 2638 |  Northwestern St.
1966  Jamiria Jones             =  -0.69      181  |   -0.76 2245 |   +0.07 1491 |   -4.64 1844 |  Ga. Southern
1967  Maiesha Washington        =  -0.69      195  |   -1.08 2502 |   +0.39 1152 |   -0.59 1518 |  Missouri St.
1968  Erica Carr                =  -0.69      176  |   -0.18 1685 |   -0.51 2116 |  -19.55 2709 |  Northwestern St.
1969  Julia Hall                =  -0.69      222  |   -0.01 1518 |   -0.68 2286 |   -2.57 1671 |  IU Indy
1970  Helena Keane              =  -0.69      122  |   -0.77 2259 |   +0.08 1475 |   -3.07 1718 |  Yale


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Amany Lopez               =  -0.69      105  |   -1.00 2446 |   +0.31 1240 |  -11.43 2306 |  UNC Asheville
1972  Zaviyana Madison          =  -0.69      174  |   -0.91 2380 |   +0.21 1341 |   -8.81 2140 |  UIW
1973  Nora Arozena              =  -0.69       77  |   -1.40 2737 |   +0.71  851 |   -5.61 1918 |  Boston College
1974  Mikayla Johnson           =  -0.69      105  |   -0.46 1963 |   -0.24 1842 |   +4.55 1103 |  UCF
1975  Sa'lah Hemingway          =  -0.69      188  |   -0.07 1570 |   -0.63 2230 |   -2.35 1649 |  Howard
1976  Rita Gomes                =  -0.70      102  |   -0.07 1573 |   -0.63 2228 |   -8.55 2121 |  Milwaukee
1977  Alli Carlson              =  -0.70      207  |   -1.88 2946 |   +1.18  498 |   -3.89 1777 |  Western Mich.
1978  Amor Harris               =  -0.70      139  |   -0.27 1756 |   -0.43 2053 |   -3.74 1767 |  George Washington
1979  Gabby Scott               =  -0.70       90  |   +0.55 1042 |   -1.25 2721 |   -1.38 1581 |  UMBC
1980  N'na Konate               =  -0.70      117  |   -0.23 1728 |   -0.47 2085 |   -4.57 1838 |  George Washington


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Sophi Hutchison           =  -0.70       90  |   -1.12 2542 |   +0.42 1134 |   -9.08 2161 |  La Salle
1982  Amina Traore              =  -0.71      244  |   +0.19 1338 |   -0.90 2481 |   -2.59 1673 |  Marquette
1983  Cloe Vecina               =  -0.71      258  |   +0.01 1501 |   -0.72 2320 |   -2.44 1661 |  Yale
1984  Alena Cofield             =  -0.71      129  |   -0.26 1752 |   -0.44 2060 |   -4.37 1819 |  Rider
1985  Kailah Correa             =  -0.71      123  |   -0.78 2265 |   +0.08 1487 |   -0.25 1487 |  Monmouth
1986  Abby Duchscherer          =  -0.71       80  |   -0.09 1590 |   -0.62 2221 |  -11.65 2323 |  North Dakota
1987  Lauren Wright             =  -0.71      159  |   -0.90 2375 |   +0.19 1365 |   -5.70 1924 |  American
1988  Amy Kurkowski             =  -0.71      204  |   -0.76 2251 |   +0.05 1508 |   -9.05 2160 |  North Ala.
1989  Madison Davis             =  -0.71      212  |   +0.11 1401 |   -0.83 2417 |   -2.33 1647 |  Western Ill.
1990  Molly Joyce               =  -0.71      260  |   -0.73 2224 |   +0.02 1553 |   +2.87 1224 |  South Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Ella Kreuzer              =  -0.72      209  |   +0.06 1457 |   -0.77 2377 |   -3.78 1771 |  Bucknell
1992  Colleen Phiri             =  -0.72      226  |   -0.81 2292 |   +0.09 1469 |   -5.58 1916 |  Holy Cross
1993  Cristina Sánchez Cerqueir =  -0.72      209  |   -1.34 2694 |   +0.63  920 |  -11.46 2312 |  San Jose St.
1994  Jada Cook                 =  -0.72      151  |   +0.07 1440 |   -0.79 2388 |   -3.17 1723 |  Stony Brook
1995  Breah Franks              =  -0.72       97  |   -1.00 2449 |   +0.28 1266 |  -12.00 2348 |  Queens (NC)
1996  Kasey Bretones            =  -0.72      228  |   +0.40 1154 |   -1.12 2638 |   -6.11 1956 |  Marist
1997  Sira Diarra               =  -0.72       92  |   -0.95 2411 |   +0.23 1321 |   -2.82 1698 |  Robert Morris
1998  Lexi Sepulveda            =  -0.72      166  |   -0.44 1939 |   -0.28 1887 |  -14.57 2485 |  Southern Ind.
1999  Colleena Bryant           =  -0.72      127  |   +0.70  927 |   -1.42 2801 |   -6.89 2012 |  Detroit Mercy
2000  Audrey Shields            =  -0.72      137  |   -0.48 1994 |   -0.24 1848 |   -5.08 1879 |  Providence


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Alexis Riggs              =  -0.72      129  |   -0.52 2031 |   -0.20 1804 |   -2.65 1681 |  VCU
2002  Briana Rivera             =  -0.73      220  |   -0.81 2293 |   +0.08 1477 |  -12.31 2370 |  Samford
2003  Nika Lokica               =  -0.73      298  |   +0.83  830 |   -1.56 2868 |   -2.80 1696 |  Purdue Fort Wayne
2004  Kylie Marshall            =  -0.73      142  |   -0.98 2432 |   +0.26 1295 |   +5.11 1051 |  Southern Miss.
2005  Skyla Tuthill             =  -0.73      241  |   -0.46 1962 |   -0.28 1883 |   -7.09 2032 |  Fla. Atlantic
2006  Jade Crook                =  -0.73      169  |   -0.37 1879 |   -0.36 1982 |   +8.02  848 |  Colorado
2007  Mildred Dibua             =  -0.74      202  |   -0.59 2085 |   -0.15 1752 |   -6.55 1984 |  East Carolina
2008  Jenna Twedt               =  -0.74      164  |   +0.39 1157 |   -1.13 2650 |  -16.57 2581 |  UNI
2009  Cameron McNamara          =  -0.74      199  |   -0.64 2129 |   -0.10 1685 |   +2.92 1220 |  Bryant
2010  Micaela Carter            =  -0.74      301  |   +0.38 1172 |   -1.12 2639 |   -9.94 2213 |  Kansas City


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Molly O'Riordan           =  -0.74      251  |   -0.89 2366 |   +0.15 1404 |   -2.64 1679 |  Dayton
2012  Olivia Smith              =  -0.74      252  |   -0.80 2282 |   +0.05 1512 |   -2.43 1660 |  IU Indy
2013  Payton Rechlicz           =  -0.75      322  |   -0.10 1607 |   -0.64 2246 |   -4.36 1818 |  Milwaukee
2014  Kelsey Langston           =  -0.75      202  |   -1.25 2625 |   +0.50 1046 |   -9.72 2200 |  Cornell
2015  Elise Hill                =  -0.75      171  |   -1.69 2882 |   +0.94  656 |   +0.32 1438 |  SMU
2016  Zy Thompson               =  -0.75       92  |   -0.37 1872 |   -0.38 2003 |   -5.42 1902 |  McNeese
2017  Ineivi Plata              =  -0.75      209  |   -0.40 1915 |   -0.35 1971 |  -17.74 2630 |  Saint Peter's
2018  Fabiana Poindujour        =  -0.75      236  |   -0.44 1945 |   -0.31 1928 |   -8.90 2150 |  LIU
2019  A'Maya Holton             =  -0.75      199  |   -0.50 2012 |   -0.25 1850 |   -9.76 2201 |  UIW
2020  Lea Bartelme              =  -0.75      170  |   -0.37 1870 |   -0.39 2008 |   +3.77 1169 |  Maryland


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Alanna Neale              =  -0.76      291  |   -0.03 1539 |   -0.73 2336 |   -2.38 1654 |  Seattle U
2022  Zeynep Ozel               =  -0.76      226  |   -0.63 2118 |   -0.13 1727 |   -0.42 1502 |  Dartmouth
2023  Aubrey Cook               =  -0.76       92  |   -1.09 2510 |   +0.33 1214 |  -14.44 2477 |  Utah Tech
2024  Elyse MacDonough          =  -0.76      189  |   -0.51 2019 |   -0.25 1853 |   -0.65 1524 |  St. Bonaventure
2025  Kayla Cleaveland          =  -0.76      260  |   -0.66 2145 |   -0.10 1686 |   -4.13 1799 |  Ga. Southern
2026  Sa'Mahn Johnson           =  -0.76      207  |   +0.67  943 |   -1.44 2810 |   -5.44 1904 |  NIU
2027  Ny'Keria Flowers          =  -0.77      103  |   +0.18 1342 |   -0.95 2514 |  -14.89 2502 |  Alabama St.
2028  Jada Mills                =  -0.77      127  |   -0.93 2397 |   +0.17 1387 |  -17.91 2639 |  Saint Peter's
2029  Anilys Rolon              =  -0.77      172  |   -0.68 2163 |   -0.09 1670 |   -5.70 1925 |  Col. of Charleston
2030  Miriam Diala              =  -0.77       88  |   +0.55 1043 |   -1.31 2750 |   -9.58 2195 |  Toledo


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Maeve McErlane            =  -0.77       91  |   -0.38 1884 |   -0.39 2010 |   +4.46 1111 |  Colorado
2032  Danielle Bennett          =  -0.77      126  |   -0.50 2004 |   -0.28 1885 |   -4.22 1810 |  Nicholls
2033  Avery Gordon              =  -0.78      149  |   -0.34 1831 |   -0.44 2057 |   +0.56 1419 |  Purdue
2034  Lucia Moreno              =  -0.78       95  |   -0.87 2352 |   +0.10 1465 |  -15.91 2544 |  UC Riverside
2035  Kayden Clark              =  -0.78      164  |   +0.25 1281 |   -1.03 2584 |  -13.44 2431 |  Le Moyne
2036  Lydia Cajuste             =  -0.78      142  |   -0.21 1707 |   -0.58 2185 |   -8.76 2137 |  SFA
2037  Esther Kursite            =  -0.78      149  |   -0.84 2320 |   +0.05 1507 |   -5.81 1936 |  South Alabama
2038  Gabriella Morales         =  -0.78      114  |   -0.56 2062 |   -0.22 1828 |  -10.82 2271 |  Jacksonville St.
2039  Laura Molnárová           =  -0.78      115  |   +0.34 1199 |   -1.12 2643 |  -18.98 2689 |  LIU
2040  Maria Anais Rodriguez     =  -0.78      197  |   -0.68 2167 |   -0.10 1684 |   -0.39 1499 |  Xavier


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Amiyah Donaldson          =  -0.78      114  |   -1.44 2766 |   +0.66  892 |   -8.89 2148 |  Hampton
2042  SAMIAH.PUCKETT            =  -0.79       99  |   -0.45 1953 |   -0.34 1964 |  -10.69 2264 |  South Carolina St.
2043  Genevive Wedemeyer        =  -0.79      169  |   -0.57 2067 |   -0.22 1826 |   +1.86 1315 |  Bryant
2044  Hannah Moss               =  -0.79      147  |   +0.06 1456 |   -0.85 2432 |   +3.28 1200 |  Western Caro.
2045  Tiana Thompson            =  -0.79      214  |   -0.04 1554 |   -0.75 2350 |   -7.53 2053 |  La Salle
2046  Dylan Philip              =  -0.79       95  |   -1.10 2514 |   +0.30 1251 |  -11.91 2345 |  Montana St.
2047  Tracey Bershers           =  -0.80      158  |   -0.15 1653 |   -0.64 2248 |  -10.03 2217 |  Kennesaw St.
2048  Isa Grant                 =  -0.80      109  |   +0.62  991 |   -1.42 2800 |   -9.20 2173 |  Navy
2049  Danielle Cameron          =  -0.80      249  |   -0.23 1726 |   -0.57 2181 |   -1.04 1554 |  Youngstown St.
2050  Justine Henry             =  -0.80      283  |   +0.75  887 |   -1.55 2864 |   -6.76 2007 |  Marist


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Sophia Dignadice          =  -0.81       91  |   +0.42 1145 |   -1.22 2704 |  -12.30 2368 |  CSUN
2052  Ella Corry                =  -0.81      291  |   +0.42 1141 |   -1.23 2710 |   -7.20 2038 |  Buffalo
2053  Belle Bramer              =  -0.81       79  |   -0.36 1861 |   -0.45 2063 |  -10.67 2263 |  Lehigh
2054  Destiny Macharia          =  -0.81      103  |   -0.50 2009 |   -0.31 1923 |  +10.75  689 |  Butler
2055  Cam Ward                  =  -0.81      170  |   +0.52 1068 |   -1.33 2757 |  -10.04 2219 |  Jacksonville St.
2056  Braylee Winfrey           =  -0.81      198  |   +0.04 1470 |   -0.85 2434 |   -8.73 2133 |  SFA
2057  Nora Ezike                =  -0.81      278  |   +0.17 1352 |   -0.98 2544 |   -6.65 1991 |  Stanford
2058  Mackenzie Mori            =  -0.82       81  |   -0.82 2305 |   +0.00 1565 |  -14.22 2465 |  Maine
2059  Destinee Salgado          =  -0.82       90  |   -0.05 1561 |   -0.77 2371 |   -5.80 1934 |  Charlotte
2060  Colleen Besachio          =  -0.82      131  |   -0.35 1841 |   -0.47 2082 |   -4.57 1839 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Jayla Williams            =  -0.82      121  |   -1.13 2549 |   +0.31 1244 |   -6.03 1949 |  Creighton
2062  Aina Grane Torres         =  -0.82      177  |   -1.18 2578 |   +0.36 1187 |   -8.75 2135 |  Boston U.
2063  Peyton Hill               =  -0.82      278  |   +0.31 1236 |   -1.13 2649 |  -14.63 2489 |  Eastern Mich.
2064  LaReesha Cawthorn         =  -0.83      198  |   +0.28 1259 |   -1.11 2633 |   -8.91 2152 |  Tennessee Tech
2065  Ava Marr                  =  -0.83      188  |   -0.18 1678 |   -0.65 2258 |   +5.45 1023 |  Fresno St.
2066  Catherine Gilwee          =  -0.83      286  |   +1.27  575 |   -2.10 3009 |   -2.39 1655 |  Vermont
2067  Denver Anderson           =  -0.83      160  |   -1.46 2773 |   +0.63  921 |   -4.25 1812 |  Southern Utah
2068  Jana Falsdottir           =  -0.83      218  |   -0.06 1569 |   -0.77 2372 |   -6.43 1975 |  Cal St. Fullerton
2069  Lili Harrison             =  -0.83       80  |   -1.10 2522 |   +0.27 1277 |   -9.50 2190 |  Wichita St.
2070  Nia Chima                 =  -0.83      203  |   -0.70 2194 |   -0.13 1725 |   +1.87 1314 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Ashlynn Chlarson          =  -0.84      118  |   -0.31 1807 |   -0.52 2130 |   -2.53 1667 |  Grand Canyon
2072  Takeira Ramey             =  -0.84      123  |   -1.06 2488 |   +0.22 1331 |   -3.68 1762 |  Loyola Maryland
2073  Taylor Derkack            =  -0.84      117  |   -0.09 1593 |   -0.75 2351 |   -8.51 2120 |  Massachusetts
2074  Lexi Blue                 =  -0.84      230  |   +0.01 1497 |   -0.85 2439 |   +0.35 1436 |  Northwestern
2075  Rose Azmoudeh             =  -0.84      231  |   -0.34 1829 |   -0.51 2114 |   -8.30 2102 |  Boston U.
2076  Otaifo Esenabhalu         =  -0.84      183  |   -0.81 2297 |   -0.03 1599 |   +1.60 1326 |  North Texas
2077  Marley Long               =  -0.84      134  |   -0.30 1793 |   -0.54 2150 |   -3.02 1713 |  William & Mary
2078  Emilie Beggs              =  -0.85       99  |   +0.48 1091 |   -1.33 2760 |   +0.41 1428 |  San Francisco
2079  Haya Abdel Aal            =  -0.85       92  |   -0.73 2222 |   -0.12 1705 |  -22.27 2801 |  Bellarmine
2080  Mia Gaines                =  -0.85       81  |   -0.93 2400 |   +0.09 1474 |   -4.72 1853 |  Southern Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Alex Brown                =  -0.85      114  |   -0.89 2360 |   +0.04 1528 |   -2.31 1643 |  Stony Brook
2082  Olivia Stephens           =  -0.85       83  |   -0.09 1589 |   -0.76 2365 |   -8.08 2087 |  Utah Valley
2083  Abbie Boutilier           =  -0.85      190  |   -2.00 2975 |   +1.15  519 |  -18.45 2664 |  Eastern Ill.
2084  Kiara Croskey             =  -0.85      161  |   -1.59 2841 |   +0.73  830 |   +1.79 1318 |  Austin Peay
2085  Aiyanna Culver            =  -0.86      114  |   +0.01 1500 |   -0.87 2448 |   -8.37 2105 |  ULM
2086  Rory Conboy               =  -0.86       86  |   -0.42 1927 |   -0.43 2052 |  -10.70 2265 |  SIUE
2087  Reagan Jackson            =  -0.86      166  |   -0.70 2185 |   -0.16 1758 |   -1.02 1549 |  Cincinnati
2088  Chloe Parker              =  -0.86       92  |   -0.40 1905 |   -0.46 2072 |   -5.67 1923 |  Air Force
2089  Parris Parham             =  -0.86      271  |   -0.89 2361 |   +0.03 1533 |   +1.83 1316 |  West Ga.
2090  Kayanna Cox               =  -0.86      197  |   -0.24 1738 |   -0.62 2216 |   -8.26 2098 |  UIW


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Camille Wiley             =  -0.86      118  |   -1.11 2531 |   +0.25 1301 |  -24.22 2867 |  LIU
2092  Myka Perry                =  -0.86      214  |   -0.44 1940 |   -0.42 2039 |   -8.73 2132 |  SFA
2093  Nicole Melious            =  -0.87      355  |   +0.67  944 |   -1.54 2857 |   -0.31 1491 |  Siena
2094  Audreonia Benson          =  -0.87      143  |   -1.83 2929 |   +0.96  637 |   -4.57 1840 |  Arkansas St.
2095  Mame Kane                 =  -0.87      127  |   -1.15 2565 |   +0.28 1271 |  -29.77 3000 |  Texas Southern
2096  Kira-May Filemu           =  -0.87      216  |   -0.57 2064 |   -0.31 1930 |   -6.71 1996 |  CSUN
2097  Caydence Hadley           =  -0.87      301  |   +0.48 1090 |   -1.36 2770 |   -0.83 1538 |  Siena
2098  Na-kyah Williams          =  -0.88      168  |   -1.33 2683 |   +0.45 1103 |  -10.39 2241 |  Central Conn. St.
2099  Mari Milton               =  -0.88      282  |   -1.05 2483 |   +0.17 1379 |   -4.53 1833 |  Wichita St.
2100  Olivia Flynn              =  -0.88      172  |   +0.22 1310 |   -1.10 2627 |   -2.32 1645 |  IU Indy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Leyocha Marigney          =  -0.88      126  |   -1.34 2689 |   +0.46 1099 |   -8.29 2101 |  Marshall
2102  Indya Davis               =  -0.88      215  |   -1.23 2608 |   +0.35 1197 |  -20.91 2764 |  Central Mich.
2103  Anaya Harris              =  -0.88      141  |   -0.01 1523 |   -0.87 2452 |   -7.05 2028 |  Marshall
2104  Carly Sweazie             =  -0.88      100  |   -0.82 2309 |   -0.06 1631 |   -3.55 1748 |  NJIT
2105  Bailey Hape               =  -0.89      100  |   -0.68 2166 |   -0.21 1809 |  -17.51 2618 |  Samford
2106  Callie Levin              =  -0.89      248  |   +0.82  839 |   -1.71 2918 |  -12.75 2395 |  UNI
2107  Savannah McGowan          =  -0.90       93  |   -0.60 2094 |   -0.29 1908 |   -7.01 2024 |  St. Thomas (MN)
2108  Brooklyn Fely             =  -0.90      209  |   -0.26 1751 |   -0.64 2240 |   -2.83 1699 |  Southern Utah
2109  Jaety Mandaquit           =  -0.90      106  |   -0.70 2183 |   -0.20 1805 |   +0.12 1463 |  Sacramento St.
2110  Emma Bryant               =  -0.90      118  |   -2.04 2984 |   +1.14  523 |   -4.59 1841 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Kaiya Rain Tucker         =  -0.90      302  |   -0.82 2306 |   -0.08 1649 |   -1.53 1592 |  Siena
2112  Stephie Salumu            =  -0.90      195  |   -1.12 2543 |   +0.22 1335 |  -20.38 2745 |  Northwestern St.
2113  Ayianna Johnson           =  -0.91      132  |   -0.40 1911 |   -0.50 2111 |   +5.30 1035 |  Arkansas
2114  Jailah Pelly              =  -0.91      246  |   +0.16 1368 |   -1.06 2603 |  -17.43 2612 |  Ark.-Pine Bluff
2115  Nadia Bernard             =  -0.91      155  |   -0.79 2272 |   -0.12 1712 |   -7.76 2065 |  CSUN
2116  Sierra Carson             =  -0.91      169  |   -1.28 2649 |   +0.37 1180 |   -1.37 1580 |  Dartmouth
2117  Dylan Tse                 =  -0.91       82  |   -1.49 2794 |   +0.58  971 |  -15.05 2513 |  UC Riverside
2118  Shariah Baynes            =  -0.92      179  |   -0.70 2191 |   -0.22 1821 |   +0.95 1382 |  UMBC
2119  Elyse Mitchell            =  -0.92      137  |   -1.44 2767 |   +0.53 1026 |  -14.55 2484 |  CSU Bakersfield
2120  Ema Karim                 =  -0.92      205  |   -0.26 1753 |   -0.65 2262 |   -4.12 1798 |  Hofstra


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Amaya Robinson            =  -0.92      128  |   +0.94  749 |   -1.85 2959 |   -2.47 1664 |  Duquesne
2122  Maeva Fotsa               =  -0.92       99  |   -0.09 1594 |   -0.83 2419 |   -7.29 2041 |  Robert Morris
2123  Christina Liggio          =  -0.92      135  |   -0.71 2204 |   -0.22 1820 |   -6.70 1995 |  Navy
2124  Jadyn Fife                =  -0.93      172  |   -0.57 2066 |   -0.36 1981 |   -6.15 1961 |  East Texas A&M
2125  Mallory McQuietor         =  -0.93      192  |   -0.53 2038 |   -0.40 2015 |  -17.79 2634 |  Denver
2126  Maxine Sutisna            =  -0.93       91  |   +0.10 1410 |   -1.04 2589 |   -8.39 2108 |  Cal St. Fullerton
2127  Viktoria Ranisavljevic    =  -0.93      155  |   -0.78 2262 |   -0.16 1757 |   -3.92 1780 |  UAB
2128  Mirembe Twehamye Montanan =  -0.94      211  |   +0.36 1184 |   -1.30 2742 |  -17.76 2632 |  Utah St.
2129  Reese Downey              =  -0.94      334  |   -1.51 2800 |   +0.57  977 |  -11.70 2328 |  FDU
2130  MORGAN.COCHRAN            =  -0.94      110  |   -1.79 2920 |   +0.85  730 |   -7.19 2037 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Savanna Jones             =  -0.94      103  |   -0.81 2300 |   -0.13 1721 |   -2.81 1697 |  Seton Hall
2132  Aminata Sowe              =  -0.94      250  |   -0.61 2100 |   -0.33 1957 |   -3.29 1727 |  Louisiana
2133  Mahaila Harrison          =  -0.94      234  |   +0.33 1204 |   -1.28 2733 |  -11.23 2294 |  Nevada
2134  Atreonia Garner           =  -0.94       93  |   -1.08 2505 |   +0.14 1415 |  -16.14 2560 |  Little Rock
2135  Eva DeChent               =  -0.95      258  |   -0.74 2233 |   -0.21 1812 |   -2.70 1686 |  San Diego St.
2136  Faith Walker              =  -0.95      163  |   +0.11 1408 |   -1.06 2600 |  -10.27 2232 |  Ball St.
2137  Delaney Arredondo         =  -0.95      115  |   -0.79 2274 |   -0.16 1759 |  -12.25 2363 |  Nevada
2138  Zyriah Price              =  -0.95      137  |   -0.40 1903 |   -0.55 2163 |   -8.83 2142 |  Hawaii
2139  Mia Davis                 =  -0.95      243  |   -0.18 1686 |   -0.77 2376 |   -6.74 2000 |  Old Dominion
2140  Jasmine Fearne            =  -0.95      136  |   +0.66  960 |   -1.61 2890 |  -11.48 2315 |  Wright St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Karsyn Norman             =  -0.96      301  |   +0.16 1364 |   -1.12 2642 |  -12.26 2364 |  Ball St.
2142  Drew Alexander            =  -0.96       78  |   -0.55 2050 |   -0.41 2023 |  -22.10 2797 |  N.C. A&T
2143  Jessica Wangolo           =  -0.97      104  |   -0.38 1880 |   -0.59 2197 |  -15.92 2545 |  Le Moyne
2144  Christa Ramos             =  -0.97       85  |   -0.54 2042 |   -0.43 2048 |  -16.03 2552 |  Central Conn. St.
2145  Ada Anamekwe              =  -0.97      229  |   -0.99 2442 |   +0.03 1542 |   -0.52 1511 |  Mercer
2146  Jenna Cook                =  -0.97       82  |   -0.55 2047 |   -0.42 2042 |  -14.23 2466 |  Central Ark.
2147  Elise Horne               =  -0.97       86  |   +0.17 1348 |   -1.14 2658 |  -16.32 2569 |  UTRGV
2148  Jasmine Matthews          =  -0.97      187  |   +0.04 1472 |   -1.01 2561 |   -4.43 1825 |  Nicholls
2149  Ellery Minch              =  -0.97       89  |   -0.20 1703 |   -0.77 2370 |   -8.55 2122 |  Western Ky.
2150  Hayden Kaut               =  -0.97      101  |   +0.25 1282 |   -1.22 2702 |   -9.10 2165 |  Montana


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Tayla Barros              =  -0.97      181  |   -1.03 2464 |   +0.06 1506 |  -10.26 2231 |  Troy
2152  Hannah Griffin            =  -0.97      250  |   +0.46 1112 |   -1.43 2807 |   -6.41 1974 |  Holy Cross
2153  Teyahna Bond              =  -0.97      155  |   +0.02 1495 |   -0.99 2552 |  -12.45 2380 |  Hawaii
2154  Gwendlyn McGrew           =  -0.98      227  |   -0.28 1770 |   -0.69 2296 |   -8.90 2149 |  UIW
2155  Kadidia Toure             =  -0.98       80  |   +0.06 1454 |   -1.04 2587 |   -1.55 1597 |  Wisconsin
2156  Riley Milausnic           =  -0.98       99  |   -1.12 2539 |   +0.14 1414 |  -14.45 2479 |  UNC Asheville
2157  Olivia Owens              =  -0.98      177  |   +0.13 1389 |   -1.11 2632 |   -4.09 1795 |  San Diego
2158  Jizelle James             =  -0.98      122  |   -1.65 2867 |   +0.67  882 |  -11.46 2314 |  Norfolk St.
2159  Kendall Eddy              =  -0.98      245  |   -0.46 1971 |   -0.52 2129 |   -6.13 1959 |  Holy Cross
2160  Sravya Janapati           =  -0.98      154  |   -0.32 1812 |   -0.66 2269 |   -7.36 2046 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Maddie Fitzpatrick        =  -0.98      333  |   -0.55 2052 |   -0.43 2047 |   -5.71 1926 |  Maine
2162  Zoe Shanahan              =  -0.98       77  |   -0.42 1928 |   -0.56 2168 |   -8.40 2110 |  Pepperdine
2163  Madeline Gibbs            =  -0.98      119  |   +0.73  901 |   -1.72 2921 |   -5.05 1875 |  Eastern Wash.
2164  Ari Mercado               =  -0.98       96  |   -1.30 2661 |   +0.32 1232 |   -5.20 1885 |  William & Mary
2165  Lucia Navarro             =  -0.99      111  |   -0.93 2395 |   -0.06 1627 |  -15.68 2533 |  Tarleton St.
2166  Samari Bankhead           =  -0.99      183  |   +0.55 1041 |   -1.54 2856 |   -7.71 2062 |  Seton Hall
2167  Hailey Smith              =  -0.99      157  |   -0.76 2248 |   -0.23 1838 |   -6.37 1971 |  IU Indy
2168  Dani Guedet               =  -0.99      202  |   -0.11 1615 |   -0.88 2462 |   -9.13 2169 |  Valparaiso
2169  Molly Driscoll            =  -0.99      228  |   -0.32 1817 |   -0.67 2275 |   -6.93 2015 |  American
2170  Akilah Shelton            =  -1.00      182  |   -1.43 2757 |   +0.44 1119 |   -5.05 1877 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Bailey Tabeling           =  -1.00      186  |   -0.40 1907 |   -0.60 2198 |   -6.76 2006 |  Ohio
2172  Naomi Benson              =  -1.00       90  |   -0.86 2336 |   -0.14 1738 |   -1.60 1600 |  Cincinnati
2173  Amijah Price              =  -1.00      188  |   -0.19 1688 |   -0.81 2410 |   -3.50 1745 |  Louisiana
2174  Tylissa Henderson         =  -1.00      165  |   +0.13 1382 |   -1.14 2653 |  -11.45 2308 |  Grambling
2175  Mikaylah Manley           =  -1.00       99  |   -0.70 2192 |   -0.30 1918 |   -8.20 2093 |  Louisiana
2176  Jayci Allen               =  -1.00      242  |   +0.44 1119 |   -1.45 2819 |   -0.62 1522 |  Indiana St.
2177  Madisyn Moore-Nicholson   =  -1.01      146  |   -0.64 2135 |   -0.36 1985 |   -8.14 2090 |  American
2178  Victoria Rivera           =  -1.01      209  |   -1.11 2529 |   +0.10 1462 |  -11.26 2298 |  Pacific
2179  Achol Agok                =  -1.01      244  |   -1.43 2758 |   +0.43 1128 |   +0.57 1418 |  UMass Lowell
2180  Mylee Stiefel             =  -1.01      102  |   -1.43 2755 |   +0.42 1133 |   -9.24 2176 |  Western Ill.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Taler Thornton            =  -1.01      174  |   -0.27 1757 |   -0.74 2346 |  -12.78 2400 |  Jackson St.
2182  Juju Leroux               =  -1.02      219  |   -0.93 2398 |   -0.08 1656 |   -8.07 2086 |  Fla. Atlantic
2183  Arynn Finley              =  -1.02      173  |   -1.57 2828 |   +0.55 1004 |   -6.09 1955 |  Arizona
2184  Stephany Goncalves        =  -1.02      161  |   -0.93 2392 |   -0.09 1673 |  -12.89 2406 |  Tarleton St.
2185  Madison Hall              =  -1.02       90  |   +0.08 1430 |   -1.10 2631 |   -9.30 2181 |  Vermont
2186  Averie Harding            =  -1.03      145  |   -0.23 1723 |   -0.80 2402 |   -1.19 1567 |  New Hampshire
2187  Kinley Paterson           =  -1.03      106  |   -0.40 1913 |   -0.63 2225 |   -6.57 1986 |  USC Upstate
2188  Nal'La Bennett            =  -1.03      225  |   -1.80 2922 |   +0.77  790 |   -8.03 2083 |  Longwood
2189  Mya Jones                 =  -1.03      171  |   +0.27 1267 |   -1.30 2743 |   -0.71 1529 |  West Ga.
2190  Tuana Coskun              =  -1.04      223  |   -0.83 2315 |   -0.21 1811 |   -7.15 2034 |  East Carolina


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Mikayla Parks             =  -1.04      229  |   -0.16 1665 |   -0.87 2454 |   +4.71 1091 |  Kansas St.
2192  Mia Gestosani             =  -1.04      284  |   -1.67 2879 |   +0.63  915 |   +2.14 1290 |  NJIT
2193  Brooklyn Vaughn           =  -1.05      258  |   +0.17 1349 |   -1.22 2703 |   -9.48 2187 |  Loyola Chicago
2194  Kaylen Reed               =  -1.05      258  |   -0.10 1605 |   -0.95 2511 |   -3.92 1782 |  Western Ill.
2195  April Edwards             =  -1.05      206  |   -0.35 1844 |   -0.70 2300 |   -4.73 1854 |  Howard
2196  Olivia Kulyk              =  -1.05      134  |   -1.11 2532 |   +0.06 1499 |  -11.32 2301 |  Fordham
2197  Milly Sharp               =  -1.05      119  |   -0.13 1631 |   -0.92 2500 |   -2.01 1620 |  Boise St.
2198  Lilly Thomas              =  -1.05      211  |   +0.79  866 |   -1.84 2952 |  -10.37 2240 |  Quinnipiac
2199  Shaena Brew               =  -1.06      296  |   +0.27 1266 |   -1.33 2756 |  -12.50 2381 |  Akron
2200  Aina Perez Mesquida       =  -1.06      174  |   -0.89 2367 |   -0.16 1760 |   -3.63 1756 |  Rider


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Keira Hudson              =  -1.06      159  |   -1.30 2659 |   +0.24 1311 |   -6.04 1952 |  USC Upstate
2202  Mimi Moon                 =  -1.06       91  |   -0.56 2059 |   -0.50 2108 |  -10.50 2250 |  Cal St. Fullerton
2203  Jasmine Mckay             =  -1.07      228  |   -1.22 2600 |   +0.15 1405 |  -10.66 2262 |  New Haven
2204  Ruth Banjoko              =  -1.07      171  |   +0.10 1416 |   -1.17 2671 |  -20.42 2747 |  Ark.-Pine Bluff
2205  Addison Rhodes            =  -1.07      154  |   -0.55 2048 |   -0.52 2136 |   -2.96 1705 |  Fairfield
2206  Sara Barhoum              =  -1.07      206  |   -0.37 1875 |   -0.70 2303 |  -15.33 2524 |  Portland St.
2207  Camille Nesmith           =  -1.07      127  |   -0.93 2403 |   -0.14 1733 |   +2.21 1279 |  SMU
2208  Rissi Smith               =  -1.07       97  |   -0.11 1612 |   -0.96 2524 |  -19.52 2708 |  Stonehill
2209  Amelia Hobson             =  -1.07      192  |   +0.57 1027 |   -1.64 2902 |   -8.10 2088 |  FGCU
2210  Madison Ayers             =  -1.07      215  |   +0.09 1424 |   -1.16 2667 |  -16.78 2586 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Dekyra Mitchell           =  -1.08       98  |   -0.25 1740 |   -0.83 2421 |  -24.89 2892 |  Alcorn
2212  Skyler Walker             =  -1.08      131  |   -1.44 2763 |   +0.36 1189 |  -16.85 2590 |  Stonehill
2213  Maddison Krug             =  -1.08      116  |   -1.47 2779 |   +0.38 1164 |  -10.55 2255 |  Lafayette
2214  Teaira Kelley             =  -1.08      291  |   -0.19 1695 |   -0.89 2476 |  -10.62 2260 |  New Haven
2215  Tyja Beans                =  -1.09      115  |   -0.19 1690 |   -0.90 2479 |  -10.55 2256 |  Col. of Charleston
2216  Madison Williams          =  -1.09      147  |   -0.01 1520 |   -1.08 2614 |  -10.54 2254 |  UIW
2217  Nikola Zdenkova           =  -1.09       91  |   -0.45 1961 |   -0.64 2242 |  -19.80 2722 |  Saint Peter's
2218  Maraja Pass               =  -1.10      150  |   -0.56 2063 |   -0.53 2139 |  -15.80 2541 |  N.C. A&T
2219  Damara Allen              =  -1.10      181  |   -0.91 2388 |   -0.18 1781 |   -6.01 1948 |  UTSA
2220  Jacei Denley              =  -1.10      191  |   -0.96 2417 |   -0.14 1737 |  -15.30 2522 |  Lamar University


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Zia-Daye Anderson         =  -1.10      253  |   +0.49 1089 |   -1.59 2877 |   -1.57 1599 |  Boise St.
2222  Taylor Ross               =  -1.10      139  |   +0.20 1324 |   -1.30 2745 |   -7.40 2048 |  UTSA
2223  Kamryn Corporan           =  -1.10      205  |   -0.27 1758 |   -0.84 2423 |   -9.21 2174 |  Jacksonville St.
2224  Yves Cox                  =  -1.11      123  |   -0.49 2000 |   -0.62 2222 |  -15.94 2547 |  N.C. A&T
2225  Olivia Tredrea            =  -1.11      115  |   -0.40 1912 |   -0.71 2315 |  -10.43 2247 |  North Ala.
2226  Anna McCarn               =  -1.11      129  |   -1.24 2616 |   +0.13 1424 |  -16.33 2571 |  Lindenwood
2227  Elauni Bennett            =  -1.12      226  |   -0.13 1628 |   -0.99 2549 |  -11.50 2317 |  Kansas City
2228  Malvina Haziri            =  -1.12      104  |   -0.78 2263 |   -0.34 1963 |  -13.32 2425 |  Washington St.
2229  Angela Le Faou            =  -1.12      173  |   -0.45 1949 |   -0.67 2277 |  -11.99 2347 |  Loyola Chicago
2230  Deborah Ogayemi           =  -1.12      200  |   -1.32 2678 |   +0.20 1355 |   -7.77 2066 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Tia Bryant                =  -1.13      100  |   -0.41 1919 |   -0.72 2321 |  -22.73 2817 |  Gardner-Webb
2232  Trinity Vance             =  -1.13      271  |   +0.33 1213 |   -1.45 2820 |   -6.34 1969 |  Old Dominion
2233  Kailee Beaudion-Foliaki   =  -1.13      184  |   +0.29 1248 |   -1.43 2804 |   -2.77 1694 |  Northeastern
2234  Lara Langermann           =  -1.14      287  |   -0.99 2439 |   -0.14 1743 |   -2.72 1688 |  UAlbany
2235  KP Parr                   =  -1.14       99  |   -0.47 1977 |   -0.67 2271 |  -31.39 3022 |  Northwestern St.
2236  Molly Mescall             =  -1.14      127  |   -1.63 2858 |   +0.49 1060 |   -8.84 2145 |  Canisius
2237  Khloe Miller              =  -1.14      110  |   -0.85 2331 |   -0.29 1900 |   -4.51 1831 |  Temple
2238  Kam'Ren Rhodes            =  -1.14      104  |   +0.02 1491 |   -1.16 2665 |  -18.03 2647 |  Akron
2239  Juliana Aragon            =  -1.14      231  |   +1.15  633 |   -2.29 3046 |   -6.38 1972 |  Cal St. Fullerton
2240  Asianae Nicholson         =  -1.14      159  |   -0.54 2046 |   -0.60 2199 |  -22.92 2824 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Breaunna Ward             =  -1.14      131  |   -1.46 2778 |   +0.32 1227 |   -8.44 2114 |  FIU
2242  Marckalia Celestine       =  -1.15      111  |   -1.03 2465 |   -0.12 1714 |   -8.55 2123 |  North Ala.
2243  Meegan Fahy               =  -1.15      230  |   -0.41 1917 |   -0.75 2349 |   -3.66 1758 |  Purdue Fort Wayne
2244  Lucy Hood                 =  -1.16      123  |   -0.18 1679 |   -0.98 2535 |   -4.92 1868 |  ETSU
2245  Lucy Aherne               =  -1.16      133  |   -0.64 2130 |   -0.52 2127 |  -14.40 2476 |  Saint Mary's (CA)
2246  Amaya Williams            =  -1.16      113  |   -0.50 2007 |   -0.66 2268 |   -5.65 1921 |  UT Arlington
2247  Mya Zaccagnini            =  -1.16      119  |   +0.76  884 |   -1.93 2974 |  -14.85 2497 |  Iona
2248  Enjulina Gonzalez         =  -1.16      264  |   +0.80  862 |   -1.96 2979 |  -16.50 2577 |  Penn St.
2249  Va'Nyah Otey              =  -1.16      170  |   -0.46 1967 |   -0.71 2311 |  -12.70 2392 |  Central Conn. St.
2250  Zanai Barnett-Gay         =  -1.17      332  |   -0.31 1797 |   -0.86 2444 |   -5.97 1946 |  Navy


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Jade Brown                =  -1.17      163  |   -1.65 2868 |   +0.48 1071 |   -9.71 2199 |  Omaha
2252  Emilie Sorensen           =  -1.17      257  |   -0.85 2330 |   -0.32 1939 |   -4.74 1855 |  NIU
2253  Shaine Parker             =  -1.17      128  |   -1.38 2720 |   +0.21 1349 |  -24.70 2884 |  Southeastern La.
2254  Maddie Kiper              =  -1.17       78  |   -1.27 2640 |   +0.10 1463 |  -15.86 2542 |  Kent St.
2255  Naomi Wilson              =  -1.17       95  |   -2.01 2977 |   +0.84  738 |  -25.90 2923 |  Merrimack
2256  Alia Cordone              =  -1.18       91  |   -1.48 2783 |   +0.30 1252 |   -4.69 1849 |  New Hampshire
2257  Chloe Chard Peloquin      =  -1.18      142  |   -0.77 2252 |   -0.41 2031 |  -19.88 2731 |  UT Martin
2258  Cassidy Gladney           =  -1.18      159  |   -0.40 1909 |   -0.78 2382 |  -14.33 2472 |  Jackson St.
2259  Kendall Scott             =  -1.18      135  |   -0.54 2045 |   -0.64 2241 |  -15.71 2536 |  Delaware
2260  Bailey Breen              =  -1.18      113  |   -0.77 2258 |   -0.41 2022 |  -16.55 2578 |  Maine


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Kelyn Johnson             =  -1.18      114  |   -0.30 1791 |   -0.88 2465 |  -18.79 2680 |  Evansville
2262  Amiyah Ferguson           =  -1.18      137  |   -1.32 2675 |   +0.13 1422 |   -3.46 1742 |  Bethune-Cookman
2263  Autumn Simon              =  -1.19      117  |   -1.10 2519 |   -0.09 1668 |  -24.42 2875 |  Delaware St.
2264  Hailey Jackson            =  -1.19      188  |   -0.46 1966 |   -0.73 2338 |   -2.08 1629 |  UAB
2265  Faith McCallop            =  -1.19      130  |   -0.95 2407 |   -0.25 1851 |  -11.26 2297 |  Central Ark.
2266  Eirny Erinugha            =  -1.19       76  |   -0.83 2317 |   -0.36 1984 |  -12.75 2396 |  Columbia
2267  Sydne Tolbert             =  -1.20      274  |   -0.28 1766 |   -0.92 2499 |   +0.60 1415 |  West Ga.
2268  Allison Schwertner        =  -1.20      184  |   -0.32 1820 |   -0.87 2459 |   -9.99 2215 |  Boston U.
2269  Tess Wiczek               =  -1.20      185  |   +0.36 1182 |   -1.56 2869 |  -14.74 2496 |  Lipscomb
2270  Siena Guttadauro          =  -1.20      156  |   +0.65  971 |   -1.85 2957 |   -4.10 1796 |  Weber St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Mylee Guinn               =  -1.20      132  |   -1.49 2790 |   +0.29 1260 |   +6.19  971 |  Rice
2272  Malia Tharpe              =  -1.20      122  |   +0.53 1060 |   -1.73 2924 |   -4.89 1866 |  FIU
2273  Keshia Vitalicio          =  -1.20      113  |   -0.62 2107 |   -0.59 2195 |   -7.22 2039 |  Lehigh
2274  Raven Sims                =  -1.21      232  |   +0.95  744 |   -2.16 3021 |  -13.45 2432 |  UT Martin
2275  Savannah Robinson-Holmes  =  -1.21      162  |   -1.46 2772 |   +0.25 1302 |   -4.39 1821 |  UNC Greensboro
2276  Madison Bob               =  -1.21      197  |   -0.31 1796 |   -0.91 2491 |   -2.70 1687 |  George Mason
2277  Jameela James             =  -1.21      119  |   -0.73 2225 |   -0.48 2092 |   -4.77 1858 |  Saint Louis
2278  Dru Carlton               =  -1.22      212  |   +1.19  611 |   -2.40 3063 |  -24.72 2885 |  Morgan St.
2279  Kennedy Younkin           =  -1.22      143  |   -1.59 2842 |   +0.37 1183 |  -21.92 2791 |  Northern Ky.
2280  Taryn Bond                =  -1.23      149  |   -1.20 2590 |   -0.02 1596 |  -12.39 2374 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Kailani Lindsey           =  -1.23      154  |   -0.80 2286 |   -0.43 2046 |   +0.72 1403 |  Eastern Ky.
2282  Destiny Robinson          =  -1.23      145  |   -0.45 1948 |   -0.78 2384 |   -6.85 2010 |  Toledo
2283  Maya Robinson             =  -1.23       85  |   -1.03 2469 |   -0.20 1808 |  -10.84 2273 |  Winthrop
2284  Anna Campanelli           =  -1.24      127  |   -1.34 2695 |   +0.11 1453 |  -12.09 2351 |  Kent St.
2285  Shiloh Kalenga            =  -1.24      197  |   -0.06 1566 |   -1.18 2679 |  -13.59 2441 |  Kansas City
2286  Ysabella Von Seipler      =  -1.24      106  |   -0.44 1946 |   -0.80 2393 |  -27.45 2959 |  Cal Poly
2287  Anica Skrivan             =  -1.24       91  |   -0.66 2151 |   -0.58 2190 |  -29.15 2989 |  Charleston So.
2288  Kitali Youmans            =  -1.24      130  |   -1.16 2568 |   -0.08 1654 |  -16.92 2592 |  Chicago St.
2289  Cire Worley               =  -1.24      210  |   -1.24 2617 |   +0.00 1573 |  -14.34 2473 |  Norfolk St.
2290  ALEX.CROUSE               =  -1.24      176  |   -0.27 1763 |   -0.97 2529 |  -10.42 2246 |  SFA


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Alyssa Bartlett           =  -1.24      149  |   -1.29 2656 |   +0.05 1510 |   -4.21 1808 |  South Dakota
2292  Erin Edmonds              =  -1.25      214  |   -0.98 2427 |   -0.27 1872 |   +1.02 1376 |  New Hampshire
2293  Kiera Neal                =  -1.25      103  |   -1.51 2801 |   +0.26 1283 |   -7.81 2071 |  Bethune-Cookman
2294  Ellie Taylor              =  -1.25      126  |   -0.24 1732 |   -1.01 2565 |  -16.56 2579 |  Utah Tech
2295  Kaylin Jackson            =  -1.25      143  |   -1.84 2931 |   +0.58  969 |   -0.10 1472 |  SMU
2296  Nyaluak Dak               =  -1.26      111  |   -0.71 2199 |   -0.55 2159 |  -13.75 2444 |  Omaha
2297  Arionna Patterson         =  -1.26      119  |   -0.72 2210 |   -0.54 2149 |   -7.94 2080 |  Louisiana
2298  Jasmine Davis             =  -1.26      238  |   -0.60 2092 |   -0.66 2266 |  -19.74 2718 |  Ark.-Pine Bluff
2299  Denika Lightbourne        =  -1.27      203  |   -0.55 2049 |   -0.72 2325 |   -9.52 2191 |  FGCU
2300  Bojana Radnjic            =  -1.27      220  |   -1.72 2897 |   +0.45 1105 |   -1.11 1559 |  Idaho St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Payton Dunbar             =  -1.27      180  |   +0.09 1423 |   -1.36 2772 |   -6.53 1981 |  Providence
2302  Aikaterini Sotiria Yfanto =  -1.27       97  |   -0.79 2276 |   -0.48 2093 |  -26.59 2937 |  Georgia St.
2303  Cristina Osazuwa          =  -1.28      143  |   -0.87 2347 |   -0.41 2019 |   +0.87 1391 |  Kansas St.
2304  Jade Clack                =  -1.28      194  |   -0.90 2377 |   -0.38 2000 |   +8.80  806 |  Tulsa
2305  Tiauna King               =  -1.28      176  |   -1.10 2516 |   -0.19 1784 |  -10.81 2270 |  Troy
2306  Evelyn Martyn             =  -1.28       82  |   -0.15 1657 |   -1.13 2648 |  -12.27 2365 |  Pepperdine
2307  Lena Walz                 =  -1.29      239  |   -1.46 2774 |   +0.17 1378 |   -7.08 2031 |  Mercyhurst
2308  Sofia Wilson              =  -1.29      217  |   -0.84 2321 |   -0.45 2065 |   -8.15 2091 |  Mercyhurst
2309  Maya Anderson             =  -1.29      214  |   -1.14 2561 |   -0.15 1745 |   -8.74 2134 |  Detroit Mercy
2310  Leyla Minor               =  -1.29      195  |   -1.22 2599 |   -0.07 1642 |   -4.15 1802 |  UNC Greensboro


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Laila Tull                =  -1.29      176  |   -1.12 2541 |   -0.17 1769 |  -17.38 2610 |  Gardner-Webb
2312  Violet McNece             =  -1.29      248  |   -1.75 2909 |   +0.46 1096 |  -12.43 2377 |  Lindenwood
2313  Fantasia James            =  -1.30      163  |   -1.39 2725 |   +0.09 1471 |  -10.30 2233 |  FIU
2314  Alejandra Rioja           =  -1.30      145  |   +0.28 1255 |   -1.58 2875 |  -22.86 2822 |  Niagara
2315  Carley Hamilton           =  -1.30      128  |   -0.02 1530 |   -1.29 2737 |  -20.98 2768 |  McNeese
2316  Eve Blagrove              =  -1.30      188  |   -0.36 1859 |   -0.94 2509 |  -14.71 2493 |  San Jose St.
2317  Jayda Queeley             =  -1.30       85  |   -0.61 2098 |   -0.70 2301 |   -3.51 1746 |  San Francisco
2318  Maya Layton               =  -1.30      162  |   -1.35 2696 |   +0.04 1524 |  -24.77 2890 |  Northern Ky.
2319  Emma Heaney               =  -1.31      128  |   -1.38 2723 |   +0.08 1486 |  -10.18 2227 |  Lafayette
2320  Samiya Jones              =  -1.31      133  |   -0.29 1773 |   -1.02 2573 |  -12.10 2354 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Carys Roy                 =  -1.31      178  |   -0.32 1811 |   -0.99 2551 |  -17.17 2600 |  Saint Peter's
2322  Payton Dulin              =  -1.31      173  |   -0.11 1608 |   -1.20 2694 |  -12.41 2376 |  Quinnipiac
2323  Giselle Eke               =  -1.31      102  |   +0.40 1151 |   -1.71 2920 |  -18.81 2682 |  West Florida
2324  Leah Middleton            =  -1.31      307  |   +0.28 1256 |   -1.59 2881 |   -5.41 1900 |  NIU
2325  Preslee Hartsock          =  -1.31      216  |   -0.36 1862 |   -0.95 2515 |  -18.31 2658 |  Oral Roberts
2326  Lexi Carnegie             =  -1.31      143  |   -0.70 2187 |   -0.61 2212 |   -2.56 1670 |  Monmouth
2327  Jenna Hopp                =  -1.31      125  |   -0.91 2384 |   -0.40 2016 |   -3.95 1783 |  South Dakota
2328  Katie Fox                 =  -1.32      112  |   -1.10 2513 |   -0.22 1827 |  -12.28 2366 |  SFA
2329  Tabi Clark                =  -1.32      115  |   -1.59 2840 |   +0.27 1280 |   -8.47 2118 |  Utah Valley
2330  Taylor Spencer            =  -1.32       90  |   -0.03 1538 |   -1.29 2739 |  -13.24 2421 |  Sam Houston


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Kristina Rakotobe         =  -1.32      180  |   -1.10 2515 |   -0.23 1834 |   -4.66 1847 |  UNC Greensboro
2332  Laia Izquierdo Altimira   =  -1.32      177  |   -1.49 2793 |   +0.17 1381 |   -7.88 2076 |  Manhattan
2333  Katarina Knezevic         =  -1.33       93  |   -0.77 2255 |   -0.56 2166 |   +0.57 1417 |  VCU
2334  MD Ntambue                =  -1.33      305  |   -1.20 2586 |   -0.13 1729 |  -10.51 2252 |  Loyola Chicago
2335  Precious Omoshola         =  -1.33      115  |   -0.69 2175 |   -0.64 2243 |  -10.77 2268 |  Fordham
2336  Rachael Chilicki          =  -1.34      141  |   -0.50 2005 |   -0.84 2425 |  -22.73 2816 |  Mount St. Mary's
2337  Matilde Motta             =  -1.34      167  |   -1.55 2822 |   +0.21 1346 |  -17.15 2598 |  McNeese
2338  Olivia Austin             =  -1.34      166  |   -1.96 2968 |   +0.62  935 |   -2.94 1704 |  Dartmouth
2339  Ne'vaeh Buntley           =  -1.34      169  |   +0.07 1437 |   -1.41 2796 |  -14.04 2453 |  Jackson St.
2340  Sanyiah Littlejohn        =  -1.34      128  |   +0.14 1378 |   -1.48 2830 |  -12.54 2383 |  Delaware


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Ongolea Afu               =  -1.34      151  |   -0.01 1522 |   -1.33 2758 |   -1.25 1574 |  West Ga.
2342  Rania Curry               =  -1.34      123  |   -0.27 1759 |   -1.08 2610 |  -18.45 2665 |  N.C. A&T
2343  Tyra Robinson             =  -1.34      128  |   -1.01 2455 |   -0.33 1955 |   -9.43 2185 |  SIUE
2344  Naiya Carney              =  -1.35      151  |   -1.48 2787 |   +0.14 1417 |  -17.09 2596 |  A&M-Corpus Christi
2345  Terren Coffil             =  -1.35      258  |   +0.03 1479 |   -1.38 2780 |   -8.51 2119 |  South Alabama
2346  Laryn Scott               =  -1.35      220  |   -0.84 2319 |   -0.51 2122 |   -4.13 1800 |  Nicholls
2347  Dariasia Pitts            =  -1.35      165  |   -2.10 2998 |   +0.75  817 |  -14.22 2464 |  UNC Asheville
2348  Kristian Hieskill         =  -1.35      116  |   -0.24 1735 |   -1.11 2637 |  -17.79 2635 |  Tarleton St.
2349  Milee Smith               =  -1.36      132  |   -1.09 2509 |   -0.27 1867 |   -4.04 1792 |  Dayton
2350  Jordanna Schrecker        =  -1.36      217  |   -1.95 2967 |   +0.59  957 |  -11.75 2331 |  Sacred Heart


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Adriana Blazquez          =  -1.36      212  |   -0.96 2413 |   -0.40 2014 |   -7.98 2082 |  SIUE
2352  Allyson Ferguson          =  -1.36      115  |   -1.85 2937 |   +0.49 1062 |   -8.24 2096 |  Arkansas St.
2353  Kaila Francis             =  -1.36      124  |   -1.44 2760 |   +0.08 1480 |  -11.33 2302 |  Colgate
2354  Laura Frances Willis      =  -1.36      161  |   -1.27 2644 |   -0.09 1662 |  -15.22 2517 |  A&M-Corpus Christi
2355  Tiarna Chambers-Desmond   =  -1.37      130  |   -0.87 2348 |   -0.50 2105 |   -6.84 2009 |  UNC Greensboro
2356  Chania Price              =  -1.37      214  |   -0.35 1847 |   -1.02 2571 |   +0.02 1468 |  North Texas
2357  LAKIARA ALEXANDER         =  -1.37      234  |   -0.67 2157 |   -0.70 2304 |  -13.90 2447 |  Tennessee St.
2358  Addison Klosterbuer       =  -1.38      141  |   -0.69 2172 |   -0.69 2294 |  -11.83 2336 |  North Dakota
2359  Nevaeh Wingate            =  -1.38      142  |   -2.16 3019 |   +0.79  772 |  -10.89 2277 |  NIU
2360  Olivia Poulivaati         =  -1.38      226  |   -0.15 1651 |   -1.23 2707 |  -13.12 2416 |  Nevada


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Makennah Alexis           =  -1.38       77  |   -0.83 2318 |   -0.55 2155 |  -24.99 2897 |  Georgia St.
2362  Pearson McVay             =  -1.38       97  |   -1.31 2674 |   -0.07 1637 |  -19.80 2723 |  Little Rock
2363  Riley Smith               =  -1.38       95  |   -1.66 2872 |   +0.28 1263 |  -27.23 2952 |  Central Mich.
2364  Finley Kennedy            =  -1.38      242  |   -0.35 1840 |   -1.03 2585 |  -14.39 2475 |  West Florida
2365  Riley Stack               =  -1.38      262  |   +0.91  765 |   -2.30 3048 |   -8.41 2113 |  Old Dominion
2366  Mya Alston                =  -1.39      128  |   -0.52 2029 |   -0.87 2450 |  -13.16 2418 |  Quinnipiac
2367  Erika Mace                =  -1.39      298  |   -0.54 2043 |   -0.85 2436 |  -11.72 2330 |  San Jose St.
2368  My'Asia Young             =  -1.39      165  |   -0.67 2156 |   -0.72 2333 |   +2.48 1259 |  Western Caro.
2369  Zoie Lofton               =  -1.40       78  |   -1.34 2687 |   -0.06 1629 |  -27.64 2966 |  Stetson
2370  Rachel Kaus               =  -1.40      217  |   -0.43 1929 |   -0.97 2531 |   -9.32 2182 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Lexi Castator             =  -1.40      140  |   -0.56 2060 |   -0.84 2428 |   -8.40 2111 |  USC Upstate
2372  Leila Nunez               =  -1.41      304  |   -1.00 2448 |   -0.41 2020 |  -13.01 2414 |  LIU
2373  Liana Salamone            =  -1.41      258  |   -0.93 2393 |   -0.48 2089 |  -10.42 2244 |  Central Conn. St.
2374  Sarah Baker               =  -1.41      160  |   -0.90 2374 |   -0.51 2113 |   -4.54 1835 |  Youngstown St.
2375  Breayah Jefferson         =  -1.41      118  |   -0.38 1881 |   -1.04 2586 |  -24.04 2859 |  Morehead St.
2376  Joya Crawford             =  -1.41      214  |   +0.14 1381 |   -1.55 2858 |   -2.06 1627 |  Cincinnati
2377  Ava Miller                =  -1.41       98  |   -1.95 2966 |   +0.53 1020 |   -6.14 1960 |  South Dakota
2378  Unique Horton             =  -1.42      168  |   -0.87 2345 |   -0.55 2154 |   -8.85 2146 |  Ga. Southern
2379  Mya Hamilton              =  -1.42      147  |   -0.99 2437 |   -0.43 2045 |   -6.92 2014 |  Winthrop
2380  Kayla Lorenz              =  -1.42      197  |   -0.66 2148 |   -0.76 2358 |  -12.89 2405 |  San Jose St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Kayla Lee                 =  -1.42       89  |   -1.05 2481 |   -0.37 1993 |  -13.36 2428 |  Bethune-Cookman
2382  Maliyah Lofton            =  -1.42      170  |   -1.61 2852 |   +0.19 1368 |   -0.89 1541 |  Mercer
2383  Gloria Tony               =  -1.43      197  |   -1.29 2654 |   -0.14 1732 |   -5.36 1894 |  UNC Greensboro
2384  Taylor Johnson            =  -1.43      121  |   -0.80 2290 |   -0.63 2232 |  -23.60 2840 |  Central Mich.
2385  Kelian Cedano             =  -1.43      204  |   -0.45 1958 |   -0.98 2541 |   -7.87 2075 |  Hofstra
2386  London Harris             =  -1.44      130  |   -0.77 2254 |   -0.67 2273 |  -12.36 2372 |  North Dakota
2387  Dianna Blake              =  -1.44      138  |   -1.24 2618 |   -0.19 1796 |  -27.74 2967 |  N.C. Central
2388  Maddie Moody              =  -1.44      167  |   +0.17 1359 |   -1.61 2888 |   -8.85 2147 |  Marshall
2389  Eva Love                  =  -1.44      136  |   -1.12 2545 |   -0.31 1932 |   -4.69 1850 |  Air Force
2390  Diana Szakolczi           =  -1.44      197  |   -0.81 2298 |   -0.62 2224 |  -23.73 2844 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Riley Stoker              =  -1.44       82  |   -0.06 1564 |   -1.39 2783 |   -7.87 2074 |  App State
2392  Ugne Sirtautaite          =  -1.44      197  |   -1.34 2691 |   -0.11 1691 |   -8.66 2127 |  Fordham
2393  Elana Weisman             =  -1.45      266  |   -0.65 2141 |   -0.79 2391 |   -4.08 1793 |  Bucknell
2394  Hillary Offing            =  -1.45      141  |   -0.36 1864 |   -1.08 2618 |  -12.14 2358 |  Valparaiso
2395  Janae Tyler               =  -1.45       79  |   -1.25 2629 |   -0.20 1801 |  -15.79 2540 |  Kent St.
2396  Evelyn Freeman            =  -1.45      176  |   -0.34 1835 |   -1.11 2636 |  -10.77 2267 |  Tennessee Tech
2397  Emily Monson              =  -1.46      193  |   -0.58 2073 |   -0.88 2463 |  -10.57 2257 |  Jacksonville St.
2398  McKenna Hoyt              =  -1.46       86  |   -0.47 1989 |   -0.98 2543 |  -16.20 2564 |  Longwood
2399  Alli Harness              =  -1.46      104  |   -1.16 2567 |   -0.30 1915 |  -11.17 2290 |  Western Mich.
2400  Diamond Hunter            =  -1.46      101  |   -1.35 2702 |   -0.11 1698 |  -35.78 3071 |  Southern U.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Jolie Bonderer            =  -1.47      173  |   -2.27 3039 |   +0.81  760 |  -20.87 2763 |  Southeast Mo. St.
2402  Sidney Skrobot            =  -1.47       96  |   -1.97 2969 |   +0.50 1051 |  -12.71 2393 |  Western Ill.
2403  Emma Kirby                =  -1.47      226  |   -1.12 2535 |   -0.35 1976 |  -10.95 2279 |  Sacred Heart
2404  Kensley Feltner           =  -1.47      308  |   -0.16 1661 |   -1.31 2748 |  -14.23 2467 |  Morehead St.
2405  Katie Duncan              =  -1.48      184  |   -0.64 2127 |   -0.84 2426 |  -11.13 2287 |  New Mexico
2406  Yolanda Floyd             =  -1.48      204  |   -0.52 2032 |   -0.96 2520 |  -16.57 2580 |  Presbyterian
2407  Skylar Durley             =  -1.48      169  |   -0.57 2068 |   -0.91 2493 |  -17.61 2626 |  Penn St.
2408  Voldie Basana             =  -1.48      122  |   -1.59 2844 |   +0.10 1460 |  -10.73 2266 |  Providence
2409  Jazlyn Powell             =  -1.49       88  |   -0.60 2097 |   -0.88 2467 |  -21.44 2782 |  Lindenwood
2410  Kendall Lacoste           =  -1.49      116  |   -0.93 2399 |   -0.55 2160 |  -17.89 2637 |  West Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Malohni Warren            =  -1.49      131  |   -0.63 2115 |   -0.86 2446 |  -19.02 2690 |  CSU Bakersfield
2412  Elise Jaeger              =  -1.49      214  |   -0.48 1997 |   -1.01 2563 |  -15.92 2546 |  UNI
2413  Hildur Gunnsteinsdóttir   =  -1.50      185  |   -0.72 2215 |   -0.77 2379 |  -10.65 2261 |  Boston U.
2414  Paris Bass                =  -1.50      111  |   -1.70 2887 |   +0.19 1366 |  -20.01 2734 |  Chicago St.
2415  Meioshe Mason             =  -1.51      160  |   -0.17 1670 |   -1.34 2763 |  -19.86 2729 |  Eastern Ill.
2416  Valerie Norwood           =  -1.51      114  |   -1.24 2619 |   -0.27 1871 |  -13.43 2430 |  New Mexico
2417  Shaila Forman             =  -1.51      220  |   -0.56 2054 |   -0.96 2519 |  -16.10 2558 |  Lamar University
2418  Anyra Wilson              =  -1.52      285  |   -1.09 2508 |   -0.43 2049 |   -4.83 1862 |  Nicholls
2419  Alexica Murphy            =  -1.52      177  |   -0.31 1802 |   -1.21 2697 |  -10.45 2248 |  South Carolina St.
2420  Arly Zapata               =  -1.52      114  |   -0.90 2372 |   -0.62 2220 |  -24.38 2872 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Shanaii Gamble            =  -1.52      179  |   -1.18 2577 |   -0.34 1962 |  -23.53 2836 |  Coppin St.
2422  Takaya Walters-Norman     =  -1.52       80  |   -0.83 2312 |   -0.69 2297 |  -23.76 2849 |  Alabama St.
2423  Braelynn Barnett          =  -1.52       93  |   -0.84 2322 |   -0.68 2283 |   -9.77 2202 |  San Diego
2424  Kylah Silver              =  -1.52      178  |   -1.19 2583 |   -0.33 1954 |   -5.48 1908 |  Providence
2425  Bria Watkins              =  -1.52      215  |   -1.08 2501 |   -0.44 2061 |   -4.84 1863 |  Drexel
2426  Laniah Davis              =  -1.52      133  |   -1.24 2613 |   -0.28 1899 |  -11.44 2307 |  NIU
2427  Tasha Chudy               =  -1.52      163  |   +0.23 1293 |   -1.76 2937 |  -14.07 2455 |  Lafayette
2428  Graecyn Parahi            =  -1.53      205  |   -1.18 2574 |   -0.35 1975 |  -14.93 2504 |  UC Riverside
2429  Anna Lassan               =  -1.53      110  |   -1.22 2601 |   -0.30 1920 |  -14.17 2462 |  Detroit Mercy
2430  Carla Baguda              =  -1.53      104  |   -1.25 2631 |   -0.27 1877 |  -21.40 2780 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Ryan Oldaker              =  -1.53      190  |   -1.21 2598 |   -0.31 1933 |   -9.16 2171 |  Marist
2432  Carlotta Cocuzza          =  -1.53      163  |   -0.63 2119 |   -0.90 2487 |   -9.78 2204 |  CSUN
2433  Makayla Minshall          =  -1.53      162  |   -0.56 2055 |   -0.97 2532 |  -18.23 2655 |  Queens (NC)
2434  Summer Faleafa            =  -1.53      226  |   -1.54 2814 |   +0.01 1558 |  -10.09 2221 |  ULM
2435  Kaylyn Lelie              =  -1.53       78  |   -1.15 2564 |   -0.38 2007 |  -31.58 3030 |  Bellarmine
2436  Brenae Jones-Grant        =  -1.53      175  |   -1.53 2811 |   -0.00 1576 |  -14.47 2480 |  Queens (NC)
2437  Clarke Jackson            =  -1.54      215  |   -1.11 2530 |   -0.42 2044 |  -10.17 2226 |  Cornell
2438  Kayla Stidham             =  -1.54      119  |   -0.87 2350 |   -0.67 2272 |   -5.64 1920 |  Bowling Green
2439  Morane Dossou             =  -1.54      175  |   -0.20 1700 |   -1.34 2764 |   -6.60 1987 |  UT Arlington
2440  Monica Williams           =  -1.54      160  |   -2.41 3057 |   +0.87  710 |   -8.98 2155 |  Ohio


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Kiara Williams            =  -1.55      175  |   -1.13 2552 |   -0.41 2029 |  -11.45 2309 |  La Salle
2442  Savannah Stoker           =  -1.55      222  |   +0.67  948 |   -2.22 3032 |  -14.93 2505 |  Utah Tech
2443  Lisa Thompson             =  -1.55      210  |   -0.43 1931 |   -1.12 2644 |  -17.24 2603 |  Utah St.
2444  Kylie Morris              =  -1.56      155  |   -0.80 2288 |   -0.76 2356 |  -14.99 2508 |  LIU
2445  Ella Averill              =  -1.56      131  |   -1.34 2690 |   -0.22 1825 |  -11.42 2304 |  Fordham
2446  Meg Lucas                 =  -1.56      328  |   -0.66 2147 |   -0.90 2485 |   -8.77 2138 |  Buffalo
2447  Lea Vukic                 =  -1.56      181  |   -2.02 2981 |   +0.46 1091 |   -4.82 1859 |  Yale
2448  Kamryn Wilson             =  -1.56      215  |   -0.86 2337 |   -0.70 2310 |  -15.63 2532 |  Lamar University
2449  Ashari Cassell            =  -1.57      148  |   -0.48 1995 |   -1.08 2620 |  -11.04 2283 |  Cal St. Fullerton
2450  Norah Moo                 =  -1.57      228  |   -0.76 2247 |   -0.81 2407 |   -8.93 2153 |  UNLV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Jessica Borders           =  -1.57       94  |   -0.80 2289 |   -0.77 2368 |  -21.39 2779 |  UTRGV
2452  Amelia Raidaveta          =  -1.57       79  |   -0.70 2189 |   -0.87 2451 |  -18.07 2648 |  Nevada
2453  Maci Rhoades              =  -1.57      172  |   -0.80 2284 |   -0.77 2380 |  -15.35 2525 |  Valparaiso
2454  Amerie Flowers            =  -1.57      159  |   -0.58 2081 |   -0.99 2548 |   -6.04 1950 |  Indiana St.
2455  Kendall Sneed             =  -1.57      180  |   -0.81 2294 |   -0.76 2367 |  -11.80 2332 |  East Carolina
2456  Lana Korićanac            =  -1.58      102  |   -0.87 2349 |   -0.70 2309 |  -19.75 2720 |  Eastern Ill.
2457  Jaida Redwine             =  -1.58      216  |   -1.53 2809 |   -0.04 1613 |   -9.10 2164 |  South Alabama
2458  Mariah Knight             =  -1.58      129  |   -0.95 2408 |   -0.64 2238 |  -26.62 2940 |  Georgia St.
2459  Grecia Ferrer Leal        =  -1.59      266  |   -2.30 3042 |   +0.71  850 |   -5.59 1917 |  FIU
2460  Jovana Spasovski          =  -1.59      118  |   -1.55 2821 |   -0.04 1607 |  -19.60 2711 |  Tarleton St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Presly Samz               =  -1.59      138  |   -1.30 2657 |   -0.29 1907 |  -18.85 2684 |  Lipscomb
2462  Carley Voce               =  -1.59       95  |   -1.39 2730 |   -0.20 1803 |  -17.84 2636 |  Lafayette
2463  Sidni Middleton           =  -1.59      194  |   -0.88 2355 |   -0.71 2316 |  -16.02 2550 |  UT Martin
2464  Mya Cotto                 =  -1.59      252  |   -1.59 2847 |   -0.00 1574 |  -13.47 2434 |  Little Rock
2465  Ana Zesati                =  -1.59      178  |   -0.61 2101 |   -0.98 2545 |  -10.19 2229 |  Manhattan
2466  Kendall Mosley            =  -1.59       79  |   -0.85 2335 |   -0.74 2343 |   -9.96 2214 |  North Texas
2467  Ari Mason                 =  -1.60       97  |   -1.10 2526 |   -0.49 2102 |  -23.79 2850 |  LSU New Orleans
2468  Shaneka Campbell          =  -1.61       85  |   -0.12 1619 |   -1.49 2832 |   -7.03 2025 |  Richmond
2469  Gia Powell                =  -1.61      264  |   -1.12 2537 |   -0.49 2100 |   -6.64 1990 |  Brown
2470  Dresha Moore              =  -1.61      199  |   -0.53 2039 |   -1.08 2615 |  -17.22 2601 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Kailey Starks             =  -1.61      200  |   -0.47 1979 |   -1.14 2656 |   -7.73 2063 |  Western Mich.
2472  NyAsia McKelvey           =  -1.62      182  |   -2.05 2986 |   +0.44 1121 |  -12.76 2398 |  Central Conn. St.
2473  Emmanuelle Kaldjob        =  -1.62      125  |   -0.90 2371 |   -0.72 2323 |  -21.67 2785 |  Chicago St.
2474  Laynee Torres-Kahapea     =  -1.62      298  |   -0.88 2356 |   -0.74 2342 |  -15.79 2539 |  Portland St.
2475  Maleyni Tolliver          =  -1.63      162  |   -0.61 2102 |   -1.02 2570 |  -17.58 2623 |  San Jose St.
2476  MG Talle                  =  -1.63      243  |   -1.55 2824 |   -0.08 1647 |   -4.49 1828 |  Dayton
2477  Alexa Hocevar             =  -1.63      243  |   -0.32 1813 |   -1.31 2749 |   -2.79 1695 |  Cleveland St.
2478  Ryiah Wilson              =  -1.63      120  |   -1.50 2796 |   -0.13 1726 |  -11.06 2284 |  Winthrop
2479  Mydrea Moore              =  -1.64      182  |   -1.06 2493 |   -0.57 2180 |  -17.97 2644 |  CSU Bakersfield
2480  Anise Geiger              =  -1.64      133  |   +0.53 1051 |   -2.17 3023 |  -30.47 3013 |  Delaware St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Anna Hamilton             =  -1.64      198  |   -0.62 2114 |   -1.01 2568 |  -21.44 2781 |  Northern Ky.
2482  Olivia Grgicevich Lassey  =  -1.64      257  |   -1.11 2527 |   -0.54 2146 |   -8.72 2131 |  Manhattan
2483  Caroline Thiel            =  -1.65       83  |   -0.72 2212 |   -0.93 2503 |  -15.04 2512 |  Charlotte
2484  Kaylani Polk              =  -1.65      195  |   -0.70 2181 |   -0.95 2517 |  -16.01 2549 |  UC Riverside
2485  Mani Piljevic             =  -1.65      200  |   -1.04 2475 |   -0.61 2207 |   -9.58 2194 |  Fla. Atlantic
2486  Skylar White              =  -1.65       81  |   -1.20 2588 |   -0.46 2070 |  -31.77 3034 |  Alabama A&M
2487  Jesstynie Scott           =  -1.66      215  |   -1.18 2581 |   -0.47 2084 |   -9.14 2170 |  Longwood
2488  Lexi Primus               =  -1.66      224  |   -0.38 1882 |   -1.28 2734 |  -16.06 2556 |  Lipscomb
2489  Sydnie Rodriguez          =  -1.66      230  |   -0.78 2266 |   -0.88 2464 |  -13.04 2415 |  San Jose St.
2490  MADDIE.PENNEY             =  -1.67      194  |   -0.43 1930 |   -1.24 2717 |  -17.95 2643 |  UT Martin


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Alanah Pooler             =  -1.67      161  |   -0.99 2440 |   -0.68 2282 |  -17.66 2627 |  Alabama St.
2492  Kamrah Banks              =  -1.67      114  |   -1.75 2907 |   +0.08 1479 |  -22.82 2819 |  Penn St.
2493  Faith Acker               =  -1.67      116  |   -0.36 1866 |   -1.31 2746 |  -15.24 2519 |  SFA
2494  Lily Espelet              =  -1.67      210  |   -0.47 1984 |   -1.20 2689 |  -16.94 2594 |  UT Martin
2495  Zoe Guice                 =  -1.68      240  |   -0.48 1991 |   -1.20 2692 |  -18.46 2666 |  Eastern Mich.
2496  Anistan Leu               =  -1.68      147  |   -0.96 2419 |   -0.72 2328 |  -12.75 2397 |  Omaha
2497  Chelsea Dike              =  -1.68       83  |   -0.99 2434 |   -0.70 2299 |  -18.39 2662 |  East Carolina
2498  N'Kiyah Burge             =  -1.68      107  |   -0.97 2424 |   -0.71 2318 |  -18.07 2649 |  UIW
2499  Lexi Salazar              =  -1.68      192  |   -0.22 1716 |   -1.46 2823 |   -8.18 2092 |  American
2500  Kourtney Grossman         =  -1.69      151  |   -0.89 2364 |   -0.79 2392 |   -6.27 1966 |  Eastern Wash.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Niveya Henley             =  -1.69      145  |   +0.07 1439 |   -1.76 2936 |  -17.71 2629 |  Saint Mary's (CA)
2502  Chazlyn Dettor            =  -1.69      139  |   -1.10 2523 |   -0.59 2192 |  -15.02 2511 |  UTRGV
2503  Amarah Streiff            =  -1.69      166  |   -1.00 2445 |   -0.69 2298 |   -8.67 2128 |  Colgate
2504  Cristina Jones            =  -1.69      322  |   -0.27 1760 |   -1.42 2803 |   -3.51 1747 |  Seattle U
2505  Kamryn Grant              =  -1.69      171  |   -0.90 2368 |   -0.80 2397 |  -18.25 2656 |  Florida A&M
2506  Venla Ulander             =  -1.69      167  |   -1.40 2733 |   -0.30 1913 |  -14.87 2498 |  North Ala.
2507  Evelini Smith             =  -1.70      145  |   +0.36 1185 |   -2.06 3003 |   -6.35 1970 |  Oregon St.
2508  Kenaya Klintman           =  -1.70      255  |   -0.74 2230 |   -0.96 2523 |  -17.76 2631 |  Georgia St.
2509  Jolie Mantz               =  -1.71      155  |   -1.73 2901 |   +0.02 1545 |  -10.33 2236 |  South Alabama
2510  Suzane Wembandjonga       =  -1.71       79  |   -1.41 2748 |   -0.30 1919 |  -20.42 2748 |  Canisius


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Ciniya Moore              =  -1.71      187  |   -0.46 1964 |   -1.26 2726 |   -6.67 1993 |  Yale
2512  Kyra Taylor               =  -1.72       88  |   -1.72 2895 |   +0.00 1570 |  -13.54 2439 |  Winthrop
2513  Karson Martin             =  -1.72      349  |   -0.34 1838 |   -1.38 2779 |   -7.48 2050 |  Tennessee Tech
2514  Savannah Rowland          =  -1.72      114  |   -1.52 2802 |   -0.21 1810 |  -29.52 2994 |  Bellarmine
2515  Aaliyah Grant             =  -1.73      219  |   -1.69 2885 |   -0.04 1605 |  -22.67 2812 |  N.C. Central
2516  Paulina Reichenauer       =  -1.73       95  |   -1.09 2507 |   -0.64 2245 |  -19.24 2698 |  Queens (NC)
2517  Aaliyah Gayles            =  -1.73      264  |   -0.22 1720 |   -1.50 2839 |  -19.05 2692 |  Utah St.
2518  Jamison Cardwell          =  -1.73       77  |   -1.39 2728 |   -0.34 1961 |  -12.69 2391 |  North Florida
2519  Kimora Berry              =  -1.73      121  |   -0.68 2168 |   -1.05 2596 |  -20.91 2765 |  Niagara
2520  Kayla Solomon             =  -1.73      236  |   -1.08 2503 |   -0.65 2259 |   -1.91 1618 |  UMass Lowell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Ava Lamonica              =  -1.74      343  |   -0.98 2428 |   -0.76 2362 |   -9.10 2166 |  Buffalo
2522  Audrey Chen               =  -1.74      178  |   -0.85 2328 |   -0.89 2473 |  -11.85 2338 |  Cornell
2523  Dylan Swindle             =  -1.74      239  |   +0.23 1302 |   -1.97 2983 |   -8.05 2085 |  Cal St. Fullerton
2524  Evangelia Paulk           =  -1.74      102  |   -0.34 1832 |   -1.40 2790 |   -1.19 1566 |  Iowa St.
2525  Kyla Hayes                =  -1.75      160  |   +0.34 1196 |   -2.09 3008 |   -5.76 1930 |  St. Bonaventure
2526  Jordan Meulemans          =  -1.75      300  |   -0.12 1618 |   -1.63 2897 |   -5.32 1892 |  Marquette
2527  Simone Lewis              =  -1.75       94  |   -1.03 2470 |   -0.72 2327 |  -16.37 2573 |  Holy Cross
2528  Rosalie Mercille          =  -1.76      287  |   -0.05 1557 |   -1.71 2919 |  -12.09 2352 |  Loyola Chicago
2529  Riley Rismiller           =  -1.76      159  |   -0.96 2418 |   -0.80 2403 |  -13.23 2420 |  Kent St.
2530  Ciona Wells               =  -1.76      159  |   -1.41 2742 |   -0.36 1979 |  -12.89 2404 |  North Dakota


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Petra Bozan               =  -1.76      272  |   -0.02 1536 |   -1.74 2930 |  -17.08 2595 |  Penn St.
2532  Jesslynn Jalomo           =  -1.76      145  |   -0.64 2136 |   -1.12 2640 |  -12.68 2390 |  UTRGV
2533  Jayden Sonnenberg         =  -1.76       80  |   -0.79 2267 |   -0.98 2536 |  -20.54 2752 |  North Dakota
2534  Lilly Amor                =  -1.77      207  |   +0.67  953 |   -2.44 3066 |   -5.80 1933 |  San Diego
2535  Mimi Lazarevic            =  -1.77       78  |   -0.60 2091 |   -1.17 2675 |  -23.55 2837 |  UT Martin
2536  Avery Knapp               =  -1.77       83  |   -1.12 2544 |   -0.65 2253 |  -30.09 3006 |  Cal Poly
2537  Sumer Lee                 =  -1.77      135  |   -0.69 2178 |   -1.08 2617 |  -23.51 2835 |  Cal Poly
2538  Fleur Gamal               =  -1.77      143  |   -1.45 2771 |   -0.32 1943 |  -11.07 2285 |  Colgate
2539  Saniah Tyler              =  -1.78      225  |   -1.69 2883 |   -0.09 1669 |  -14.44 2478 |  Lindenwood
2540  Janavia Gage              =  -1.78      104  |   -1.77 2912 |   -0.01 1587 |  -13.51 2437 |  Charlotte


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Monet Witherspoon         =  -1.78       87  |   -1.03 2462 |   -0.75 2355 |  -14.69 2491 |  Brown
2542  Yasmine Djibril           =  -1.78      224  |   -1.90 2956 |   +0.12 1435 |   -9.05 2158 |  Canisius
2543  Yonta Vaughn              =  -1.78      243  |   -0.46 1973 |   -1.32 2753 |  -27.75 2968 |  Morgan St.
2544  Summer Henderson          =  -1.78       80  |   -2.00 2974 |   +0.21 1343 |  -17.25 2605 |  Winthrop
2545  Kate McGinnis             =  -1.78      155  |   +0.13 1386 |   -1.92 2973 |  -14.16 2460 |  Belmont
2546  Talia Kemp                =  -1.79      239  |   -0.91 2382 |   -0.88 2460 |  -14.93 2506 |  Little Rock
2547  Sophie Chard Peloquin     =  -1.79       84  |   +0.00 1506 |   -1.79 2943 |  -26.60 2938 |  UT Martin
2548  Janette Aarnio            =  -1.79      295  |   +0.32 1223 |   -2.11 3010 |  -13.94 2450 |  UTRGV
2549  Zoe Richardson            =  -1.80      100  |   -1.72 2899 |   -0.07 1643 |  -13.98 2451 |  USC Upstate
2550  Keiryn McGuff             =  -1.80       84  |   -0.79 2279 |   -1.00 2559 |   -6.96 2018 |  San Francisco


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Kendal Moxey              =  -1.80      194  |   -0.39 1891 |   -1.41 2795 |  -17.78 2633 |  Le Moyne
2552  Katie Ledden              =  -1.80       81  |   -1.66 2869 |   -0.14 1739 |  -20.02 2735 |  Sacred Heart
2553  Emmanuelle Broude         =  -1.80      141  |   -1.43 2756 |   -0.37 1991 |  -14.71 2492 |  Wofford
2554  Arissa Jenkins            =  -1.81       88  |   -0.72 2218 |   -1.09 2621 |  -19.86 2728 |  Kennesaw St.
2555  Desi Taylor               =  -1.81      176  |   -1.33 2682 |   -0.48 2094 |  -23.93 2855 |  UMES
2556  Ashley Childers           =  -1.82      136  |   -0.79 2275 |   -1.03 2582 |  -14.92 2503 |  Cornell
2557  Devyn Quigley             =  -1.82      296  |   +0.18 1343 |   -2.00 2992 |  -18.10 2651 |  Penn St.
2558  Danijela Kujovic          =  -1.82      142  |   -0.37 1876 |   -1.45 2817 |  -22.66 2811 |  Long Beach St.
2559  Jayden Terry              =  -1.82      252  |   +0.45 1117 |   -2.27 3040 |  -16.05 2554 |  Wright St.
2560  Rebecca Moors             =  -1.82      231  |   -0.35 1842 |   -1.47 2825 |  -11.25 2296 |  Hawaii


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Rachel Griffin            =  -1.82      111  |   -1.48 2784 |   -0.34 1967 |  -23.64 2841 |  Alabama St.
2562  Carlota Rey Martinez      =  -1.82       92  |   -1.47 2782 |   -0.35 1974 |  -12.65 2386 |  Bradley
2563  Ana Conde                 =  -1.83      124  |   -0.35 1843 |   -1.48 2828 |  -25.14 2902 |  Denver
2564  Amber Furch               =  -1.83      113  |   -0.75 2235 |   -1.09 2622 |  -24.77 2889 |  Long Beach St.
2565  Missy Nuku                =  -1.83      196  |   -2.29 3041 |   +0.46 1102 |  -13.66 2443 |  Sacred Heart
2566  Imani Warren              =  -1.83      224  |   -1.72 2893 |   -0.12 1702 |   -2.08 1630 |  UTEP
2567  Anna Rodgers              =  -1.83      155  |   -1.38 2717 |   -0.45 2067 |  -25.76 2918 |  Bellarmine
2568  Maya Summerville          =  -1.83      120  |   -1.74 2905 |   -0.10 1679 |  -10.14 2224 |  Northeastern
2569  Kennedy Horton            =  -1.84      126  |   -0.32 1818 |   -1.51 2844 |  -23.12 2827 |  UT Martin
2570  Katie Criswell            =  -1.84      218  |   -1.08 2500 |   -0.76 2364 |  -13.01 2413 |  Belmont


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Rylie Beers               =  -1.84      116  |   -1.64 2863 |   -0.20 1802 |  -19.34 2702 |  Belmont
2572  Cece Bonner               =  -1.84      228  |   -0.49 2002 |   -1.35 2766 |  -12.14 2357 |  Oakland
2573  Cici Hernandez            =  -1.84      236  |   -0.23 1724 |   -1.62 2892 |   -8.84 2144 |  Mercyhurst
2574  Nykira Arrington          =  -1.84      115  |   -1.43 2754 |   -0.42 2037 |  -18.79 2679 |  Queens (NC)
2575  Angie Smith               =  -1.85      205  |   -1.47 2781 |   -0.37 1997 |  -13.90 2446 |  Oakland
2576  Hannah Smith              =  -1.85      224  |   -0.41 1918 |   -1.44 2812 |  -14.04 2454 |  Troy
2577  Liv Blomkvist             =  -1.85      180  |   -0.90 2379 |   -0.94 2508 |  -16.24 2567 |  Wyoming
2578  Aaliyah Broadus           =  -1.85      138  |   -1.19 2582 |   -0.66 2264 |   -9.13 2168 |  Wichita St.
2579  Arlisha Boston            =  -1.85       99  |   -1.16 2569 |   -0.69 2289 |  -18.35 2660 |  Hampton
2580  Page Greenburg            =  -1.85      148  |   -0.66 2143 |   -1.19 2687 |   -7.17 2035 |  Robert Morris


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Noelia Mourino            =  -1.85      125  |   -1.00 2450 |   -0.85 2435 |   -3.80 1772 |  San Francisco
2582  Kailani Merrell           =  -1.85      109  |   -1.44 2765 |   -0.41 2028 |   -9.84 2208 |  George Mason
2583  Alexis Davis              =  -1.85      149  |   -2.12 3008 |   +0.27 1279 |  -17.56 2622 |  Norfolk St.
2584  Sydney Pettis             =  -1.85       96  |   -1.38 2724 |   -0.47 2077 |  -38.55 3084 |  Texas Southern
2585  Brooke Murrell            =  -1.85      202  |   -1.25 2622 |   -0.60 2203 |  -21.72 2786 |  Denver
2586  Acacia Hayes              =  -1.85      204  |   -1.13 2547 |   -0.73 2335 |  -22.46 2806 |  Utah St.
2587  Olivia Young              =  -1.86      343  |   -1.77 2914 |   -0.09 1664 |   -5.47 1906 |  Brown
2588  Brenna Rucker             =  -1.86      260  |   -1.67 2878 |   -0.19 1788 |  -14.35 2474 |  Lindenwood
2589  Kailey Kalet              =  -1.87      157  |   -0.70 2188 |   -1.17 2669 |   -5.55 1914 |  Loyola Maryland
2590  Rhianna Battles           =  -1.87      110  |   -1.31 2672 |   -0.55 2162 |  -20.83 2760 |  Jackson St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Mya Crawford              =  -1.87      235  |   -1.00 2452 |   -0.87 2456 |  -13.01 2412 |  Drake
2592  Niylia Wilkins            =  -1.88       95  |   -1.03 2472 |   -0.84 2430 |  -25.14 2901 |  Norfolk St.
2593  Hayley Johnson            =  -1.88       86  |   -1.46 2776 |   -0.42 2035 |  -21.55 2783 |  Wyoming
2594  NiYonna Asbelle           =  -1.88      264  |   -1.71 2889 |   -0.17 1768 |  -14.54 2483 |  UNC Asheville
2595  Liem Bastekar             =  -1.88       88  |   -1.25 2623 |   -0.63 2233 |  -29.79 3001 |  Niagara
2596  Emily VanTimmeren         =  -1.88      136  |   -1.08 2497 |   -0.81 2406 |  -12.01 2349 |  Western Mich.
2597  Bella Edwards             =  -1.89       86  |   -0.70 2184 |   -1.19 2685 |  -20.80 2759 |  Kansas City
2598  Megan Campbell            =  -1.89      115  |   +0.10 1413 |   -1.99 2987 |  -16.41 2575 |  Wright St.
2599  Kamora Morgan             =  -1.89      205  |   -0.62 2112 |   -1.27 2731 |  -18.28 2657 |  Morehead St.
2600  Brooklin Dailey           =  -1.89      231  |   -1.44 2761 |   -0.46 2069 |  -10.42 2245 |  Drake


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Taliah Martin             =  -1.90       87  |   -1.55 2820 |   -0.35 1972 |  -23.74 2845 |  Troy
2602  Zoe Mesuch                =  -1.90      320  |   +0.28 1261 |   -2.18 3025 |   -7.37 2047 |  Navy
2603  Ella Wedin                =  -1.90      145  |   -0.88 2358 |   -1.02 2575 |  -18.90 2686 |  Saint Mary's (CA)
2604  Isis Johnson-Musah        =  -1.90      148  |   -1.18 2576 |   -0.73 2334 |  -10.06 2220 |  Charlotte
2605  Ophir Weintraub           =  -1.91      139  |   -1.66 2870 |   -0.25 1852 |  -25.60 2914 |  FDU
2606  Princess Anderson         =  -1.91      224  |   -1.36 2705 |   -0.55 2158 |  -15.60 2531 |  Grambling
2607  Trista Whitney            =  -1.91       89  |   -0.39 1899 |   -1.52 2847 |  -25.52 2912 |  UMES
2608  Nevaeh Williams           =  -1.91      174  |   -1.58 2839 |   -0.33 1949 |  -23.05 2826 |  Central Mich.
2609  Senoj Jones               =  -1.92      260  |   -1.92 2960 |   +0.00 1564 |  -13.50 2436 |  Little Rock
2610  Avani Tella               =  -1.92      138  |   -2.53 3073 |   +0.61  943 |   -6.23 1964 |  Mercer


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Samaria Taylor            =  -1.92       94  |   -1.44 2762 |   -0.48 2098 |  -29.30 2990 |  Morehead St.
2612  Dylande Innocent          =  -1.92      106  |   -0.12 1622 |   -1.80 2944 |  -23.83 2852 |  Presbyterian
2613  Alahnna Simpson           =  -1.93      154  |   -0.19 1693 |   -1.74 2929 |  -23.84 2853 |  Eastern Ill.
2614  Jalei Pillow              =  -1.93      164  |   +0.07 1443 |   -2.00 2989 |  -15.35 2526 |  FGCU
2615  Alondra Lizama            =  -1.93       90  |   -0.31 1800 |   -1.62 2895 |  -29.33 2992 |  Northern Ariz.
2616  Raimi McCrary             =  -1.94       84  |   +0.18 1344 |   -2.12 3013 |   -9.49 2188 |  Abilene Christian
2617  Giselle Dogan             =  -1.94      109  |   -0.63 2123 |   -1.30 2744 |  -15.26 2520 |  SIUE
2618  Kennedy Moore             =  -1.94       96  |   -0.95 2409 |   -0.99 2550 |  -22.30 2802 |  Montana
2619  Kylani Rookstool          =  -1.94      300  |   -0.44 1947 |   -1.49 2835 |  -18.78 2678 |  Utah St.
2620  Ashley Buragas            =  -1.94      192  |   -0.85 2323 |   -1.09 2625 |  -17.48 2615 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  London Gamble             =  -1.94      194  |   -1.25 2630 |   -0.69 2293 |  -16.78 2587 |  UC Riverside
2622  Anna Becker               =  -1.94      252  |   -1.33 2684 |   -0.61 2206 |  -10.45 2249 |  Drake
2623  Chrishawn Coleman         =  -1.94      238  |   -0.79 2280 |   -1.15 2662 |  -14.51 2482 |  Kansas City
2624  Ana Oliveira Dias         =  -1.95      166  |   -0.32 1808 |   -1.63 2899 |  -21.72 2787 |  Georgia St.
2625  Ebba Zalamans             =  -1.95      162  |   -0.75 2236 |   -1.20 2693 |  -18.62 2672 |  West Florida
2626  Brooke Paquette           =  -1.95      247  |   -1.02 2460 |   -0.94 2504 |  -18.59 2671 |  Stonehill
2627  Shayla Cordis             =  -1.95      124  |   -1.13 2554 |   -0.82 2415 |  -25.01 2898 |  Northern Ariz.
2628  Sara Menendez             =  -1.95      102  |   -0.62 2111 |   -1.33 2761 |  -22.83 2820 |  Gardner-Webb
2629  Hana Predojevic           =  -1.96      249  |   +0.34 1197 |   -2.30 3047 |  -15.71 2537 |  Campbell
2630  Maddie Vejsicky           =  -1.96      193  |   -0.96 2414 |   -1.00 2555 |  -13.46 2433 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Ava Black                 =  -1.96      265  |   -0.73 2223 |   -1.23 2708 |  -16.79 2588 |  Penn St.
2632  Dalanna Carter            =  -1.96      289  |   -0.45 1952 |   -1.52 2845 |   -8.65 2126 |  Old Dominion
2633  Amaris Timmons            =  -1.96       97  |   -1.24 2610 |   -0.73 2337 |  -14.28 2469 |  Purdue Fort Wayne
2634  Angel Wilkinson           =  -1.97      224  |   -2.20 3028 |   +0.23 1317 |  -13.22 2419 |  Grambling
2635  Kayla Hopson              =  -1.98      234  |   -0.93 2402 |   -1.04 2592 |  -11.80 2333 |  Quinnipiac
2636  Makayla Roberson          =  -1.98      212  |   -1.13 2548 |   -0.85 2433 |  -15.77 2538 |  Samford
2637  Londyn Walker             =  -1.98      186  |   -1.35 2698 |   -0.63 2229 |  -18.93 2688 |  Alabama St.
2638  Zala Srot                 =  -1.98      189  |   -0.59 2087 |   -1.39 2784 |  -11.87 2340 |  Fordham
2639  Abby Eller                =  -1.98      100  |   -1.55 2818 |   -0.43 2051 |  -17.23 2602 |  Wofford
2640  Jailyn Williams           =  -1.98      207  |   -1.26 2636 |   -0.72 2326 |   -8.28 2099 |  Ga. Southern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Hannah Richardson         =  -1.99      110  |   -0.45 1959 |   -1.53 2853 |  -23.86 2854 |  Lipscomb
2642  Olivia Johnson            =  -1.99      128  |   -1.72 2900 |   -0.26 1865 |  -18.65 2673 |  UNC Asheville
2643  Jade Hamilton-Gill        =  -1.99      122  |   -0.82 2302 |   -1.17 2674 |  -25.34 2906 |  Chicago St.
2644  Reneyia Pickering         =  -1.99      223  |   -0.58 2076 |   -1.41 2794 |  -11.21 2292 |  Lafayette
2645  Sol Depetris              =  -1.99      138  |   -0.17 1675 |   -1.82 2947 |   -9.28 2180 |  Bowling Green
2646  Azjah Reeves              =  -1.99      175  |   -0.85 2325 |   -1.15 2661 |  -19.86 2727 |  Presbyterian
2647  Lilah Turnbull            =  -1.99      178  |   -2.46 3062 |   +0.47 1085 |  -26.49 2934 |  Central Mich.
2648  Paige Lofing              =  -1.99      166  |   -0.59 2086 |   -1.41 2791 |  -13.78 2445 |  Montana
2649  Jarius Powers             =  -2.00      211  |   -1.89 2949 |   -0.11 1697 |  -14.61 2487 |  Lindenwood
2650  Kateri Poole              =  -2.00      138  |   -1.24 2615 |   -0.76 2360 |   +1.72 1321 |  Arkansas


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Gemma Wichmann            =  -2.00      207  |   -1.53 2807 |   -0.47 2080 |  -14.73 2495 |  Loyola Chicago
2652  Jessica Woods             =  -2.00      297  |   -0.75 2238 |   -1.25 2725 |  -14.02 2452 |  Campbell
2653  Charlese McClendon        =  -2.01      167  |   -1.30 2660 |   -0.71 2313 |  -19.65 2713 |  Alabama St.
2654  Jah'Naesia Spiers         =  -2.01       82  |   -1.48 2788 |   -0.52 2133 |  -18.84 2683 |  Mercer
2655  Shun'teria Anumele        =  -2.01      117  |   -1.29 2652 |   -0.72 2322 |  -24.63 2881 |  Alabama A&M
2656  Claudia Crespo Sanchez    =  -2.01      161  |   -1.04 2478 |   -0.96 2527 |  -25.49 2911 |  Merrimack
2657  Jasmine Perry             =  -2.01      186  |   -0.19 1687 |   -1.83 2950 |  -15.23 2518 |  Loyola Chicago
2658  Claire Gregwer            =  -2.01      322  |   -0.56 2061 |   -1.45 2818 |   -5.32 1891 |  Purdue Fort Wayne
2659  Zhen Verburgt             =  -2.01      201  |   -1.34 2692 |   -0.67 2278 |  -16.02 2551 |  Ball St.
2660  Mecca Alexander           =  -2.01       94  |   -0.42 1925 |   -1.59 2879 |  -29.01 2986 |  Cal Poly


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Yasmeen Brightwell        =  -2.02      119  |   -0.98 2426 |   -1.04 2591 |  -24.09 2860 |  Presbyterian
2662  Julia Webster             =  -2.02      178  |   -1.20 2589 |   -0.82 2414 |  -20.31 2743 |  Stonehill
2663  Ava Sollenne              =  -2.03      103  |   -1.21 2592 |   -0.82 2416 |  -17.51 2619 |  Quinnipiac
2664  Ane Valle                 =  -2.03      260  |   -1.67 2877 |   -0.36 1978 |  -12.45 2379 |  FDU
2665  Madison Johnson           =  -2.03      173  |   -2.35 3054 |   +0.32 1228 |  -19.80 2724 |  CSU Bakersfield
2666  Persais Williams          =  -2.03      163  |   -1.38 2718 |   -0.65 2260 |  -21.57 2784 |  Florida A&M
2667  Hannah Wallace            =  -2.04      127  |   -1.40 2739 |   -0.63 2236 |  -16.69 2584 |  Sam Houston
2668  Elliott Jessup            =  -2.04      130  |   -1.38 2719 |   -0.66 2265 |  -20.39 2746 |  Alabama St.
2669  Josefine Enander          =  -2.04      157  |   -1.06 2491 |   -0.98 2538 |  -14.88 2499 |  McNeese
2670  Kamryn McLaurin           =  -2.05      200  |   -1.86 2941 |   -0.19 1794 |  -19.25 2700 |  UTRGV


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Celina Vilcinskas         =  -2.05      152  |   -2.33 3050 |   +0.28 1264 |  -24.54 2878 |  Charleston So.
2672  Paula Acin                =  -2.05      126  |   -2.06 2990 |   +0.01 1559 |  -12.74 2394 |  FIU
2673  Stephanie Utomi           =  -2.06      246  |   -1.31 2666 |   -0.75 2352 |   -8.32 2103 |  Detroit Mercy
2674  Sidney Smith              =  -2.06      128  |   -0.25 1747 |   -1.81 2945 |  -16.15 2561 |  Elon
2675  Wesleigh Fergsuon         =  -2.07      122  |   -0.72 2214 |   -1.35 2768 |  -25.96 2924 |  Mount St. Mary's
2676  Karly Fischer             =  -2.07      185  |   -1.68 2881 |   -0.39 2011 |  -11.86 2339 |  Marist
2677  Nandinkhusel Nyamjav      =  -2.07      247  |   -0.08 1583 |   -1.99 2988 |  -17.99 2645 |  Tennessee St.
2678  Isys Dunphy               =  -2.08       93  |   -1.32 2677 |   -0.76 2366 |  -22.61 2810 |  Central Conn. St.
2679  Kenedie Haruna            =  -2.08      196  |   -1.41 2743 |   -0.68 2280 |  -19.74 2719 |  Niagara
2680  Jana Nogues               =  -2.09      277  |   -1.35 2699 |   -0.73 2339 |  -11.63 2321 |  Valparaiso


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Susan Fahnbulleh          =  -2.09      166  |   -1.25 2628 |   -0.84 2422 |  -29.01 2987 |  Southeastern La.
2682  Ashantay Noble            =  -2.09      193  |   -2.15 3016 |   +0.07 1496 |  -17.49 2616 |  Queens (NC)
2683  Laura Vera Ramirez        =  -2.09      288  |   -1.40 2741 |   -0.68 2288 |   -9.86 2209 |  New Haven
2684  Claudia Marina Gonzalez   =  -2.09      193  |   -1.29 2653 |   -0.80 2401 |  -20.86 2762 |  Merrimack
2685  Jaela Smith               =  -2.09      133  |   -1.02 2459 |   -1.07 2608 |  -29.56 2996 |  Alcorn
2686  Naima Diawara             =  -2.10      228  |   -0.63 2117 |   -1.47 2826 |   -8.90 2151 |  Detroit Mercy
2687  Natiah Nelson             =  -2.10      218  |   -1.55 2823 |   -0.55 2153 |   -8.32 2104 |  Toledo
2688  Kimora Fagan              =  -2.10       91  |   -0.37 1878 |   -1.73 2926 |  -21.19 2773 |  Kansas City
2689  Gentry Baldwin            =  -2.11      320  |   -0.51 2016 |   -1.60 2883 |  -20.18 2741 |  Oral Roberts
2690  Madison Bush-Lewis        =  -2.11      218  |   -2.45 3060 |   +0.34 1209 |   -7.64 2060 |  Winthrop


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Ava Thomas                =  -2.11      199  |   -0.53 2037 |   -1.58 2874 |  -13.49 2435 |  Quinnipiac
2692  Skyla Mastronardi         =  -2.11      127  |   -1.23 2604 |   -0.89 2471 |  -10.04 2218 |  William & Mary
2693  Kristen Johnson           =  -2.11      147  |   -0.62 2106 |   -1.50 2836 |  -21.81 2789 |  Florida A&M
2694  Lauren Gerken             =  -2.12      275  |   -0.73 2219 |   -1.39 2787 |   -3.39 1735 |  Bowling Green
2695  Maya Zilbershlag          =  -2.12      123  |   -1.10 2517 |   -1.02 2581 |   -7.05 2027 |  Purdue
2696  Draya Wacker              =  -2.12      111  |   -0.24 1739 |   -1.88 2963 |  -11.59 2318 |  Weber St.
2697  Audia Young               =  -2.13       77  |   -0.51 2018 |   -1.62 2893 |  -21.33 2776 |  Charlotte
2698  Saoirse Smart             =  -2.13       99  |   -1.40 2740 |   -0.72 2329 |  -25.38 2908 |  Presbyterian
2699  Mallory Daly              =  -2.13       76  |   -1.71 2890 |   -0.42 2036 |  -16.28 2568 |  Robert Morris
2700  Riley Talbert             =  -2.13      214  |   -0.50 2011 |   -1.63 2896 |  -15.57 2529 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Ava Stoller               =  -2.14      322  |   -0.87 2353 |   -1.27 2729 |  -19.50 2707 |  Eastern Ill.
2702  Jayla Koser               =  -2.14      213  |   -1.11 2528 |   -1.04 2588 |  -25.78 2920 |  Mount St. Mary's
2703  Sumayah McIntosh          =  -2.15      116  |   -2.01 2976 |   -0.15 1749 |  -24.00 2857 |  Alabama A&M
2704  Kyra Webb                 =  -2.16      152  |   -1.83 2930 |   -0.32 1944 |  -12.41 2375 |  Hawaii
2705  Teresa Kiewiet            =  -2.16      170  |   -1.62 2854 |   -0.54 2152 |  -15.20 2516 |  Lafayette
2706  Merit Innocent            =  -2.16      209  |   -0.30 1779 |   -1.86 2960 |  -28.24 2972 |  Morgan St.
2707  Aitana Rosello Lopez      =  -2.16       76  |   -1.14 2558 |   -1.02 2577 |  -31.48 3026 |  Utah St.
2708  Meja Jägerskog            =  -2.16      101  |   +0.01 1504 |   -2.17 3022 |  -12.81 2402 |  Vermont
2709  Nisaa Muhammad            =  -2.18      100  |   -1.57 2832 |   -0.60 2202 |  -14.63 2488 |  UT Arlington
2710  Charlotte Adams-Lopez     =  -2.18      288  |   -0.66 2142 |   -1.52 2848 |   -6.88 2011 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Alyssa Bowen              =  -2.18      143  |   -0.68 2164 |   -1.51 2842 |  -19.60 2710 |  Utah Tech
2712  Frode Flos van der Schans =  -2.19      109  |   -1.91 2959 |   -0.27 1878 |  -18.86 2685 |  FIU
2713  Laura Di Stefano          =  -2.19      132  |   -2.02 2980 |   -0.17 1765 |   +2.16 1284 |  Tulsa
2714  Jordyn Coleman            =  -2.19      113  |   -1.44 2764 |   -0.75 2353 |  -18.81 2681 |  Delaware
2715  Yazmin Edwards            =  -2.19      127  |   -2.02 2979 |   -0.17 1772 |  -11.17 2289 |  UMass Lowell
2716  Kyera Thornsbury          =  -2.19      201  |   -0.64 2131 |   -1.55 2861 |  -12.77 2399 |  Jacksonville St.
2717  Corniya Clay              =  -2.19      183  |   -1.23 2609 |   -0.96 2521 |  -11.24 2295 |  Canisius
2718  Falon Bedke               =  -2.20       82  |   -2.55 3074 |   +0.35 1193 |   -9.11 2167 |  Chattanooga
2719  Janiya Murphy             =  -2.20       99  |   -1.30 2662 |   -0.90 2489 |  -33.60 3047 |  Prairie View
2720  Nalah Smith               =  -2.20      176  |   -2.28 3040 |   +0.07 1489 |  -12.91 2407 |  Brown


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Nyodie Guerard            =  -2.21      234  |   -2.21 3029 |   +0.00 1568 |  -24.94 2893 |  Mount St. Mary's
2722  Asiah Baxter              =  -2.21      160  |   -1.29 2651 |   -0.92 2502 |  -12.66 2388 |  Ohio
2723  Mariah Reed-Jones         =  -2.21      139  |   -1.42 2752 |   -0.79 2390 |  -25.84 2922 |  Mississippi Val.
2724  Aliyah Collins            =  -2.21      257  |   -0.78 2261 |   -1.43 2808 |  -24.66 2883 |  Southeastern La.
2725  Arene Iyekekpolor         =  -2.21      110  |   -1.17 2570 |   -1.05 2597 |  -30.78 3015 |  Alcorn
2726  Delora Pricop             =  -2.21       97  |   -0.80 2285 |   -1.42 2799 |  -36.12 3074 |  Northwestern St.
2727  Miracle Akpotayobo        =  -2.22       87  |   -1.70 2886 |   -0.52 2132 |  -31.21 3021 |  Alabama A&M
2728  Mathis Dritz              =  -2.22       85  |   -1.27 2643 |   -0.94 2510 |  -16.03 2553 |  Columbia
2729  TRINITY.BUTLER            =  -2.22      158  |   -1.08 2496 |   -1.14 2660 |  -11.30 2299 |  South Carolina St.
2730  Kayla Sullivan            =  -2.22       96  |   -0.70 2195 |   -1.52 2846 |  -23.74 2846 |  Kennesaw St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Sophie Alexander          =  -2.22       91  |   -1.85 2938 |   -0.37 1996 |  -13.25 2423 |  Bowling Green
2732  Nyah Hardy                =  -2.23      131  |   -1.89 2954 |   -0.34 1959 |  -25.82 2921 |  Eastern Ill.
2733  Kendall Dykstra           =  -2.24      166  |   -1.06 2489 |   -1.18 2678 |  -19.11 2694 |  Utah Tech
2734  Selenay Tanik             =  -2.24      258  |   -0.12 1624 |   -2.11 3011 |  -19.25 2699 |  Charleston So.
2735  Avery Simmons             =  -2.24      103  |   -1.06 2485 |   -1.18 2680 |  -12.66 2387 |  Loyola Maryland
2736  Cadence Dykstra           =  -2.24      277  |   -2.15 3014 |   -0.09 1667 |  -14.58 2486 |  Lindenwood
2737  Mireia Mustaros           =  -2.24      234  |   -1.04 2476 |   -1.20 2691 |  -19.87 2730 |  Evansville
2738  Amber Howard              =  -2.24      143  |   -1.01 2456 |   -1.23 2709 |  -24.61 2880 |  Coppin St.
2739  Maren McKenna             =  -2.25       90  |   -1.61 2851 |   -0.64 2239 |  -19.12 2695 |  Utah Valley
2740  Genesis Harris            =  -2.25      159  |   -2.06 2989 |   -0.19 1787 |  -20.61 2754 |  Tennessee St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Mariah Hardy              =  -2.25      154  |   -1.57 2831 |   -0.68 2285 |  -10.85 2274 |  Bucknell
2742  Mason Borcherding         =  -2.25      119  |   -1.27 2641 |   -0.98 2539 |  -11.38 2303 |  Boise St.
2743  Alexa Washington          =  -2.25      212  |   -1.28 2650 |   -0.97 2528 |   -7.97 2081 |  North Florida
2744  Ashanti Dias              =  -2.25      163  |   -1.23 2606 |   -1.02 2579 |  -23.82 2851 |  Long Beach St.
2745  Comari Mitchell           =  -2.26      132  |   -2.49 3069 |   +0.23 1322 |  -12.33 2371 |  Hofstra
2746  Kate Donovan              =  -2.26      195  |   -1.37 2715 |   -0.89 2472 |   -4.64 1845 |  NJIT
2747  Kennedi Alexander         =  -2.26      178  |   -0.83 2316 |   -1.43 2806 |  -20.77 2758 |  Lamar University
2748  Sophie Buzzard            =  -2.27      236  |   -1.21 2595 |   -1.06 2601 |   -5.23 1887 |  Seattle U
2749  Faye Williams             =  -2.27      159  |   -1.62 2857 |   -0.65 2256 |  -26.35 2931 |  Southeast Mo. St.
2750  Dezuray McGill            =  -2.27      157  |   -1.67 2876 |   -0.60 2200 |  -12.22 2362 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Macy Wike                 =  -2.28       78  |   -0.24 1736 |   -2.03 2999 |  -18.45 2663 |  USC Upstate
2752  Kyori Lloyd               =  -2.28      113  |   -1.49 2789 |   -0.79 2387 |  -23.25 2831 |  UC Riverside
2753  Karris Allen              =  -2.28      234  |   -0.40 1906 |   -1.88 2964 |  -20.68 2756 |  Southeast Mo. St.
2754  Simran Williams           =  -2.28       92  |   -1.84 2936 |   -0.44 2056 |  -39.15 3087 |  Morgan St.
2755  Jaida Helm                =  -2.28      162  |   -0.85 2326 |   -1.44 2813 |  -27.20 2950 |  Delaware St.
2756  Madison Watts             =  -2.29      195  |   -1.61 2853 |   -0.67 2279 |  -24.36 2870 |  Northern Ariz.
2757  Lanae Riley               =  -2.29      237  |   -0.65 2140 |   -1.64 2901 |  -18.13 2653 |  Morehead St.
2758  Dallas Pierce             =  -2.29       82  |   -0.81 2291 |   -1.48 2831 |  -31.17 3020 |  Delaware St.
2759  Kaitlyn Adams             =  -2.29      214  |   -1.41 2747 |   -0.88 2466 |  -34.21 3055 |  Texas Southern
2760  Tanavia Turpin            =  -2.30      276  |   -1.77 2916 |   -0.53 2137 |  -12.07 2350 |  New Haven


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Danyelle London           =  -2.30       88  |   -1.30 2658 |   -1.00 2558 |   -9.33 2184 |  UIC
2762  Ryan Davis                =  -2.30      164  |   -0.93 2396 |   -1.37 2774 |  -19.37 2703 |  Queens (NC)
2763  Avary Brewer              =  -2.30       81  |   -1.51 2798 |   -0.80 2399 |  -29.72 2999 |  Samford
2764  Tre'Miyah Berry           =  -2.31      119  |   -1.44 2768 |   -0.87 2447 |  -19.62 2712 |  UNC Asheville
2765  Eszter Turi               =  -2.31       98  |   -1.37 2711 |   -0.95 2512 |  -35.41 3064 |  Saint Peter's
2766  Emma Dasovich             =  -2.32      192  |   -1.31 2667 |   -1.01 2566 |  -25.05 2899 |  Northern Ariz.
2767  Rayne Durant              =  -2.32      233  |   -1.36 2704 |   -0.96 2522 |   -7.89 2078 |  Howard
2768  Jakyra Jackson            =  -2.32      208  |   -0.83 2313 |   -1.49 2834 |  -24.17 2865 |  Ark.-Pine Bluff
2769  McKayla Miller            =  -2.32      252  |   -1.25 2626 |   -1.07 2604 |  -17.69 2628 |  Lipscomb
2770  Chasity Wilson            =  -2.32      188  |   -1.32 2681 |   -1.00 2553 |  -26.06 2928 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Haley Poser               =  -2.33      250  |   -1.22 2602 |   -1.10 2630 |  -12.10 2353 |  Lafayette
2772  Jayda Maves               =  -2.33      197  |   -1.72 2894 |   -0.61 2211 |  -13.34 2426 |  North Dakota
2773  Sille-Liis Mölder         =  -2.33      152  |   -1.54 2817 |   -0.78 2386 |  -17.91 2640 |  A&M-Corpus Christi
2774  Lakresha Edwards          =  -2.33      263  |   -1.26 2633 |   -1.07 2607 |   -8.83 2143 |  Fordham
2775  Kaila Richards            =  -2.33       76  |   -0.14 1640 |   -2.19 3027 |  -20.17 2740 |  Bucknell
2776  Taniya Lawson             =  -2.34      168  |   -1.82 2926 |   -0.52 2134 |  -33.86 3050 |  Southern U.
2777  Erica Hall                =  -2.34      225  |   -0.43 1933 |   -1.91 2971 |  -12.95 2408 |  Mercyhurst
2778  Haylie Adamski            =  -2.34      271  |   -1.78 2919 |   -0.56 2170 |  -11.98 2346 |  Lafayette
2779  Kyleigh Brown             =  -2.34      326  |   -0.39 1900 |   -1.95 2978 |  -17.17 2599 |  Portland St.
2780  Gianna Nichols            =  -2.34      223  |   -0.67 2153 |   -1.68 2914 |  -17.95 2642 |  Le Moyne


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Simone Pugh-Greaves       =  -2.35       89  |   -2.18 3022 |   -0.17 1766 |  -25.33 2905 |  New Haven
2782  Jawelle Daquin            =  -2.35      141  |   -1.73 2902 |   -0.61 2214 |  -30.11 3008 |  Central Mich.
2783  Remy Hearn                =  -2.35      185  |   -1.03 2468 |   -1.32 2751 |  -26.62 2941 |  Houston Christian
2784  Olivia Alvarez            =  -2.35      328  |   -0.96 2421 |   -1.39 2782 |   -9.23 2175 |  Maine
2785  Lily Esparza              =  -2.36       91  |   -0.85 2334 |   -1.50 2837 |  -33.88 3051 |  Denver
2786  Ava Smith                 =  -2.36      204  |   -0.98 2431 |   -1.38 2777 |  -17.48 2614 |  Utah Tech
2787  Ana Milanovic             =  -2.37       86  |   -1.35 2701 |   -1.01 2567 |  -11.89 2342 |  LMU (CA)
2788  Aloni Oliver              =  -2.37      124  |   -0.64 2132 |   -1.73 2925 |  -23.75 2847 |  CSU Bakersfield
2789  Irene Asensio Mañosa      =  -2.38      116  |   -1.46 2775 |   -0.92 2498 |  -17.59 2624 |  Ohio
2790  Makylah Moore             =  -2.38      253  |   -0.78 2264 |   -1.59 2882 |  -22.60 2809 |  UMES


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Julieta Ceja              =  -2.38      296  |   -2.34 3053 |   -0.03 1601 |  -10.21 2230 |  South Alabama
2792  Sana'a Garrett            =  -2.38      183  |   -1.37 2714 |   -1.01 2562 |  -19.94 2733 |  Norfolk St.
2793  Kaliya Perry              =  -2.39      233  |   -1.20 2591 |   -1.18 2681 |  -24.13 2863 |  UMES
2794  Tyla Heard                =  -2.39      284  |   -1.53 2812 |   -0.85 2438 |  -15.46 2527 |  Akron
2795  Tove Caesar               =  -2.40      198  |   -1.03 2471 |   -1.36 2773 |  -24.17 2866 |  Houston Christian
2796  Iva Medugorac             =  -2.40      281  |   -1.56 2826 |   -0.84 2431 |  -19.81 2725 |  Charleston So.
2797  Liz Udeze                 =  -2.40      138  |   -0.10 1604 |   -2.30 3049 |  -17.36 2609 |  Hawaii
2798  Kendal Robinson           =  -2.40      145  |   -1.23 2607 |   -1.17 2677 |  -12.13 2356 |  Wichita St.
2799  Jailynn Clayton           =  -2.41      249  |   -1.83 2928 |   -0.58 2191 |  -22.69 2814 |  UMES
2800  Tea Cleante               =  -2.41      149  |   -2.52 3072 |   +0.11 1443 |   -1.91 1617 |  Kansas St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Evelyn Tounkara           =  -2.41      275  |   -1.33 2685 |   -1.08 2611 |  -15.08 2514 |  Saint Mary's (CA)
2802  Natalia Williams          =  -2.41      137  |   -0.17 1669 |   -2.25 3036 |  -12.28 2367 |  Indiana St.
2803  Aretha Linger             =  -2.42      226  |   -0.91 2385 |   -1.50 2841 |  -20.07 2737 |  Presbyterian
2804  Gracie Kelsey             =  -2.42      204  |   -0.02 1529 |   -2.40 3061 |  -12.96 2409 |  New Mexico
2805  Abby Price                =  -2.42      169  |   -1.37 2712 |   -1.05 2599 |  -16.23 2566 |  Maine
2806  Elle Snyder               =  -2.42      253  |   -2.32 3049 |   -0.10 1682 |  -12.21 2361 |  Quinnipiac
2807  Oliwia Pelka              =  -2.42      202  |   -0.64 2126 |   -1.79 2941 |  -20.42 2749 |  Eastern Mich.
2808  Peyton Wohlford           =  -2.43      120  |   -1.62 2855 |   -0.82 2411 |  -20.98 2767 |  Wyoming
2809  Kaylee Ward               =  -2.44      155  |   -0.60 2090 |   -1.84 2954 |  -26.52 2935 |  Oral Roberts
2810  Hailey Buckman            =  -2.44      265  |   -0.79 2277 |   -1.65 2905 |  -21.34 2777 |  Southeast Mo. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Dalayja Hurt-Floyd        =  -2.44      147  |   -1.63 2860 |   -0.81 2409 |  -37.96 3083 |  Southern U.
2812  Alexis Swillis            =  -2.45      230  |   -1.34 2686 |   -1.11 2635 |  -16.17 2562 |  Nevada
2813  Karen Nimo                =  -2.45      220  |   -1.04 2474 |   -1.42 2798 |  -24.40 2874 |  Coppin St.
2814  Mia Jordan                =  -2.46      150  |   -1.84 2934 |   -0.62 2218 |  -14.98 2507 |  Fla. Atlantic
2815  Chloe Donnell             =  -2.46      174  |   -0.98 2429 |   -1.47 2827 |  -30.12 3009 |  Northwestern St.
2816  Taylor Swanson            =  -2.46      173  |   -1.77 2915 |   -0.69 2292 |  -19.71 2717 |  UC Riverside
2817  Kailee Bransford          =  -2.47      169  |   -1.57 2830 |   -0.90 2484 |  -19.34 2701 |  Akron
2818  Allia von Schlegell       =  -2.48      289  |   -0.92 2390 |   -1.55 2860 |  -11.85 2337 |  Valparaiso
2819  Kaelyn Flowers            =  -2.48      217  |   -0.59 2084 |   -1.89 2966 |  -14.89 2501 |  Kennesaw St.
2820  Tahjae Hawes              =  -2.48      141  |   -0.89 2365 |   -1.59 2876 |  -13.26 2424 |  Bethune-Cookman


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Savannah Davis            =  -2.48      305  |   +0.19 1341 |   -2.67 3090 |  -10.50 2251 |  Tennessee Tech
2822  Layke Fields              =  -2.49      116  |   -2.60 3080 |   +0.11 1451 |  -16.05 2555 |  Mercyhurst
2823  Addison Melton            =  -2.50      251  |   +0.36 1187 |   -2.86 3103 |  -17.36 2608 |  Tennessee St.
2824  Deniya Thornton           =  -2.50      174  |   -1.93 2964 |   -0.58 2184 |  -34.82 3063 |  Southern U.
2825  Olivia Smith              =  -2.51      295  |   -0.51 2013 |   -2.00 2990 |  -18.22 2654 |  UT Martin
2826  Raegan Starks             =  -2.52      205  |   -0.53 2035 |   -1.99 2986 |  -18.01 2646 |  Tennessee St.
2827  Lily Deng Lual            =  -2.52      104  |   -2.01 2978 |   -0.51 2119 |  -36.62 3075 |  Niagara
2828  Jamaria Freeman           =  -2.52      232  |   -1.87 2944 |   -0.65 2252 |  -15.71 2535 |  UNC Asheville
2829  Kenadi Banks              =  -2.53      119  |   -0.90 2369 |   -1.63 2900 |  -37.42 3080 |  N.C. Central
2830  JADORE.HAYES.HAYES        =  -2.54      163  |   -1.05 2479 |   -1.49 2833 |  -13.91 2449 |  South Carolina St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Amaya Harris              =  -2.54      227  |   -1.36 2703 |   -1.19 2682 |  -24.40 2873 |  N.C. Central
2832  Ella Meabon               =  -2.54      216  |   -1.71 2891 |   -0.83 2420 |  -10.58 2258 |  Colgate
2833  Sydney Piekny             =  -2.54      166  |   -0.69 2180 |   -1.85 2956 |  -15.97 2548 |  North Dakota
2834  Adlee Blacklock           =  -2.55      288  |   -0.80 2283 |   -1.75 2935 |  -14.48 2481 |  San Jose St.
2835  Talia Harris              =  -2.55      180  |   -1.76 2910 |   -0.80 2394 |  -14.21 2463 |  Kent St.
2836  Iriona Gravley            =  -2.56      142  |   -1.12 2534 |   -1.44 2814 |  -27.53 2962 |  FDU
2837  Mireia Jurado             =  -2.56      207  |   -0.91 2381 |   -1.65 2904 |  -15.00 2510 |  Loyola Chicago
2838  Ebony Taylor-Smith        =  -2.56      179  |   -0.48 1992 |   -2.08 3006 |  -24.10 2862 |  Long Beach St.
2839  Samari Taylor             =  -2.56      228  |   -1.39 2726 |   -1.17 2672 |  -25.56 2913 |  Coppin St.
2840  Tyra Taylor               =  -2.56      222  |   -1.39 2727 |   -1.17 2673 |  -23.37 2832 |  Ark.-Pine Bluff


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Dejah Morris              =  -2.56      133  |   -1.64 2862 |   -0.92 2501 |  -39.14 3086 |  Texas Southern
2842  Armanda Sindalawa         =  -2.56      204  |   -1.50 2795 |   -1.06 2602 |   -7.58 2054 |  UTEP
2843  Mariah Jones              =  -2.56       78  |   -1.66 2871 |   -0.90 2488 |  -34.49 3059 |  Delaware St.
2844  Amaya Shaw                =  -2.57      161  |   -1.61 2850 |   -0.96 2526 |  -19.82 2726 |  UNC Asheville
2845  Carla Subirats            =  -2.57      201  |   -1.78 2917 |   -0.79 2389 |   -8.60 2125 |  UMass Lowell
2846  Myla Benton               =  -2.57      105  |   -1.41 2745 |   -1.17 2670 |  -13.24 2422 |  Temple
2847  Madison Butcher           =  -2.58      116  |   -1.59 2846 |   -0.98 2546 |  -29.84 3002 |  Cal Poly
2848  Nikki Stanic              =  -2.58      146  |   -0.96 2420 |   -1.62 2891 |  -24.00 2858 |  Houston Christian
2849  Teniesha Clarke           =  -2.59      181  |   -1.02 2457 |   -1.57 2872 |  -19.04 2691 |  Akron
2850  Anja Bukvic               =  -2.59      135  |   -1.03 2463 |   -1.56 2867 |  -11.20 2291 |  Northeastern


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Jayleen Jones             =  -2.59      148  |   -1.03 2466 |   -1.56 2866 |  -27.23 2951 |  Coppin St.
2852  Dasia Hyams               =  -2.60      255  |   -1.28 2647 |   -1.32 2755 |  -23.19 2830 |  Houston Christian
2853  Avril Smith               =  -2.61      216  |   -0.34 1830 |   -2.27 3041 |  -14.08 2456 |  Omaha
2854  Heidi Smith               =  -2.62      282  |   -1.54 2816 |   -1.07 2609 |  -17.29 2607 |  Morehead St.
2855  Teagan Colvin             =  -2.62      319  |   -1.32 2680 |   -1.30 2740 |  -18.10 2652 |  Portland St.
2856  Peyton Olufson            =  -2.62      116  |   -0.69 2179 |   -1.93 2975 |  -10.36 2238 |  Saint Louis
2857  Eryn McKinzie             =  -2.62      179  |   -0.86 2339 |   -1.76 2938 |  -30.10 3007 |  Southeastern La.
2858  Kayla Martin              =  -2.63      205  |   -2.12 3007 |   -0.51 2117 |  -20.37 2744 |  Gardner-Webb
2859  CC Quigley                =  -2.63       99  |   -2.18 3024 |   -0.45 2066 |  -26.04 2927 |  Lipscomb
2860  Laura Martinez            =  -2.64      196  |   -0.26 1750 |   -2.38 3056 |  -22.08 2796 |  McNeese


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Safiyah Sugapong          =  -2.64       96  |   -1.84 2935 |   -0.80 2398 |  -28.83 2983 |  Denver
2862  Nevaeh Dickman            =  -2.64      345  |   -0.94 2404 |   -1.70 2917 |  -20.06 2736 |  Eastern Ill.
2863  Johari Hall               =  -2.64      127  |   -0.97 2425 |   -1.67 2911 |  -20.63 2755 |  Lafayette
2864  Amira Ofunniyin           =  -2.65      154  |   -2.15 3012 |   -0.51 2118 |  -21.35 2778 |  Gardner-Webb
2865  Lauren Walker             =  -2.65      106  |   -1.51 2799 |   -1.14 2655 |  -25.08 2900 |  UNI
2866  Tyler Jones               =  -2.65      172  |   -1.25 2621 |   -1.41 2792 |  -25.36 2907 |  UT Martin
2867  Tocarra Johnson           =  -2.66       96  |   -1.75 2908 |   -0.91 2492 |  -18.49 2669 |  Winthrop
2868  Mariam Alowonle           =  -2.66       92  |   -2.10 2999 |   -0.56 2173 |  -32.98 3043 |  Grambling
2869  Chloe Sisco               =  -2.67      143  |   -1.62 2856 |   -1.04 2595 |  -24.36 2869 |  Chicago St.
2870  Mya Mayberry              =  -2.69      110  |   -1.25 2627 |   -1.44 2809 |  -19.44 2705 |  North Florida


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Avery Blue                =  -2.69      105  |   -1.86 2940 |   -0.84 2427 |  -35.79 3072 |  Wagner
2872  Camryn Golston            =  -2.70      203  |   +0.16 1367 |   -2.86 3104 |  -12.44 2378 |  South Alabama
2873  Sophia Georgiades         =  -2.70      247  |   -1.26 2637 |   -1.44 2811 |  -12.67 2389 |  Boston U.
2874  Keanna Coburn             =  -2.73      137  |   -1.60 2848 |   -1.13 2646 |  -29.52 2995 |  Mississippi Val.
2875  Demya Porter              =  -2.73      152  |   -1.48 2785 |   -1.25 2722 |  -32.69 3041 |  Southern U.
2876  Lina Fimbo                =  -2.74      196  |   -1.18 2579 |   -1.55 2863 |  -20.51 2750 |  UTRGV
2877  ADENA.WEBSTER             =  -2.74      307  |   -1.53 2810 |   -1.21 2695 |  -11.49 2316 |  South Carolina St.
2878  Candela Garcia-Escribano  =  -2.74      265  |   -2.80 3094 |   +0.06 1500 |  -19.49 2706 |  Stetson
2879  Chloe Gannon              =  -2.75      163  |   -1.04 2473 |   -1.72 2922 |  -23.73 2842 |  Southern Ind.
2880  Konstantina Mantziori     =  -2.75      189  |   -1.42 2753 |   -1.33 2759 |  -18.50 2670 |  Lindenwood


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Aaliyah Youngblood        =  -2.76      277  |   -0.31 1806 |   -2.44 3069 |   -3.14 1722 |  Indiana St.
2882  Olivia Borsutzki          =  -2.77      217  |   -2.30 3044 |   -0.46 2075 |  -23.58 2839 |  Merrimack
2883  Summer Davis              =  -2.78      259  |   -1.92 2961 |   -0.85 2437 |  -24.97 2894 |  Central Mich.
2884  Eli Clark                 =  -2.80      226  |   -1.35 2697 |   -1.46 2822 |  -19.20 2696 |  Le Moyne
2885  Kaylynn Janes             =  -2.81      134  |   -2.58 3078 |   -0.23 1836 |  -24.15 2864 |  UNI
2886  Jada Bates                =  -2.81      212  |   -1.37 2713 |   -1.45 2816 |  -18.90 2687 |  N.C. A&T
2887  Rylan Buschell            =  -2.83      197  |   -2.48 3068 |   -0.34 1968 |  -29.31 2991 |  Central Mich.
2888  Aaliyah Smith             =  -2.84      219  |   -0.71 2202 |   -2.13 3017 |  -24.35 2868 |  Northern Ariz.
2889  Lila Posthuma             =  -2.84      174  |   -1.28 2646 |   -1.57 2871 |  -12.13 2355 |  Bradley
2890  Kambili Nelson            =  -2.85      115  |   -1.57 2833 |   -1.28 2732 |  -29.94 3003 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Janessa Williams          =  -2.86      287  |   -1.52 2805 |   -1.34 2762 |  -16.32 2570 |  LIU
2892  Diamond Fields            =  -2.86      109  |   -1.72 2898 |   -1.14 2657 |  -15.88 2543 |  St. Bonaventure
2893  LeAire Nicks              =  -2.88      125  |   -2.15 3015 |   -0.72 2332 |  -25.70 2916 |  Norfolk St.
2894  Caroline Eaglin           =  -2.88      158  |   -1.84 2932 |   -1.04 2590 |  -26.46 2932 |  Northern Ky.
2895  Yasmyn Palmer             =  -2.89      221  |   -1.36 2708 |   -1.52 2850 |  -24.44 2876 |  Ark.-Pine Bluff
2896  Jaida Cameron             =  -2.89      163  |   -1.49 2791 |   -1.40 2788 |  -27.04 2948 |  UMES
2897  Noemi Arvai               =  -2.90      234  |   -1.38 2716 |   -1.53 2851 |  -23.73 2843 |  Long Beach St.
2898  Annika Corcoran           =  -2.90      151  |   -1.90 2957 |   -1.00 2557 |  -12.15 2359 |  Cleveland St.
2899  Praise Matthews           =  -2.91      108  |   -2.63 3082 |   -0.28 1896 |  -28.95 2985 |  Le Moyne
2900  Maria Kealy               =  -2.91      170  |   -0.60 2095 |   -2.31 3050 |  -16.48 2576 |  Quinnipiac


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Mikayla Taborn            =  -2.92      130  |   -1.90 2955 |   -1.02 2574 |  -22.89 2823 |  Campbell
2902  Anaja Hall                =  -2.92      105  |   -2.03 2982 |   -0.89 2475 |  -47.91 3112 |  Southern U.
2903  Kiyla Fowler              =  -2.92      171  |   -1.48 2786 |   -1.44 2815 |  -26.97 2947 |  Mount St. Mary's
2904  Olivia Hilliard           =  -2.92      126  |   -1.39 2731 |   -1.53 2852 |  -19.90 2732 |  East Carolina
2905  Aliza Murray              =  -2.92      150  |   -2.52 3071 |   -0.41 2018 |  -29.64 2997 |  UMES
2906  Katarina Veljovic         =  -2.93      216  |   -1.56 2825 |   -1.37 2775 |  -27.43 2958 |  Niagara
2907  Paris Locke               =  -2.93      200  |   -1.58 2836 |   -1.35 2769 |  -20.17 2738 |  N.C. A&T
2908  Lea Nadolny               =  -2.95      227  |   -2.66 3083 |   -0.29 1905 |  -16.18 2563 |  ULM
2909  Jasmine Felton            =  -2.95      334  |   -0.83 2310 |   -2.12 3014 |  -15.17 2515 |  Campbell
2910  Nseije Ortiz              =  -2.95      169  |   -1.30 2663 |   -1.65 2903 |  -22.72 2815 |  CSU Bakersfield


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Kayten Donley             =  -2.95      347  |   -0.95 2410 |   -2.00 2993 |  -21.20 2774 |  Oral Roberts
2912  Emerson Thompson          =  -2.95      215  |   -1.08 2499 |   -1.88 2962 |  -18.67 2674 |  Campbell
2913  Briana Young              =  -2.96      157  |   -1.73 2904 |   -1.22 2706 |  -16.11 2559 |  Buffalo
2914  Zoe Newland               =  -2.98      250  |   -1.02 2458 |   -1.96 2981 |  -22.58 2808 |  Southeast Mo. St.
2915  Lauren Nelson             =  -2.99      125  |   -1.32 2679 |   -1.67 2909 |  -35.44 3065 |  Alcorn
2916  Grace Okih                =  -3.00      122  |   -0.99 2436 |   -2.01 2994 |  -29.12 2988 |  Wright St.
2917  Payton Miller             =  -3.00      235  |   -1.64 2864 |   -1.36 2771 |  -25.77 2919 |  Northwestern St.
2918  Hana Abdel Aal            =  -3.01      144  |   -1.40 2736 |   -1.61 2887 |  -34.27 3057 |  Bellarmine
2919  Solene Jackson            =  -3.01      119  |   -2.36 3055 |   -0.64 2247 |  -22.21 2800 |  Jacksonville St.
2920  Mihjae Hayes              =  -3.01      284  |   -1.59 2843 |   -1.42 2802 |  -28.61 2978 |  Morgan St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Elena Bertrand            =  -3.01      153  |   -2.14 3010 |   -0.87 2455 |  -21.25 2775 |  Lipscomb
2922  Favour Anyaele            =  -3.01      182  |   -2.55 3076 |   -0.46 2071 |  -23.12 2828 |  Stetson
2923  Ella Pelletier            =  -3.01      268  |   -0.79 2271 |   -2.22 3035 |  -21.05 2771 |  Stonehill
2924  Jah'Nae Stevens           =  -3.02      100  |   -0.88 2354 |   -2.15 3019 |  -26.47 2933 |  Central Conn. St.
2925  Karrell Greene            =  -3.02       82  |   -1.40 2734 |   -1.62 2894 |  -35.72 3070 |  Alabama St.
2926  Somah Kamara              =  -3.03      307  |   -0.74 2231 |   -2.29 3044 |  -19.23 2697 |  Tennessee St.
2927  Sara Basaran              =  -3.04      232  |   -1.08 2504 |   -1.96 2980 |  -26.58 2936 |  Northern Ky.
2928  Sydney Postell            =  -3.05       81  |   -1.31 2668 |   -1.75 2933 |  -39.09 3085 |  Le Moyne
2929  Phoena Dadson             =  -3.06      111  |   -1.80 2924 |   -1.25 2723 |  -35.71 3068 |  Stonehill
2930  Stella Allison            =  -3.06      222  |   -2.19 3027 |   -0.87 2457 |  -28.53 2977 |  Northwestern St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Daniella Matus            =  -3.08      130  |   -1.13 2551 |   -1.94 2976 |  -20.52 2751 |  Delaware
2932  Ebere Egbirika            =  -3.08      138  |   -1.41 2750 |   -1.66 2907 |  -31.05 3018 |  Saint Peter's
2933  Marley Jeffers            =  -3.08      214  |   -2.62 3081 |   -0.46 2073 |  -28.82 2982 |  UMES
2934  Megan Sias                =  -3.09      185  |   -0.57 2065 |   -2.52 3072 |  -27.28 2954 |  Stonehill
2935  Talia Zurinskas           =  -3.09       93  |   -1.36 2707 |   -1.73 2927 |  -26.61 2939 |  Lafayette
2936  Kati Ollilainen           =  -3.11      275  |   -2.25 3033 |   -0.86 2443 |  -16.39 2574 |  Wyoming
2937  Hedda Hakanson            =  -3.12      121  |   -2.11 3001 |   -1.01 2564 |  -14.65 2490 |  UMass Lowell
2938  Nahia Esnaola             =  -3.12      132  |   -1.58 2838 |   -1.54 2855 |  -34.20 3054 |  Wagner
2939  Alecia Doyle              =  -3.12      216  |   -1.89 2950 |   -1.23 2712 |  -11.88 2341 |  NIU
2940  Valentina Vrcan           =  -3.13      228  |   -1.28 2648 |   -1.85 2955 |  -14.89 2500 |  Central Conn. St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Asha Walker               =  -3.13      101  |   -2.09 2995 |   -1.04 2594 |  -30.85 3016 |  A&M-Corpus Christi
2942  Blessing Teamer           =  -3.14      116  |   -1.89 2952 |   -1.25 2720 |  -27.26 2953 |  Little Rock
2943  Alana Shields             =  -3.14       87  |   -0.60 2096 |   -2.54 3075 |  -46.06 3110 |  Prairie View
2944  Nicole Willardson         =  -3.14      179  |   -1.57 2834 |   -1.57 2873 |   -9.25 2177 |  Weber St.
2945  Reese Roggenburk          =  -3.15      202  |   -1.99 2973 |   -1.16 2663 |  -24.74 2887 |  Stonehill
2946  Leah Bullard              =  -3.16      127  |   -2.12 3005 |   -1.04 2593 |  -30.87 3017 |  Northern Ariz.
2947  Lenora Nkangwen           =  -3.16      138  |   -1.60 2849 |   -1.56 2865 |  -34.75 3062 |  Mount St. Mary's
2948  Avery Kelley              =  -3.16      286  |   -1.20 2587 |   -1.96 2982 |  -21.00 2769 |  Evansville
2949  Ruzgar Christina Boyle    =  -3.17      113  |   -1.88 2947 |   -1.28 2736 |  -20.92 2766 |  Manhattan
2950  Natalie Huff              =  -3.17      217  |   -0.46 1969 |   -2.71 3095 |  -27.47 2960 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Amy Pateman               =  -3.17       98  |   -1.57 2829 |   -1.61 2889 |  -30.49 3014 |  UC Riverside
2952  Delaney Cooper            =  -3.18      138  |   -1.91 2958 |   -1.27 2730 |  -31.08 3019 |  Coppin St.
2953  CHASE.THOMAS              =  -3.18      313  |   -2.11 3002 |   -1.07 2606 |  -10.34 2237 |  South Carolina St.
2954  Sydney Huskey             =  -3.18       83  |   -1.45 2770 |   -1.73 2928 |  -41.35 3098 |  LIU
2955  Lihi Azouri               =  -3.19      169  |   -0.99 2435 |   -2.20 3030 |  -20.71 2757 |  Saint Mary's (CA)
2956  Raven LeXander            =  -3.19      149  |   -2.47 3064 |   -0.72 2331 |  -24.55 2879 |  Stetson
2957  Taylor Donaldson          =  -3.21      212  |   -1.42 2751 |   -1.79 2942 |  -19.80 2721 |  Wyoming
2958  Hannah Fields             =  -3.21      217  |   -2.47 3063 |   -0.74 2341 |  -26.65 2942 |  Houston Christian
2959  Jade Campbell             =  -3.21      130  |   -1.70 2888 |   -1.50 2838 |  -36.67 3076 |  Niagara
2960  Sophia Zufelt             =  -3.22      200  |   -1.31 2671 |   -1.91 2972 |  -20.56 2753 |  Utah Tech


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Maddy Tauro               =  -3.23       85  |   -2.14 3009 |   -1.09 2624 |  -45.55 3107 |  Cal Poly
2962  Grace Lanier              =  -3.23      296  |   -0.96 2416 |   -2.27 3042 |  -22.17 2799 |  Georgia St.
2963  Lamaria Estridge          =  -3.23      193  |   -0.62 2113 |   -2.61 3083 |  -24.09 2861 |  Saint Peter's
2964  Morgan Boyd               =  -3.23      140  |   -0.85 2332 |   -2.38 3057 |  -27.58 2963 |  McNeese
2965  Madison Holden            =  -3.24      245  |   -0.81 2299 |   -2.42 3065 |  -16.94 2593 |  Grambling
2966  Asia Wilson               =  -3.24      283  |   -1.64 2861 |   -1.60 2885 |  -12.37 2373 |  Buffalo
2967  Bailey Burns              =  -3.25      174  |   -2.68 3086 |   -0.57 2177 |  -41.21 3095 |  Texas Southern
2968  Cristen Carter            =  -3.25      191  |   -2.59 3079 |   -0.66 2267 |  -24.98 2896 |  Penn St.
2969  Mahogany Cottingham       =  -3.25      142  |   -3.06 3103 |   -0.20 1797 |  -31.47 3025 |  Delaware St.
2970  Laia Monclova             =  -3.25      281  |   -1.31 2670 |   -1.95 2977 |  -22.68 2813 |  Denver


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Sophia Priestley          =  -3.26      155  |   -2.09 2993 |   -1.17 2676 |  -31.89 3036 |  Wagner
2972  Jada Landers              =  -3.26      179  |   -2.50 3070 |   -0.76 2363 |  -35.54 3066 |  Texas Southern
2973  Jordan Jackson            =  -3.27      243  |   -1.05 2482 |   -2.22 3033 |  -24.74 2888 |  Houston Christian
2974  Gabrielle Edo             =  -3.28      190  |   -1.80 2923 |   -1.48 2829 |  -34.21 3056 |  LSU New Orleans
2975  Marianah Achol            =  -3.28      210  |   -2.09 2997 |   -1.19 2683 |  -39.39 3088 |  Texas Southern
2976  Avari Berry               =  -3.28      317  |   -1.41 2746 |   -1.87 2961 |  -17.26 2606 |  McNeese
2977  Laila Hankerson           =  -3.28      153  |   -2.33 3051 |   -0.95 2516 |  -17.59 2625 |  Colgate
2978  Lucia Chico Fernandez     =  -3.29       91  |   -1.31 2669 |   -1.98 2984 |  -41.64 3100 |  Long Beach St.
2979  Gaia Castelli             =  -3.31      224  |   -1.24 2614 |   -2.07 3005 |  -27.18 2949 |  Northern Ky.
2980  Telynn Lee-Rose           =  -3.32      259  |   -1.88 2948 |   -1.43 2805 |  -26.12 2929 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Annarose Tyre             =  -3.33      290  |   -0.53 2036 |   -2.80 3101 |  -17.55 2621 |  West Florida
2982  Tajenae Gooden            =  -3.34      238  |   -0.38 1887 |   -2.96 3108 |  -34.56 3060 |  LSU New Orleans
2983  Victoria Baker            =  -3.34      267  |   -1.03 2467 |   -2.31 3051 |  -23.40 2833 |  Denver
2984  Kristen Kelly             =  -3.34      254  |   -2.43 3058 |   -0.91 2495 |  -22.83 2821 |  Merrimack
2985  Payton Futch              =  -3.35      168  |   -2.11 3004 |   -1.23 2713 |  -21.84 2790 |  Little Rock
2986  Marina Artero             =  -3.35      302  |   -1.97 2971 |   -1.38 2776 |  -20.85 2761 |  Evansville
2987  LaNicia Parker            =  -3.36      237  |   -1.97 2970 |   -1.39 2785 |  -18.48 2668 |  UNC Asheville
2988  Krystal Haddock           =  -3.37      227  |   -2.10 3000 |   -1.26 2728 |  -22.37 2803 |  Presbyterian
2989  Vanessa Wimberly          =  -3.37      222  |   -1.67 2875 |   -1.70 2916 |  -22.41 2804 |  Alabama A&M
2990  Taziya Harris             =  -3.37      140  |   -1.12 2536 |   -2.26 3038 |  -28.63 2979 |  Alabama A&M


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Jadaya Branch             =  -3.38      248  |   -0.79 2269 |   -2.60 3082 |  -29.72 2998 |  LSU New Orleans
2992  Neta Mayshar              =  -3.39      111  |   -1.67 2874 |   -1.72 2923 |  -18.77 2677 |  Vermont
2993  Shania Nichols            =  -3.39      182  |   -1.57 2835 |   -1.81 2946 |  -18.69 2676 |  Kennesaw St.
2994  Lillian Merow             =  -3.39       94  |   -0.68 2169 |   -2.70 3093 |  -47.40 3111 |  Southeastern La.
2995  Sophia Ross               =  -3.40       96  |   -1.94 2965 |   -1.46 2821 |  -28.90 2984 |  UNC Asheville
2996  Karmen McDuffie           =  -3.40       92  |   -1.55 2819 |   -1.85 2958 |  -41.58 3099 |  Mount St. Mary's
2997  Erin Maguire              =  -3.41      121  |   -1.19 2584 |   -2.22 3031 |  -28.06 2970 |  UTRGV
2998  Dessirae Ulmer            =  -3.42       89  |   -1.07 2495 |   -2.35 3053 |  -42.85 3102 |  Cal Poly
2999  Breana Delaney            =  -3.42      215  |   -1.65 2865 |   -1.78 2940 |  -24.81 2891 |  Stonehill
3000  Joy Osigwe                =  -3.43      123  |   -1.15 2563 |   -2.28 3043 |  -25.44 2909 |  Fordham


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Nicora Patrick            =  -3.45      132  |   -1.98 2972 |   -1.47 2824 |  -22.42 2805 |  Central Conn. St.
3002  Makayla Legette           =  -3.49      249  |   -1.92 2962 |   -1.56 2870 |  -21.16 2772 |  Gardner-Webb
3003  Asia Keels                =  -3.51      172  |   -2.26 3036 |   -1.24 2718 |  -23.94 2856 |  Norfolk St.
3004  Leigha Acoff              =  -3.51      126  |   -1.69 2884 |   -1.82 2948 |  -37.14 3077 |  Bellarmine
3005  Yar Manyiel               =  -3.51      113  |   -2.44 3059 |   -1.07 2605 |  -33.90 3052 |  Southeast Mo. St.
3006  Iva Cholakoska            =  -3.52      213  |   -1.85 2939 |   -1.66 2908 |  -28.41 2975 |  Charleston So.
3007  Jordan Brooks             =  -3.53      158  |   -1.92 2963 |   -1.60 2886 |  -26.01 2925 |  Gardner-Webb
3008  Kailyn Berry              =  -3.54      196  |   -1.49 2792 |   -2.05 3000 |  -27.33 2956 |  Long Beach St.
3009  Jada Johnson              =  -3.55       78  |   -0.81 2295 |   -2.74 3099 |  -45.13 3106 |  Wagner
3010  Katie Leonard             =  -3.55      182  |   -1.26 2634 |   -2.29 3045 |  -18.35 2661 |  Cornell


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Chloe Crawford            =  -3.57      148  |   -1.87 2943 |   -1.70 2915 |  -37.31 3079 |  N.C. Central
3012  Dacarra Ward              =  -3.59      231  |   -1.47 2780 |   -2.12 3015 |  -25.28 2904 |  Southeast Mo. St.
3013  Kalise Hill               =  -3.60      226  |   -0.89 2363 |   -2.71 3094 |  -28.26 2974 |  UMES
3014  Erin Henry                =  -3.60      231  |   -2.25 3034 |   -1.35 2765 |  -18.48 2667 |  ULM
3015  Shaniyah McCarthy         =  -3.62      127  |   -1.17 2573 |   -2.44 3068 |  -32.75 3042 |  Florida A&M
3016  Taryn Thompson            =  -3.62      143  |   -2.30 3045 |   -1.32 2752 |  -27.50 2961 |  Gardner-Webb
3017  Maya McCorkle             =  -3.62      227  |   -2.74 3090 |   -0.88 2468 |  -27.41 2957 |  Delaware St.
3018  Kate Allard               =  -3.62      280  |   -0.65 2139 |   -2.97 3109 |  -13.59 2440 |  Boston U.
3019  Danaeja Romero- Ah Sam    =  -3.63      258  |   -1.89 2951 |   -1.74 2931 |  -26.91 2944 |  Georgia St.
3020  Corynne Hauser            =  -3.64      156  |   -1.10 2518 |   -2.54 3076 |  -18.67 2675 |  Kent St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Kennedy Coles             =  -3.64      188  |   -1.89 2953 |   -1.75 2934 |  -28.46 2976 |  Niagara
3022  Sophie Locatelli          =  -3.65      287  |   -3.08 3104 |   -0.57 2176 |  -19.69 2715 |  Stetson
3023  Keelie Kronberger         =  -3.65      231  |   -1.40 2738 |   -2.25 3037 |  -24.97 2895 |  Oral Roberts
3024  Aaliyah Baldwin           =  -3.65      253  |   -2.05 2985 |   -1.60 2884 |  -24.66 2882 |  Georgia St.
3025  Cadence Johnson           =  -3.68      144  |   -1.78 2918 |   -1.90 2967 |  -22.05 2795 |  UAlbany
3026  Gianna Ericksen           =  -3.68      203  |   -2.27 3038 |   -1.41 2793 |  -35.57 3067 |  LSU New Orleans
3027  DeAvion Wilson            =  -3.68      284  |   -1.15 2566 |   -2.52 3073 |  -34.47 3058 |  Texas Southern
3028  Kara Bartels              =  -3.68      188  |   -2.88 3096 |   -0.80 2395 |  -31.67 3032 |  Central Mich.
3029  Michaela Bogans           =  -3.69      245  |   -3.23 3108 |   -0.46 2074 |  -37.91 3082 |  Texas Southern
3030  Natalie Barnes            =  -3.70      159  |   -1.67 2873 |   -2.03 2998 |  -26.78 2943 |  Samford


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Jamie Kent                =  -3.72      249  |   -1.53 2808 |   -2.19 3026 |  -23.75 2848 |  Merrimack
3032  Gabby Sweeney             =  -3.73      174  |   -2.75 3092 |   -0.97 2533 |  -15.58 2530 |  Rider
3033  Janna Dauer               =  -3.74       91  |   -2.07 2992 |   -1.67 2913 |  -44.52 3105 |  Wagner
3034  Triniti Ralston           =  -3.77      138  |   -2.37 3056 |   -1.40 2789 |  -37.14 3078 |  Bellarmine
3035  Rosie Akot                =  -3.77      127  |   -2.70 3087 |   -1.08 2613 |  -35.82 3073 |  Long Beach St.
3036  Indiya Bowen              =  -3.79      281  |   -1.65 2866 |   -2.15 3020 |  -24.72 2886 |  Ark.-Pine Bluff
3037  Kaylie Carr               =  -3.80      117  |   -2.17 3021 |   -1.63 2898 |  -41.21 3094 |  Prairie View
3038  Molly Masingale           =  -3.81      287  |   -2.22 3032 |   -1.59 2878 |  -14.11 2459 |  Wofford
3039  Jayden Scott              =  -3.82      314  |   -1.25 2624 |   -2.57 3079 |  -21.02 2770 |  Evansville
3040  Laura Ring                =  -3.82      197  |   -1.28 2645 |   -2.55 3077 |  -16.07 2557 |  Manhattan


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Keona McGee               =  -3.83      255  |   -1.24 2611 |   -2.59 3081 |  -24.36 2871 |  Chicago St.
3042  Mackenzie Joseph          =  -3.84      116  |   -2.55 3075 |   -1.28 2735 |  -42.99 3103 |  LSU New Orleans
3043  Agatha Agba               =  -3.84      155  |   -1.84 2933 |   -2.00 2991 |  -34.72 3061 |  Wagner
3044  Maja Dilen                =  -3.84      171  |   -1.76 2911 |   -2.08 3007 |  -26.14 2930 |  Wright St.
3045  Aunyai' Deere             =  -3.86      231  |   -2.03 2983 |   -1.82 2949 |  -24.48 2877 |  Chicago St.
3046  Clara Glad                =  -3.89      323  |   -2.15 3013 |   -1.74 2932 |  -23.58 2838 |  Eastern Ill.
3047  Layla Mapp                =  -3.91       86  |   -1.88 2945 |   -2.03 2997 |  -46.04 3109 |  Wagner
3048  Nina Višnjevac            =  -3.93      170  |   -0.72 2209 |   -3.21 3116 |  -20.23 2742 |  American
3049  Mia Smith                 =  -3.93      136  |   -1.54 2815 |   -2.39 3059 |  -32.32 3039 |  Lipscomb
3050  Jazlyn Johnson            =  -3.94       84  |   -1.73 2903 |   -2.20 3029 |  -50.07 3117 |  Alcorn


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Abigail Shoff             =  -3.94      255  |   -2.16 3018 |   -1.78 2939 |  -19.70 2716 |  Saint Mary's (CA)
3052  Joi Williams              =  -3.96      226  |   -3.15 3107 |   -0.82 2412 |  -25.48 2910 |  Merrimack
3053  Kayla Lindsey             =  -3.96      214  |   -2.76 3093 |   -1.21 2696 |  -20.17 2739 |  ULM
3054  Chrishunti Walker         =  -4.00       88  |   -2.09 2996 |   -1.90 2969 |  -49.22 3114 |  Alcorn
3055  Ahmani Klabunde           =  -4.00      199  |   -1.30 2664 |   -2.70 3092 |  -21.76 2788 |  Queens (NC)
3056  Zaria Hurston             =  -4.01      193  |   -2.45 3061 |   -1.55 2862 |  -40.29 3089 |  Southern U.
3057  Izabella Asp              =  -4.03      147  |   -1.38 2721 |   -2.65 3086 |  -17.51 2617 |  UMass Lowell
3058  Zainab Olalekan           =  -4.04      143  |   -1.56 2827 |   -2.48 3071 |  -19.42 2704 |  UTEP
3059  Janai Jordan              =  -4.05      217  |   -2.22 3030 |   -1.83 2951 |  -22.49 2807 |  West Florida
3060  Nihoa Dunn                =  -4.05      268  |   -1.06 2486 |   -2.99 3110 |  -21.95 2793 |  Portland St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Sarah Hurley              =  -4.05      188  |   -1.10 2525 |   -2.95 3106 |  -15.29 2521 |  Cleveland St.
3062  Jacque Giron              =  -4.07       96  |   -2.47 3066 |   -1.59 2880 |  -49.34 3115 |  Prairie View
3063  Rylee Sagester            =  -4.07      251  |   -0.90 2378 |   -3.17 3115 |  -22.16 2798 |  Wright St.
3064  Mazzy O'Brien             =  -4.11      178  |   -2.91 3097 |   -1.20 2690 |  -28.68 2980 |  Chicago St.
3065  Amanda Baumgarte          =  -4.12      269  |   -2.22 3031 |   -1.90 2968 |  -13.91 2448 |  Manhattan
3066  Dzenifera Rieksta         =  -4.17      196  |   -2.06 2987 |   -2.12 3012 |  -31.71 3033 |  Northern Ky.
3067  Niah Rhodes               =  -4.18      203  |   -0.39 1896 |   -3.79 3119 |  -26.02 2926 |  Florida A&M
3068  Noelle Hubert             =  -4.20      253  |   -2.18 3026 |   -2.01 2995 |  -28.25 2973 |  Northern Ky.
3069  Jailenn Green             =  -4.21      209  |   -1.68 2880 |   -2.53 3074 |  -31.87 3035 |  Central Mich.
3070  Ja'la Douglas             =  -4.23      231  |   -1.79 2921 |   -2.44 3067 |  -30.33 3012 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Sierra Chambers           =  -4.23      257  |   -2.06 2988 |   -2.18 3024 |  -17.93 2641 |  Nevada
3072  Icesis Thomas             =  -4.26       78  |   -2.75 3091 |   -1.51 2843 |  -47.92 3113 |  Tennessee St.
3073  Genesis Schneeberg        =  -4.26      214  |   -2.07 2991 |   -2.20 3028 |  -23.14 2829 |  Campbell
3074  Skye Pepp                 =  -4.34      251  |   -2.67 3085 |   -1.67 2912 |  -28.11 2971 |  Delaware St.
3075  Coumba Keita              =  -4.35      129  |   -3.45 3114 |   -0.90 2482 |  -41.97 3101 |  Bellarmine
3076  Alisha Nunley             =  -4.37      186  |   -3.29 3111 |   -1.08 2616 |  -41.31 3097 |  Southern U.
3077  Kayce Hyman               =  -4.37      161  |   -2.32 3048 |   -2.05 3002 |  -37.56 3081 |  Bellarmine
3078  Jayla Cornelius           =  -4.45      235  |   -2.47 3065 |   -1.98 2985 |  -41.30 3096 |  Texas Southern
3079  Sydnei Marshall           =  -4.45      271  |   -1.81 2925 |   -2.65 3085 |  -30.05 3005 |  Mississippi Val.
3080  Micah Cooper              =  -4.48      211  |   -0.93 2401 |   -3.54 3117 |  -33.60 3048 |  Southeastern La.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Alivia Landy              =  -4.48      189  |   -3.99 3118 |   -0.49 2101 |  -33.29 3044 |  Wagner
3082  Alana Powell              =  -4.48      255  |   -2.26 3035 |   -2.22 3034 |  -29.47 2993 |  Mount St. Mary's
3083  Skylah Kemp               =  -4.49      214  |   -1.75 2906 |   -2.74 3098 |  -31.65 3031 |  Delaware St.
3084  Destinie Gordon           =  -4.53      276  |   -1.58 2837 |   -2.95 3107 |  -32.27 3038 |  LSU New Orleans
3085  Kaiden Kreinhagen         =  -4.57      324  |   -2.12 3006 |   -2.45 3070 |  -21.99 2794 |  Evansville
3086  Taylor Crawford           =  -4.57      110  |   -1.72 2896 |   -2.85 3102 |  -41.18 3093 |  Mississippi Val.
3087  Jahzara Leamon            =  -4.57      104  |   -2.18 3023 |   -2.39 3060 |  -49.84 3116 |  Morgan St.
3088  Shiriah Harris            =  -4.60      157  |   -2.71 3089 |   -1.89 2965 |  -30.00 3004 |  Gardner-Webb
3089  Violeta Rojas             =  -4.62      227  |   -2.95 3099 |   -1.67 2910 |  -31.54 3028 |  Niagara
3090  Bray'ana Miles            =  -4.63      320  |   -2.26 3037 |   -2.36 3054 |  -26.93 2945 |  Coppin St.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Zara Sestan               =  -4.66      313  |   -3.37 3112 |   -1.29 2738 |  -25.62 2915 |  Charleston So.
3092  Ixana Winters             =  -4.66      319  |   -2.31 3047 |   -2.35 3052 |  -27.30 2955 |  Mississippi Val.
3093  Eva Andrews               =  -4.68      222  |   -2.31 3046 |   -2.37 3055 |  -31.56 3029 |  Mount St. Mary's
3094  Valentina Saric           =  -4.74      233  |   -3.51 3115 |   -1.23 2711 |  -31.50 3027 |  Mount St. Mary's
3095  Alyssa Febres             =  -4.77      218  |   -2.11 3003 |   -2.66 3088 |  -26.95 2946 |  Presbyterian
3096  Lauren Cummings           =  -4.78      202  |   -2.17 3020 |   -2.61 3084 |  -33.63 3049 |  Charleston So.
3097  Becca Milon               =  -4.82      201  |   -2.14 3011 |   -2.68 3091 |  -33.93 3053 |  Northwestern St.
3098  Jada Morgan               =  -4.84      116  |   -2.70 3088 |   -2.13 3016 |  -46.00 3108 |  Alcorn
3099  Courtney Swider           =  -4.89      176  |   -2.33 3052 |   -2.56 3078 |  -25.76 2917 |  Wofford
3100  Shrouq Amer               =  -4.90      297  |   -2.18 3025 |   -2.71 3096 |  -31.39 3023 |  N.C. Central


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Jillian Dingler           =  -4.90      302  |   -3.25 3109 |   -1.65 2906 |  -18.09 2650 |  Central Conn. St.
3102  Sierra Patricio           =  -4.95      222  |   -2.88 3095 |   -2.07 3004 |  -30.18 3010 |  Saint Peter's
3103  Sami Mancini              =  -5.03      202  |   -2.30 3043 |   -2.74 3097 |  -33.34 3045 |  Utah St.
3104  Jalyn Moore               =  -5.05      300  |   -2.48 3067 |   -2.57 3080 |  -27.61 2965 |  Niagara
3105  Kenya Ramsey              =  -5.09      104  |   -2.95 3100 |   -2.14 3018 |  -55.55 3119 |  Morgan St.
3106  Rhian Comery              =  -5.13      283  |   -1.38 2722 |   -3.74 3118 |  -33.59 3046 |  LSU New Orleans
3107  Saray White               =  -5.19      153  |   -2.09 2994 |   -3.10 3111 |  -27.94 2969 |  CSUN
3108  Victoria Morris           =  -5.20      353  |   -2.94 3098 |   -2.26 3039 |  -30.28 3011 |  N.C. Central
3109  Sophia Edwin              =  -5.23      309  |   -2.56 3077 |   -2.67 3089 |  -31.96 3037 |  LSU New Orleans
3110  Bryana Block              =  -5.27      325  |   -3.26 3110 |   -2.01 2996 |  -28.73 2981 |  Mississippi Val.


2026-27 Women's D-I (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Sofia Ekh                 =  -5.44      317  |   -2.66 3084 |   -2.78 3100 |  -27.59 2964 |  Charleston So.
3112  Chardae Rumph             =  -5.76      133  |   -3.10 3106 |   -2.65 3087 |  -50.99 3118 |  Morgan St.
3113  Mia Carter                =  -5.81      217  |   -3.41 3113 |   -2.40 3064 |  -31.39 3024 |  Chicago St.
3114  Eboni Clay                =  -5.98      279  |   -4.14 3119 |   -1.84 2953 |  -35.71 3069 |  N.C. Central
3115  Marisa Gant               =  -6.00      228  |   -3.09 3105 |   -2.90 3105 |  -32.38 3040 |  Chicago St.
3116  Grace Strickland          =  -6.04      232  |   -3.64 3116 |   -2.40 3062 |  -43.78 3104 |  Texas Southern
3117  Jisca Bila                =  -6.12      193  |   -3.02 3101 |   -3.10 3112 |  -40.63 3091 |  Niagara
3118  Joyce Mulumba             =  -6.17      188  |   -3.03 3102 |   -3.14 3114 |  -40.48 3090 |  Mississippi Val.
3119  Lana Beslic               =  -7.10      208  |   -3.96 3117 |   -3.14 3113 |  -40.97 3092 |  Wagner
```
