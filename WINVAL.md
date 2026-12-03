# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-01. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 01 Tuesday, 310 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 134+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.6 points
per 48 minutes; pace = 97.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.61      616  |   +2.41    8 |   +4.21    1 |  +24.20    1 |  SAS
   2  Alex Caruso               =  +5.03      306  |   +1.49   47 |   +3.54    4 |  +20.12    4 |  OKC
   3  De'Aaron Fox              =  +4.66      554  |   +2.10   20 |   +2.56   11 |  +20.47    3 |  SAS
   4  Landry Shamet             =  +4.18      582  |   +1.69   36 |   +2.48   12 |  +12.68   15 |  NYK
   5  Dylan Harper              =  +3.86      526  |   +1.88   28 |   +1.98   18 |  +18.76    5 |  SAS
   6  Luka Dončić               =  +3.82      690  |   +2.62    2 |   +1.20   47 |  +12.29   21 |  LAL
   7  Neemias Queta             =  +3.78      472  |   +0.74   91 |   +3.04    8 |  +17.46    7 |  BOS
   8  Cam Spencer               =  +3.69      516  |   +2.33   11 |   +1.36   36 |  +13.66   11 |  MEM
   9  Stephen Curry             =  +3.66      265  |   +0.32  127 |   +3.34    6 |  +12.66   16 |  GSW
  10  Zach Edey                 =  +3.40      317  |   -0.49  217 |   +3.89    3 |  +16.76    8 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Kevin Durant              =  +3.40      733  |   +2.55    3 |   +0.85   71 |  +12.55   20 |  HOU
  12  Ajay Mitchell             =  +3.04      547  |   +1.49   48 |   +1.55   27 |   +7.94   61 |  OKC
  13  Karl-Anthony Towns        =  +3.01      652  |   +2.11   19 |   +0.90   67 |   +9.05   48 |  NYK
  14  Derrick White             =  +3.01      596  |   +1.72   34 |   +1.29   43 |  +12.60   18 |  BOS
  15  Austin Reaves             =  +2.96      536  |   +2.45    6 |   +0.51  100 |  +11.14   31 |  LAL
  16  Jaden McDaniels           =  +2.94      737  |   +0.93   79 |   +2.01   17 |  +12.07   22 |  MIN
  17  Sam Hauser                =  +2.93      446  |   +1.93   26 |   +1.00   56 |  +15.04    9 |  BOS
  18  Jabari Smith Jr.          =  +2.88      711  |   +2.07   21 |   +0.81   73 |  +11.77   25 |  HOU
  19  Ayo Dosunmu               =  +2.88      716  |   -0.59  232 |   +3.47    5 |  +11.96   24 |  MIN
  20  Jonathan Kuminga          =  +2.86      662  |   +1.12   66 |   +1.75   23 |  +12.61   17 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Damian Lillard            =  +2.81      540  |   +1.37   55 |   +1.44   31 |   +9.75   41 |  POR
  22  Dyson Daniels             =  +2.78      639  |   -0.53  222 |   +3.31    7 |   +7.43   67 |  ATL
  23  Donovan Clingan           =  +2.75      569  |   +1.51   46 |   +1.25   46 |   +9.67   43 |  POR
  24  Paul Reed                 =  +2.67      493  |   +1.57   44 |   +1.10   51 |  +11.24   29 |  DET
  25  Walker Kessler            =  +2.62      631  |   +2.15   18 |   +0.47  104 |  +10.34   37 |  LAL
  26  Fred VanVleet             =  +2.60      541  |   +2.23   17 |   +0.38  114 |  +13.03   13 |  HOU
  27  Cooper Flagg              =  +2.58      639  |   +0.73   94 |   +1.85   20 |   +4.94   90 |  DAL
  28  Alperen Sengun            =  +2.53      664  |   +2.24   16 |   +0.29  128 |  +11.56   27 |  HOU
  29  Jayson Tatum              =  +2.53      654  |   +0.69   97 |   +1.84   21 |  +10.41   35 |  BOS
  30  Daniss Jenkins            =  +2.52      617  |   +0.61  106 |   +1.91   19 |   +8.40   56 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Goga Bitadze              =  +2.42      255  |   +1.62   41 |   +0.80   74 |  +11.21   30 |  ORL
  32  Jamal Murray              =  +2.41      660  |   +2.05   22 |   +0.36  116 |   +7.28   69 |  DEN
  33  Giannis Antetokounmpo     =  +2.38      615  |   +1.87   30 |   +0.51   98 |   +5.88   84 |  MIA
  34  Luke Kennard              =  +2.38      324  |   +2.32   12 |   +0.05  157 |   +9.54   45 |  PHX
  35  Paul George               =  +2.32      510  |   +1.64   39 |   +0.67   85 |  +13.16   12 |  BOS
  36  Deni Avdija               =  +2.29      612  |   +2.31   13 |   -0.01  166 |   +8.88   50 |  POR
  37  Patrick Williams          =  +2.25      262  |   +0.84   81 |   +1.42   34 |   +9.53   46 |  CHI
  38  Daniel Gafford            =  +2.22      444  |   +2.48    4 |   -0.25  190 |   +6.70   75 |  DAL
  39  Ausar Thompson            =  +2.21      561  |   +0.94   76 |   +1.27   44 |   +8.47   55 |  DET
  40  Corey Kispert             =  +2.17      171  |   +0.63  103 |   +1.55   29 |  +18.29    6 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Allen Graves              =  +2.10      372  |   +1.75   32 |   +0.35  119 |   +7.75   64 |  TOR
  42  Joan Beringer             =  +2.09      375  |   +2.26   14 |   -0.17  181 |  +11.56   26 |  MIN
  43  Jordan Goodwin            =  +2.08      327  |   +1.73   33 |   +0.34  121 |   +8.81   52 |  PHX
  44  Christian Braun           =  +2.06      600  |   +1.49   50 |   +0.57   92 |   +7.41   68 |  DEN
  45  Jrue Holiday              =  +2.06      591  |   +2.37   10 |   -0.31  195 |   +7.28   71 |  POR
  46  Klay Thompson             =  +2.05      470  |   +2.38    9 |   -0.33  201 |   +7.04   73 |  MIA
  47  Ryan Dunn                 =  +2.03      299  |   +0.69   95 |   +1.33   39 |   +8.65   54 |  PHX
  48  Joel Embiid               =  +2.01      511  |   +0.23  139 |   +1.78   22 |   +7.59   66 |  PHI
  49  Cameron Johnson           =  +1.97      473  |   +2.24   15 |   -0.28  192 |   +6.45   80 |  DEN
  50  LaMelo Ball               =  +1.96      542  |   -0.09  174 |   +2.04   16 |  +12.59   19 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Kyrie Irving              =  +1.92      493  |   +1.69   37 |   +0.23  132 |   +4.63   93 |  DAL
  52  Stephon Castle            =  +1.83      675  |   +1.43   52 |   +0.40  111 |  +12.87   14 |  SAS
  53  Trey Lyles                =  +1.81      430  |   +1.92   27 |   -0.11  177 |  +10.95   32 |  MIN
  54  Anthony Edwards           =  +1.76      135  |   +0.69   96 |   +1.07   52 |  +21.11    2 |  MIN
  55  Duncan Robinson           =  +1.74      388  |   +1.15   64 |   +0.59   91 |   +9.58   44 |  DET
  56  Jordan Hawkins            =  +1.66      167  |   +1.04   70 |   +0.62   87 |  +10.87   33 |  CHI
  57  Cedric Coward             =  +1.65      605  |   +1.95   24 |   -0.31  196 |   +8.06   59 |  MEM
  58  VJ Edgecombe              =  +1.63      716  |   +0.80   84 |   +0.83   72 |   +4.84   91 |  PHI
  59  Toumani Camara            =  +1.50      641  |   +0.94   75 |   +0.56   93 |   +7.28   70 |  POR
  60  Taylor Hendricks          =  +1.47      295  |   +2.00   23 |   -0.53  221 |  +10.39   36 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Reed Sheppard             =  +1.47      372  |   +1.42   53 |   +0.05  159 |  +11.25   28 |  HOU
  62  Georges Niang             =  +1.40      377  |   -0.17  186 |   +1.57   26 |   +4.23   99 |  GSW
  63  Onyeka Okongwu            =  +1.36      619  |   +0.94   77 |   +0.42  108 |   +4.56   95 |  ATL
  64  Zion Williamson           =  +1.34      628  |   +2.43    7 |   -1.08  272 |   -0.64  164 |  NOP
  65  Alijah Martin             =  +1.34      208  |   -0.00  166 |   +1.34   37 |   +8.06   60 |  TOR
  66  Collin Gillespie          =  +1.33      495  |   +0.26  134 |   +1.06   53 |   +3.57  109 |  PHX
  67  Jerami Grant              =  +1.28      332  |   +1.58   43 |   -0.30  194 |   +9.93   39 |  MEM
  68  Devin Vassell             =  +1.28      617  |   -0.10  175 |   +1.38   35 |  +12.06   23 |  SAS
  69  Josh Green                =  +1.27      397  |   +0.64  101 |   +0.63   86 |   -1.29  178 |  UTA
  70  Keldon Johnson            =  +1.24      527  |   +0.31  129 |   +0.93   63 |   +9.13   47 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  LeBron James              =  +1.24      554  |   +0.37  126 |   +0.86   69 |   +4.58   94 |  PHI
  72  Noa Essengue              =  +1.21      238  |   +0.94   78 |   +0.27  130 |   +3.79  107 |  CHI
  73  Andrew Nembhard           =  +1.16      554  |   +1.31   58 |   -0.15  179 |   +0.91  143 |  IND
  74  Jaylen Clark              =  +1.15      163  |   +0.29  131 |   +0.85   70 |  +13.93   10 |  MIN
  75  Thomas Bryant             =  +1.14      216  |   +0.97   71 |   +0.17  141 |   +6.52   79 |  CLE
  76  Franz Wagner              =  +1.12      688  |   +1.49   49 |   -0.38  207 |   +0.88  145 |  ORL
  77  Trendon Watford           =  +1.10      171  |   -1.05  281 |   +2.15   14 |   +3.35  112 |  NOP
  78  Quentin Grimes            =  +1.07      538  |   -0.36  196 |   +1.43   32 |   +7.93   62 |  LAL
  79  Herbert Jones             =  +1.07      535  |   -1.59  309 |   +2.66   10 |   -1.16  173 |  NOP
  80  Isaiah Hartenstein        =  +1.05      552  |   +1.29   60 |   -0.24  188 |   +3.47  110 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Nic Claxton               =  +1.04      211  |   +0.08  155 |   +0.96   61 |   +7.08   72 |  CHI
  82  Isaiah Joe                =  +1.04      222  |   +0.96   74 |   +0.08  153 |   +9.75   42 |  DET
  83  Sam Merrill               =  +0.99      354  |   +0.81   83 |   +0.19  136 |   +2.24  128 |  CLE
  84  Gradey Dick               =  +0.98      244  |   +0.20  143 |   +0.78   78 |   +3.03  115 |  LAC
  85  Brandon Ingram            =  +0.97      149  |   +0.00  165 |   +0.97   59 |   +2.19  129 |  LAC
  86  Tyrese Proctor            =  +0.95      402  |   +1.72   35 |   -0.77  243 |   +1.82  135 |  CLE
  87  Sandro Mamukelashvili     =  +0.94      463  |   +1.19   63 |   -0.25  189 |   +6.66   77 |  LAL
  88  Marcus Smart              =  +0.93      349  |   -0.13  178 |   +1.06   54 |   +9.80   40 |  HOU
  89  Gary Payton II            =  +0.93      268  |   -0.50  219 |   +1.42   33 |   +4.22  100 |  GSW
  90  Jaylen Wells              =  +0.91      580  |   -1.14  285 |   +2.05   15 |   +6.21   81 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Shai Gilgeous-Alexander   =  +0.90      682  |   +1.77   31 |   -0.88  252 |   +3.28  114 |  OKC
  92  Davion Mitchell           =  +0.87      717  |   +1.40   54 |   -0.52  220 |   +2.54  124 |  MIA
  93  Matisse Thybulle          =  +0.87      514  |   +0.52  115 |   +0.35  120 |   +8.09   58 |  LAL
  94  Zuby Ejiofor              =  +0.86      185  |   -0.48  214 |   +1.34   38 |  +10.10   38 |  ATL
  95  Javonte Green             =  +0.85      394  |   -0.33  195 |   +1.18   48 |   +6.70   76 |  DET
  96  Brook Lopez               =  +0.79      479  |   -0.76  249 |   +1.55   28 |   -2.02  186 |  LAC
  97  Kris Murray               =  +0.79      289  |   -1.91  323 |   +2.70    9 |   +8.10   57 |  MEM
  98  Aaron Gordon              =  +0.77      525  |   +0.67   98 |   +0.10  149 |   +5.37   86 |  DEN
  99  Jalen Slawson             =  +0.76      264  |   +0.26  135 |   +0.51  101 |   +2.06  131 |  IND
 100  Olivier-Maxence Prosper   =  +0.76      202  |   +0.65  100 |   +0.11  148 |   +8.87   51 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Jakob Poeltl              =  +0.75      453  |   +0.73   93 |   +0.02  163 |   +2.44  126 |  TOR
 102  Aaron Wiggins             =  +0.74      505  |   -0.38  199 |   +1.11   50 |   +4.03  103 |  ATL
 103  Ja Morant                 =  +0.73      161  |   +1.14   65 |   -0.41  214 |  +10.82   34 |  POR
 104  Robert Williams III       =  +0.69      265  |   +1.65   38 |   -0.96  263 |   +5.19   87 |  POR
 105  Emanuel Sharp             =  +0.68      345  |   +0.12  152 |   +0.55   94 |   -5.29  228 |  SAC
 106  Nickeil Alexander-Walker  =  +0.67      627  |   +0.12  153 |   +0.54   96 |   +3.02  116 |  ATL
 107  Nikola Jokić              =  +0.66      701  |   +0.19  145 |   +0.47  103 |   +3.33  113 |  DEN
 108  Kobe Sanders              =  +0.60      355  |   +0.66   99 |   -0.06  171 |   -1.22  176 |  LAC
 109  Santi Aldama              =  +0.59      148  |   +0.78   86 |   -0.19  184 |   +5.07   88 |  DAL
 110  Tyrese Haliburton         =  +0.57      148  |   +0.39  123 |   +0.18  138 |   +5.65   85 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Josh Dix                  =  +0.55      173  |   +0.26  136 |   +0.29  127 |   +3.74  108 |  OKC
 112  Luka Garza                =  +0.53      276  |   +0.58  111 |   -0.05  170 |   +6.58   78 |  BOS
 113  Tari Eason                =  +0.53      523  |   -0.53  221 |   +1.06   55 |   +7.85   63 |  HOU
 114  Myron Gardner             =  +0.50      136  |   +0.80   85 |   -0.30  193 |   +3.90  105 |  MIA
 115  Bennett Stirtz            =  +0.48      413  |   +0.15  149 |   +0.32  122 |   +2.81  119 |  OKC
 116  Tyler Kolek               =  +0.48      233  |   +0.45  120 |   +0.02  162 |   +7.65   65 |  NYK
 117  Mo Bamba                  =  +0.47      327  |   +0.17  146 |   +0.30  126 |   -2.70  194 |  UTA
 118  Ty Jerome                 =  +0.44      499  |   +0.31  128 |   +0.13  144 |   +4.51   97 |  MEM
 119  Rudy Gobert               =  +0.44      620  |   -1.84  321 |   +2.28   13 |   +8.94   49 |  MIN
 120  Julian Champagnie         =  +0.44      611  |   +1.55   45 |   -1.11  274 |   +8.77   53 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Bobby Portis Jr.          =  +0.44      383  |   -0.16  184 |   +0.60   90 |   +1.66  136 |  MIA
 122  Nikola Jović              =  +0.43      134  |   +0.07  158 |   +0.35  118 |   +3.86  106 |  MIA
 123  Baylor Scheierman         =  +0.39      393  |   -1.22  290 |   +1.61   25 |   +5.95   82 |  BOS
 124  Jaylon Tyson              =  +0.38      288  |   +0.55  112 |   -0.17  182 |   +0.38  155 |  CLE
 125  Immanuel Quickley         =  +0.38      585  |   +0.03  163 |   +0.35  117 |   +0.54  151 |  TOR
 126  Pelle Larsson             =  +0.38      487  |   -0.75  248 |   +1.13   49 |   +2.83  118 |  MIA
 127  Brandin Podziemski        =  +0.37      623  |   +0.05  161 |   +0.32  124 |   -1.77  184 |  GSW
 128  Bam Adebayo               =  +0.36      668  |   +1.31   59 |   -0.94  259 |   +1.86  134 |  MIA
 129  Ryan Rollins              =  +0.36      502  |   -0.42  203 |   +0.78   77 |   -5.31  229 |  MIL
 130  Collin Murray-Boyles      =  +0.31      431  |   +0.97   73 |   -0.66  233 |   -0.15  161 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Braden Smith              =  +0.30      198  |   -0.59  233 |   +0.89   68 |   -1.83  185 |  IND
 132  Pascal Siakam             =  +0.29      639  |   -0.40  201 |   +0.69   84 |   -1.17  174 |  IND
 133  Aday Mara                 =  +0.28      359  |   +0.16  148 |   +0.12  146 |   +2.56  123 |  OKC
 134  Tristan da Silva          =  +0.28      503  |   +0.74   92 |   -0.45  218 |   -0.94  168 |  ORL
 135  Tre Jones                 =  +0.28      405  |   -0.98  274 |   +1.26   45 |   -1.57  180 |  CHI
 136  Scottie Barnes            =  +0.27      524  |   -0.14  180 |   +0.41  109 |   +0.24  157 |  TOR
 137  Al Horford                =  +0.23      303  |   -3.74  333 |   +3.97    2 |   -1.13  172 |  GSW
 138  Evan Mobley               =  +0.23      385  |   -0.17  185 |   +0.40  110 |   -1.61  181 |  CLE
 139  Charles Bassey            =  +0.23      324  |   -0.68  243 |   +0.91   66 |   -1.52  179 |  GSW
 140  Craig Porter Jr.          =  +0.23      161  |   -0.37  198 |   +0.60   89 |   +1.28  140 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Christian Anderson        =  +0.22      288  |   -0.16  182 |   +0.38  113 |   -2.93  196 |  CHA
 142  Brandon Williams          =  +0.21      220  |   +2.94    1 |   -2.73  328 |   +0.58  149 |  GSW
 143  Caleb Martin              =  +0.20      330  |   +0.97   72 |   -0.78  245 |   +2.18  130 |  DAL
 144  Larry Nance Jr.           =  +0.19      249  |   -1.14  286 |   +1.33   40 |   +0.11  159 |  IND
 145  Josh Hart                 =  +0.19      498  |   -1.34  297 |   +1.53   30 |   +2.45  125 |  NYK
 146  Gui Santos                =  +0.17      343  |   +1.94   25 |   -1.77  311 |   -1.06  170 |  GSW
 147  Meleek Thomas             =  +0.17      417  |   +1.87   29 |   -1.70  306 |   +0.04  160 |  CLE
 148  Desmond Bane              =  +0.13      619  |   +0.45  119 |   -0.32  199 |   -0.58  163 |  ORL
 149  Jaylen Brown              =  +0.12      532  |   -0.57  227 |   +0.69   83 |   +2.67  120 |  PHI
 150  Ryan Conwell              =  +0.09      340  |   +0.07  157 |   +0.02  164 |   +1.55  137 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Will Richard              =  +0.09      374  |   +0.40  121 |   -0.31  197 |   -1.75  183 |  GSW
 152  Zaccharie Risacher        =  +0.07      485  |   -1.24  293 |   +1.31   42 |   -0.76  167 |  DAL
 153  Day'Ron Sharpe            =  +0.07      491  |   +1.05   69 |   -0.98  267 |   -5.00  220 |  BKN
 154  Anthony Davis             =  +0.06      619  |   +0.75   88 |   -0.69  236 |   -3.67  207 |  WAS
 155  Keyonte George            =  +0.05      712  |   -0.44  208 |   +0.48  102 |   -5.69  233 |  UTA
 156  Ace Bailey                =  +0.04      669  |   -0.01  167 |   +0.05  158 |   -5.98  236 |  UTA
 157  GG Jackson                =  +0.04      180  |   +2.47    5 |   -2.43  325 |   +6.89   74 |  MEM
 158  OG Anunoby                =  +0.03      577  |   -0.04  171 |   +0.08  154 |   +3.43  111 |  NYK
 159  James Harden              =  +0.03      643  |   +0.11  154 |   -0.08  172 |   -2.03  187 |  CLE
 160  Egor Dëmin                =  -0.02      324  |   +1.22   62 |   -1.24  285 |   -3.54  206 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Ryan Kalkbrenner          =  -0.03      325  |   +1.23   61 |   -1.26  287 |   -3.96  210 |  CHA
 162  Ousmane Dieng             =  -0.05      182  |   +0.62  105 |   -0.66  232 |   -4.53  213 |  MIL
 163  Anfernee Simons           =  -0.09      483  |   +0.01  164 |   -0.10  175 |   +0.79  147 |  PHI
 164  Anthony Black             =  -0.10      479  |   +0.27  133 |   -0.37  206 |   -1.03  169 |  ORL
 165  Cade Cunningham           =  -0.12      524  |   +0.61  107 |   -0.72  238 |   +2.42  127 |  DET
 166  Ronald Holland II         =  -0.13      280  |   -0.87  260 |   +0.74   81 |   +4.08  102 |  DET
 167  Kenrich Williams          =  -0.14      453  |   -0.93  269 |   +0.79   75 |   +1.05  141 |  OKC
 168  Jamison Battle            =  -0.15      381  |   +0.17  147 |   -0.31  198 |   -0.22  162 |  TOR
 169  Miles McBride             =  -0.17      309  |   +0.20  142 |   -0.38  208 |   +2.65  121 |  NYK
 170  Jake LaRavia              =  -0.19      525  |   -0.97  273 |   +0.78   79 |   +4.53   96 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Dylan Cardwell            =  -0.20      201  |   -0.64  238 |   +0.43  106 |   -6.28  245 |  SAC
 172  Hugo González             =  -0.23      304  |   -1.23  291 |   +1.00   58 |   +4.18  101 |  BOS
 173  Jalen Smith               =  -0.24      440  |   +1.06   68 |   -1.30  292 |   -7.24  261 |  CHI
 174  Derrick Jones Jr.         =  -0.25      528  |   -1.19  289 |   +0.94   62 |   -6.73  252 |  LAC
 175  Max Christie              =  -0.26      299  |   -0.04  170 |   -0.22  187 |   -1.73  182 |  DAL
 176  Isaiah Collier            =  -0.27      249  |   -1.24  292 |   +0.97   60 |   -5.63  232 |  UTA
 177  Alex Sarr                 =  -0.28      528  |   -0.41  202 |   +0.13  143 |   -4.87  217 |  WAS
 178  Keon Ellis                =  -0.30      370  |   -0.42  206 |   +0.13  145 |   -5.22  226 |  BKN
 179  Kel'el Ware               =  -0.30      445  |   +0.40  122 |   -0.70  237 |   -6.95  254 |  MIL
 180  Andre Drummond            =  -0.30      246  |   -0.48  215 |   +0.18  139 |   +0.99  142 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Kyle Filipowski           =  -0.32      155  |   -0.49  218 |   +0.17  140 |   -5.47  231 |  UTA
 182  Jarred Vanderbilt         =  -0.33      178  |   -0.88  261 |   +0.55   95 |   +0.75  148 |  LAL
 183  Peyton Watson             =  -0.33      470  |   -0.84  256 |   +0.51   99 |   -2.33  190 |  CLE
 184  Tyrese Maxey              =  -0.34      743  |   +0.08  156 |   -0.42  215 |   +1.40  138 |  PHI
 185  Wendell Carter Jr.        =  -0.35      616  |   -0.74  247 |   +0.40  112 |   -2.09  188 |  ORL
 186  Scoot Henderson           =  -0.36      511  |   -1.35  299 |   +1.00   57 |   +2.60  122 |  POR
 187  AJ Dybantsa               =  -0.37      584  |   +0.04  162 |   -0.41  213 |   -6.16  243 |  WAS
 188  Dillon Brooks             =  -0.38      585  |   +0.25  137 |   -0.63  226 |   -5.99  239 |  PHX
 189  Norman Powell             =  -0.38      384  |   -0.48  216 |   +0.10  151 |   -7.36  265 |  CHI
 190  Jalen Brunson             =  -0.39      723  |   +0.05  160 |   -0.44  217 |   +2.03  133 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Josh Okogie               =  -0.39      377  |   -1.71  315 |   +1.32   41 |   -6.63  250 |  UTA
 192  Kentavious Caldwell-Pope  =  -0.39      517  |   +1.32   57 |   -1.71  308 |   +0.23  158 |  PHI
 193  Jevon Carter              =  -0.39      223  |   -0.82  253 |   +0.43  107 |   -1.25  177 |  ORL
 194  Micah Peavy               =  -0.39      275  |   -0.57  228 |   +0.18  137 |   -0.65  165 |  OKC
 195  Tidjane Salaün            =  -0.40      227  |   -0.05  172 |   -0.35  204 |   -6.53  248 |  CHA
 196  Coby White                =  -0.40      277  |   +0.91   80 |   -1.31  293 |   -6.06  241 |  CHA
 197  Jordan Walsh              =  -0.41      274  |   -1.16  288 |   +0.75   80 |   +4.96   89 |  BOS
 198  Kyle Kuzma                =  -0.42      559  |   -0.53  220 |   +0.11  147 |   -8.16  274 |  MIL
 199  Marcus Sasser             =  -0.42      180  |   -0.02  169 |   -0.40  211 |   -4.94  219 |  DAL
 200  Svi Mykhailiuk            =  -0.43      400  |   -0.46  213 |   +0.04  161 |   -5.17  224 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Yves Missi                =  -0.43      224  |   -0.87  258 |   +0.44  105 |   -6.21  244 |  NOP
 202  Kelly Oubre Jr.           =  -0.49      481  |   -0.10  176 |   -0.38  210 |   -2.66  193 |  IND
 203  Cameron Boozer            =  -0.49      492  |   +1.36   56 |   -1.86  313 |   +4.84   92 |  MEM
 204  Luguentz Dort             =  -0.51      510  |   -0.05  173 |   -0.46  219 |   +0.36  156 |  ATL
 205  Donovan Mitchell          =  -0.51      669  |   +1.63   40 |   -2.14  321 |   -2.50  192 |  CLE
 206  Danny Wolf                =  -0.52      345  |   +0.48  118 |   -1.00  269 |   -6.98  256 |  BKN
 207  Zach Collins              =  -0.52      145  |   -0.60  235 |   +0.08  155 |   -8.97  282 |  CHI
 208  Terrence Shannon Jr       =  -0.53      454  |   +0.39  124 |   -0.92  254 |   +4.37   98 |  MIN
 209  Kyshawn George            =  -0.55      711  |   +0.55  113 |   -1.10  273 |   -5.18  225 |  WAS
 210  Jalen Johnson             =  -0.56      580  |   -0.88  263 |   +0.32  123 |   +0.43  153 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Ziaire Williams           =  -0.56      402  |   +1.44   51 |   -2.00  316 |   +3.92  104 |  LAL
 212  Amen Thompson             =  -0.56      688  |   +0.59  109 |   -1.15  277 |   +5.95   83 |  HOU
 213  Jay Huff                  =  -0.58      241  |   -0.84  255 |   +0.26  131 |   -3.74  208 |  IND
 214  De'Anthony Melton         =  -0.62      487  |   +0.53  114 |   -1.15  276 |   -3.51  204 |  GSW
 215  Obi Toppin                =  -0.63      365  |   +0.13  150 |   -0.76  242 |   -3.52  205 |  IND
 216  Quenton Jackson           =  -0.63      427  |   -1.15  287 |   +0.52   97 |   -3.10  199 |  IND
 217  Max Strus                 =  -0.64      342  |   -0.54  223 |   -0.10  176 |   -7.18  259 |  LAC
 218  CJ McCollum               =  -0.70      369  |   -0.32  194 |   -0.38  209 |   +1.39  139 |  ATL
 219  Bub Carrington            =  -0.70      293  |   +0.25  138 |   -0.95  261 |   -6.52  247 |  WAS
 220  Karlo Matković            =  -0.71      320  |   -0.94  271 |   +0.23  133 |   -5.93  235 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jarace Walker             =  -0.72      335  |   -1.09  284 |   +0.37  115 |   -3.29  200 |  IND
 222  Ja'Kobe Walter            =  -0.72      633  |   +0.74   90 |   -1.46  297 |   -2.30  189 |  TOR
 223  Trevon Brazile            =  -0.76      324  |   -0.80  251 |   +0.04  160 |   -4.79  216 |  DEN
 224  Jalen Suggs               =  -0.77      323  |   -0.99  276 |   +0.22  134 |   -3.90  209 |  ORL
 225  Jose Alvarado             =  -0.77      171  |   -0.91  267 |   +0.13  142 |   -5.02  222 |  NYK
 226  Keaton Wagler             =  -0.78      418  |   -0.83  254 |   +0.06  156 |   -4.94  218 |  LAC
 227  RJ Barrett                =  -0.78      477  |   -0.46  211 |   -0.33  200 |   -3.44  202 |  TOR
 228  Miles Bridges             =  -0.80      588  |   -0.45  210 |   -0.35  203 |   -6.01  240 |  PHX
 229  Khaman Maluach            =  -0.82      368  |   +0.39  125 |   -1.21  281 |   -4.73  214 |  PHX
 230  Jabari Walker             =  -0.82      274  |   -0.42  204 |   -0.40  212 |   -3.06  198 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Sion James                =  -0.83      505  |   -1.53  307 |   +0.69   82 |   -6.44  246 |  CHA
 232  Trey Murphy III           =  -0.88      428  |   +0.58  110 |   -1.47  298 |   -6.72  251 |  NOP
 233  Rui Hachimura             =  -0.90      547  |   +0.07  159 |   -0.97  265 |   -8.12  272 |  LAC
 234  Michael Porter Jr.        =  -0.92      630  |   +0.30  130 |   -1.21  282 |   -6.95  255 |  BKN
 235  Kris Dunn                 =  -0.92      501  |   -1.02  278 |   +0.10  150 |   -7.33  263 |  LAC
 236  Dean Wade                 =  -0.93      401  |   +0.74   89 |   -1.67  305 |   -1.17  175 |  PHI
 237  Bones Hyland              =  -0.98      347  |   +0.29  132 |   -1.26  288 |   +2.06  132 |  MIN
 238  Morez Johnson Jr.         =  -0.98      345  |   -1.60  310 |   +0.62   88 |   -5.01  221 |  DAL
 239  Oso Ighodaro              =  -0.98      434  |   -0.90  266 |   -0.09  173 |   -6.09  242 |  PHX
 240  Draymond Green            =  -1.00      463  |   -2.66  331 |   +1.66   24 |   -5.16  223 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Adem Bona                 =  -1.01      197  |   -1.00  277 |   -0.01  165 |   -7.32  262 |  PHI
 242  Jordan McLaughlin         =  -1.01      155  |   -0.92  268 |   -0.09  174 |   -5.98  237 |  SAS
 243  Kevin Huerter             =  -1.02      514  |   -1.95  324 |   +0.93   64 |   +0.86  146 |  DET
 244  Javon Small               =  -1.03      283  |   +1.59   42 |   -2.62  326 |   +0.49  152 |  MEM
 245  Zach LaVine               =  -1.05      527  |   -0.30  193 |   -0.74  241 |  -12.84  311 |  SAC
 246  Dennis Schröder           =  -1.07      270  |   -1.06  283 |   -0.01  167 |   -9.50  288 |  CHA
 247  Brandon Miller            =  -1.12      533  |   -0.16  183 |   -0.96  262 |   -7.23  260 |  CHA
 248  Jaylin Williams           =  -1.13      154  |   -0.27  190 |   -0.86  249 |   -8.12  273 |  OKC
 249  Jordan Poole              =  -1.13      362  |   -0.20  187 |   -0.93  256 |   -7.88  269 |  NOP
 250  Mikal Bridges             =  -1.14      586  |   -1.43  304 |   +0.29  129 |   +0.41  154 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  John Collins              =  -1.15      515  |   -1.02  279 |   -0.12  178 |   +0.56  150 |  DET
 252  Ivica Zubac               =  -1.15      406  |   -0.13  179 |   -1.02  270 |   -5.93  234 |  IND
 253  P.J. Washington           =  -1.16      534  |   -0.43  207 |   -0.73  239 |   -3.45  203 |  DAL
 254  Harrison Barnes           =  -1.17      281  |   -1.38  302 |   +0.21  135 |   +0.89  144 |  SAS
 255  AJ Green                  =  -1.18      314  |   -0.61  237 |   -0.57  223 |  -10.32  292 |  MIL
 256  Isaiah Jackson            =  -1.22      318  |   +0.62  104 |   -1.84  312 |  -11.29  302 |  LAC
 257  Payton Pritchard          =  -1.22      587  |   -0.96  272 |   -0.26  191 |   +2.92  117 |  BOS
 258  De'Andre Hunter           =  -1.23      613  |   -0.57  229 |   -0.65  231 |  -11.57  305 |  SAC
 259  Jamal Shead               =  -1.23      454  |   -0.58  230 |   -0.65  230 |   -3.40  201 |  TOR
 260  Jaime Jaquez Jr.          =  -1.23      555  |   -0.61  236 |   -0.62  225 |   -9.70  290 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Bogdan Bogdanović         =  -1.23      254  |   +0.77   87 |   -2.01  317 |   -0.70  166 |  HOU
 262  Tyler Herro               =  -1.24      632  |   +0.63  102 |   -1.88  315 |   -9.41  287 |  MIL
 263  Kingston Flemings         =  -1.25      361  |   -0.60  234 |   -0.65  229 |   -2.75  195 |  ATL
 264  Malik Monk                =  -1.26      300  |   -0.71  245 |   -0.56  222 |  -13.09  313 |  SAC
 265  Trae Young                =  -1.26      719  |   -0.64  239 |   -0.62  224 |   -6.78  253 |  WAS
 266  LJ Cryer                  =  -1.28      160  |   +0.13  151 |   -1.40  295 |  -11.56  304 |  GSW
 267  Buddy Hield               =  -1.29      353  |   -0.37  197 |   -0.93  255 |   -7.38  267 |  CHI
 268  Deandre Ayton             =  -1.32      261  |   -0.39  200 |   -0.93  257 |  -10.92  298 |  WAS
 269  Brice Sensabaugh          =  -1.37      425  |   -0.72  246 |   -0.65  228 |   -8.60  279 |  UTA
 270  Chaney Johnson            =  -1.41      238  |   -2.33  329 |   +0.92   65 |  -13.35  316 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Tim Hardaway Jr.          =  -1.42      180  |   -0.27  189 |   -1.15  275 |   -7.37  266 |  MIA
 272  Noah Clowney              =  -1.42      436  |   +0.23  140 |   -1.65  304 |   -9.55  289 |  BKN
 273  Jarrett Allen             =  -1.44      501  |   -0.01  168 |   -1.43  296 |   -4.78  215 |  CLE
 274  Leaky Black               =  -1.44      275  |   -1.42  303 |   -0.02  169 |  -13.36  317 |  SAC
 275  Isaiah Stewart            =  -1.47      297  |   -1.26  295 |   -0.21  186 |   -1.06  171 |  MEM
 276  Brayden Burries           =  -1.48      517  |   -0.66  242 |   -0.82  247 |  -10.73  295 |  MIL
 277  Moussa Diabaté            =  -1.48      488  |   -2.27  328 |   +0.79   76 |   -8.76  280 |  CHA
 278  Walter Clayton Jr.        =  -1.49      347  |   -0.28  191 |   -1.20  280 |   -4.47  211 |  DAL
 279  Jock Landale              =  -1.49      139  |   -0.82  252 |   -0.67  235 |  -12.07  308 |  ATL
 280  Marvin Bagley III         =  -1.53      236  |   -0.55  224 |   -0.99  268 |  -12.25  309 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Naz Reid                  =  -1.56      607  |   -1.54  308 |   -0.02  168 |   -8.02  270 |  CHA
 282  Darryn Peterson           =  -1.58      681  |   -0.70  244 |   -0.88  253 |   -9.02  284 |  UTA
 283  Saddiq Bey                =  -1.58      667  |   +0.59  108 |   -2.18  323 |   -6.99  257 |  NOP
 284  Nolan Traore              =  -1.64      312  |   +0.22  141 |   -1.87  314 |  -11.27  301 |  BKN
 285  Julius Randle             =  -1.64      669  |   +0.49  117 |   -2.14  320 |   -8.44  276 |  BKN
 286  Jase Richardson           =  -1.68      249  |   -1.50  306 |   -0.18  183 |   -8.95  281 |  ORL
 287  Aaron Nesmith             =  -1.68      503  |   -1.26  296 |   -0.43  216 |   -6.55  249 |  IND
 288  Nate Ament                =  -1.72      372  |   +0.49  116 |   -2.21  324 |  -12.34  310 |  MIL
 289  Isaac Okoro               =  -1.73      500  |   -0.94  270 |   -0.79  246 |   -9.70  291 |  CHI
 290  Derik Queen               =  -1.75      487  |   -0.87  259 |   -0.87  251 |   -8.49  277 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Caleb Wilson              =  -1.79      307  |   -0.42  205 |   -1.37  294 |  -13.48  318 |  CHI
 292  Matas Buzelis             =  -1.79      574  |   +1.06   67 |   -2.85  330 |   -9.27  286 |  CHI
 293  Moritz Wagner             =  -1.82      290  |   -0.88  262 |   -0.95  260 |  -13.09  314 |  BKN
 294  Nikola Vučević            =  -1.86      205  |   -0.88  265 |   -0.98  266 |  -10.46  294 |  ORL
 295  Dejounte Murray           =  -1.87      283  |   -0.14  181 |   -1.73  309 |  -11.05  299 |  NOP
 296  Quinten Post              =  -1.93      159  |   +0.19  144 |   -2.12  319 |   -8.98  283 |  MEM
 297  Will Riley                =  -1.93      145  |   -0.66  241 |   -1.27  289 |  -21.03  331 |  WAS
 298  Josh Giddey               =  -1.96      545  |   +0.83   82 |   -2.79  329 |  -10.37  293 |  CHI
 299  Royce O'Neale             =  -1.97      350  |   -1.61  312 |   -0.36  205 |  -11.89  307 |  CHA
 300  Khris Middleton           =  -1.98      207  |   -0.44  209 |   -1.54  301 |  -15.34  323 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Bilal Coulibaly           =  -2.00      499  |   -1.84  322 |   -0.16  180 |   -9.10  285 |  WAS
 302  Naji Marshall             =  -2.05      413  |   -1.83  320 |   -0.21  185 |   -7.47  268 |  DAL
 303  Jared McCain              =  -2.07      587  |   -1.03  280 |   -1.04  271 |   -2.97  197 |  OKC
 304  Carter Bryant             =  -2.09      265  |   -0.55  225 |   -1.54  302 |   -5.22  227 |  SAS
 305  Darius Acuff Jr.          =  -2.13      737  |   -0.88  264 |   -1.25  286 |  -12.84  312 |  SAC
 306  Keegan Murray             =  -2.18      406  |   -0.99  275 |   -1.19  279 |  -14.06  320 |  SAC
 307  Mario Hezonja             =  -2.18      382  |   -0.65  240 |   -1.53  300 |   -7.08  258 |  CLE
 308  Tre Johnson               =  -2.19      369  |   -1.34  298 |   -0.85  248 |  -11.39  303 |  WAS
 309  Domantas Sabonis          =  -2.25      616  |   -0.77  250 |   -1.48  299 |  -14.39  321 |  SAC
 310  Devin Booker              =  -2.27      696  |   -0.56  226 |   -1.71  307 |   -8.07  271 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Spencer Jones             =  -2.33      195  |   -1.06  282 |   -1.27  290 |  -19.28  330 |  DEN
 312  Bennedict Mathurin        =  -2.38      189  |   -1.64  313 |   -0.74  240 |  -16.45  327 |  NOP
 313  Myles Turner              =  -2.39      497  |   -2.05  325 |   -0.33  202 |  -13.11  315 |  MIL
 314  Mitchell Robinson         =  -2.39      265  |   -1.45  305 |   -0.94  258 |   -5.36  230 |  BOS
 315  Mikel Brown Jr.           =  -2.42      386  |   -1.78  318 |   -0.65  227 |  -13.98  319 |  BKN
 316  Precious Achiuwa          =  -2.47      402  |   -1.60  311 |   -0.86  250 |  -16.29  326 |  SAC
 317  Grayson Allen             =  -2.48      405  |   -1.81  319 |   -0.67  234 |  -10.92  297 |  CHA
 318  Collin Sexton             =  -2.48      363  |   -1.25  294 |   -1.23  283 |   -4.52  212 |  LAL
 319  Jalen Green               =  -2.48      547  |   -0.46  212 |   -2.02  318 |  -10.80  296 |  PHX
 320  Jaxson Hayes              =  -2.50      423  |   -2.60  330 |   +0.09  152 |  -14.46  322 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Lauri Markkanen           =  -2.52      247  |   -1.36  300 |   -1.16  278 |  -18.24  328 |  UTA
 322  Sidy Cissoko              =  -2.57      537  |   -2.87  332 |   +0.30  125 |   -2.39  191 |  POR
 323  DeMar DeRozan             =  -2.65      375  |   -1.37  301 |   -1.28  291 |  -11.79  306 |  DEN
 324  Kasparas Jakučionis       =  -2.71      316  |   -1.75  317 |   -0.97  264 |  -15.58  324 |  MIL
 325  Leonard Miller            =  -2.88      168  |   -1.65  314 |   -1.23  284 |  -23.63  332 |  CHI
 326  Jamal Cain                =  -2.91      234  |   -2.13  326 |   -0.78  244 |  -15.93  325 |  ORL
 327  Andrew Wiggins            =  -3.00      513  |   -0.12  177 |   -2.88  331 |   -5.99  238 |  MIA
 328  Jeremiah Fears            =  -3.02      687  |   -0.84  257 |   -2.18  322 |   -8.52  278 |  NOP
 329  Yaxel Lendeborg           =  -3.26      672  |   -0.22  188 |   -3.04  332 |   -8.19  275 |  GSW
 330  Luke Kornet               =  -3.26      336  |   -0.58  231 |   -2.68  327 |   -7.34  264 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 01
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Darius Garland            =  -3.38      658  |   -0.29  192 |   -3.09  333 |  -11.18  300 |  LAC
 332  Nique Clifford            =  -3.49      227  |   -1.72  316 |   -1.76  310 |  -18.65  329 |  OKC
 333  Tyus Jones                =  -3.72      180  |   -2.17  327 |   -1.55  303 |  -29.30  333 |  DEN
```
