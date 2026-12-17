# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-16. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 16 Wednesday, 394 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 171+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.8 points
per 48 minutes; pace = 97.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.32      819  |   +2.85    7 |   +4.46    1 |  +22.01    1 |  SAS
   2  De'Aaron Fox              =  +4.74      653  |   +2.51   15 |   +2.24   11 |  +19.31    2 |  SAS
   3  Stephen Curry             =  +4.47      386  |   +1.21   67 |   +3.26    5 |  +11.94   18 |  GSW
   4  Luka Dončić               =  +4.42      800  |   +3.27    2 |   +1.15   56 |  +11.52   20 |  LAL
   5  Dylan Harper              =  +4.31      632  |   +2.26   20 |   +2.05   14 |  +18.21    3 |  SAS
   6  Alex Caruso               =  +4.26      429  |   +1.38   55 |   +2.87    7 |  +14.32   10 |  OKC
   7  Zach Edey                 =  +3.95      455  |   +0.27  146 |   +3.68    3 |  +15.14    7 |  MEM
   8  Sam Hauser                =  +3.64      579  |   +2.53   13 |   +1.12   59 |  +15.65    5 |  BOS
   9  Landry Shamet             =  +3.58      768  |   +1.46   50 |   +2.13   12 |   +8.85   40 |  NYK
  10  Cooper Flagg              =  +3.56      836  |   +1.78   38 |   +1.78   21 |   +6.54   63 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Paul Reed                 =  +3.54      530  |   +1.60   42 |   +1.93   18 |  +11.98   17 |  DET
  12  Derrick White             =  +3.49      757  |   +2.16   25 |   +1.33   43 |  +12.82   13 |  BOS
  13  Dyson Daniels             =  +3.46      806  |   -0.44  222 |   +3.90    2 |   +6.56   62 |  ATL
  14  Karl-Anthony Towns        =  +3.36      818  |   +3.26    3 |   +0.11  150 |   +8.14   46 |  NYK
  15  Paul George               =  +3.27      636  |   +2.26   21 |   +1.02   67 |  +14.59    8 |  BOS
  16  Neemias Queta             =  +3.23      597  |   +1.17   73 |   +2.05   15 |  +15.42    6 |  BOS
  17  Walker Kessler            =  +3.18      799  |   +2.58   10 |   +0.60   97 |  +10.53   28 |  LAL
  18  Damian Lillard            =  +3.18      540  |   +1.59   43 |   +1.59   27 |   +9.31   37 |  POR
  19  Kevin Durant              =  +3.08      902  |   +2.17   24 |   +0.90   78 |  +11.86   19 |  HOU
  20  Cam Spencer               =  +3.07      709  |   +1.95   33 |   +1.12   57 |  +10.33   30 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Jaden McDaniels           =  +3.03      921  |   +1.51   49 |   +1.52   29 |  +10.07   32 |  MIN
  22  Fred VanVleet             =  +3.01      652  |   +2.91    6 |   +0.10  153 |  +14.00   11 |  HOU
  23  Alperen Sengun            =  +2.92      793  |   +2.52   14 |   +0.41  117 |  +12.20   16 |  HOU
  24  Jabari Smith Jr.          =  +2.84      873  |   +2.00   30 |   +0.84   80 |  +11.24   23 |  HOU
  25  Deni Avdija               =  +2.81      789  |   +2.92    5 |   -0.10  178 |   +6.80   60 |  POR
  26  Klay Thompson             =  +2.80      613  |   +2.80    8 |   +0.00  168 |   +8.73   41 |  MIA
  27  Patrick Williams          =  +2.79      371  |   +1.51   48 |   +1.28   47 |   +9.52   34 |  CHI
  28  Austin Reaves             =  +2.66      723  |   +2.37   18 |   +0.28  131 |   +9.36   36 |  LAL
  29  LaMelo Ball               =  +2.63      611  |   +0.63  114 |   +2.00   16 |  +11.46   21 |  MIN
  30  Daniss Jenkins            =  +2.59      816  |   +1.32   58 |   +1.27   48 |   +6.67   61 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jayson Tatum              =  +2.55      844  |   +1.06   79 |   +1.49   32 |  +10.31   31 |  BOS
  32  Ausar Thompson            =  +2.54      748  |   +1.31   59 |   +1.24   52 |   +7.26   57 |  DET
  33  Giannis Antetokounmpo     =  +2.53      776  |   +1.41   53 |   +1.11   60 |   +6.50   64 |  MIA
  34  Andrew Nembhard           =  +2.53      711  |   +1.86   34 |   +0.67   89 |   +5.16   80 |  IND
  35  Jahmai Mashack            =  +2.52      192  |   +0.54  121 |   +1.97   17 |  +17.26    4 |  MEM
  36  Day'Ron Sharpe            =  +2.41      669  |   +1.85   35 |   +0.56  100 |   +1.82  129 |  BKN
  37  Cedric Coward             =  +2.31      798  |   +3.05    4 |   -0.74  243 |   +8.11   47 |  MEM
  38  Jamal Murray              =  +2.28      829  |   +1.98   31 |   +0.30  129 |   +5.93   72 |  DEN
  39  Taylor Hendricks          =  +2.25      410  |   +1.63   41 |   +0.61   94 |  +10.76   26 |  MEM
  40  Corey Kispert             =  +2.19      268  |   +0.71  101 |   +1.48   35 |  +13.95   12 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Ryan Dunn                 =  +2.13      409  |   +0.65  108 |   +1.47   36 |   +6.89   59 |  PHX
  42  Jrue Holiday              =  +2.10      618  |   +2.39   17 |   -0.29  202 |   +6.21   70 |  POR
  43  Ayo Dosunmu               =  +2.10      928  |   -0.71  249 |   +2.81    8 |   +8.92   38 |  MIN
  44  Stephon Castle            =  +2.05      845  |   +1.69   40 |   +0.36  120 |  +12.50   14 |  SAS
  45  Jordan Goodwin            =  +2.02      463  |   +1.80   37 |   +0.22  136 |   +6.01   71 |  PHX
  46  Donovan Clingan           =  +1.92      713  |   +1.19   72 |   +0.73   87 |   +5.65   74 |  POR
  47  Luke Kennard              =  +1.90      361  |   +1.30   61 |   +0.59   98 |   +8.01   48 |  PHX
  48  Joan Beringer             =  +1.89      439  |   +2.06   26 |   -0.17  187 |  +10.00   33 |  MIN
  49  Ajay Mitchell             =  +1.87      707  |   +0.83   92 |   +1.04   66 |   +5.10   81 |  OKC
  50  Zion Williamson           =  +1.84      839  |   +2.47   16 |   -0.63  233 |   -0.77  177 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Trendon Watford           =  +1.80      258  |   -0.72  250 |   +2.51    9 |   +4.88   83 |  NOP
  52  Jonathan Kuminga          =  +1.79      860  |   +0.60  116 |   +1.19   54 |   +8.60   44 |  MIN
  53  Davion Mitchell           =  +1.77      922  |   +2.05   28 |   -0.28  200 |   +4.38   91 |  MIA
  54  Allen Graves              =  +1.77      505  |   +1.25   64 |   +0.52  103 |   +4.10   98 |  TOR
  55  Trey Lyles                =  +1.77      582  |   +1.26   63 |   +0.50  105 |   +9.45   35 |  MIN
  56  Daniel Gafford            =  +1.76      600  |   +2.57   11 |   -0.82  249 |   +5.09   82 |  DAL
  57  Baylor Scheierman         =  +1.74      530  |   -0.55  234 |   +2.29   10 |  +10.39   29 |  BOS
  58  Devin Vassell             =  +1.72      817  |   -0.03  183 |   +1.75   23 |  +12.29   15 |  SAS
  59  Aaron Wiggins             =  +1.71      659  |   -0.14  192 |   +1.84   19 |   +4.86   84 |  ATL
  60  Franz Wagner              =  +1.70      818  |   +0.70  103 |   +1.00   69 |   +2.82  114 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Goga Bitadze              =  +1.68      416  |   +1.37   56 |   +0.31  128 |   +6.35   67 |  ORL
  62  Zuby Ejiofor              =  +1.67      279  |   +0.26  148 |   +1.41   40 |  +11.40   22 |  ATL
  63  Brandin Podziemski        =  +1.66      791  |   +0.75   96 |   +0.92   75 |   +0.81  147 |  GSW
  64  Jerami Grant              =  +1.64      395  |   +2.68    9 |   -1.04  272 |  +10.86   25 |  MEM
  65  VJ Edgecombe              =  +1.63      886  |   +0.97   83 |   +0.66   91 |   +1.69  131 |  PHI
  66  Collin Gillespie          =  +1.60      642  |   +1.19   71 |   +0.41  115 |   +3.24  108 |  PHX
  67  Kyrie Irving              =  +1.60      615  |   +1.57   45 |   +0.04  162 |   +3.96  101 |  DAL
  68  Bobby Portis Jr.          =  +1.58      481  |   +0.33  137 |   +1.26   50 |   +4.78   85 |  MIA
  69  Jaylen Clark              =  +1.52      180  |   +0.50  126 |   +1.02   68 |  +14.54    9 |  MIN
  70  Scottie Barnes            =  +1.51      699  |   +0.46  131 |   +1.06   64 |   +1.72  130 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Santi Aldama              =  +1.50      233  |   +1.30   60 |   +0.20  140 |   +8.88   39 |  DAL
  72  Bennett Stirtz            =  +1.47      514  |   -0.04  186 |   +1.51   30 |   +5.61   75 |  OKC
  73  Tyrese Haliburton         =  +1.40      214  |   +0.66  107 |   +0.74   86 |  +10.66   27 |  IND
  74  Gradey Dick               =  +1.39      264  |   +0.62  115 |   +0.78   83 |   +3.93  102 |  LAC
  75  Josh Green                =  +1.39      397  |   +0.46  130 |   +0.93   74 |   -0.73  175 |  UTA
  76  Herbert Jones             =  +1.39      650  |   -1.79  319 |   +3.18    6 |   -0.21  163 |  NOP
  77  Christian Braun           =  +1.34      759  |   +1.41   52 |   -0.08  177 |   +5.19   79 |  DEN
  78  Cameron Johnson           =  +1.32      592  |   +2.02   29 |   -0.70  241 |   +4.42   89 |  DEN
  79  Noa Essengue              =  +1.30      338  |   +1.42   51 |   -0.11  180 |   +4.37   92 |  CHI
  80  Alijah Martin             =  +1.28      313  |   -0.03  185 |   +1.31   45 |   +4.48   88 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Quentin Grimes            =  +1.27      702  |   -0.57  236 |   +1.84   20 |   +7.46   55 |  LAL
  82  Nic Claxton               =  +1.27      337  |   +0.18  155 |   +1.09   62 |   +5.59   76 |  CHI
  83  Javonte Green             =  +1.27      405  |   -0.21  197 |   +1.48   34 |   +7.17   58 |  DET
  84  Shai Gilgeous-Alexander   =  +1.27      855  |   +2.18   23 |   -0.91  260 |   +4.09  100 |  OKC
  85  Isaiah Joe                =  +1.23      388  |   +1.06   80 |   +0.17  146 |   +6.50   65 |  DET
  86  Coby White                =  +1.17      462  |   +1.77   39 |   -0.60  228 |   -0.63  173 |  CHA
  87  Tari Eason                =  +1.16      644  |   +0.08  169 |   +1.07   63 |   +8.70   42 |  HOU
  88  Aaron Gordon              =  +1.12      648  |   +1.09   77 |   +0.02  164 |   +5.32   77 |  DEN
  89  Josh Hart                 =  +1.12      688  |   -0.32  211 |   +1.43   38 |   +3.77  103 |  NYK
  90  Olivier-Maxence Prosper   =  +1.08      224  |   +0.54  122 |   +0.55  101 |  +10.93   24 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Duncan Robinson           =  +1.08      569  |   +1.37   57 |   -0.29  201 |   +5.26   78 |  DET
  92  Pete Nance                =  +1.07      226  |   +2.23   22 |   -1.16  285 |   -1.65  194 |  MIL
  93  Onyeka Okongwu            =  +1.06      768  |   +0.84   91 |   +0.22  135 |   +2.23  123 |  ATL
  94  Toumani Camara            =  +0.95      816  |   +0.15  156 |   +0.79   82 |   +4.12   96 |  POR
  95  Thomas Bryant             =  +0.93      263  |   +0.85   89 |   +0.09  158 |   +2.33  120 |  CLE
  96  Tristan da Silva          =  +0.92      682  |   +1.54   46 |   -0.62  230 |   +1.68  132 |  ORL
  97  Keldon Johnson            =  +0.92      582  |   +0.31  138 |   +0.60   96 |   +8.61   43 |  SAS
  98  Gary Payton II            =  +0.90      323  |   -0.59  238 |   +1.49   31 |   +3.72  105 |  GSW
  99  Gui Santos                =  +0.90      461  |   +2.33   19 |   -1.44  302 |   +1.21  140 |  GSW
 100  Tyler Kolek               =  +0.89      271  |   +0.80   93 |   +0.09  155 |   +8.19   45 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Jalen Slawson             =  +0.89      324  |   +0.28  145 |   +0.61   95 |   +3.40  106 |  IND
 102  Kris Murray               =  +0.87      454  |   -1.21  294 |   +2.08   13 |   +7.78   52 |  MEM
 103  Isaiah Hartenstein        =  +0.85      637  |   +0.85   90 |   +0.01  167 |   +2.82  113 |  OKC
 104  Larry Nance Jr.           =  +0.82      296  |   -0.60  241 |   +1.42   39 |   +4.50   87 |  IND
 105  Pascal Siakam             =  +0.80      778  |   +0.26  147 |   +0.54  102 |   +2.07  124 |  IND
 106  Georges Niang             =  +0.79      474  |   +0.12  161 |   +0.67   90 |   +2.31  122 |  GSW
 107  Matisse Thybulle          =  +0.75      628  |   +0.58  118 |   +0.18  144 |   +7.72   53 |  LAL
 108  Nikola Jović              =  +0.73      229  |   +0.74   97 |   -0.01  169 |   +4.38   90 |  MIA
 109  Alex Sarr                 =  +0.68      681  |   -0.22  199 |   +0.90   77 |   -3.49  223 |  WAS
 110  Jalen Suggs               =  +0.67      478  |   -0.24  202 |   +0.91   76 |   +2.45  118 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Jakob Poeltl              =  +0.64      632  |   +1.11   75 |   -0.47  220 |   +0.21  159 |  TOR
 112  Mo Bamba                  =  +0.63      341  |   +0.44  132 |   +0.19  143 |   -1.95  200 |  UTA
 113  Reed Sheppard             =  +0.63      467  |   +0.74   99 |   -0.11  179 |   +7.89   50 |  HOU
 114  Luka Garza                =  +0.61      324  |   +0.80   94 |   -0.18  189 |   +7.99   49 |  BOS
 115  Jordan Hawkins            =  +0.58      228  |   +0.92   86 |   -0.33  208 |   +2.32  121 |  CHI
 116  Bam Adebayo               =  +0.58      864  |   +1.40   54 |   -0.82  248 |   +2.79  115 |  MIA
 117  Isaiah Collier            =  +0.58      293  |   -0.59  239 |   +1.17   55 |   -1.10  183 |  UTA
 118  Ace Bailey                =  +0.58      856  |   +0.49  128 |   +0.09  157 |   -5.35  246 |  UTA
 119  Kyle Filipowski           =  +0.57      204  |   +0.22  151 |   +0.35  121 |   +1.24  139 |  UTA
 120  Collin Murray-Boyles      =  +0.55      470  |   +1.09   76 |   -0.55  225 |   +0.79  149 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Nikola Jokić              =  +0.53      871  |   +0.06  173 |   +0.47  112 |   +2.94  111 |  DEN
 122  Jaylen Brown              =  +0.52      532  |   -0.57  237 |   +1.10   61 |   +2.04  126 |  PHI
 123  Scoot Henderson           =  +0.52      653  |   -1.08  283 |   +1.60   26 |   +2.74  117 |  POR
 124  Bryce McGowens            =  +0.51      218  |   +0.58  119 |   -0.06  176 |   +0.45  155 |  NOP
 125  Marcus Smart              =  +0.50      468  |   -0.96  275 |   +1.46   37 |   +7.69   54 |  HOU
 126  Ty Jerome                 =  +0.48      554  |   -0.33  214 |   +0.81   81 |   +4.32   93 |  MEM
 127  Sam Merrill               =  +0.48      509  |   +0.31  139 |   +0.17  145 |   -0.60  172 |  CLE
 128  Baba Miller               =  +0.46      172  |   +0.64  109 |   -0.18  188 |   +0.90  145 |  LAC
 129  Derrick Jones Jr.         =  +0.45      668  |   -0.91  269 |   +1.36   41 |   -6.38  262 |  LAC
 130  Charles Bassey            =  +0.44      421  |   -0.46  223 |   +0.90   79 |   +0.19  160 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Tre Jones                 =  +0.44      528  |   -0.83  261 |   +1.26   49 |   -0.35  166 |  CHI
 132  Nickeil Alexander-Walker  =  +0.43      791  |   +0.42  133 |   +0.01  166 |   +0.80  148 |  ATL
 133  Danny Wolf                =  +0.43      510  |   +0.71  102 |   -0.28  199 |   -1.67  195 |  BKN
 134  Desmond Bane              =  +0.42      819  |   +0.63  113 |   -0.21  192 |   +1.29  138 |  ORL
 135  Cade Cunningham           =  +0.37      524  |   +0.52  124 |   -0.15  185 |   +2.86  112 |  DET
 136  Khaman Maluach            =  +0.35      511  |   +1.52   47 |   -1.17  286 |   -0.52  170 |  PHX
 137  Meleek Thomas             =  +0.29      489  |   +1.97   32 |   -1.68  314 |   -0.66  174 |  CLE
 138  Aday Mara                 =  +0.29      495  |   +0.41  134 |   -0.12  182 |   +3.72  104 |  OKC
 139  Morez Johnson Jr.         =  +0.29      444  |   -0.76  252 |   +1.05   65 |   +1.12  142 |  DAL
 140  Joel Embiid               =  +0.25      637  |   -0.51  228 |   +0.77   85 |   +0.56  152 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Dillon Brooks             =  +0.25      779  |   +1.21   68 |   -0.96  267 |   -4.11  228 |  PHX
 142  Brandon Ingram            =  +0.25      288  |   -0.70  248 |   +0.94   72 |   -6.60  264 |  LAC
 143  James Harden              =  +0.22      842  |   +0.13  160 |   +0.10  154 |   -1.97  202 |  CLE
 144  Christian Anderson        =  +0.22      382  |   -0.42  219 |   +0.64   92 |   -2.46  210 |  CHA
 145  Kobe Sanders              =  +0.22      444  |   +0.24  150 |   -0.02  171 |   -3.19  218 |  LAC
 146  OG Anunoby                =  +0.20      705  |   -0.05  188 |   +0.25  132 |   +2.79  116 |  NYK
 147  Josh Dix                  =  +0.19      176  |   +0.05  174 |   +0.14  149 |   +1.58  134 |  OKC
 148  Ryan Kalkbrenner          =  +0.19      417  |   +1.02   81 |   -0.83  252 |   -2.67  212 |  CHA
 149  Ryan Rollins              =  +0.18      656  |   -0.94  271 |   +1.12   58 |   -7.03  271 |  MIL
 150  Emanuel Sharp             =  +0.15      432  |   -0.56  235 |   +0.71   88 |   -7.10  273 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Mikel Brown Jr.           =  +0.14      570  |   -0.07  190 |   +0.21  139 |   -3.51  225 |  BKN
 152  Jevon Carter              =  +0.13      267  |   -0.18  193 |   +0.31  127 |   +2.37  119 |  ORL
 153  Mohamed Diawara           =  +0.13      178  |   +0.34  136 |   -0.21  193 |   +4.12   97 |  NYK
 154  LeBron James              =  +0.13      684  |   +0.11  162 |   +0.02  165 |   -0.39  167 |  PHI
 155  Braden Smith              =  +0.10      237  |   -1.13  286 |   +1.23   53 |   -1.95  201 |  IND
 156  Jake LaRavia              =  +0.09      646  |   -0.84  264 |   +0.93   73 |   +5.75   73 |  LAL
 157  Brandon Williams          =  +0.08      298  |   +3.57    1 |   -3.49  340 |   -0.78  178 |  GSW
 158  Jamison Battle            =  +0.07      506  |   +0.70  104 |   -0.63  232 |   +0.01  161 |  TOR
 159  Wendell Carter Jr.        =  +0.06      787  |   -0.36  217 |   +0.42  114 |   +0.39  157 |  ORL
 160  Dean Wade                 =  +0.06      401  |   +1.25   66 |   -1.19  288 |   +0.43  156 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Brook Lopez               =  +0.04      606  |   -1.27  299 |   +1.31   46 |   -5.44  247 |  LAC
 162  Craig Porter Jr.          =  +0.04      182  |   +0.07  171 |   -0.03  172 |   -1.35  188 |  CLE
 163  Donovan Mitchell          =  +0.01      878  |   +1.83   36 |   -1.82  319 |   -2.15  205 |  CLE
 164  Kelly Oubre Jr.           =  -0.01      630  |   +1.59   44 |   -1.60  311 |   +1.34  137 |  IND
 165  Buddy Hield               =  -0.01      468  |   +0.25  149 |   -0.27  194 |   -2.25  206 |  CHI
 166  GG Jackson                =  -0.04      180  |   +2.54   12 |   -2.58  333 |   +6.32   68 |  MEM
 167  Dennis Schröder           =  -0.04      352  |   -0.52  229 |   +0.48  108 |   -3.33  222 |  CHA
 168  Peyton Watson             =  -0.05      621  |   -0.52  230 |   +0.47  111 |   -1.52  192 |  CLE
 169  Julian Champagnie         =  -0.06      785  |   +0.73  100 |   -0.79  247 |   +7.87   51 |  SAS
 170  Amen Thompson             =  -0.09      847  |   +0.54  123 |   -0.63  231 |   +7.31   56 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Miles Bridges             =  -0.10      755  |   +0.67  106 |   -0.77  246 |   -3.90  227 |  PHX
 172  Norman Powell             =  -0.15      469  |   -0.36  218 |   +0.21  137 |   -5.77  253 |  CHI
 173  Sandro Mamukelashvili     =  -0.15      550  |   +0.79   95 |   -0.95  265 |   +3.39  107 |  LAL
 174  P.J. Washington           =  -0.17      672  |   -0.21  196 |   +0.04  161 |   -0.22  164 |  DAL
 175  Moussa Diabaté            =  -0.19      667  |   -1.53  309 |   +1.35   42 |   -4.18  229 |  CHA
 176  Jordan McLaughlin         =  -0.19      225  |   -0.69  247 |   +0.50  106 |   +1.51  135 |  SAS
 177  Isaiah Jackson            =  -0.20      407  |   +1.17   74 |   -1.37  298 |   -7.29  276 |  LAC
 178  Michael Porter Jr.        =  -0.21      843  |   +0.95   84 |   -1.16  284 |   -3.19  219 |  NOP
 179  Trae Young                =  -0.21      918  |   +0.06  172 |   -0.27  195 |   -5.64  251 |  WAS
 180  Javon Small               =  -0.23      368  |   +2.05   27 |   -2.28  330 |   +4.12   95 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Jaylon Tyson              =  -0.23      385  |   +0.11  164 |   -0.34  210 |   -2.82  216 |  CLE
 182  Zaccharie Risacher        =  -0.24      599  |   -1.86  323 |   +1.62   25 |   -0.23  165 |  DAL
 183  Kyle Kuzma                =  -0.24      631  |   -0.88  268 |   +0.63   93 |   -8.27  291 |  MIL
 184  T.J. McConnell            =  -0.25      192  |   +0.18  154 |   -0.43  216 |   -2.41  209 |  IND
 185  Kentavious Caldwell-Pope  =  -0.25      655  |   +0.68  105 |   -0.93  262 |   -1.20  185 |  PHI
 186  Myron Gardner             =  -0.25      196  |   -0.20  194 |   -0.05  174 |   +0.28  158 |  MIA
 187  CJ McCollum               =  -0.26      369  |   -0.22  200 |   -0.04  173 |   +1.99  127 |  ATL
 188  Trevon Brazile            =  -0.27      420  |   -0.60  242 |   +0.34  122 |   -2.12  204 |  DEN
 189  Ja'Kobe Walter            =  -0.28      814  |   +0.86   87 |   -1.14  282 |   -1.94  199 |  TOR
 190  Kenrich Williams          =  -0.28      580  |   -1.26  298 |   +0.98   70 |   +1.41  136 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Max Christie              =  -0.29      362  |   -0.32  213 |   +0.03  163 |   -0.76  176 |  DAL
 192  Naz Reid                  =  -0.29      812  |   -1.28  300 |   +0.98   71 |   -4.22  231 |  CHA
 193  Dylan Cardwell            =  -0.31      219  |   -0.78  253 |   +0.47  109 |   -7.54  279 |  SAC
 194  Walter Clayton Jr.        =  -0.31      398  |   -0.01  179 |   -0.30  203 |   +1.06  143 |  DAL
 195  Jarrett Allen             =  -0.31      673  |   +0.57  120 |   -0.89  259 |   -2.49  211 |  CLE
 196  Bones Hyland              =  -0.34      484  |   +0.98   82 |   -1.32  296 |   +4.60   86 |  MIN
 197  Jusuf Nurkić              =  -0.34      190  |   +0.40  135 |   -0.74  244 |   -6.07  257 |  UTA
 198  Rudy Gobert               =  -0.35      777  |   -1.68  315 |   +1.33   44 |   +6.27   69 |  MIN
 199  Ivica Zubac               =  -0.36      541  |   +0.03  176 |   -0.39  213 |   -0.51  169 |  IND
 200  Evan Mobley               =  -0.37      516  |   -0.31  208 |   -0.06  175 |   -3.32  220 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Ryan Conwell              =  -0.39      481  |   -0.26  204 |   -0.12  183 |   +0.67  150 |  MIA
 202  Grant Williams            =  -0.39      248  |   +0.30  140 |   -0.69  237 |   -4.65  237 |  CHA
 203  Tidjane Salaün            =  -0.39      272  |   -0.54  233 |   +0.15  148 |   -5.12  243 |  CHA
 204  Keon Ellis                =  -0.40      465  |   -0.96  273 |   +0.56   99 |   -4.78  241 |  BKN
 205  Jordan Walsh              =  -0.42      380  |   -0.65  244 |   +0.23  134 |   +6.43   66 |  BOS
 206  Jay Huff                  =  -0.42      292  |   -0.81  258 |   +0.39  118 |   -1.49  190 |  IND
 207  Jabari Walker             =  -0.44      335  |   -0.54  231 |   +0.10  152 |   -2.80  215 |  PHI
 208  Karlo Matković            =  -0.45      320  |   -0.87  266 |   +0.43  113 |   -4.73  239 |  NOP
 209  Obi Toppin                =  -0.46      467  |   +0.08  170 |   -0.53  223 |   -0.49  168 |  IND
 210  Quenton Jackson           =  -0.46      441  |   -0.84  262 |   +0.37  119 |   -1.17  184 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Kyshawn George            =  -0.46      908  |   +0.74   98 |   -1.20  290 |   -5.60  249 |  WAS
 212  De'Anthony Melton         =  -0.46      558  |   +1.21   69 |   -1.67  313 |   -2.39  208 |  GSW
 213  Svi Mykhailiuk            =  -0.47      464  |   -0.28  205 |   -0.19  191 |   -5.55  248 |  UTA
 214  Cameron Boozer            =  -0.48      492  |   +1.20   70 |   -1.68  315 |   +4.10   99 |  MEM
 215  Hugo González             =  -0.49      389  |   -1.74  317 |   +1.25   51 |   +4.27   94 |  BOS
 216  Caleb Martin              =  -0.50      410  |   +1.07   78 |   -1.57  309 |   +1.66  133 |  DAL
 217  Jarred Vanderbilt         =  -0.50      200  |   -0.97  277 |   +0.48  107 |   -1.30  187 |  LAL
 218  Jalen Smith               =  -0.51      585  |   +0.49  129 |   -1.00  269 |   -6.72  266 |  CHI
 219  Anthony Davis             =  -0.53      832  |   +0.50  127 |   -1.02  271 |   -5.86  255 |  WAS
 220  Al Horford                =  -0.53      373  |   -3.81  339 |   +3.29    4 |   -3.11  217 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jaylen Wells              =  -0.56      722  |   -2.33  335 |   +1.77   22 |   +2.96  110 |  MEM
 222  Micah Peavy               =  -0.58      303  |   -0.79  254 |   +0.21  138 |   -0.83  179 |  OKC
 223  Robert Williams III       =  -0.58      329  |   +0.86   88 |   -1.44  303 |   -1.98  203 |  POR
 224  Brandon Miller            =  -0.59      730  |   -0.01  181 |   -0.57  226 |   -4.29  232 |  CHA
 225  Daeqwon Plowden           =  -0.61      173  |   -0.14  191 |   -0.47  221 |  -10.77  311 |  SAC
 226  Jamal Shead               =  -0.62      596  |   +0.10  165 |   -0.72  242 |   -1.65  193 |  TOR
 227  Ja Morant                 =  -0.63      325  |   -0.02  182 |   -0.62  229 |   -0.57  171 |  POR
 228  Anfernee Simons           =  -0.66      598  |   -0.22  198 |   -0.44  217 |   -1.92  198 |  PHI
 229  Kevin Huerter             =  -0.68      668  |   -2.31  333 |   +1.63   24 |   +0.86  146 |  DET
 230  Keyonte George            =  -0.72      922  |   -0.03  184 |   -0.69  238 |   -6.96  270 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Ousmane Dieng             =  -0.73      302  |   +1.25   65 |   -1.97  320 |   -8.91  299 |  MIL
 232  AJ Dybantsa               =  -0.75      790  |   -0.47  225 |   -0.27  196 |   -7.38  277 |  WAS
 233  Yves Missi                =  -0.76      325  |   -0.96  274 |   +0.20  141 |   -7.08  272 |  NOP
 234  Brayden Burries           =  -0.82      661  |   +0.29  141 |   -1.11  279 |   -9.59  301 |  MIL
 235  Jalen Brunson             =  -0.83      948  |   -0.44  221 |   -0.39  211 |   +1.04  144 |  NYK
 236  Kris Dunn                 =  -0.83      595  |   -1.14  289 |   +0.32  126 |   -7.16  275 |  LAC
 237  Anthony Black             =  -0.83      658  |   +0.02  177 |   -0.86  254 |   -1.27  186 |  ORL
 238  Tre Johnson               =  -0.90      468  |   -0.51  227 |   -0.39  212 |   -7.62  283 |  WAS
 239  Keaton Wagler             =  -0.91      523  |   -1.10  284 |   +0.19  142 |   -5.66  252 |  LAC
 240  Adem Bona                 =  -0.91      272  |   -0.59  240 |   -0.31  204 |   -6.21  260 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Egor Dëmin                =  -0.93      444  |   +1.27   62 |   -2.20  326 |   -5.33  245 |  BKN
 242  Tyrese Maxey              =  -0.93      914  |   -0.01  180 |   -0.92  261 |   -1.75  196 |  PHI
 243  Pelle Larsson             =  -0.93      614  |   -1.43  308 |   +0.51  104 |   +1.13  141 |  MIA
 244  Marcus Sasser             =  -0.93      181  |   -0.29  207 |   -0.64  234 |   -7.71  284 |  DAL
 245  Bub Carrington            =  -0.94      324  |   +0.19  153 |   -1.13  281 |   -7.79  286 |  WAS
 246  Julius Randle             =  -0.94      881  |   +0.63  112 |   -1.57  308 |   -4.64  236 |  BKN
 247  Trey Murphy III           =  -0.94      599  |   +0.51  125 |   -1.45  305 |   -6.25  261 |  BKN
 248  Khris Middleton           =  -0.95      277  |   -0.25  203 |   -0.70  240 |   -8.65  295 |  WAS
 249  Terrence Shannon Jr       =  -0.99      544  |   +0.10  166 |   -1.09  276 |   +3.13  109 |  MIN
 250  Domantas Sabonis          =  -0.99      748  |   -0.04  187 |   -0.95  266 |  -11.57  316 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jase Richardson           =  -1.02      264  |   -1.25  296 |   +0.24  133 |   -4.82  242 |  ORL
 252  Jaylin Williams           =  -1.02      190  |   -0.32  212 |   -0.70  239 |   -4.74  240 |  OKC
 253  Saddiq Bey                =  -1.02      821  |   +0.59  117 |   -1.61  312 |   -5.23  244 |  NOP
 254  Tyrese Proctor            =  -1.02      484  |   +0.28  142 |   -1.31  294 |   -4.58  235 |  CLE
 255  Josh Okogie               =  -1.02      444  |   -2.56  336 |   +1.54   28 |   -8.31  292 |  UTA
 256  Will Richard              =  -1.04      422  |   -0.06  189 |   -0.98  268 |   -4.68  238 |  GSW
 257  Luguentz Dort             =  -1.05      567  |   +0.28  144 |   -1.33  297 |   -1.49  189 |  ATL
 258  Darryn Peterson           =  -1.09      826  |   -0.81  255 |   -0.28  198 |   -7.92  289 |  UTA
 259  Mikal Bridges             =  -1.10      796  |   -1.26  297 |   +0.16  147 |   +0.50  154 |  NYK
 260  Josh Giddey               =  -1.10      685  |   +0.94   85 |   -2.04  322 |   -7.51  278 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Jared McCain              =  -1.11      740  |   +0.15  157 |   -1.26  291 |   -0.01  162 |  OKC
 262  De'Andre Hunter           =  -1.12      789  |   -1.19  293 |   +0.07  159 |  -10.92  314 |  SAC
 263  Miles McBride             =  -1.16      378  |   -0.68  246 |   -0.48  222 |   -1.06  182 |  NYK
 264  Draymond Green            =  -1.18      546  |   -2.66  338 |   +1.49   33 |   -4.49  233 |  GSW
 265  Immanuel Quickley         =  -1.18      745  |   -0.51  226 |   -0.67  236 |   -2.79  214 |  TOR
 266  Jarace Walker             =  -1.18      353  |   -1.59  312 |   +0.41  116 |   -3.33  221 |  IND
 267  Jalen Johnson             =  -1.18      694  |   -1.29  301 |   +0.11  151 |   -1.77  197 |  ATL
 268  Tim Hardaway Jr.          =  -1.22      180  |   -0.21  195 |   -1.01  270 |   -5.83  254 |  MIA
 269  LJ Cryer                  =  -1.22      178  |   +0.22  152 |   -1.44  304 |  -10.44  306 |  GSW
 270  Mitchell Robinson         =  -1.25      374  |   -1.57  311 |   +0.32  123 |   +2.05  125 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Jose Alvarado             =  -1.27      208  |   -1.33  303 |   +0.06  160 |   -6.84  267 |  NYK
 272  Max Strus                 =  -1.27      459  |   -0.95  272 |   -0.33  207 |   -9.22  300 |  LAC
 273  Jordan Poole              =  -1.29      466  |   +0.14  158 |   -1.43  301 |   -7.62  282 |  BKN
 274  Andre Drummond            =  -1.29      281  |   -1.61  314 |   +0.32  124 |   -4.18  230 |  NYK
 275  Jayson Kent               =  -1.31      196  |   -0.97  276 |   -0.34  209 |   -6.63  265 |  POR
 276  Carter Bryant             =  -1.37      407  |   -0.54  232 |   -0.83  251 |   +0.54  153 |  SAS
 277  Brice Sensabaugh          =  -1.38      588  |   -0.72  251 |   -0.65  235 |   -7.71  285 |  UTA
 278  Jaime Jaquez Jr.          =  -1.38      664  |   -0.34  215 |   -1.05  274 |  -10.39  304 |  MIL
 279  Malik Monk                =  -1.42      339  |   -0.82  260 |   -0.59  227 |  -13.20  328 |  SAC
 280  Aaron Nesmith             =  -1.46      655  |   -1.18  292 |   -0.28  197 |   -2.70  213 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Isaiah Stewart            =  -1.54      415  |   -1.84  322 |   +0.30  130 |   -0.95  180 |  MEM
 282  Caleb Wilson              =  -1.54      307  |   +0.05  175 |   -1.59  310 |  -11.94  317 |  CHI
 283  Leaky Black               =  -1.56      350  |   -1.88  324 |   +0.32  125 |  -12.74  323 |  SAC
 284  Rui Hachimura             =  -1.56      653  |   -0.47  224 |   -1.09  278 |   -9.83  302 |  LAC
 285  Kel'el Ware               =  -1.65      622  |   -0.82  259 |   -0.83  250 |  -10.71  309 |  MIL
 286  RJ Barrett                =  -1.67      562  |   -1.24  295 |   -0.43  215 |   -6.01  256 |  TOR
 287  Deandre Ayton             =  -1.68      271  |   -0.81  257 |   -0.86  256 |  -11.96  318 |  WAS
 288  Zach LaVine               =  -1.69      588  |   -0.31  209 |   -1.38  299 |  -13.23  329 |  SAC
 289  Oso Ighodaro              =  -1.69      551  |   -1.37  304 |   -0.32  206 |   -6.87  268 |  PHX
 290  AJ Green                  =  -1.74      419  |   -0.88  267 |   -0.87  257 |  -12.19  320 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Marvin Bagley III         =  -1.77      298  |   -0.34  216 |   -1.43  300 |  -10.47  308 |  DEN
 292  Ziaire Williams           =  -1.77      503  |   +0.64  110 |   -2.41  331 |   +0.66  151 |  LAL
 293  Chaney Johnson            =  -1.81      248  |   -2.58  337 |   +0.77   84 |  -14.52  331 |  BKN
 294  Myles Turner              =  -1.81      497  |   -1.90  326 |   +0.09  156 |  -12.55  321 |  MIL
 295  Royce O'Neale             =  -1.82      350  |   -1.38  306 |   -0.44  218 |  -10.46  307 |  CHA
 296  Jaxson Hayes              =  -1.84      556  |   -2.31  334 |   +0.47  110 |  -11.26  315 |  UTA
 297  Moritz Wagner             =  -1.86      290  |   -1.00  278 |   -0.85  253 |  -12.80  325 |  BKN
 298  Tyler Herro               =  -1.90      822  |   +0.64  111 |   -2.54  332 |  -10.85  313 |  MIL
 299  Bogdan Bogdanović         =  -1.93      284  |   +0.28  143 |   -2.21  327 |   -3.50  224 |  HOU
 300  Nolan Traore              =  -1.94      312  |   +0.13  159 |   -2.07  324 |  -10.77  310 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Will Riley                =  -1.97      269  |   -1.42  307 |   -0.54  224 |  -15.35  333 |  WAS
 302  Ronald Holland II         =  -1.97      382  |   -1.83  321 |   -0.15  184 |   -3.62  226 |  DET
 303  Nikola Vučević            =  -1.98      274  |   -0.66  245 |   -1.32  295 |   -8.02  290 |  ORL
 304  Jock Landale              =  -1.98      177  |   -0.94  270 |   -1.05  273 |  -13.13  327 |  ATL
 305  Collin Sexton             =  -1.99      435  |   -1.12  285 |   -0.87  258 |   -2.32  207 |  LAL
 306  Keegan Murray             =  -2.01      522  |   -0.84  263 |   -1.17  287 |  -12.89  326 |  SAC
 307  John Collins              =  -2.03      671  |   -1.18  291 |   -0.86  255 |   -1.51  191 |  DET
 308  Payton Pritchard          =  -2.05      679  |   -1.90  325 |   -0.15  186 |   +1.95  128 |  BOS
 309  Noah Clowney              =  -2.08      606  |   -0.31  210 |   -1.77  316 |   -8.73  297 |  BKN
 310  Darius Acuff Jr.          =  -2.09      921  |   -1.14  288 |   -0.95  264 |  -12.01  319 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Isaac Okoro               =  -2.10      652  |   -1.78  318 |   -0.32  205 |   -8.53  294 |  CHI
 312  DeMar DeRozan             =  -2.15      481  |   -1.06  280 |   -1.09  277 |   -7.58  281 |  DEN
 313  Matas Buzelis             =  -2.16      738  |   -0.01  178 |   -2.15  325 |   -8.32  293 |  CHI
 314  Harrison Barnes           =  -2.18      351  |   -1.99  328 |   -0.19  190 |   -0.98  181 |  SAS
 315  Derik Queen               =  -2.24      616  |   -1.06  281 |   -1.19  289 |   -7.90  288 |  NOP
 316  Spencer Jones             =  -2.27      195  |   -1.15  290 |   -1.12  280 |  -19.48  339 |  DEN
 317  Grayson Allen             =  -2.28      585  |   -1.01  279 |   -1.28  293 |   -7.81  287 |  CHA
 318  Jalen Green               =  -2.29      696  |   -1.14  287 |   -1.15  283 |   -8.66  296 |  NOP
 319  Leonard Miller            =  -2.31      196  |   -1.38  305 |   -0.93  263 |  -15.86  334 |  CHI
 320  Bennedict Mathurin        =  -2.36      189  |   -1.61  313 |   -0.75  245 |  -15.92  335 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Sion James                =  -2.40      561  |   -2.28  332 |   -0.12  181 |   -8.82  298 |  CHA
 322  Naji Marshall             =  -2.43      504  |   -2.03  329 |   -0.40  214 |   -5.62  250 |  DAL
 323  Kasparas Jakučionis       =  -2.56      320  |   -1.29  302 |   -1.26  292 |  -16.29  336 |  MIL
 324  Jamal Cain                =  -2.60      248  |   -2.14  331 |   -0.46  219 |  -12.73  322 |  ORL
 325  Devin Booker              =  -2.64      910  |   -0.42  220 |   -2.22  328 |   -6.96  269 |  PHX
 326  Kingston Flemings         =  -2.68      515  |   -0.62  243 |   -2.06  323 |   -6.43  263 |  ATL
 327  Bilal Coulibaly           =  -2.85      623  |   -1.79  320 |   -1.05  275 |  -10.84  312 |  WAS
 328  Mario Hezonja             =  -2.85      411  |   -1.08  282 |   -1.78  317 |   -9.92  303 |  CLE
 329  Darius Garland            =  -2.88      805  |   -0.23  201 |   -2.65  334 |  -10.43  305 |  LAC
 330  Yaxel Lendeborg           =  -2.88      829  |   +0.10  167 |   -2.98  337 |   -6.10  258 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 16
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Nate Ament                =  -2.90      478  |   +0.09  168 |   -2.99  338 |  -15.34  332 |  MIL
 332  Jeremiah Fears            =  -2.94      852  |   -0.28  206 |   -2.65  335 |   -7.56  280 |  NOP
 333  Nique Clifford            =  -3.03      272  |   -1.55  310 |   -1.47  306 |  -12.80  324 |  OKC
 334  Andrew Wiggins            =  -3.13      627  |   +0.11  163 |   -3.24  339 |   -4.49  234 |  MIA
 335  Dejounte Murray           =  -3.14      364  |   -0.87  265 |   -2.26  329 |  -14.18  330 |  PHX
 336  Precious Achiuwa          =  -3.23      501  |   -1.74  316 |   -1.49  307 |  -16.96  337 |  SAC
 337  Luke Kornet               =  -3.47      372  |   -0.81  256 |   -2.66  336 |   -7.15  274 |  SAS
 338  Lauri Markkanen           =  -3.71      360  |   -1.93  327 |   -1.78  318 |  -19.30  338 |  UTA
 339  Sidy Cissoko              =  -4.02      666  |   -4.01  340 |   -0.02  170 |   -6.12  259 |  POR
 340  Tyus Jones                =  -4.09      187  |   -2.09  330 |   -2.00  321 |  -30.72  340 |  DEN
```
