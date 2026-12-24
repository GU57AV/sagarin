# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-23. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 23 Wednesday, 451 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 191+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.4 points
per 48 minutes; pace = 97.7 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.97      922  |   +2.17   26 |   +4.81    1 |  +20.31    1 |  SAS
   2  De'Aaron Fox              =  +4.96      653  |   +2.80    9 |   +2.16   15 |  +19.28    2 |  SAS
   3  Stephen Curry             =  +4.65      481  |   +1.60   45 |   +3.04    7 |  +11.50   17 |  GSW
   4  Zach Edey                 =  +4.57      536  |   +0.57  116 |   +4.00    3 |  +16.16    3 |  MEM
   5  Dyson Daniels             =  +4.54      939  |   +0.02  179 |   +4.53    2 |   +8.18   43 |  ATL
   6  Derrick White             =  +4.46      858  |   +2.82    8 |   +1.64   25 |  +14.03   10 |  BOS
   7  Luka Dončić               =  +4.44      897  |   +3.84    1 |   +0.60  100 |  +10.33   23 |  LAL
   8  Alex Caruso               =  +4.28      429  |   +1.13   71 |   +3.15    5 |  +14.30    8 |  OKC
   9  Cooper Flagg              =  +4.18      983  |   +2.31   20 |   +1.87   18 |   +7.45   47 |  DAL
  10  Landry Shamet             =  +3.91      768  |   +1.48   51 |   +2.43   11 |   +8.84   37 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Dylan Harper              =  +3.76      765  |   +1.76   39 |   +2.00   17 |  +15.54    4 |  SAS
  12  Cam Spencer               =  +3.69      838  |   +2.48   16 |   +1.20   45 |  +10.73   19 |  MEM
  13  Klay Thompson             =  +3.61      720  |   +3.07    4 |   +0.54  108 |   +9.73   29 |  MIA
  14  Walker Kessler            =  +3.56      923  |   +2.74   12 |   +0.82   79 |   +9.94   28 |  LAL
  15  Alperen Sengun            =  +3.56      895  |   +2.75   10 |   +0.81   80 |  +13.24   11 |  HOU
  16  Paul George               =  +3.46      733  |   +2.55   15 |   +0.91   68 |  +14.43    6 |  BOS
  17  Karl-Anthony Towns        =  +3.37      925  |   +3.54    2 |   -0.17  191 |   +6.94   50 |  NYK
  18  Sam Hauser                =  +3.33      632  |   +2.57   14 |   +0.77   83 |  +14.08    9 |  BOS
  19  Deni Avdija               =  +3.27      941  |   +2.94    6 |   +0.33  127 |   +6.37   58 |  POR
  20  Fred VanVleet             =  +3.25      737  |   +2.91    7 |   +0.34  125 |  +14.41    7 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Neemias Queta             =  +3.25      636  |   +0.98   81 |   +2.27   12 |  +15.38    5 |  BOS
  22  Kevin Durant              =  +3.22      996  |   +2.15   27 |   +1.07   55 |  +12.44   13 |  HOU
  23  Stephon Castle            =  +3.08      977  |   +2.20   22 |   +0.88   71 |  +13.22   12 |  SAS
  24  LaMelo Ball               =  +3.05      715  |   +0.84   96 |   +2.21   14 |  +10.48   21 |  MIN
  25  Damian Lillard            =  +3.04      540  |   +1.75   40 |   +1.28   39 |   +9.29   34 |  POR
  26  Paul Reed                 =  +2.99      585  |   +1.17   68 |   +1.82   20 |   +9.41   33 |  DET
  27  Andrew Nembhard           =  +2.98      845  |   +2.02   34 |   +0.96   65 |   +5.80   64 |  IND
  28  Jaden McDaniels           =  +2.82     1032  |   +1.81   37 |   +1.01   60 |   +8.66   38 |  MIN
  29  Jabari Smith Jr.          =  +2.67      914  |   +2.20   23 |   +0.47  113 |  +11.51   16 |  HOU
  30  Jamal Murray              =  +2.66      963  |   +2.45   17 |   +0.21  144 |   +6.40   57 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jordan Goodwin            =  +2.60      555  |   +2.06   32 |   +0.55  107 |   +6.36   59 |  PHX
  32  Austin Reaves             =  +2.59      861  |   +2.30   21 |   +0.29  133 |   +8.04   44 |  LAL
  33  Jayson Tatum              =  +2.53      951  |   +1.10   73 |   +1.44   34 |  +10.05   26 |  BOS
  34  Baylor Scheierman         =  +2.52      576  |   -0.57  243 |   +3.09    6 |  +11.68   14 |  BOS
  35  Giannis Antetokounmpo     =  +2.51      895  |   +1.61   44 |   +0.90   69 |   +6.46   56 |  MIA
  36  Day'Ron Sharpe            =  +2.44      747  |   +1.65   43 |   +0.79   81 |   +2.09  120 |  BKN
  37  Nikola Jokić              =  +2.33     1006  |   +0.84   95 |   +1.49   30 |   +5.57   68 |  DEN
  38  Jrue Holiday              =  +2.29      716  |   +2.04   33 |   +0.25  138 |   +5.77   65 |  POR
  39  Patrick Williams          =  +2.27      441  |   +1.19   66 |   +1.08   54 |   +6.68   53 |  CHI
  40  Daniss Jenkins            =  +2.25      940  |   +1.75   41 |   +0.50  111 |   +4.99   77 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Donovan Clingan           =  +2.23      826  |   +1.37   55 |   +0.86   75 |   +5.38   71 |  POR
  42  Brandin Podziemski        =  +2.23      932  |   +1.58   47 |   +0.65   95 |   +1.59  131 |  GSW
  43  Ausar Thompson            =  +2.21      863  |   +1.55   48 |   +0.65   94 |   +5.35   73 |  DET
  44  Joan Beringer             =  +2.18      439  |   +2.13   28 |   +0.06  165 |   +9.99   27 |  MIN
  45  Nic Claxton               =  +2.03      431  |   +0.75   98 |   +1.28   40 |   +5.43   69 |  CHI
  46  Sam Merrill               =  +2.01      627  |   +0.96   82 |   +1.05   57 |   +3.25   99 |  CLE
  47  VJ Edgecombe              =  +1.93      992  |   +1.23   64 |   +0.69   90 |   +1.15  139 |  PHI
  48  Cedric Coward             =  +1.92      914  |   +2.35   18 |   -0.43  219 |   +7.52   46 |  MEM
  49  Zuby Ejiofor              =  +1.92      356  |   +0.68  106 |   +1.24   43 |  +11.08   18 |  ATL
  50  Ajay Mitchell             =  +1.91      722  |   +0.70  104 |   +1.21   44 |   +5.13   76 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Cameron Johnson           =  +1.88      688  |   +2.08   30 |   -0.20  197 |   +5.90   60 |  DEN
  52  Gary Payton II            =  +1.80      392  |   +0.24  153 |   +1.56   27 |   +6.50   55 |  GSW
  53  Corey Kispert             =  +1.78      374  |   +1.08   74 |   +0.70   89 |  +10.47   22 |  ATL
  54  Ryan Dunn                 =  +1.77      492  |   +0.07  170 |   +1.69   24 |   +4.33   86 |  PHX
  55  Jahmai Mashack            =  +1.76      219  |   +0.38  132 |   +1.38   35 |  +10.24   24 |  MEM
  56  Onyeka Okongwu            =  +1.75      885  |   +1.02   77 |   +0.73   87 |   +3.97   92 |  ATL
  57  Herbert Jones             =  +1.73      710  |   -1.66  318 |   +3.38    4 |   -0.05  164 |  NOP
  58  Bennett Stirtz            =  +1.71      618  |   +0.73  102 |   +0.98   63 |   +5.33   74 |  OKC
  59  Daniel Gafford            =  +1.68      714  |   +2.75   11 |   -1.07  281 |   +5.30   75 |  DAL
  60  Santi Aldama              =  +1.67      340  |   +2.07   31 |   -0.40  211 |   +8.55   40 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Franz Wagner              =  +1.64      818  |   +0.61  112 |   +1.03   58 |   +2.81  109 |  ORL
  62  Shai Gilgeous-Alexander   =  +1.63      999  |   +3.12    3 |   -1.49  308 |   +3.94   94 |  OKC
  63  Zion Williamson           =  +1.60      944  |   +2.34   19 |   -0.73  243 |   -2.13  203 |  NOP
  64  Bobby Portis Jr.          =  +1.60      549  |   +0.32  142 |   +1.29   38 |   +4.56   84 |  MIA
  65  Christian Braun           =  +1.58      862  |   +1.27   60 |   +0.31  129 |   +5.82   62 |  DEN
  66  Duncan Robinson           =  +1.55      687  |   +2.19   24 |   -0.63  236 |   +4.74   80 |  DET
  67  Scottie Barnes            =  +1.54      699  |   +0.43  128 |   +1.10   51 |   +1.72  130 |  TOR
  68  Kyrie Irving              =  +1.51      615  |   +1.29   57 |   +0.21  143 |   +3.95   93 |  DAL
  69  Collin Gillespie          =  +1.49      642  |   +1.29   58 |   +0.20  146 |   +3.24  100 |  PHX
  70  Gui Santos                =  +1.49      562  |   +2.66   13 |   -1.17  290 |   +2.72  110 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Devin Vassell             =  +1.46      915  |   -0.04  184 |   +1.50   29 |  +11.54   15 |  SAS
  72  Ayo Dosunmu               =  +1.43     1028  |   -0.68  253 |   +2.11   16 |   +6.93   51 |  MIN
  73  Trey Lyles                =  +1.37      634  |   +1.19   67 |   +0.18  150 |   +7.68   45 |  MIN
  74  Ace Bailey                =  +1.37      951  |   +1.12   72 |   +0.24  140 |   -4.09  235 |  UTA
  75  Josh Green                =  +1.35      397  |   +0.32  141 |   +1.03   59 |   -0.72  177 |  UTA
  76  Goga Bitadze              =  +1.34      473  |   +0.49  123 |   +0.86   76 |   +4.69   81 |  ORL
  77  Toumani Camara            =  +1.34      964  |   +0.04  176 |   +1.30   37 |   +4.01   91 |  POR
  78  Ryan Kalkbrenner          =  +1.31      517  |   +1.84   36 |   -0.53  228 |   +1.96  124 |  CHA
  79  Reed Sheppard             =  +1.31      525  |   +0.95   86 |   +0.36  123 |  +10.05   25 |  HOU
  80  Davion Mitchell           =  +1.30     1019  |   +2.08   29 |   -0.79  250 |   +3.48   97 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Trendon Watford           =  +1.29      313  |   -1.44  306 |   +2.72    9 |   +1.93  125 |  NOP
  82  Luke Kennard              =  +1.26      406  |   +1.06   76 |   +0.20  145 |   +4.61   83 |  PHX
  83  Tyrese Haliburton         =  +1.24      214  |   +0.63  111 |   +0.61   99 |  +10.64   20 |  IND
  84  Jakob Poeltl              =  +1.22      647  |   +1.20   65 |   +0.02  168 |   +1.18  137 |  TOR
  85  Isaiah Hartenstein        =  +1.21      763  |   +1.38   54 |   -0.16  187 |   +3.23  101 |  OKC
  86  Derrick Jones Jr.         =  +1.20      729  |   -1.07  282 |   +2.27   13 |   -3.55  224 |  DEN
  87  Allen Graves              =  +1.15      615  |   +1.00   78 |   +0.15  156 |   +1.09  142 |  TOR
  88  Tari Eason                =  +1.14      726  |   +0.30  144 |   +0.84   78 |   +9.45   32 |  HOU
  89  Desmond Bane              =  +1.12      957  |   +0.96   84 |   +0.16  152 |   +2.28  118 |  ORL
  90  Jerami Grant              =  +1.12      482  |   +2.18   25 |   -1.06  280 |   +9.08   36 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Gradey Dick               =  +1.06      331  |   -0.03  183 |   +1.09   53 |   +0.65  151 |  LAC
  92  Kris Murray               =  +1.05      558  |   -1.54  313 |   +2.58   10 |   +8.30   42 |  MEM
  93  Olivier-Maxence Prosper   =  +1.04      246  |   +0.38  131 |   +0.66   93 |   +9.54   30 |  MEM
  94  Josh Hart                 =  +1.01      796  |   -0.17  200 |   +1.18   47 |   +2.86  108 |  NYK
  95  Noa Essengue              =  +1.00      352  |   +1.29   59 |   -0.29  204 |   +4.03   89 |  CHI
  96  Jonathan Kuminga          =  +1.00      966  |   +0.00  181 |   +1.00   61 |   +6.52   54 |  MIN
  97  Alex Sarr                 =  +1.00      796  |   -0.84  263 |   +1.84   19 |   -2.75  212 |  WAS
  98  Aaron Wiggins             =  +1.00      670  |   -0.49  234 |   +1.48   31 |   +4.02   90 |  ATL
  99  Jalen Suggs               =  +0.99      606  |   -0.07  185 |   +1.06   56 |   +3.10  104 |  ORL
 100  Keldon Johnson            =  +0.97      582  |   +0.56  117 |   +0.42  119 |   +8.59   39 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Jaylen Clark              =  +0.96      217  |   +0.07  173 |   +0.89   70 |   +9.46   31 |  MIN
 102  Quentin Grimes            =  +0.96      812  |   -0.30  213 |   +1.26   42 |   +5.63   66 |  LAL
 103  Pete Nance                =  +0.94      325  |   +1.60   46 |   -0.66  240 |   -4.04  234 |  MIL
 104  LeBron James              =  +0.93      756  |   +0.73  103 |   +0.20  147 |   +0.54  154 |  PHI
 105  Danny Wolf                =  +0.93      598  |   +0.38  133 |   +0.55  106 |   -0.07  165 |  BKN
 106  Pascal Siakam             =  +0.92      911  |   +0.53  118 |   +0.39  121 |   +2.62  112 |  IND
 107  Joel Embiid               =  +0.89      668  |   +0.12  165 |   +0.77   84 |   +1.17  138 |  PHI
 108  Marcus Smart              =  +0.87      541  |   -0.71  255 |   +1.58   26 |   +9.08   35 |  HOU
 109  Taylor Hendricks          =  +0.83      470  |   +0.99   79 |   -0.16  188 |   +5.38   72 |  MEM
 110  Kris Dunn                 =  +0.82      651  |   -0.37  221 |   +1.20   46 |   -2.59  210 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Jalen Slawson             =  +0.81      388  |   +0.68  105 |   +0.13  159 |   +3.03  105 |  IND
 112  Javonte Green             =  +0.81      442  |   -0.45  229 |   +1.26   41 |   +4.88   79 |  DET
 113  Tre Jones                 =  +0.81      610  |   -0.73  259 |   +1.54   28 |   +0.91  145 |  CHI
 114  Isaiah Joe                =  +0.78      500  |   +1.55   49 |   -0.77  248 |   +3.46   98 |  DET
 115  Morez Johnson Jr.         =  +0.75      551  |   -0.35  219 |   +1.10   52 |   +3.50   96 |  DAL
 116  Julian Strawther          =  +0.68      214  |   +0.36  136 |   +0.32  128 |   +2.65  111 |  DEN
 117  Alijah Martin             =  +0.67      383  |   -0.26  209 |   +0.93   67 |   +0.80  149 |  TOR
 118  Buddy Hield               =  +0.65      539  |   +0.52  119 |   +0.13  160 |   -0.01  163 |  CHI
 119  Bryce McGowens            =  +0.64      278  |   +0.19  159 |   +0.45  115 |   -1.12  185 |  NOP
 120  Larry Nance Jr.           =  +0.64      328  |   -0.54  239 |   +1.18   48 |   +4.35   85 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Nickeil Alexander-Walker  =  +0.63      924  |   +0.47  124 |   +0.16  153 |   +1.80  127 |  ATL
 122  Matisse Thybulle          =  +0.61      673  |   +0.20  157 |   +0.41  120 |   +7.32   48 |  LAL
 123  Mo Bamba                  =  +0.60      341  |   +0.34  138 |   +0.26  136 |   -1.95  200 |  UTA
 124  Jordan Hawkins            =  +0.59      249  |   +0.96   85 |   -0.37  209 |   +2.53  115 |  CHI
 125  Craig Porter Jr.          =  +0.55      271  |   +0.24  152 |   +0.31  130 |   +2.29  117 |  CLE
 126  Kyle Filipowski           =  +0.53      204  |   +0.16  162 |   +0.37  122 |   +1.24  134 |  UTA
 127  Naz Reid                  =  +0.53      964  |   -0.23  205 |   +0.77   86 |   -2.35  206 |  CHA
 128  Coby White                =  +0.52      536  |   +1.66   42 |   -1.14  289 |   -2.10  202 |  CHA
 129  Kelly Oubre Jr.           =  +0.51      735  |   +1.42   53 |   -0.91  268 |   +3.02  106 |  IND
 130  Jarrett Allen             =  +0.50      786  |   +0.65  108 |   -0.16  186 |   -0.38  170 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Cade Cunningham           =  +0.46      524  |   +0.30  146 |   +0.16  154 |   +2.86  107 |  DET
 132  Jusuf Nurkić              =  +0.45      253  |   +1.14   70 |   -0.69  241 |   -1.87  197 |  UTA
 133  Jamison Battle            =  +0.45      552  |   +0.21  156 |   +0.24  141 |   +0.53  155 |  TOR
 134  Mikel Brown Jr.           =  +0.43      670  |   -0.44  227 |   +0.87   72 |   -1.99  201 |  BKN
 135  Zach Collins              =  +0.42      208  |   +0.50  122 |   -0.07  176 |   -0.33  169 |  CHI
 136  Ty Jerome                 =  +0.42      554  |   -0.34  218 |   +0.77   85 |   +4.31   88 |  MEM
 137  Jake LaRavia              =  +0.38      768  |   -0.34  217 |   +0.72   88 |   +5.40   70 |  LAL
 138  Thomas Bryant             =  +0.36      320  |   +0.87   93 |   -0.51  226 |   +0.03  162 |  CLE
 139  Cameron Boozer            =  +0.34      533  |   +1.46   52 |   -1.12  284 |   +5.84   61 |  MEM
 140  Scotty Pippen Jr.         =  +0.33      208  |   -1.11  285 |   +1.44   33 |   +4.88   78 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Bam Adebayo               =  +0.32      998  |   +1.16   69 |   -0.84  255 |   +2.44  116 |  MIA
 142  Tristan da Silva          =  +0.31      821  |   +0.73  101 |   -0.42  216 |   +0.64  153 |  ORL
 143  Dennis Schröder           =  +0.29      435  |   -0.57  241 |   +0.86   74 |   -0.97  179 |  CHA
 144  Grant Williams            =  +0.27      327  |   +0.87   92 |   -0.60  235 |   -0.41  172 |  CHA
 145  Isaiah Collier            =  +0.27      314  |   -0.73  258 |   +1.00   62 |   -2.68  211 |  UTA
 146  Dillon Brooks             =  +0.27      787  |   +1.24   63 |   -0.98  275 |   -3.88  229 |  PHX
 147  Caleb Martin              =  +0.25      516  |   +1.79   38 |   -1.54  312 |   +4.64   82 |  DAL
 148  Dean Wade                 =  +0.24      468  |   +0.79   97 |   -0.55  232 |   -0.45  174 |  PHI
 149  Amen Thompson             =  +0.23      940  |   +0.51  121 |   -0.28  201 |   +8.31   41 |  HOU
 150  Tyler Kolek               =  +0.16      318  |   +0.30  147 |   -0.14  182 |   +4.31   87 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Svi Mykhailiuk            =  +0.16      526  |   +0.30  143 |   -0.14  184 |   -4.01  232 |  UTA
 152  Josh Dix                  =  +0.13      217  |   -0.46  231 |   +0.59  102 |   +0.65  152 |  OKC
 153  Jevon Carter              =  +0.13      305  |   -0.14  193 |   +0.27  135 |   +2.59  113 |  ORL
 154  Kyle Kuzma                =  +0.11      726  |   -0.57  242 |   +0.69   91 |   -7.68  287 |  MIL
 155  James Harden              =  +0.11      983  |   -0.17  199 |   +0.28  134 |   -1.33  189 |  CLE
 156  Luka Garza                =  +0.11      362  |   +0.98   80 |   -0.87  261 |   +5.81   63 |  BOS
 157  Collin Murray-Boyles      =  +0.11      589  |   +1.30   56 |   -1.20  292 |   -1.53  190 |  TOR
 158  Brook Lopez               =  +0.10      694  |   -0.85  264 |   +0.95   66 |   -4.87  249 |  LAC
 159  Miles Bridges             =  +0.10      892  |   +0.67  107 |   -0.57  233 |   -3.57  225 |  PHX
 160  Julius Randle             =  +0.08     1017  |   +0.74  100 |   -0.66  239 |   -2.78  213 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  OG Anunoby                =  +0.07      803  |   -0.19  202 |   +0.26  137 |   +2.04  121 |  NYK
 162  Ja'Kobe Walter            =  +0.06      932  |   +0.90   91 |   -0.83  254 |   -1.79  194 |  TOR
 163  Obi Toppin                =  +0.03      548  |   +0.20  158 |   -0.16  189 |   +1.55  132 |  IND
 164  Ivica Zubac               =  +0.02      650  |   +0.47  126 |   -0.45  221 |   +0.94  144 |  IND
 165  Nikola Jović              =  +0.01      316  |   +0.00  180 |   +0.01  169 |   +1.09  141 |  MIA
 166  Khaman Maluach            =  -0.01      604  |   +0.91   90 |   -0.91  269 |   -1.87  196 |  PHX
 167  Tidjane Salaün            =  -0.01      332  |   +0.14  164 |   -0.14  185 |   -2.33  205 |  CHA
 168  Trae Young                =  -0.01     1055  |   -0.14  194 |   +0.13  161 |   -4.93  251 |  WAS
 169  Kenrich Williams          =  -0.01      696  |   -0.58  244 |   +0.57  104 |   +1.90  126 |  OKC
 170  Christian Anderson        =  -0.02      462  |   -0.14  195 |   +0.12  162 |   -1.79  195 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Wendell Carter Jr.        =  -0.02      883  |   -0.08  186 |   +0.05  166 |   +0.65  150 |  ORL
 172  Scoot Henderson           =  -0.06      773  |   -1.81  323 |   +1.75   21 |   +1.13  140 |  POR
 173  Daeqwon Plowden           =  -0.06      198  |   +0.11  166 |   -0.18  193 |   -6.94  274 |  SAC
 174  Peyton Watson             =  -0.06      702  |   -0.22  203 |   +0.16  155 |   -1.00  182 |  CLE
 175  Charles Bassey            =  -0.07      520  |   -0.85  265 |   +0.78   82 |   -0.83  178 |  GSW
 176  Rudy Gobert               =  -0.07      896  |   -1.51  309 |   +1.44   32 |   +5.61   67 |  MIN
 177  Norman Powell             =  -0.08      585  |   -0.18  201 |   +0.10  163 |   -5.87  263 |  CHI
 178  T.J. McConnell            =  -0.08      245  |   +0.15  163 |   -0.23  198 |   +0.52  156 |  IND
 179  Kobe Sanders              =  -0.11      544  |   +0.44  127 |   -0.55  231 |   -4.96  252 |  LAC
 180  Braden Smith              =  -0.16      243  |   -1.29  297 |   +1.13   50 |   -3.29  221 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Zaccharie Risacher        =  -0.17      718  |   -1.02  281 |   +0.85   77 |   +1.20  136 |  DAL
 182  Dylan Cardwell            =  -0.17      239  |   -0.73  260 |   +0.56  105 |   -6.66  270 |  SAC
 183  Donovan Mitchell          =  -0.18     1019  |   +1.98   35 |   -2.16  332 |   -1.59  191 |  CLE
 184  Adem Bona                 =  -0.20      320  |   -0.43  226 |   +0.23  142 |   -3.99  230 |  PHI
 185  De'Anthony Melton         =  -0.21      558  |   +1.25   62 |   -1.45  305 |   -2.39  207 |  GSW
 186  Isaiah Jackson            =  -0.25      418  |   +1.06   75 |   -1.31  296 |   -7.04  275 |  LAC
 187  Luguentz Dort             =  -0.26      692  |   +0.39  130 |   -0.65  237 |   +0.86  148 |  ATL
 188  Jaylen Brown              =  -0.26      620  |   -0.89  269 |   +0.62   97 |   -0.62  176 |  PHI
 189  P.J. Washington           =  -0.26      672  |   -0.51  237 |   +0.25  139 |   -0.22  168 |  DAL
 190  Jordan Walsh              =  -0.30      431  |   -0.29  212 |   -0.01  171 |   +7.30   49 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Jaylon Tyson              =  -0.32      385  |   +0.09  168 |   -0.41  214 |   -2.82  214 |  CLE
 192  Kyshawn George            =  -0.35     1047  |   +0.94   88 |   -1.30  295 |   -4.97  253 |  WAS
 193  Jay Huff                  =  -0.36      317  |   -1.34  301 |   +0.97   64 |   -0.98  181 |  IND
 194  Karlo Matković            =  -0.37      320  |   -0.67  252 |   +0.30  131 |   -4.72  246 |  NOP
 195  Kevin Huerter             =  -0.37      781  |   -2.09  332 |   +1.71   22 |   +0.88  146 |  DET
 196  Ryan Rollins              =  -0.38      791  |   -0.99  279 |   +0.61   98 |   -8.22  293 |  MIL
 197  Trey Murphy III           =  -0.40      702  |   +0.04  177 |   -0.44  220 |   -4.74  247 |  BKN
 198  Ja Morant                 =  -0.41      417  |   +0.19  160 |   -0.59  234 |   +0.31  159 |  POR
 199  Anthony Davis             =  -0.43      900  |   +0.57  115 |   -1.00  277 |   -5.42  258 |  WAS
 200  Georges Niang             =  -0.43      536  |   -0.34  216 |   -0.09  178 |   -1.03  183 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Emanuel Sharp             =  -0.43      498  |   -0.96  276 |   +0.53  109 |   -8.63  296 |  SAC
 202  Terrence Shannon Jr       =  -0.46      568  |   +0.33  140 |   -0.79  251 |   +3.81   95 |  MIN
 203  Aday Mara                 =  -0.49      607  |   +0.36  135 |   -0.85  257 |   +0.87  147 |  OKC
 204  Gary Trent Jr.            =  -0.49      201  |   -0.39  222 |   -0.10  180 |   -8.71  297 |  MIL
 205  Max Christie              =  -0.50      439  |   -0.33  214 |   -0.17  192 |   -0.44  173 |  DAL
 206  CJ McCollum               =  -0.51      369  |   -0.23  204 |   -0.28  203 |   +1.99  123 |  ATL
 207  Brandon Ingram            =  -0.52      387  |   -0.94  274 |   +0.42  118 |   -8.78  298 |  LAC
 208  Ryan Conwell              =  -0.54      553  |   -0.40  223 |   -0.13  181 |   +0.38  157 |  MIA
 209  Robert Williams III       =  -0.56      393  |   +0.58  114 |   -1.14  285 |   -2.20  204 |  POR
 210  Rui Hachimura             =  -0.56      738  |   +0.18  161 |   -0.74  244 |   -5.93  264 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Jabari Walker             =  -0.59      361  |   -0.62  248 |   +0.03  167 |   -4.33  240 |  PHI
 212  Jaylen Wells              =  -0.60      807  |   -1.90  327 |   +1.30   36 |   +3.13  103 |  MEM
 213  Aaron Gordon              =  -0.60      703  |   +0.30  145 |   -0.90  263 |   +2.03  122 |  LAC
 214  Keon Ellis                =  -0.60      526  |   -1.11  286 |   +0.51  110 |   -4.71  245 |  BKN
 215  Quenton Jackson           =  -0.61      441  |   -0.90  270 |   +0.29  132 |   -1.17  186 |  IND
 216  Brandon Miller            =  -0.63      855  |   +0.40  129 |   -1.03  278 |   -3.79  228 |  CHA
 217  Marcus Sasser             =  -0.63      194  |   -0.16  197 |   -0.47  222 |   -5.13  254 |  DAL
 218  Meleek Thomas             =  -0.63      570  |   +1.27   61 |   -1.90  326 |   -2.43  208 |  CLE
 219  Evan Mobley               =  -0.63      650  |   +0.07  171 |   -0.71  242 |   -2.52  209 |  CLE
 220  Keyonte George            =  -0.64     1022  |   +0.23  154 |   -0.87  260 |   -6.55  268 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jordan McLaughlin         =  -0.69      263  |   -1.13  288 |   +0.43  117 |   +0.21  161 |  SAS
 222  Jalen Smith               =  -0.70      613  |   +0.25  151 |   -0.95  273 |   -7.17  278 |  CHI
 223  Brandon Williams          =  -0.71      366  |   +2.96    5 |   -3.67  345 |   -4.31  238 |  GSW
 224  Micah Peavy               =  -0.80      307  |   -1.00  280 |   +0.20  148 |   -1.28  187 |  OKC
 225  Michael Porter Jr.        =  -0.82      963  |   +0.95   87 |   -1.76  322 |   -4.36  241 |  NOP
 226  Javon Small               =  -0.82      431  |   +1.51   50 |   -2.33  336 |   +1.27  133 |  MEM
 227  Walter Clayton Jr.        =  -0.83      459  |   -0.29  211 |   -0.54  230 |   +0.28  160 |  DAL
 228  Tre Johnson               =  -0.88      525  |   -0.47  232 |   -0.41  213 |   -6.94  273 |  WAS
 229  Domantas Sabonis          =  -0.88      879  |   +0.61  113 |   -1.49  309 |  -11.37  323 |  SAC
 230  Julian Champagnie         =  -0.88      916  |   +0.07  172 |   -0.96  274 |   +6.84   52 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Tyrese Proctor            =  -0.91      484  |   +0.28  149 |   -1.20  291 |   -4.57  243 |  CLE
 232  Myron Gardner             =  -0.93      230  |   -0.52  238 |   -0.42  215 |   -3.42  223 |  MIA
 233  Jarred Vanderbilt         =  -0.94      233  |   -1.27  294 |   +0.34  126 |   -4.10  236 |  LAL
 234  Anthony Black             =  -0.97      779  |   +0.36  137 |   -1.33  297 |   -0.98  180 |  ORL
 235  Bones Hyland              =  -0.98      516  |   +0.91   89 |   -1.89  325 |   +2.24  119 |  MIN
 236  Grant Nelson              =  -1.01      219  |   -0.15  196 |   -0.87  259 |   -9.30  302 |  BKN
 237  Jamal Shead               =  -1.02      710  |   +0.37  134 |   -1.39  299 |   -3.20  220 |  TOR
 238  Miles McBride             =  -1.02      378  |   -0.64  250 |   -0.38  210 |   -1.06  184 |  NYK
 239  Tim Hardaway Jr.          =  -1.03      225  |   -0.24  207 |   -0.78  249 |   -3.37  222 |  MIA
 240  Trevon Brazile            =  -1.04      450  |   -0.80  261 |   -0.24  199 |   -3.18  219 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  AJ Dybantsa               =  -1.06      931  |   -0.57  240 |   -0.49  225 |   -7.11  277 |  WAS
 242  Carter Bryant             =  -1.06      501  |   -0.71  254 |   -0.35  207 |   +2.54  114 |  SAS
 243  Oso Ighodaro              =  -1.07      642  |   -0.87  267 |   -0.20  195 |   -4.91  250 |  PHX
 244  Mitchell Robinson         =  -1.09      442  |   -1.57  315 |   +0.48  112 |   +3.20  102 |  BOS
 245  Draymond Green            =  -1.09      577  |   -2.81  343 |   +1.71   23 |   -3.76  227 |  GSW
 246  Al Horford                =  -1.10      426  |   -4.12  344 |   +3.01    8 |   -4.67  244 |  GSW
 247  Ousmane Dieng             =  -1.11      387  |   +0.85   94 |   -1.96  329 |  -10.15  311 |  MIL
 248  Immanuel Quickley         =  -1.11      868  |   -0.60  246 |   -0.51  227 |   -3.12  218 |  TOR
 249  Kentavious Caldwell-Pope  =  -1.12      713  |   -0.25  208 |   -0.87  258 |   -3.71  226 |  PHI
 250  Jared McCain              =  -1.14      866  |   +0.23  155 |   -1.37  298 |   -0.17  167 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Yves Missi                =  -1.14      405  |   -1.29  296 |   +0.14  157 |   -8.87  299 |  NOP
 252  Jarace Walker             =  -1.15      358  |   -1.59  316 |   +0.44  116 |   -3.02  217 |  IND
 253  LJ Cryer                  =  -1.15      193  |   +0.47  125 |   -1.63  316 |   -9.82  308 |  GSW
 254  Pelle Larsson             =  -1.16      727  |   -1.52  311 |   +0.36  124 |   +1.77  129 |  MIA
 255  Jalen Brunson             =  -1.16     1023  |   -0.42  224 |   -0.74  245 |   +0.31  158 |  NYK
 256  Brayden Burries           =  -1.17      804  |   -0.11  192 |   -1.06  279 |   -9.82  307 |  MIL
 257  Moussa Diabaté            =  -1.17      740  |   -2.31  336 |   +1.14   49 |   -5.67  261 |  CHA
 258  Jase Richardson           =  -1.18      276  |   -1.37  304 |   +0.19  149 |   -5.15  255 |  ORL
 259  Egor Dëmin                =  -1.19      520  |   +0.64  110 |   -1.83  324 |   -5.33  256 |  BKN
 260  Tyrese Maxey              =  -1.20     1014  |   -0.10  190 |   -1.09  282 |   -2.86  215 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Josh Giddey               =  -1.23      800  |   +0.96   83 |   -2.19  334 |   -7.47  282 |  CHI
 262  Malik Monk                =  -1.25      397  |   -0.72  256 |   -0.53  229 |  -11.67  326 |  SAC
 263  Andre Drummond            =  -1.25      283  |   -1.71  322 |   +0.46  114 |   -4.51  242 |  NYK
 264  Darryn Peterson           =  -1.25      826  |   -1.18  291 |   -0.08  177 |   -7.91  291 |  UTA
 265  Jaime Jaquez Jr.          =  -1.26      664  |   -0.26  210 |   -1.00  276 |  -10.37  313 |  MIL
 266  Ziaire Williams           =  -1.26      596  |   +0.64  109 |   -1.90  327 |   +0.97  143 |  LAL
 267  Bub Carrington            =  -1.29      355  |   -0.17  198 |   -1.12  283 |   -8.51  295 |  WAS
 268  Anfernee Simons           =  -1.31      650  |   -0.50  236 |   -0.80  252 |   -4.02  233 |  PHI
 269  Zach LaVine               =  -1.34      700  |   +0.29  148 |   -1.63  317 |  -12.26  330 |  SAC
 270  Jose Alvarado             =  -1.35      270  |   -1.52  312 |   +0.17  151 |   -6.15  267 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Grayson Allen             =  -1.36      704  |   -0.45  230 |   -0.90  267 |   -4.33  239 |  CHA
 272  Khris Middleton           =  -1.36      321  |   -1.12  287 |   -0.24  200 |   -9.28  301 |  WAS
 273  Baba Miller               =  -1.37      279  |   +0.05  175 |   -1.43  304 |   -9.55  306 |  LAC
 274  Isaac Okoro               =  -1.38      757  |   -1.10  284 |   -0.28  202 |   -6.82  272 |  CHI
 275  Jaylin Williams           =  -1.39      207  |   -0.49  235 |   -0.90  265 |   -6.59  269 |  OKC
 276  Saddiq Bey                =  -1.40      918  |   +0.06  174 |   -1.46  306 |   -5.81  262 |  NOP
 277  Jordan Poole              =  -1.40      529  |   +0.08  169 |   -1.48  307 |   -7.62  284 |  BKN
 278  Hugo González             =  -1.42      431  |   -2.01  330 |   +0.59  103 |   +1.23  135 |  BOS
 279  Mikal Bridges             =  -1.46      907  |   -1.28  295 |   -0.18  194 |   -0.46  175 |  NYK
 280  Brice Sensabaugh          =  -1.49      652  |   -0.59  245 |   -0.90  266 |   -7.63  285 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  James Wiseman             =  -1.49      192  |   -2.12  333 |   +0.63   96 |  -10.67  316 |  NYK
 282  Sandro Mamukelashvili     =  -1.49      605  |   +0.03  178 |   -1.52  311 |   -0.13  166 |  LAL
 283  Max Strus                 =  -1.53      578  |   -1.13  289 |   -0.40  212 |   -9.39  304 |  LAC
 284  Aaron Nesmith             =  -1.61      778  |   -0.86  266 |   -0.75  246 |   -1.93  199 |  IND
 285  Dominick Barlow           =  -1.69      212  |   -1.55  314 |   -0.14  183 |  -11.33  322 |  PHI
 286  Matas Buzelis             =  -1.69      841  |   +0.33  139 |   -2.02  330 |   -7.20  279 |  CHI
 287  Jalen Johnson             =  -1.70      694  |   -1.50  307 |   -0.20  196 |   -1.77  192 |  ATL
 288  Caleb Wilson              =  -1.70      307  |   -0.09  189 |   -1.61  314 |  -11.92  328 |  CHI
 289  Ronald Holland II         =  -1.70      443  |   -1.68  320 |   -0.03  174 |   -2.91  216 |  DET
 290  Tyler Herro               =  -1.71      822  |   +0.74   99 |   -2.46  337 |  -10.83  318 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  RJ Barrett                =  -1.71      699  |   -0.96  275 |   -0.76  247 |   -6.10  265 |  TOR
 292  Leaky Black               =  -1.72      397  |   -2.40  338 |   +0.68   92 |  -12.66  333 |  SAC
 293  John Collins              =  -1.73      783  |   -0.92  273 |   -0.81  253 |   -1.28  188 |  DET
 294  De'Andre Hunter           =  -1.74      915  |   -1.63  317 |   -0.10  179 |  -11.71  327 |  SAC
 295  Myles Turner              =  -1.75      497  |   -1.89  326 |   +0.14  158 |  -12.53  331 |  MIL
 296  Moritz Wagner             =  -1.77      337  |   -1.35  303 |   -0.42  217 |  -11.01  320 |  BKN
 297  Jaren Jackson Jr.         =  -1.79      194  |   -0.36  220 |   -1.43  303 |  -15.97  343 |  UTA
 298  Josh Okogie               =  -1.80      488  |   -2.66  342 |   +0.87   73 |  -10.01  310 |  UTA
 299  Keaton Wagler             =  -1.80      606  |   -1.88  324 |   +0.08  164 |   -7.79  288 |  LAC
 300  Bilal Coulibaly           =  -1.80      711  |   -0.88  268 |   -0.92  270 |   -7.83  289 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Nikola Vučević            =  -1.81      389  |   -0.10  191 |   -1.71  320 |   -4.75  248 |  ORL
 302  Collin Sexton             =  -1.82      500  |   -1.33  300 |   -0.49  224 |   -1.92  198 |  LAL
 303  Noah Clowney              =  -1.85      670  |   -0.33  215 |   -1.52  310 |   -7.36  281 |  BKN
 304  Marvin Bagley III         =  -1.87      362  |   -0.47  233 |   -1.40  301 |   -9.42  305 |  DEN
 305  Will Richard              =  -1.91      487  |   -0.63  249 |   -1.27  294 |   -7.07  276 |  GSW
 306  Keegan Murray             =  -1.91      522  |   -0.99  278 |   -0.93  272 |  -12.86  336 |  SAC
 307  Nolan Traore              =  -1.93      312  |   +0.25  150 |   -2.18  333 |  -10.75  317 |  BKN
 308  Devin Booker              =  -1.93     1050  |   -0.24  206 |   -1.69  319 |   -5.64  260 |  PHX
 309  Isaiah Stewart            =  -1.94      491  |   -1.92  328 |   -0.02  173 |   -1.77  193 |  MEM
 310  Chaney Johnson            =  -1.94      248  |   -2.54  341 |   +0.60  101 |  -14.85  341 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Jayson Kent               =  -1.99      285  |   -1.34  302 |   -0.66  238 |   -7.94  292 |  POR
 312  Dejounte Murray           =  -2.03      471  |   -0.42  225 |   -1.61  315 |   -9.38  303 |  PHX
 313  Royce O'Neale             =  -2.05      350  |   -1.70  321 |   -0.35  208 |  -10.44  314 |  CHA
 314  Kel'el Ware               =  -2.06      754  |   -0.91  272 |   -1.14  286 |  -11.17  321 |  MIL
 315  Deandre Ayton             =  -2.12      308  |   -0.72  257 |   -1.39  300 |  -12.84  335 |  WAS
 316  Sion James                =  -2.15      584  |   -1.98  329 |   -0.17  190 |   -7.59  283 |  CHA
 317  Spencer Jones             =  -2.19      216  |   -1.32  299 |   -0.88  262 |  -16.86  344 |  DEN
 318  Darius Acuff Jr.          =  -2.19     1062  |   -0.98  277 |   -1.21  293 |  -12.02  329 |  SAC
 319  Harrison Barnes           =  -2.21      380  |   -2.21  334 |   -0.01  170 |   -0.41  171 |  SAS
 320  Jaxson Hayes              =  -2.23      622  |   -2.22  335 |   -0.01  172 |  -11.62  324 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Will Riley                =  -2.24      370  |   -1.88  325 |   -0.35  206 |  -12.75  334 |  WAS
 322  Jock Landale              =  -2.29      251  |   -0.65  251 |   -1.65  318 |  -10.26  312 |  ATL
 323  DeMar DeRozan             =  -2.33      538  |   -1.19  293 |   -1.14  288 |   -6.75  271 |  DEN
 324  Derik Queen               =  -2.36      697  |   -1.52  310 |   -0.84  256 |   -7.86  290 |  NOP
 325  Payton Pritchard          =  -2.36      771  |   -2.33  337 |   -0.03  175 |   +1.79  128 |  BOS
 326  Kingston Flemings         =  -2.39      645  |   -0.45  228 |   -1.94  328 |   -4.11  237 |  ATL
 327  AJ Green                  =  -2.43      516  |   -1.50  308 |   -0.92  271 |  -13.53  337 |  MIL
 328  Bogdan Bogdanović         =  -2.43      303  |   +0.10  167 |   -2.52  338 |   -4.00  231 |  HOU
 329  Leonard Miller            =  -2.44      246  |   -1.30  298 |   -1.14  287 |  -12.60  332 |  CHI
 330  Jamal Cain                =  -2.45      255  |   -2.02  331 |   -0.42  218 |  -11.62  325 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Nate Ament                =  -2.45      497  |   +0.52  120 |   -2.97  341 |  -14.27  339 |  MIL
 332  Kasparas Jakučionis       =  -2.56      353  |   -1.67  319 |   -0.90  264 |  -15.41  342 |  MIL
 333  Lauri Markkanen           =  -2.60      462  |   -0.83  262 |   -1.77  323 |  -13.67  338 |  UTA
 334  Precious Achiuwa          =  -2.73      638  |   -1.14  290 |   -1.60  313 |  -14.55  340 |  SAC
 335  Naji Marshall             =  -2.79      564  |   -2.44  340 |   -0.34  205 |   -5.35  257 |  DAL
 336  Mario Hezonja             =  -2.80      411  |   -1.09  283 |   -1.71  321 |   -9.91  309 |  CLE
 337  Jalen Green               =  -2.82      831  |   -1.41  305 |   -1.40  302 |   -9.17  300 |  NOP
 338  Nique Clifford            =  -3.19      346  |   -0.90  271 |   -2.29  335 |  -10.95  319 |  OKC
 339  Yaxel Lendeborg           =  -3.24      959  |   -0.08  187 |   -3.16  342 |   -6.12  266 |  GSW
 340  Jeremiah Fears            =  -3.31      998  |   -0.60  247 |   -2.71  340 |   -8.29  294 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 23
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Andrew Wiggins            =  -3.32      659  |   -0.01  182 |   -3.30  343 |   -5.47  259 |  MIA
 342  Darius Garland            =  -3.49      877  |   -0.09  188 |   -3.41  344 |  -10.47  315 |  LAC
 343  Luke Kornet               =  -3.82      423  |   -1.18  292 |   -2.64  339 |   -7.21  280 |  SAS
 344  Tyus Jones                =  -4.50      195  |   -2.40  339 |   -2.10  331 |  -32.23  345 |  DEN
 345  Sidy Cissoko              =  -5.04      758  |   -4.56  345 |   -0.48  223 |   -7.64  286 |  POR
```
