# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-08. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 08 Tuesday, 341 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 147+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.4 points
per 48 minutes; pace = 97.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.16      722  |   +2.93    2 |   +4.23    1 |  +23.47    1 |  SAS
   2  Alex Caruso               =  +4.78      363  |   +1.59   42 |   +3.19    7 |  +16.20    5 |  OKC
   3  De'Aaron Fox              =  +4.69      653  |   +2.33   12 |   +2.35   11 |  +19.32    2 |  SAS
   4  Dylan Harper              =  +4.16      600  |   +2.25   16 |   +1.91   17 |  +18.73    3 |  SAS
   5  Landry Shamet             =  +4.09      644  |   +1.91   26 |   +2.18   14 |  +10.97   27 |  NYK
   6  Luka Dončić               =  +3.86      765  |   +2.77    3 |   +1.09   57 |  +11.62   22 |  LAL
   7  Zach Edey                 =  +3.80      380  |   -0.27  205 |   +4.06    2 |  +14.99    8 |  MEM
   8  Stephen Curry             =  +3.79      296  |   +0.41  130 |   +3.38    6 |  +12.79   15 |  GSW
   9  Derrick White             =  +3.48      690  |   +2.23   18 |   +1.25   48 |  +13.02   13 |  BOS
  10  Dyson Daniels             =  +3.47      749  |   -0.11  183 |   +3.58    4 |   +7.26   57 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Cam Spencer               =  +3.34      613  |   +1.96   23 |   +1.38   42 |  +10.38   33 |  MEM
  12  Paul Reed                 =  +3.32      530  |   +1.56   44 |   +1.76   23 |  +11.99   19 |  DET
  13  Deni Avdija               =  +3.31      684  |   +2.62    5 |   +0.69   85 |  +10.03   38 |  POR
  14  Neemias Queta             =  +3.26      542  |   +0.71  105 |   +2.54    9 |  +15.45    7 |  BOS
  15  Kevin Durant              =  +3.22      763  |   +2.51    8 |   +0.71   80 |  +12.30   18 |  HOU
  16  Jaden McDaniels           =  +3.09      774  |   +1.18   63 |   +1.90   18 |  +11.72   21 |  MIN
  17  Cooper Flagg              =  +3.06      720  |   +1.03   78 |   +2.02   15 |   +4.48   88 |  DAL
  18  Karl-Anthony Towns        =  +2.95      685  |   +2.26   15 |   +0.69   82 |   +7.77   53 |  NYK
  19  Paul George               =  +2.93      611  |   +1.92   25 |   +1.01   60 |  +13.66   10 |  BOS
  20  Donovan Clingan           =  +2.93      628  |   +1.59   43 |   +1.34   45 |   +9.52   41 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Ayo Dosunmu               =  +2.88      779  |   -0.60  232 |   +3.48    5 |  +11.46   24 |  MIN
  22  Jonathan Kuminga          =  +2.86      734  |   +1.15   68 |   +1.71   26 |  +11.96   20 |  MIN
  23  Walker Kessler            =  +2.85      696  |   +2.41   10 |   +0.44  113 |  +10.25   34 |  LAL
  24  Austin Reaves             =  +2.85      613  |   +2.38   11 |   +0.46  107 |  +10.11   36 |  LAL
  25  Sam Hauser                =  +2.84      493  |   +1.71   34 |   +1.13   54 |  +13.63   11 |  BOS
  26  Jabari Smith Jr.          =  +2.76      747  |   +2.01   22 |   +0.75   77 |  +11.50   23 |  HOU
  27  Damian Lillard            =  +2.63      540  |   +1.39   58 |   +1.24   50 |   +9.31   43 |  POR
  28  Fred VanVleet             =  +2.62      565  |   +2.45    9 |   +0.18  145 |  +13.01   14 |  HOU
  29  Jayson Tatum              =  +2.56      766  |   +1.01   82 |   +1.55   31 |  +10.11   37 |  BOS
  30  Daniss Jenkins            =  +2.52      689  |   +1.18   64 |   +1.35   44 |   +7.52   54 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Allen Graves              =  +2.52      429  |   +1.85   29 |   +0.66   90 |   +7.37   55 |  TOR
  32  Alperen Sengun            =  +2.44      701  |   +2.18   20 |   +0.25  134 |  +11.30   25 |  HOU
  33  Ryan Dunn                 =  +2.39      330  |   +0.69  107 |   +1.69   29 |   +9.14   44 |  PHX
  34  VJ Edgecombe              =  +2.34      784  |   +1.54   46 |   +0.79   72 |   +5.45   76 |  PHI
  35  Corey Kispert             =  +2.32      229  |   +0.80   94 |   +1.52   33 |  +16.24    4 |  ATL
  36  Giannis Antetokounmpo     =  +2.23      649  |   +1.55   45 |   +0.69   86 |   +4.71   84 |  MIA
  37  Taylor Hendricks          =  +2.20      363  |   +1.60   41 |   +0.60   95 |  +10.52   30 |  MEM
  38  Jamal Murray              =  +2.20      727  |   +1.78   32 |   +0.42  115 |   +6.43   68 |  DEN
  39  Jahmai Mashack            =  +2.09      158  |   +0.37  135 |   +1.72   25 |  +15.74    6 |  MEM
  40  Luke Kennard              =  +2.06      361  |   +1.61   39 |   +0.45  111 |   +8.01   51 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  LaMelo Ball               =  +1.99      542  |   -0.03  175 |   +2.01   16 |  +12.33   17 |  MIN
  42  Joan Beringer             =  +1.95      431  |   +2.31   13 |   -0.36  207 |  +10.22   35 |  MIN
  43  Ausar Thompson            =  +1.93      629  |   +0.92   85 |   +1.01   59 |   +6.62   65 |  DET
  44  Stephon Castle            =  +1.92      741  |   +1.62   38 |   +0.30  130 |  +13.08   12 |  SAS
  45  Joel Embiid               =  +1.89      546  |   +0.14  156 |   +1.75   24 |   +7.04   60 |  PHI
  46  Ajay Mitchell             =  +1.87      614  |   +0.43  127 |   +1.44   38 |   +4.23   92 |  OKC
  47  Franz Wagner              =  +1.85      762  |   +1.26   60 |   +0.58   96 |   +2.85  111 |  ORL
  48  Cedric Coward             =  +1.84      699  |   +2.19   19 |   -0.35  206 |   +6.63   64 |  MEM
  49  Cameron Johnson           =  +1.77      522  |   +1.91   27 |   -0.13  181 |   +5.83   72 |  DEN
  50  Christian Braun           =  +1.76      668  |   +1.44   53 |   +0.32  126 |   +6.44   67 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Devin Vassell             =  +1.74      716  |   +0.21  149 |   +1.53   32 |  +12.69   16 |  SAS
  52  Kyrie Irving              =  +1.72      560  |   +1.52   47 |   +0.20  141 |   +2.85  110 |  DAL
  53  Patrick Williams          =  +1.70      294  |   +0.49  121 |   +1.21   51 |   +5.19   77 |  CHI
  54  Trey Lyles                =  +1.66      486  |   +1.45   52 |   +0.21  140 |   +9.77   39 |  MIN
  55  Goga Bitadze              =  +1.65      302  |   +1.15   67 |   +0.50  103 |   +6.92   61 |  ORL
  56  Zion Williamson           =  +1.65      695  |   +2.62    6 |   -0.98  260 |   -0.60  168 |  NOP
  57  Andrew Nembhard           =  +1.60      616  |   +1.79   30 |   -0.18  189 |   +2.76  114 |  IND
  58  Herbert Jones             =  +1.58      550  |   -1.53  307 |   +3.11    8 |   +0.18  153 |  NOP
  59  Jrue Holiday              =  +1.57      618  |   +2.13   21 |   -0.56  222 |   +6.22   71 |  POR
  60  Quentin Grimes            =  +1.55      591  |   -0.16  190 |   +1.70   27 |   +8.60   49 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Trendon Watford           =  +1.51      207  |   -0.72  247 |   +2.23   13 |   +4.05   95 |  NOP
  62  Day'Ron Sharpe            =  +1.51      547  |   +1.46   51 |   +0.05  157 |   +0.30  148 |  BKN
  63  Jordan Goodwin            =  +1.51      370  |   +1.63   37 |   -0.13  180 |   +6.46   66 |  PHX
  64  Aaron Wiggins             =  +1.51      596  |   -0.19  194 |   +1.70   28 |   +5.19   78 |  ATL
  65  Daniel Gafford            =  +1.47      510  |   +2.27   14 |   -0.79  239 |   +3.09  105 |  DAL
  66  Bobby Portis Jr.          =  +1.46      414  |   +0.30  138 |   +1.17   53 |   +4.23   91 |  MIA
  67  Georges Niang             =  +1.44      402  |   +0.01  174 |   +1.43   40 |   +4.58   85 |  GSW
  68  Shai Gilgeous-Alexander   =  +1.43      756  |   +2.52    7 |   -1.09  270 |   +3.23  102 |  OKC
  69  Klay Thompson             =  +1.41      518  |   +2.24   17 |   -0.83  244 |   +4.52   86 |  MIA
  70  Duncan Robinson           =  +1.36      445  |   +1.35   59 |   +0.01  158 |   +7.14   59 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Marcus Smart              =  +1.35      374  |   -0.15  188 |   +1.50   34 |  +11.04   26 |  HOU
  72  Jaylen Clark              =  +1.32      163  |   +0.43  128 |   +0.89   66 |  +14.56    9 |  MIN
  73  Tyrese Haliburton         =  +1.32      169  |   +1.06   74 |   +0.26  132 |  +10.85   29 |  IND
  74  Collin Gillespie          =  +1.28      556  |   +0.47  123 |   +0.81   71 |   +2.91  108 |  PHX
  75  Jerami Grant              =  +1.27      332  |   +1.71   35 |   -0.44  213 |   +9.54   40 |  MEM
  76  Reed Sheppard             =  +1.22      396  |   +1.40   56 |   -0.18  188 |  +10.44   32 |  HOU
  77  Josh Green                =  +1.22      397  |   +0.53  115 |   +0.69   83 |   -0.73  170 |  UTA
  78  Toumani Camara            =  +1.21      712  |   +0.46  124 |   +0.75   76 |   +6.40   69 |  POR
  79  Davion Mitchell           =  +1.18      788  |   +1.86   28 |   -0.68  234 |   +2.11  122 |  MIA
  80  Alijah Martin             =  +1.18      259  |   +0.29  139 |   +0.88   67 |   +5.01   79 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Tristan da Silva          =  +1.15      564  |   +1.61   40 |   -0.46  214 |   +1.87  127 |  ORL
  82  Baylor Scheierman         =  +1.15      444  |   -0.71  245 |   +1.86   21 |   +8.02   50 |  BOS
  83  Zuby Ejiofor              =  +1.13      233  |   -0.23  200 |   +1.36   43 |  +10.87   28 |  ATL
  84  Olivier-Maxence Prosper   =  +1.13      220  |   +0.76   98 |   +0.37  120 |  +10.48   31 |  MEM
  85  Javonte Green             =  +1.06      405  |   -0.26  204 |   +1.33   46 |   +7.17   58 |  DET
  86  Onyeka Okongwu            =  +1.05      715  |   +0.83   93 |   +0.23  139 |   +2.83  112 |  ATL
  87  Noa Essengue              =  +1.03      282  |   +0.39  134 |   +0.64   94 |   +2.01  124 |  CHI
  88  Bennett Stirtz            =  +1.01      443  |   +0.17  154 |   +0.84   69 |   +3.96   96 |  OKC
  89  Jordan Hawkins            =  +1.01      200  |   +1.09   71 |   -0.09  171 |   +4.27   90 |  CHI
  90  Gradey Dick               =  +1.00      255  |   +0.28  142 |   +0.73   79 |   +3.09  106 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Aaron Gordon              =  +1.00      577  |   +0.86   91 |   +0.14  147 |   +5.61   75 |  DEN
  92  Tari Eason                =  +0.98      542  |   -0.22  199 |   +1.20   52 |   +9.00   45 |  HOU
  93  Jakob Poeltl              =  +0.93      517  |   +1.05   75 |   -0.12  176 |   +2.23  118 |  TOR
  94  Brandon Ingram            =  +0.93      186  |   -0.17  192 |   +1.10   56 |   -0.41  165 |  LAC
  95  Keldon Johnson            =  +0.87      582  |   +0.12  157 |   +0.76   75 |   +8.61   48 |  SAS
  96  Isaiah Hartenstein        =  +0.86      608  |   +0.74  100 |   +0.12  149 |   +2.17  120 |  OKC
  97  Ace Bailey                =  +0.84      739  |   +0.52  116 |   +0.32  128 |   -3.86  220 |  UTA
  98  LeBron James              =  +0.77      590  |   +0.42  129 |   +0.35  123 |   +3.62   98 |  PHI
  99  Gary Payton II            =  +0.76      268  |   -0.67  237 |   +1.43   39 |   +3.35  101 |  GSW
 100  Danny Wolf                =  +0.76      398  |   +0.84   92 |   -0.09  170 |   -0.75  171 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Tyler Kolek               =  +0.73      233  |   +0.74  101 |   -0.01  161 |   +7.96   52 |  NYK
 102  Scottie Barnes            =  +0.72      563  |   +0.07  165 |   +0.65   91 |   +1.40  133 |  TOR
 103  Julian Champagnie         =  +0.71      692  |   +1.46   50 |   -0.75  237 |   +9.49   42 |  SAS
 104  Ty Jerome                 =  +0.69      554  |   +0.12  159 |   +0.58   98 |   +4.32   89 |  MEM
 105  Santi Aldama              =  +0.69      182  |   +1.03   79 |   -0.34  205 |   +3.12  104 |  DAL
 106  Ryan Rollins              =  +0.63      564  |   -0.37  213 |   +1.00   62 |   -4.80  234 |  MIL
 107  Jaylon Tyson              =  +0.62      340  |   +0.56  113 |   +0.07  155 |   +1.37  134 |  CLE
 108  Brandin Podziemski        =  +0.62      660  |   +0.07  164 |   +0.54   99 |   -1.01  181 |  GSW
 109  Desmond Bane              =  +0.61      690  |   +0.68  108 |   -0.07  168 |   +1.18  136 |  ORL
 110  Scoot Henderson           =  +0.59      578  |   -0.87  261 |   +1.46   37 |   +4.49   87 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Jalen Slawson             =  +0.58      280  |   -0.06  177 |   +0.64   93 |   +1.73  129 |  IND
 112  Anthony Davis             =  +0.58      696  |   +1.15   66 |   -0.57  224 |   -2.90  208 |  WAS
 113  Mohamed Diawara           =  +0.56      147  |   +0.87   89 |   -0.32  201 |   +8.68   47 |  NYK
 114  Josh Dix                  =  +0.54      173  |   +0.22  148 |   +0.32  127 |   +3.52   99 |  OKC
 115  Sandro Mamukelashvili     =  +0.53      494  |   +0.87   90 |   -0.34  204 |   +5.69   73 |  LAL
 116  Rudy Gobert               =  +0.51      652  |   -1.79  321 |   +2.30   12 |   +8.87   46 |  MIN
 117  Larry Nance Jr.           =  +0.47      276  |   -1.01  271 |   +1.48   36 |   +2.30  117 |  IND
 118  Kobe Sanders              =  +0.47      392  |   +0.61  112 |   -0.14  182 |   -1.63  189 |  LAC
 119  Isaiah Joe                =  +0.47      290  |   +0.78   95 |   -0.32  202 |   +4.72   83 |  DET
 120  Nikola Jokić              =  +0.43      775  |   +0.10  161 |   +0.33  125 |   +2.92  107 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Braden Smith              =  +0.42      228  |   -0.85  260 |   +1.28   47 |   -0.96  179 |  IND
 122  Matisse Thybulle          =  +0.42      550  |   +0.63  111 |   -0.20  192 |   +6.72   62 |  LAL
 123  Kris Murray               =  +0.38      369  |   -2.04  330 |   +2.42   10 |   +4.79   82 |  MEM
 124  Al Horford                =  +0.38      310  |   -3.65  336 |   +4.02    3 |   +0.00  155 |  GSW
 125  James Harden              =  +0.35      710  |   +0.28  141 |   +0.07  156 |   -0.67  169 |  CLE
 126  Emanuel Sharp             =  +0.33      383  |   -0.14  187 |   +0.47  106 |   -6.78  258 |  SAC
 127  Ryan Conwell              =  +0.33      387  |   +0.04  169 |   +0.29  131 |   +2.19  119 |  MIA
 128  Nickeil Alexander-Walker  =  +0.33      726  |   -0.09  182 |   +0.42  114 |   +1.30  135 |  ATL
 129  Luka Garza                =  +0.30      286  |   +0.50  119 |   -0.20  191 |   +5.67   74 |  BOS
 130  Isaiah Collier            =  +0.29      267  |   -0.71  244 |   +1.00   61 |   -2.09  198 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Nic Claxton               =  +0.29      246  |   -0.48  224 |   +0.77   74 |   +1.02  138 |  CHI
 132  Pascal Siakam             =  +0.28      697  |   -0.11  184 |   +0.39  116 |   +0.04  154 |  IND
 133  Mo Bamba                  =  +0.28      330  |   +0.18  153 |   +0.10  151 |   -2.88  206 |  UTA
 134  Bam Adebayo               =  +0.28      737  |   +1.48   49 |   -1.20  282 |   +0.92  140 |  MIA
 135  Robert Williams III       =  +0.25      282  |   +1.41   54 |   -1.16  280 |   +2.63  116 |  POR
 136  Brook Lopez               =  +0.22      534  |   -1.03  273 |   +1.25   49 |   -4.10  223 |  LAC
 137  Thomas Bryant             =  +0.19      248  |   +0.28  140 |   -0.09  173 |   +0.49  144 |  CLE
 138  Josh Hart                 =  +0.19      567  |   -1.20  291 |   +1.39   41 |   +1.52  132 |  NYK
 139  Grant Williams            =  +0.18      168  |   +0.55  114 |   -0.37  209 |   -3.23  212 |  CHA
 140  Brandon Williams          =  +0.18      235  |   +3.08    1 |   -2.90  334 |   +0.34  146 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Craig Porter Jr.          =  +0.17      165  |   -0.07  179 |   +0.24  137 |   +0.32  147 |  CLE
 142  Cade Cunningham           =  +0.16      524  |   +0.49  120 |   -0.33  203 |   +2.87  109 |  DET
 143  Coby White                =  +0.16      338  |   +1.40   57 |   -1.24  284 |   -4.88  237 |  CHA
 144  Max Christie              =  +0.15      332  |   +0.02  171 |   +0.13  148 |   -0.83  175 |  DAL
 145  Kelly Oubre Jr.           =  +0.12      537  |   +0.92   86 |   -0.79  240 |   +0.28  149 |  IND
 146  Tyrese Proctor            =  +0.12      443  |   +1.20   62 |   -1.08  267 |   -0.45  166 |  CLE
 147  Wendell Carter Jr.        =  +0.11      678  |   -0.56  228 |   +0.67   89 |   -0.03  157 |  ORL
 148  Meleek Thomas             =  +0.09      433  |   +1.76   33 |   -1.67  310 |   -0.15  160 |  CLE
 149  Gui Santos                =  +0.09      365  |   +1.94   24 |   -1.85  315 |   -1.11  183 |  GSW
 150  Peyton Watson             =  +0.08      529  |   -0.75  252 |   +0.83   70 |   -0.41  164 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Jamison Battle            =  +0.08      437  |   +0.72  103 |   -0.64  230 |   -0.04  158 |  TOR
 152  Myron Gardner             =  +0.05      166  |   +0.08  163 |   -0.03  163 |   +0.24  151 |  MIA
 153  Immanuel Quickley         =  +0.05      617  |   +0.22  147 |   -0.17  185 |   -0.00  156 |  TOR
 154  Anthony Black             =  +0.04      541  |   +0.44  125 |   -0.40  211 |   +0.24  150 |  ORL
 155  Donovan Mitchell          =  +0.04      742  |   +1.78   31 |   -1.74  312 |   -0.97  180 |  CLE
 156  Ja Morant                 =  +0.04      220  |   +0.71  106 |   -0.67  231 |   +4.95   81 |  POR
 157  Jordan Walsh              =  +0.03      324  |   -0.65  234 |   +0.67   87 |   +7.36   56 |  BOS
 158  Sam Merrill               =  +0.02      403  |   +0.09  162 |   -0.07  167 |   -0.78  173 |  CLE
 159  Evan Mobley               =  +0.01      385  |   -0.23  202 |   +0.24  135 |   -1.82  193 |  CLE
 160  Keon Ellis                =  +0.01      412  |   -0.49  225 |   +0.50  102 |   -3.33  214 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  GG Jackson                =  +0.01      180  |   +2.69    4 |   -2.69  331 |   +6.32   70 |  MEM
 162  Collin Murray-Boyles      =  -0.01      445  |   +0.78   96 |   -0.79  238 |   -0.77  172 |  TOR
 163  Jaylen Wells              =  -0.01      655  |   -1.86  323 |   +1.85   22 |   +3.12  103 |  MEM
 164  Caleb Martin              =  -0.02      330  |   +0.90   87 |   -0.92  256 |   +0.96  139 |  DAL
 165  Derrick Jones Jr.         =  -0.03      591  |   -0.91  264 |   +0.88   68 |   -6.48  252 |  LAC
 166  Kyle Filipowski           =  -0.03      184  |   -0.39  215 |   +0.36  121 |   -2.24  199 |  UTA
 167  Nikola Jović              =  -0.04      174  |   +0.21  150 |   -0.25  196 |   -0.50  167 |  MIA
 168  Bryce McGowens            =  -0.04      171  |   +1.07   72 |   -1.11  272 |   -3.70  217 |  NOP
 169  Norman Powell             =  -0.05      384  |   -0.24  203 |   +0.19  144 |   -7.02  265 |  CHI
 170  Morez Johnson Jr.         =  -0.06      374  |   -1.05  274 |   +0.99   65 |   -1.94  195 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Tyrese Maxey              =  -0.06      816  |   +0.11  160 |   -0.17  186 |   +1.65  130 |  PHI
 172  Anfernee Simons           =  -0.07      526  |   +0.01  173 |   -0.09  172 |   +0.66  143 |  PHI
 173  Khaman Maluach            =  -0.09      419  |   +1.05   76 |   -1.14  277 |   -1.79  192 |  PHX
 174  Dillon Brooks             =  -0.09      648  |   +0.31  137 |   -0.40  210 |   -4.85  236 |  PHX
 175  Ryan Kalkbrenner          =  -0.10      352  |   +1.04   77 |   -1.14  275 |   -5.01  239 |  CHA
 176  Aday Mara                 =  -0.10      406  |   +0.20  151 |   -0.30  199 |   +1.10  137 |  OKC
 177  Ousmane Dieng             =  -0.11      231  |   +1.25   61 |   -1.36  292 |   -4.18  224 |  MIL
 178  OG Anunoby                =  -0.13      614  |   -0.13  185 |   -0.00  160 |   +1.81  128 |  NYK
 179  Kevin Huerter             =  -0.14      571  |   -2.03  327 |   +1.89   19 |   +2.63  115 |  DET
 180  Alex Sarr                 =  -0.14      576  |   -0.67  239 |   +0.53  100 |   -4.28  226 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Will Richard              =  -0.17      383  |   +0.39  133 |   -0.56  220 |   -2.59  203 |  GSW
 182  Ziaire Williams           =  -0.18      453  |   +1.64   36 |   -1.82  314 |   +5.00   80 |  LAL
 183  Michael Porter Jr.        =  -0.18      703  |   +0.63  110 |   -0.81  243 |   -3.70  216 |  BKN
 184  Miles Bridges             =  -0.21      643  |   +0.04  170 |   -0.24  194 |   -4.33  228 |  PHX
 185  Amen Thompson             =  -0.21      719  |   +0.74  102 |   -0.94  258 |   +6.69   63 |  HOU
 186  Jay Huff                  =  -0.22      264  |   -0.68  240 |   +0.46  109 |   -1.83  194 |  IND
 187  Obi Toppin                =  -0.22      405  |   +0.40  131 |   -0.63  227 |   -0.86  177 |  IND
 188  AJ Dybantsa               =  -0.22      654  |   +0.04  167 |   -0.27  197 |   -5.65  244 |  WAS
 189  Dylan Cardwell            =  -0.22      210  |   -1.01  272 |   +0.78   73 |   -7.17  269 |  SAC
 190  Christian Anderson        =  -0.23      319  |   -0.70  242 |   +0.48  104 |   -5.12  241 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Zach Collins              =  -0.23      160  |   -0.15  189 |   -0.08  169 |   -6.96  264 |  CHI
 192  Quenton Jackson           =  -0.24      441  |   -0.70  243 |   +0.46  108 |   -1.17  186 |  IND
 193  Keyonte George            =  -0.24      788  |   -0.34  209 |   +0.10  152 |   -5.30  242 |  UTA
 194  Jaylen Brown              =  -0.25      532  |   -0.92  265 |   +0.67   88 |   +2.04  123 |  PHI
 195  Max Strus                 =  -0.26      394  |   -0.22  198 |   -0.04  165 |   -5.81  246 |  LAC
 196  Hugo González             =  -0.27      333  |   -1.38  300 |   +1.11   55 |   +4.15   93 |  BOS
 197  Kentavious Caldwell-Pope  =  -0.27      575  |   +1.11   69 |   -1.38  295 |   +0.22  152 |  PHI
 198  Charles Bassey            =  -0.34      342  |   -0.81  256 |   +0.47  105 |   -3.18  211 |  GSW
 199  Isaiah Jackson            =  -0.35      354  |   +1.06   73 |   -1.41  298 |   -7.32  270 |  LAC
 200  Kris Dunn                 =  -0.35      550  |   -0.73  250 |   +0.38  119 |   -5.73  245 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Jalen Smith               =  -0.36      484  |   +0.78   97 |   -1.14  276 |   -7.93  276 |  CHI
 202  Ronald Holland II         =  -0.37      307  |   -1.07  282 |   +0.70   81 |   +2.83  113 |  DET
 203  De'Anthony Melton         =  -0.39      509  |   +1.03   80 |   -1.41  299 |   -2.48  202 |  GSW
 204  Josh Okogie               =  -0.39      407  |   -1.94  325 |   +1.55   30 |   -5.98  248 |  UTA
 205  Kel'el Ware               =  -0.39      507  |   +0.49  122 |   -0.87  252 |   -6.86  260 |  MIL
 206  Andre Drummond            =  -0.39      259  |   -0.85  259 |   +0.46  110 |   -0.21  161 |  NYK
 207  Kyshawn George            =  -0.40      779  |   +0.88   88 |   -1.28  285 |   -4.73  232 |  WAS
 208  Karlo Matković            =  -0.45      320  |   -0.81  254 |   +0.36  122 |   -4.73  233 |  NOP
 209  CJ McCollum               =  -0.45      369  |   -0.27  206 |   -0.18  190 |   +2.00  125 |  ATL
 210  Jake LaRavia              =  -0.47      565  |   -1.06  277 |   +0.58   97 |   +3.91   97 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Dean Wade                 =  -0.48      401  |   +1.02   81 |   -1.50  303 |   +0.43  145 |  PHI
 212  Tre Jones                 =  -0.49      448  |   -1.52  306 |   +1.03   58 |   -4.69  231 |  CHI
 213  Cameron Boozer            =  -0.52      492  |   +1.41   55 |   -1.93  319 |   +4.10   94 |  MEM
 214  Micah Peavy               =  -0.54      302  |   -0.78  253 |   +0.24  138 |   -1.31  187 |  OKC
 215  Jarred Vanderbilt         =  -0.55      196  |   -0.93  267 |   +0.38  118 |   -0.38  163 |  LAL
 216  Zaccharie Risacher        =  -0.56      530  |   -2.04  329 |   +1.48   35 |   -2.86  205 |  DAL
 217  Trevon Brazile            =  -0.60      357  |   -0.72  246 |   +0.11  150 |   -3.78  219 |  DEN
 218  Kyle Kuzma                =  -0.61      605  |   -1.30  298 |   +0.69   84 |   -8.52  281 |  MIL
 219  Luguentz Dort             =  -0.62      538  |   +0.51  118 |   -1.13  273 |   -0.12  159 |  ATL
 220  Ja'Kobe Walter            =  -0.62      683  |   +0.72  104 |   -1.34  290 |   -2.06  196 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jarrett Allen             =  -0.64      565  |   +0.52  117 |   -1.16  279 |   -1.78  191 |  CLE
 222  Marcus Sasser             =  -0.66      180  |   -0.22  197 |   -0.44  212 |   -6.94  263 |  DAL
 223  Naz Reid                  =  -0.66      679  |   -0.92  266 |   +0.26  133 |   -6.56  254 |  CHA
 224  Egor Dëmin                =  -0.67      362  |   +0.98   84 |   -1.65  308 |   -4.59  230 |  BKN
 225  Jabari Walker             =  -0.67      310  |   -0.58  230 |   -0.09  174 |   -2.46  201 |  PHI
 226  Jalen Suggs               =  -0.67      373  |   -1.20  290 |   +0.52  101 |   -2.28  200 |  ORL
 227  Kenrich Williams          =  -0.68      503  |   -1.42  304 |   +0.74   78 |   -0.84  176 |  OKC
 228  Keaton Wagler             =  -0.69      464  |   -0.88  263 |   +0.19  143 |   -4.42  229 |  LAC
 229  Javon Small               =  -0.70      318  |   +1.49   48 |   -2.19  324 |   +1.54  131 |  MEM
 230  Jalen Brunson             =  -0.71      799  |   +0.23  146 |   -0.94  257 |   +0.80  141 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Ivica Zubac               =  -0.75      449  |   +0.28  143 |   -1.03  266 |   -3.02  209 |  IND
 232  Bub Carrington            =  -0.78      293  |   +0.24  145 |   -1.02  265 |   -6.72  257 |  WAS
 233  Moussa Diabaté            =  -0.79      550  |   -1.79  322 |   +1.00   63 |   -7.09  266 |  CHA
 234  Jose Alvarado             =  -0.81      190  |   -1.26  293 |   +0.45  112 |   -5.03  240 |  NYK
 235  Tidjane Salaün            =  -0.84      243  |   -0.47  222 |   -0.36  208 |   -8.89  284 |  CHA
 236  P.J. Washington           =  -0.84      617  |   -0.20  195 |   -0.64  228 |   -3.31  213 |  DAL
 237  Draymond Green            =  -0.89      489  |   -2.74  334 |   +1.86   20 |   -4.25  225 |  GSW
 238  Jamal Shead               =  -0.94      517  |   -0.13  186 |   -0.81  242 |   -2.84  204 |  TOR
 239  RJ Barrett                =  -0.95      477  |   -0.82  258 |   -0.13  179 |   -4.09  222 |  TOR
 240  Trae Young                =  -0.95      784  |   -0.43  217 |   -0.53  218 |   -6.08  249 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Jarace Walker             =  -0.96      343  |   -1.61  311 |   +0.65   92 |   -3.16  210 |  IND
 242  Mikel Brown Jr.           =  -0.97      444  |   -0.96  269 |   -0.01  162 |   -6.90  261 |  BKN
 243  Jevon Carter              =  -0.98      224  |   -0.98  270 |   -0.00  159 |   -3.94  221 |  ORL
 244  Svi Mykhailiuk            =  -0.98      400  |   -0.67  238 |   -0.31  200 |   -6.25  251 |  UTA
 245  Terrence Shannon Jr       =  -0.99      520  |   +0.44  126 |   -1.43  302 |   +3.46  100 |  MIN
 246  Daeqwon Plowden           =  -1.01      164  |   -0.44  219 |   -0.57  225 |  -13.73  321 |  SAC
 247  Jordan McLaughlin         =  -1.02      178  |   -0.95  268 |   -0.07  166 |   -4.97  238 |  SAS
 248  Tim Hardaway Jr.          =  -1.03      180  |   -0.16  191 |   -0.87  251 |   -5.83  247 |  MIA
 249  Bones Hyland              =  -1.04      400  |   +0.32  136 |   -1.36  294 |   +2.15  121 |  MIN
 250  Miles McBride             =  -1.04      348  |   -0.53  227 |   -0.51  216 |   -1.16  184 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jalen Johnson             =  -1.09      685  |   -1.26  294 |   +0.18  146 |   -1.05  182 |  ATL
 252  Jaylin Williams           =  -1.10      154  |   -0.09  180 |   -1.01  263 |   -8.75  282 |  OKC
 253  Malik Monk                =  -1.10      300  |   -0.57  229 |   -0.53  217 |  -12.64  316 |  SAC
 254  Darryn Peterson           =  -1.10      748  |   -0.60  231 |   -0.50  215 |   -7.17  268 |  UTA
 255  Brice Sensabaugh          =  -1.11      487  |   -0.48  223 |   -0.64  229 |   -6.79  259 |  UTA
 256  Brayden Burries           =  -1.12      558  |   -0.44  218 |   -0.69  236 |   -9.36  291 |  MIL
 257  Trey Murphy III           =  -1.13      493  |   -0.04  176 |   -1.09  269 |   -7.14  267 |  NOP
 258  Brandon Miller            =  -1.13      597  |   -0.18  193 |   -0.96  259 |   -7.46  272 |  CHA
 259  Dennis Schröder           =  -1.15      286  |   -1.23  292 |   +0.08  154 |   -9.51  293 |  CHA
 260  AJ Green                  =  -1.15      351  |   -0.62  233 |   -0.53  219 |   -9.41  292 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Buddy Hield               =  -1.18      399  |   -0.32  207 |   -0.86  249 |   -7.78  275 |  CHI
 262  Tyler Herro               =  -1.19      697  |   +1.10   70 |   -2.29  327 |   -9.14  289 |  MIL
 263  Yves Missi                =  -1.21      254  |   -1.60  310 |   +0.39  117 |  -10.07  298 |  NOP
 264  Caleb Wilson              =  -1.22      307  |   +0.07  166 |   -1.29  286 |  -11.95  310 |  CHI
 265  Bogdan Bogdanović         =  -1.23      254  |   +0.64  109 |   -1.86  316 |   -0.26  162 |  HOU
 266  Julius Randle             =  -1.23      737  |   +0.75   99 |   -1.98  320 |   -5.61  243 |  BKN
 267  Walter Clayton Jr.        =  -1.24      364  |   -0.09  181 |   -1.16  278 |   -3.75  218 |  DAL
 268  LJ Cryer                  =  -1.26      160  |   +0.04  168 |   -1.30  289 |  -11.57  307 |  GSW
 269  Mitchell Robinson         =  -1.28      326  |   -1.18  288 |   -0.10  175 |   +0.77  142 |  BOS
 270  Domantas Sabonis          =  -1.34      679  |   -0.21  196 |   -1.13  274 |  -12.89  319 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Adem Bona                 =  -1.34      237  |   -1.16  286 |   -0.18  187 |   -8.22  277 |  PHI
 272  Zach LaVine               =  -1.35      527  |   -0.34  208 |   -1.01  264 |  -13.73  322 |  SAC
 273  Pelle Larsson             =  -1.36      533  |   -1.44  305 |   +0.08  153 |   -1.70  190 |  MIA
 274  Saddiq Bey                =  -1.43      726  |   +1.16   65 |   -2.59  329 |   -6.54  253 |  NOP
 275  Oso Ighodaro              =  -1.44      472  |   -1.40  302 |   -0.03  164 |   -6.69  256 |  PHX
 276  Josh Giddey               =  -1.45      571  |   +1.00   83 |   -2.45  328 |   -9.86  296 |  CHI
 277  Mikal Bridges             =  -1.47      652  |   -1.71  316 |   +0.24  136 |   -0.82  174 |  NYK
 278  Isaiah Stewart            =  -1.48      356  |   -1.79  320 |   +0.30  129 |   -2.06  197 |  MEM
 279  Chaney Johnson            =  -1.49      238  |   -2.48  333 |   +1.00   64 |  -12.68  317 |  BKN
 280  Tre Johnson               =  -1.50      408  |   -0.66  236 |   -0.84  246 |   -8.94  286 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  De'Andre Hunter           =  -1.56      685  |   -0.88  262 |   -0.69  235 |  -12.36  313 |  SAC
 282  Rui Hachimura             =  -1.57      571  |   -0.35  211 |   -1.21  283 |   -9.30  290 |  LAC
 283  Carter Bryant             =  -1.58      322  |   -0.23  201 |   -1.35  291 |   -1.43  188 |  SAS
 284  Royce O'Neale             =  -1.59      350  |   -1.29  296 |   -0.30  198 |  -10.46  300 |  CHA
 285  Jordan Poole              =  -1.59      402  |   -0.06  178 |   -1.53  305 |   -9.07  288 |  NOP
 286  Aaron Nesmith             =  -1.62      565  |   -1.05  276 |   -0.57  223 |   -4.82  235 |  IND
 287  Noah Clowney              =  -1.63      490  |   +0.40  132 |   -2.03  321 |   -8.49  280 |  BKN
 288  Deandre Ayton             =  -1.65      271  |   -0.81  255 |   -0.84  247 |  -11.96  311 |  WAS
 289  John Collins              =  -1.68      566  |   -1.12  283 |   -0.56  221 |   -1.17  185 |  DET
 290  Sion James                =  -1.70      531  |   -1.90  324 |   +0.20  142 |   -8.46  279 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Jase Richardson           =  -1.73      250  |   -1.59  309 |   -0.15  183 |   -8.23  278 |  ORL
 292  Leaky Black               =  -1.77      313  |   -1.64  314 |   -0.13  178 |  -14.20  326 |  SAC
 293  Jaime Jaquez Jr.          =  -1.77      601  |   -0.69  241 |   -1.09  268 |  -10.73  302 |  MIL
 294  Harrison Barnes           =  -1.84      305  |   -1.72  317 |   -0.12  177 |   -0.96  178 |  SAS
 295  Payton Pritchard          =  -1.86      679  |   -1.62  313 |   -0.23  193 |   +1.95  126 |  BOS
 296  Khris Middleton           =  -1.90      222  |   -0.50  226 |   -1.40  297 |  -14.04  324 |  WAS
 297  Myles Turner              =  -1.92      497  |   -1.75  319 |   -0.16  184 |  -12.56  315 |  MIL
 298  Nate Ament                =  -1.92      398  |   +0.15  155 |   -2.07  322 |  -12.32  312 |  MIL
 299  Nolan Traore              =  -1.94      312  |   +0.20  152 |   -2.14  323 |  -10.77  303 |  BKN
 300  Moritz Wagner             =  -1.95      290  |   -1.05  275 |   -0.90  254 |  -12.81  318 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Grayson Allen             =  -2.01      467  |   -1.14  285 |   -0.87  250 |   -9.63  294 |  CHA
 302  Nikola Vučević            =  -2.06      228  |   -1.06  281 |   -1.00  262 |  -10.03  297 |  ORL
 303  Jaxson Hayes              =  -2.06      474  |   -2.40  332 |   +0.34  124 |  -11.66  308 |  UTA
 304  Isaac Okoro               =  -2.07      537  |   -1.26  295 |   -0.81  241 |  -10.80  304 |  CHI
 305  Will Riley                =  -2.07      188  |   -1.18  287 |   -0.89  253 |  -18.36  334 |  WAS
 306  Jared McCain              =  -2.08      647  |   -0.44  220 |   -1.64  307 |   -3.34  215 |  OKC
 307  Derik Queen               =  -2.08      522  |   -0.66  235 |   -1.42  300 |   -8.89  283 |  NOP
 308  Collin Sexton             =  -2.09      386  |   -1.18  289 |   -0.91  255 |   -2.90  207 |  LAL
 309  Marvin Bagley III         =  -2.09      257  |   -0.73  249 |   -1.36  293 |  -13.96  323 |  DEN
 310  Quinten Post              =  -2.12      162  |   +0.12  158 |   -2.24  326 |  -10.93  305 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Devin Booker              =  -2.16      766  |   -0.46  221 |   -1.71  311 |   -6.92  262 |  PHX
 312  Dejounte Murray           =  -2.18      283  |   -0.38  214 |   -1.80  313 |  -12.55  314 |  NOP
 313  Keegan Murray             =  -2.24      472  |   -1.14  284 |   -1.10  271 |  -14.07  325 |  SAC
 314  Leonard Miller            =  -2.25      189  |   -1.40  301 |   -0.86  248 |  -17.98  333 |  CHI
 315  Spencer Jones             =  -2.25      195  |   -1.06  279 |   -1.19  281 |  -19.49  335 |  DEN
 316  Bennedict Mathurin        =  -2.35      189  |   -1.68  315 |   -0.67  233 |  -15.93  328 |  NOP
 317  Darius Acuff Jr.          =  -2.35      808  |   -1.06  278 |   -1.29  287 |  -13.27  320 |  SAC
 318  Bilal Coulibaly           =  -2.41      542  |   -1.74  318 |   -0.67  232 |   -9.76  295 |  WAS
 319  Precious Achiuwa          =  -2.53      439  |   -1.54  308 |   -0.99  261 |  -16.43  331 |  SAC
 320  Jalen Green               =  -2.56      575  |   -0.36  212 |   -2.20  325 |  -10.20  299 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Kingston Flemings         =  -2.57      442  |   -1.06  280 |   -1.51  304 |   -6.64  255 |  ATL
 322  Lauri Markkanen           =  -2.59      247  |   -1.30  297 |   -1.29  288 |  -17.96  332 |  UTA
 323  Naji Marshall             =  -2.64      437  |   -2.03  328 |   -0.61  226 |   -8.93  285 |  DAL
 324  Jeremiah Fears            =  -2.66      746  |   -0.73  248 |   -1.93  318 |   -7.66  274 |  NOP
 325  Mario Hezonja             =  -2.70      393  |   -0.81  257 |   -1.88  317 |   -8.97  287 |  CLE
 326  Matas Buzelis             =  -2.80      625  |   +0.26  144 |   -3.07  335 |  -11.37  306 |  CHI
 327  Kasparas Jakučionis       =  -2.84      320  |   -1.42  303 |   -1.43  301 |  -16.30  330 |  MIL
 328  Nique Clifford            =  -3.00      238  |   -1.61  312 |   -1.39  296 |  -15.54  327 |  OKC
 329  DeMar DeRozan             =  -3.02      415  |   -1.36  299 |   -1.67  309 |  -11.74  309 |  DEN
 330  Yaxel Lendeborg           =  -3.03      698  |   -0.40  216 |   -2.63  330 |   -7.38  271 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 08
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Andrew Wiggins            =  -3.11      552  |   +0.02  172 |   -3.13  336 |   -6.09  250 |  MIA
 332  Jamal Cain                =  -3.16      235  |   -2.33  331 |   -0.84  245 |  -16.30  329 |  ORL
 333  Darius Garland            =  -3.18      710  |   -0.35  210 |   -2.83  333 |  -10.59  301 |  LAC
 334  Sidy Cissoko              =  -3.50      586  |   -3.26  335 |   -0.25  195 |   -4.30  227 |  POR
 335  Tyus Jones                =  -3.54      180  |   -1.99  326 |   -1.55  306 |  -28.66  336 |  DEN
 336  Luke Kornet               =  -3.57      361  |   -0.74  251 |   -2.82  332 |   -7.63  273 |  SAS
```
