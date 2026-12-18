# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-17. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 17 Thursday, 397 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 171+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.7 points
per 48 minutes; pace = 97.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.32      819  |   +2.85    7 |   +4.46    1 |  +22.01    1 |  SAS
   2  De'Aaron Fox              =  +4.74      653  |   +2.50   15 |   +2.24   11 |  +19.31    2 |  SAS
   3  Stephen Curry             =  +4.47      386  |   +1.21   69 |   +3.25    5 |  +11.94   18 |  GSW
   4  Luka Dončić               =  +4.43      800  |   +3.28    2 |   +1.15   54 |  +11.52   20 |  LAL
   5  Dylan Harper              =  +4.30      632  |   +2.25   21 |   +2.05   14 |  +18.21    3 |  SAS
   6  Alex Caruso               =  +4.26      429  |   +1.38   56 |   +2.87    7 |  +14.32   10 |  OKC
   7  Zach Edey                 =  +3.95      455  |   +0.27  148 |   +3.68    3 |  +15.13    7 |  MEM
   8  Dyson Daniels             =  +3.77      841  |   -0.45  222 |   +4.22    2 |   +6.95   59 |  ATL
   9  Sam Hauser                =  +3.64      579  |   +2.53   14 |   +1.11   58 |  +15.64    5 |  BOS
  10  Landry Shamet             =  +3.57      768  |   +1.46   52 |   +2.11   12 |   +8.85   40 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Paul Reed                 =  +3.55      530  |   +1.61   43 |   +1.95   18 |  +11.98   17 |  DET
  12  Derrick White             =  +3.48      757  |   +2.16   25 |   +1.32   43 |  +12.82   13 |  BOS
  13  Karl-Anthony Towns        =  +3.37      818  |   +3.26    3 |   +0.12  153 |   +8.14   46 |  NYK
  14  Cooper Flagg              =  +3.33      875  |   +1.85   34 |   +1.48   34 |   +5.67   73 |  DAL
  15  Paul George               =  +3.29      636  |   +2.26   20 |   +1.03   65 |  +14.59    8 |  BOS
  16  Neemias Queta             =  +3.23      597  |   +1.18   76 |   +2.05   15 |  +15.42    6 |  BOS
  17  Walker Kessler            =  +3.19      799  |   +2.59   10 |   +0.60   97 |  +10.53   28 |  LAL
  18  Damian Lillard            =  +3.07      540  |   +1.54   45 |   +1.52   25 |   +9.31   37 |  POR
  19  Kevin Durant              =  +3.07      902  |   +2.18   24 |   +0.89   78 |  +11.86   19 |  HOU
  20  Cam Spencer               =  +3.06      709  |   +1.95   31 |   +1.12   57 |  +10.33   30 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Jaden McDaniels           =  +3.03      921  |   +1.51   49 |   +1.52   26 |  +10.07   32 |  MIN
  22  Fred VanVleet             =  +2.99      652  |   +2.91    6 |   +0.08  163 |  +14.00   11 |  HOU
  23  Alperen Sengun            =  +2.93      793  |   +2.53   13 |   +0.40  117 |  +12.20   16 |  HOU
  24  Deni Avdija               =  +2.89      825  |   +2.95    5 |   -0.06  177 |   +6.91   60 |  POR
  25  Jabari Smith Jr.          =  +2.83      873  |   +2.00   29 |   +0.83   81 |  +11.24   23 |  HOU
  26  Klay Thompson             =  +2.81      613  |   +2.80    8 |   +0.01  170 |   +8.73   41 |  MIA
  27  Patrick Williams          =  +2.79      371  |   +1.51   48 |   +1.27   46 |   +9.52   34 |  CHI
  28  Austin Reaves             =  +2.66      723  |   +2.37   18 |   +0.29  131 |   +9.36   36 |  LAL
  29  LaMelo Ball               =  +2.63      611  |   +0.63  111 |   +2.00   16 |  +11.46   22 |  MIN
  30  Daniss Jenkins            =  +2.58      816  |   +1.32   61 |   +1.26   48 |   +6.67   62 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Ausar Thompson            =  +2.55      748  |   +1.31   62 |   +1.24   51 |   +7.26   57 |  DET
  32  Giannis Antetokounmpo     =  +2.55      776  |   +1.43   53 |   +1.12   56 |   +6.50   63 |  MIA
  33  Jayson Tatum              =  +2.54      844  |   +1.06   81 |   +1.49   31 |  +10.31   31 |  BOS
  34  Jahmai Mashack            =  +2.52      192  |   +0.55  120 |   +1.97   17 |  +17.26    4 |  MEM
  35  Andrew Nembhard           =  +2.51      748  |   +1.83   37 |   +0.68   87 |   +4.75   83 |  IND
  36  Day'Ron Sharpe            =  +2.40      669  |   +1.84   35 |   +0.56  102 |   +1.82  131 |  BKN
  37  Corey Kispert             =  +2.35      293  |   +0.98   84 |   +1.37   38 |  +13.68   12 |  ATL
  38  Cedric Coward             =  +2.31      798  |   +3.05    4 |   -0.74  243 |   +8.10   47 |  MEM
  39  Taylor Hendricks          =  +2.24      410  |   +1.64   42 |   +0.61   96 |  +10.76   26 |  MEM
  40  Ryan Dunn                 =  +2.14      409  |   +0.66  107 |   +1.48   33 |   +6.89   61 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Donovan Clingan           =  +2.12      743  |   +1.49   50 |   +0.62   95 |   +6.02   70 |  POR
  42  Ayo Dosunmu               =  +2.11      928  |   -0.70  247 |   +2.81    8 |   +8.92   39 |  MIN
  43  Stephon Castle            =  +2.04      845  |   +1.68   41 |   +0.36  121 |  +12.50   14 |  SAS
  44  Jordan Goodwin            =  +2.00      463  |   +1.79   38 |   +0.21  138 |   +6.01   71 |  PHX
  45  Jrue Holiday              =  +2.00      618  |   +2.40   17 |   -0.40  215 |   +6.21   69 |  POR
  46  Jamal Murray              =  +1.93      868  |   +1.90   33 |   +0.03  168 |   +4.99   79 |  DEN
  47  Joan Beringer             =  +1.89      439  |   +2.07   26 |   -0.17  190 |  +10.00   33 |  MIN
  48  Luke Kennard              =  +1.89      361  |   +1.30   63 |   +0.59   99 |   +8.01   48 |  PHX
  49  Ajay Mitchell             =  +1.86      707  |   +0.83   91 |   +1.03   64 |   +5.10   78 |  OKC
  50  Zion Williamson           =  +1.83      839  |   +2.47   16 |   -0.64  234 |   -0.77  175 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Santi Aldama              =  +1.82      272  |   +1.71   40 |   +0.10  156 |   +9.12   38 |  DAL
  52  Trendon Watford           =  +1.80      258  |   -0.71  248 |   +2.51    9 |   +4.88   81 |  NOP
  53  Jonathan Kuminga          =  +1.79      860  |   +0.60  115 |   +1.19   52 |   +8.60   44 |  MIN
  54  Zuby Ejiofor              =  +1.79      299  |   +0.44  133 |   +1.35   40 |  +11.46   21 |  ATL
  55  VJ Edgecombe              =  +1.78      926  |   +1.21   70 |   +0.57  100 |   +2.02  128 |  PHI
  56  Davion Mitchell           =  +1.77      922  |   +2.05   28 |   -0.28  203 |   +4.38   88 |  MIA
  57  Allen Graves              =  +1.77      505  |   +1.26   67 |   +0.51  105 |   +4.10   97 |  TOR
  58  Trey Lyles                =  +1.76      582  |   +1.27   65 |   +0.49  107 |   +9.45   35 |  MIN
  59  Kyrie Irving              =  +1.75      615  |   +1.55   44 |   +0.19  141 |   +3.96  102 |  DAL
  60  Baylor Scheierman         =  +1.74      530  |   -0.55  233 |   +2.29   10 |  +10.39   29 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Devin Vassell             =  +1.71      817  |   -0.03  181 |   +1.74   21 |  +12.29   15 |  SAS
  62  Franz Wagner              =  +1.69      818  |   +0.70  103 |   +0.99   67 |   +2.82  113 |  ORL
  63  Goga Bitadze              =  +1.67      416  |   +1.35   59 |   +0.32  125 |   +6.35   66 |  ORL
  64  Brandin Podziemski        =  +1.65      791  |   +0.74   98 |   +0.91   75 |   +0.81  148 |  GSW
  65  Jerami Grant              =  +1.63      395  |   +2.68    9 |   -1.05  275 |  +10.86   25 |  MEM
  66  Collin Gillespie          =  +1.60      642  |   +1.20   74 |   +0.40  118 |   +3.24  108 |  PHX
  67  Bobby Portis Jr.          =  +1.58      481  |   +0.33  141 |   +1.25   49 |   +4.78   82 |  MIA
  68  Jaylen Clark              =  +1.52      180  |   +0.50  124 |   +1.01   66 |  +14.54    9 |  MIN
  69  Scottie Barnes            =  +1.51      699  |   +0.46  130 |   +1.05   63 |   +1.72  132 |  TOR
  70  Bennett Stirtz            =  +1.48      514  |   -0.04  184 |   +1.51   28 |   +5.60   74 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Daniel Gafford            =  +1.46      627  |   +2.57   11 |   -1.11  280 |   +4.06  100 |  DAL
  72  Tyrese Haliburton         =  +1.42      214  |   +0.69  105 |   +0.73   85 |  +10.66   27 |  IND
  73  Christian Braun           =  +1.40      792  |   +1.37   57 |   +0.03  169 |   +4.95   80 |  DEN
  74  Gradey Dick               =  +1.40      264  |   +0.62  113 |   +0.78   83 |   +3.93  103 |  LAC
  75  Herbert Jones             =  +1.39      650  |   -1.79  321 |   +3.18    6 |   -0.21  166 |  NOP
  76  Josh Green                =  +1.38      397  |   +0.46  132 |   +0.92   74 |   -0.73  174 |  UTA
  77  Cameron Johnson           =  +1.30      619  |   +1.94   32 |   -0.64  233 |   +4.18   94 |  DEN
  78  Noa Essengue              =  +1.28      338  |   +1.41   54 |   -0.13  183 |   +4.37   89 |  CHI
  79  Javonte Green             =  +1.28      405  |   -0.21  199 |   +1.49   30 |   +7.17   58 |  DET
  80  Alijah Martin             =  +1.28      313  |   -0.03  183 |   +1.31   44 |   +4.48   86 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Quentin Grimes            =  +1.27      702  |   -0.57  235 |   +1.84   19 |   +7.46   55 |  LAL
  82  Nic Claxton               =  +1.27      337  |   +0.18  155 |   +1.09   60 |   +5.59   75 |  CHI
  83  Shai Gilgeous-Alexander   =  +1.26      855  |   +2.18   23 |   -0.92  262 |   +4.09   99 |  OKC
  84  Jalen Slawson             =  +1.24      351  |   +0.40  137 |   +0.83   80 |   +4.28   91 |  IND
  85  Aaron Gordon              =  +1.23      648  |   +1.20   73 |   +0.03  167 |   +5.32   76 |  DEN
  86  Isaiah Joe                =  +1.22      388  |   +1.06   80 |   +0.16  150 |   +6.49   64 |  DET
  87  Onyeka Okongwu            =  +1.18      797  |   +0.83   92 |   +0.35  122 |   +2.44  119 |  ATL
  88  Coby White                =  +1.16      462  |   +1.77   39 |   -0.61  229 |   -0.63  172 |  CHA
  89  Aaron Wiggins             =  +1.15      670  |   -0.37  217 |   +1.52   27 |   +4.02  101 |  ATL
  90  Tari Eason                =  +1.15      644  |   +0.07  171 |   +1.07   61 |   +8.70   42 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Josh Hart                 =  +1.12      688  |   -0.33  211 |   +1.44   36 |   +3.77  104 |  NYK
  92  Olivier-Maxence Prosper   =  +1.08      224  |   +0.54  121 |   +0.54  104 |  +10.93   24 |  MEM
  93  Duncan Robinson           =  +1.07      569  |   +1.36   58 |   -0.29  204 |   +5.25   77 |  DET
  94  Pete Nance                =  +1.06      226  |   +2.23   22 |   -1.17  289 |   -1.65  195 |  MIL
  95  Toumani Camara            =  +1.02      853  |   +0.17  156 |   +0.85   79 |   +4.28   92 |  POR
  96  Pascal Siakam             =  +1.01      814  |   +0.38  139 |   +0.63   93 |   +2.12  126 |  IND
  97  Tristan da Silva          =  +0.93      682  |   +1.54   46 |   -0.61  230 |   +1.68  133 |  ORL
  98  Thomas Bryant             =  +0.93      263  |   +0.84   90 |   +0.08  162 |   +2.33  122 |  CLE
  99  Keldon Johnson            =  +0.92      582  |   +0.32  142 |   +0.60   98 |   +8.60   43 |  SAS
 100  Gary Payton II            =  +0.90      323  |   -0.58  237 |   +1.48   32 |   +3.72  106 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Tyler Kolek               =  +0.90      271  |   +0.81   93 |   +0.09  159 |   +8.19   45 |  NYK
 102  Gui Santos                =  +0.88      461  |   +2.33   19 |   -1.45  305 |   +1.21  140 |  GSW
 103  Kris Murray               =  +0.88      454  |   -1.21  293 |   +2.09   13 |   +7.78   52 |  MEM
 104  Isaiah Hartenstein        =  +0.85      637  |   +0.85   89 |   +0.00  171 |   +2.82  112 |  OKC
 105  Larry Nance Jr.           =  +0.85      296  |   -0.58  236 |   +1.43   37 |   +4.50   85 |  IND
 106  Georges Niang             =  +0.78      474  |   +0.12  163 |   +0.66   88 |   +2.31  124 |  GSW
 107  Matisse Thybulle          =  +0.76      628  |   +0.58  117 |   +0.18  145 |   +7.72   53 |  LAL
 108  Nikola Jović              =  +0.72      229  |   +0.74   99 |   -0.02  172 |   +4.38   87 |  MIA
 109  Alex Sarr                 =  +0.69      681  |   -0.21  198 |   +0.90   77 |   -3.49  221 |  WAS
 110  Jalen Suggs               =  +0.68      478  |   -0.24  203 |   +0.93   72 |   +2.45  118 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Dean Wade                 =  +0.65      424  |   +1.48   51 |   -0.83  252 |   +2.17  125 |  PHI
 112  Jakob Poeltl              =  +0.64      632  |   +1.11   78 |   -0.47  220 |   +0.21  161 |  TOR
 113  LeBron James              =  +0.64      722  |   +0.46  131 |   +0.18  146 |   +0.69  151 |  PHI
 114  Reed Sheppard             =  +0.62      467  |   +0.74  101 |   -0.11  180 |   +7.88   50 |  HOU
 115  Mo Bamba                  =  +0.62      341  |   +0.44  134 |   +0.19  144 |   -1.95  199 |  UTA
 116  Luka Garza                =  +0.62      324  |   +0.79   95 |   -0.18  192 |   +7.99   49 |  BOS
 117  Bam Adebayo               =  +0.58      864  |   +1.40   55 |   -0.82  249 |   +2.79  114 |  MIA
 118  Ace Bailey                =  +0.58      856  |   +0.49  127 |   +0.09  160 |   -5.35  248 |  UTA
 119  Isaiah Collier            =  +0.58      293  |   -0.59  238 |   +1.17   53 |   -1.10  182 |  UTA
 120  Jordan Hawkins            =  +0.57      228  |   +0.92   87 |   -0.35  209 |   +2.32  123 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Kyle Filipowski           =  +0.57      204  |   +0.22  152 |   +0.35  123 |   +1.24  138 |  UTA
 122  Collin Murray-Boyles      =  +0.53      470  |   +1.09   79 |   -0.56  226 |   +0.79  149 |  TOR
 123  Nikola Jokić              =  +0.53      910  |   -0.09  191 |   +0.62   94 |   +2.62  116 |  DEN
 124  Bryce McGowens            =  +0.52      218  |   +0.58  118 |   -0.06  179 |   +0.45  156 |  NOP
 125  Joel Embiid               =  +0.51      668  |   -0.06  188 |   +0.57  101 |   +1.17  141 |  PHI
 126  Nickeil Alexander-Walker  =  +0.51      824  |   +0.42  135 |   +0.09  161 |   +1.00  145 |  ATL
 127  Marcus Smart              =  +0.49      468  |   -0.97  274 |   +1.46   35 |   +7.69   54 |  HOU
 128  Ty Jerome                 =  +0.49      554  |   -0.33  213 |   +0.82   82 |   +4.32   90 |  MEM
 129  Sam Merrill               =  +0.47      509  |   +0.30  144 |   +0.17  148 |   -0.60  170 |  CLE
 130  Baba Miller               =  +0.46      172  |   +0.64  109 |   -0.18  191 |   +0.90  146 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Derrick Jones Jr.         =  +0.45      668  |   -0.91  268 |   +1.36   39 |   -6.38  266 |  LAC
 132  Tre Jones                 =  +0.44      528  |   -0.83  260 |   +1.26   47 |   -0.35  168 |  CHI
 133  Charles Bassey            =  +0.44      421  |   -0.47  224 |   +0.90   76 |   +0.19  162 |  GSW
 134  Desmond Bane              =  +0.43      819  |   +0.63  110 |   -0.20  196 |   +1.29  137 |  ORL
 135  Danny Wolf                =  +0.42      510  |   +0.70  102 |   -0.28  200 |   -1.67  196 |  BKN
 136  Cade Cunningham           =  +0.39      524  |   +0.53  123 |   -0.14  186 |   +2.86  111 |  DET
 137  Khaman Maluach            =  +0.36      511  |   +1.52   47 |   -1.16  287 |   -0.52  169 |  PHX
 138  Aday Mara                 =  +0.30      495  |   +0.42  136 |   -0.12  181 |   +3.72  105 |  OKC
 139  Scoot Henderson           =  +0.28      675  |   -1.34  304 |   +1.63   22 |   +2.39  120 |  POR
 140  Meleek Thomas             =  +0.28      489  |   +1.96   30 |   -1.68  314 |   -0.66  173 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Dillon Brooks             =  +0.25      779  |   +1.21   72 |   -0.96  268 |   -4.11  228 |  PHX
 142  Brandon Ingram            =  +0.25      288  |   -0.69  245 |   +0.94   71 |   -6.60  267 |  LAC
 143  James Harden              =  +0.24      842  |   +0.13  162 |   +0.11  155 |   -1.97  200 |  CLE
 144  Christian Anderson        =  +0.22      382  |   -0.42  220 |   +0.64   92 |   -2.46  206 |  CHA
 145  Kobe Sanders              =  +0.22      444  |   +0.24  151 |   -0.02  173 |   -3.19  216 |  LAC
 146  OG Anunoby                =  +0.22      705  |   -0.05  185 |   +0.26  134 |   +2.79  115 |  NYK
 147  Walter Clayton Jr.        =  +0.21      413  |   +0.15  158 |   +0.06  165 |   +2.46  117 |  DAL
 148  Ryan Kalkbrenner          =  +0.19      417  |   +1.02   82 |   -0.83  253 |   -2.67  208 |  CHA
 149  Josh Dix                  =  +0.19      176  |   +0.04  174 |   +0.14  152 |   +1.58  134 |  OKC
 150  Ryan Rollins              =  +0.18      656  |   -0.95  270 |   +1.13   55 |   -7.03  273 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Emanuel Sharp             =  +0.14      432  |   -0.56  234 |   +0.71   86 |   -7.10  275 |  SAC
 152  Jevon Carter              =  +0.13      267  |   -0.18  194 |   +0.31  129 |   +2.37  121 |  ORL
 153  Mikel Brown Jr.           =  +0.13      570  |   -0.07  190 |   +0.20  139 |   -3.51  223 |  BKN
 154  Mohamed Diawara           =  +0.13      178  |   +0.34  140 |   -0.21  197 |   +4.12   96 |  NYK
 155  Jake LaRavia              =  +0.09      646  |   -0.84  262 |   +0.93   73 |   +5.75   72 |  LAL
 156  Brandon Williams          =  +0.07      298  |   +3.57    1 |   -3.50  341 |   -0.78  176 |  GSW
 157  Wendell Carter Jr.        =  +0.07      787  |   -0.36  216 |   +0.42  116 |   +0.39  158 |  ORL
 158  Jamison Battle            =  +0.07      506  |   +0.69  104 |   -0.63  231 |   +0.01  163 |  TOR
 159  Brook Lopez               =  +0.04      606  |   -1.27  300 |   +1.31   45 |   -5.44  250 |  LAC
 160  Craig Porter Jr.          =  +0.04      182  |   +0.07  173 |   -0.03  174 |   -1.35  188 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Donovan Mitchell          =  +0.01      878  |   +1.83   36 |   -1.82  319 |   -2.15  201 |  CLE
 162  Morez Johnson Jr.         =  -0.00      452  |   -0.98  276 |   +0.98   70 |   +0.23  160 |  DAL
 163  Buddy Hield               =  -0.03      468  |   +0.25  150 |   -0.28  201 |   -2.25  203 |  CHI
 164  Dennis Schröder           =  -0.04      352  |   -0.52  228 |   +0.48  110 |   -3.33  220 |  CHA
 165  Kelly Oubre Jr.           =  -0.04      654  |   +1.29   64 |   -1.33  299 |   +1.06  143 |  IND
 166  GG Jackson                =  -0.04      180  |   +2.54   12 |   -2.58  334 |   +6.32   67 |  MEM
 167  P.J. Washington           =  -0.04      672  |   -0.21  200 |   +0.17  149 |   -0.22  167 |  DAL
 168  Julian Champagnie         =  -0.05      785  |   +0.74  100 |   -0.79  248 |   +7.87   51 |  SAS
 169  Peyton Watson             =  -0.06      621  |   -0.54  231 |   +0.48  109 |   -1.52  192 |  CLE
 170  Amen Thompson             =  -0.10      847  |   +0.53  122 |   -0.63  232 |   +7.31   56 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Miles Bridges             =  -0.11      755  |   +0.67  106 |   -0.78  246 |   -3.90  226 |  PHX
 172  Norman Powell             =  -0.13      469  |   -0.35  215 |   +0.22  137 |   -5.77  256 |  CHI
 173  Braden Smith              =  -0.14      243  |   -1.21  294 |   +1.07   62 |   -3.30  218 |  IND
 174  Sandro Mamukelashvili     =  -0.15      550  |   +0.80   94 |   -0.95  266 |   +3.39  107 |  LAL
 175  Moussa Diabaté            =  -0.18      667  |   -1.53  311 |   +1.35   41 |   -4.18  229 |  CHA
 176  Jordan McLaughlin         =  -0.19      225  |   -0.68  244 |   +0.49  108 |   +1.51  135 |  SAS
 177  Trae Young                =  -0.19      918  |   +0.08  170 |   -0.27  198 |   -5.64  253 |  WAS
 178  Michael Porter Jr.        =  -0.20      843  |   +0.96   85 |   -1.16  285 |   -3.19  217 |  NOP
 179  Isaiah Jackson            =  -0.20      407  |   +1.17   77 |   -1.37  302 |   -7.29  278 |  LAC
 180  Max Christie              =  -0.20      374  |   -0.60  240 |   +0.39  119 |   -0.61  171 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Kyle Kuzma                =  -0.22      631  |   -0.87  263 |   +0.64   91 |   -8.27  292 |  MIL
 182  Javon Small               =  -0.23      368  |   +2.06   27 |   -2.28  331 |   +4.12   95 |  MEM
 183  Jaylon Tyson              =  -0.24      385  |   +0.10  167 |   -0.34  208 |   -2.82  212 |  CLE
 184  Myron Gardner             =  -0.26      196  |   -0.20  196 |   -0.06  178 |   +0.28  159 |  MIA
 185  Kenrich Williams          =  -0.27      580  |   -1.26  297 |   +0.98   68 |   +1.41  136 |  OKC
 186  Jaylen Brown              =  -0.28      557  |   -0.93  269 |   +0.65   90 |   +0.42  157 |  PHI
 187  Ja'Kobe Walter            =  -0.28      814  |   +0.86   88 |   -1.14  283 |   -1.94  198 |  TOR
 188  Naz Reid                  =  -0.29      812  |   -1.27  299 |   +0.98   69 |   -4.22  231 |  CHA
 189  Dylan Cardwell            =  -0.30      219  |   -0.78  253 |   +0.47  112 |   -7.54  281 |  SAC
 190  Jarrett Allen             =  -0.33      673  |   +0.57  119 |   -0.90  261 |   -2.49  207 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Ja Morant                 =  -0.34      361  |   +0.15  159 |   -0.49  222 |   +0.69  150 |  POR
 192  Bones Hyland              =  -0.34      484  |   +0.98   83 |   -1.32  298 |   +4.60   84 |  MIN
 193  Jusuf Nurkić              =  -0.34      190  |   +0.40  138 |   -0.74  244 |   -6.07  263 |  UTA
 194  Rudy Gobert               =  -0.35      777  |   -1.68  316 |   +1.33   42 |   +6.27   68 |  MIN
 195  Evan Mobley               =  -0.35      516  |   -0.31  209 |   -0.04  175 |   -3.32  219 |  CLE
 196  CJ McCollum               =  -0.35      369  |   -0.22  201 |   -0.13  184 |   +1.99  129 |  ATL
 197  Ryan Conwell              =  -0.39      481  |   -0.26  205 |   -0.13  185 |   +0.67  152 |  MIA
 198  Tidjane Salaün            =  -0.39      272  |   -0.54  232 |   +0.16  151 |   -5.12  245 |  CHA
 199  Quenton Jackson           =  -0.39      441  |   -0.78  252 |   +0.39  120 |   -1.17  183 |  IND
 200  Grant Williams            =  -0.39      248  |   +0.29  145 |   -0.69  237 |   -4.65  239 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Keon Ellis                =  -0.40      465  |   -0.95  271 |   +0.55  103 |   -4.78  243 |  BKN
 202  Robert Williams III       =  -0.41      344  |   +0.75   97 |   -1.16  286 |   -1.32  187 |  POR
 203  Jabari Walker             =  -0.41      335  |   -0.53  229 |   +0.11  154 |   -2.80  211 |  PHI
 204  Marcus Sasser             =  -0.41      190  |   -0.05  186 |   -0.36  210 |   -4.52  235 |  DAL
 205  Jordan Walsh              =  -0.43      380  |   -0.66  242 |   +0.24  136 |   +6.43   65 |  BOS
 206  Karlo Matković            =  -0.45      320  |   -0.88  265 |   +0.43  115 |   -4.73  241 |  NOP
 207  Kyshawn George            =  -0.46      908  |   +0.75   96 |   -1.21  292 |   -5.60  252 |  WAS
 208  De'Anthony Melton         =  -0.46      558  |   +1.21   71 |   -1.67  313 |   -2.39  205 |  GSW
 209  Jay Huff                  =  -0.47      302  |   -1.12  285 |   +0.66   89 |   -1.64  193 |  IND
 210  Svi Mykhailiuk            =  -0.48      464  |   -0.28  207 |   -0.20  195 |   -5.55  251 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Luguentz Dort             =  -0.49      600  |   +0.50  125 |   -0.99  269 |   -0.18  165 |  ATL
 212  Cameron Boozer            =  -0.49      492  |   +1.19   75 |   -1.68  315 |   +4.10   98 |  MEM
 213  Hugo González             =  -0.50      389  |   -1.75  318 |   +1.25   50 |   +4.27   93 |  BOS
 214  Jarred Vanderbilt         =  -0.50      200  |   -0.98  275 |   +0.48  111 |   -1.30  186 |  LAL
 215  Jalen Smith               =  -0.51      585  |   +0.48  129 |   -0.99  271 |   -6.72  268 |  CHI
 216  Caleb Martin              =  -0.52      434  |   +1.34   60 |   -1.87  320 |   +1.24  139 |  DAL
 217  T.J. McConnell            =  -0.53      208  |   -0.15  193 |   -0.38  211 |   -3.98  227 |  IND
 218  Al Horford                =  -0.54      373  |   -3.81  340 |   +3.27    4 |   -3.11  214 |  GSW
 219  Anthony Davis             =  -0.54      832  |   +0.49  128 |   -1.03  273 |   -5.86  259 |  WAS
 220  Jaylen Wells              =  -0.55      722  |   -2.33  335 |   +1.78   20 |   +2.96  110 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Tyrese Maxey              =  -0.56      947  |   +0.27  149 |   -0.83  251 |   -1.04  180 |  PHI
 222  Adem Bona                 =  -0.57      276  |   -0.39  218 |   -0.18  193 |   -4.65  238 |  PHI
 223  Ivica Zubac               =  -0.58      569  |   -0.05  187 |   -0.53  224 |   -1.27  184 |  IND
 224  Brandon Miller            =  -0.58      730  |   -0.01  178 |   -0.57  227 |   -4.29  232 |  CHA
 225  Micah Peavy               =  -0.58      303  |   -0.78  254 |   +0.20  140 |   -0.83  177 |  OKC
 226  Daeqwon Plowden           =  -0.61      173  |   -0.14  192 |   -0.48  221 |  -10.77  312 |  SAC
 227  Jamal Shead               =  -0.63      596  |   +0.10  168 |   -0.73  242 |   -1.65  194 |  TOR
 228  Trevon Brazile            =  -0.63      450  |   -0.73  250 |   +0.10  157 |   -3.18  215 |  DEN
 229  Kevin Huerter             =  -0.68      668  |   -2.30  333 |   +1.62   23 |   +0.86  147 |  DET
 230  Keyonte George            =  -0.73      922  |   -0.03  180 |   -0.70  239 |   -6.96  272 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Ousmane Dieng             =  -0.73      302  |   +1.25   68 |   -1.98  322 |   -8.91  300 |  MIL
 232  AJ Dybantsa               =  -0.74      790  |   -0.46  223 |   -0.28  199 |   -7.38  279 |  WAS
 233  Zaccharie Risacher        =  -0.74      621  |   -1.84  324 |   +1.09   59 |   -1.43  189 |  DAL
 234  Yves Missi                =  -0.76      325  |   -0.95  272 |   +0.19  142 |   -7.08  274 |  NOP
 235  Obi Toppin                =  -0.78      488  |   +0.01  177 |   -0.79  247 |   -1.45  190 |  IND
 236  Brayden Burries           =  -0.82      661  |   +0.30  143 |   -1.12  281 |   -9.59  302 |  MIL
 237  Dominick Barlow           =  -0.82      185  |   -1.10  283 |   +0.28  133 |   -5.80  257 |  PHI
 238  Kris Dunn                 =  -0.83      595  |   -1.14  289 |   +0.31  127 |   -7.16  277 |  LAC
 239  Kentavious Caldwell-Pope  =  -0.83      671  |   +0.11  164 |   -0.94  264 |   -2.20  202 |  PHI
 240  Jalen Brunson             =  -0.83      948  |   -0.45  221 |   -0.39  212 |   +1.04  144 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Anthony Black             =  -0.84      658  |   +0.02  176 |   -0.86  258 |   -1.27  185 |  ORL
 242  Keaton Wagler             =  -0.90      523  |   -1.09  282 |   +0.19  143 |   -5.66  255 |  LAC
 243  Tre Johnson               =  -0.91      468  |   -0.51  226 |   -0.40  214 |   -7.62  284 |  WAS
 244  Pelle Larsson             =  -0.93      614  |   -1.43  309 |   +0.50  106 |   +1.13  142 |  MIA
 245  Egor Dëmin                =  -0.93      444  |   +1.26   66 |   -2.19  327 |   -5.33  247 |  BKN
 246  Bub Carrington            =  -0.94      324  |   +0.18  154 |   -1.12  282 |   -7.79  286 |  WAS
 247  Julius Randle             =  -0.94      881  |   +0.62  112 |   -1.56  310 |   -4.64  237 |  BKN
 248  Khris Middleton           =  -0.96      277  |   -0.25  204 |   -0.71  241 |   -8.65  296 |  WAS
 249  Trey Murphy III           =  -0.96      599  |   +0.50  126 |   -1.46  306 |   -6.25  265 |  BKN
 250  Terrence Shannon Jr       =  -0.98      544  |   +0.11  166 |   -1.09  277 |   +3.13  109 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Domantas Sabonis          =  -0.99      748  |   -0.03  182 |   -0.96  267 |  -11.57  318 |  SAC
 252  Jase Richardson           =  -1.01      264  |   -1.25  296 |   +0.24  135 |   -4.82  244 |  ORL
 253  Saddiq Bey                =  -1.02      821  |   +0.59  116 |   -1.61  312 |   -5.22  246 |  NOP
 254  Jaylin Williams           =  -1.02      190  |   -0.33  212 |   -0.69  238 |   -4.74  242 |  OKC
 255  Josh Okogie               =  -1.02      444  |   -2.56  337 |   +1.54   24 |   -8.31  293 |  UTA
 256  Tyrese Proctor            =  -1.03      484  |   +0.28  146 |   -1.31  297 |   -4.57  236 |  CLE
 257  Anfernee Simons           =  -1.04      610  |   -0.59  239 |   -0.45  218 |   -2.69  209 |  PHI
 258  Will Richard              =  -1.05      422  |   -0.06  189 |   -0.99  270 |   -4.68  240 |  GSW
 259  Jarace Walker             =  -1.08      354  |   -1.51  310 |   +0.44  114 |   -3.05  213 |  IND
 260  Mikal Bridges             =  -1.09      796  |   -1.26  298 |   +0.17  147 |   +0.50  155 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Josh Giddey               =  -1.10      685  |   +0.94   86 |   -2.04  324 |   -7.51  280 |  CHI
 262  Darryn Peterson           =  -1.10      826  |   -0.82  257 |   -0.28  202 |   -7.92  289 |  UTA
 263  Jared McCain              =  -1.11      740  |   +0.15  157 |   -1.26  294 |   -0.01  164 |  OKC
 264  De'Andre Hunter           =  -1.12      789  |   -1.19  292 |   +0.07  164 |  -10.92  315 |  SAC
 265  Miles McBride             =  -1.16      378  |   -0.68  243 |   -0.49  223 |   -1.06  181 |  NYK
 266  Draymond Green            =  -1.18      546  |   -2.67  339 |   +1.49   29 |   -4.49  233 |  GSW
 267  Immanuel Quickley         =  -1.18      745  |   -0.51  227 |   -0.67  236 |   -2.79  210 |  TOR
 268  Tim Hardaway Jr.          =  -1.21      180  |   -0.21  197 |   -1.01  272 |   -5.83  258 |  MIA
 269  LJ Cryer                  =  -1.22      178  |   +0.22  153 |   -1.44  304 |  -10.44  308 |  GSW
 270  Mitchell Robinson         =  -1.25      374  |   -1.58  313 |   +0.32  124 |   +2.05  127 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Jose Alvarado             =  -1.27      208  |   -1.33  303 |   +0.06  166 |   -6.84  269 |  NYK
 272  Jayson Kent               =  -1.28      230  |   -0.89  267 |   -0.40  213 |   -5.66  254 |  POR
 273  Max Strus                 =  -1.29      459  |   -0.96  273 |   -0.33  206 |   -9.22  301 |  LAC
 274  Jordan Poole              =  -1.30      466  |   +0.13  160 |   -1.43  303 |   -7.62  283 |  BKN
 275  Andre Drummond            =  -1.31      281  |   -1.62  315 |   +0.31  128 |   -4.18  230 |  NYK
 276  Jalen Johnson             =  -1.33      694  |   -1.28  301 |   -0.06  176 |   -1.77  197 |  ATL
 277  Carter Bryant             =  -1.37      407  |   -0.54  230 |   -0.83  254 |   +0.54  154 |  SAS
 278  Brice Sensabaugh          =  -1.38      588  |   -0.72  249 |   -0.65  235 |   -7.71  285 |  UTA
 279  Jaime Jaquez Jr.          =  -1.38      664  |   -0.33  214 |   -1.05  274 |  -10.39  306 |  MIL
 280  Malik Monk                =  -1.42      339  |   -0.82  258 |   -0.59  228 |  -13.20  329 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Caleb Wilson              =  -1.52      307  |   +0.04  175 |   -1.57  311 |  -11.94  319 |  CHI
 282  Isaiah Stewart            =  -1.54      415  |   -1.83  323 |   +0.30  130 |   -0.95  178 |  MEM
 283  Leaky Black               =  -1.57      350  |   -1.88  325 |   +0.32  126 |  -12.74  325 |  SAC
 284  Rui Hachimura             =  -1.57      653  |   -0.48  225 |   -1.09  279 |   -9.83  303 |  LAC
 285  Kel'el Ware               =  -1.65      622  |   -0.82  259 |   -0.83  250 |  -10.71  310 |  MIL
 286  Marvin Bagley III         =  -1.66      318  |   -0.19  195 |   -1.47  307 |   -9.88  304 |  DEN
 287  Deandre Ayton             =  -1.67      271  |   -0.81  256 |   -0.86  257 |  -11.96  320 |  WAS
 288  Zach LaVine               =  -1.67      588  |   -0.30  208 |   -1.37  301 |  -13.23  330 |  SAC
 289  RJ Barrett                =  -1.68      562  |   -1.24  295 |   -0.43  216 |   -6.01  262 |  TOR
 290  Oso Ighodaro              =  -1.70      551  |   -1.37  305 |   -0.33  207 |   -6.87  270 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  AJ Green                  =  -1.74      419  |   -0.87  264 |   -0.87  260 |  -12.19  322 |  MIL
 292  Ziaire Williams           =  -1.76      503  |   +0.65  108 |   -2.41  332 |   +0.66  153 |  LAL
 293  Myles Turner              =  -1.80      497  |   -1.90  327 |   +0.10  158 |  -12.55  323 |  MIL
 294  Chaney Johnson            =  -1.80      248  |   -2.57  338 |   +0.77   84 |  -14.52  332 |  BKN
 295  Royce O'Neale             =  -1.82      350  |   -1.38  307 |   -0.44  217 |  -10.46  309 |  CHA
 296  Aaron Nesmith             =  -1.84      688  |   -1.14  287 |   -0.71  240 |   -3.56  224 |  IND
 297  Jaxson Hayes              =  -1.85      556  |   -2.32  334 |   +0.47  113 |  -11.26  316 |  UTA
 298  Moritz Wagner             =  -1.86      290  |   -1.00  277 |   -0.86  256 |  -12.80  327 |  BKN
 299  Tyler Herro               =  -1.92      822  |   +0.61  114 |   -2.54  333 |  -10.85  314 |  MIL
 300  Nolan Traore              =  -1.93      312  |   +0.13  161 |   -2.06  325 |  -10.77  311 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Bogdan Bogdanović         =  -1.94      284  |   +0.27  147 |   -2.21  328 |   -3.50  222 |  HOU
 302  Jock Landale              =  -1.97      196  |   -0.76  251 |   -1.21  291 |  -11.44  317 |  ATL
 303  Will Riley                =  -1.98      269  |   -1.43  308 |   -0.55  225 |  -15.35  334 |  WAS
 304  Ronald Holland II         =  -1.99      382  |   -1.83  322 |   -0.16  188 |   -3.62  225 |  DET
 305  Nikola Vučević            =  -1.99      274  |   -0.66  241 |   -1.33  300 |   -8.02  290 |  ORL
 306  Collin Sexton             =  -1.99      435  |   -1.12  284 |   -0.87  259 |   -2.32  204 |  LAL
 307  Keegan Murray             =  -2.00      522  |   -0.83  261 |   -1.17  288 |  -12.89  328 |  SAC
 308  John Collins              =  -2.03      671  |   -1.18  291 |   -0.86  255 |   -1.51  191 |  DET
 309  Payton Pritchard          =  -2.05      679  |   -1.90  326 |   -0.15  187 |   +1.94  130 |  BOS
 310  Darius Acuff Jr.          =  -2.08      921  |   -1.14  288 |   -0.94  265 |  -12.01  321 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Noah Clowney              =  -2.09      606  |   -0.31  210 |   -1.78  317 |   -8.73  298 |  BKN
 312  Isaac Okoro               =  -2.10      652  |   -1.78  319 |   -0.32  205 |   -8.53  295 |  CHI
 313  Matas Buzelis             =  -2.16      738  |   -0.01  179 |   -2.15  326 |   -8.32  294 |  CHI
 314  Harrison Barnes           =  -2.17      351  |   -1.99  329 |   -0.19  194 |   -0.98  179 |  SAS
 315  Spencer Jones             =  -2.23      195  |   -1.13  286 |   -1.09  278 |  -19.48  340 |  DEN
 316  Derik Queen               =  -2.25      616  |   -1.06  280 |   -1.19  290 |   -7.90  288 |  NOP
 317  DeMar DeRozan             =  -2.27      502  |   -1.05  279 |   -1.22  293 |   -8.03  291 |  DEN
 318  Grayson Allen             =  -2.29      585  |   -1.01  278 |   -1.28  296 |   -7.81  287 |  CHA
 319  Jalen Green               =  -2.30      696  |   -1.15  290 |   -1.15  284 |   -8.66  297 |  NOP
 320  Leonard Miller            =  -2.31      196  |   -1.38  306 |   -0.93  263 |  -15.85  335 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Bennedict Mathurin        =  -2.37      189  |   -1.61  314 |   -0.75  245 |  -15.92  336 |  NOP
 322  Sion James                =  -2.40      561  |   -2.28  332 |   -0.12  182 |   -8.82  299 |  CHA
 323  Naji Marshall             =  -2.57      529  |   -2.40  336 |   -0.17  189 |   -5.86  260 |  DAL
 324  Kasparas Jakučionis       =  -2.57      320  |   -1.29  302 |   -1.28  295 |  -16.29  337 |  MIL
 325  Jamal Cain                =  -2.60      248  |   -2.14  331 |   -0.46  219 |  -12.73  324 |  ORL
 326  Devin Booker              =  -2.65      910  |   -0.42  219 |   -2.23  329 |   -6.96  271 |  PHX
 327  Kingston Flemings         =  -2.65      550  |   -0.70  246 |   -1.94  321 |   -5.93  261 |  ATL
 328  Bilal Coulibaly           =  -2.85      623  |   -1.79  320 |   -1.06  276 |  -10.84  313 |  WAS
 329  Mario Hezonja             =  -2.86      411  |   -1.08  281 |   -1.78  316 |   -9.92  305 |  CLE
 330  Darius Garland            =  -2.89      805  |   -0.24  202 |   -2.65  335 |  -10.43  307 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Yaxel Lendeborg           =  -2.89      829  |   +0.09  169 |   -2.98  338 |   -6.10  264 |  GSW
 332  Nate Ament                =  -2.92      478  |   +0.07  172 |   -2.99  339 |  -15.34  333 |  MIL
 333  Jeremiah Fears            =  -2.93      852  |   -0.28  206 |   -2.66  336 |   -7.56  282 |  NOP
 334  Nique Clifford            =  -3.02      272  |   -1.54  312 |   -1.48  308 |  -12.80  326 |  OKC
 335  Andrew Wiggins            =  -3.13      627  |   +0.11  165 |   -3.25  340 |   -4.49  234 |  MIA
 336  Dejounte Murray           =  -3.15      364  |   -0.88  266 |   -2.28  330 |  -14.18  331 |  PHX
 337  Precious Achiuwa          =  -3.23      501  |   -1.74  317 |   -1.49  309 |  -16.96  338 |  SAC
 338  Luke Kornet               =  -3.47      372  |   -0.81  255 |   -2.66  337 |   -7.15  276 |  SAS
 339  Lauri Markkanen           =  -3.71      360  |   -1.93  328 |   -1.78  318 |  -19.30  339 |  UTA
 340  Sidy Cissoko              =  -3.79      693  |   -4.07  341 |   +0.28  132 |   -5.35  249 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 17
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Tyus Jones                =  -4.06      187  |   -2.07  330 |   -1.99  323 |  -30.71  341 |  DEN
```
