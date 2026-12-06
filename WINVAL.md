# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-05. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 05 Saturday, 328 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 147+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.5 points
per 48 minutes; pace = 97.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.93      687  |   +2.88    2 |   +4.05    2 |  +23.48    1 |  SAS
   2  Alex Caruso               =  +4.90      333  |   +1.49   49 |   +3.41    6 |  +18.31    4 |  OKC
   3  Landry Shamet             =  +4.26      610  |   +1.92   27 |   +2.34   12 |  +11.69   25 |  NYK
   4  De'Aaron Fox              =  +4.19      621  |   +2.20   16 |   +1.99   16 |  +18.55    3 |  SAS
   5  Dylan Harper              =  +4.02      592  |   +2.18   17 |   +1.84   22 |  +18.00    5 |  SAS
   6  Zach Edey                 =  +3.93      361  |   -0.24  192 |   +4.16    1 |  +16.77    8 |  MEM
   7  Neemias Queta             =  +3.83      515  |   +0.78   98 |   +3.05    8 |  +17.30    6 |  BOS
   8  Cam Spencer               =  +3.70      576  |   +2.17   18 |   +1.53   33 |  +12.57   16 |  MEM
   9  Luka Dončić               =  +3.66      728  |   +2.50    8 |   +1.16   53 |  +11.74   23 |  LAL
  10  Stephen Curry             =  +3.59      265  |   +0.33  136 |   +3.26    7 |  +12.88   13 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Paul Reed                 =  +3.31      530  |   +1.57   44 |   +1.74   25 |  +11.99   22 |  DET
  12  Dyson Daniels             =  +3.30      713  |   -0.30  202 |   +3.60    5 |   +7.71   56 |  ATL
  13  Deni Avdija               =  +3.26      684  |   +2.58    6 |   +0.68   84 |  +10.03   40 |  POR
  14  Karl-Anthony Towns        =  +3.25      652  |   +2.28   13 |   +0.98   61 |   +8.65   50 |  NYK
  15  Ayo Dosunmu               =  +3.19      745  |   -0.47  224 |   +3.66    4 |  +12.15   20 |  MIN
  16  Kevin Durant              =  +3.18      733  |   +2.57    7 |   +0.61   91 |  +12.14   21 |  HOU
  17  Derrick White             =  +3.18      658  |   +2.07   25 |   +1.11   54 |  +12.63   14 |  BOS
  18  Sam Hauser                =  +3.11      480  |   +1.79   31 |   +1.31   50 |  +14.64    9 |  BOS
  19  Cooper Flagg              =  +3.02      720  |   +1.02   70 |   +2.00   15 |   +4.48   90 |  DAL
  20  Jaden McDaniels           =  +3.01      774  |   +1.05   67 |   +1.96   19 |  +11.72   24 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Donovan Clingan           =  +2.93      628  |   +1.58   43 |   +1.34   46 |   +9.52   42 |  POR
  22  Walker Kessler            =  +2.88      663  |   +2.43    9 |   +0.45  107 |  +10.69   32 |  LAL
  23  Jabari Smith Jr.          =  +2.86      711  |   +2.03   26 |   +0.83   70 |  +11.67   26 |  HOU
  24  Austin Reaves             =  +2.85      574  |   +2.58    5 |   +0.26  135 |  +10.64   33 |  LAL
  25  Luke Kennard              =  +2.76      347  |   +2.16   19 |   +0.60   93 |  +11.34   28 |  PHX
  26  Fred VanVleet             =  +2.69      541  |   +2.38   11 |   +0.31  126 |  +13.14   11 |  HOU
  27  Damian Lillard            =  +2.62      540  |   +1.38   55 |   +1.24   52 |   +9.31   44 |  POR
  28  Corey Kispert             =  +2.62      205  |   +0.91   80 |   +1.71   26 |  +19.70    2 |  ATL
  29  Jayson Tatum              =  +2.58      729  |   +0.92   78 |   +1.65   29 |  +10.32   36 |  BOS
  30  Allen Graves              =  +2.57      409  |   +2.12   22 |   +0.45  108 |   +7.77   55 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Daniss Jenkins            =  +2.50      689  |   +1.16   62 |   +1.35   45 |   +7.52   58 |  DET
  32  Paul George               =  +2.49      577  |   +1.78   32 |   +0.71   82 |  +13.05   12 |  BOS
  33  Patrick Williams          =  +2.40      276  |   +0.80   92 |   +1.59   30 |   +9.19   45 |  CHI
  34  Ryan Dunn                 =  +2.37      311  |   +0.79   96 |   +1.58   31 |  +10.32   35 |  PHX
  35  Jonathan Kuminga          =  +2.35      696  |   +0.93   77 |   +1.42   39 |  +11.33   30 |  MIN
  36  VJ Edgecombe              =  +2.32      784  |   +1.55   45 |   +0.76   76 |   +5.45   80 |  PHI
  37  Alperen Sengun            =  +2.30      664  |   +1.92   28 |   +0.38  114 |  +11.08   31 |  HOU
  38  Jamal Murray              =  +2.16      696  |   +1.89   29 |   +0.27  134 |   +6.19   73 |  DEN
  39  Jahmai Mashack            =  +2.11      147  |   +0.33  137 |   +1.78   23 |  +17.27    7 |  MEM
  40  Cedric Coward             =  +2.09      665  |   +2.39   10 |   -0.30  194 |   +8.22   52 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Taylor Hendricks          =  +1.97      335  |   +1.66   37 |   +0.30  128 |  +11.33   29 |  MEM
  42  Cameron Johnson           =  +1.96      504  |   +2.09   24 |   -0.12  174 |   +6.03   74 |  DEN
  43  Jordan Goodwin            =  +1.96      354  |   +1.88   30 |   +0.08  157 |   +9.01   46 |  PHX
  44  LaMelo Ball               =  +1.94      542  |   -0.08  180 |   +2.02   14 |  +12.33   19 |  MIN
  45  Ajay Mitchell             =  +1.92      578  |   +0.56  111 |   +1.36   44 |   +4.83   85 |  OKC
  46  Joel Embiid               =  +1.91      546  |   +0.15  155 |   +1.76   24 |   +7.04   64 |  PHI
  47  Christian Braun           =  +1.91      634  |   +1.50   48 |   +0.41  111 |   +6.51   68 |  DEN
  48  Ausar Thompson            =  +1.89      629  |   +0.90   83 |   +0.99   59 |   +6.62   67 |  DET
  49  Giannis Antetokounmpo     =  +1.87      649  |   +1.55   46 |   +0.32  124 |   +4.71   87 |  MIA
  50  Joan Beringer             =  +1.84      415  |   +2.31   12 |   -0.47  209 |  +10.26   37 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Franz Wagner              =  +1.77      725  |   +1.16   61 |   +0.61   92 |   +2.36  121 |  ORL
  52  Goga Bitadze              =  +1.73      273  |   +0.96   75 |   +0.77   74 |   +7.47   59 |  ORL
  53  Zion Williamson           =  +1.69      663  |   +2.70    3 |   -1.01  261 |   -0.21  159 |  NOP
  54  Trey Lyles                =  +1.69      450  |   +1.59   42 |   +0.10  153 |  +10.12   39 |  MIN
  55  Kyrie Irving              =  +1.65      560  |   +1.48   51 |   +0.17  145 |   +2.85  114 |  DAL
  56  Devin Vassell             =  +1.63      681  |   +0.15  154 |   +1.48   34 |  +12.43   17 |  SAS
  57  Stephon Castle            =  +1.61      709  |   +1.49   50 |   +0.11  150 |  +12.42   18 |  SAS
  58  Klay Thompson             =  +1.59      499  |   +2.23   15 |   -0.64  232 |   +5.82   76 |  MIA
  59  Jrue Holiday              =  +1.55      618  |   +2.11   23 |   -0.56  220 |   +6.22   72 |  POR
  60  Jakob Poeltl              =  +1.55      483  |   +1.24   59 |   +0.30  127 |   +3.72   97 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Aaron Wiggins             =  +1.53      562  |   +0.13  159 |   +1.40   41 |   +5.83   75 |  ATL
  62  Josh Green                =  +1.45      397  |   +0.72  100 |   +0.72   80 |   -0.73  171 |  UTA
  63  Quentin Grimes            =  +1.43      570  |   -0.27  196 |   +1.70   27 |   +8.68   49 |  LAL
  64  Daniel Gafford            =  +1.42      510  |   +2.24   14 |   -0.82  246 |   +3.09  109 |  DAL
  65  Zuby Ejiofor              =  +1.36      222  |   -0.10  182 |   +1.45   37 |  +12.61   15 |  ATL
  66  Duncan Robinson           =  +1.34      445  |   +1.34   57 |   -0.00  165 |   +7.14   63 |  DET
  67  Bobby Portis Jr.          =  +1.32      397  |   +0.07  164 |   +1.25   51 |   +4.51   88 |  MIA
  68  Herbert Jones             =  +1.30      535  |   -1.56  309 |   +2.86    9 |   -0.25  162 |  NOP
  69  Davion Mitchell           =  +1.30      754  |   +1.68   36 |   -0.38  204 |   +3.33  104 |  MIA
  70  Jaylen Clark              =  +1.29      163  |   +0.38  131 |   +0.90   65 |  +14.56   10 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Baylor Scheierman         =  +1.22      425  |   -0.82  252 |   +2.04   13 |   +8.29   51 |  BOS
  72  Jordan Hawkins            =  +1.20      188  |   +0.96   73 |   +0.24  140 |   +6.36   70 |  CHI
  73  Toumani Camara            =  +1.19      712  |   +0.45  123 |   +0.74   79 |   +6.40   69 |  POR
  74  Olivier-Maxence Prosper   =  +1.18      208  |   +0.90   82 |   +0.27  132 |  +11.66   27 |  MEM
  75  Shai Gilgeous-Alexander   =  +1.17      718  |   +2.14   21 |   -0.97  258 |   +3.24  105 |  OKC
  76  Reed Sheppard             =  +1.14      372  |   +1.40   53 |   -0.26  190 |  +10.17   38 |  HOU
  77  Jerami Grant              =  +1.14      332  |   +1.61   39 |   -0.48  210 |   +9.54   41 |  MEM
  78  Marcus Smart              =  +1.13      349  |   -0.26  195 |   +1.39   43 |  +10.45   34 |  HOU
  79  Aaron Gordon              =  +1.12      546  |   +0.92   79 |   +0.21  141 |   +5.66   78 |  DEN
  80  Andrew Nembhard           =  +1.11      589  |   +1.46   52 |   -0.35  202 |   +0.71  142 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Keldon Johnson            =  +1.08      566  |   +0.16  152 |   +0.92   64 |   +8.94   48 |  SAS
  82  Georges Niang             =  +1.07      377  |   -0.36  206 |   +1.43   38 |   +3.41  101 |  GSW
  83  Trendon Watford           =  +1.04      189  |   -0.94  270 |   +1.99   17 |   +1.72  133 |  NOP
  84  Javonte Green             =  +1.04      405  |   -0.28  198 |   +1.32   49 |   +7.17   62 |  DET
  85  Gradey Dick               =  +1.03      255  |   +0.24  143 |   +0.79   72 |   +3.09  110 |  LAC
  86  Onyeka Okongwu            =  +1.03      678  |   +0.85   88 |   +0.18  143 |   +3.40  102 |  ATL
  87  Brandon Ingram            =  +1.00      149  |   +0.04  168 |   +0.96   62 |   +2.19  123 |  LAC
  88  Noa Essengue              =  +0.92      263  |   +0.61  109 |   +0.31  125 |   +2.13  124 |  CHI
  89  Ryan Rollins              =  +0.92      535  |   -0.41  215 |   +1.32   47 |   -3.39  209 |  MIL
  90  Kris Murray               =  +0.87      346  |   -1.88  324 |   +2.76   10 |   +7.61   57 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Collin Gillespie          =  +0.86      524  |   +0.30  138 |   +0.57   96 |   +3.21  107 |  PHX
  92  Day'Ron Sharpe            =  +0.82      519  |   +1.27   58 |   -0.45  208 |   -2.63  198 |  BKN
  93  Alijah Martin             =  +0.81      240  |   -0.07  178 |   +0.87   66 |   +2.91  112 |  TOR
  94  Bennett Stirtz            =  +0.80      433  |   +0.17  150 |   +0.63   88 |   +3.49  100 |  OKC
  95  LeBron James              =  +0.80      590  |   +0.44  127 |   +0.35  121 |   +3.62   98 |  PHI
  96  Tyrese Haliburton         =  +0.79      148  |   +0.52  114 |   +0.27  133 |   +7.40   60 |  IND
  97  Emanuel Sharp             =  +0.78      374  |   +0.10  161 |   +0.68   85 |   -5.37  235 |  SAC
  98  Tristan da Silva          =  +0.76      534  |   +1.34   56 |   -0.59  225 |   +0.55  145 |  ORL
  99  Rudy Gobert               =  +0.75      620  |   -1.59  311 |   +2.34   11 |   +9.32   43 |  MIN
 100  Gary Payton II            =  +0.74      268  |   -0.67  237 |   +1.42   40 |   +3.35  103 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Bam Adebayo               =  +0.74      703  |   +1.60   40 |   -0.86  251 |   +2.66  116 |  MIA
 102  Nic Claxton               =  +0.71      228  |   -0.31  203 |   +1.02   57 |   +4.13   92 |  CHI
 103  Jalen Slawson             =  +0.67      276  |   +0.27  140 |   +0.40  112 |   +1.56  135 |  IND
 104  Jaylon Tyson              =  +0.67      316  |   +0.52  115 |   +0.15  146 |   +2.12  126 |  CLE
 105  Isaiah Hartenstein        =  +0.66      578  |   +0.80   95 |   -0.14  178 |   +1.95  129 |  OKC
 106  Tyler Kolek               =  +0.66      233  |   +0.72  101 |   -0.06  166 |   +7.96   53 |  NYK
 107  Tyrese Proctor            =  +0.65      423  |   +1.77   33 |   -1.11  272 |   +1.44  137 |  CLE
 108  Santi Aldama              =  +0.65      182  |   +1.00   72 |   -0.35  201 |   +3.12  108 |  DAL
 109  Brandin Podziemski        =  +0.62      623  |   +0.12  160 |   +0.50  104 |   -1.14  177 |  GSW
 110  Nickeil Alexander-Walker  =  +0.60      690  |   +0.13  157 |   +0.47  106 |   +2.28  122 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Josh Dix                  =  +0.59      173  |   +0.23  144 |   +0.35  119 |   +3.52   99 |  OKC
 112  Tari Eason                =  +0.59      523  |   -0.36  208 |   +0.95   63 |   +7.91   54 |  HOU
 113  Scoot Henderson           =  +0.58      578  |   -0.89  263 |   +1.46   35 |   +4.49   89 |  POR
 114  Nikola Jović              =  +0.58      147  |   +0.22  146 |   +0.35  120 |   +5.05   81 |  MIA
 115  Julian Champagnie         =  +0.54      660  |   +1.62   38 |   -1.08  270 |   +8.97   47 |  SAS
 116  Sandro Mamukelashvili     =  +0.52      480  |   +0.88   86 |   -0.35  203 |   +5.58   79 |  LAL
 117  Brook Lopez               =  +0.50      508  |   -0.82  253 |   +1.32   48 |   -3.12  202 |  LAC
 118  Anthony Davis             =  +0.49      656  |   +1.07   66 |   -0.58  223 |   -3.14  203 |  WAS
 119  Braden Smith              =  +0.49      224  |   -0.53  227 |   +1.01   58 |   -1.19  182 |  IND
 120  Grant Williams            =  +0.48      149  |   +0.47  122 |   +0.01  163 |   -0.50  167 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Desmond Bane              =  +0.47      655  |   +0.45  125 |   +0.02  162 |   +0.49  147 |  ORL
 122  Nikola Jokić              =  +0.47      740  |   +0.03  170 |   +0.44  109 |   +2.60  119 |  DEN
 123  Jaylen Wells              =  +0.46      629  |   -1.52  308 |   +1.98   18 |   +4.83   84 |  MEM
 124  Isaiah Joe                =  +0.46      290  |   +0.78   97 |   -0.32  199 |   +4.72   86 |  DET
 125  James Harden              =  +0.45      675  |   +0.17  151 |   +0.28  131 |   -0.25  161 |  CLE
 126  Ty Jerome                 =  +0.45      554  |   -0.07  179 |   +0.52  102 |   +4.32   91 |  MEM
 127  Thomas Bryant             =  +0.45      232  |   +0.55  112 |   -0.10  170 |   +2.13  125 |  CLE
 128  Sam Merrill               =  +0.44      377  |   +0.40  128 |   +0.04  159 |   +0.97  139 |  CLE
 129  Myron Gardner             =  +0.41      151  |   +0.55  113 |   -0.14  179 |   +3.86   96 |  MIA
 130  Immanuel Quickley         =  +0.39      585  |   +0.14  156 |   +0.24  139 |   +0.56  144 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Kobe Sanders              =  +0.37      385  |   +0.68  105 |   -0.31  197 |   -2.02  194 |  LAC
 132  Luka Garza                =  +0.37      286  |   +0.50  119 |   -0.13  175 |   +5.67   77 |  BOS
 133  Al Horford                =  +0.36      303  |   -3.45  335 |   +3.81    3 |   -0.16  157 |  GSW
 134  Scottie Barnes            =  +0.33      524  |   -0.19  190 |   +0.53   99 |   +0.42  149 |  TOR
 135  Matisse Thybulle          =  +0.32      525  |   +0.48  120 |   -0.16  183 |   +6.78   65 |  LAL
 136  Ryan Conwell              =  +0.29      367  |   +0.21  147 |   +0.08  156 |   +2.91  111 |  MIA
 137  Christian Anderson        =  +0.26      310  |   -0.29  199 |   +0.55   97 |   -3.34  207 |  CHA
 138  Mo Bamba                  =  +0.25      327  |   +0.10  162 |   +0.15  147 |   -3.65  214 |  UTA
 139  Robert Williams III       =  +0.25      282  |   +1.39   54 |   -1.14  275 |   +2.63  118 |  POR
 140  Aday Mara                 =  +0.24      380  |   +0.37  134 |   -0.13  176 |   +2.46  120 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Brandon Williams          =  +0.23      220  |   +3.05    1 |   -2.82  332 |   +0.53  146 |  GSW
 142  Larry Nance Jr.           =  +0.21      257  |   -1.37  299 |   +1.58   32 |   +0.17  152 |  IND
 143  Danny Wolf                =  +0.18      372  |   +0.67  106 |   -0.48  211 |   -3.93  217 |  BKN
 144  Donovan Mitchell          =  +0.17      705  |   +1.70   35 |   -1.53  304 |   -0.37  165 |  CLE
 145  Gui Santos                =  +0.17      343  |   +2.15   20 |   -1.98  318 |   -0.91  174 |  GSW
 146  Keon Ellis                =  +0.17      394  |   -0.45  221 |   +0.62   90 |   -3.52  211 |  BKN
 147  Ace Bailey                =  +0.17      707  |   +0.07  166 |   +0.10  154 |   -5.96  243 |  UTA
 148  Cade Cunningham           =  +0.16      524  |   +0.50  117 |   -0.34  200 |   +2.87  113 |  DET
 149  Wendell Carter Jr.        =  +0.13      651  |   -0.40  214 |   +0.53   98 |   -0.50  166 |  ORL
 150  Pascal Siakam             =  +0.12      672  |   -0.38  211 |   +0.50  103 |   -1.43  186 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Max Christie              =  +0.11      332  |   -0.00  172 |   +0.11  151 |   -0.83  172 |  DAL
 152  Jordan Walsh              =  +0.07      311  |   -0.69  240 |   +0.76   77 |   +7.23   61 |  BOS
 153  Will Richard              =  +0.07      374  |   +0.37  133 |   -0.30  195 |   -1.88  190 |  GSW
 154  Josh Hart                 =  +0.06      533  |   -1.34  296 |   +1.39   42 |   +1.16  138 |  NYK
 155  Jalen Smith               =  +0.05      466  |   +1.08   65 |   -1.03  265 |   -6.54  251 |  CHI
 156  Peyton Watson             =  +0.03      498  |   -0.80  248 |   +0.82   71 |   -0.17  158 |  CLE
 157  Collin Murray-Boyles      =  +0.02      431  |   +0.82   91 |   -0.80  245 |   -0.96  175 |  TOR
 158  Ja Morant                 =  +0.02      220  |   +0.69  103 |   -0.67  233 |   +4.95   83 |  POR
 159  Coby White                =  +0.02      307  |   +1.15   63 |   -1.14  274 |   -5.41  236 |  CHA
 160  Kel'el Ware               =  +0.00      475  |   +0.50  118 |   -0.50  212 |   -5.44  238 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Kelly Oubre Jr.           =  -0.01      505  |   +0.51  116 |   -0.52  219 |   -1.32  184 |  IND
 162  Craig Porter Jr.          =  -0.01      164  |   -0.14  186 |   +0.13  148 |   -0.56  169 |  CLE
 163  Tyrese Maxey              =  -0.02      816  |   +0.13  158 |   -0.15  180 |   +1.65  134 |  PHI
 164  Meleek Thomas             =  -0.02      433  |   +1.72   34 |   -1.74  312 |   -0.15  156 |  CLE
 165  Quenton Jackson           =  -0.02      441  |   -0.59  231 |   +0.57   95 |   -1.17  181 |  IND
 166  Caleb Martin              =  -0.04      330  |   +0.87   87 |   -0.90  252 |   +0.96  140 |  DAL
 167  Khaman Maluach            =  -0.05      394  |   +0.90   84 |   -0.94  257 |   -0.98  176 |  PHX
 168  Jake LaRavia              =  -0.05      544  |   -0.90  264 |   +0.85   69 |   +4.99   82 |  LAL
 169  GG Jackson                =  -0.07      180  |   +2.64    4 |   -2.71  329 |   +6.32   71 |  MEM
 170  Anfernee Simons           =  -0.07      526  |   -0.00  171 |   -0.07  168 |   +0.66  143 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Morez Johnson Jr.         =  -0.09      374  |   -1.08  282 |   +0.98   60 |   -1.94  192 |  DAL
 172  Amen Thompson             =  -0.10      688  |   +0.69  102 |   -0.79  243 |   +6.65   66 |  HOU
 173  Jay Huff                  =  -0.10      261  |   -0.42  217 |   +0.32  123 |   -1.84  189 |  IND
 174  Derrick Jones Jr.         =  -0.12      561  |   -0.98  273 |   +0.86   67 |   -6.49  250 |  LAC
 175  Josh Okogie               =  -0.14      394  |   -1.82  321 |   +1.68   28 |   -6.07  246 |  UTA
 176  Evan Mobley               =  -0.14      385  |   -0.25  193 |   +0.11  152 |   -1.82  188 |  CLE
 177  AJ Dybantsa               =  -0.14      619  |   -0.03  174 |   -0.11  171 |   -5.76  240 |  WAS
 178  Kevin Huerter             =  -0.15      571  |   -2.05  327 |   +1.90   21 |   +2.63  117 |  DET
 179  Charles Bassey            =  -0.16      324  |   -0.90  265 |   +0.74   78 |   -2.78  199 |  GSW
 180  De'Anthony Melton         =  -0.17      487  |   +0.95   76 |   -1.12  273 |   -2.19  195 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Bryce McGowens            =  -0.17      156  |   +0.75   99 |   -0.91  253 |   -4.63  226 |  NOP
 182  Keyonte George            =  -0.18      752  |   -0.36  210 |   +0.19  142 |   -6.18  247 |  UTA
 183  Ryan Kalkbrenner          =  -0.18      341  |   +1.03   68 |   -1.21  283 |   -5.23  234 |  CHA
 184  Kyle Filipowski           =  -0.20      168  |   -0.50  225 |   +0.30  129 |   -4.75  229 |  UTA
 185  Norman Powell             =  -0.21      384  |   -0.34  205 |   +0.13  149 |   -7.02  261 |  CHI
 186  Jamison Battle            =  -0.22      412  |   +0.39  129 |   -0.61  227 |   -1.16  179 |  TOR
 187  Dillon Brooks             =  -0.22      612  |   +0.08  163 |   -0.30  193 |   -4.76  230 |  PHX
 188  Andre Drummond            =  -0.23      246  |   -0.63  236 |   +0.40  113 |   +0.37  150 |  NYK
 189  Kentavious Caldwell-Pope  =  -0.24      575  |   +1.12   64 |   -1.36  296 |   +0.22  151 |  PHI
 190  Miles Bridges             =  -0.25      616  |   +0.06  167 |   -0.31  196 |   -4.05  218 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Jaylen Brown              =  -0.25      532  |   -0.91  267 |   +0.66   86 |   +2.04  127 |  PHI
 192  Dylan Cardwell            =  -0.25      207  |   -0.96  272 |   +0.71   83 |   -7.06  262 |  SAC
 193  Anthony Black             =  -0.27      511  |   +0.23  145 |   -0.50  214 |   -0.90  173 |  ORL
 194  Tre Jones                 =  -0.28      424  |   -1.35  297 |   +1.08   55 |   -3.38  208 |  CHI
 195  Ousmane Dieng             =  -0.28      205  |   +0.91   81 |   -1.20  281 |   -4.94  231 |  MIL
 196  OG Anunoby                =  -0.31      614  |   -0.07  177 |   -0.25  189 |   +1.81  130 |  NYK
 197  Ronald Holland II         =  -0.35      307  |   -1.06  279 |   +0.71   81 |   +2.83  115 |  DET
 198  Kenrich Williams          =  -0.38      476  |   -1.01  275 |   +0.63   89 |   +0.04  154 |  OKC
 199  Obi Toppin                =  -0.40      381  |   +0.45  124 |   -0.85  249 |   -2.33  196 |  IND
 200  Kyle Kuzma                =  -0.41      589  |   -0.99  274 |   +0.58   94 |   -7.36  265 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Jarred Vanderbilt         =  -0.42      187  |   -0.94  271 |   +0.53  100 |   +0.10  153 |  LAL
 202  CJ McCollum               =  -0.45      369  |   -0.30  201 |   -0.15  181 |   +2.00  128 |  ATL
 203  Zach Collins              =  -0.46      148  |   -0.15  188 |   -0.31  198 |   -8.74  280 |  CHI
 204  Karlo Matković            =  -0.46      320  |   -0.84  255 |   +0.38  117 |   -4.73  228 |  NOP
 205  Kyshawn George            =  -0.47      741  |   +0.69  104 |   -1.16  276 |   -5.09  232 |  WAS
 206  Dean Wade                 =  -0.49      401  |   +1.01   71 |   -1.51  303 |   +0.43  148 |  PHI
 207  Tidjane Salaün            =  -0.49      238  |   -0.29  200 |   -0.20  186 |   -7.22  264 |  CHA
 208  Hugo González             =  -0.50      321  |   -1.36  298 |   +0.85   68 |   +3.22  106 |  BOS
 209  Ja'Kobe Walter            =  -0.51      653  |   +0.83   90 |   -1.34  293 |   -1.99  193 |  TOR
 210  Jose Alvarado             =  -0.52      181  |   -0.86  259 |   +0.34  122 |   -3.65  213 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Alex Sarr                 =  -0.52      557  |   -0.81  251 |   +0.29  130 |   -5.43  237 |  WAS
 212  Egor Dëmin                =  -0.56      342  |   +0.80   94 |   -1.36  295 |   -5.19  233 |  BKN
 213  Micah Peavy               =  -0.56      292  |   -0.56  229 |   -0.00  164 |   -1.39  185 |  OKC
 214  Ziaire Williams           =  -0.57      427  |   +1.60   41 |   -2.16  321 |   +3.93   95 |  LAL
 215  Jarrett Allen             =  -0.58      533  |   +0.45  126 |   -1.02  264 |   -1.31  183 |  CLE
 216  Max Strus                 =  -0.59      370  |   -0.39  213 |   -0.20  185 |   -6.94  258 |  LAC
 217  Zaccharie Risacher        =  -0.60      530  |   -2.06  329 |   +1.46   36 |   -2.86  201 |  DAL
 218  Isaiah Collier            =  -0.61      249  |   -1.38  300 |   +0.77   75 |   -7.11  263 |  UTA
 219  Keaton Wagler             =  -0.63      447  |   -0.80  250 |   +0.18  144 |   -4.46  224 |  LAC
 220  Kris Dunn                 =  -0.65      529  |   -0.91  266 |   +0.26  137 |   -6.46  249 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jabari Walker             =  -0.65      310  |   -0.57  230 |   -0.08  169 |   -2.46  197 |  PHI
 222  Terrence Shannon Jr       =  -0.67      484  |   +0.64  108 |   -1.31  289 |   +4.03   94 |  MIN
 223  Marcus Sasser             =  -0.67      180  |   -0.23  191 |   -0.44  207 |   -6.94  259 |  DAL
 224  Michael Porter Jr.        =  -0.69      671  |   +0.38  130 |   -1.07  269 |   -5.88  242 |  BKN
 225  Jalen Brunson             =  -0.71      761  |   -0.03  175 |   -0.68  235 |   +0.73  141 |  NYK
 226  Draymond Green            =  -0.71      463  |   -2.66  333 |   +1.94   20 |   -4.21  220 |  GSW
 227  Bub Carrington            =  -0.72      293  |   +0.29  139 |   -1.00  260 |   -6.72  254 |  WAS
 228  Luguentz Dort             =  -0.73      538  |   +0.37  132 |   -1.11  271 |   -0.12  155 |  ATL
 229  Javon Small               =  -0.75      307  |   +1.54   47 |   -2.29  324 |   +1.79  131 |  MEM
 230  Cameron Boozer            =  -0.77      492  |   +1.21   60 |   -1.99  319 |   +4.10   93 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Isaiah Jackson            =  -0.78      332  |   +0.90   85 |   -1.67  310 |   -9.19  290 |  LAC
 232  Svi Mykhailiuk            =  -0.81      400  |   -0.52  226 |   -0.29  191 |   -6.25  248 |  UTA
 233  Jevon Carter              =  -0.81      223  |   -0.84  256 |   +0.03  161 |   -3.29  205 |  ORL
 234  Yves Missi                =  -0.85      241  |   -1.21  290 |   +0.36  118 |   -8.43  278 |  NOP
 235  Ivica Zubac               =  -0.86      425  |   +0.19  148 |   -1.05  267 |   -4.70  227 |  IND
 236  Jarace Walker             =  -0.91      335  |   -1.33  295 |   +0.41  110 |   -3.70  215 |  IND
 237  Tyler Herro               =  -0.93      667  |   +1.02   69 |   -1.95  316 |   -8.15  275 |  MIL
 238  Jordan McLaughlin         =  -0.93      167  |   -0.80  249 |   -0.13  177 |   -4.44  223 |  SAS
 239  P.J. Washington           =  -0.93      617  |   -0.26  194 |   -0.67  234 |   -3.31  206 |  DAL
 240  Dennis Schröder           =  -0.94      270  |   -1.02  276 |   +0.08  155 |   -9.17  289 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Trey Murphy III           =  -0.95      463  |   +0.25  142 |   -1.20  282 |   -6.79  256 |  NOP
 242  AJ Green                  =  -0.96      334  |   -0.45  222 |   -0.51  217 |   -8.57  279 |  MIL
 243  Buddy Hield               =  -0.99      383  |   -0.13  185 |   -0.86  250 |   -6.61  252 |  CHI
 244  RJ Barrett                =  -1.01      477  |   -0.78  247 |   -0.23  187 |   -4.09  219 |  TOR
 245  Trevon Brazile            =  -1.02      340  |   -0.85  257 |   -0.16  184 |   -6.06  245 |  DEN
 246  Jalen Johnson             =  -1.03      648  |   -1.28  293 |   +0.25  138 |   -0.62  170 |  ATL
 247  Jamal Shead               =  -1.04      491  |   -0.27  197 |   -0.77  241 |   -3.53  212 |  TOR
 248  Pelle Larsson             =  -1.06      504  |   -1.58  310 |   +0.52  101 |   -0.53  168 |  MIA
 249  Jalen Suggs               =  -1.08      346  |   -1.46  306 |   +0.38  115 |   -4.39  222 |  ORL
 250  Bones Hyland              =  -1.08      372  |   +0.48  121 |   -1.56  306 |   +1.73  132 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Miles McBride             =  -1.09      329  |   -0.33  204 |   -0.76  239 |   -1.54  187 |  NYK
 252  Tim Hardaway Jr.          =  -1.09      180  |   -0.14  187 |   -0.94  256 |   -5.83  241 |  MIA
 253  Jaylin Williams           =  -1.10      154  |   -0.09  181 |   -1.01  262 |   -8.76  281 |  OKC
 254  Malik Monk                =  -1.11      300  |   -0.60  233 |   -0.51  216 |  -12.64  313 |  SAC
 255  Trae Young                =  -1.14      749  |   -0.70  242 |   -0.43  206 |   -6.72  255 |  WAS
 256  Mikal Bridges             =  -1.15      621  |   -1.80  320 |   +0.65   87 |   -0.30  164 |  NYK
 257  Moussa Diabaté            =  -1.17      519  |   -1.94  325 |   +0.78   73 |   -8.19  276 |  CHA
 258  Daeqwon Plowden           =  -1.19      151  |   -0.62  234 |   -0.57  222 |  -15.53  323 |  SAC
 259  Brandon Miller            =  -1.19      568  |   -0.19  189 |   -1.00  259 |   -7.79  270 |  CHA
 260  Jaime Jaquez Jr.          =  -1.20      576  |   -0.45  220 |   -0.75  237 |   -9.03  286 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Carter Bryant             =  -1.20      305  |   -0.04  176 |   -1.16  278 |   -0.23  160 |  SAS
 262  Brayden Burries           =  -1.21      536  |   -0.59  232 |   -0.61  228 |   -9.33  291 |  MIL
 263  Bogdan Bogdanović         =  -1.21      254  |   +0.65  107 |   -1.86  315 |   -0.26  163 |  HOU
 264  Oso Ighodaro              =  -1.27      454  |   -1.21  288 |   -0.07  167 |   -6.01  244 |  PHX
 265  LJ Cryer                  =  -1.28      160  |   +0.03  169 |   -1.31  290 |  -11.57  306 |  GSW
 266  Walter Clayton Jr.        =  -1.28      364  |   -0.12  183 |   -1.16  277 |   -3.75  216 |  DAL
 267  Naz Reid                  =  -1.28      639  |   -1.32  294 |   +0.04  160 |   -7.90  272 |  CHA
 268  Zach LaVine               =  -1.30      527  |   -0.38  212 |   -0.92  254 |  -13.73  320 |  SAC
 269  Adem Bona                 =  -1.32      237  |   -1.17  286 |   -0.16  182 |   -8.22  277 |  PHI
 270  Caleb Wilson              =  -1.35      307  |   -0.02  173 |   -1.32  291 |  -11.95  307 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Rui Hachimura             =  -1.35      547  |   -0.12  184 |   -1.23  285 |   -8.92  282 |  LAC
 272  Sion James                =  -1.35      518  |   -1.85  322 |   +0.49  105 |   -7.94  273 |  CHA
 273  Chaney Johnson            =  -1.36      238  |   -2.44  331 |   +1.07   56 |  -12.69  314 |  BKN
 274  Saddiq Bey                =  -1.41      699  |   +0.96   74 |   -2.36  326 |   -6.61  253 |  NOP
 275  Noah Clowney              =  -1.43      463  |   +0.35  135 |   -1.79  313 |   -9.04  287 |  BKN
 276  Brice Sensabaugh          =  -1.45      453  |   -0.83  254 |   -0.62  229 |   -8.99  284 |  UTA
 277  Leaky Black               =  -1.48      297  |   -1.74  318 |   +0.26  136 |  -13.32  317 |  SAC
 278  Darryn Peterson           =  -1.55      718  |   -0.92  268 |   -0.63  230 |   -9.00  285 |  UTA
 279  Royce O'Neale             =  -1.55      350  |   -1.26  291 |   -0.29  192 |  -10.47  298 |  CHA
 280  Tre Johnson               =  -1.56      393  |   -0.63  235 |   -0.93  255 |   -9.39  292 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Jase Richardson           =  -1.56      249  |   -1.45  305 |   -0.11  172 |   -7.69  269 |  ORL
 282  Deandre Ayton             =  -1.56      271  |   -0.73  244 |   -0.83  248 |  -11.97  308 |  WAS
 283  Mikel Brown Jr.           =  -1.61      415  |   -1.11  283 |   -0.50  215 |  -10.53  299 |  BKN
 284  Julius Randle             =  -1.62      706  |   +0.84   89 |   -2.45  327 |   -7.64  268 |  BKN
 285  Isaiah Stewart            =  -1.63      336  |   -1.70  317 |   +0.07  158 |   -1.90  191 |  MEM
 286  De'Andre Hunter           =  -1.67      648  |   -0.92  269 |   -0.76  238 |  -12.57  311 |  SAC
 287  John Collins              =  -1.69      566  |   -1.13  285 |   -0.57  221 |   -1.17  180 |  DET
 288  Nolan Traore              =  -1.70      312  |   +0.26  141 |   -1.96  317 |  -10.77  302 |  BKN
 289  Domantas Sabonis          =  -1.73      649  |   -0.46  223 |   -1.27  287 |  -13.51  319 |  SAC
 290  Josh Giddey               =  -1.77      571  |   +0.80   93 |   -2.58  328 |   -9.86  294 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Isaac Okoro               =  -1.79      518  |   -1.20  287 |   -0.58  224 |   -9.82  293 |  CHI
 292  Harrison Barnes           =  -1.81      294  |   -1.69  316 |   -0.12  173 |   -1.14  178 |  SAS
 293  Jordan Poole              =  -1.82      381  |   -0.36  209 |   -1.45  301 |  -10.06  296 |  NOP
 294  Moritz Wagner             =  -1.85      290  |   -1.03  277 |   -0.82  247 |  -12.81  315 |  BKN
 295  Aaron Nesmith             =  -1.94      535  |   -1.44  304 |   -0.50  213 |   -6.96  260 |  IND
 296  Payton Pritchard          =  -2.02      646  |   -1.42  303 |   -0.60  226 |   +1.52  136 |  BOS
 297  Mitchell Robinson         =  -2.05      305  |   -1.27  292 |   -0.79  242 |   -2.86  200 |  BOS
 298  Jared McCain              =  -2.06      614  |   -0.73  243 |   -1.33  292 |   -3.29  204 |  OKC
 299  Nate Ament                =  -2.07      382  |   +0.17  149 |   -2.25  322 |  -12.61  312 |  MIL
 300  Derik Queen               =  -2.08      507  |   -0.87  261 |   -1.22  284 |   -9.17  288 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Khris Middleton           =  -2.09      210  |   -0.42  216 |   -1.67  311 |  -15.79  326 |  WAS
 302  Nikola Vučević            =  -2.14      220  |   -0.86  258 |   -1.28  288 |  -11.03  305 |  ORL
 303  Quinten Post              =  -2.14      161  |   +0.15  153 |   -2.30  325 |  -10.63  300 |  MEM
 304  Jaxson Hayes              =  -2.16      448  |   -2.54  332 |   +0.38  116 |  -13.28  316 |  UTA
 305  Collin Sexton             =  -2.20      375  |   -1.13  284 |   -1.07  268 |   -3.40  210 |  LAL
 306  Keegan Murray             =  -2.21      436  |   -0.87  260 |   -1.34  294 |  -14.19  321 |  SAC
 307  Spencer Jones             =  -2.22      195  |   -1.04  278 |   -1.18  280 |  -19.49  332 |  DEN
 308  Will Riley                =  -2.24      166  |   -1.07  280 |   -1.17  279 |  -21.10  334 |  WAS
 309  Kingston Flemings         =  -2.24      417  |   -0.88  262 |   -1.36  297 |   -5.49  239 |  ATL
 310  Marvin Bagley III         =  -2.25      244  |   -0.75  245 |   -1.50  302 |  -16.02  329 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Dejounte Murray           =  -2.26      283  |   -0.43  219 |   -1.84  314 |  -12.55  309 |  NOP
 312  Devin Booker              =  -2.27      731  |   -0.69  239 |   -1.59  307 |   -6.86  257 |  PHX
 313  Myles Turner              =  -2.27      497  |   -1.87  323 |   -0.41  205 |  -12.56  310 |  MIL
 314  Matas Buzelis             =  -2.28      604  |   +0.59  110 |   -2.87  334 |  -10.09  297 |  CHI
 315  Bilal Coulibaly           =  -2.28      518  |   -1.76  319 |   -0.52  218 |   -9.87  295 |  WAS
 316  Bennedict Mathurin        =  -2.32      189  |   -1.63  315 |   -0.70  236 |  -15.93  327 |  NOP
 317  Grayson Allen             =  -2.36      432  |   -1.60  312 |   -0.76  240 |  -10.93  303 |  CHA
 318  Mario Hezonja             =  -2.37      382  |   -0.70  241 |   -1.67  309 |   -7.61  266 |  CLE
 319  Precious Achiuwa          =  -2.43      409  |   -1.42  302 |   -1.02  263 |  -16.47  330 |  SAC
 320  Darius Acuff Jr.          =  -2.44      771  |   -1.07  281 |   -1.36  298 |  -13.43  318 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Leonard Miller            =  -2.45      177  |   -1.40  301 |   -1.05  266 |  -20.14  333 |  CHI
 322  Lauri Markkanen           =  -2.47      247  |   -1.21  289 |   -1.26  286 |  -17.96  331 |  UTA
 323  Andrew Wiggins            =  -2.68      531  |   +0.07  165 |   -2.75  331 |   -4.46  225 |  MIA
 324  Naji Marshall             =  -2.69      437  |   -2.06  328 |   -0.64  231 |   -8.93  283 |  DAL
 325  Jeremiah Fears            =  -2.74      721  |   -0.68  238 |   -2.06  320 |   -7.81  271 |  NOP
 326  Jalen Green               =  -2.80      547  |   -0.54  228 |   -2.25  323 |  -10.99  304 |  PHX
 327  Kasparas Jakučionis       =  -2.88      316  |   -1.51  307 |   -1.37  299 |  -15.95  328 |  MIL
 328  Jamal Cain                =  -2.99      234  |   -2.20  330 |   -0.79  244 |  -15.78  325 |  ORL
 329  Nique Clifford            =  -3.00      238  |   -1.61  313 |   -1.39  300 |  -15.54  324 |  OKC
 330  Darius Garland            =  -3.23      678  |   -0.36  207 |   -2.87  333 |  -10.76  301 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 05
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  DeMar DeRozan             =  -3.27      385  |   -1.63  314 |   -1.64  308 |  -14.23  322 |  DEN
 332  Yaxel Lendeborg           =  -3.34      672  |   -0.42  218 |   -2.92  335 |   -8.09  274 |  GSW
 333  Luke Kornet               =  -3.49      361  |   -0.76  246 |   -2.73  330 |   -7.63  267 |  SAS
 334  Tyus Jones                =  -3.51      180  |   -1.97  326 |   -1.53  305 |  -28.66  335 |  DEN
 335  Sidy Cissoko              =  -3.52      586  |   -3.28  334 |   -0.24  188 |   -4.30  221 |  POR
```
