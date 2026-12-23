# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-22. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 22 Tuesday, 436 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 184+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.5 points
per 48 minutes; pace = 97.8 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.00      888  |   +2.48   18 |   +4.52    1 |  +20.76    1 |  SAS
   2  De'Aaron Fox              =  +4.88      653  |   +2.65   14 |   +2.23   14 |  +19.29    2 |  SAS
   3  Stephen Curry             =  +4.72      450  |   +1.67   42 |   +3.05    7 |  +11.94   14 |  GSW
   4  Luka Dončić               =  +4.66      873  |   +3.73    1 |   +0.93   67 |  +11.61   16 |  LAL
   5  Alex Caruso               =  +4.32      429  |   +1.12   74 |   +3.20    5 |  +14.31    8 |  OKC
   6  Zach Edey                 =  +4.22      514  |   +0.04  173 |   +4.18    3 |  +14.89    6 |  MEM
   7  Derrick White             =  +4.12      820  |   +2.80   10 |   +1.32   40 |  +13.86    9 |  BOS
   8  Cooper Flagg              =  +4.00      945  |   +2.15   26 |   +1.85   18 |   +7.18   49 |  DAL
   9  Paul George               =  +3.81      690  |   +2.95    6 |   +0.86   70 |  +15.57    5 |  BOS
  10  Dylan Harper              =  +3.79      730  |   +2.13   27 |   +1.66   22 |  +15.92    4 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Dyson Daniels             =  +3.72      908  |   -0.47  231 |   +4.19    2 |   +6.42   60 |  ATL
  12  Walker Kessler            =  +3.69      898  |   +2.67   12 |   +1.01   61 |  +11.13   20 |  LAL
  13  Landry Shamet             =  +3.67      768  |   +1.51   52 |   +2.16   15 |   +8.84   37 |  NYK
  14  Neemias Queta             =  +3.57      609  |   +1.15   70 |   +2.42   11 |  +16.55    3 |  BOS
  15  Klay Thompson             =  +3.45      697  |   +2.91    8 |   +0.53  111 |  +10.04   28 |  MIA
  16  Karl-Anthony Towns        =  +3.39      887  |   +3.37    2 |   +0.02  170 |   +7.34   45 |  NYK
  17  Alperen Sengun            =  +3.38      863  |   +2.73   11 |   +0.65   96 |  +12.69   12 |  HOU
  18  Sam Hauser                =  +3.37      616  |   +2.66   13 |   +0.71   87 |  +14.69    7 |  BOS
  19  Cam Spencer               =  +3.36      806  |   +1.98   31 |   +1.37   36 |   +9.54   31 |  MEM
  20  Damian Lillard            =  +3.17      540  |   +1.65   43 |   +1.52   27 |   +9.30   33 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Jordan Goodwin            =  +3.13      531  |   +2.51   15 |   +0.62  101 |   +8.58   40 |  PHX
  22  Paul Reed                 =  +3.10      569  |   +1.28   63 |   +1.82   19 |  +10.46   24 |  DET
  23  Fred VanVleet             =  +3.04      713  |   +3.04    4 |   -0.00  175 |  +13.74   10 |  HOU
  24  Jaden McDaniels           =  +3.01      992  |   +1.87   36 |   +1.15   49 |   +8.87   36 |  MIN
  25  Jabari Smith Jr.          =  +2.98      914  |   +2.27   21 |   +0.71   86 |  +11.51   17 |  HOU
  26  LaMelo Ball               =  +2.90      678  |   +0.98   84 |   +1.92   17 |  +10.21   26 |  MIN
  27  Austin Reaves             =  +2.90      834  |   +2.50   16 |   +0.40  122 |   +9.44   32 |  LAL
  28  Andrew Nembhard           =  +2.84      818  |   +2.07   30 |   +0.77   76 |   +4.85   83 |  IND
  29  Stephon Castle            =  +2.82      944  |   +1.97   32 |   +0.85   71 |  +13.25   11 |  SAS
  30  Kevin Durant              =  +2.79      966  |   +2.10   28 |   +0.70   89 |  +11.42   18 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Deni Avdija               =  +2.68      897  |   +2.81    9 |   -0.13  192 |   +6.05   65 |  POR
  32  Jayson Tatum              =  +2.65      910  |   +1.35   60 |   +1.30   42 |  +10.53   23 |  BOS
  33  Patrick Williams          =  +2.57      441  |   +1.44   55 |   +1.13   52 |   +6.69   53 |  CHI
  34  Giannis Antetokounmpo     =  +2.49      870  |   +1.58   47 |   +0.91   69 |   +7.00   51 |  MIA
  35  Daniss Jenkins            =  +2.41      919  |   +1.68   41 |   +0.73   82 |   +6.01   67 |  DET
  36  Jamal Murray              =  +2.39      933  |   +2.26   22 |   +0.12  158 |   +5.88   69 |  DEN
  37  Ausar Thompson            =  +2.37      840  |   +1.63   44 |   +0.73   81 |   +6.49   59 |  DET
  38  Jrue Holiday              =  +2.31      680  |   +2.20   25 |   +0.11  160 |   +6.37   61 |  POR
  39  Nic Claxton               =  +2.22      411  |   +0.70  100 |   +1.52   29 |   +6.15   62 |  CHI
  40  Corey Kispert             =  +2.16      345  |   +1.07   79 |   +1.09   55 |  +11.68   15 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Donovan Clingan           =  +2.16      795  |   +1.55   49 |   +0.61  103 |   +5.72   72 |  POR
  42  Baylor Scheierman         =  +2.15      548  |   -0.57  239 |   +2.72    8 |  +11.09   21 |  BOS
  43  Joan Beringer             =  +2.08      439  |   +2.08   29 |   +0.00  173 |   +9.99   29 |  MIN
  44  VJ Edgecombe              =  +2.07      963  |   +1.59   45 |   +0.47  118 |   +2.10  122 |  PHI
  45  Day'Ron Sharpe            =  +2.04      723  |   +1.46   54 |   +0.58  106 |   +1.49  136 |  BKN
  46  Ajay Mitchell             =  +2.00      722  |   +0.70  101 |   +1.30   41 |   +5.14   77 |  OKC
  47  Zuby Ejiofor              =  +2.00      335  |   +0.65  105 |   +1.35   38 |  +11.29   19 |  ATL
  48  Ryan Dunn                 =  +1.98      471  |   +0.38  137 |   +1.60   23 |   +5.78   71 |  PHX
  49  Brandin Podziemski        =  +1.93      895  |   +1.42   57 |   +0.51  116 |   +1.24  140 |  GSW
  50  Bobby Portis Jr.          =  +1.89      533  |   +0.52  118 |   +1.38   35 |   +6.00   68 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Allen Graves              =  +1.87      586  |   +1.36   59 |   +0.52  114 |   +3.83   95 |  TOR
  52  Jahmai Mashack            =  +1.84      219  |   +0.44  125 |   +1.40   33 |  +10.24   25 |  MEM
  53  Duncan Robinson           =  +1.82      665  |   +2.21   24 |   -0.39  208 |   +6.10   64 |  DET
  54  Santi Aldama              =  +1.79      316  |   +1.77   39 |   +0.03  169 |   +9.08   35 |  DAL
  55  Daniel Gafford            =  +1.78      680  |   +2.98    5 |   -1.20  289 |   +5.29   75 |  DAL
  56  Cedric Coward             =  +1.73      889  |   +2.33   19 |   -0.60  233 |   +6.60   54 |  MEM
  57  Devin Vassell             =  +1.69      883  |   -0.06  188 |   +1.75   20 |  +12.17   13 |  SAS
  58  Bennett Stirtz            =  +1.66      594  |   +0.48  120 |   +1.18   48 |   +4.98   82 |  OKC
  59  Sam Merrill               =  +1.66      597  |   +0.72   99 |   +0.94   66 |   +2.18  119 |  CLE
  60  Nikola Jokić              =  +1.63      976  |   +0.26  147 |   +1.37   37 |   +4.50   86 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Christian Braun           =  +1.62      844  |   +1.37   58 |   +0.25  138 |   +5.64   73 |  DEN
  62  Gary Payton II            =  +1.61      379  |   +0.11  163 |   +1.50   30 |   +6.03   66 |  GSW
  63  Cameron Johnson           =  +1.55      668  |   +1.82   37 |   -0.27  202 |   +5.06   81 |  DEN
  64  Zion Williamson           =  +1.51      944  |   +2.27   20 |   -0.76  247 |   -2.13  199 |  NOP
  65  Franz Wagner              =  +1.51      818  |   +0.78   97 |   +0.72   83 |   +2.81  111 |  ORL
  66  Trey Lyles                =  +1.49      621  |   +1.28   64 |   +0.21  148 |   +7.96   43 |  MIN
  67  Shai Gilgeous-Alexander   =  +1.48      964  |   +2.93    7 |   -1.44  308 |   +3.53  102 |  OKC
  68  Josh Green                =  +1.43      397  |   +0.43  128 |   +1.00   62 |   -0.73  171 |  UTA
  69  Ayo Dosunmu               =  +1.42      991  |   -0.87  262 |   +2.28   13 |   +6.81   52 |  MIN
  70  Kyrie Irving              =  +1.41      615  |   +1.26   65 |   +0.15  155 |   +3.96   93 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Tyrese Haliburton         =  +1.39      214  |   +0.67  104 |   +0.72   84 |  +10.65   22 |  IND
  72  Herbert Jones             =  +1.38      693  |   -1.76  324 |   +3.14    6 |   -0.73  173 |  NOP
  73  Alijah Martin             =  +1.38      361  |   -0.05  186 |   +1.43   32 |   +4.27   88 |  TOR
  74  Quentin Grimes            =  +1.36      790  |   -0.21  202 |   +1.57   25 |   +7.24   47 |  LAL
  75  Josh Hart                 =  +1.36      755  |   -0.04  181 |   +1.39   34 |   +3.75   98 |  NYK
  76  Noa Essengue              =  +1.32      352  |   +1.51   53 |   -0.19  198 |   +4.03   91 |  CHI
  77  Ryan Kalkbrenner          =  +1.31      486  |   +1.75   40 |   -0.44  218 |   +1.67  132 |  CHA
  78  Taylor Hendricks          =  +1.31      455  |   +1.21   68 |   +0.10  163 |   +6.15   63 |  MEM
  79  Aaron Wiggins             =  +1.28      670  |   -0.27  212 |   +1.55   26 |   +4.02   92 |  ATL
  80  Goga Bitadze              =  +1.25      473  |   +0.57  114 |   +0.68   93 |   +4.70   85 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Davion Mitchell           =  +1.24      987  |   +1.95   34 |   -0.71  242 |   +4.10   90 |  MIA
  82  Scottie Barnes            =  +1.22      699  |   +0.46  121 |   +0.77   79 |   +1.72  131 |  TOR
  83  Trendon Watford           =  +1.22      291  |   -1.33  300 |   +2.55    9 |   +1.75  129 |  NOP
  84  Gui Santos                =  +1.22      539  |   +2.50   17 |   -1.28  296 |   +2.15  121 |  GSW
  85  Ace Bailey                =  +1.21      920  |   +1.14   71 |   +0.07  166 |   -4.69  242 |  UTA
  86  Olivier-Maxence Prosper   =  +1.20      241  |   +0.61  109 |   +0.60  104 |  +10.18   27 |  MEM
  87  Jerami Grant              =  +1.20      462  |   +1.96   33 |   -0.76  248 |   +8.45   41 |  MEM
  88  Collin Gillespie          =  +1.20      642  |   +1.06   80 |   +0.14  157 |   +3.24  105 |  PHX
  89  Onyeka Okongwu            =  +1.19      859  |   +0.85   92 |   +0.33  130 |   +2.23  118 |  ATL
  90  Luke Kennard              =  +1.17      393  |   +0.95   86 |   +0.22  145 |   +5.12   78 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Tari Eason                =  +1.15      698  |   +0.04  172 |   +1.11   54 |   +8.84   38 |  HOU
  92  Derrick Jones Jr.         =  +1.15      707  |   -1.19  287 |   +2.34   12 |   -4.47  238 |  DEN
  93  Jalen Slawson             =  +1.13      380  |   +0.84   93 |   +0.29  135 |   +3.72  100 |  IND
  94  Reed Sheppard             =  +1.10      508  |   +0.79   96 |   +0.31  133 |   +9.08   34 |  HOU
  95  Jonathan Kuminga          =  +1.09      926  |   +0.16  159 |   +0.92   68 |   +6.51   57 |  MIN
  96  Larry Nance Jr.           =  +1.07      317  |   -0.26  211 |   +1.33   39 |   +5.57   74 |  IND
  97  Javonte Green             =  +1.07      421  |   -0.19  200 |   +1.26   45 |   +6.52   56 |  DET
  98  Jalen Suggs               =  +1.06      571  |   -0.05  185 |   +1.11   53 |   +3.78   97 |  ORL
  99  Isaiah Joe                =  +1.01      476  |   +1.52   51 |   -0.51  229 |   +5.20   76 |  DET
 100  Danny Wolf                =  +1.01      576  |   +0.39  134 |   +0.61  102 |   +0.26  158 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Jaylen Clark              =  +1.00      208  |   +0.22  153 |   +0.78   75 |   +9.63   30 |  MIN
 102  Desmond Bane              =  +1.00      918  |   +0.79   95 |   +0.21  147 |   +2.52  114 |  ORL
 103  Keldon Johnson            =  +0.95      582  |   +0.44  126 |   +0.51  115 |   +8.60   39 |  SAS
 104  Jakob Poeltl              =  +0.93      647  |   +1.14   72 |   -0.21  199 |   +1.19  142 |  TOR
 105  Kris Murray               =  +0.88      536  |   -1.63  317 |   +2.52   10 |   +7.21   48 |  MEM
 106  Pascal Siakam             =  +0.88      886  |   +0.44  124 |   +0.43  119 |   +1.74  130 |  IND
 107  Toumani Camara            =  +0.86      923  |   +0.06  170 |   +0.81   72 |   +3.74   99 |  POR
 108  Isaiah Hartenstein        =  +0.84      731  |   +1.29   61 |   -0.45  219 |   +2.30  117 |  OKC
 109  Bryce McGowens            =  +0.80      255  |   +0.25  149 |   +0.55  109 |   -0.05  163 |  NOP
 110  Morez Johnson Jr.         =  +0.79      518  |   -0.27  216 |   +1.07   58 |   +3.27  104 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Nikola Jović              =  +0.78      299  |   +0.22  152 |   +0.55  108 |   +5.08   79 |  MIA
 112  Thomas Bryant             =  +0.77      305  |   +1.13   73 |   -0.37  206 |   +1.55  134 |  CLE
 113  Pete Nance                =  +0.76      292  |   +1.53   50 |   -0.77  249 |   -4.20  236 |  MIL
 114  Collin Murray-Boyles      =  +0.73      564  |   +1.56   48 |   -0.83  254 |   +0.93  145 |  TOR
 115  Gradey Dick               =  +0.73      318  |   -0.25  209 |   +0.98   63 |   -0.99  178 |  LAC
 116  Craig Porter Jr.          =  +0.70      251  |   +0.07  169 |   +0.63  100 |   +2.83  110 |  CLE
 117  Mo Bamba                  =  +0.69      341  |   +0.44  127 |   +0.26  137 |   -1.95  196 |  UTA
 118  Joel Embiid               =  +0.69      668  |   +0.02  175 |   +0.66   94 |   +1.17  143 |  PHI
 119  LeBron James              =  +0.67      756  |   +0.58  112 |   +0.09  164 |   +0.54  154 |  PHI
 120  Ty Jerome                 =  +0.65      554  |   -0.10  193 |   +0.74   80 |   +4.31   87 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Coby White                =  +0.63      523  |   +1.88   35 |   -1.25  294 |   -2.35  202 |  CHA
 122  Alex Sarr                 =  +0.62      765  |   -0.90  266 |   +1.52   28 |   -3.24  222 |  WAS
 123  Dennis Schröder           =  +0.60      409  |   -0.66  248 |   +1.26   46 |   -0.54  170 |  CHA
 124  Josh Dix                  =  +0.58      206  |   -0.04  182 |   +0.63   99 |   +2.87  108 |  OKC
 125  Kyle Filipowski           =  +0.57      204  |   +0.20  157 |   +0.37  127 |   +1.24  141 |  UTA
 126  Bam Adebayo               =  +0.57      970  |   +1.29   62 |   -0.72  245 |   +3.42  103 |  MIA
 127  Tristan da Silva          =  +0.54      782  |   +0.64  107 |   -0.11  187 |   +1.41  138 |  ORL
 128  Jake LaRavia              =  +0.54      750  |   -0.23  207 |   +0.77   78 |   +6.50   58 |  LAL
 129  Nickeil Alexander-Walker  =  +0.52      892  |   +0.38  135 |   +0.14  156 |   +0.78  151 |  ATL
 130  Matisse Thybulle          =  +0.48      657  |   +0.30  142 |   +0.18  151 |   +7.94   44 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Ja'Kobe Walter            =  +0.46      911  |   +1.12   75 |   -0.66  235 |   -0.51  168 |  TOR
 132  Miles Bridges             =  +0.42      865  |   +1.08   77 |   -0.66  234 |   -2.46  205 |  PHX
 133  Wendell Carter Jr.        =  +0.42      848  |   -0.01  179 |   +0.43  120 |   +1.54  135 |  ORL
 134  Jordan Hawkins            =  +0.41      242  |   +0.91   91 |   -0.50  226 |   +1.41  137 |  CHI
 135  Isaiah Collier            =  +0.35      314  |   -0.62  245 |   +0.96   64 |   -2.68  210 |  UTA
 136  Marcus Smart              =  +0.33      512  |   -0.89  265 |   +1.23   47 |   +7.28   46 |  HOU
 137  Jevon Carter              =  +0.33      301  |   -0.06  187 |   +0.39  125 |   +3.64  101 |  ORL
 138  Tyler Kolek               =  +0.30      308  |   +0.40  131 |   -0.10  185 |   +4.79   84 |  NYK
 139  Naz Reid                  =  +0.28      928  |   -0.50  233 |   +0.78   74 |   -2.97  214 |  CHA
 140  Cade Cunningham           =  +0.27      524  |   +0.27  146 |   +0.00  174 |   +2.86  109 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Amen Thompson             =  +0.26      910  |   +0.65  106 |   -0.39  210 |   +7.98   42 |  HOU
 142  Mikel Brown Jr.           =  +0.17      634  |   -0.52  237 |   +0.69   91 |   -2.55  207 |  BKN
 143  Jamison Battle            =  +0.15      552  |   +0.14  161 |   +0.02  171 |   +0.53  155 |  TOR
 144  Kris Dunn                 =  +0.15      631  |   -0.94  270 |   +1.09   56 |   -4.76  245 |  DEN
 145  Julian Strawther          =  +0.14      193  |   +0.31  141 |   -0.17  195 |   -0.73  172 |  DEN
 146  Luka Garza                =  +0.13      362  |   +0.92   88 |   -0.79  251 |   +5.82   70 |  BOS
 147  Caleb Martin              =  +0.12      488  |   +1.81   38 |   -1.68  321 |   +4.15   89 |  DAL
 148  Dean Wade                 =  +0.12      445  |   +1.00   83 |   -0.88  259 |   +0.07  160 |  PHI
 149  Christian Anderson        =  +0.10      439  |   -0.42  226 |   +0.53  112 |   -1.75  191 |  CHA
 150  Jaylen Brown              =  +0.09      589  |   -0.62  246 |   +0.71   85 |   +0.88  148 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Tre Jones                 =  +0.08      588  |   -1.20  290 |   +1.28   43 |   -1.37  186 |  CHI
 152  Scoot Henderson           =  +0.08      736  |   -1.50  311 |   +1.57   24 |   +1.89  125 |  POR
 153  OG Anunoby                =  +0.07      772  |   -0.22  204 |   +0.29  136 |   +2.17  120 |  NYK
 154  Donovan Mitchell          =  +0.04      985  |   +2.22   23 |   -2.18  335 |   -1.73  190 |  CLE
 155  Kelly Oubre Jr.           =  +0.02      709  |   +1.43   56 |   -1.41  306 |   +1.16  144 |  IND
 156  Khaman Maluach            =  -0.04      587  |   +1.04   82 |   -1.08  280 |   -1.42  187 |  PHX
 157  Al Horford                =  -0.04      413  |   -3.51  344 |   +3.47    4 |   -1.22  182 |  GSW
 158  Isaiah Jackson            =  -0.05      418  |   +1.22   67 |   -1.27  295 |   -7.04  276 |  LAC
 159  Kyle Kuzma                =  -0.05      691  |   -0.70  249 |   +0.64   97 |   -8.08  293 |  MIL
 160  Charles Bassey            =  -0.08      504  |   -0.78  257 |   +0.70   90 |   -1.04  179 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Tidjane Salaün            =  -0.09      317  |   -0.00  178 |   -0.08  184 |   -2.91  213 |  CHA
 162  Peyton Watson             =  -0.09      677  |   -0.33  221 |   +0.24  141 |   -1.66  189 |  CLE
 163  Aaron Gordon              =  -0.09      671  |   +0.61  108 |   -0.70  240 |   +3.00  107 |  LAC
 164  Norman Powell             =  -0.09      562  |   -0.32  220 |   +0.23  144 |   -6.14  265 |  CHI
 165  Zaccharie Risacher        =  -0.10      683  |   -1.11  280 |   +1.02   60 |   +0.92  146 |  DAL
 166  Jarrett Allen             =  -0.11      760  |   +0.40  132 |   -0.51  228 |   -1.94  195 |  CLE
 167  Buddy Hield               =  -0.11      519  |   +0.12  162 |   -0.22  200 |   -2.50  206 |  CHI
 168  Emanuel Sharp             =  -0.12      484  |   -0.80  259 |   +0.68   92 |   -7.74  288 |  SAC
 169  Dylan Cardwell            =  -0.13      239  |   -0.70  250 |   +0.58  107 |   -6.67  270 |  SAC
 170  Braden Smith              =  -0.14      243  |   -1.28  296 |   +1.14   51 |   -3.29  224 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Georges Niang             =  -0.14      520  |   -0.25  208 |   +0.11  161 |   -0.03  162 |  GSW
 172  Dillon Brooks             =  -0.17      787  |   +0.97   85 |   -1.14  284 |   -3.88  234 |  PHX
 173  James Harden              =  -0.17      947  |   -0.35  223 |   +0.18  150 |   -2.30  200 |  CLE
 174  Adem Bona                 =  -0.19      301  |   -0.17  196 |   -0.02  177 |   -3.06  217 |  PHI
 175  Kevin Huerter             =  -0.22      756  |   -2.20  335 |   +1.98   16 |   +1.81  127 |  DET
 176  Jaylon Tyson              =  -0.22      385  |   +0.17  158 |   -0.39  209 |   -2.82  212 |  CLE
 177  Myron Gardner             =  -0.24      214  |   -0.27  215 |   +0.03  168 |   +0.70  152 |  MIA
 178  Julius Randle             =  -0.26      978  |   +0.69  102 |   -0.95  265 |   -3.13  218 |  BKN
 179  Obi Toppin                =  -0.26      525  |   +0.14  160 |   -0.40  214 |   +0.14  159 |  IND
 180  AJ Dybantsa               =  -0.26      898  |   -0.13  194 |   -0.13  189 |   -5.92  259 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  CJ McCollum               =  -0.27      369  |   -0.09  192 |   -0.18  197 |   +1.99  124 |  ATL
 182  Kyshawn George            =  -0.28     1012  |   +0.91   90 |   -1.19  288 |   -4.77  246 |  WAS
 183  Svi Mykhailiuk            =  -0.29      504  |   -0.16  195 |   -0.13  191 |   -5.50  255 |  UTA
 184  Cameron Boozer            =  -0.29      512  |   +1.10   76 |   -1.39  304 |   +3.95   94 |  MEM
 185  Walter Clayton Jr.        =  -0.31      449  |   +0.08  168 |   -0.39  211 |   +1.84  126 |  DAL
 186  P.J. Washington           =  -0.31      672  |   -0.54  238 |   +0.23  143 |   -0.22  165 |  DAL
 187  De'Anthony Melton         =  -0.32      558  |   +1.19   69 |   -1.52  313 |   -2.39  203 |  GSW
 188  Trae Young                =  -0.33     1022  |   -0.27  213 |   -0.06  181 |   -5.24  252 |  WAS
 189  Rudy Gobert               =  -0.33      853  |   -1.48  310 |   +1.14   50 |   +5.06   80 |  MIN
 190  Grant Williams            =  -0.34      301  |   +0.11  165 |   -0.44  217 |   -3.25  223 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Brook Lopez               =  -0.35      672  |   -1.13  282 |   +0.78   73 |   -6.52  268 |  LAC
 192  Brandon Williams          =  -0.35      350  |   +3.08    3 |   -3.43  345 |   -2.60  209 |  GSW
 193  Jay Huff                  =  -0.36      312  |   -1.32  299 |   +0.95   65 |   -1.29  184 |  IND
 194  Ryan Conwell              =  -0.37      540  |   -0.34  222 |   -0.03  178 |   +1.77  128 |  MIA
 195  Evan Mobley               =  -0.38      617  |   +0.01  177 |   -0.39  212 |   -2.60  208 |  CLE
 196  Karlo Matković            =  -0.38      320  |   -0.72  251 |   +0.34  129 |   -4.72  244 |  NOP
 197  Ja Morant                 =  -0.42      417  |   +0.05  171 |   -0.47  222 |   +0.31  156 |  POR
 198  Aday Mara                 =  -0.43      576  |   +0.60  110 |   -1.03  273 |   +0.90  147 |  OKC
 199  Michael Porter Jr.        =  -0.43      935  |   +1.06   81 |   -1.49  310 |   -3.66  230 |  NOP
 200  Kobe Sanders              =  -0.44      518  |   +0.41  129 |   -0.86  256 |   -6.33  267 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Kenrich Williams          =  -0.45      664  |   -0.76  254 |   +0.30  134 |   +0.63  153 |  OKC
 202  Gary Trent Jr.            =  -0.46      201  |   -0.40  225 |   -0.06  182 |   -8.71  300 |  MIL
 203  Scotty Pippen Jr.         =  -0.46      186  |   -1.72  323 |   +1.26   44 |   -0.80  174 |  MEM
 204  Jusuf Nurkić              =  -0.46      236  |   +0.57  115 |   -1.04  275 |   -6.71  271 |  UTA
 205  Ryan Rollins              =  -0.47      751  |   -1.00  274 |   +0.54  110 |   -8.42  297 |  MIL
 206  Jabari Walker             =  -0.47      341  |   -0.58  240 |   +0.11  159 |   -3.16  219 |  PHI
 207  Quenton Jackson           =  -0.48      441  |   -0.88  263 |   +0.39  123 |   -1.17  181 |  IND
 208  Terrence Shannon Jr       =  -0.50      568  |   +0.27  145 |   -0.77  250 |   +3.81   96 |  MIN
 209  T.J. McConnell            =  -0.50      224  |   +0.21  154 |   -0.72  243 |   -2.79  211 |  IND
 210  Max Christie              =  -0.52      416  |   -0.61  243 |   +0.08  165 |   -0.91  177 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Daeqwon Plowden           =  -0.53      185  |   -0.25  210 |   -0.27  203 |   -9.74  307 |  SAC
 212  Jordan Walsh              =  -0.56      416  |   -0.42  227 |   -0.13  190 |   +6.57   55 |  BOS
 213  Jaylen Wells              =  -0.59      780  |   -2.04  330 |   +1.44   31 |   +2.31  116 |  MEM
 214  Keon Ellis                =  -0.59      526  |   -1.18  286 |   +0.59  105 |   -4.71  243 |  BKN
 215  Ivica Zubac               =  -0.60      623  |   +0.40  133 |   -0.99  268 |   -1.36  185 |  IND
 216  Anthony Davis             =  -0.60      900  |   +0.58  111 |   -1.18  287 |   -5.42  254 |  WAS
 217  Oso Ighodaro              =  -0.62      615  |   -0.61  244 |   -0.01  176 |   -3.32  225 |  PHX
 218  Micah Peavy               =  -0.63      303  |   -1.01  275 |   +0.38  126 |   -0.83  175 |  OKC
 219  Jalen Smith               =  -0.65      613  |   +0.36  139 |   -1.00  270 |   -7.17  277 |  CHI
 220  Marcus Sasser             =  -0.66      192  |   -0.27  214 |   -0.39  207 |   -5.21  251 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Robert Williams III       =  -0.66      374  |   +0.69  103 |   -1.35  301 |   -2.31  201 |  POR
 222  Jose Alvarado             =  -0.66      254  |   -1.14  283 |   +0.48  117 |   -3.00  215 |  NYK
 223  Yves Missi                =  -0.68      386  |   -1.19  289 |   +0.52  113 |   -7.32  280 |  NOP
 224  Grant Nelson              =  -0.71      206  |   +0.38  136 |   -1.09  281 |   -7.21  279 |  BKN
 225  Kentavious Caldwell-Pope  =  -0.71      693  |   -0.23  206 |   -0.49  224 |   -2.40  204 |  PHI
 226  Brandon Ingram            =  -0.73      351  |   -0.98  272 |   +0.25  140 |  -10.00  311 |  LAC
 227  Baba Miller               =  -0.78      252  |   +0.45  122 |   -1.23  292 |   -7.42  283 |  LAC
 228  Julian Champagnie         =  -0.79      884  |   +0.28  144 |   -1.07  279 |   +7.05   50 |  SAS
 229  Meleek Thomas             =  -0.80      550  |   +1.24   66 |   -2.05  331 |   -3.19  221 |  CLE
 230  Jamal Shead               =  -0.81      687  |   +0.54  117 |   -1.36  302 |   -1.87  194 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Domantas Sabonis          =  -0.82      843  |   +0.56  116 |   -1.38  303 |  -11.25  321 |  SAC
 232  Luguentz Dort             =  -0.82      663  |   +0.21  155 |   -1.03  272 |   -0.91  176 |  ATL
 233  Zach Collins              =  -0.83      187  |   -0.29  218 |   -0.53  231 |   -8.61  298 |  CHI
 234  Anthony Black             =  -0.83      745  |   +0.11  164 |   -0.94  264 |   -0.51  167 |  ORL
 235  Tre Johnson               =  -0.85      501  |   -0.45  229 |   -0.40  213 |   -6.80  273 |  WAS
 236  Bones Hyland              =  -0.88      503  |   +0.95   87 |   -1.83  323 |   +2.58  113 |  MIN
 237  Tyrese Proctor            =  -0.89      484  |   +0.34  140 |   -1.23  291 |   -4.57  241 |  CLE
 238  Immanuel Quickley         =  -0.89      847  |   -0.78  256 |   -0.11  188 |   -2.06  198 |  TOR
 239  Trevon Brazile            =  -0.90      450  |   -0.73  252 |   -0.17  194 |   -3.18  220 |  DEN
 240  Ousmane Dieng             =  -0.92      371  |   +1.07   78 |   -1.99  330 |   -9.37  305 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Brayden Burries           =  -0.93      765  |   +0.09  167 |   -1.02  271 |   -9.60  306 |  MIL
 242  Tyrese Maxey              =  -0.94      983  |   +0.10  166 |   -1.04  276 |   -1.83  193 |  PHI
 243  Jarred Vanderbilt         =  -0.94      222  |   -1.27  295 |   +0.33  131 |   -3.71  231 |  LAL
 244  Keyonte George            =  -0.94      985  |   -0.07  190 |   -0.87  257 |   -7.38  282 |  UTA
 245  Egor Dëmin                =  -0.95      499  |   +0.92   89 |   -1.87  325 |   -4.44  237 |  BKN
 246  Javon Small               =  -0.96      415  |   +1.59   46 |   -2.55  338 |   +0.26  157 |  MEM
 247  Moussa Diabaté            =  -0.96      740  |   -2.02  329 |   +1.06   59 |   -5.67  258 |  CHA
 248  Khris Middleton           =  -0.97      312  |   -0.93  269 |   -0.03  179 |   -7.75  289 |  WAS
 249  Jalen Brunson             =  -0.97      985  |   -0.45  228 |   -0.52  230 |   +0.82  150 |  NYK
 250  Carter Bryant             =  -1.00      484  |   -0.51  234 |   -0.50  227 |   +2.66  112 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Rui Hachimura             =  -1.02      708  |   -0.30  219 |   -0.72  244 |   -7.54  284 |  DEN
 252  Jordan McLaughlin         =  -1.02      259  |   -1.26  294 |   +0.24  142 |   -1.26  183 |  SAS
 253  Trey Murphy III           =  -1.03      667  |   -0.03  180 |   -1.00  269 |   -5.96  261 |  BKN
 254  Darryn Peterson           =  -1.07      826  |   -0.97  271 |   -0.10  186 |   -7.91  292 |  UTA
 255  Jordan Poole              =  -1.08      520  |   +0.37  138 |   -1.46  309 |   -6.94  275 |  BKN
 256  Jared McCain              =  -1.08      832  |   +0.41  130 |   -1.50  311 |   -0.42  166 |  OKC
 257  Miles McBride             =  -1.12      378  |   -0.65  247 |   -0.47  221 |   -1.06  180 |  NYK
 258  Jarace Walker             =  -1.12      354  |   -1.53  313 |   +0.41  121 |   -3.05  216 |  IND
 259  Dominick Barlow           =  -1.12      199  |   -1.34  302 |   +0.21  146 |   -7.65  286 |  PHI
 260  Brandon Miller            =  -1.15      816  |   -0.18  197 |   -0.97  266 |   -5.02  249 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Mitchell Robinson         =  -1.15      418  |   -1.35  303 |   +0.20  149 |   +3.04  106 |  BOS
 262  Draymond Green            =  -1.16      546  |   -2.83  342 |   +1.67   21 |   -4.48  239 |  GSW
 263  Pelle Larsson             =  -1.16      703  |   -1.55  314 |   +0.39  124 |   +2.07  123 |  MIA
 264  LJ Cryer                  =  -1.17      193  |   +0.45  123 |   -1.62  317 |   -9.82  308 |  GSW
 265  Tim Hardaway Jr.          =  -1.17      215  |   -0.28  217 |   -0.89  260 |   -3.36  226 |  MIA
 266  Jalen Johnson             =  -1.19      694  |   -1.20  291 |   +0.01  172 |   -1.77  192 |  ATL
 267  Jaime Jaquez Jr.          =  -1.21      664  |   -0.22  205 |   -0.98  267 |  -10.38  313 |  MIL
 268  Jase Richardson           =  -1.21      276  |   -1.31  298 |   +0.10  162 |   -5.15  250 |  ORL
 269  James Wiseman             =  -1.25      184  |   -2.01  328 |   +0.77   77 |   -8.93  304 |  NYK
 270  Mikal Bridges             =  -1.28      867  |   -1.34  301 |   +0.06  167 |   +0.02  161 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Andre Drummond            =  -1.28      281  |   -1.61  316 |   +0.33  132 |   -4.18  235 |  NYK
 272  Josh Giddey               =  -1.29      777  |   +0.83   94 |   -2.13  332 |   -7.73  287 |  CHI
 273  Anfernee Simons           =  -1.33      624  |   -0.84  261 |   -0.50  225 |   -3.62  228 |  PHI
 274  Ziaire Williams           =  -1.33      578  |   +0.58  113 |   -1.91  327 |   +1.67  133 |  LAL
 275  Saddiq Bey                =  -1.33      887  |   +0.20  156 |   -1.54  314 |   -5.92  260 |  NOP
 276  Sandro Mamukelashvili     =  -1.38      589  |   +0.03  174 |   -1.41  305 |   +0.85  149 |  LAL
 277  Bub Carrington            =  -1.40      349  |   -0.05  184 |   -1.34  300 |   -8.78  302 |  WAS
 278  Grayson Allen             =  -1.40      696  |   -0.36  224 |   -1.03  274 |   -4.81  247 |  CHA
 279  Jaylin Williams           =  -1.40      207  |   -0.48  232 |   -0.92  263 |   -6.60  269 |  OKC
 280  Brice Sensabaugh          =  -1.40      628  |   -0.51  235 |   -0.88  258 |   -7.78  290 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Isaac Okoro               =  -1.40      736  |   -1.16  285 |   -0.24  201 |   -7.38  281 |  CHI
 282  Deandre Ayton             =  -1.41      291  |   -0.59  242 |   -0.82  253 |  -10.17  312 |  WAS
 283  De'Andre Hunter           =  -1.43      890  |   -1.16  284 |   -0.27  204 |  -11.35  323 |  SAC
 284  John Collins              =  -1.47      762  |   -0.77  255 |   -0.70  241 |   -0.15  164 |  DET
 285  Keaton Wagler             =  -1.51      606  |   -1.68  319 |   +0.17  152 |   -7.79  291 |  LAC
 286  Malik Monk                =  -1.52      379  |   -0.80  260 |   -0.72  246 |  -12.82  333 |  SAC
 287  Nikola Vučević            =  -1.55      364  |   -0.21  201 |   -1.34  299 |   -3.86  232 |  ORL
 288  Caleb Wilson              =  -1.55      307  |   +0.02  176 |   -1.57  315 |  -11.93  328 |  CHI
 289  Ronald Holland II         =  -1.56      428  |   -1.72  322 |   +0.17  153 |   -1.98  197 |  DET
 290  Hugo González             =  -1.56      427  |   -2.21  336 |   +0.65   95 |   +1.25  139 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Will Richard              =  -1.57      476  |   -0.51  236 |   -1.06  277 |   -6.04  263 |  GSW
 292  Zach LaVine               =  -1.61      667  |   -0.19  199 |   -1.41  307 |  -12.91  335 |  SAC
 293  Leaky Black               =  -1.63      397  |   -2.33  339 |   +0.70   88 |  -12.66  332 |  SAC
 294  Tyler Herro               =  -1.67      822  |   +0.75   98 |   -2.42  337 |  -10.84  319 |  MIL
 295  Matas Buzelis             =  -1.69      819  |   +0.24  151 |   -1.93  328 |   -7.55  285 |  CHI
 296  Myles Turner              =  -1.73      497  |   -1.89  326 |   +0.16  154 |  -12.54  331 |  MIL
 297  Jayson Kent               =  -1.73      269  |   -1.05  277 |   -0.68  237 |   -6.77  272 |  POR
 298  Noah Clowney              =  -1.74      666  |   -0.07  191 |   -1.67  319 |   -7.20  278 |  BKN
 299  Moritz Wagner             =  -1.78      326  |   -1.31  297 |   -0.48  223 |  -11.12  320 |  BKN
 300  Dejounte Murray           =  -1.80      454  |   -0.18  198 |   -1.62  318 |   -8.62  299 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Devin Booker              =  -1.83     1022  |   -0.21  203 |   -1.61  316 |   -4.85  248 |  PHX
 302  Josh Okogie               =  -1.86      471  |   -2.93  343 |   +1.07   57 |  -10.62  317 |  UTA
 303  Collin Sexton             =  -1.88      487  |   -1.19  288 |   -0.69  239 |   -1.48  188 |  LAL
 304  Will Riley                =  -1.90      344  |   -1.86  325 |   -0.04  180 |  -12.02  329 |  WAS
 305  Keegan Murray             =  -1.90      522  |   -1.00  273 |   -0.90  262 |  -12.87  334 |  SAC
 306  Nolan Traore              =  -1.90      312  |   +0.26  148 |   -2.16  333 |  -10.75  318 |  BKN
 307  Chaney Johnson            =  -1.91      248  |   -2.55  341 |   +0.64   98 |  -14.86  338 |  BKN
 308  Jaxson Hayes              =  -1.91      602  |   -2.25  337 |   +0.34  128 |  -11.41  324 |  UTA
 309  Aaron Nesmith             =  -1.94      752  |   -1.25  293 |   -0.68  238 |   -3.50  227 |  IND
 310  Jock Landale              =  -1.97      230  |   -0.74  253 |   -1.22  290 |   -9.98  310 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Royce O'Neale             =  -1.97      350  |   -1.53  312 |   -0.44  216 |  -10.45  315 |  CHA
 312  Marvin Bagley III         =  -1.98      348  |   -0.47  230 |   -1.51  312 |  -10.38  314 |  DEN
 313  Max Strus                 =  -2.02      541  |   -1.47  308 |   -0.55  232 |  -11.35  322 |  LAC
 314  Payton Pritchard          =  -2.05      741  |   -1.96  327 |   -0.08  183 |   +2.33  115 |  BOS
 315  RJ Barrett                =  -2.10      670  |   -1.43  306 |   -0.67  236 |   -6.02  262 |  TOR
 316  Kel'el Ware               =  -2.12      715  |   -0.88  264 |   -1.24  293 |  -11.44  325 |  MIL
 317  DeMar DeRozan             =  -2.18      532  |   -1.11  279 |   -1.06  278 |   -6.86  274 |  DEN
 318  Harrison Barnes           =  -2.21      377  |   -2.06  331 |   -0.15  193 |   -0.53  169 |  SAS
 319  Sion James                =  -2.25      575  |   -2.08  333 |   -0.17  196 |   -8.12  294 |  CHA
 320  Bilal Coulibaly           =  -2.26      686  |   -1.35  304 |   -0.90  261 |   -8.74  301 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Bennedict Mathurin        =  -2.28      189  |   -1.47  309 |   -0.81  252 |  -15.91  341 |  NOP
 322  Spencer Jones             =  -2.30      204  |   -1.13  281 |   -1.17  286 |  -18.86  344 |  DEN
 323  Darius Acuff Jr.          =  -2.32     1020  |   -1.03  276 |   -1.29  297 |  -12.16  330 |  SAC
 324  Bogdan Bogdanović         =  -2.37      290  |   -0.04  183 |   -2.32  336 |   -4.49  240 |  HOU
 325  Nate Ament                =  -2.39      497  |   +0.50  119 |   -2.89  341 |  -14.28  337 |  MIL
 326  Isaiah Stewart            =  -2.42      479  |   -2.10  334 |   -0.33  205 |   -3.87  233 |  MEM
 327  Jamal Cain                =  -2.51      254  |   -2.06  332 |   -0.45  220 |  -11.84  327 |  ORL
 328  AJ Green                  =  -2.53      490  |   -1.36  305 |   -1.17  285 |  -14.02  336 |  MIL
 329  Kasparas Jakučionis       =  -2.54      353  |   -1.70  321 |   -0.84  255 |  -15.42  340 |  MIL
 330  Jalen Green               =  -2.57      796  |   -1.46  307 |   -1.11  282 |   -8.30  296 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Kingston Flemings         =  -2.69      619  |   -0.80  258 |   -1.90  326 |   -5.63  256 |  ATL
 332  Andrew Wiggins            =  -2.76      645  |   +0.25  150 |   -3.01  342 |   -3.66  229 |  MIA
 333  Derik Queen               =  -2.77      672  |   -1.64  318 |   -1.13  283 |   -8.91  303 |  NOP
 334  Mario Hezonja             =  -2.80      411  |   -1.06  278 |   -1.74  322 |   -9.91  309 |  CLE
 335  Naji Marshall             =  -2.89      564  |   -2.46  340 |   -0.42  215 |   -5.36  253 |  DAL
 336  Precious Achiuwa          =  -2.92      596  |   -1.24  292 |   -1.68  320 |  -15.23  339 |  SAC
 337  Leonard Miller            =  -3.01      226  |   -1.69  320 |   -1.31  298 |  -18.04  343 |  CHI
 338  Nique Clifford            =  -3.06      323  |   -0.90  267 |   -2.16  334 |  -11.58  326 |  OKC
 339  Darius Garland            =  -3.08      869  |   +0.29  143 |   -3.36  344 |  -10.51  316 |  LAC
 340  Jeremiah Fears            =  -3.22      959  |   -0.58  241 |   -2.64  340 |   -8.28  295 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 22
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Yaxel Lendeborg           =  -3.34      925  |   -0.07  189 |   -3.27  343 |   -6.33  266 |  GSW
 342  Lauri Markkanen           =  -3.43      422  |   -1.57  315 |   -1.86  324 |  -17.15  342 |  UTA
 343  Luke Kornet               =  -3.52      419  |   -0.93  268 |   -2.59  339 |   -6.12  264 |  SAS
 344  Sidy Cissoko              =  -3.99      731  |   -4.25  345 |   +0.25  139 |   -5.66  257 |  POR
 345  Tyus Jones                =  -4.20      192  |   -2.26  338 |   -1.95  329 |  -31.01  345 |  DEN
```
