# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-26. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 26 Saturday, 464 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 196+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.3 points
per 48 minutes; pace = 97.7 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.16      957  |   +2.30   21 |   +4.85    2 |  +20.13    1 |  SAS
   2  Zach Edey                 =  +5.52      553  |   +2.54   13 |   +2.98    6 |  +19.36    2 |  MEM
   3  De'Aaron Fox              =  +4.94      653  |   +2.92    6 |   +2.02   15 |  +19.11    3 |  SAS
   4  Dyson Daniels             =  +4.87      974  |   -0.06  188 |   +4.94    1 |   +8.21   36 |  ATL
   5  Alex Caruso               =  +4.81      459  |   +1.54   47 |   +3.26    4 |  +15.26    7 |  OKC
   6  Luka Dončić               =  +4.75      897  |   +3.81    2 |   +0.93   66 |  +10.35   21 |  LAL
   7  Derrick White             =  +4.63      881  |   +2.44   16 |   +2.19   11 |  +15.53    6 |  BOS
   8  Paul George               =  +4.58      758  |   +3.04    4 |   +1.55   29 |  +17.30    5 |  BOS
   9  Stephen Curry             =  +4.16      511  |   +2.99    5 |   +1.17   44 |   +8.75   33 |  GSW
  10  Alperen Sengun            =  +4.03      895  |   +3.09    3 |   +0.94   65 |  +14.02   10 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Cooper Flagg              =  +3.98     1023  |   +2.35   19 |   +1.64   24 |   +7.19   48 |  DAL
  12  Neemias Queta             =  +3.98      664  |   +1.34   57 |   +2.64    8 |  +17.62    4 |  BOS
  13  Landry Shamet             =  +3.82      768  |   +1.76   39 |   +2.06   14 |   +8.89   30 |  NYK
  14  Dylan Harper              =  +3.60      800  |   +1.92   36 |   +1.68   22 |  +15.04    8 |  SAS
  15  Kevin Durant              =  +3.56      996  |   +2.43   17 |   +1.14   50 |  +12.93   13 |  HOU
  16  Jamal Murray              =  +3.43     1000  |   +2.70   10 |   +0.73   84 |   +7.37   47 |  DEN
  17  Damian Lillard            =  +3.40      540  |   +2.00   31 |   +1.40   35 |   +9.96   23 |  POR
  18  Karl-Anthony Towns        =  +3.37      960  |   +3.82    1 |   -0.45  221 |   +6.57   57 |  NYK
  19  Fred VanVleet             =  +3.29      737  |   +2.85    7 |   +0.44  111 |  +14.65    9 |  HOU
  20  Stephon Castle            =  +3.14     1012  |   +1.73   40 |   +1.41   34 |  +13.01   12 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Paul Reed                 =  +3.14      606  |   +0.97   80 |   +2.17   12 |   +9.95   24 |  DET
  22  Walker Kessler            =  +3.06      951  |   +2.28   22 |   +0.78   74 |   +8.73   34 |  LAL
  23  Sam Merrill               =  +3.00      627  |   +1.70   41 |   +1.30   39 |   +5.54   69 |  CLE
  24  Klay Thompson             =  +2.90      739  |   +2.16   26 |   +0.74   81 |   +6.90   52 |  MIA
  25  Cam Spencer               =  +2.85      869  |   +2.49   15 |   +0.36  122 |   +9.57   27 |  MEM
  26  Sam Hauser                =  +2.84      647  |   +2.65   12 |   +0.19  146 |  +13.35   11 |  BOS
  27  Baylor Scheierman         =  +2.81      592  |   -0.34  214 |   +3.15    5 |  +12.74   14 |  BOS
  28  Donovan Clingan           =  +2.81      850  |   +1.65   42 |   +1.16   46 |   +6.07   60 |  POR
  29  LaMelo Ball               =  +2.68      740  |   +0.74  104 |   +1.95   16 |   +8.89   31 |  MIN
  30  Jayson Tatum              =  +2.66      981  |   +1.02   75 |   +1.64   23 |  +10.92   17 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Gui Santos                =  +2.63      592  |   +1.54   48 |   +1.08   52 |   +5.28   71 |  GSW
  32  Austin Reaves             =  +2.62      895  |   +2.53   14 |   +0.10  155 |   +7.53   46 |  LAL
  33  Jaden McDaniels           =  +2.62     1064  |   +1.23   58 |   +1.39   36 |   +7.80   41 |  MIN
  34  Andrew Nembhard           =  +2.56      876  |   +1.78   38 |   +0.77   76 |   +5.08   77 |  IND
  35  Patrick Williams          =  +2.49      441  |   +1.34   55 |   +1.15   49 |   +6.84   53 |  CHI
  36  Brandin Podziemski        =  +2.45      966  |   +1.40   53 |   +1.06   55 |   +1.60  131 |  GSW
  37  Day'Ron Sharpe            =  +2.45      776  |   +1.49   49 |   +0.96   61 |   +2.69  112 |  BKN
  38  Jordan Goodwin            =  +2.44      581  |   +1.80   37 |   +0.64   90 |   +5.47   70 |  PHX
  39  Jrue Holiday              =  +2.37      745  |   +2.15   27 |   +0.22  142 |   +5.58   67 |  POR
  40  Jabari Smith Jr.          =  +2.34      914  |   +1.96   33 |   +0.38  118 |  +11.17   16 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Daniss Jenkins            =  +2.29      977  |   +1.95   35 |   +0.34  126 |   +5.12   74 |  DET
  42  Duncan Robinson           =  +2.27      718  |   +2.72    9 |   -0.45  220 |   +5.93   61 |  DET
  43  Zuby Ejiofor              =  +2.13      376  |   +0.95   82 |   +1.18   43 |  +10.86   18 |  ATL
  44  Joan Beringer             =  +2.11      439  |   +1.99   32 |   +0.13  150 |   +9.76   25 |  MIN
  45  Scottie Barnes            =  +2.06      699  |   +1.10   70 |   +0.96   62 |   +2.70  111 |  TOR
  46  Nikola Jokić              =  +2.02     1042  |   +0.81   92 |   +1.21   42 |   +5.17   73 |  DEN
  47  Deni Avdija               =  +2.02      975  |   +2.32   20 |   -0.31  205 |   +4.47   81 |  POR
  48  Cedric Coward             =  +1.93      942  |   +2.23   23 |   -0.30  203 |   +8.07   38 |  MEM
  49  Ausar Thompson            =  +1.90      887  |   +1.37   54 |   +0.53  101 |   +4.96   78 |  DET
  50  Kris Murray               =  +1.88      582  |   -0.38  226 |   +2.27   10 |  +10.59   19 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Ajay Mitchell             =  +1.81      722  |   +0.86   87 |   +0.95   63 |   +5.55   68 |  OKC
  52  Zion Williamson           =  +1.80      983  |   +2.37   18 |   -0.57  232 |   -1.89  196 |  NOP
  53  Derrick Jones Jr.         =  +1.70      762  |   -0.82  266 |   +2.52    9 |   -2.13  201 |  DEN
  54  Desmond Bane              =  +1.69      995  |   +0.76  101 |   +0.93   67 |   +3.28  102 |  ORL
  55  Cameron Johnson           =  +1.68      720  |   +2.04   30 |   -0.35  210 |   +5.59   66 |  DEN
  56  Giannis Antetokounmpo     =  +1.68      923  |   +1.19   64 |   +0.49  105 |   +3.89   94 |  MIA
  57  Shai Gilgeous-Alexander   =  +1.66     1037  |   +2.75    8 |   -1.09  283 |   +3.93   92 |  OKC
  58  Toumani Camara            =  +1.65      999  |   -0.04  184 |   +1.69   20 |   +4.19   86 |  POR
  59  Herbert Jones             =  +1.62      729  |   -1.86  326 |   +3.48    3 |   -0.17  166 |  NOP
  60  Ryan Dunn                 =  +1.62      515  |   +0.12  166 |   +1.50   31 |   +3.34  100 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Bobby Portis Jr.          =  +1.61      569  |   +0.82   90 |   +0.78   75 |   +3.67   98 |  MIA
  62  VJ Edgecombe              =  +1.60     1023  |   +1.23   59 |   +0.37  119 |   +1.01  143 |  PHI
  63  Trendon Watford           =  +1.60      320  |   -1.26  300 |   +2.86    7 |   +3.13  106 |  NOP
  64  Ryan Kalkbrenner          =  +1.59      543  |   +2.14   28 |   -0.55  230 |   +2.84  110 |  CHA
  65  Isaiah Hartenstein        =  +1.59      795  |   +1.61   45 |   -0.02  173 |   +3.98   89 |  OKC
  66  Christian Braun           =  +1.56      892  |   +1.19   63 |   +0.37  120 |   +5.90   62 |  DEN
  67  Santi Aldama              =  +1.55      366  |   +2.18   24 |   -0.63  240 |   +8.10   37 |  DAL
  68  Nic Claxton               =  +1.51      466  |   +0.56  119 |   +0.95   64 |   +3.14  105 |  CHI
  69  Jahmai Mashack            =  +1.49      219  |   +0.22  155 |   +1.27   40 |   +8.82   32 |  MEM
  70  Jonathan Kuminga          =  +1.49      963  |   +0.33  144 |   +1.15   48 |   +6.60   56 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Kyrie Irving              =  +1.48      615  |   +1.01   76 |   +0.47  108 |   +3.96   91 |  DAL
  72  Devin Vassell             =  +1.46      952  |   -0.00  179 |   +1.46   33 |  +11.41   15 |  SAS
  73  Josh Hart                 =  +1.45      829  |   -0.16  196 |   +1.61   25 |   +3.26  103 |  NYK
  74  Daniel Gafford            =  +1.36      748  |   +2.67   11 |   -1.31  298 |   +4.84   80 |  DAL
  75  Goga Bitadze              =  +1.34      473  |   +0.61  114 |   +0.72   85 |   +4.44   82 |  ORL
  76  Danny Wolf                =  +1.33      627  |   +0.52  123 |   +0.81   73 |   +1.44  135 |  BKN
  77  Collin Gillespie          =  +1.28      669  |   +1.47   52 |   -0.18  197 |   +2.32  119 |  PHX
  78  Gradey Dick               =  +1.26      351  |   -0.06  187 |   +1.32   37 |   +0.57  151 |  LAC
  79  Davion Mitchell           =  +1.25     1039  |   +2.16   25 |   -0.92  269 |   +2.21  121 |  MIA
  80  Marcus Smart              =  +1.24      541  |   -0.32  213 |   +1.56   28 |   +9.99   22 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Trey Lyles                =  +1.22      668  |   +1.23   60 |   -0.00  169 |   +7.05   50 |  MIN
  82  Josh Green                =  +1.22      397  |   +0.46  128 |   +0.76   77 |   -1.03  177 |  UTA
  83  Franz Wagner              =  +1.22      818  |   +0.85   89 |   +0.36  121 |   +2.38  116 |  ORL
  84  Ace Bailey                =  +1.19      984  |   +1.15   66 |   +0.03  162 |   -4.32  241 |  UTA
  85  Gary Payton II            =  +1.18      406  |   +0.29  146 |   +0.89   69 |   +3.67   97 |  GSW
  86  Allen Graves              =  +1.16      644  |   +0.81   93 |   +0.35  123 |   +0.70  147 |  TOR
  87  Alex Sarr                 =  +1.13      828  |   -0.56  245 |   +1.69   21 |   -2.52  211 |  WAS
  88  Onyeka Okongwu            =  +1.11      918  |   +0.53  122 |   +0.58   94 |   +2.92  109 |  ATL
  89  Tyrese Haliburton         =  +1.08      214  |   +0.58  117 |   +0.50  104 |   +9.65   26 |  IND
  90  Jalen Slawson             =  +1.07      395  |   +1.04   74 |   +0.03  164 |   +4.02   88 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Corey Kispert             =  +1.07      392  |   +0.63  113 |   +0.44  112 |   +7.70   43 |  ATL
  92  Aaron Wiggins             =  +1.06      670  |   -0.45  232 |   +1.52   30 |   +3.97   90 |  ATL
  93  Noa Essengue              =  +1.06      364  |   +1.47   51 |   -0.41  217 |   +3.53   99 |  CHI
  94  Isaiah Joe                =  +1.04      532  |   +1.63   44 |   -0.59  234 |   +4.19   85 |  DET
  95  Taylor Hendricks          =  +1.01      489  |   +1.06   72 |   -0.05  177 |   +5.78   65 |  MEM
  96  Dean Wade                 =  +0.99      490  |   +0.99   79 |   +0.00  168 |   +1.96  125 |  PHI
  97  Ayo Dosunmu               =  +0.98     1062  |   -0.77  264 |   +1.75   19 |   +5.81   64 |  MIN
  98  LeBron James              =  +0.95      788  |   +0.71  108 |   +0.24  139 |   +0.51  152 |  PHI
  99  Zyon Pullin               =  +0.94      201  |   +0.60  116 |   +0.34  125 |  +10.37   20 |  MIN
 100  Cameron Boozer            =  +0.94      553  |   +1.34   56 |   -0.40  216 |   +7.65   45 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Wendell Carter Jr.        =  +0.94      919  |   +0.24  152 |   +0.70   86 |   +2.34  118 |  ORL
 102  Tari Eason                =  +0.91      726  |   +0.15  165 |   +0.76   78 |   +9.07   29 |  HOU
 103  Pete Nance                =  +0.89      318  |   +1.63   43 |   -0.74  250 |   -4.71  246 |  MIL
 104  Caleb Martin              =  +0.88      550  |   +2.04   29 |   -1.16  289 |   +6.07   59 |  DAL
 105  Jalen Suggs               =  +0.88      639  |   -0.34  216 |   +1.22   41 |   +3.21  104 |  ORL
 106  Pascal Siakam             =  +0.80      945  |   +0.73  105 |   +0.07  157 |   +2.36  117 |  IND
 107  Kris Dunn                 =  +0.78      677  |   +0.03  175 |   +0.75   79 |   -2.42  209 |  DEN
 108  Matisse Thybulle          =  +0.78      700  |   +0.19  157 |   +0.59   93 |   +7.08   49 |  LAL
 109  Bennett Stirtz            =  +0.77      636  |   -0.06  186 |   +0.83   71 |   +2.97  108 |  OKC
 110  Olivier-Maxence Prosper   =  +0.72      250  |   +0.39  134 |   +0.33  127 |   +7.88   40 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Morez Johnson Jr.         =  +0.71      581  |   -0.35  218 |   +1.06   54 |   +3.69   96 |  DAL
 112  Jusuf Nurkić              =  +0.70      253  |   +1.08   71 |   -0.38  213 |   -0.62  169 |  UTA
 113  Buddy Hield               =  +0.70      556  |   +0.60  115 |   +0.10  154 |   +0.02  163 |  CHI
 114  Kelly Oubre Jr.           =  +0.69      765  |   +1.48   50 |   -0.79  252 |   +3.32  101 |  IND
 115  Reed Sheppard             =  +0.67      525  |   +0.78   97 |   -0.11  187 |   +8.51   35 |  HOU
 116  Joel Embiid               =  +0.63      668  |   -0.10  191 |   +0.73   83 |   +0.84  145 |  PHI
 117  Mo Bamba                  =  +0.62      341  |   +0.23  153 |   +0.39  117 |   -2.08  200 |  UTA
 118  Keldon Johnson            =  +0.62      582  |   +0.06  172 |   +0.56   98 |   +7.68   44 |  SAS
 119  Jamison Battle            =  +0.62      552  |   +0.47  126 |   +0.15  148 |   +0.65  149 |  TOR
 120  Jaylen Clark              =  +0.61      242  |   -0.36  224 |   +0.97   60 |   +7.02   51 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Ty Jerome                 =  +0.60      554  |   -1.21  294 |   +1.81   18 |   +5.89   63 |  MEM
 122  Bam Adebayo               =  +0.59     1020  |   +1.01   77 |   -0.42  218 |   +1.61  130 |  MIA
 123  Scotty Pippen Jr.         =  +0.59      231  |   -0.44  230 |   +1.02   59 |   +6.10   58 |  MEM
 124  Luka Garza                =  +0.58      369  |   +0.96   81 |   -0.38  214 |   +7.73   42 |  BOS
 125  Javonte Green             =  +0.54      449  |   -0.56  244 |   +1.09   51 |   +4.25   84 |  DET
 126  Jordan Hawkins            =  +0.53      249  |   +0.79   95 |   -0.26  200 |   +1.80  127 |  CHI
 127  Brook Lopez               =  +0.53      716  |   -1.05  286 |   +1.58   26 |   -4.16  235 |  LAC
 128  Julius Randle             =  +0.51     1056  |   +1.14   67 |   -0.63  239 |   -1.86  195 |  BKN
 129  Larry Nance Jr.           =  +0.49      340  |   -0.98  277 |   +1.47   32 |   +3.91   93 |  IND
 130  Jake LaRavia              =  +0.45      796  |   -0.58  246 |   +1.03   58 |   +5.17   72 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Thomas Bryant             =  +0.45      320  |   +0.79   96 |   -0.34  209 |   +0.40  154 |  CLE
 132  Jakob Poeltl              =  +0.45      671  |   +0.42  133 |   +0.03  163 |   -0.71  172 |  TOR
 133  Mikel Brown Jr.           =  +0.40      701  |   -0.48  236 |   +0.88   70 |   -1.56  192 |  BKN
 134  Tyler Kolek               =  +0.39      320  |   +0.54  120 |   -0.16  192 |   +5.12   75 |  NYK
 135  Quentin Grimes            =  +0.36      844  |   -0.38  225 |   +0.74   80 |   +4.16   87 |  LAL
 136  Julian Strawther          =  +0.36      239  |   +0.67  110 |   -0.32  206 |   +1.51  133 |  DEN
 137  Isaiah Collier            =  +0.35      320  |   -0.58  247 |   +0.92   68 |   -2.60  213 |  UTA
 138  Cade Cunningham           =  +0.33      524  |   +0.26  150 |   +0.07  158 |   +2.56  114 |  DET
 139  Christian Anderson        =  +0.29      488  |   +0.17  161 |   +0.12  152 |   -0.52  168 |  CHA
 140  Obi Toppin                =  +0.27      565  |   +0.28  147 |   -0.01  172 |   +2.16  122 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Alijah Martin             =  +0.27      398  |   -0.35  219 |   +0.62   92 |   -0.76  175 |  TOR
 142  Aday Mara                 =  +0.26      632  |   +0.89   84 |   -0.63  238 |   +2.54  115 |  OKC
 143  Luke Kennard              =  +0.25      421  |   +0.35  140 |   -0.10  186 |   +1.23  139 |  PHX
 144  OG Anunoby                =  +0.24      839  |   -0.34  215 |   +0.57   96 |   +1.90  126 |  NYK
 145  Tidjane Salaün            =  +0.24      344  |   +0.02  176 |   +0.21  143 |   -1.50  190 |  CHA
 146  Jerami Grant              =  +0.23      501  |   +0.36  138 |   -0.13  189 |   +6.68   55 |  MEM
 147  Kevin Huerter             =  +0.22      810  |   -1.60  319 |   +1.83   17 |   +2.00  123 |  DET
 148  Dennis Schröder           =  +0.22      468  |   -0.59  249 |   +0.81   72 |   -1.05  179 |  CHA
 149  Naz Reid                  =  +0.21      998  |   -0.21  204 |   +0.43  113 |   -2.87  215 |  CHA
 150  Ryan Rollins              =  +0.21      788  |   -0.52  239 |   +0.73   82 |   -7.16  282 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Nickeil Alexander-Walker  =  +0.20      955  |   +0.37  136 |   -0.17  194 |   +1.10  140 |  ATL
 152  Dylan Cardwell            =  +0.19      239  |   -0.50  238 |   +0.70   87 |   -4.60  245 |  SAC
 153  Grant Williams            =  +0.19      351  |   +0.87   86 |   -0.67  242 |   -0.76  174 |  CHA
 154  James Harden              =  +0.17      983  |   -0.14  195 |   +0.31  130 |   -1.38  186 |  CLE
 155  Tre Jones                 =  +0.17      634  |   -0.88  271 |   +1.05   56 |   -0.68  171 |  CHI
 156  Miles Bridges             =  +0.16      930  |   +0.71  107 |   -0.55  228 |   -3.50  225 |  PHX
 157  Terrence Shannon Jr       =  +0.16      568  |   +0.48  125 |   -0.32  207 |   +5.10   76 |  MIN
 158  Svi Mykhailiuk            =  +0.16      547  |   +0.31  145 |   -0.16  191 |   -3.98  233 |  UTA
 159  Brandon Miller            =  +0.13      891  |   +0.77   98 |   -0.65  241 |   -2.87  216 |  CHA
 160  Zach Collins              =  +0.12      220  |   +0.11  169 |   +0.01  167 |   -1.95  197 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Donovan Mitchell          =  +0.10     1019  |   +1.96   34 |   -1.86  325 |   -1.30  184 |  CLE
 162  Max Christie              =  +0.10      461  |   -0.17  197 |   +0.28  135 |   +1.53  132 |  DAL
 163  Jaylen Brown              =  +0.09      646  |   -0.49  237 |   +0.58   95 |   +0.33  155 |  PHI
 164  Jabari Walker             =  +0.05      366  |   +0.12  167 |   -0.06  180 |   -1.59  193 |  PHI
 165  Jay Huff                  =  +0.05      317  |   -1.27  301 |   +1.32   38 |   +0.68  148 |  IND
 166  Kyle Filipowski           =  +0.04      204  |   -0.12  193 |   +0.16  147 |   -1.13  181 |  UTA
 167  Amen Thompson             =  +0.02      940  |   +0.22  154 |   -0.20  199 |   +8.05   39 |  HOU
 168  T.J. McConnell            =  +0.01      262  |   +0.19  158 |   -0.18  196 |   +1.30  138 |  IND
 169  Trae Young                =  +0.01     1089  |   -0.68  252 |   +0.68   89 |   -4.74  248 |  WAS
 170  Jaylen Wells              =  +0.00      832  |   -0.53  240 |   +0.53  102 |   +4.91   79 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  P.J. Washington           =  -0.00      672  |   -0.45  233 |   +0.45  110 |   +0.26  158 |  DAL
 172  Dillon Brooks             =  -0.00      787  |   +1.13   68 |   -1.13  285 |   -4.17  236 |  PHX
 173  Jordan Walsh              =  -0.01      450  |   -0.20  202 |   +0.19  145 |   +9.24   28 |  BOS
 174  Jarrett Allen             =  -0.01      786  |   +0.72  106 |   -0.73  247 |   -1.29  183 |  CLE
 175  Craig Porter Jr.          =  -0.01      271  |   -0.31  211 |   +0.30  132 |   -0.30  167 |  CLE
 176  Ryan Conwell              =  -0.01      571  |   -0.04  182 |   +0.03  165 |   +0.78  146 |  MIA
 177  Bryce McGowens            =  -0.01      296  |   -0.29  209 |   +0.27  136 |   -3.40  223 |  NOP
 178  Brandon Williams          =  -0.06      386  |   +1.12   69 |   -1.18  292 |   -1.48  189 |  GSW
 179  Jalen Smith               =  -0.07      613  |   +0.64  112 |   -0.70  244 |   -5.75  259 |  CHI
 180  Khaman Maluach            =  -0.07      622  |   +1.04   73 |   -1.11  284 |   -2.13  202 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Luguentz Dort             =  -0.11      725  |   +0.77   99 |   -0.88  262 |   +1.02  142 |  ATL
 182  Collin Murray-Boyles      =  -0.13      616  |   +0.90   83 |   -1.03  278 |   -2.34  206 |  TOR
 183  Ja'Kobe Walter            =  -0.14      969  |   +0.79   94 |   -0.93  270 |   -2.41  208 |  TOR
 184  Ivica Zubac               =  -0.14      684  |   +0.43  130 |   -0.57  231 |   +0.61  150 |  IND
 185  Daeqwon Plowden           =  -0.18      198  |   -0.00  180 |   -0.17  195 |   -7.34  284 |  SAC
 186  Braden Smith              =  -0.18      243  |   -1.25  298 |   +1.07   53 |   -3.43  224 |  IND
 187  Coby White                =  -0.18      536  |   +1.20   62 |   -1.38  302 |   -4.18  237 |  CHA
 188  Adem Bona                 =  -0.18      337  |   -0.04  183 |   -0.14  190 |   -3.60  228 |  PHI
 189  Tristan da Silva          =  -0.20      856  |   +0.42  132 |   -0.62  236 |   +0.05  162 |  ORL
 190  Norman Powell             =  -0.21      616  |   -0.20  203 |   -0.01  170 |   -6.09  267 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Jevon Carter              =  -0.25      322  |   -0.31  212 |   +0.06  160 |   +1.08  141 |  ORL
 192  Al Horford                =  -0.26      450  |   -2.34  339 |   +2.08   13 |   -1.86  194 |  GSW
 193  Kenrich Williams          =  -0.28      724  |   -0.69  253 |   +0.40  115 |   +1.37  136 |  OKC
 194  Josh Dix                  =  -0.29      217  |   -0.84  267 |   +0.55  100 |   -1.37  185 |  OKC
 195  Ja Morant                 =  -0.32      453  |   +0.67  111 |   -1.00  277 |   +0.85  144 |  POR
 196  Isaiah Jackson            =  -0.33      418  |   +0.86   88 |   -1.19  294 |   -7.64  289 |  LAC
 197  Kyle Kuzma                =  -0.36      722  |   -0.86  268 |   +0.50  103 |   -8.18  296 |  MIL
 198  Jaylon Tyson              =  -0.42      385  |   -0.05  185 |   -0.37  212 |   -2.93  217 |  CLE
 199  Immanuel Quickley         =  -0.43      903  |   -0.55  243 |   +0.12  151 |   -2.26  204 |  TOR
 200  Jared McCain              =  -0.44      900  |   +0.75  103 |   -1.18  293 |   +1.44  134 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Nikola Jović              =  -0.44      334  |   -0.36  223 |   -0.08  184 |   -1.40  187 |  MIA
 202  Kobe Sanders              =  -0.44      562  |   +0.45  129 |   -0.90  263 |   -5.91  263 |  LAC
 203  Evan Mobley               =  -0.47      650  |   +0.27  148 |   -0.74  248 |   -2.07  199 |  CLE
 204  Trey Murphy III           =  -0.47      737  |   +0.38  135 |   -0.85  260 |   -4.19  238 |  BKN
 205  Meleek Thomas             =  -0.48      570  |   +1.23   61 |   -1.71  321 |   -2.19  203 |  CLE
 206  Kyshawn George            =  -0.50     1047  |   +0.82   91 |   -1.32  299 |   -4.99  250 |  WAS
 207  Michael Porter Jr.        =  -0.51      995  |   +1.00   78 |   -1.51  308 |   -3.86  230 |  NOP
 208  Anthony Davis             =  -0.53      900  |   +0.42  131 |   -0.95  272 |   -5.39  254 |  WAS
 209  Keyonte George            =  -0.53     1057  |   +0.36  137 |   -0.90  264 |   -6.45  272 |  UTA
 210  Rudy Gobert               =  -0.53      926  |   -1.56  317 |   +1.03   57 |   +4.40   83 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Quenton Jackson           =  -0.54      441  |   -1.01  280 |   +0.47  107 |   -0.87  176 |  IND
 212  Scoot Henderson           =  -0.54      798  |   -2.11  335 |   +1.57   27 |   +0.19  161 |  POR
 213  Emanuel Sharp             =  -0.57      498  |   -0.87  269 |   +0.30  133 |   -9.00  301 |  SAC
 214  Aaron Gordon              =  -0.57      725  |   +0.34  143 |   -0.91  268 |   +1.71  128 |  LAC
 215  CJ McCollum               =  -0.62      369  |   -0.10  190 |   -0.52  227 |   +1.30  137 |  ATL
 216  Bones Hyland              =  -0.65      522  |   +1.15   65 |   -1.80  322 |   +2.98  107 |  MIN
 217  Will Riley                =  -0.68      412  |   -0.99  278 |   +0.31  131 |   -6.70  278 |  WAS
 218  Jordan McLaughlin         =  -0.69      263  |   -1.00  279 |   +0.32  129 |   +0.41  153 |  SAS
 219  Tre Johnson               =  -0.69      548  |   -0.20  201 |   -0.49  225 |   -5.99  265 |  WAS
 220  Karlo Matković            =  -0.71      320  |   -1.11  289 |   +0.41  114 |   -5.96  264 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Miles McBride             =  -0.71      378  |   -0.35  220 |   -0.35  211 |   +0.02  164 |  NYK
 222  Javon Small               =  -0.71      450  |   +1.57   46 |   -2.28  336 |   +1.64  129 |  MEM
 223  Dominick Barlow           =  -0.73      235  |   -1.07  287 |   +0.34  124 |   -5.69  258 |  PHI
 224  Robert Williams III       =  -0.75      410  |   +0.76  100 |   -1.52  310 |   -2.96  218 |  POR
 225  Jaime Jaquez Jr.          =  -0.76      664  |   -0.01  181 |   -0.74  249 |   -9.17  303 |  MIL
 226  Zaccharie Risacher        =  -0.76      738  |   -1.03  283 |   +0.26  137 |   +0.28  157 |  DAL
 227  De'Anthony Melton         =  -0.77      558  |   -0.97  276 |   +0.20  144 |   -4.23  240 |  GSW
 228  Micah Peavy               =  -0.81      323  |   -0.89  273 |   +0.08  156 |   -1.55  191 |  OKC
 229  Oso Ighodaro              =  -0.81      671  |   -0.73  259 |   -0.09  185 |   -4.40  243 |  PHX
 230  Peyton Watson             =  -0.82      702  |   -0.54  242 |   -0.27  202 |   -2.56  212 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Walter Clayton Jr.        =  -0.85      467  |   +0.05  173 |   -0.90  265 |   +0.30  156 |  DAL
 232  Julian Champagnie         =  -0.87      951  |   +0.09  170 |   -0.96  275 |   +6.76   54 |  SAS
 233  Brandon Ingram            =  -0.91      416  |   -1.03  284 |   +0.11  153 |  -10.09  313 |  LAC
 234  AJ Dybantsa               =  -0.93      965  |   -0.11  192 |   -0.82  257 |   -6.60  276 |  WAS
 235  Gary Trent Jr.            =  -0.98      212  |   -1.02  282 |   +0.05  161 |  -10.42  314 |  POR
 236  Zach LaVine               =  -0.98      700  |   +0.50  124 |   -1.49  307 |  -11.65  325 |  SAC
 237  Tyrese Proctor            =  -0.99      484  |   +0.17  162 |   -1.16  290 |   -4.99  251 |  CLE
 238  Jarred Vanderbilt         =  -1.02      247  |   -1.25  297 |   +0.23  141 |   -4.56  244 |  LAL
 239  Kentavious Caldwell-Pope  =  -1.03      730  |   -0.23  206 |   -0.80  254 |   -3.16  220 |  PHI
 240  Rui Hachimura             =  -1.04      738  |   +0.04  174 |   -1.08  282 |   -6.38  271 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Sandro Mamukelashvili     =  -1.05      618  |   +0.35  142 |   -1.39  303 |   +0.21  160 |  LAL
 242  Grayson Allen             =  -1.05      704  |   -0.36  222 |   -0.69  243 |   -3.93  231 |  CHA
 243  Tyrese Maxey              =  -1.05     1051  |   -0.19  199 |   -0.86  261 |   -2.37  207 |  PHI
 244  Domantas Sabonis          =  -1.05      879  |   +0.46  127 |   -1.52  309 |  -11.72  327 |  SAC
 245  Tim Hardaway Jr.          =  -1.05      235  |   -0.21  205 |   -0.84  259 |   -4.22  239 |  MIA
 246  Yves Missi                =  -1.06      422  |   -1.01  281 |   -0.05  176 |   -8.33  298 |  NOP
 247  Keon Ellis                =  -1.08      526  |   -1.32  304 |   +0.24  140 |   -6.19  269 |  BKN
 248  Charles Bassey            =  -1.08      525  |   -0.46  234 |   -0.62  235 |   -3.53  226 |  GSW
 249  Jase Richardson           =  -1.09      276  |   -1.42  309 |   +0.33  128 |   -4.73  247 |  ORL
 250  Mitchell Robinson         =  -1.09      456  |   -1.58  318 |   +0.49  106 |   +3.71   95 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Anfernee Simons           =  -1.11      668  |   -0.53  241 |   -0.58  233 |   -3.22  221 |  PHI
 252  Jalen Brunson             =  -1.12     1061  |   -0.64  251 |   -0.48  224 |   +0.22  159 |  NYK
 253  Georges Niang             =  -1.12      548  |   +0.02  177 |   -1.14  286 |   -3.04  219 |  GSW
 254  Hugo González             =  -1.13      443  |   -1.68  321 |   +0.55   99 |   +2.56  113 |  BOS
 255  Malik Monk                =  -1.15      397  |   -0.73  257 |   -0.42  219 |  -11.25  322 |  SAC
 256  Anthony Black             =  -1.19      816  |   +0.16  164 |   -1.35  301 |   -1.04  178 |  ORL
 257  Carter Bryant             =  -1.20      517  |   -0.73  258 |   -0.47  223 |   +2.30  120 |  SAS
 258  Josh Giddey               =  -1.20      832  |   +0.88   85 |   -2.08  330 |   -7.11  280 |  CHI
 259  Darryn Peterson           =  -1.21      826  |   -1.15  291 |   -0.06  179 |   -7.83  293 |  UTA
 260  Jalen Johnson             =  -1.21      694  |   -1.20  292 |   -0.01  171 |   -1.17  182 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Grant Nelson              =  -1.22      234  |   -0.43  229 |   -0.79  251 |   -9.91  311 |  BKN
 262  Jarace Walker             =  -1.26      358  |   -1.54  316 |   +0.28  134 |   -3.31  222 |  IND
 263  Myron Gardner             =  -1.26      238  |   -0.88  270 |   -0.38  215 |   -5.76  260 |  MIA
 264  Jamal Shead               =  -1.27      727  |   +0.17  159 |   -1.44  304 |   -3.95  232 |  TOR
 265  Isaac Okoro               =  -1.30      784  |   -0.96  275 |   -0.34  208 |   -6.57  274 |  CHI
 266  Matas Buzelis             =  -1.30      868  |   +0.57  118 |   -1.87  326 |   -6.54  273 |  CHI
 267  Egor Dëmin                =  -1.34      537  |   +0.54  121 |   -1.88  327 |   -5.65  257 |  BKN
 268  Aaron Nesmith             =  -1.34      812  |   -0.39  227 |   -0.95  274 |   -1.42  188 |  IND
 269  Trevon Brazile            =  -1.38      450  |   -0.89  272 |   -0.50  226 |   -4.09  234 |  DEN
 270  Saddiq Bey                =  -1.40      943  |   +0.11  168 |   -1.52  311 |   -5.52  256 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Andre Drummond            =  -1.41      283  |   -1.97  332 |   +0.56   97 |   -5.05  253 |  NYK
 272  Myles Turner              =  -1.45      497  |   -1.37  306 |   -0.08  183 |  -11.67  326 |  MIL
 273  Devin Booker              =  -1.48     1088  |   +0.17  160 |   -1.65  317 |   -5.03  252 |  PHX
 274  Tolu Smith                =  -1.49      200  |   -0.69  254 |   -0.80  253 |   -5.48  255 |  DET
 275  Jordan Poole              =  -1.52      533  |   +0.07  171 |   -1.59  313 |   -7.79  292 |  BKN
 276  Brayden Burries           =  -1.52      801  |   -0.19  198 |   -1.33  300 |  -10.65  317 |  MIL
 277  Royce O'Neale             =  -1.52      364  |   -1.53  314 |   +0.01  166 |   -7.89  294 |  CHA
 278  Pelle Larsson             =  -1.53      745  |   -1.93  329 |   +0.40  116 |   -0.15  165 |  MIA
 279  Ousmane Dieng             =  -1.54      394  |   +0.71  109 |   -2.24  335 |  -11.77  328 |  MIL
 280  James Wiseman             =  -1.54      202  |   -2.69  341 |   +1.16   47 |  -10.62  316 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Khris Middleton           =  -1.54      321  |   -1.42  310 |   -0.11  188 |   -9.59  309 |  WAS
 282  Sion James                =  -1.56      604  |   -1.62  320 |   +0.06  159 |   -6.14  268 |  CHA
 283  Jayson Kent               =  -1.56      299  |   -1.49  311 |   -0.07  181 |   -6.03  266 |  POR
 284  Marvin Bagley III         =  -1.57      374  |   -0.35  217 |   -1.22  295 |   -7.76  291 |  DEN
 285  Keegan Murray             =  -1.58      522  |   -0.77  263 |   -0.82  258 |  -12.02  330 |  SAC
 286  Ronald Holland II         =  -1.61      466  |   -1.86  327 |   +0.25  138 |   -2.05  198 |  DET
 287  Jose Alvarado             =  -1.65      294  |   -1.80  325 |   +0.14  149 |   -7.43  287 |  NYK
 288  Mikal Bridges             =  -1.71      945  |   -1.51  312 |   -0.20  198 |   -1.05  180 |  NYK
 289  Jaylin Williams           =  -1.71      207  |   -0.72  256 |   -0.99  276 |   -8.45  299 |  OKC
 290  Bub Carrington            =  -1.72      378  |   -0.20  200 |   -1.52  312 |   -9.55  308 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Josh Okogie               =  -1.73      503  |   -2.89  343 |   +1.16   45 |   -9.63  310 |  UTA
 292  Keaton Wagler             =  -1.73      623  |   -1.70  322 |   -0.03  174 |   -8.23  297 |  LAC
 293  Bilal Coulibaly           =  -1.74      730  |   -0.58  248 |   -1.16  288 |   -7.44  288 |  WAS
 294  Baba Miller               =  -1.74      309  |   -0.28  208 |   -1.45  306 |  -11.06  321 |  LAC
 295  Chaney Johnson            =  -1.76      248  |   -2.39  340 |   +0.63   91 |  -14.03  337 |  BKN
 296  Kingston Flemings         =  -1.79      680  |   +0.01  178 |   -1.81  323 |   -2.82  214 |  ATL
 297  Ziaire Williams           =  -1.80      615  |   +0.26  151 |   -2.05  329 |   -0.71  173 |  LAL
 298  Leaky Black               =  -1.84      397  |   -2.30  338 |   +0.46  109 |  -12.98  336 |  SAC
 299  Kel'el Ware               =  -1.85      748  |   -1.04  285 |   -0.82  256 |  -10.96  319 |  MIL
 300  Draymond Green            =  -1.86      597  |   -1.14  290 |   -0.72  246 |   -5.85  262 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Nolan Traore              =  -1.86      312  |   +0.35  141 |   -2.21  333 |  -10.44  315 |  BKN
 302  RJ Barrett                =  -1.88      737  |   -1.26  299 |   -0.63  237 |   -6.60  275 |  TOR
 303  Deandre Ayton             =  -1.89      323  |   -0.63  250 |   -1.26  297 |  -11.47  323 |  WAS
 304  Tyler Herro               =  -1.90      822  |   +0.75  102 |   -2.65  339 |  -10.98  320 |  MIL
 305  Noah Clowney              =  -1.90      679  |   -0.09  189 |   -1.81  324 |   -7.71  290 |  BKN
 306  Nikola Vučević            =  -1.92      417  |   -0.76  262 |   -1.16  291 |   -4.79  249 |  ORL
 307  Jaxson Hayes              =  -1.99      648  |   -1.94  331 |   -0.06  178 |  -10.90  318 |  UTA
 308  Moussa Diabaté            =  -2.02      740  |   -2.71  342 |   +0.69   88 |   -7.38  286 |  CHA
 309  Will Richard              =  -2.05      501  |   -0.36  221 |   -1.69  320 |   -7.13  281 |  GSW
 310  Jamal Cain                =  -2.07      266  |   -2.04  333 |   -0.03  175 |   -9.53  307 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Jaren Jackson Jr.         =  -2.08      216  |   -0.41  228 |   -1.68  319 |  -16.77  344 |  UTA
 312  De'Andre Hunter           =  -2.10      915  |   -1.93  328 |   -0.17  193 |  -12.19  332 |  SAC
 313  Dejounte Murray           =  -2.14      493  |   -0.48  235 |   -1.66  318 |   -9.41  306 |  PHX
 314  Derik Queen               =  -2.15      712  |   -1.24  295 |   -0.90  267 |   -7.20  283 |  NOP
 315  Spencer Jones             =  -2.19      216  |   -1.39  307 |   -0.80  255 |  -16.70  343 |  DEN
 316  Darius Acuff Jr.          =  -2.20     1062  |   -0.76  261 |   -1.44  305 |  -12.11  331 |  SAC
 317  Kasparas Jakučionis       =  -2.22      353  |   -1.29  302 |   -0.93  271 |  -14.17  339 |  MIL
 318  Jock Landale              =  -2.25      266  |   -0.14  194 |   -2.11  331 |   -9.11  302 |  ATL
 319  Lauri Markkanen           =  -2.26      499  |   -0.31  210 |   -1.96  328 |  -12.25  333 |  UTA
 320  Collin Sexton             =  -2.27      520  |   -1.32  305 |   -0.95  273 |   -3.74  229 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Bogdan Bogdanović         =  -2.28      303  |   +0.16  163 |   -2.45  338 |   -3.60  227 |  HOU
 322  Harrison Barnes           =  -2.28      380  |   -2.21  337 |   -0.07  182 |   -0.66  170 |  SAS
 323  John Collins              =  -2.28      784  |   -1.21  293 |   -1.08  281 |   -2.29  205 |  DET
 324  Isaiah Stewart            =  -2.30      503  |   -1.75  323 |   -0.55  229 |   -2.46  210 |  MEM
 325  Moritz Wagner             =  -2.31      341  |   -1.41  308 |   -0.90  266 |  -12.96  335 |  BKN
 326  Leonard Miller            =  -2.33      246  |   -1.30  303 |   -1.03  279 |  -12.42  334 |  CHI
 327  Brice Sensabaugh          =  -2.33      673  |   -0.70  255 |   -1.63  315 |   -9.20  304 |  UTA
 328  Max Strus                 =  -2.39      598  |   -1.94  330 |   -0.45  222 |  -11.53  324 |  LAC
 329  DeMar DeRozan             =  -2.40      538  |   -1.25  296 |   -1.15  287 |   -6.61  277 |  DEN
 330  Nate Ament                =  -2.41      497  |   +0.27  149 |   -2.68  340 |  -14.41  340 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Naji Marshall             =  -2.42      579  |   -2.12  336 |   -0.30  204 |   -4.33  242 |  DAL
 332  Caleb Wilson              =  -2.43      329  |   -0.28  207 |   -2.15  332 |  -14.13  338 |  CHI
 333  Mario Hezonja             =  -2.57      411  |   -0.92  274 |   -1.65  316 |   -9.22  305 |  CLE
 334  Precious Achiuwa          =  -2.71      638  |   -1.08  288 |   -1.62  314 |  -14.54  341 |  SAC
 335  Jalen Green               =  -2.75      850  |   -1.51  313 |   -1.24  296 |   -8.80  300 |  NOP
 336  Payton Pritchard          =  -2.77      798  |   -2.05  334 |   -0.72  245 |   +2.00  124 |  BOS
 337  AJ Green                  =  -2.83      522  |   -1.78  324 |   -1.05  280 |  -14.73  342 |  MIL
 338  Yaxel Lendeborg           =  -3.04      995  |   -0.81  265 |   -2.23  334 |   -5.80  261 |  GSW
 339  Darius Garland            =  -3.19      877  |   +0.20  156 |   -3.39  343 |  -10.05  312 |  LAC
 340  Jeremiah Fears            =  -3.20     1030  |   -0.44  231 |   -2.76  341 |   -8.01  295 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 26
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Andrew Wiggins            =  -3.38      686  |   +0.36  139 |   -3.74  344 |   -6.19  270 |  MIA
 342  Nique Clifford            =  -3.57      353  |   -0.73  260 |   -2.84  342 |  -11.82  329 |  OKC
 343  Luke Kornet               =  -3.95      436  |   -1.53  315 |   -2.42  337 |   -7.36  285 |  SAS
 344  Sidy Cissoko              =  -4.61      770  |   -4.35  344 |   -0.26  201 |   -7.00  279 |  POR
```
