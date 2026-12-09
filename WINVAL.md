# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-07. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 07 Monday, 339 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 147+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.5 points
per 48 minutes; pace = 97.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.96      687  |   +2.90    2 |   +4.06    2 |  +23.47    1 |  SAS
   2  Alex Caruso               =  +4.77      363  |   +1.58   42 |   +3.19    7 |  +16.20    8 |  OKC
   3  De'Aaron Fox              =  +4.18      621  |   +2.18   19 |   +2.00   17 |  +18.54    3 |  SAS
   4  Landry Shamet             =  +4.10      644  |   +1.91   25 |   +2.19   13 |  +10.97   31 |  NYK
   5  Dylan Harper              =  +4.05      592  |   +2.19   18 |   +1.85   21 |  +18.00    4 |  SAS
   6  Zach Edey                 =  +3.94      361  |   -0.23  198 |   +4.17    1 |  +16.77    7 |  MEM
   7  Luka Dončić               =  +3.86      765  |   +2.76    3 |   +1.10   56 |  +11.62   25 |  LAL
   8  Neemias Queta             =  +3.82      515  |   +0.78   98 |   +3.05    9 |  +17.30    5 |  BOS
   9  Stephen Curry             =  +3.79      296  |   +0.41  129 |   +3.38    6 |  +12.79   13 |  GSW
  10  Cam Spencer               =  +3.74      576  |   +2.20   17 |   +1.54   32 |  +12.57   16 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Paul Reed                 =  +3.34      530  |   +1.56   44 |   +1.78   23 |  +11.99   21 |  DET
  12  Deni Avdija               =  +3.31      684  |   +2.61    6 |   +0.70   83 |  +10.03   38 |  POR
  13  Dyson Daniels             =  +3.30      713  |   -0.31  206 |   +3.61    4 |   +7.71   55 |  ATL
  14  Kevin Durant              =  +3.21      763  |   +2.50    8 |   +0.71   81 |  +12.30   20 |  HOU
  15  Derrick White             =  +3.19      658  |   +2.06   22 |   +1.13   54 |  +12.63   14 |  BOS
  16  Sam Hauser                =  +3.11      480  |   +1.80   30 |   +1.31   47 |  +14.64    9 |  BOS
  17  Jaden McDaniels           =  +3.09      774  |   +1.17   63 |   +1.91   19 |  +11.72   23 |  MIN
  18  Cooper Flagg              =  +3.03      720  |   +1.02   80 |   +2.02   15 |   +4.48   89 |  DAL
  19  Karl-Anthony Towns        =  +2.95      685  |   +2.25   14 |   +0.69   84 |   +7.77   54 |  NYK
  20  Donovan Clingan           =  +2.93      628  |   +1.58   43 |   +1.35   45 |   +9.52   41 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Ayo Dosunmu               =  +2.88      779  |   -0.61  231 |   +3.49    5 |  +11.46   27 |  MIN
  22  Jonathan Kuminga          =  +2.87      734  |   +1.14   68 |   +1.73   26 |  +11.96   22 |  MIN
  23  Walker Kessler            =  +2.85      696  |   +2.40   11 |   +0.45  112 |  +10.25   35 |  LAL
  24  Austin Reaves             =  +2.85      613  |   +2.37   12 |   +0.47  109 |  +10.11   37 |  LAL
  25  Jabari Smith Jr.          =  +2.75      747  |   +2.00   23 |   +0.75   77 |  +11.50   26 |  HOU
  26  Damian Lillard            =  +2.62      540  |   +1.38   57 |   +1.24   50 |   +9.31   42 |  POR
  27  Jayson Tatum              =  +2.61      729  |   +0.93   84 |   +1.68   30 |  +10.32   34 |  BOS
  28  Fred VanVleet             =  +2.61      565  |   +2.44    9 |   +0.17  144 |  +13.01   12 |  HOU
  29  Corey Kispert             =  +2.60      205  |   +0.91   87 |   +1.68   29 |  +19.70    2 |  ATL
  30  Paul George               =  +2.52      577  |   +1.81   29 |   +0.72   80 |  +13.05   11 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Daniss Jenkins            =  +2.52      689  |   +1.16   64 |   +1.36   44 |   +7.52   57 |  DET
  32  Allen Graves              =  +2.50      429  |   +1.84   28 |   +0.66   89 |   +7.37   58 |  TOR
  33  Alperen Sengun            =  +2.42      701  |   +2.17   20 |   +0.25  133 |  +11.30   29 |  HOU
  34  Ryan Dunn                 =  +2.38      330  |   +0.68  107 |   +1.69   28 |   +9.14   43 |  PHX
  35  VJ Edgecombe              =  +2.34      784  |   +1.53   47 |   +0.81   72 |   +5.45   78 |  PHI
  36  Giannis Antetokounmpo     =  +2.24      649  |   +1.54   46 |   +0.69   85 |   +4.71   85 |  MIA
  37  Jamal Murray              =  +2.19      727  |   +1.77   33 |   +0.42  114 |   +6.43   69 |  DEN
  38  Cedric Coward             =  +2.13      665  |   +2.41   10 |   -0.29  196 |   +8.22   51 |  MEM
  39  Jahmai Mashack            =  +2.10      147  |   +0.33  135 |   +1.77   25 |  +17.26    6 |  MEM
  40  Luke Kennard              =  +2.05      361  |   +1.60   40 |   +0.45  113 |   +8.01   52 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Taylor Hendricks          =  +1.97      335  |   +1.69   35 |   +0.29  128 |  +11.33   28 |  MEM
  42  LaMelo Ball               =  +1.97      542  |   -0.04  177 |   +2.01   16 |  +12.33   19 |  MIN
  43  Joan Beringer             =  +1.94      431  |   +2.29   13 |   -0.36  206 |  +10.22   36 |  MIN
  44  Ausar Thompson            =  +1.93      629  |   +0.91   88 |   +1.02   58 |   +6.62   66 |  DET
  45  Joel Embiid               =  +1.90      546  |   +0.13  158 |   +1.77   24 |   +7.04   62 |  PHI
  46  Ajay Mitchell             =  +1.87      614  |   +0.43  126 |   +1.45   38 |   +4.23   93 |  OKC
  47  Franz Wagner              =  +1.85      762  |   +1.26   59 |   +0.59   95 |   +2.85  112 |  ORL
  48  Cameron Johnson           =  +1.77      522  |   +1.90   26 |   -0.13  179 |   +5.83   74 |  DEN
  49  Christian Braun           =  +1.76      668  |   +1.43   53 |   +0.32  125 |   +6.44   68 |  DEN
  50  Kyrie Irving              =  +1.71      560  |   +1.51   48 |   +0.20  141 |   +2.85  111 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Patrick Williams          =  +1.69      294  |   +0.48  120 |   +1.21   52 |   +5.19   79 |  CHI
  52  Devin Vassell             =  +1.67      681  |   +0.17  153 |   +1.50   33 |  +12.43   17 |  SAS
  53  Trey Lyles                =  +1.66      486  |   +1.45   52 |   +0.21  139 |   +9.77   39 |  MIN
  54  Zion Williamson           =  +1.65      695  |   +2.62    5 |   -0.97  259 |   -0.60  168 |  NOP
  55  Goga Bitadze              =  +1.65      302  |   +1.14   67 |   +0.50  101 |   +6.93   63 |  ORL
  56  Stephon Castle            =  +1.63      709  |   +1.50   49 |   +0.13  147 |  +12.42   18 |  SAS
  57  Andrew Nembhard           =  +1.62      616  |   +1.79   31 |   -0.17  186 |   +2.76  114 |  IND
  58  Herbert Jones             =  +1.58      550  |   -1.54  309 |   +3.12    8 |   +0.18  152 |  NOP
  59  Jrue Holiday              =  +1.56      618  |   +2.12   21 |   -0.57  221 |   +6.22   72 |  POR
  60  Quentin Grimes            =  +1.54      591  |   -0.16  191 |   +1.70   27 |   +8.60   49 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Aaron Wiggins             =  +1.54      562  |   +0.13  160 |   +1.41   42 |   +5.83   73 |  ATL
  62  Day'Ron Sharpe            =  +1.52      547  |   +1.46   51 |   +0.07  156 |   +0.30  147 |  BKN
  63  Trendon Watford           =  +1.52      207  |   -0.72  244 |   +2.23   12 |   +4.05   95 |  NOP
  64  Jordan Goodwin            =  +1.51      370  |   +1.64   37 |   -0.13  178 |   +6.46   67 |  PHX
  65  Bobby Portis Jr.          =  +1.47      414  |   +0.29  138 |   +1.18   53 |   +4.23   92 |  MIA
  66  Daniel Gafford            =  +1.45      510  |   +2.25   15 |   -0.80  239 |   +3.09  106 |  DAL
  67  Georges Niang             =  +1.44      402  |   +0.00  175 |   +1.43   41 |   +4.58   86 |  GSW
  68  Shai Gilgeous-Alexander   =  +1.43      756  |   +2.51    7 |   -1.08  269 |   +3.23  103 |  OKC
  69  Klay Thompson             =  +1.42      518  |   +2.24   16 |   -0.82  243 |   +4.52   87 |  MIA
  70  Duncan Robinson           =  +1.36      445  |   +1.35   58 |   +0.02  158 |   +7.14   61 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Zuby Ejiofor              =  +1.36      222  |   -0.08  183 |   +1.44   39 |  +12.61   15 |  ATL
  72  Marcus Smart              =  +1.33      374  |   -0.16  192 |   +1.49   34 |  +11.05   30 |  HOU
  73  Tyrese Haliburton         =  +1.32      169  |   +1.05   74 |   +0.26  131 |  +10.85   32 |  IND
  74  Jaylen Clark              =  +1.31      163  |   +0.42  127 |   +0.89   66 |  +14.56   10 |  MIN
  75  Collin Gillespie          =  +1.27      556  |   +0.46  122 |   +0.81   71 |   +2.91  109 |  PHX
  76  Reed Sheppard             =  +1.24      396  |   +1.41   55 |   -0.17  188 |  +10.44   33 |  HOU
  77  Toumani Camara            =  +1.22      712  |   +0.45  123 |   +0.76   76 |   +6.40   70 |  POR
  78  Josh Green                =  +1.20      397  |   +0.51  116 |   +0.69   86 |   -0.73  171 |  UTA
  79  Baylor Scheierman         =  +1.20      425  |   -0.82  259 |   +2.02   14 |   +8.29   50 |  BOS
  80  Jerami Grant              =  +1.18      332  |   +1.62   38 |   -0.44  211 |   +9.54   40 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Davion Mitchell           =  +1.18      788  |   +1.86   27 |   -0.68  234 |   +2.11  123 |  MIA
  82  Alijah Martin             =  +1.17      259  |   +0.28  139 |   +0.89   65 |   +5.01   80 |  TOR
  83  Olivier-Maxence Prosper   =  +1.17      208  |   +0.91   85 |   +0.26  132 |  +11.66   24 |  MEM
  84  Tristan da Silva          =  +1.15      564  |   +1.60   41 |   -0.45  212 |   +1.87  127 |  ORL
  85  Keldon Johnson            =  +1.08      566  |   +0.15  157 |   +0.93   64 |   +8.94   46 |  SAS
  86  Javonte Green             =  +1.06      405  |   -0.27  204 |   +1.33   46 |   +7.17   60 |  DET
  87  Onyeka Okongwu            =  +1.04      678  |   +0.85   94 |   +0.19  143 |   +3.40  101 |  ATL
  88  Noa Essengue              =  +1.04      282  |   +0.39  132 |   +0.65   94 |   +2.01  125 |  CHI
  89  Bennett Stirtz            =  +1.03      443  |   +0.18  152 |   +0.85   68 |   +3.96   96 |  OKC
  90  Aaron Gordon              =  +1.00      577  |   +0.86   93 |   +0.14  145 |   +5.61   77 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Gradey Dick               =  +1.00      255  |   +0.27  143 |   +0.73   79 |   +3.09  107 |  LAC
  92  Jordan Hawkins            =  +0.99      200  |   +1.08   71 |   -0.09  171 |   +4.27   91 |  CHI
  93  Tari Eason                =  +0.98      542  |   -0.23  201 |   +1.21   51 |   +9.00   44 |  HOU
  94  Brandon Ingram            =  +0.96      186  |   -0.16  194 |   +1.12   55 |   -0.41  165 |  LAC
  95  Jakob Poeltl              =  +0.93      517  |   +1.04   76 |   -0.12  174 |   +2.23  119 |  TOR
  96  Kris Murray               =  +0.89      346  |   -1.85  324 |   +2.74   10 |   +7.61   56 |  MEM
  97  Isaiah Hartenstein        =  +0.86      608  |   +0.74  101 |   +0.13  148 |   +2.17  121 |  OKC
  98  Ace Bailey                =  +0.81      739  |   +0.50  117 |   +0.32  126 |   -3.86  220 |  UTA
  99  Danny Wolf                =  +0.78      398  |   +0.85   95 |   -0.06  167 |   -0.75  172 |  BKN
 100  LeBron James              =  +0.78      590  |   +0.42  128 |   +0.36  121 |   +3.62   98 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Gary Payton II            =  +0.77      268  |   -0.67  235 |   +1.44   40 |   +3.35  102 |  GSW
 102  Tyler Kolek               =  +0.73      233  |   +0.74  102 |   -0.00  161 |   +7.96   53 |  NYK
 103  Scottie Barnes            =  +0.72      563  |   +0.07  165 |   +0.65   91 |   +1.40  134 |  TOR
 104  Santi Aldama              =  +0.67      182  |   +1.01   81 |   -0.34  204 |   +3.12  105 |  DAL
 105  Nickeil Alexander-Walker  =  +0.63      690  |   +0.15  156 |   +0.48  104 |   +2.28  118 |  ATL
 106  Jaylon Tyson              =  +0.62      340  |   +0.55  113 |   +0.06  157 |   +1.37  135 |  CLE
 107  Ryan Rollins              =  +0.61      564  |   -0.38  214 |   +1.00   62 |   -4.80  235 |  MIL
 108  Brandin Podziemski        =  +0.61      660  |   +0.07  166 |   +0.54   97 |   -1.01  181 |  GSW
 109  Desmond Bane              =  +0.60      690  |   +0.67  108 |   -0.07  168 |   +1.18  136 |  ORL
 110  Scoot Henderson           =  +0.59      578  |   -0.88  263 |   +1.47   37 |   +4.49   88 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Jalen Slawson             =  +0.59      280  |   -0.06  180 |   +0.65   93 |   +1.73  130 |  IND
 112  Anthony Davis             =  +0.58      696  |   +1.15   65 |   -0.57  223 |   -2.90  208 |  WAS
 113  Mohamed Diawara           =  +0.56      147  |   +0.87   91 |   -0.32  201 |   +8.68   48 |  NYK
 114  Josh Dix                  =  +0.54      173  |   +0.22  148 |   +0.33  124 |   +3.52   99 |  OKC
 115  Sandro Mamukelashvili     =  +0.54      494  |   +0.87   92 |   -0.33  202 |   +5.69   75 |  LAL
 116  Julian Champagnie         =  +0.53      660  |   +1.61   39 |   -1.08  268 |   +8.97   45 |  SAS
 117  Rudy Gobert               =  +0.53      652  |   -1.78  322 |   +2.31   11 |   +8.87   47 |  MIN
 118  Jaylen Wells              =  +0.48      629  |   -1.50  307 |   +1.98   18 |   +4.83   83 |  MEM
 119  Ty Jerome                 =  +0.48      554  |   -0.04  178 |   +0.52  100 |   +4.32   90 |  MEM
 120  Larry Nance Jr.           =  +0.48      276  |   -1.01  272 |   +1.48   35 |   +2.30  117 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Isaiah Joe                =  +0.48      290  |   +0.78   97 |   -0.30  199 |   +4.72   84 |  DET
 122  Kobe Sanders              =  +0.47      392  |   +0.61  112 |   -0.14  182 |   -1.63  188 |  LAC
 123  Braden Smith              =  +0.44      228  |   -0.85  260 |   +1.29   48 |   -0.96  179 |  IND
 124  Nikola Jokić              =  +0.43      775  |   +0.09  162 |   +0.34  122 |   +2.92  108 |  DEN
 125  Matisse Thybulle          =  +0.42      550  |   +0.62  111 |   -0.20  191 |   +6.72   64 |  LAL
 126  Al Horford                =  +0.37      310  |   -3.66  336 |   +4.03    3 |   +0.00  154 |  GSW
 127  Luka Garza                =  +0.37      286  |   +0.50  118 |   -0.13  181 |   +5.67   76 |  BOS
 128  James Harden              =  +0.36      710  |   +0.28  140 |   +0.08  153 |   -0.67  170 |  CLE
 129  Emanuel Sharp             =  +0.33      383  |   -0.15  189 |   +0.48  106 |   -6.78  258 |  SAC
 130  Ryan Conwell              =  +0.33      387  |   +0.04  170 |   +0.29  127 |   +2.19  120 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Pascal Siakam             =  +0.29      697  |   -0.11  185 |   +0.40  115 |   +0.04  153 |  IND
 132  Isaiah Collier            =  +0.29      267  |   -0.72  245 |   +1.01   61 |   -2.09  197 |  UTA
 133  Nic Claxton               =  +0.29      246  |   -0.49  223 |   +0.77   75 |   +1.02  138 |  CHI
 134  Bam Adebayo               =  +0.28      737  |   +1.48   50 |   -1.20  283 |   +0.92  140 |  MIA
 135  Mo Bamba                  =  +0.26      330  |   +0.16  155 |   +0.10  150 |   -2.88  206 |  UTA
 136  Robert Williams III       =  +0.26      282  |   +1.41   54 |   -1.15  279 |   +2.63  116 |  POR
 137  Brook Lopez               =  +0.21      534  |   -1.04  274 |   +1.25   49 |   -4.10  223 |  LAC
 138  Thomas Bryant             =  +0.19      248  |   +0.28  142 |   -0.09  172 |   +0.49  143 |  CLE
 139  Josh Hart                 =  +0.18      567  |   -1.21  290 |   +1.39   43 |   +1.52  132 |  NYK
 140  Grant Williams            =  +0.18      168  |   +0.55  114 |   -0.37  207 |   -3.23  212 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Brandon Williams          =  +0.17      235  |   +3.07    1 |   -2.90  334 |   +0.34  145 |  GSW
 142  Craig Porter Jr.          =  +0.16      165  |   -0.08  182 |   +0.24  135 |   +0.32  146 |  CLE
 143  Coby White                =  +0.15      338  |   +1.39   56 |   -1.24  285 |   -4.88  238 |  CHA
 144  Cade Cunningham           =  +0.15      524  |   +0.49  119 |   -0.34  203 |   +2.87  110 |  DET
 145  Max Christie              =  +0.14      332  |   +0.01  174 |   +0.13  146 |   -0.83  176 |  DAL
 146  Tyrese Proctor            =  +0.12      443  |   +1.20   62 |   -1.07  266 |   -0.45  166 |  CLE
 147  Kelly Oubre Jr.           =  +0.12      537  |   +0.91   86 |   -0.79  238 |   +0.28  148 |  IND
 148  Wendell Carter Jr.        =  +0.11      678  |   -0.56  228 |   +0.67   88 |   -0.03  156 |  ORL
 149  Gui Santos                =  +0.10      365  |   +1.93   24 |   -1.83  315 |   -1.11  182 |  GSW
 150  Jordan Walsh              =  +0.10      311  |   -0.68  240 |   +0.78   74 |   +7.23   59 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Meleek Thomas             =  +0.09      433  |   +1.76   34 |   -1.67  310 |   -0.15  159 |  CLE
 152  Peyton Watson             =  +0.07      529  |   -0.75  251 |   +0.83   69 |   -0.41  164 |  CLE
 153  Jamison Battle            =  +0.07      437  |   +0.71  106 |   -0.64  228 |   -0.04  157 |  TOR
 154  Ja Morant                 =  +0.06      220  |   +0.71  105 |   -0.65  230 |   +4.95   82 |  POR
 155  Donovan Mitchell          =  +0.06      742  |   +1.78   32 |   -1.73  312 |   -0.97  180 |  CLE
 156  Myron Gardner             =  +0.05      166  |   +0.08  164 |   -0.03  163 |   +0.24  150 |  MIA
 157  Immanuel Quickley         =  +0.05      617  |   +0.22  147 |   -0.17  187 |   -0.00  155 |  TOR
 158  Anthony Black             =  +0.03      541  |   +0.43  125 |   -0.40  209 |   +0.25  149 |  ORL
 159  Sam Merrill               =  +0.02      403  |   +0.08  163 |   -0.06  166 |   -0.78  174 |  CLE
 160  Evan Mobley               =  +0.01      385  |   -0.23  199 |   +0.24  137 |   -1.82  192 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Keon Ellis                =  +0.00      412  |   -0.50  225 |   +0.50  102 |   -3.33  214 |  BKN
 162  Collin Murray-Boyles      =  -0.00      445  |   +0.78   96 |   -0.79  236 |   -0.77  173 |  TOR
 163  Kyle Filipowski           =  -0.02      184  |   -0.39  215 |   +0.37  119 |   -2.24  198 |  UTA
 164  Caleb Martin              =  -0.02      330  |   +0.90   89 |   -0.91  255 |   +0.96  139 |  DAL
 165  Derrick Jones Jr.         =  -0.03      591  |   -0.91  266 |   +0.88   67 |   -6.48  253 |  LAC
 166  GG Jackson                =  -0.03      180  |   +2.66    4 |   -2.69  331 |   +6.32   71 |  MEM
 167  Bryce McGowens            =  -0.04      171  |   +1.07   72 |   -1.11  272 |   -3.70  217 |  NOP
 168  Nikola Jović              =  -0.04      174  |   +0.21  149 |   -0.25  194 |   -0.50  167 |  MIA
 169  Norman Powell             =  -0.05      384  |   -0.24  203 |   +0.20  142 |   -7.02  265 |  CHI
 170  Tyrese Maxey              =  -0.05      816  |   +0.10  161 |   -0.15  184 |   +1.65  131 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Anfernee Simons           =  -0.07      526  |   +0.01  173 |   -0.08  170 |   +0.66  142 |  PHI
 172  Morez Johnson Jr.         =  -0.08      374  |   -1.06  279 |   +0.99   63 |   -1.94  195 |  DAL
 173  Khaman Maluach            =  -0.09      419  |   +1.05   75 |   -1.14  276 |   -1.79  191 |  PHX
 174  Aday Mara                 =  -0.10      406  |   +0.20  150 |   -0.29  198 |   +1.10  137 |  OKC
 175  Dillon Brooks             =  -0.10      648  |   +0.30  137 |   -0.40  208 |   -4.85  237 |  PHX
 176  Ryan Kalkbrenner          =  -0.10      352  |   +1.03   77 |   -1.14  275 |   -5.01  239 |  CHA
 177  Ousmane Dieng             =  -0.12      231  |   +1.24   60 |   -1.36  294 |   -4.18  224 |  MIL
 178  OG Anunoby                =  -0.13      614  |   -0.14  187 |   +0.00  159 |   +1.81  128 |  NYK
 179  Alex Sarr                 =  -0.14      576  |   -0.67  237 |   +0.54   98 |   -4.28  226 |  WAS
 180  Kevin Huerter             =  -0.15      571  |   -2.05  329 |   +1.90   20 |   +2.63  115 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Ziaire Williams           =  -0.17      453  |   +1.64   36 |   -1.81  313 |   +5.00   81 |  LAL
 182  Will Richard              =  -0.17      383  |   +0.38  133 |   -0.55  218 |   -2.59  202 |  GSW
 183  Michael Porter Jr.        =  -0.19      703  |   +0.63  110 |   -0.82  242 |   -3.70  216 |  BKN
 184  AJ Dybantsa               =  -0.21      654  |   +0.05  167 |   -0.25  195 |   -5.65  245 |  WAS
 185  Jay Huff                  =  -0.21      264  |   -0.68  239 |   +0.47  108 |   -1.83  193 |  IND
 186  Obi Toppin                =  -0.21      405  |   +0.40  130 |   -0.62  226 |   -0.86  178 |  IND
 187  Miles Bridges             =  -0.22      643  |   +0.03  171 |   -0.25  193 |   -4.33  228 |  PHX
 188  Amen Thompson             =  -0.22      719  |   +0.72  103 |   -0.94  257 |   +6.69   65 |  HOU
 189  Christian Anderson        =  -0.22      319  |   -0.71  243 |   +0.49  103 |   -5.12  241 |  CHA
 190  Zach Collins              =  -0.22      160  |   -0.15  188 |   -0.07  169 |   -6.96  264 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Quenton Jackson           =  -0.23      441  |   -0.71  242 |   +0.48  107 |   -1.17  186 |  IND
 192  Dylan Cardwell            =  -0.23      210  |   -1.01  273 |   +0.78   73 |   -7.17  269 |  SAC
 193  Keyonte George            =  -0.25      788  |   -0.36  210 |   +0.10  151 |   -5.30  242 |  UTA
 194  Kentavious Caldwell-Pope  =  -0.26      575  |   +1.11   69 |   -1.37  296 |   +0.22  151 |  PHI
 195  Max Strus                 =  -0.26      394  |   -0.23  200 |   -0.03  164 |   -5.81  247 |  LAC
 196  Jaylen Brown              =  -0.27      532  |   -0.93  268 |   +0.66   90 |   +2.04  124 |  PHI
 197  Charles Bassey            =  -0.33      342  |   -0.81  254 |   +0.48  105 |   -3.18  211 |  GSW
 198  Kris Dunn                 =  -0.35      550  |   -0.74  247 |   +0.39  117 |   -5.73  246 |  LAC
 199  Isaiah Jackson            =  -0.35      354  |   +1.06   73 |   -1.41  300 |   -7.32  270 |  LAC
 200  Ronald Holland II         =  -0.35      307  |   -1.07  281 |   +0.71   82 |   +2.83  113 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Kyshawn George            =  -0.38      779  |   +0.88   90 |   -1.26  286 |   -4.73  233 |  WAS
 202  De'Anthony Melton         =  -0.39      509  |   +1.02   78 |   -1.40  299 |   -2.48  201 |  GSW
 203  Jalen Smith               =  -0.39      484  |   +0.75   99 |   -1.14  277 |   -7.93  276 |  CHI
 204  Andre Drummond            =  -0.39      259  |   -0.85  261 |   +0.46  110 |   -0.21  160 |  NYK
 205  Josh Okogie               =  -0.40      407  |   -1.95  326 |   +1.56   31 |   -5.98  249 |  UTA
 206  Kel'el Ware               =  -0.40      507  |   +0.47  121 |   -0.87  250 |   -6.86  260 |  MIL
 207  Karlo Matković            =  -0.45      320  |   -0.81  255 |   +0.36  120 |   -4.73  234 |  NOP
 208  Jake LaRavia              =  -0.47      565  |   -1.06  278 |   +0.59   96 |   +3.91   97 |  LAL
 209  CJ McCollum               =  -0.48      369  |   -0.30  205 |   -0.18  190 |   +2.00  126 |  ATL
 210  Dean Wade                 =  -0.49      401  |   +1.02   79 |   -1.51  304 |   +0.43  144 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Tre Jones                 =  -0.50      448  |   -1.53  308 |   +1.04   57 |   -4.69  232 |  CHI
 212  Hugo González             =  -0.52      321  |   -1.35  299 |   +0.83   70 |   +3.21  104 |  BOS
 213  Micah Peavy               =  -0.53      302  |   -0.77  252 |   +0.24  136 |   -1.31  187 |  OKC
 214  Jarred Vanderbilt         =  -0.55      196  |   -0.93  269 |   +0.39  116 |   -0.38  163 |  LAL
 215  Zaccharie Risacher        =  -0.58      530  |   -2.06  330 |   +1.48   36 |   -2.86  205 |  DAL
 216  Trevon Brazile            =  -0.60      357  |   -0.72  246 |   +0.12  149 |   -3.78  219 |  DEN
 217  Ja'Kobe Walter            =  -0.62      683  |   +0.72  104 |   -1.33  291 |   -2.06  196 |  TOR
 218  Jarrett Allen             =  -0.62      565  |   +0.52  115 |   -1.14  278 |   -1.78  190 |  CLE
 219  Kyle Kuzma                =  -0.63      605  |   -1.32  298 |   +0.69   87 |   -8.52  281 |  MIL
 220  Naz Reid                  =  -0.66      679  |   -0.93  267 |   +0.27  129 |   -6.56  255 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Marcus Sasser             =  -0.66      180  |   -0.23  197 |   -0.43  210 |   -6.94  263 |  DAL
 222  Egor Dëmin                =  -0.67      362  |   +0.98   83 |   -1.64  308 |   -4.59  231 |  BKN
 223  Kenrich Williams          =  -0.67      503  |   -1.42  304 |   +0.75   78 |   -0.84  177 |  OKC
 224  Jabari Walker             =  -0.67      310  |   -0.58  230 |   -0.09  173 |   -2.46  200 |  PHI
 225  Jalen Suggs               =  -0.68      373  |   -1.20  289 |   +0.53   99 |   -2.28  199 |  ORL
 226  Keaton Wagler             =  -0.68      464  |   -0.89  265 |   +0.20  140 |   -4.42  229 |  LAC
 227  Jalen Brunson             =  -0.71      799  |   +0.23  146 |   -0.94  256 |   +0.80  141 |  NYK
 228  Cameron Boozer            =  -0.73      492  |   +1.23   61 |   -1.96  319 |   +4.10   94 |  MEM
 229  Javon Small               =  -0.74      307  |   +1.55   45 |   -2.29  326 |   +1.79  129 |  MEM
 230  Ivica Zubac               =  -0.74      449  |   +0.28  141 |   -1.02  265 |   -3.02  209 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Luguentz Dort             =  -0.75      538  |   +0.38  134 |   -1.13  274 |   -0.12  158 |  ATL
 232  Moussa Diabaté            =  -0.78      550  |   -1.79  323 |   +1.01   59 |   -7.09  266 |  CHA
 233  Bub Carrington            =  -0.78      293  |   +0.24  145 |   -1.01  264 |   -6.72  257 |  WAS
 234  Jose Alvarado             =  -0.81      190  |   -1.27  292 |   +0.45  111 |   -5.03  240 |  NYK
 235  Tidjane Salaün            =  -0.84      243  |   -0.49  224 |   -0.35  205 |   -8.89  284 |  CHA
 236  P.J. Washington           =  -0.88      617  |   -0.24  202 |   -0.64  229 |   -3.31  213 |  DAL
 237  Draymond Green            =  -0.89      489  |   -2.74  334 |   +1.85   22 |   -4.25  225 |  GSW
 238  Jordan McLaughlin         =  -0.92      167  |   -0.80  253 |   -0.12  176 |   -4.44  230 |  SAS
 239  RJ Barrett                =  -0.93      477  |   -0.82  257 |   -0.12  175 |   -4.09  222 |  TOR
 240  Trae Young                =  -0.94      784  |   -0.42  217 |   -0.52  215 |   -6.08  250 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Jamal Shead               =  -0.95      517  |   -0.15  190 |   -0.80  241 |   -2.84  203 |  TOR
 242  Jarace Walker             =  -0.96      343  |   -1.61  313 |   +0.65   92 |   -3.16  210 |  IND
 243  Mikel Brown Jr.           =  -0.97      444  |   -0.96  270 |   -0.00  162 |   -6.90  261 |  BKN
 244  Jevon Carter              =  -0.98      224  |   -0.98  271 |   -0.00  160 |   -3.94  221 |  ORL
 245  Terrence Shannon Jr       =  -0.98      520  |   +0.44  124 |   -1.42  302 |   +3.46  100 |  MIN
 246  Svi Mykhailiuk            =  -0.99      400  |   -0.68  238 |   -0.31  200 |   -6.25  252 |  UTA
 247  Daeqwon Plowden           =  -1.01      164  |   -0.45  220 |   -0.57  222 |  -13.73  321 |  SAC
 248  Tim Hardaway Jr.          =  -1.02      180  |   -0.16  193 |   -0.86  249 |   -5.83  248 |  MIA
 249  Jalen Johnson             =  -1.03      648  |   -1.29  296 |   +0.26  130 |   -0.62  169 |  ATL
 250  Bones Hyland              =  -1.03      400  |   +0.32  136 |   -1.35  293 |   +2.15  122 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Miles McBride             =  -1.04      348  |   -0.53  227 |   -0.51  214 |   -1.16  184 |  NYK
 252  Malik Monk                =  -1.10      300  |   -0.58  229 |   -0.52  216 |  -12.64  316 |  SAC
 253  Darryn Peterson           =  -1.10      748  |   -0.61  232 |   -0.49  213 |   -7.17  268 |  UTA
 254  Jaylin Williams           =  -1.11      154  |   -0.10  184 |   -1.01  263 |   -8.75  282 |  OKC
 255  Trey Murphy III           =  -1.11      493  |   -0.03  176 |   -1.08  267 |   -7.14  267 |  NOP
 256  Brayden Burries           =  -1.12      558  |   -0.44  218 |   -0.68  235 |   -9.36  291 |  MIL
 257  Brice Sensabaugh          =  -1.12      487  |   -0.48  222 |   -0.63  227 |   -6.79  259 |  UTA
 258  Brandon Miller            =  -1.13      597  |   -0.18  195 |   -0.95  258 |   -7.46  272 |  CHA
 259  Dennis Schröder           =  -1.15      286  |   -1.23  291 |   +0.07  154 |   -9.51  293 |  CHA
 260  AJ Green                  =  -1.16      351  |   -0.63  233 |   -0.53  217 |   -9.41  292 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Buddy Hield               =  -1.17      399  |   -0.32  207 |   -0.85  248 |   -7.78  275 |  CHI
 262  Tyler Herro               =  -1.20      697  |   +1.09   70 |   -2.29  327 |   -9.14  289 |  MIL
 263  Carter Bryant             =  -1.21      305  |   -0.06  179 |   -1.16  281 |   -0.23  161 |  SAS
 264  Julius Randle             =  -1.22      737  |   +0.74  100 |   -1.97  320 |   -5.61  244 |  BKN
 265  Bogdan Bogdanović         =  -1.22      254  |   +0.63  109 |   -1.86  316 |   -0.26  162 |  HOU
 266  Yves Missi                =  -1.23      254  |   -1.61  314 |   +0.38  118 |  -10.07  298 |  NOP
 267  LJ Cryer                  =  -1.25      160  |   +0.04  169 |   -1.29  289 |  -11.57  307 |  GSW
 268  Caleb Wilson              =  -1.25      307  |   +0.04  168 |   -1.29  290 |  -11.95  310 |  CHI
 269  Walter Clayton Jr.        =  -1.27      364  |   -0.11  186 |   -1.15  280 |   -3.75  218 |  DAL
 270  Adem Bona                 =  -1.34      237  |   -1.17  286 |   -0.17  189 |   -8.22  277 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Domantas Sabonis          =  -1.34      679  |   -0.22  196 |   -1.12  273 |  -12.89  319 |  SAC
 272  Pelle Larsson             =  -1.35      533  |   -1.44  306 |   +0.09  152 |   -1.70  189 |  MIA
 273  Zach LaVine               =  -1.37      527  |   -0.36  211 |   -1.00  262 |  -13.73  322 |  SAC
 274  Saddiq Bey                =  -1.43      726  |   +1.15   66 |   -2.58  329 |   -6.54  254 |  NOP
 275  Oso Ighodaro              =  -1.45      472  |   -1.41  303 |   -0.04  165 |   -6.69  256 |  PHX
 276  Josh Giddey               =  -1.46      571  |   +0.99   82 |   -2.45  328 |   -9.86  296 |  CHI
 277  Chaney Johnson            =  -1.48      238  |   -2.48  333 |   +1.01   60 |  -12.69  317 |  BKN
 278  Mikal Bridges             =  -1.48      652  |   -1.72  319 |   +0.24  134 |   -0.82  175 |  NYK
 279  Tre Johnson               =  -1.49      408  |   -0.66  234 |   -0.83  244 |   -8.94  286 |  WAS
 280  De'Andre Hunter           =  -1.55      685  |   -0.88  264 |   -0.67  233 |  -12.36  313 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Rui Hachimura             =  -1.56      571  |   -0.36  209 |   -1.20  284 |   -9.30  290 |  LAC
 282  Royce O'Neale             =  -1.58      350  |   -1.29  295 |   -0.29  197 |  -10.47  300 |  CHA
 283  Jordan Poole              =  -1.60      402  |   -0.07  181 |   -1.53  305 |   -9.07  288 |  NOP
 284  Isaiah Stewart            =  -1.60      336  |   -1.67  316 |   +0.07  155 |   -1.90  194 |  MEM
 285  Aaron Nesmith             =  -1.61      565  |   -1.05  275 |   -0.56  220 |   -4.82  236 |  IND
 286  Noah Clowney              =  -1.62      490  |   +0.39  131 |   -2.01  321 |   -8.49  280 |  BKN
 287  Deandre Ayton             =  -1.64      271  |   -0.81  256 |   -0.83  246 |  -11.96  311 |  WAS
 288  Sion James                =  -1.68      531  |   -1.89  325 |   +0.22  138 |   -8.46  279 |  CHA
 289  John Collins              =  -1.69      566  |   -1.13  283 |   -0.56  219 |   -1.17  185 |  DET
 290  Jase Richardson           =  -1.73      250  |   -1.59  311 |   -0.15  183 |   -8.23  278 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Jaime Jaquez Jr.          =  -1.77      601  |   -0.69  241 |   -1.09  270 |  -10.73  303 |  MIL
 292  Leaky Black               =  -1.78      313  |   -1.65  315 |   -0.13  180 |  -14.20  326 |  SAC
 293  Harrison Barnes           =  -1.82      294  |   -1.69  318 |   -0.13  177 |   -1.14  183 |  SAS
 294  Khris Middleton           =  -1.90      222  |   -0.50  226 |   -1.39  298 |  -14.04  324 |  WAS
 295  Myles Turner              =  -1.91      497  |   -1.75  321 |   -0.16  185 |  -12.56  315 |  MIL
 296  Nate Ament                =  -1.93      398  |   +0.13  159 |   -2.06  322 |  -12.32  312 |  MIL
 297  Nolan Traore              =  -1.94      312  |   +0.19  151 |   -2.13  323 |  -10.77  304 |  BKN
 298  Moritz Wagner             =  -1.95      290  |   -1.05  277 |   -0.89  253 |  -12.81  318 |  BKN
 299  Payton Pritchard          =  -2.01      646  |   -1.40  302 |   -0.60  224 |   +1.52  133 |  BOS
 300  Grayson Allen             =  -2.02      467  |   -1.15  285 |   -0.87  251 |   -9.63  294 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Nikola Vučević            =  -2.04      228  |   -1.05  276 |   -0.99  261 |  -10.03  297 |  ORL
 302  Will Riley                =  -2.07      188  |   -1.18  287 |   -0.89  252 |  -18.36  334 |  WAS
 303  Mitchell Robinson         =  -2.07      305  |   -1.28  294 |   -0.79  237 |   -2.85  204 |  BOS
 304  Isaac Okoro               =  -2.07      537  |   -1.27  293 |   -0.80  240 |  -10.80  305 |  CHI
 305  Jared McCain              =  -2.08      647  |   -0.44  219 |   -1.63  307 |   -3.34  215 |  OKC
 306  Derik Queen               =  -2.08      522  |   -0.67  236 |   -1.41  301 |   -8.89  283 |  NOP
 307  Jaxson Hayes              =  -2.08      474  |   -2.41  332 |   +0.33  123 |  -11.66  308 |  UTA
 308  Collin Sexton             =  -2.08      386  |   -1.18  288 |   -0.90  254 |   -2.90  207 |  LAL
 309  Marvin Bagley III         =  -2.10      257  |   -0.74  248 |   -1.36  295 |  -13.96  323 |  DEN
 310  Quinten Post              =  -2.12      161  |   +0.17  154 |   -2.29  325 |  -10.63  302 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Devin Booker              =  -2.18      766  |   -0.47  221 |   -1.71  311 |   -6.92  262 |  PHX
 312  Dejounte Murray           =  -2.19      283  |   -0.38  213 |   -1.81  314 |  -12.55  314 |  NOP
 313  Kingston Flemings         =  -2.21      417  |   -0.87  262 |   -1.34  292 |   -5.49  243 |  ATL
 314  Leonard Miller            =  -2.24      189  |   -1.39  301 |   -0.85  247 |  -17.98  333 |  CHI
 315  Keegan Murray             =  -2.24      472  |   -1.14  284 |   -1.10  271 |  -14.07  325 |  SAC
 316  Spencer Jones             =  -2.25      195  |   -1.06  280 |   -1.19  282 |  -19.49  335 |  DEN
 317  Bennedict Mathurin        =  -2.35      189  |   -1.68  317 |   -0.67  232 |  -15.93  328 |  NOP
 318  Darius Acuff Jr.          =  -2.37      808  |   -1.08  282 |   -1.29  287 |  -13.27  320 |  SAC
 319  Bilal Coulibaly           =  -2.40      542  |   -1.75  320 |   -0.65  231 |   -9.76  295 |  WAS
 320  Precious Achiuwa          =  -2.53      439  |   -1.55  310 |   -0.98  260 |  -16.43  331 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Jalen Green               =  -2.57      575  |   -0.37  212 |   -2.20  324 |  -10.20  299 |  NOP
 322  Lauri Markkanen           =  -2.59      247  |   -1.30  297 |   -1.29  288 |  -17.96  332 |  UTA
 323  Naji Marshall             =  -2.65      437  |   -2.04  328 |   -0.61  225 |   -8.93  285 |  DAL
 324  Jeremiah Fears            =  -2.66      746  |   -0.74  249 |   -1.92  318 |   -7.66  274 |  NOP
 325  Mario Hezonja             =  -2.69      393  |   -0.82  258 |   -1.87  317 |   -8.97  287 |  CLE
 326  Matas Buzelis             =  -2.81      625  |   +0.25  144 |   -3.06  335 |  -11.37  306 |  CHI
 327  Kasparas Jakučionis       =  -2.84      320  |   -1.42  305 |   -1.42  303 |  -16.30  330 |  MIL
 328  Nique Clifford            =  -2.99      238  |   -1.61  312 |   -1.38  297 |  -15.54  327 |  OKC
 329  DeMar DeRozan             =  -3.03      415  |   -1.36  300 |   -1.67  309 |  -11.74  309 |  DEN
 330  Yaxel Lendeborg           =  -3.03      698  |   -0.41  216 |   -2.62  330 |   -7.38  271 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 07
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Andrew Wiggins            =  -3.11      552  |   +0.02  172 |   -3.12  336 |   -6.09  251 |  MIA
 332  Jamal Cain                =  -3.16      235  |   -2.33  331 |   -0.83  245 |  -16.30  329 |  ORL
 333  Darius Garland            =  -3.18      710  |   -0.35  208 |   -2.82  333 |  -10.59  301 |  LAC
 334  Luke Kornet               =  -3.48      361  |   -0.75  250 |   -2.73  332 |   -7.63  273 |  SAS
 335  Sidy Cissoko              =  -3.51      586  |   -3.27  335 |   -0.24  192 |   -4.30  227 |  POR
 336  Tyus Jones                =  -3.55      180  |   -2.00  327 |   -1.55  306 |  -28.66  336 |  DEN
```
