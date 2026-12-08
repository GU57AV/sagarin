# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-06. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 06 Sunday, 335 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 147+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.5 points
per 48 minutes; pace = 97.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.97      687  |   +2.90    2 |   +4.06    2 |  +23.47    1 |  SAS
   2  Alex Caruso               =  +4.75      363  |   +1.57   43 |   +3.18    7 |  +16.20    8 |  OKC
   3  De'Aaron Fox              =  +4.19      621  |   +2.19   19 |   +2.00   16 |  +18.54    3 |  SAS
   4  Landry Shamet             =  +4.10      644  |   +1.92   26 |   +2.18   12 |  +10.97   31 |  NYK
   5  Dylan Harper              =  +4.06      592  |   +2.20   17 |   +1.86   22 |  +18.00    4 |  SAS
   6  Zach Edey                 =  +3.93      361  |   -0.24  196 |   +4.16    1 |  +16.77    7 |  MEM
   7  Luka Dončić               =  +3.85      765  |   +2.76    3 |   +1.09   55 |  +11.62   25 |  LAL
   8  Neemias Queta             =  +3.82      515  |   +0.77   97 |   +3.04    8 |  +17.30    5 |  BOS
   9  Cam Spencer               =  +3.72      576  |   +2.19   18 |   +1.53   34 |  +12.57   16 |  MEM
  10  Stephen Curry             =  +3.59      265  |   +0.33  137 |   +3.26    6 |  +12.88   13 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Deni Avdija               =  +3.32      684  |   +2.61    6 |   +0.70   83 |  +10.03   37 |  POR
  12  Paul Reed                 =  +3.31      530  |   +1.56   44 |   +1.75   25 |  +11.99   21 |  DET
  13  Dyson Daniels             =  +3.30      713  |   -0.31  205 |   +3.61    4 |   +7.71   56 |  ATL
  14  Kevin Durant              =  +3.21      763  |   +2.50    7 |   +0.71   82 |  +12.30   20 |  HOU
  15  Derrick White             =  +3.17      658  |   +2.06   24 |   +1.11   54 |  +12.63   14 |  BOS
  16  Sam Hauser                =  +3.11      480  |   +1.80   29 |   +1.32   47 |  +14.63    9 |  BOS
  17  Jaden McDaniels           =  +3.07      774  |   +1.16   65 |   +1.91   20 |  +11.72   23 |  MIN
  18  Cooper Flagg              =  +3.02      720  |   +1.02   75 |   +2.00   15 |   +4.48   90 |  DAL
  19  Karl-Anthony Towns        =  +2.92      685  |   +2.26   14 |   +0.67   87 |   +7.77   54 |  NYK
  20  Donovan Clingan           =  +2.92      628  |   +1.58   42 |   +1.34   46 |   +9.52   40 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Ayo Dosunmu               =  +2.87      779  |   -0.62  236 |   +3.48    5 |  +11.46   27 |  MIN
  22  Walker Kessler            =  +2.86      696  |   +2.41   10 |   +0.45  109 |  +10.25   34 |  LAL
  23  Jonathan Kuminga          =  +2.86      734  |   +1.13   68 |   +1.73   26 |  +11.96   22 |  MIN
  24  Austin Reaves             =  +2.84      613  |   +2.38   12 |   +0.47  106 |  +10.11   36 |  LAL
  25  Jabari Smith Jr.          =  +2.76      747  |   +2.00   25 |   +0.76   77 |  +11.50   26 |  HOU
  26  Damian Lillard            =  +2.61      540  |   +1.37   55 |   +1.23   50 |   +9.31   41 |  POR
  27  Corey Kispert             =  +2.60      205  |   +0.91   82 |   +1.69   28 |  +19.69    2 |  ATL
  28  Fred VanVleet             =  +2.60      565  |   +2.44    9 |   +0.17  146 |  +13.01   12 |  HOU
  29  Jayson Tatum              =  +2.60      729  |   +0.92   81 |   +1.67   30 |  +10.32   33 |  BOS
  30  Allen Graves              =  +2.55      409  |   +2.12   23 |   +0.44  111 |   +7.77   55 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Daniss Jenkins            =  +2.53      689  |   +1.17   63 |   +1.36   45 |   +7.52   58 |  DET
  32  Paul George               =  +2.48      577  |   +1.78   30 |   +0.70   84 |  +13.04   11 |  BOS
  33  Alperen Sengun            =  +2.44      701  |   +2.18   20 |   +0.26  132 |  +11.30   29 |  HOU
  34  Patrick Williams          =  +2.38      276  |   +0.81   93 |   +1.58   31 |   +9.19   42 |  CHI
  35  Ryan Dunn                 =  +2.38      330  |   +0.69  104 |   +1.69   29 |   +9.14   43 |  PHX
  36  VJ Edgecombe              =  +2.31      784  |   +1.53   47 |   +0.77   73 |   +5.45   81 |  PHI
  37  Jamal Murray              =  +2.21      727  |   +1.77   31 |   +0.43  112 |   +6.43   70 |  DEN
  38  Jahmai Mashack            =  +2.10      147  |   +0.33  138 |   +1.77   23 |  +17.26    6 |  MEM
  39  Cedric Coward             =  +2.10      665  |   +2.40   11 |   -0.30  194 |   +8.22   51 |  MEM
  40  Luke Kennard              =  +2.06      361  |   +1.62   37 |   +0.44  110 |   +8.01   52 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Taylor Hendricks          =  +1.96      335  |   +1.68   33 |   +0.28  131 |  +11.33   28 |  MEM
  42  LaMelo Ball               =  +1.95      542  |   -0.05  177 |   +2.00   14 |  +12.33   19 |  MIN
  43  Joan Beringer             =  +1.93      431  |   +2.29   13 |   -0.36  205 |  +10.22   35 |  MIN
  44  Ausar Thompson            =  +1.92      629  |   +0.90   84 |   +1.01   59 |   +6.62   67 |  DET
  45  Joel Embiid               =  +1.87      546  |   +0.11  163 |   +1.76   24 |   +7.04   63 |  PHI
  46  Giannis Antetokounmpo     =  +1.86      649  |   +1.54   46 |   +0.32  127 |   +4.71   87 |  MIA
  47  Franz Wagner              =  +1.83      762  |   +1.25   58 |   +0.58   92 |   +2.85  117 |  ORL
  48  Ajay Mitchell             =  +1.82      614  |   +0.40  131 |   +1.42   41 |   +4.23   92 |  OKC
  49  Cameron Johnson           =  +1.79      522  |   +1.92   27 |   -0.12  174 |   +5.83   76 |  DEN
  50  Christian Braun           =  +1.76      668  |   +1.43   52 |   +0.33  125 |   +6.44   69 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Zion Williamson           =  +1.72      663  |   +2.73    4 |   -1.01  263 |   -0.21  156 |  NOP
  52  Kyrie Irving              =  +1.67      560  |   +1.50   48 |   +0.17  145 |   +2.85  116 |  DAL
  53  Devin Vassell             =  +1.66      681  |   +0.16  155 |   +1.50   35 |  +12.43   17 |  SAS
  54  Trey Lyles                =  +1.65      486  |   +1.44   51 |   +0.21  142 |   +9.77   38 |  MIN
  55  Goga Bitadze              =  +1.64      302  |   +1.14   67 |   +0.50  101 |   +6.92   64 |  ORL
  56  Stephon Castle            =  +1.63      709  |   +1.49   49 |   +0.14  149 |  +12.42   18 |  SAS
  57  Klay Thompson             =  +1.59      499  |   +2.24   16 |   -0.65  231 |   +5.82   77 |  MIA
  58  Jrue Holiday              =  +1.55      618  |   +2.12   22 |   -0.57  223 |   +6.22   74 |  POR
  59  Quentin Grimes            =  +1.54      591  |   -0.16  188 |   +1.70   27 |   +8.60   49 |  LAL
  60  Jakob Poeltl              =  +1.53      483  |   +1.24   59 |   +0.30  130 |   +3.72   98 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Aaron Wiggins             =  +1.53      562  |   +0.12  162 |   +1.40   43 |   +5.83   75 |  ATL
  62  Jordan Goodwin            =  +1.50      370  |   +1.64   35 |   -0.14  179 |   +6.46   68 |  PHX
  63  Daniel Gafford            =  +1.44      510  |   +2.25   15 |   -0.81  242 |   +3.09  109 |  DAL
  64  Shai Gilgeous-Alexander   =  +1.36      756  |   +2.45    8 |   -1.09  272 |   +3.23  106 |  OKC
  65  Duncan Robinson           =  +1.35      445  |   +1.34   56 |   +0.01  162 |   +7.14   62 |  DET
  66  Zuby Ejiofor              =  +1.34      222  |   -0.10  181 |   +1.44   39 |  +12.61   15 |  ATL
  67  Herbert Jones             =  +1.34      535  |   -1.54  309 |   +2.88    9 |   -0.25  159 |  NOP
  68  Marcus Smart              =  +1.32      374  |   -0.17  189 |   +1.49   36 |  +11.04   30 |  HOU
  69  Bobby Portis Jr.          =  +1.31      397  |   +0.08  166 |   +1.23   51 |   +4.51   88 |  MIA
  70  Jaylen Clark              =  +1.31      163  |   +0.42  128 |   +0.89   65 |  +14.56   10 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Davion Mitchell           =  +1.30      754  |   +1.67   34 |   -0.37  206 |   +3.33  105 |  MIA
  72  Collin Gillespie          =  +1.26      556  |   +0.46  123 |   +0.80   71 |   +2.91  112 |  PHX
  73  Reed Sheppard             =  +1.24      396  |   +1.41   53 |   -0.17  185 |  +10.44   32 |  HOU
  74  Baylor Scheierman         =  +1.21      425  |   -0.82  255 |   +2.03   13 |   +8.29   50 |  BOS
  75  Toumani Camara            =  +1.21      712  |   +0.45  125 |   +0.76   76 |   +6.40   71 |  POR
  76  Josh Green                =  +1.20      397  |   +0.53  115 |   +0.68   85 |   -0.73  169 |  UTA
  77  Jordan Hawkins            =  +1.17      188  |   +0.94   80 |   +0.23  140 |   +6.36   72 |  CHI
  78  Jerami Grant              =  +1.17      332  |   +1.62   39 |   -0.45  210 |   +9.54   39 |  MEM
  79  Olivier-Maxence Prosper   =  +1.16      208  |   +0.91   83 |   +0.26  135 |  +11.66   24 |  MEM
  80  Tristan da Silva          =  +1.13      564  |   +1.59   41 |   -0.46  211 |   +1.87  128 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Andrew Nembhard           =  +1.10      589  |   +1.44   50 |   -0.35  203 |   +0.71  141 |  IND
  82  Georges Niang             =  +1.09      377  |   -0.35  207 |   +1.43   40 |   +3.41  102 |  GSW
  83  Keldon Johnson            =  +1.09      566  |   +0.16  156 |   +0.93   64 |   +8.94   46 |  SAS
  84  Trendon Watford           =  +1.05      189  |   -0.93  266 |   +1.97   18 |   +1.72  131 |  NOP
  85  Onyeka Okongwu            =  +1.03      678  |   +0.84   90 |   +0.19  143 |   +3.40  103 |  ATL
  86  Javonte Green             =  +1.03      405  |   -0.28  202 |   +1.31   48 |   +7.17   61 |  DET
  87  Aaron Gordon              =  +1.01      577  |   +0.86   89 |   +0.15  147 |   +5.61   80 |  DEN
  88  Bennett Stirtz            =  +1.00      443  |   +0.15  157 |   +0.85   68 |   +3.96   95 |  OKC
  89  Gradey Dick               =  +0.98      255  |   +0.27  144 |   +0.72   80 |   +3.09  110 |  LAC
  90  Tari Eason                =  +0.98      542  |   -0.23  193 |   +1.21   52 |   +9.00   44 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Brandon Ingram            =  +0.96      186  |   -0.18  190 |   +1.14   53 |   -0.41  163 |  LAC
  92  Noa Essengue              =  +0.90      263  |   +0.60  110 |   +0.30  129 |   +2.13  125 |  CHI
  93  Kris Murray               =  +0.87      346  |   -1.86  324 |   +2.73   10 |   +7.61   57 |  MEM
  94  Ace Bailey                =  +0.83      739  |   +0.51  116 |   +0.32  126 |   -3.86  218 |  UTA
  95  Isaiah Hartenstein        =  +0.83      608  |   +0.71  103 |   +0.12  150 |   +2.17  123 |  OKC
  96  Day'Ron Sharpe            =  +0.81      519  |   +1.27   57 |   -0.46  212 |   -2.63  202 |  BKN
  97  Alijah Martin             =  +0.79      240  |   -0.07  178 |   +0.86   67 |   +2.91  114 |  TOR
  98  LeBron James              =  +0.78      590  |   +0.44  127 |   +0.35  120 |   +3.62   99 |  PHI
  99  Tyrese Haliburton         =  +0.76      148  |   +0.50  117 |   +0.26  134 |   +7.40   59 |  IND
 100  Gary Payton II            =  +0.76      268  |   -0.66  240 |   +1.42   42 |   +3.35  104 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Bam Adebayo               =  +0.75      703  |   +1.59   40 |   -0.84  247 |   +2.66  119 |  MIA
 102  Tyler Kolek               =  +0.73      233  |   +0.74  100 |   -0.01  165 |   +7.96   53 |  NYK
 103  Nic Claxton               =  +0.70      228  |   -0.32  206 |   +1.02   58 |   +4.13   93 |  CHI
 104  Jalen Slawson             =  +0.67      276  |   +0.27  143 |   +0.40  114 |   +1.56  133 |  IND
 105  Santi Aldama              =  +0.65      182  |   +1.00   77 |   -0.35  204 |   +3.12  108 |  DAL
 106  Brandin Podziemski        =  +0.65      623  |   +0.14  159 |   +0.50  100 |   -1.14  177 |  GSW
 107  Jaylon Tyson              =  +0.64      340  |   +0.58  111 |   +0.06  159 |   +1.37  136 |  CLE
 108  Nickeil Alexander-Walker  =  +0.61      690  |   +0.12  161 |   +0.48  104 |   +2.28  122 |  ATL
 109  Desmond Bane              =  +0.59      690  |   +0.67  106 |   -0.08  168 |   +1.18  137 |  ORL
 110  Ryan Rollins              =  +0.58      564  |   -0.40  215 |   +0.99   63 |   -4.80  235 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Scoot Henderson           =  +0.58      578  |   -0.88  262 |   +1.46   38 |   +4.49   89 |  POR
 112  Josh Dix                  =  +0.58      173  |   +0.24  146 |   +0.34  123 |   +3.52  100 |  OKC
 113  Nikola Jović              =  +0.58      147  |   +0.23  148 |   +0.35  121 |   +5.05   82 |  MIA
 114  Mohamed Diawara           =  +0.58      147  |   +0.88   86 |   -0.30  196 |   +8.68   48 |  NYK
 115  Anthony Davis             =  +0.58      696  |   +1.16   64 |   -0.58  225 |   -2.90  208 |  WAS
 116  Julian Champagnie         =  +0.55      660  |   +1.62   38 |   -1.07  268 |   +8.97   45 |  SAS
 117  Sandro Mamukelashvili     =  +0.54      494  |   +0.87   88 |   -0.33  201 |   +5.69   78 |  LAL
 118  Rudy Gobert               =  +0.52      652  |   -1.78  322 |   +2.30   11 |   +8.87   47 |  MIN
 119  Braden Smith              =  +0.49      224  |   -0.52  228 |   +1.01   60 |   -1.19  183 |  IND
 120  Grant Williams            =  +0.49      149  |   +0.47  122 |   +0.02  161 |   -0.50  165 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Isaiah Joe                =  +0.48      290  |   +0.79   96 |   -0.31  199 |   +4.72   86 |  DET
 122  Jaylen Wells              =  +0.47      629  |   -1.51  308 |   +1.98   17 |   +4.83   85 |  MEM
 123  Ty Jerome                 =  +0.46      554  |   -0.05  176 |   +0.51   98 |   +4.32   91 |  MEM
 124  Kobe Sanders              =  +0.46      392  |   +0.61  109 |   -0.15  182 |   -1.63  187 |  LAC
 125  Nikola Jokić              =  +0.43      775  |   +0.09  165 |   +0.34  122 |   +2.92  111 |  DEN
 126  Myron Gardner             =  +0.42      151  |   +0.54  113 |   -0.13  177 |   +3.86   97 |  MIA
 127  Matisse Thybulle          =  +0.41      550  |   +0.62  108 |   -0.21  188 |   +6.72   65 |  LAL
 128  Immanuel Quickley         =  +0.41      585  |   +0.15  158 |   +0.26  133 |   +0.56  143 |  TOR
 129  James Harden              =  +0.39      710  |   +0.28  141 |   +0.11  153 |   -0.67  168 |  CLE
 130  Luka Garza                =  +0.38      286  |   +0.50  118 |   -0.12  173 |   +5.67   79 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Al Horford                =  +0.37      303  |   -3.44  336 |   +3.81    3 |   -0.16  155 |  GSW
 132  Scottie Barnes            =  +0.35      524  |   -0.19  192 |   +0.54   95 |   +0.42  147 |  TOR
 133  Emanuel Sharp             =  +0.33      383  |   -0.14  184 |   +0.48  105 |   -6.78  257 |  SAC
 134  Isaiah Collier            =  +0.30      267  |   -0.71  245 |   +1.00   61 |   -2.09  196 |  UTA
 135  Ryan Conwell              =  +0.28      367  |   +0.21  150 |   +0.07  158 |   +2.91  113 |  MIA
 136  Mo Bamba                  =  +0.26      330  |   +0.16  154 |   +0.10  155 |   -2.88  206 |  UTA
 137  Christian Anderson        =  +0.26      310  |   -0.28  201 |   +0.54   94 |   -3.34  210 |  CHA
 138  Robert Williams III       =  +0.26      282  |   +1.41   54 |   -1.15  279 |   +2.63  121 |  POR
 139  Brandon Williams          =  +0.24      220  |   +3.06    1 |   -2.81  333 |   +0.53  144 |  GSW
 140  Thomas Bryant             =  +0.22      248  |   +0.30  140 |   -0.08  170 |   +0.49  145 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Brook Lopez               =  +0.22      534  |   -1.04  273 |   +1.26   49 |   -4.10  222 |  LAC
 142  Danny Wolf                =  +0.20      372  |   +0.68  105 |   -0.49  213 |   -3.93  219 |  BKN
 143  Gui Santos                =  +0.20      343  |   +2.17   21 |   -1.97  320 |   -0.91  174 |  GSW
 144  Larry Nance Jr.           =  +0.18      257  |   -1.39  301 |   +1.56   32 |   +0.17  151 |  IND
 145  Craig Porter Jr.          =  +0.17      165  |   -0.08  179 |   +0.24  136 |   +0.32  148 |  CLE
 146  Cade Cunningham           =  +0.16      524  |   +0.49  119 |   -0.34  202 |   +2.87  115 |  DET
 147  Josh Hart                 =  +0.15      567  |   -1.22  287 |   +1.37   44 |   +1.52  134 |  NYK
 148  Keon Ellis                =  +0.15      394  |   -0.46  225 |   +0.61   90 |   -3.51  213 |  BKN
 149  Tyrese Proctor            =  +0.14      443  |   +1.21   62 |   -1.08  270 |   -0.45  164 |  CLE
 150  Max Christie              =  +0.12      332  |   +0.00  172 |   +0.12  151 |   -0.83  172 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Meleek Thomas             =  +0.12      433  |   +1.77   32 |   -1.66  309 |   -0.15  154 |  CLE
 152  Wendell Carter Jr.        =  +0.09      678  |   -0.58  232 |   +0.67   88 |   -0.03  152 |  ORL
 153  Pascal Siakam             =  +0.08      672  |   -0.41  218 |   +0.49  103 |   -1.43  186 |  IND
 154  Jordan Walsh              =  +0.07      311  |   -0.69  243 |   +0.77   75 |   +7.23   60 |  BOS
 155  Will Richard              =  +0.07      374  |   +0.37  133 |   -0.30  197 |   -1.88  192 |  GSW
 156  Peyton Watson             =  +0.07      529  |   -0.75  249 |   +0.81   70 |   -0.41  162 |  CLE
 157  Donovan Mitchell          =  +0.06      742  |   +1.80   28 |   -1.74  312 |   -0.97  176 |  CLE
 158  Ja Morant                 =  +0.06      220  |   +0.71  102 |   -0.65  233 |   +4.95   84 |  POR
 159  Coby White                =  +0.02      307  |   +1.16   66 |   -1.14  278 |   -5.40  241 |  CHA
 160  Jalen Smith               =  +0.01      466  |   +1.05   73 |   -1.04  265 |   -6.54  252 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Anthony Black             =  +0.01      541  |   +0.42  129 |   -0.41  207 |   +0.24  149 |  ORL
 162  Sam Merrill               =  -0.00      403  |   +0.08  167 |   -0.08  169 |   -0.78  170 |  CLE
 163  Collin Murray-Boyles      =  -0.01      431  |   +0.79   95 |   -0.80  241 |   -0.96  175 |  TOR
 164  Kyle Filipowski           =  -0.01      184  |   -0.38  214 |   +0.37  118 |   -2.24  198 |  UTA
 165  Derrick Jones Jr.         =  -0.02      591  |   -0.91  265 |   +0.89   66 |   -6.48  251 |  LAC
 166  Kelly Oubre Jr.           =  -0.04      505  |   +0.49  120 |   -0.52  219 |   -1.32  185 |  IND
 167  GG Jackson                =  -0.04      180  |   +2.66    5 |   -2.69  330 |   +6.32   73 |  MEM
 168  Caleb Martin              =  -0.04      330  |   +0.87   87 |   -0.92  253 |   +0.96  139 |  DAL
 169  Quenton Jackson           =  -0.05      441  |   -0.59  233 |   +0.55   93 |   -1.17  182 |  IND
 170  Evan Mobley               =  -0.05      385  |   -0.27  200 |   +0.22  141 |   -1.82  190 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Tyrese Maxey              =  -0.07      816  |   +0.11  164 |   -0.18  186 |   +1.65  132 |  PHI
 172  Dillon Brooks             =  -0.07      648  |   +0.34  135 |   -0.41  208 |   -4.85  236 |  PHX
 173  Morez Johnson Jr.         =  -0.07      374  |   -1.06  277 |   +0.99   62 |   -1.94  194 |  DAL
 174  Khaman Maluach            =  -0.07      419  |   +1.06   72 |   -1.14  277 |   -1.79  189 |  PHX
 175  Anfernee Simons           =  -0.09      526  |   -0.00  173 |   -0.08  171 |   +0.66  142 |  PHI
 176  Aday Mara                 =  -0.09      406  |   +0.20  151 |   -0.29  193 |   +1.10  138 |  OKC
 177  Jay Huff                  =  -0.10      261  |   -0.42  219 |   +0.32  128 |   -1.84  191 |  IND
 178  Ousmane Dieng             =  -0.11      231  |   +1.23   60 |   -1.35  295 |   -4.18  223 |  MIL
 179  Alex Sarr                 =  -0.14      576  |   -0.66  239 |   +0.52   97 |   -4.28  225 |  WAS
 180  Charles Bassey            =  -0.14      324  |   -0.88  263 |   +0.74   78 |   -2.78  203 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  De'Anthony Melton         =  -0.14      487  |   +0.97   79 |   -1.11  276 |   -2.19  197 |  GSW
 182  Kevin Huerter             =  -0.15      571  |   -2.04  328 |   +1.89   21 |   +2.63  120 |  DET
 183  OG Anunoby                =  -0.16      614  |   -0.15  187 |   -0.00  163 |   +1.81  129 |  NYK
 184  Bryce McGowens            =  -0.17      156  |   +0.76   99 |   -0.92  254 |   -4.63  231 |  NOP
 185  Ryan Kalkbrenner          =  -0.18      341  |   +1.03   74 |   -1.21  286 |   -5.23  239 |  CHA
 186  Ziaire Williams           =  -0.18      453  |   +1.64   36 |   -1.82  314 |   +5.00   83 |  LAL
 187  Jamison Battle            =  -0.18      412  |   +0.41  130 |   -0.59  226 |   -1.16  180 |  TOR
 188  Miles Bridges             =  -0.19      643  |   +0.06  169 |   -0.25  191 |   -4.33  227 |  PHX
 189  AJ Dybantsa               =  -0.21      654  |   +0.05  170 |   -0.26  192 |   -5.65  243 |  WAS
 190  Norman Powell             =  -0.22      384  |   -0.36  211 |   +0.14  148 |   -7.02  264 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Dylan Cardwell            =  -0.23      210  |   -1.00  270 |   +0.77   74 |   -7.17  266 |  SAC
 192  Amen Thompson             =  -0.23      719  |   +0.72  101 |   -0.95  257 |   +6.69   66 |  HOU
 193  Kentavious Caldwell-Pope  =  -0.27      575  |   +1.10   69 |   -1.37  299 |   +0.22  150 |  PHI
 194  Keyonte George            =  -0.27      788  |   -0.38  213 |   +0.11  154 |   -5.30  240 |  UTA
 195  Max Strus                 =  -0.28      394  |   -0.23  195 |   -0.04  166 |   -5.81  245 |  LAC
 196  Jaylen Brown              =  -0.29      532  |   -0.93  267 |   +0.64   89 |   +2.04  126 |  PHI
 197  Tre Jones                 =  -0.31      424  |   -1.37  300 |   +1.07   57 |   -3.38  212 |  CHI
 198  Ronald Holland II         =  -0.35      307  |   -1.06  275 |   +0.71   81 |   +2.83  118 |  DET
 199  Kris Dunn                 =  -0.35      550  |   -0.73  247 |   +0.37  117 |   -5.73  244 |  LAC
 200  Isaiah Jackson            =  -0.35      354  |   +1.06   71 |   -1.42  303 |   -7.32  268 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Josh Okogie               =  -0.40      407  |   -1.95  326 |   +1.55   33 |   -5.98  248 |  UTA
 202  Kyshawn George            =  -0.40      779  |   +0.89   85 |   -1.29  288 |   -4.73  233 |  WAS
 203  Kel'el Ware               =  -0.40      507  |   +0.47  121 |   -0.88  251 |   -6.86  260 |  MIL
 204  Andre Drummond            =  -0.40      259  |   -0.86  259 |   +0.46  108 |   -0.21  157 |  NYK
 205  Obi Toppin                =  -0.43      381  |   +0.44  126 |   -0.87  248 |   -2.33  200 |  IND
 206  Karlo Matković            =  -0.44      320  |   -0.83  257 |   +0.39  115 |   -4.73  234 |  NOP
 207  CJ McCollum               =  -0.45      369  |   -0.31  204 |   -0.14  180 |   +2.00  127 |  ATL
 208  Zach Collins              =  -0.45      148  |   -0.14  183 |   -0.31  200 |   -8.74  281 |  CHI
 209  Jake LaRavia              =  -0.47      565  |   -1.06  274 |   +0.59   91 |   +3.91   96 |  LAL
 210  Tidjane Salaün            =  -0.50      238  |   -0.29  203 |   -0.21  187 |   -7.22  267 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Dean Wade                 =  -0.51      401  |   +1.02   76 |   -1.53  306 |   +0.43  146 |  PHI
 212  Hugo González             =  -0.51      321  |   -1.36  298 |   +0.84   69 |   +3.21  107 |  BOS
 213  Ja'Kobe Walter            =  -0.52      653  |   +0.82   92 |   -1.34  294 |   -1.99  195 |  TOR
 214  Micah Peavy               =  -0.55      302  |   -0.78  251 |   +0.23  138 |   -1.31  184 |  OKC
 215  Jarred Vanderbilt         =  -0.56      196  |   -0.94  268 |   +0.38  116 |   -0.38  161 |  LAL
 216  Egor Dëmin                =  -0.57      342  |   +0.79   94 |   -1.36  298 |   -5.19  238 |  BKN
 217  Zaccharie Risacher        =  -0.58      530  |   -2.05  329 |   +1.47   37 |   -2.86  205 |  DAL
 218  Trevon Brazile            =  -0.61      357  |   -0.72  246 |   +0.11  152 |   -3.78  217 |  DEN
 219  Jarrett Allen             =  -0.63      565  |   +0.54  114 |   -1.17  282 |   -1.78  188 |  CLE
 220  Kyle Kuzma                =  -0.65      605  |   -1.32  295 |   +0.68   86 |   -8.52  280 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jabari Walker             =  -0.67      310  |   -0.57  231 |   -0.10  172 |   -2.46  201 |  PHI
 222  Marcus Sasser             =  -0.68      180  |   -0.23  194 |   -0.45  209 |   -6.94  262 |  DAL
 223  Kenrich Williams          =  -0.69      503  |   -1.43  306 |   +0.74   79 |   -0.84  173 |  OKC
 224  Draymond Green            =  -0.70      463  |   -2.64  334 |   +1.95   19 |   -4.21  224 |  GSW
 225  Keaton Wagler             =  -0.70      464  |   -0.88  264 |   +0.19  144 |   -4.42  228 |  LAC
 226  Michael Porter Jr.        =  -0.70      671  |   +0.38  132 |   -1.08  269 |   -5.88  247 |  BKN
 227  Jalen Suggs               =  -0.70      373  |   -1.23  289 |   +0.53   96 |   -2.28  199 |  ORL
 228  Jalen Brunson             =  -0.71      799  |   +0.24  147 |   -0.95  255 |   +0.80  140 |  NYK
 229  Luguentz Dort             =  -0.73      538  |   +0.37  134 |   -1.10  273 |   -0.12  153 |  ATL
 230  Javon Small               =  -0.75      307  |   +1.55   45 |   -2.30  325 |   +1.79  130 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Cameron Boozer            =  -0.75      492  |   +1.22   61 |   -1.96  319 |   +4.10   94 |  MEM
 232  Bub Carrington            =  -0.80      293  |   +0.22  149 |   -1.02  264 |   -6.72  256 |  WAS
 233  Jose Alvarado             =  -0.80      190  |   -1.27  291 |   +0.47  107 |   -5.03  237 |  NYK
 234  Yves Missi                =  -0.86      241  |   -1.21  286 |   +0.36  119 |   -8.43  279 |  NOP
 235  Ivica Zubac               =  -0.87      425  |   +0.17  152 |   -1.04  266 |   -4.70  232 |  IND
 236  Jarace Walker             =  -0.92      335  |   -1.32  297 |   +0.41  113 |   -3.70  215 |  IND
 237  P.J. Washington           =  -0.92      617  |   -0.25  198 |   -0.67  234 |   -3.31  209 |  DAL
 238  Jordan McLaughlin         =  -0.92      167  |   -0.80  253 |   -0.12  175 |   -4.44  229 |  SAS
 239  Dennis Schröder           =  -0.93      270  |   -1.02  272 |   +0.09  156 |   -9.17  289 |  CHA
 240  Trey Murphy III           =  -0.93      463  |   +0.27  142 |   -1.21  285 |   -6.79  258 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Trae Young                =  -0.94      784  |   -0.41  217 |   -0.53  221 |   -6.08  249 |  WAS
 242  Terrence Shannon Jr       =  -0.97      520  |   +0.45  124 |   -1.41  302 |   +3.46  101 |  MIN
 243  Svi Mykhailiuk            =  -0.99      400  |   -0.68  242 |   -0.31  198 |   -6.25  250 |  UTA
 244  Jevon Carter              =  -0.99      224  |   -0.98  269 |   -0.00  164 |   -3.94  220 |  ORL
 245  Daeqwon Plowden           =  -1.01      164  |   -0.43  223 |   -0.58  224 |  -13.73  321 |  SAC
 246  Buddy Hield               =  -1.02      383  |   -0.15  186 |   -0.87  249 |   -6.61  253 |  CHI
 247  RJ Barrett                =  -1.02      477  |   -0.78  252 |   -0.24  189 |   -4.09  221 |  TOR
 248  Bones Hyland              =  -1.03      400  |   +0.31  139 |   -1.34  293 |   +2.15  124 |  MIN
 249  Jamal Shead               =  -1.03      491  |   -0.27  199 |   -0.76  239 |   -3.53  214 |  TOR
 250  Miles McBride             =  -1.04      348  |   -0.54  229 |   -0.50  215 |   -1.16  179 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jalen Johnson             =  -1.05      648  |   -1.28  293 |   +0.23  137 |   -0.62  167 |  ATL
 252  Pelle Larsson             =  -1.06      504  |   -1.58  311 |   +0.51   99 |   -0.53  166 |  MIA
 253  Malik Monk                =  -1.09      300  |   -0.57  230 |   -0.52  218 |  -12.64  316 |  SAC
 254  Tim Hardaway Jr.          =  -1.09      180  |   -0.15  185 |   -0.95  256 |   -5.83  246 |  MIA
 255  Darryn Peterson           =  -1.09      748  |   -0.61  234 |   -0.49  214 |   -7.17  265 |  UTA
 256  Jaylin Williams           =  -1.10      154  |   -0.09  180 |   -1.00  262 |   -8.75  282 |  OKC
 257  Brayden Burries           =  -1.11      558  |   -0.42  221 |   -0.69  237 |   -9.36  291 |  MIL
 258  Brice Sensabaugh          =  -1.12      487  |   -0.48  226 |   -0.64  229 |   -6.79  259 |  UTA
 259  Moussa Diabaté            =  -1.15      519  |   -1.94  325 |   +0.80   72 |   -8.19  276 |  CHA
 260  AJ Green                  =  -1.16      351  |   -0.63  237 |   -0.53  220 |   -9.41  292 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Brandon Miller            =  -1.17      568  |   -0.18  191 |   -0.99  259 |   -7.79  271 |  CHA
 262  Carter Bryant             =  -1.21      305  |   -0.05  175 |   -1.16  281 |   -0.23  158 |  SAS
 263  Bogdan Bogdanović         =  -1.22      254  |   +0.63  107 |   -1.85  316 |   -0.26  160 |  HOU
 264  Tyler Herro               =  -1.22      697  |   +1.09   70 |   -2.31  326 |   -9.14  287 |  MIL
 265  Walter Clayton Jr.        =  -1.26      364  |   -0.10  182 |   -1.15  280 |   -3.75  216 |  DAL
 266  LJ Cryer                  =  -1.28      160  |   +0.03  171 |   -1.31  291 |  -11.57  307 |  GSW
 267  Naz Reid                  =  -1.28      639  |   -1.32  296 |   +0.05  160 |   -7.90  273 |  CHA
 268  Adem Bona                 =  -1.33      237  |   -1.17  283 |   -0.16  183 |   -8.22  277 |  PHI
 269  Sion James                =  -1.35      518  |   -1.84  323 |   +0.50  102 |   -7.94  274 |  CHA
 270  Domantas Sabonis          =  -1.36      679  |   -0.24  197 |   -1.11  275 |  -12.89  319 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Caleb Wilson              =  -1.36      307  |   -0.04  174 |   -1.32  292 |  -11.95  310 |  CHI
 272  Zach LaVine               =  -1.36      527  |   -0.36  212 |   -1.00  261 |  -13.73  322 |  SAC
 273  Chaney Johnson            =  -1.38      238  |   -2.45  333 |   +1.07   56 |  -12.68  317 |  BKN
 274  Saddiq Bey                =  -1.40      699  |   +0.97   78 |   -2.37  327 |   -6.61  254 |  NOP
 275  Oso Ighodaro              =  -1.44      472  |   -1.39  302 |   -0.05  167 |   -6.69  255 |  PHX
 276  Noah Clowney              =  -1.46      463  |   +0.34  136 |   -1.80  313 |   -9.04  286 |  BKN
 277  Mikal Bridges             =  -1.47      652  |   -1.70  319 |   +0.23  139 |   -0.82  171 |  NYK
 278  Tre Johnson               =  -1.50      408  |   -0.67  241 |   -0.83  245 |   -8.94  284 |  WAS
 279  Rui Hachimura             =  -1.55      571  |   -0.35  210 |   -1.20  284 |   -9.30  290 |  LAC
 280  De'Andre Hunter           =  -1.56      685  |   -0.88  261 |   -0.67  235 |  -12.36  313 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Royce O'Neale             =  -1.56      350  |   -1.26  290 |   -0.30  195 |  -10.46  299 |  CHA
 282  Isaiah Stewart            =  -1.61      336  |   -1.68  317 |   +0.07  157 |   -1.90  193 |  MEM
 283  Mikel Brown Jr.           =  -1.63      415  |   -1.11  280 |   -0.52  217 |  -10.53  300 |  BKN
 284  Deandre Ayton             =  -1.63      271  |   -0.80  254 |   -0.83  243 |  -11.96  311 |  WAS
 285  Julius Randle             =  -1.63      706  |   +0.83   91 |   -2.47  328 |   -7.64  270 |  BKN
 286  John Collins              =  -1.69      566  |   -1.13  282 |   -0.56  222 |   -1.17  181 |  DET
 287  Nolan Traore              =  -1.70      312  |   +0.26  145 |   -1.96  318 |  -10.77  304 |  BKN
 288  Jase Richardson           =  -1.73      250  |   -1.58  312 |   -0.15  181 |   -8.23  278 |  ORL
 289  Leaky Black               =  -1.77      313  |   -1.64  316 |   -0.13  178 |  -14.20  326 |  SAC
 290  Jaime Jaquez Jr.          =  -1.80      601  |   -0.71  244 |   -1.09  271 |  -10.73  303 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Jordan Poole              =  -1.80      381  |   -0.35  209 |   -1.45  305 |  -10.06  297 |  NOP
 292  Josh Giddey               =  -1.81      571  |   +0.77   98 |   -2.58  329 |   -9.86  295 |  CHI
 293  Harrison Barnes           =  -1.81      294  |   -1.69  318 |   -0.12  176 |   -1.14  178 |  SAS
 294  Isaac Okoro               =  -1.82      518  |   -1.23  288 |   -0.59  227 |   -9.82  294 |  CHI
 295  Moritz Wagner             =  -1.85      290  |   -1.02  271 |   -0.83  244 |  -12.81  318 |  BKN
 296  Khris Middleton           =  -1.88      222  |   -0.49  227 |   -1.39  301 |  -14.04  324 |  WAS
 297  Myles Turner              =  -1.93      497  |   -1.76  321 |   -0.17  184 |  -12.56  315 |  MIL
 298  Nate Ament                =  -1.94      398  |   +0.14  160 |   -2.08  322 |  -12.32  312 |  MIL
 299  Aaron Nesmith             =  -1.99      535  |   -1.48  307 |   -0.51  216 |   -6.96  263 |  IND
 300  Payton Pritchard          =  -2.01      646  |   -1.41  303 |   -0.60  228 |   +1.52  135 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Will Riley                =  -2.05      188  |   -1.17  284 |   -0.88  250 |  -18.36  333 |  WAS
 302  Nikola Vučević            =  -2.07      228  |   -1.07  278 |   -1.00  260 |  -10.03  296 |  ORL
 303  Derik Queen               =  -2.07      507  |   -0.86  258 |   -1.21  287 |   -9.17  288 |  NOP
 304  Jared McCain              =  -2.07      647  |   -0.43  222 |   -1.64  308 |   -3.34  211 |  OKC
 305  Mitchell Robinson         =  -2.08      305  |   -1.28  292 |   -0.80  240 |   -2.85  204 |  BOS
 306  Jaxson Hayes              =  -2.08      474  |   -2.42  332 |   +0.33  124 |  -11.66  308 |  UTA
 307  Collin Sexton             =  -2.09      386  |   -1.18  285 |   -0.91  252 |   -2.90  207 |  LAL
 308  Marvin Bagley III         =  -2.10      257  |   -0.73  248 |   -1.36  297 |  -13.96  323 |  DEN
 309  Quinten Post              =  -2.12      161  |   +0.16  153 |   -2.28  324 |  -10.63  302 |  MEM
 310  Devin Booker              =  -2.15      766  |   -0.43  224 |   -1.71  311 |   -6.92  261 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Keegan Murray             =  -2.24      472  |   -1.13  281 |   -1.11  274 |  -14.07  325 |  SAC
 312  Kingston Flemings         =  -2.24      417  |   -0.88  260 |   -1.36  296 |   -5.49  242 |  ATL
 313  Dejounte Murray           =  -2.24      283  |   -0.42  220 |   -1.82  315 |  -12.55  314 |  NOP
 314  Spencer Jones             =  -2.25      195  |   -1.06  276 |   -1.19  283 |  -19.49  334 |  DEN
 315  Bennedict Mathurin        =  -2.31      189  |   -1.62  315 |   -0.69  236 |  -15.93  328 |  NOP
 316  Matas Buzelis             =  -2.31      604  |   +0.56  112 |   -2.87  335 |  -10.08  298 |  CHI
 317  Grayson Allen             =  -2.36      432  |   -1.60  314 |   -0.76  238 |  -10.93  305 |  CHA
 318  Darius Acuff Jr.          =  -2.37      808  |   -1.07  279 |   -1.29  289 |  -13.27  320 |  SAC
 319  Bilal Coulibaly           =  -2.40      542  |   -1.74  320 |   -0.65  232 |   -9.76  293 |  WAS
 320  Leonard Miller            =  -2.47      177  |   -1.41  304 |   -1.06  267 |  -20.14  335 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Precious Achiuwa          =  -2.53      439  |   -1.54  310 |   -0.99  258 |  -16.43  331 |  SAC
 322  Lauri Markkanen           =  -2.61      247  |   -1.32  294 |   -1.29  290 |  -17.96  332 |  UTA
 323  Naji Marshall             =  -2.69      437  |   -2.05  330 |   -0.64  230 |   -8.93  283 |  DAL
 324  Andrew Wiggins            =  -2.70      531  |   +0.07  168 |   -2.76  332 |   -4.46  230 |  MIA
 325  Mario Hezonja             =  -2.71      393  |   -0.83  256 |   -1.88  317 |   -8.97  285 |  CLE
 326  Jeremiah Fears            =  -2.71      721  |   -0.65  238 |   -2.06  321 |   -7.81  272 |  NOP
 327  Jalen Green               =  -2.77      547  |   -0.61  235 |   -2.16  323 |  -10.99  306 |  PHX
 328  Kasparas Jakučionis       =  -2.85      320  |   -1.42  305 |   -1.43  304 |  -16.30  330 |  MIL
 329  Nique Clifford            =  -2.98      238  |   -1.60  313 |   -1.38  300 |  -15.54  327 |  OKC
 330  DeMar DeRozan             =  -3.04      415  |   -1.36  299 |   -1.68  310 |  -11.74  309 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 06
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Jamal Cain                =  -3.17      235  |   -2.33  331 |   -0.84  246 |  -16.30  329 |  ORL
 332  Darius Garland            =  -3.18      710  |   -0.35  208 |   -2.83  334 |  -10.59  301 |  LAC
 333  Yaxel Lendeborg           =  -3.31      672  |   -0.41  216 |   -2.90  336 |   -8.09  275 |  GSW
 334  Luke Kornet               =  -3.48      361  |   -0.75  250 |   -2.72  331 |   -7.63  269 |  SAS
 335  Sidy Cissoko              =  -3.51      586  |   -3.27  335 |   -0.24  190 |   -4.30  226 |  POR
 336  Tyus Jones                =  -3.56      180  |   -2.00  327 |   -1.56  307 |  -28.66  336 |  DEN
```
