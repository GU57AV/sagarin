# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-29. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 29 Tuesday, 489 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 204+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.5 points
per 48 minutes; pace = 97.6 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.97      985  |   +2.18   24 |   +4.79    2 |  +20.32    1 |  SAS
   2  Dyson Daniels             =  +5.11     1036  |   +0.05  171 |   +5.06    1 |   +7.44   46 |  ATL
   3  Alex Caruso               =  +5.02      488  |   +1.52   47 |   +3.50    4 |  +16.25    5 |  OKC
   4  Derrick White             =  +4.89      914  |   +2.44   17 |   +2.45    9 |  +15.97    7 |  BOS
   5  Luka Dončić               =  +4.88      932  |   +3.93    1 |   +0.96   63 |  +10.89   17 |  LAL
   6  Paul George               =  +4.82      793  |   +3.08    5 |   +1.74   27 |  +17.67    4 |  BOS
   7  Zach Edey                 =  +4.74      597  |   +2.09   27 |   +2.65    8 |  +15.98    6 |  MEM
   8  Stephen Curry             =  +4.70      543  |   +3.17    3 |   +1.53   33 |   +9.55   24 |  GSW
   9  De'Aaron Fox              =  +4.54      653  |   +2.64   10 |   +1.90   19 |  +19.11    2 |  SAS
  10  Cooper Flagg              =  +4.46     1060  |   +2.57   11 |   +1.89   20 |   +8.10   38 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Neemias Queta             =  +4.07      687  |   +1.70   40 |   +2.38   11 |  +17.79    3 |  BOS
  12  Landry Shamet             =  +3.99      791  |   +1.82   37 |   +2.17   14 |   +9.42   25 |  NYK
  13  Alperen Sengun            =  +3.87      973  |   +3.12    4 |   +0.75   82 |  +11.82   14 |  HOU
  14  Damian Lillard            =  +3.86      566  |   +2.16   26 |   +1.70   28 |  +11.00   16 |  POR
  15  Jamal Murray              =  +3.76     1074  |   +2.89    6 |   +0.87   69 |   +7.64   43 |  DEN
  16  Stephon Castle            =  +3.52     1069  |   +1.83   36 |   +1.69   29 |  +14.12    9 |  SAS
  17  Karl-Anthony Towns        =  +3.46      995  |   +3.91    2 |   -0.45  229 |   +6.65   51 |  NYK
  18  Dylan Harper              =  +3.31      861  |   +1.73   38 |   +1.58   32 |  +14.77    8 |  SAS
  19  Sam Merrill               =  +3.31      688  |   +1.96   32 |   +1.35   38 |   +5.91   60 |  CLE
  20  Austin Reaves             =  +3.27      966  |   +2.78    7 |   +0.50  113 |   +8.66   34 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Jaden McDaniels           =  +3.26     1131  |   +1.51   49 |   +1.76   24 |   +8.30   36 |  MIN
  22  LaMelo Ball               =  +3.18      799  |   +0.91   89 |   +2.27   13 |   +9.38   26 |  MIN
  23  Walker Kessler            =  +3.09     1018  |   +2.28   21 |   +0.81   74 |   +9.25   28 |  LAL
  24  Fred VanVleet             =  +3.03      798  |   +2.71    8 |   +0.32  129 |  +12.21   12 |  HOU
  25  Andrew Nembhard           =  +2.93      935  |   +2.05   28 |   +0.88   68 |   +5.23   71 |  IND
  26  Paul Reed                 =  +2.87      632  |   +0.57  115 |   +2.30   12 |   +9.20   29 |  DET
  27  Kevin Durant              =  +2.84     1065  |   +2.27   22 |   +0.57   98 |  +10.38   21 |  HOU
  28  Devin Vassell             =  +2.78     1008  |   +0.90   90 |   +1.88   22 |  +13.78   10 |  SAS
  29  Donovan Clingan           =  +2.68      897  |   +1.46   50 |   +1.22   47 |   +6.01   59 |  POR
  30  Sam Hauser                =  +2.61      664  |   +2.70    9 |   -0.09  187 |  +12.80   11 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Patrick Williams          =  +2.57      447  |   +1.36   58 |   +1.21   48 |   +6.84   50 |  CHI
  32  Cedric Coward             =  +2.55     1009  |   +2.48   14 |   +0.07  161 |   +7.85   40 |  MEM
  33  Derrick Jones Jr.         =  +2.52      797  |   -0.46  233 |   +2.98    6 |   -0.32  174 |  DEN
  34  Klay Thompson             =  +2.52      787  |   +1.99   29 |   +0.52  106 |   +5.39   67 |  MIA
  35  Gui Santos                =  +2.51      650  |   +1.51   48 |   +1.00   60 |   +4.41   85 |  GSW
  36  Jayson Tatum              =  +2.46     1015  |   +1.01   81 |   +1.45   35 |  +10.72   19 |  BOS
  37  Jrue Holiday              =  +2.39      804  |   +2.48   15 |   -0.09  186 |   +5.27   69 |  POR
  38  Daniss Jenkins            =  +2.37     1006  |   +1.93   33 |   +0.44  117 |   +5.26   70 |  DET
  39  Cam Spencer               =  +2.31      938  |   +2.33   19 |   -0.02  174 |   +7.56   45 |  MEM
  40  Baylor Scheierman         =  +2.29      608  |   -0.41  226 |   +2.70    7 |  +11.42   15 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Duncan Robinson           =  +2.26      749  |   +2.47   16 |   -0.21  197 |   +5.78   62 |  DET
  42  Ryan Dunn                 =  +2.26      544  |   +0.34  141 |   +1.91   18 |   +4.87   79 |  PHX
  43  Ausar Thompson            =  +2.13      924  |   +1.33   60 |   +0.80   76 |   +5.29   68 |  DET
  44  Day'Ron Sharpe            =  +2.13      833  |   +1.62   43 |   +0.51  109 |   +0.52  150 |  BKN
  45  Joan Beringer             =  +2.11      439  |   +1.96   31 |   +0.15  149 |   +9.76   22 |  MIN
  46  Kris Murray               =  +2.09      582  |   -0.33  219 |   +2.42   10 |  +10.59   20 |  MEM
  47  Kevin Porter Jr.          =  +2.07      236  |   +0.79  101 |   +1.28   45 |  +11.94   13 |  ORL
  48  Jordan Goodwin            =  +2.07      604  |   +1.70   39 |   +0.37  123 |   +4.39   86 |  PHX
  49  Brandin Podziemski        =  +2.04     1033  |   +1.13   70 |   +0.90   65 |   +0.78  147 |  GSW
  50  Trendon Watford           =  +2.03      336  |   -0.97  279 |   +3.01    5 |   +4.82   80 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Zuby Ejiofor              =  +2.03      431  |   +0.88   91 |   +1.14   52 |   +8.87   31 |  ATL
  52  Deni Avdija               =  +2.03     1046  |   +2.22   23 |   -0.19  195 |   +4.37   88 |  POR
  53  Nikola Jokić              =  +1.97     1108  |   +0.62  113 |   +1.35   39 |   +5.22   72 |  DEN
  54  Santi Aldama              =  +1.93      398  |   +2.32   20 |   -0.38  221 |   +9.28   27 |  DAL
  55  Jabari Smith Jr.          =  +1.92      976  |   +1.38   55 |   +0.53  104 |   +9.02   30 |  HOU
  56  Herbert Jones             =  +1.89      750  |   -1.87  332 |   +3.76    3 |   +0.27  155 |  NOP
  57  VJ Edgecombe              =  +1.86     1090  |   +1.36   57 |   +0.50  112 |   +2.46  118 |  PHI
  58  Ace Bailey                =  +1.82     1016  |   +1.53   46 |   +0.29  133 |   -3.13  225 |  UTA
  59  Scottie Barnes            =  +1.82      699  |   +1.03   78 |   +0.78   78 |   +2.70  112 |  TOR
  60  Toumani Camara            =  +1.81     1073  |   -0.07  190 |   +1.88   21 |   +4.28   89 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Josh Hart                 =  +1.80      864  |   +0.00  177 |   +1.80   23 |   +4.05   94 |  NYK
  62  Cameron Johnson           =  +1.77      773  |   +2.17   25 |   -0.40  222 |   +5.76   63 |  DEN
  63  Gary Payton II            =  +1.69      443  |   +0.38  135 |   +1.31   41 |   +4.80   81 |  GSW
  64  Desmond Bane              =  +1.68     1051  |   +0.67  105 |   +1.01   58 |   +3.20  105 |  ORL
  65  Jahmai Mashack            =  +1.65      225  |   +0.35  140 |   +1.31   42 |   +8.86   32 |  MEM
  66  Isaiah Hartenstein        =  +1.58      827  |   +1.62   42 |   -0.04  178 |   +4.88   77 |  OKC
  67  LeBron James              =  +1.57      811  |   +0.79  100 |   +0.78   80 |   +2.71  111 |  PHI
  68  Pascal Siakam             =  +1.51      978  |   +1.27   62 |   +0.24  141 |   +3.34  103 |  IND
  69  Ajay Mitchell             =  +1.45      722  |   +0.61  114 |   +0.84   72 |   +5.54   65 |  OKC
  70  Jakob Poeltl              =  +1.44      700  |   +0.88   92 |   +0.56  100 |   +1.63  131 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Trey Lyles                =  +1.43      715  |   +1.44   52 |   -0.00  171 |   +7.12   47 |  MIN
  72  Davion Mitchell           =  +1.42     1113  |   +2.33   18 |   -0.92  263 |   +1.81  128 |  MIA
  73  Goga Bitadze              =  +1.41      473  |   +0.76  102 |   +0.64   88 |   +4.44   84 |  ORL
  74  Aaron Wiggins             =  +1.39      670  |   -0.23  206 |   +1.62   31 |   +3.97   95 |  ATL
  75  Christian Braun           =  +1.37      947  |   +1.11   72 |   +0.26  138 |   +5.75   64 |  DEN
  76  Jalen Slawson             =  +1.36      428  |   +1.24   65 |   +0.13  156 |   +4.06   93 |  IND
  77  Bam Adebayo               =  +1.36     1092  |   +1.57   45 |   -0.20  196 |   +2.00  127 |  MIA
  78  Kyrie Irving              =  +1.36      615  |   +0.94   87 |   +0.41  121 |   +3.96   96 |  DAL
  79  Franz Wagner              =  +1.35      818  |   +1.07   76 |   +0.28  135 |   +2.38  122 |  ORL
  80  Gradey Dick               =  +1.34      387  |   +0.18  155 |   +1.16   51 |   +0.81  146 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Jonathan Kuminga          =  +1.32      980  |   +0.04  172 |   +1.28   44 |   +6.61   53 |  MIN
  82  Marcus Smart              =  +1.29      573  |   -0.46  232 |   +1.75   25 |   +8.71   33 |  HOU
  83  Noa Essengue              =  +1.26      380  |   +1.33   61 |   -0.07  183 |   +3.89   97 |  CHI
  84  Dean Wade                 =  +1.24      526  |   +1.09   74 |   +0.15  151 |   +3.44  102 |  PHI
  85  Bobby Portis Jr.          =  +1.24      585  |   +0.64  109 |   +0.60   95 |   +2.48  117 |  MIA
  86  Matisse Thybulle          =  +1.24      753  |   +0.55  118 |   +0.69   85 |   +8.48   35 |  LAL
  87  Shai Gilgeous-Alexander   =  +1.21     1072  |   +2.54   12 |   -1.34  299 |   +4.38   87 |  OKC
  88  Wendell Carter Jr.        =  +1.16      975  |   +0.53  119 |   +0.64   91 |   +2.51  116 |  ORL
  89  Josh Green                =  +1.14      397  |   +0.36  139 |   +0.78   79 |   -1.03  191 |  UTA
  90  Taylor Hendricks          =  +1.14      528  |   +1.10   73 |   +0.04  166 |   +5.17   73 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Brook Lopez               =  +1.12      774  |   -0.63  250 |   +1.75   26 |   -2.75  217 |  LAC
  92  Tyrese Haliburton         =  +1.11      214  |   +0.57  116 |   +0.54  103 |   +9.65   23 |  IND
  93  Alex Sarr                 =  +1.07      859  |   -0.59  246 |   +1.66   30 |   -3.04  223 |  WAS
  94  Nic Claxton               =  +1.04      493  |   +0.13  159 |   +0.91   64 |   +1.47  134 |  CHI
  95  Zion Williamson           =  +0.97     1013  |   +1.69   41 |   -0.72  245 |   -3.40  227 |  NOP
  96  Morez Johnson Jr.         =  +0.95      608  |   -0.24  207 |   +1.19   49 |   +4.88   78 |  DAL
  97  Christian Anderson        =  +0.95      533  |   +0.39  131 |   +0.56   99 |   +1.59  132 |  CHA
  98  Miles Bridges             =  +0.94      965  |   +1.00   82 |   -0.05  180 |   -2.11  205 |  PHX
  99  Bennett Stirtz            =  +0.92      696  |   +0.05  170 |   +0.88   67 |   +3.44  101 |  OKC
 100  Tari Eason                =  +0.92      751  |   +0.38  136 |   +0.54  101 |   +8.20   37 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Aday Mara                 =  +0.90      691  |   +1.01   80 |   -0.11  189 |   +4.14   91 |  OKC
 102  Collin Murray-Boyles      =  +0.89      646  |   +1.24   64 |   -0.35  216 |   +0.55  149 |  TOR
 103  Ty Jerome                 =  +0.88      554  |   -1.10  289 |   +1.97   17 |   +5.89   61 |  MEM
 104  Collin Gillespie          =  +0.86      686  |   +1.26   63 |   -0.40  223 |   +1.54  133 |  PHX
 105  Corey Kispert             =  +0.85      415  |   +0.43  129 |   +0.42  120 |   +6.34   55 |  ATL
 106  Brandon Miller            =  +0.82      953  |   +1.38   56 |   -0.56  234 |   -1.10  192 |  CHA
 107  Joel Embiid               =  +0.82      727  |   -0.01  182 |   +0.83   73 |   +2.44  120 |  PHI
 108  Giannis Antetokounmpo     =  +0.81      992  |   +0.85   97 |   -0.04  179 |   +2.04  126 |  MIA
 109  Danny Wolf                =  +0.81      678  |   +0.30  145 |   +0.50  111 |   -0.96  188 |  BKN
 110  James Harden              =  +0.80     1055  |   +0.16  157 |   +0.64   89 |   -0.21  170 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Buddy Hield               =  +0.78      579  |   +0.65  107 |   +0.13  155 |   +0.04  160 |  CHI
 112  Caleb Martin              =  +0.77      573  |   +1.85   35 |   -1.08  278 |   +6.08   58 |  DAL
 113  Daniel Gafford            =  +0.77      780  |   +2.49   13 |   -1.72  317 |   +4.11   92 |  DAL
 114  Jake LaRavia              =  +0.75      838  |   -0.62  249 |   +1.37   37 |   +6.33   56 |  LAL
 115  Jarrett Allen             =  +0.75      844  |   +0.96   84 |   -0.22  198 |   +0.48  151 |  CLE
 116  Jusuf Nurkić              =  +0.72      253  |   +1.06   77 |   -0.34  213 |   -0.62  181 |  UTA
 117  Quentin Grimes            =  +0.72      910  |   +0.36  138 |   +0.35  125 |   +4.96   76 |  LAL
 118  Jerami Grant              =  +0.70      545  |   +0.39  130 |   +0.31  131 |   +6.65   52 |  MEM
 119  Adem Bona                 =  +0.70      369  |   +0.38  132 |   +0.32  130 |   +0.57  148 |  PHI
 120  Zyon Pullin               =  +0.69      236  |   -0.10  192 |   +0.79   77 |   +7.59   44 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Mo Bamba                  =  +0.69      341  |   +0.21  152 |   +0.48  115 |   -2.08  204 |  UTA
 122  Dennis Schröder           =  +0.66      530  |   -0.33  217 |   +0.99   62 |   +0.83  143 |  CHA
 123  Luka Garza                =  +0.65      374  |   +0.98   83 |   -0.34  212 |   +8.00   39 |  BOS
 124  Ryan Kalkbrenner          =  +0.65      583  |   +1.89   34 |   -1.24  295 |   +0.83  144 |  CHA
 125  Onyeka Okongwu            =  +0.61      972  |   +0.28  148 |   +0.33  127 |   +1.45  135 |  ATL
 126  Javonte Green             =  +0.60      454  |   -0.49  236 |   +1.09   54 |   +4.51   83 |  DET
 127  Khaman Maluach            =  +0.60      651  |   +1.34   59 |   -0.74  248 |   -0.08  165 |  PHX
 128  Isaiah Joe                =  +0.56      564  |   +1.42   53 |   -0.87  258 |   +3.17  106 |  DET
 129  Olivier-Maxence Prosper   =  +0.55      257  |   +0.45  127 |   +0.10  159 |   +6.50   54 |  MEM
 130  Alijah Martin             =  +0.55      415  |   -0.45  231 |   +1.00   61 |   -0.06  164 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Jaylen Clark              =  +0.53      242  |   -0.37  222 |   +0.90   66 |   +7.02   48 |  MIN
 132  Jordan Hawkins            =  +0.52      249  |   +0.83   98 |   -0.31  207 |   +1.80  130 |  CHI
 133  Ayo Dosunmu               =  +0.52     1129  |   -0.82  265 |   +1.34   40 |   +5.12   74 |  MIN
 134  Reed Sheppard             =  +0.47      564  |   +0.87   94 |   -0.40  224 |   +7.00   49 |  HOU
 135  Jordan Walsh              =  +0.44      468  |   +0.12  161 |   +0.32  128 |  +10.77   18 |  BOS
 136  Kevin Huerter             =  +0.43      842  |   -1.65  322 |   +2.08   16 |   +2.44  119 |  DET
 137  Zach Collins              =  +0.42      238  |   +0.07  168 |   +0.35  126 |   -0.82  183 |  CHI
 138  Brandon Williams          =  +0.41      424  |   +1.17   67 |   -0.75  250 |   -0.39  175 |  GSW
 139  Cameron Boozer            =  +0.40      605  |   +1.15   68 |   -0.75  251 |   +5.48   66 |  MEM
 140  Kelly Oubre Jr.           =  +0.39      826  |   +1.12   71 |   -0.73  247 |   +2.29  124 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Max Christie              =  +0.39      480  |   -0.24  208 |   +0.63   93 |   +2.96  109 |  DAL
 142  Jalen Suggs               =  +0.38      702  |   -0.87  270 |   +1.25   46 |   +2.33  123 |  ORL
 143  Allen Graves              =  +0.38      662  |   +0.17  156 |   +0.21  145 |   -0.60  179 |  TOR
 144  Cade Cunningham           =  +0.37      524  |   +0.38  133 |   -0.01  172 |   +2.55  115 |  DET
 145  Jamison Battle            =  +0.34      574  |   +0.33  144 |   +0.02  169 |   +0.17  159 |  TOR
 146  Jared McCain              =  +0.33      963  |   +1.39   54 |   -1.06  275 |   +3.05  107 |  OKC
 147  Naz Reid                  =  +0.32     1029  |   -0.54  240 |   +0.86   71 |   -1.87  199 |  CHA
 148  Isaiah Collier            =  +0.29      330  |   -0.58  244 |   +0.87   70 |   -2.54  214 |  UTA
 149  Keldon Johnson            =  +0.27      582  |   -0.22  203 |   +0.49  114 |   +7.68   42 |  SAS
 150  Ryan Conwell              =  +0.27      601  |   +0.33  143 |   -0.07  181 |   +1.02  140 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Dylan Cardwell            =  +0.24      255  |   -0.30  213 |   +0.54  102 |   -4.86  246 |  SAC
 152  Grant Williams            =  +0.21      405  |   +0.96   86 |   -0.75  249 |   -0.19  168 |  CHA
 153  Tyler Kolek               =  +0.20      321  |   +0.51  121 |   -0.31  208 |   +4.20   90 |  NYK
 154  Immanuel Quickley         =  +0.17      933  |   -0.00  180 |   +0.18  147 |   -0.51  177 |  TOR
 155  Kris Dunn                 =  +0.17      733  |   -0.64  251 |   +0.80   75 |   -2.80  218 |  DEN
 156  Daeqwon Plowden           =  +0.17      220  |   -0.06  189 |   +0.22  142 |   -5.55  260 |  SAC
 157  Bryce McGowens            =  +0.17      303  |   -0.21  201 |   +0.38  122 |   -2.65  216 |  NOP
 158  Jay Huff                  =  +0.14      343  |   -0.91  275 |   +1.05   56 |   +0.91  142 |  IND
 159  OG Anunoby                =  +0.14      865  |   -0.29  212 |   +0.43  118 |   +1.80  129 |  NYK
 160  Kenrich Williams          =  +0.10      771  |   -0.56  243 |   +0.66   86 |   +2.65  113 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Craig Porter Jr.          =  +0.08      309  |   -0.20  200 |   +0.28  136 |   -0.06  163 |  CLE
 162  Terrence Shannon Jr       =  +0.08      568  |   +0.48  123 |   -0.40  225 |   +5.10   75 |  MIN
 163  Jericho Sims              =  +0.06      217  |   -0.13  193 |   +0.19  146 |   -8.75  300 |  MIL
 164  Svi Mykhailiuk            =  +0.04      575  |   +0.46  124 |   -0.42  227 |   -3.87  234 |  UTA
 165  Larry Nance Jr.           =  +0.02      354  |   -1.02  282 |   +1.03   57 |   +2.12  125 |  IND
 166  T.J. McConnell            =  +0.00      287  |   +0.02  173 |   -0.01  173 |   +0.31  154 |  IND
 167  Dillon Brooks             =  -0.02      787  |   +1.18   66 |   -1.20  291 |   -4.17  236 |  PHX
 168  Julius Randle             =  -0.04     1121  |   +0.88   93 |   -0.92  264 |   -3.59  230 |  BKN
 169  Kyle Filipowski           =  -0.05      208  |   -0.33  218 |   +0.28  137 |   -1.52  197 |  UTA
 170  Dominick Barlow           =  -0.07      290  |   -1.07  285 |   +1.00   59 |   +0.22  158 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Kyle Kuzma                =  -0.08      722  |   -0.72  256 |   +0.64   90 |   -8.17  296 |  MIL
 172  Pete Nance                =  -0.09      345  |   +1.45   51 |   -1.54  309 |   -9.09  304 |  MIL
 173  Tidjane Salaün            =  -0.09      368  |   +0.09  165 |   -0.18  194 |   -2.07  203 |  CHA
 174  Tre Jones                 =  -0.10      655  |   -1.15  294 |   +1.05   55 |   -1.30  196 |  CHI
 175  Donovan Mitchell          =  -0.11     1092  |   +1.99   30 |   -2.09  333 |   -1.29  195 |  CLE
 176  Trae Young                =  -0.13     1123  |   -0.78  262 |   +0.65   87 |   -5.27  256 |  WAS
 177  Norman Powell             =  -0.13      643  |   -0.22  204 |   +0.09  160 |   -6.03  268 |  CHI
 178  Kyshawn George            =  -0.14     1047  |   +1.03   79 |   -1.17  285 |   -4.98  249 |  WAS
 179  Jalen Smith               =  -0.15      613  |   +0.62  112 |   -0.77  253 |   -5.75  261 |  CHI
 180  P.J. Washington           =  -0.16      672  |   -0.52  237 |   +0.36  124 |   +0.26  156 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Nickeil Alexander-Walker  =  -0.16     1013  |   +0.10  163 |   -0.26  204 |   -0.22  171 |  ATL
 182  Josh Dix                  =  -0.17      247  |   -0.91  276 |   +0.74   83 |   -0.81  182 |  OKC
 183  Ryan Rollins              =  -0.18      813  |   -0.65  252 |   +0.46  116 |   -8.45  299 |  MIL
 184  Micah Peavy               =  -0.19      354  |   -0.44  230 |   +0.25  140 |   +0.23  157 |  OKC
 185  Thomas Bryant             =  -0.19      343  |   +0.68  104 |   -0.87  259 |   -2.32  210 |  CLE
 186  Ja Morant                 =  -0.21      523  |   +0.67  106 |   -0.87  260 |   +1.15  137 |  POR
 187  Mikel Brown Jr.           =  -0.21      757  |   -0.73  257 |   +0.52  108 |   -3.87  233 |  BKN
 188  Ja'Kobe Walter            =  -0.22      990  |   +0.65  108 |   -0.87  256 |   -1.87  200 |  TOR
 189  Luke Kennard              =  -0.22      436  |   +0.12  162 |   -0.34  214 |   -0.27  173 |  PHX
 190  Obi Toppin                =  -0.23      609  |   -0.05  187 |   -0.18  192 |   +0.32  153 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Jabari Walker             =  -0.25      378  |   -0.03  184 |   -0.23  199 |   -1.92  201 |  PHI
 192  Amen Thompson             =  -0.27     1009  |   -0.02  183 |   -0.25  202 |   +6.10   57 |  HOU
 193  Grant Nelson              =  -0.28      255  |   -0.03  185 |   -0.25  200 |   -5.30  258 |  BKN
 194  Nikola Jović              =  -0.30      368  |   -0.43  227 |   +0.12  157 |   -1.02  190 |  MIA
 195  Isaiah Jackson            =  -0.30      418  |   +0.83   99 |   -1.13  281 |   -7.63  290 |  LAC
 196  Jordan McLaughlin         =  -0.31      271  |   -0.60  247 |   +0.29  132 |   +3.32  104 |  SAS
 197  Rudy Gobert               =  -0.32      998  |   -1.74  324 |   +1.41   36 |   +4.58   82 |  MIN
 198  Julian Strawther          =  -0.32      290  |   +0.06  169 |   -0.38  220 |   -0.91  187 |  DEN
 199  Jaylen Wells              =  -0.32      879  |   -0.38  224 |   +0.06  162 |   +3.53  100 |  MEM
 200  Karlo Matković            =  -0.35      323  |   -0.88  271 |   +0.53  105 |   -4.64  242 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Al Horford                =  -0.35      467  |   -2.52  341 |   +2.17   15 |   -2.00  202 |  GSW
 202  Tyrese Maxey              =  -0.37     1113  |   +0.24  149 |   -0.61  240 |   -0.27  172 |  PHI
 203  Zaccharie Risacher        =  -0.40      765  |   -0.90  273 |   +0.50  110 |   +1.37  136 |  DAL
 204  Michael Porter Jr.        =  -0.42     1020  |   +0.96   85 |   -1.38  302 |   -4.64  243 |  NOP
 205  Coby White                =  -0.42      536  |   +1.08   75 |   -1.50  308 |   -4.18  237 |  CHA
 206  Tristan da Silva          =  -0.43      919  |   -0.01  181 |   -0.42  226 |   -0.17  167 |  ORL
 207  Quenton Jackson           =  -0.43      441  |   -1.04  284 |   +0.61   94 |   -0.87  185 |  IND
 208  Jevon Carter              =  -0.44      337  |   -0.19  198 |   -0.25  201 |   +0.43  152 |  ORL
 209  Jaylon Tyson              =  -0.47      385  |   -0.14  197 |   -0.33  210 |   -2.92  221 |  CLE
 210  Jaylen Brown              =  -0.55      677  |   -0.70  254 |   +0.15  150 |   -0.17  166 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Keyonte George            =  -0.62     1095  |   +0.33  142 |   -0.95  267 |   -6.00  266 |  UTA
 212  Scoot Henderson           =  -0.62      830  |   -2.13  337 |   +1.51   34 |   +0.01  162 |  POR
 213  Julian Champagnie         =  -0.62     1002  |   +0.38  134 |   -1.00  272 |   +7.81   41 |  SAS
 214  Luguentz Dort             =  -0.63      777  |   +0.45  126 |   -1.08  279 |   -0.60  180 |  ATL
 215  Kobe Sanders              =  -0.64      618  |   +0.50  122 |   -1.14  282 |   -5.82  262 |  LAC
 216  Jaime Jaquez Jr.          =  -0.64      664  |   +0.09  166 |   -0.72  246 |   -9.17  306 |  MIL
 217  Evan Mobley               =  -0.66      717  |   +0.30  146 |   -0.97  268 |   -2.24  208 |  CLE
 218  Tim Hardaway Jr.          =  -0.68      253  |   -0.35  221 |   -0.33  209 |   -2.84  219 |  MIA
 219  Meleek Thomas             =  -0.68      593  |   +0.93   88 |   -1.61  313 |   -2.44  212 |  CLE
 220  Will Riley                =  -0.70      434  |   -1.12  290 |   +0.43  119 |   -6.99  284 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Bones Hyland              =  -0.71      522  |   +1.14   69 |   -1.85  323 |   +2.98  108 |  MIN
 222  Emanuel Sharp             =  -0.71      533  |   -0.83  266 |   +0.11  158 |   -9.78  313 |  SAC
 223  Yves Missi                =  -0.72      428  |   -0.73  258 |   +0.01  170 |   -7.96  295 |  NOP
 224  Aaron Gordon              =  -0.73      784  |   +0.44  128 |   -1.17  286 |   +1.09  138 |  LAC
 225  De'Anthony Melton         =  -0.74      558  |   -0.90  274 |   +0.17  148 |   -4.23  238 |  GSW
 226  Miles McBride             =  -0.74      378  |   -0.38  223 |   -0.36  217 |   +0.02  161 |  NYK
 227  Javon Small               =  -0.74      477  |   +1.57   44 |   -2.32  339 |   +1.02  139 |  MEM
 228  Jalen Brunson             =  -0.81     1097  |   -0.48  235 |   -0.33  211 |   +0.97  141 |  NYK
 229  CJ McCollum               =  -0.82      387  |   -0.23  205 |   -0.59  237 |   +0.81  145 |  ATL
 230  Braden Smith              =  -0.82      264  |   -1.46  313 |   +0.64   92 |   -6.50  277 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Domantas Sabonis          =  -0.85      928  |   +0.52  120 |   -1.37  301 |  -12.24  330 |  SAC
 232  Jalen Johnson             =  -0.87      694  |   -1.01  281 |   +0.14  153 |   -1.17  194 |  ATL
 233  Tre Johnson               =  -0.88      566  |   -0.52  238 |   -0.36  219 |   -6.80  282 |  WAS
 234  Peyton Watson             =  -0.89      755  |   -0.33  220 |   -0.56  233 |   -2.23  207 |  CLE
 235  Grayson Allen             =  -0.89      764  |   -0.04  186 |   -0.85  255 |   -3.07  224 |  CHA
 236  Keon Ellis                =  -0.89      543  |   -1.15  293 |   +0.26  139 |   -6.23  271 |  BKN
 237  Aaron Nesmith             =  -0.91      847  |   -0.13  194 |   -0.77  252 |   -0.55  178 |  IND
 238  Carter Bryant             =  -0.95      563  |   -0.47  234 |   -0.48  231 |   +3.85   98 |  SAS
 239  Anthony Davis             =  -0.97      934  |   +0.29  147 |   -1.26  297 |   -6.52  278 |  WAS
 240  Robert Williams III       =  -1.03      427  |   +0.86   95 |   -1.89  324 |   -3.56  229 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Georges Niang             =  -1.04      583  |   +0.18  154 |   -1.22  294 |   -2.60  215 |  GSW
 242  Jarred Vanderbilt         =  -1.04      247  |   -1.26  300 |   +0.22  143 |   -4.56  241 |  LAL
 243  Matas Buzelis             =  -1.08      900  |   +0.56  117 |   -1.64  315 |   -6.22  270 |  CHI
 244  Jordan Poole              =  -1.09      557  |   +0.64  110 |   -1.74  319 |   -6.50  276 |  BKN
 245  Scotty Pippen Jr.         =  -1.10      268  |   -1.07  286 |   -0.03  176 |   -2.84  220 |  MEM
 246  Myron Gardner             =  -1.10      264  |   -0.99  280 |   -0.12  190 |   -5.02  251 |  MIA
 247  Isaac Okoro               =  -1.12      806  |   -0.85  268 |   -0.27  205 |   -6.32  273 |  CHI
 248  Rui Hachimura             =  -1.15      738  |   +0.00  178 |   -1.15  283 |   -6.38  275 |  DEN
 249  Malik Monk                =  -1.15      438  |   -0.54  242 |   -0.61  239 |  -11.27  322 |  SAC
 250  Hugo González             =  -1.17      448  |   -1.88  333 |   +0.71   84 |   +2.63  114 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jase Richardson           =  -1.17      280  |   -1.39  308 |   +0.22  144 |   -5.04  252 |  ORL
 252  Trey Murphy III           =  -1.18      792  |   +0.22  151 |   -1.40  305 |   -6.07  269 |  BKN
 253  Keaton Wagler             =  -1.18      676  |   -1.15  295 |   -0.02  175 |   -6.78  281 |  LAC
 254  AJ Dybantsa               =  -1.18      997  |   -0.32  216 |   -0.87  257 |   -7.24  286 |  WAS
 255  Saddiq Bey                =  -1.19      966  |   +0.01  174 |   -1.21  293 |   -5.05  254 |  NOP
 256  Kentavious Caldwell-Pope  =  -1.20      760  |   -0.26  210 |   -0.93  265 |   -2.41  211 |  PHI
 257  Josh Giddey               =  -1.22      862  |   +0.85   96 |   -2.07  332 |   -7.09  285 |  CHI
 258  Keegan Murray             =  -1.24      522  |   -0.60  248 |   -0.63  242 |  -12.02  327 |  SAC
 259  Brandon Ingram            =  -1.25      451  |   -1.28  301 |   +0.03  168 |  -10.30  316 |  LAC
 260  Mitchell Robinson         =  -1.25      476  |   -1.84  329 |   +0.59   96 |   +3.56   99 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Egor Dëmin                =  -1.27      569  |   +0.64  111 |   -1.91  325 |   -6.02  267 |  BKN
 262  Brayden Burries           =  -1.28      862  |   +0.14  158 |   -1.42  306 |  -10.90  321 |  MIL
 263  Anfernee Simons           =  -1.28      714  |   -0.77  260 |   -0.51  232 |   -2.44  213 |  PHI
 264  Dejounte Murray           =  -1.28      523  |   -0.09  191 |   -1.19  288 |   -6.60  279 |  PHX
 265  Anthony Black             =  -1.29      882  |   -0.31  215 |   -0.98  269 |   -1.01  189 |  ORL
 266  Darryn Peterson           =  -1.34      826  |   -1.31  302 |   -0.04  177 |   -7.82  293 |  UTA
 267  Ivica Zubac               =  -1.36      734  |   -0.43  228 |   -0.93  266 |   -1.84  198 |  IND
 268  Gary Trent Jr.            =  -1.38      238  |   -1.12  291 |   -0.26  203 |  -11.30  323 |  POR
 269  Tyrese Proctor            =  -1.39      498  |   +0.01  175 |   -1.40  303 |   -5.94  265 |  CLE
 270  Sion James                =  -1.39      643  |   -1.43  312 |   +0.04  164 |   -4.70  244 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Walter Clayton Jr.        =  -1.41      476  |   -0.14  196 |   -1.27  298 |   -0.85  184 |  DAL
 272  Myles Turner              =  -1.43      497  |   -1.35  305 |   -0.08  185 |  -11.67  325 |  MIL
 273  Trevon Brazile            =  -1.45      450  |   -0.86  269 |   -0.59  236 |   -4.08  235 |  DEN
 274  James Wiseman             =  -1.45      215  |   -2.63  342 |   +1.18   50 |   -8.85  302 |  NYK
 275  Khris Middleton           =  -1.45      321  |   -1.38  307 |   -0.07  182 |   -9.59  311 |  WAS
 276  Jarace Walker             =  -1.46      381  |   -1.33  304 |   -0.12  191 |   -4.28  239 |  IND
 277  Sandro Mamukelashvili     =  -1.47      654  |   -0.28  211 |   -1.20  289 |   -0.19  169 |  LAL
 278  Zach LaVine               =  -1.47      756  |   +0.09  164 |   -1.57  310 |  -13.07  336 |  SAC
 279  Andre Drummond            =  -1.48      283  |   -2.00  335 |   +0.52  107 |   -5.05  253 |  NYK
 280  Pelle Larsson             =  -1.48      788  |   -1.62  318 |   +0.14  154 |   -0.48  176 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Jaxson Hayes              =  -1.48      675  |   -1.53  314 |   +0.04  165 |   -9.16  305 |  UTA
 282  Harrison Barnes           =  -1.49      398  |   -1.77  327 |   +0.28  134 |   +2.75  110 |  SAS
 283  Ousmane Dieng             =  -1.50      417  |   +0.69  103 |   -2.20  335 |  -12.31  331 |  MIL
 284  Charles Bassey            =  -1.51      561  |   -0.79  263 |   -0.72  244 |   -4.74  245 |  GSW
 285  Oso Ighodaro              =  -1.51      689  |   -1.07  287 |   -0.44  228 |   -5.91  264 |  PHX
 286  Noah Clowney              =  -1.52      709  |   +0.07  167 |   -1.59  311 |   -7.30  287 |  BKN
 287  Moussa Diabaté            =  -1.58      771  |   -2.86  343 |   +1.28   43 |   -5.45  259 |  CHA
 288  Draymond Green            =  -1.58      622  |   -0.96  277 |   -0.61  241 |   -4.98  248 |  GSW
 289  Leaky Black               =  -1.59      397  |   -2.17  338 |   +0.59   97 |  -12.97  334 |  SAC
 290  Chaney Johnson            =  -1.65      248  |   -2.40  340 |   +0.75   81 |  -14.03  341 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Nolan Traore              =  -1.69      312  |   +0.37  137 |   -2.06  331 |  -10.44  318 |  BKN
 292  Baba Miller               =  -1.69      328  |   -0.21  202 |   -1.48  307 |  -10.38  317 |  LAC
 293  Bilal Coulibaly           =  -1.69      750  |   -0.52  239 |   -1.17  284 |   -7.72  291 |  WAS
 294  Ronald Holland II         =  -1.72      483  |   -1.87  331 |   +0.15  152 |   -2.15  206 |  DET
 295  Devin Booker              =  -1.76     1127  |   -0.00  179 |   -1.75  320 |   -4.91  247 |  PHX
 296  Jayson Kent               =  -1.77      307  |   -1.70  323 |   -0.07  184 |   -6.97  283 |  POR
 297  RJ Barrett                =  -1.78      773  |   -1.41  311 |   -0.36  218 |   -5.27  257 |  TOR
 298  Marvin Bagley III         =  -1.79      407  |   -0.72  255 |   -1.07  277 |   -7.89  294 |  DEN
 299  Jaylin Williams           =  -1.80      207  |   -0.76  259 |   -1.05  274 |   -8.44  298 |  OKC
 300  Bub Carrington            =  -1.81      404  |   -0.20  199 |   -1.61  314 |  -10.10  315 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Jose Alvarado             =  -1.83      310  |   -1.86  330 |   +0.04  167 |   -7.35  288 |  NYK
 302  Josh Okogie               =  -1.83      513  |   -2.94  344 |   +1.11   53 |   -9.71  312 |  UTA
 303  Deandre Ayton             =  -1.84      323  |   -0.59  245 |   -1.25  296 |  -11.46  324 |  WAS
 304  Jamal Cain                =  -1.85      306  |   -1.89  334 |   +0.05  163 |   -7.53  289 |  ORL
 305  Nikola Vučević            =  -1.85      468  |   -0.83  267 |   -1.02  273 |   -3.74  231 |  ORL
 306  Derik Queen               =  -1.85      732  |   -1.26  299 |   -0.59  238 |   -6.31  272 |  NOP
 307  Mikal Bridges             =  -1.92      981  |   -1.65  321 |   -0.28  206 |   -1.12  193 |  NYK
 308  Kasparas Jakučionis       =  -1.93      396  |   -1.58  315 |   -0.35  215 |  -12.84  333 |  MIL
 309  Jamal Shead               =  -2.01      752  |   -0.24  209 |   -1.77  321 |   -4.99  250 |  TOR
 310  Nate Ament                =  -2.05      542  |   +0.22  150 |   -2.27  337 |  -13.87  340 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Lauri Markkanen           =  -2.08      537  |   -0.05  188 |   -2.02  328 |  -10.82  320 |  UTA
 312  Ziaire Williams           =  -2.09      649  |   +0.19  153 |   -2.28  338 |   -0.87  186 |  LAL
 313  Bogdan Bogdanović         =  -2.13      308  |   +0.12  160 |   -2.26  336 |   -3.50  228 |  HOU
 314  Tyler Herro               =  -2.13      888  |   +0.46  125 |   -2.59  341 |  -11.71  326 |  MIL
 315  Naji Marshall             =  -2.13      603  |   -2.03  336 |   -0.10  188 |   -3.00  222 |  DAL
 316  Kel'el Ware               =  -2.17      815  |   -1.19  297 |   -0.98  270 |  -12.14  328 |  MIL
 317  Royce O'Neale             =  -2.22      370  |   -1.76  326 |   -0.46  230 |   -9.47  309 |  CHA
 318  Spencer Jones             =  -2.23      216  |   -1.41  310 |   -0.82  254 |  -16.70  344 |  DEN
 319  John Collins              =  -2.28      784  |   -1.08  288 |   -1.20  292 |   -2.29  209 |  DET
 320  Collin Sexton             =  -2.30      548  |   -1.40  309 |   -0.90  261 |   -3.35  226 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Leonard Miller            =  -2.30      246  |   -1.24  298 |   -1.06  276 |  -12.42  332 |  CHI
 322  Max Strus                 =  -2.32      662  |   -1.64  319 |   -0.68  243 |  -10.52  319 |  LAC
 323  DeMar DeRozan             =  -2.36      538  |   -1.16  296 |   -1.20  290 |   -6.61  280 |  DEN
 324  Kingston Flemings         =  -2.38      740  |   -0.43  229 |   -1.95  326 |   -4.50  240 |  ATL
 325  Jock Landale              =  -2.42      303  |   -0.30  214 |   -2.12  334 |   -8.97  303 |  ATL
 326  Caleb Wilson              =  -2.43      348  |   -0.40  225 |   -2.04  329 |  -13.73  339 |  CHI
 327  Moritz Wagner             =  -2.44      360  |   -1.31  303 |   -1.13  280 |  -13.35  337 |  BKN
 328  Darius Acuff Jr.          =  -2.45     1128  |   -0.78  261 |   -1.67  316 |  -13.03  335 |  SAC
 329  Will Richard              =  -2.49      528  |   -0.69  253 |   -1.80  322 |   -8.19  297 |  GSW
 330  Mario Hezonja             =  -2.57      411  |   -0.97  278 |   -1.60  312 |   -9.22  307 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Brice Sensabaugh          =  -2.62      683  |   -0.89  272 |   -1.73  318 |   -9.55  310 |  UTA
 332  Payton Pritchard          =  -2.64      832  |   -1.64  320 |   -1.00  271 |   +2.42  121 |  BOS
 333  Isaiah Stewart            =  -2.65      543  |   -1.75  325 |   -0.90  262 |   -3.78  232 |  MEM
 334  Jaren Jackson Jr.         =  -2.78      237  |   -0.80  264 |   -1.98  327 |  -18.02  345 |  UTA
 335  De'Andre Hunter           =  -2.87      981  |   -2.28  339 |   -0.58  235 |  -13.70  338 |  SAC
 336  Precious Achiuwa          =  -2.96      692  |   -1.59  316 |   -1.37  300 |  -15.20  342 |  SAC
 337  AJ Green                  =  -2.99      584  |   -1.81  328 |   -1.18  287 |  -15.45  343 |  MIL
 338  Jalen Green               =  -3.01      877  |   -1.62  317 |   -1.40  304 |   -9.27  308 |  NOP
 339  Yaxel Lendeborg           =  -3.08     1061  |   -1.03  283 |   -2.05  330 |   -5.83  263 |  GSW
 340  Darius Garland            =  -3.43      877  |   +0.01  176 |   -3.44  344 |  -10.04  314 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Jeremiah Fears            =  -3.53     1059  |   -0.54  241 |   -2.99  343 |   -8.79  301 |  NOP
 342  Luke Kornet               =  -3.84      478  |   -1.37  306 |   -2.46  340 |   -5.16  255 |  SAS
 343  Nique Clifford            =  -3.97      384  |   -1.13  292 |   -2.84  342 |  -12.17  329 |  OKC
 344  Andrew Wiggins            =  -4.21      716  |   -0.14  195 |   -4.08  345 |   -7.73  292 |  MIA
 345  Sidy Cissoko              =  -4.28      803  |   -4.10  345 |   -0.18  193 |   -6.34  274 |  POR
```
