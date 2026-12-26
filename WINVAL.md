# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-25. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 25 Friday, 456 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 192+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.3 points
per 48 minutes; pace = 97.7 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.02      957  |   +2.15   26 |   +4.87    1 |  +19.76    1 |  SAS
   2  De'Aaron Fox              =  +5.08      653  |   +2.95    6 |   +2.13   14 |  +19.28    2 |  SAS
   3  Alex Caruso               =  +4.93      459  |   +1.49   50 |   +3.44    4 |  +15.44    7 |  OKC
   4  Derrick White             =  +4.79      881  |   +2.90    8 |   +1.89   17 |  +15.48    6 |  BOS
   5  Luka Dončić               =  +4.69      897  |   +3.95    1 |   +0.74   85 |  +10.33   23 |  LAL
   6  Dyson Daniels             =  +4.57      939  |   +0.04  180 |   +4.53    2 |   +8.18   42 |  ATL
   7  Zach Edey                 =  +4.54      536  |   +0.56  117 |   +3.98    3 |  +16.16    5 |  MEM
   8  Cooper Flagg              =  +4.19      983  |   +2.32   20 |   +1.87   19 |   +7.45   49 |  DAL
   9  Paul George               =  +4.18      758  |   +2.66   14 |   +1.53   29 |  +16.49    4 |  BOS
  10  Stephen Curry             =  +3.86      511  |   +1.04   75 |   +2.82    8 |   +8.34   39 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Landry Shamet             =  +3.82      768  |   +1.57   47 |   +2.24   13 |   +8.84   36 |  NYK
  12  Cam Spencer               =  +3.68      838  |   +2.49   16 |   +1.19   43 |  +10.73   20 |  MEM
  13  Neemias Queta             =  +3.66      664  |   +0.99   81 |   +2.66   10 |  +16.89    3 |  BOS
  14  Alperen Sengun            =  +3.55      895  |   +2.74   12 |   +0.81   78 |  +13.24   11 |  HOU
  15  Walker Kessler            =  +3.39      951  |   +2.77   10 |   +0.62   96 |   +9.29   32 |  LAL
  16  Dylan Harper              =  +3.35      800  |   +1.48   51 |   +1.87   18 |  +14.32    9 |  SAS
  17  Deni Avdija               =  +3.29      941  |   +2.95    5 |   +0.33  129 |   +6.37   57 |  POR
  18  Karl-Anthony Towns        =  +3.26      960  |   +3.33    3 |   -0.06  175 |   +6.45   55 |  NYK
  19  Fred VanVleet             =  +3.24      737  |   +2.91    7 |   +0.33  128 |  +14.41    8 |  HOU
  20  Kevin Durant              =  +3.22      996  |   +2.16   25 |   +1.06   55 |  +12.44   13 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Stephon Castle            =  +3.17     1012  |   +2.07   28 |   +1.10   50 |  +12.96   12 |  SAS
  22  Klay Thompson             =  +3.17      739  |   +2.67   13 |   +0.50  111 |   +7.55   46 |  MIA
  23  Jamal Murray              =  +3.09     1000  |   +2.39   17 |   +0.70   89 |   +6.98   51 |  DEN
  24  Damian Lillard            =  +3.03      540  |   +1.76   40 |   +1.27   39 |   +9.29   33 |  POR
  25  Paul Reed                 =  +3.00      585  |   +1.18   68 |   +1.82   21 |   +9.41   30 |  DET
  26  Andrew Nembhard           =  +2.98      845  |   +2.04   33 |   +0.94   67 |   +5.80   62 |  IND
  27  Jayson Tatum              =  +2.93      981  |   +1.16   69 |   +1.77   22 |  +11.24   16 |  BOS
  28  LaMelo Ball               =  +2.88      750  |   +0.82   97 |   +2.06   15 |   +9.35   31 |  MIN
  29  Sam Hauser                =  +2.87      647  |   +2.50   15 |   +0.37  125 |  +13.50   10 |  BOS
  30  Jaden McDaniels           =  +2.74     1068  |   +1.58   45 |   +1.16   46 |   +8.01   43 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jabari Smith Jr.          =  +2.64      914  |   +2.20   23 |   +0.44  113 |  +11.51   15 |  HOU
  32  Baylor Scheierman         =  +2.61      592  |   -0.37  223 |   +2.98    7 |  +12.44   14 |  BOS
  33  Jordan Goodwin            =  +2.60      555  |   +2.05   30 |   +0.54  104 |   +6.36   58 |  PHX
  34  Austin Reaves             =  +2.59      895  |   +2.28   21 |   +0.31  131 |   +7.63   45 |  LAL
  35  Brandin Podziemski        =  +2.57      966  |   +1.79   38 |   +0.78   81 |   +1.91  125 |  GSW
  36  Day'Ron Sharpe            =  +2.46      747  |   +1.67   42 |   +0.79   79 |   +2.09  120 |  BKN
  37  Jrue Holiday              =  +2.29      716  |   +2.05   31 |   +0.24  138 |   +5.77   64 |  POR
  38  Nikola Jokić              =  +2.27     1042  |   +0.92   90 |   +1.35   35 |   +5.56   65 |  DEN
  39  Daniss Jenkins            =  +2.26      940  |   +1.76   39 |   +0.50  110 |   +4.99   73 |  DET
  40  Patrick Williams          =  +2.25      441  |   +1.21   67 |   +1.05   57 |   +6.68   53 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Donovan Clingan           =  +2.23      826  |   +1.38   55 |   +0.86   74 |   +5.38   67 |  POR
  42  Ausar Thompson            =  +2.23      863  |   +1.58   46 |   +0.66   95 |   +5.35   69 |  DET
  43  Joan Beringer             =  +2.19      439  |   +2.14   27 |   +0.04  167 |   +9.99   26 |  MIN
  44  Giannis Antetokounmpo     =  +2.18      923  |   +1.43   53 |   +0.76   84 |   +4.72   78 |  MIA
  45  Sam Merrill               =  +2.03      627  |   +0.98   82 |   +1.04   58 |   +3.25  102 |  CLE
  46  Nic Claxton               =  +1.99      431  |   +0.75  100 |   +1.24   42 |   +5.43   66 |  CHI
  47  Gui Santos                =  +1.96      592  |   +2.88    9 |   -0.93  272 |   +3.63   99 |  GSW
  48  Zuby Ejiofor              =  +1.93      356  |   +0.68  104 |   +1.25   41 |  +11.08   17 |  ATL
  49  Cedric Coward             =  +1.93      914  |   +2.36   18 |   -0.43  219 |   +7.52   48 |  MEM
  50  Cameron Johnson           =  +1.88      720  |   +2.04   32 |   -0.16  185 |   +5.96   60 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Corey Kispert             =  +1.81      374  |   +1.10   72 |   +0.71   88 |  +10.47   22 |  ATL
  52  Bobby Portis Jr.          =  +1.80      569  |   +0.73  102 |   +1.07   53 |   +4.09   89 |  MIA
  53  Onyeka Okongwu            =  +1.78      885  |   +1.05   74 |   +0.73   87 |   +3.97   93 |  ATL
  54  Shai Gilgeous-Alexander   =  +1.76     1037  |   +3.09    4 |   -1.33  299 |   +4.11   87 |  OKC
  55  Ryan Dunn                 =  +1.75      492  |   +0.07  176 |   +1.68   26 |   +4.33   84 |  PHX
  56  Jahmai Mashack            =  +1.74      219  |   +0.37  137 |   +1.37   34 |  +10.24   24 |  MEM
  57  Herbert Jones             =  +1.72      710  |   -1.65  316 |   +3.37    5 |   -0.05  164 |  NOP
  58  Daniel Gafford            =  +1.69      714  |   +2.76   11 |   -1.07  283 |   +5.30   70 |  DAL
  59  Santi Aldama              =  +1.68      340  |   +2.07   29 |   -0.39  212 |   +8.55   38 |  DAL
  60  Franz Wagner              =  +1.66      818  |   +0.64  111 |   +1.03   60 |   +2.81  111 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Isaiah Hartenstein        =  +1.64      795  |   +1.65   43 |   -0.01  170 |   +4.13   86 |  OKC
  62  Duncan Robinson           =  +1.63      687  |   +2.24   22 |   -0.61  237 |   +4.74   77 |  DET
  63  Ajay Mitchell             =  +1.61      722  |   +0.58  116 |   +1.03   59 |   +5.13   71 |  OKC
  64  Zion Williamson           =  +1.58      944  |   +2.33   19 |   -0.75  249 |   -2.13  206 |  NOP
  65  Scottie Barnes            =  +1.53      699  |   +0.44  129 |   +1.09   52 |   +1.72  128 |  TOR
  66  VJ Edgecombe              =  +1.52     1023  |   +1.27   63 |   +0.25  136 |   +0.96  143 |  PHI
  67  Collin Gillespie          =  +1.48      642  |   +1.29   60 |   +0.19  147 |   +3.24  103 |  PHX
  68  Trey Lyles                =  +1.48      661  |   +1.34   56 |   +0.14  158 |   +7.52   47 |  MIN
  69  Kyrie Irving              =  +1.48      615  |   +1.29   59 |   +0.19  150 |   +3.95   94 |  DAL
  70  Gary Payton II            =  +1.44      406  |   +0.11  168 |   +1.33   36 |   +4.52   82 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Christian Braun           =  +1.41      892  |   +1.22   65 |   +0.19  148 |   +5.77   63 |  DEN
  72  Jonathan Kuminga          =  +1.39      966  |   +0.23  158 |   +1.16   45 |   +6.52   54 |  MIN
  73  Derrick Jones Jr.         =  +1.38      762  |   -1.09  283 |   +2.47   12 |   -2.76  215 |  DEN
  74  Toumani Camara            =  +1.37      964  |   +0.07  175 |   +1.30   37 |   +4.01   92 |  POR
  75  Goga Bitadze              =  +1.37      473  |   +0.49  125 |   +0.88   70 |   +4.69   79 |  ORL
  76  Ace Bailey                =  +1.34      951  |   +1.13   70 |   +0.20  145 |   -4.09  235 |  UTA
  77  Reed Sheppard             =  +1.32      525  |   +0.95   88 |   +0.37  124 |  +10.05   25 |  HOU
  78  Ryan Kalkbrenner          =  +1.31      517  |   +1.83   36 |   -0.52  228 |   +1.86  126 |  CHA
  79  Josh Hart                 =  +1.31      829  |   -0.39  225 |   +1.70   25 |   +3.09  107 |  NYK
  80  Devin Vassell             =  +1.30      952  |   -0.19  204 |   +1.50   31 |  +11.01   19 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Josh Green                =  +1.30      397  |   +0.32  146 |   +0.99   65 |   -0.72  175 |  UTA
  82  Davion Mitchell           =  +1.28     1039  |   +1.89   35 |   -0.61  236 |   +2.29  115 |  MIA
  83  Trendon Watford           =  +1.26      313  |   -1.45  309 |   +2.71    9 |   +1.93  124 |  NOP
  84  Jakob Poeltl              =  +1.24      647  |   +1.22   66 |   +0.02  168 |   +1.18  137 |  TOR
  85  Tyrese Haliburton         =  +1.23      214  |   +0.63  112 |   +0.60   98 |  +10.64   21 |  IND
  86  Luke Kennard              =  +1.23      406  |   +1.04   76 |   +0.19  149 |   +4.61   81 |  PHX
  87  Desmond Bane              =  +1.18      957  |   +1.00   78 |   +0.18  151 |   +2.28  117 |  ORL
  88  Tari Eason                =  +1.15      726  |   +0.31  148 |   +0.84   77 |   +9.45   28 |  HOU
  89  Allen Graves              =  +1.14      615  |   +1.00   79 |   +0.14  154 |   +1.09  140 |  TOR
  90  Jerami Grant              =  +1.14      482  |   +2.18   24 |   -1.05  281 |   +9.08   35 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Ayo Dosunmu               =  +1.13     1063  |   -0.80  260 |   +1.92   16 |   +6.02   59 |  MIN
  92  LeBron James              =  +1.10      788  |   +0.65  108 |   +0.45  112 |   +0.94  145 |  PHI
  93  Zyon Pullin               =  +1.09      201  |   +0.54  120 |   +0.55  102 |  +11.07   18 |  MIN
  94  Bennett Stirtz            =  +1.05      636  |   +0.35  140 |   +0.70   90 |   +3.68   98 |  OKC
  95  Gradey Dick               =  +1.04      331  |   -0.06  188 |   +1.10   49 |   +0.65  152 |  LAC
  96  Olivier-Maxence Prosper   =  +1.04      246  |   +0.38  135 |   +0.66   93 |   +9.54   27 |  MEM
  97  Noa Essengue              =  +1.03      352  |   +1.30   58 |   -0.27  200 |   +4.03   90 |  CHI
  98  Kris Dunn                 =  +1.02      677  |   +0.02  182 |   +1.00   62 |   -1.86  196 |  DEN
  99  Kris Murray               =  +1.02      558  |   -1.54  313 |   +2.56   11 |   +8.30   41 |  MEM
 100  Keldon Johnson            =  +1.01      582  |   +0.64  110 |   +0.38  122 |   +8.59   37 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Jalen Suggs               =  +1.01      606  |   -0.05  186 |   +1.06   56 |   +3.10  106 |  ORL
 102  Alex Sarr                 =  +1.01      796  |   -0.83  263 |   +1.83   20 |   -2.75  214 |  WAS
 103  Aaron Wiggins             =  +1.00      670  |   -0.49  236 |   +1.49   32 |   +4.02   91 |  ATL
 104  Pascal Siakam             =  +0.93      911  |   +0.54  118 |   +0.39  120 |   +2.62  112 |  IND
 105  Pete Nance                =  +0.92      325  |   +1.61   44 |   -0.69  245 |   -4.04  234 |  MIL
 106  Danny Wolf                =  +0.91      598  |   +0.37  136 |   +0.54  105 |   -0.07  165 |  BKN
 107  Marcus Smart              =  +0.89      541  |   -0.70  252 |   +1.58   27 |   +9.08   34 |  HOU
 108  Dean Wade                 =  +0.85      490  |   +1.07   73 |   -0.22  196 |   +1.72  129 |  PHI
 109  Taylor Hendricks          =  +0.83      470  |   +1.00   80 |   -0.16  184 |   +5.38   68 |  MEM
 110  Jalen Slawson             =  +0.83      388  |   +0.69  103 |   +0.14  157 |   +3.03  108 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Javonte Green             =  +0.82      442  |   -0.45  232 |   +1.26   40 |   +4.88   75 |  DET
 112  Isaiah Joe                =  +0.82      500  |   +1.56   48 |   -0.75  248 |   +3.46  101 |  DET
 113  Tre Jones                 =  +0.82      610  |   -0.71  253 |   +1.53   28 |   +0.91  146 |  CHI
 114  Jaylen Clark              =  +0.76      233  |   -0.23  207 |   +0.99   64 |   +7.71   44 |  MIN
 115  Morez Johnson Jr.         =  +0.74      551  |   -0.35  221 |   +1.09   51 |   +3.50  100 |  DAL
 116  Quentin Grimes            =  +0.72      844  |   -0.29  214 |   +1.01   61 |   +4.78   76 |  LAL
 117  Matisse Thybulle          =  +0.70      700  |   +0.26  154 |   +0.44  114 |   +7.20   50 |  LAL
 118  Alijah Martin             =  +0.67      383  |   -0.26  211 |   +0.93   68 |   +0.80  150 |  TOR
 119  Buddy Hield               =  +0.66      539  |   +0.52  122 |   +0.14  160 |   -0.01  162 |  CHI
 120  Joel Embiid               =  +0.65      668  |   -0.00  183 |   +0.66   94 |   +1.17  138 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Nickeil Alexander-Walker  =  +0.65      924  |   +0.50  124 |   +0.15  153 |   +1.80  127 |  ATL
 122  Larry Nance Jr.           =  +0.63      328  |   -0.54  240 |   +1.17   44 |   +4.35   83 |  IND
 123  Bryce McGowens            =  +0.62      278  |   +0.19  162 |   +0.44  116 |   -1.12  183 |  NOP
 124  Jordan Hawkins            =  +0.60      249  |   +0.97   86 |   -0.37  210 |   +2.54  113 |  CHI
 125  Mo Bamba                  =  +0.58      341  |   +0.33  144 |   +0.24  139 |   -1.95  201 |  UTA
 126  Naz Reid                  =  +0.57      964  |   -0.19  203 |   +0.76   83 |   -2.35  208 |  CHA
 127  Coby White                =  +0.55      536  |   +1.70   41 |   -1.14  291 |   -2.10  205 |  CHA
 128  Craig Porter Jr.          =  +0.55      271  |   +0.25  156 |   +0.30  132 |   +2.29  116 |  CLE
 129  Kelly Oubre Jr.           =  +0.51      735  |   +1.43   54 |   -0.91  267 |   +3.02  109 |  IND
 130  Kyle Filipowski           =  +0.51      204  |   +0.14  165 |   +0.37  123 |   +1.24  135 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Jarrett Allen             =  +0.48      786  |   +0.67  106 |   -0.20  191 |   -0.38  170 |  CLE
 132  Julian Strawther          =  +0.47      239  |   +0.68  105 |   -0.21  193 |   +1.97  123 |  DEN
 133  Mikel Brown Jr.           =  +0.45      670  |   -0.42  228 |   +0.87   71 |   -1.99  202 |  BKN
 134  Jamison Battle            =  +0.45      552  |   +0.21  161 |   +0.25  137 |   +0.53  155 |  TOR
 135  Jusuf Nurkić              =  +0.45      253  |   +1.13   71 |   -0.68  244 |   -1.87  198 |  UTA
 136  Cade Cunningham           =  +0.44      524  |   +0.31  147 |   +0.14  161 |   +2.86  110 |  DET
 137  Ty Jerome                 =  +0.43      554  |   -0.34  220 |   +0.77   82 |   +4.31   85 |  MEM
 138  Zach Collins              =  +0.41      208  |   +0.49  126 |   -0.08  177 |   -0.33  169 |  CHI
 139  Thomas Bryant             =  +0.38      320  |   +0.89   94 |   -0.50  225 |   +0.03  161 |  CLE
 140  Cameron Boozer            =  +0.36      533  |   +1.47   52 |   -1.11  285 |   +5.84   61 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Jake LaRavia              =  +0.32      796  |   -0.55  241 |   +0.87   72 |   +5.09   72 |  LAL
 142  Scotty Pippen Jr.         =  +0.31      208  |   -1.12  289 |   +1.43   33 |   +4.88   74 |  MEM
 143  Tristan da Silva          =  +0.31      821  |   +0.73  101 |   -0.42  215 |   +0.64  154 |  ORL
 144  Dennis Schröder           =  +0.31      435  |   -0.56  243 |   +0.87   73 |   -0.97  178 |  CHA
 145  Caleb Martin              =  +0.28      516  |   +1.80   37 |   -1.52  311 |   +4.64   80 |  DAL
 146  Dillon Brooks             =  +0.28      787  |   +1.25   64 |   -0.98  276 |   -3.88  230 |  PHX
 147  Isaiah Collier            =  +0.27      314  |   -0.72  255 |   +0.99   63 |   -2.68  213 |  UTA
 148  Grant Williams            =  +0.27      327  |   +0.89   93 |   -0.62  238 |   -0.41  172 |  CHA
 149  Luka Garza                =  +0.27      369  |   +0.93   89 |   -0.66  242 |   +6.90   52 |  BOS
 150  Amen Thompson             =  +0.24      940  |   +0.52  123 |   -0.28  203 |   +8.31   40 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Collin Murray-Boyles      =  +0.13      589  |   +1.32   57 |   -1.19  294 |   -1.53  190 |  TOR
 152  Kyle Kuzma                =  +0.12      726  |   -0.56  242 |   +0.68   91 |   -7.68  287 |  MIL
 153  Svi Mykhailiuk            =  +0.11      526  |   +0.28  150 |   -0.17  188 |   -4.01  233 |  UTA
 154  Julius Randle             =  +0.10     1017  |   +0.76   98 |   -0.66  241 |   -2.78  217 |  BKN
 155  OG Anunoby                =  +0.10      839  |   -0.27  212 |   +0.37  126 |   +1.72  130 |  NYK
 156  Josh Dix                  =  +0.09      217  |   -0.47  235 |   +0.56  101 |   +0.65  153 |  OKC
 157  Ja'Kobe Walter            =  +0.08      932  |   +0.92   91 |   -0.84  257 |   -1.79  195 |  TOR
 158  James Harden              =  +0.08      983  |   -0.15  195 |   +0.23  140 |   -1.33  187 |  CLE
 159  Miles Bridges             =  +0.07      892  |   +0.65  107 |   -0.58  234 |   -3.57  228 |  PHX
 160  Jevon Carter              =  +0.06      305  |   -0.20  205 |   +0.26  135 |   +2.40  114 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Jordan Walsh              =  +0.06      450  |   -0.15  196 |   +0.21  144 |   +9.42   29 |  BOS
 162  Tyler Kolek               =  +0.05      320  |   +0.34  143 |   -0.28  204 |   +3.85   95 |  NYK
 163  Bam Adebayo               =  +0.05     1020  |   +0.83   96 |   -0.78  254 |   +0.97  142 |  MIA
 164  Brook Lopez               =  +0.05      694  |   -0.88  267 |   +0.93   69 |   -4.87  249 |  LAC
 165  Ivica Zubac               =  +0.03      650  |   +0.48  128 |   -0.45  221 |   +0.94  144 |  IND
 166  Obi Toppin                =  +0.03      548  |   +0.21  160 |   -0.17  189 |   +1.55  132 |  IND
 167  Trae Young                =  +0.03     1055  |   -0.11  192 |   +0.14  159 |   -4.93  251 |  WAS
 168  Christian Anderson        =  -0.00      462  |   -0.17  201 |   +0.17  152 |   -1.77  193 |  CHA
 169  Khaman Maluach            =  -0.00      604  |   +0.91   92 |   -0.92  268 |   -1.87  197 |  PHX
 170  Wendell Carter Jr.        =  -0.01      883  |   -0.06  187 |   +0.05  166 |   +0.65  151 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Tidjane Salaün            =  -0.03      332  |   +0.10  170 |   -0.13  180 |   -2.47  211 |  CHA
 172  Scoot Henderson           =  -0.05      773  |   -1.80  321 |   +1.75   23 |   +1.13  139 |  POR
 173  Daeqwon Plowden           =  -0.06      198  |   +0.12  167 |   -0.18  190 |   -6.94  275 |  SAC
 174  Peyton Watson             =  -0.08      702  |   -0.22  206 |   +0.14  156 |   -1.00  180 |  CLE
 175  T.J. McConnell            =  -0.08      245  |   +0.14  164 |   -0.23  198 |   +0.52  156 |  IND
 176  Norman Powell             =  -0.10      585  |   -0.16  200 |   +0.06  165 |   -5.87  265 |  CHI
 177  Brandon Williams          =  -0.12      386  |   +3.56    2 |   -3.68  346 |   -1.88  199 |  GSW
 178  De'Anthony Melton         =  -0.13      558  |   +1.28   62 |   -1.41  303 |   -2.39  209 |  GSW
 179  Braden Smith              =  -0.14      243  |   -1.27  297 |   +1.13   47 |   -3.29  224 |  IND
 180  Kobe Sanders              =  -0.15      544  |   +0.39  132 |   -0.55  231 |   -4.96  252 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Kenrich Williams          =  -0.17      724  |   -0.90  272 |   +0.73   86 |   +1.64  131 |  OKC
 182  Donovan Mitchell          =  -0.18     1019  |   +2.00   34 |   -2.17  334 |   -1.59  191 |  CLE
 183  Zaccharie Risacher        =  -0.19      718  |   -1.03  281 |   +0.84   76 |   +1.20  136 |  DAL
 184  Dylan Cardwell            =  -0.19      239  |   -0.73  258 |   +0.55  103 |   -6.66  271 |  SAC
 185  Jaylen Brown              =  -0.24      646  |   -0.76  259 |   +0.52  108 |   -0.31  168 |  PHI
 186  Luguentz Dort             =  -0.28      692  |   +0.38  134 |   -0.66  243 |   +0.86  149 |  ATL
 187  P.J. Washington           =  -0.29      672  |   -0.50  237 |   +0.21  143 |   -0.22  167 |  DAL
 188  Isaiah Jackson            =  -0.29      418  |   +1.02   77 |   -1.31  297 |   -7.04  276 |  LAC
 189  Kyshawn George            =  -0.33     1047  |   +0.97   85 |   -1.30  296 |   -4.97  253 |  WAS
 190  Terrence Shannon Jr       =  -0.33      568  |   +0.40  131 |   -0.73  247 |   +3.81   96 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Jaylon Tyson              =  -0.34      385  |   +0.09  173 |   -0.43  220 |   -2.82  218 |  CLE
 192  Nikola Jović              =  -0.36      334  |   -0.13  193 |   -0.23  197 |   -1.21  185 |  MIA
 193  Jay Huff                  =  -0.36      317  |   -1.34  302 |   +0.98   66 |   -0.98  179 |  IND
 194  Ryan Conwell              =  -0.36      571  |   -0.29  215 |   -0.08  176 |   -0.04  163 |  MIA
 195  Charles Bassey            =  -0.37      525  |   -0.98  279 |   +0.61   97 |   -1.46  189 |  GSW
 196  Kevin Huerter             =  -0.37      781  |   -2.09  333 |   +1.72   24 |   +0.88  148 |  DET
 197  Ryan Rollins              =  -0.38      791  |   -0.98  277 |   +0.60  100 |   -8.22  294 |  MIL
 198  Karlo Matković            =  -0.38      320  |   -0.68  250 |   +0.30  133 |   -4.72  246 |  NOP
 199  Adem Bona                 =  -0.39      337  |   -0.41  227 |   +0.02  169 |   -4.21  237 |  PHI
 200  Anthony Davis             =  -0.41      900  |   +0.59  114 |   -0.99  280 |   -5.42  260 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Trey Murphy III           =  -0.41      702  |   +0.05  179 |   -0.46  222 |   -4.74  247 |  BKN
 202  Emanuel Sharp             =  -0.43      498  |   -0.96  276 |   +0.52  106 |   -8.63  299 |  SAC
 203  Ja Morant                 =  -0.43      417  |   +0.17  163 |   -0.60  235 |   +0.31  158 |  POR
 204  Aday Mara                 =  -0.47      632  |   +0.39  133 |   -0.86  260 |   +0.91  147 |  OKC
 205  Max Christie              =  -0.49      439  |   -0.32  219 |   -0.17  187 |   -0.44  173 |  DAL
 206  Gary Trent Jr.            =  -0.52      201  |   -0.40  226 |   -0.12  179 |   -8.71  300 |  MIL
 207  Brandon Ingram            =  -0.52      387  |   -0.92  273 |   +0.40  118 |   -8.78  301 |  LAC
 208  CJ McCollum               =  -0.54      369  |   -0.25  209 |   -0.29  205 |   +1.99  122 |  ATL
 209  Robert Williams III       =  -0.55      393  |   +0.58  115 |   -1.14  289 |   -2.20  207 |  POR
 210  Keon Ellis                =  -0.57      526  |   -1.09  282 |   +0.52  109 |   -4.71  245 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Brandon Miller            =  -0.57      855  |   +0.42  130 |   -0.99  279 |   -3.72  229 |  CHA
 212  Dominick Barlow           =  -0.58      235  |   -1.11  287 |   +0.52  107 |   -4.41  240 |  PHI
 213  Jared McCain              =  -0.59      900  |   +0.54  119 |   -1.13  287 |   +1.05  141 |  OKC
 214  Quenton Jackson           =  -0.59      441  |   -0.88  268 |   +0.29  134 |   -1.17  184 |  IND
 215  Anfernee Simons           =  -0.59      668  |   -0.32  218 |   -0.28  202 |   -2.08  204 |  PHI
 216  Meleek Thomas             =  -0.61      570  |   +1.28   61 |   -1.90  327 |   -2.43  210 |  CLE
 217  Jaylen Wells              =  -0.61      807  |   -1.89  325 |   +1.27   38 |   +3.13  105 |  MEM
 218  Evan Mobley               =  -0.62      650  |   +0.09  172 |   -0.71  246 |   -2.53  212 |  CLE
 219  Marcus Sasser             =  -0.63      194  |   -0.16  198 |   -0.47  223 |   -5.13  256 |  DAL
 220  Keyonte George            =  -0.63     1022  |   +0.25  155 |   -0.88  262 |   -6.55  269 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jalen Smith               =  -0.65      613  |   +0.28  151 |   -0.93  274 |   -7.17  279 |  CHI
 222  Aaron Gordon              =  -0.66      703  |   +0.33  145 |   -0.99  277 |   +2.03  121 |  LAC
 223  Rui Hachimura             =  -0.66      738  |   +0.13  166 |   -0.80  255 |   -5.93  266 |  DEN
 224  Jordan McLaughlin         =  -0.71      263  |   -1.10  286 |   +0.40  119 |   +0.21  160 |  SAS
 225  Al Horford                =  -0.77      450  |   -3.86  345 |   +3.08    6 |   -3.48  226 |  GSW
 226  Michael Porter Jr.        =  -0.80      963  |   +0.97   84 |   -1.77  323 |   -4.36  238 |  NOP
 227  Rudy Gobert               =  -0.80      929  |   -1.86  322 |   +1.06   54 |   +4.09   88 |  MIN
 228  Micah Peavy               =  -0.80      323  |   -0.88  269 |   +0.08  164 |   -1.35  188 |  OKC
 229  Javon Small               =  -0.81      431  |   +1.51   49 |   -2.33  336 |   +1.27  134 |  MEM
 230  Carter Bryant             =  -0.81      517  |   -0.54  239 |   -0.28  201 |   +3.23  104 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Jabari Walker             =  -0.82      366  |   -0.68  251 |   -0.14  182 |   -4.51  243 |  PHI
 232  Walter Clayton Jr.        =  -0.84      459  |   -0.29  216 |   -0.54  230 |   +0.28  159 |  DAL
 233  Tyrese Maxey              =  -0.84     1051  |   +0.11  169 |   -0.95  275 |   -2.00  203 |  PHI
 234  Tre Johnson               =  -0.88      525  |   -0.46  233 |   -0.42  216 |   -6.94  274 |  WAS
 235  Domantas Sabonis          =  -0.89      879  |   +0.62  113 |   -1.51  310 |  -11.37  323 |  SAC
 236  Bones Hyland              =  -0.90      516  |   +0.96   87 |   -1.85  326 |   +2.24  118 |  MIN
 237  Jarred Vanderbilt         =  -0.91      247  |   -1.24  295 |   +0.33  127 |   -4.42  241 |  LAL
 238  Tyrese Proctor            =  -0.91      484  |   +0.26  153 |   -1.18  293 |   -4.57  244 |  CLE
 239  Jalen Brunson             =  -0.94     1061  |   -0.29  213 |   -0.65  239 |   +0.48  157 |  NYK
 240  Kentavious Caldwell-Pope  =  -0.95      730  |   -0.18  202 |   -0.77  253 |   -2.77  216 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Anthony Black             =  -0.97      779  |   +0.35  139 |   -1.32  298 |   -1.05  181 |  ORL
 242  Miles McBride             =  -1.00      378  |   -0.58  244 |   -0.42  214 |   -1.06  182 |  NYK
 243  Grant Nelson              =  -1.01      219  |   -0.13  194 |   -0.88  261 |   -9.30  305 |  BKN
 244  Tim Hardaway Jr.          =  -1.02      235  |   -0.16  197 |   -0.86  259 |   -3.99  231 |  MIA
 245  Jamal Shead               =  -1.03      710  |   +0.36  138 |   -1.39  300 |   -3.20  223 |  TOR
 246  Trevon Brazile            =  -1.03      450  |   -0.81  261 |   -0.22  195 |   -3.18  222 |  DEN
 247  AJ Dybantsa               =  -1.04      931  |   -0.53  238 |   -0.50  227 |   -7.11  278 |  WAS
 248  Oso Ighodaro              =  -1.08      642  |   -0.87  266 |   -0.21  192 |   -4.91  250 |  PHX
 249  Immanuel Quickley         =  -1.09      868  |   -0.59  245 |   -0.50  226 |   -3.12  221 |  TOR
 250  Ousmane Dieng             =  -1.11      387  |   +0.86   95 |   -1.98  329 |  -10.15  313 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Julian Champagnie         =  -1.12      951  |   -0.05  185 |   -1.07  282 |   +6.39   56 |  SAS
 252  LJ Cryer                  =  -1.12      193  |   +0.48  127 |   -1.61  314 |   -9.82  310 |  GSW
 253  Yves Missi                =  -1.13      405  |   -1.27  296 |   +0.13  162 |   -8.87  302 |  NOP
 254  Jase Richardson           =  -1.15      276  |   -1.35  303 |   +0.20  146 |   -5.15  257 |  ORL
 255  Mitchell Robinson         =  -1.15      456  |   -1.38  305 |   +0.23  141 |   +3.70   97 |  BOS
 256  Jarace Walker             =  -1.16      358  |   -1.59  314 |   +0.44  115 |   -3.02  220 |  IND
 257  Brayden Burries           =  -1.17      804  |   -0.09  189 |   -1.08  284 |   -9.82  309 |  MIL
 258  Moussa Diabaté            =  -1.17      740  |   -2.30  337 |   +1.13   48 |   -5.67  263 |  CHA
 259  Egor Dëmin                =  -1.18      520  |   +0.64  109 |   -1.82  325 |   -5.33  258 |  BKN
 260  Myron Gardner             =  -1.20      238  |   -0.65  248 |   -0.56  232 |   -5.45  261 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Josh Giddey               =  -1.24      800  |   +0.98   83 |   -2.22  335 |   -7.47  282 |  CHI
 262  Jaime Jaquez Jr.          =  -1.25      664  |   -0.26  210 |   -0.99  278 |  -10.37  315 |  MIL
 263  Malik Monk                =  -1.26      397  |   -0.72  256 |   -0.54  229 |  -11.67  325 |  SAC
 264  Bub Carrington            =  -1.28      355  |   -0.16  199 |   -1.11  286 |   -8.51  297 |  WAS
 265  Georges Niang             =  -1.28      548  |   -0.72  254 |   -0.56  233 |   -3.37  225 |  GSW
 266  Andre Drummond            =  -1.28      283  |   -1.70  319 |   +0.42  117 |   -4.51  242 |  NYK
 267  Darryn Peterson           =  -1.30      826  |   -1.20  293 |   -0.10  178 |   -7.91  291 |  UTA
 268  Grayson Allen             =  -1.34      704  |   -0.45  231 |   -0.90  265 |   -4.39  239 |  CHA
 269  Khris Middleton           =  -1.35      321  |   -1.11  288 |   -0.24  199 |   -9.28  304 |  WAS
 270  Zach LaVine               =  -1.37      700  |   +0.30  149 |   -1.67  319 |  -12.26  330 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Jaylin Williams           =  -1.38      207  |   -0.46  234 |   -0.92  270 |   -6.59  270 |  OKC
 272  Jordan Poole              =  -1.40      529  |   +0.08  174 |   -1.48  308 |   -7.62  284 |  BKN
 273  Saddiq Bey                =  -1.40      918  |   +0.06  177 |   -1.46  307 |   -5.81  264 |  NOP
 274  Baba Miller               =  -1.41      279  |   +0.03  181 |   -1.44  306 |   -9.55  308 |  LAC
 275  Isaac Okoro               =  -1.42      757  |   -1.10  285 |   -0.32  206 |   -6.83  273 |  CHI
 276  Mikal Bridges             =  -1.45      945  |   -1.28  298 |   -0.17  186 |   -0.59  174 |  NYK
 277  Brice Sensabaugh          =  -1.50      652  |   -0.60  247 |   -0.90  266 |   -7.63  285 |  UTA
 278  Max Strus                 =  -1.54      578  |   -1.13  290 |   -0.41  213 |   -9.39  307 |  LAC
 279  Hugo González             =  -1.54      443  |   -1.92  326 |   +0.38  121 |   +1.50  133 |  BOS
 280  James Wiseman             =  -1.56      202  |   -2.34  338 |   +0.78   80 |  -10.70  318 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Sandro Mamukelashvili     =  -1.57      618  |   +0.06  178 |   -1.63  317 |   -0.85  177 |  LAL
 282  Aaron Nesmith             =  -1.60      778  |   -0.85  264 |   -0.75  250 |   -1.93  200 |  IND
 283  Draymond Green            =  -1.60      597  |   -3.12  344 |   +1.52   30 |   -5.08  255 |  GSW
 284  Caleb Wilson              =  -1.61      307  |   -0.04  184 |   -1.57  312 |  -11.92  328 |  CHI
 285  Pelle Larsson             =  -1.62      745  |   -1.94  329 |   +0.33  130 |   -0.15  166 |  MIA
 286  Matas Buzelis             =  -1.69      841  |   +0.34  142 |   -2.03  330 |   -7.20  280 |  CHI
 287  Jalen Johnson             =  -1.69      694  |   -1.48  311 |   -0.21  194 |   -1.77  192 |  ATL
 288  John Collins              =  -1.70      783  |   -0.89  270 |   -0.81  256 |   -1.28  186 |  DET
 289  RJ Barrett                =  -1.70      699  |   -0.94  275 |   -0.76  251 |   -6.10  268 |  TOR
 290  Tyler Herro               =  -1.70      822  |   +0.76   99 |   -2.46  338 |  -10.83  320 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Ronald Holland II         =  -1.70      443  |   -1.69  318 |   -0.02  171 |   -2.91  219 |  DET
 292  Leaky Black               =  -1.73      397  |   -2.40  340 |   +0.68   92 |  -12.66  334 |  SAC
 293  Myles Turner              =  -1.74      497  |   -1.88  324 |   +0.14  155 |  -12.53  332 |  MIL
 294  Moritz Wagner             =  -1.78      337  |   -1.35  304 |   -0.43  217 |  -11.01  321 |  BKN
 295  De'Andre Hunter           =  -1.78      915  |   -1.64  315 |   -0.14  183 |  -11.71  326 |  SAC
 296  Marvin Bagley III         =  -1.78      374  |   -0.39  224 |   -1.40  302 |   -8.63  298 |  DEN
 297  Bilal Coulibaly           =  -1.79      711  |   -0.87  265 |   -0.92  269 |   -7.83  289 |  WAS
 298  Nikola Vučević            =  -1.79      389  |   -0.09  190 |   -1.70  321 |   -4.75  248 |  ORL
 299  Jaren Jackson Jr.         =  -1.80      194  |   -0.37  222 |   -1.43  305 |  -15.97  344 |  UTA
 300  Jose Alvarado             =  -1.80      294  |   -2.03  330 |   +0.23  142 |   -8.03  293 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Noah Clowney              =  -1.81      670  |   -0.31  217 |   -1.50  309 |   -7.36  281 |  BKN
 302  Josh Okogie               =  -1.82      488  |   -2.67  343 |   +0.84   75 |  -10.01  312 |  UTA
 303  Ziaire Williams           =  -1.83      615  |   +0.25  157 |   -2.07  331 |   -0.76  176 |  LAL
 304  Keaton Wagler             =  -1.83      606  |   -1.93  328 |   +0.10  163 |   -7.79  288 |  LAC
 305  Nolan Traore              =  -1.89      312  |   +0.27  152 |   -2.16  333 |  -10.75  319 |  BKN
 306  Keegan Murray             =  -1.91      522  |   -0.98  280 |   -0.92  271 |  -12.86  337 |  SAC
 307  Chaney Johnson            =  -1.92      248  |   -2.53  342 |   +0.60   99 |  -14.85  342 |  BKN
 308  Devin Booker              =  -1.94     1050  |   -0.23  208 |   -1.70  322 |   -5.64  262 |  PHX
 309  Isaiah Stewart            =  -1.96      491  |   -1.93  327 |   -0.03  172 |   -1.77  194 |  MEM
 310  Jayson Kent               =  -1.97      285  |   -1.32  300 |   -0.65  240 |   -7.94  292 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Kel'el Ware               =  -2.04      754  |   -0.90  271 |   -1.14  290 |  -11.17  322 |  MIL
 312  Dejounte Murray           =  -2.05      471  |   -0.42  229 |   -1.62  316 |   -9.38  306 |  PHX
 313  Royce O'Neale             =  -2.07      350  |   -1.70  320 |   -0.37  211 |  -10.44  316 |  CHA
 314  Deandre Ayton             =  -2.12      308  |   -0.72  257 |   -1.40  301 |  -12.84  336 |  WAS
 315  Sion James                =  -2.17      584  |   -2.04  331 |   -0.13  181 |   -7.56  283 |  CHA
 316  Collin Sexton             =  -2.21      520  |   -1.45  308 |   -0.76  252 |   -3.51  227 |  LAL
 317  Spencer Jones             =  -2.21      216  |   -1.33  301 |   -0.89  264 |  -16.86  345 |  DEN
 318  Harrison Barnes           =  -2.22      380  |   -2.17  334 |   -0.05  174 |   -0.41  171 |  SAS
 319  Darius Acuff Jr.          =  -2.23     1062  |   -0.98  278 |   -1.25  295 |  -12.02  329 |  SAC
 320  Will Riley                =  -2.23      370  |   -1.87  323 |   -0.36  209 |  -12.75  335 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Jaxson Hayes              =  -2.24      622  |   -2.21  336 |   -0.03  173 |  -11.62  324 |  UTA
 322  Jock Landale              =  -2.32      251  |   -0.67  249 |   -1.65  318 |  -10.26  314 |  ATL
 323  Derik Queen               =  -2.37      697  |   -1.52  312 |   -0.85  258 |   -7.86  290 |  NOP
 324  DeMar DeRozan             =  -2.38      538  |   -1.24  294 |   -1.14  288 |   -6.75  272 |  DEN
 325  Kingston Flemings         =  -2.39      645  |   -0.43  230 |   -1.95  328 |   -4.11  236 |  ATL
 326  AJ Green                  =  -2.41      516  |   -1.48  310 |   -0.93  273 |  -13.53  338 |  MIL
 327  Bogdan Bogdanović         =  -2.43      303  |   +0.09  171 |   -2.52  340 |   -4.01  232 |  HOU
 328  Nate Ament                =  -2.44      497  |   +0.53  121 |   -2.97  343 |  -14.27  340 |  MIL
 329  Leonard Miller            =  -2.45      246  |   -1.30  299 |   -1.14  292 |  -12.60  333 |  CHI
 330  Jamal Cain                =  -2.50      255  |   -2.08  332 |   -0.43  218 |  -11.82  327 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Will Richard              =  -2.51      501  |   -0.93  274 |   -1.58  313 |   -8.48  296 |  GSW
 332  Payton Pritchard          =  -2.54      798  |   -2.18  335 |   -0.36  208 |   +2.23  119 |  BOS
 333  Kasparas Jakučionis       =  -2.56      353  |   -1.68  317 |   -0.88  263 |  -15.41  343 |  MIL
 334  Lauri Markkanen           =  -2.61      462  |   -0.82  262 |   -1.79  324 |  -13.67  339 |  UTA
 335  Yaxel Lendeborg           =  -2.63      995  |   +0.21  159 |   -2.84  342 |   -5.06  254 |  GSW
 336  Precious Achiuwa          =  -2.75      638  |   -1.14  292 |   -1.61  315 |  -14.55  341 |  SAC
 337  Naji Marshall             =  -2.76      564  |   -2.43  341 |   -0.34  207 |   -5.35  259 |  DAL
 338  Mario Hezonja             =  -2.78      411  |   -1.09  284 |   -1.69  320 |   -9.91  311 |  CLE
 339  Jalen Green               =  -2.84      831  |   -1.41  307 |   -1.43  304 |   -9.17  303 |  NOP
 340  Andrew Wiggins            =  -3.27      686  |   +0.34  141 |   -3.61  345 |   -6.07  267 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Jeremiah Fears            =  -3.32      998  |   -0.60  246 |   -2.73  341 |   -8.29  295 |  NOP
 342  Darius Garland            =  -3.56      877  |   -0.10  191 |   -3.46  344 |  -10.47  317 |  LAC
 343  Nique Clifford            =  -3.61      353  |   -1.14  291 |   -2.48  339 |  -12.27  331 |  OKC
 344  Luke Kornet               =  -3.79      436  |   -1.38  306 |   -2.41  337 |   -7.04  277 |  SAS
 345  Tyus Jones                =  -4.48      195  |   -2.40  339 |   -2.08  332 |  -32.23  346 |  DEN
 346  Sidy Cissoko              =  -5.06      758  |   -4.57  346 |   -0.49  224 |   -7.64  286 |  POR
```
