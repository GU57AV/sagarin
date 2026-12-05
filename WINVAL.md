# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-04. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 04 Friday, 326 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 147+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.6 points
per 48 minutes; pace = 98.0 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.94      687  |   +2.89    2 |   +4.05    1 |  +23.49    1 |  SAS
   2  Alex Caruso               =  +4.90      333  |   +1.49   50 |   +3.42    6 |  +18.31    4 |  OKC
   3  Landry Shamet             =  +4.26      610  |   +1.92   26 |   +2.34   12 |  +11.69   23 |  NYK
   4  De'Aaron Fox              =  +4.18      621  |   +2.19   16 |   +1.98   17 |  +18.55    3 |  SAS
   5  Dylan Harper              =  +4.01      592  |   +2.18   17 |   +1.83   21 |  +18.01    5 |  SAS
   6  Neemias Queta             =  +3.88      496  |   +0.87   89 |   +3.01    8 |  +17.40    6 |  BOS
   7  Luka Dončić               =  +3.66      728  |   +2.48    8 |   +1.18   52 |  +11.75   21 |  LAL
   8  Cam Spencer               =  +3.64      544  |   +2.15   20 |   +1.49   35 |  +12.81   13 |  MEM
   9  Stephen Curry             =  +3.58      265  |   +0.32  136 |   +3.26    7 |  +12.88   12 |  GSW
  10  Zach Edey                 =  +3.53      339  |   -0.36  205 |   +3.89    2 |  +15.72    7 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Dyson Daniels             =  +3.30      713  |   -0.30  198 |   +3.60    5 |   +7.71   59 |  ATL
  12  Deni Avdija               =  +3.25      645  |   +2.72    3 |   +0.53   98 |  +11.07   30 |  POR
  13  Karl-Anthony Towns        =  +3.24      652  |   +2.28   13 |   +0.96   61 |   +8.66   51 |  NYK
  14  Ayo Dosunmu               =  +3.19      745  |   -0.49  223 |   +3.68    4 |  +12.15   19 |  MIN
  15  Kevin Durant              =  +3.17      733  |   +2.57    7 |   +0.60   89 |  +12.14   20 |  HOU
  16  Donovan Clingan           =  +3.12      600  |   +1.62   38 |   +1.49   34 |  +10.82   31 |  POR
  17  Sam Hauser                =  +3.08      465  |   +1.77   31 |   +1.31   48 |  +14.73    8 |  BOS
  18  Jaden McDaniels           =  +3.02      774  |   +1.04   68 |   +1.98   18 |  +11.72   22 |  MIN
  19  Cooper Flagg              =  +3.01      720  |   +1.02   72 |   +1.99   16 |   +4.48   89 |  DAL
  20  Derrick White             =  +2.93      624  |   +1.81   30 |   +1.13   54 |  +12.18   18 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Walker Kessler            =  +2.88      663  |   +2.42    9 |   +0.46  105 |  +10.69   32 |  LAL
  22  Paul Reed                 =  +2.87      518  |   +1.34   55 |   +1.53   33 |  +11.39   26 |  DET
  23  Austin Reaves             =  +2.87      574  |   +2.58    6 |   +0.29  130 |  +10.64   33 |  LAL
  24  Jabari Smith Jr.          =  +2.86      711  |   +2.03   24 |   +0.83   70 |  +11.67   24 |  HOU
  25  Luke Kennard              =  +2.76      347  |   +2.15   18 |   +0.60   90 |  +11.34   27 |  PHX
  26  Fred VanVleet             =  +2.68      541  |   +2.38   10 |   +0.30  125 |  +13.15   10 |  HOU
  27  Corey Kispert             =  +2.62      205  |   +0.92   81 |   +1.71   25 |  +19.70    2 |  ATL
  28  Allen Graves              =  +2.57      409  |   +2.12   22 |   +0.45  106 |   +7.77   58 |  TOR
  29  Daniss Jenkins            =  +2.56      652  |   +0.91   82 |   +1.65   28 |   +8.46   53 |  DET
  30  Damian Lillard            =  +2.44      540  |   +1.21   59 |   +1.23   51 |   +9.32   44 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Patrick Williams          =  +2.40      276  |   +0.80   94 |   +1.59   30 |   +9.19   45 |  CHI
  32  Jayson Tatum              =  +2.37      692  |   +0.62  110 |   +1.75   24 |   +9.92   40 |  BOS
  33  Ryan Dunn                 =  +2.37      311  |   +0.79   99 |   +1.58   31 |  +10.33   35 |  PHX
  34  Paul George               =  +2.36      543  |   +1.69   35 |   +0.67   83 |  +12.89   11 |  BOS
  35  Jonathan Kuminga          =  +2.35      696  |   +0.92   80 |   +1.44   39 |  +11.33   28 |  MIN
  36  VJ Edgecombe              =  +2.31      784  |   +1.54   46 |   +0.77   75 |   +5.46   82 |  PHI
  37  Alperen Sengun            =  +2.29      664  |   +1.92   27 |   +0.37  115 |  +11.08   29 |  HOU
  38  Ausar Thompson            =  +2.24      594  |   +1.09   65 |   +1.15   53 |   +8.35   54 |  DET
  39  Cedric Coward             =  +2.15      637  |   +2.36   11 |   -0.21  187 |   +8.26   55 |  MEM
  40  Jamal Murray              =  +2.15      696  |   +1.88   28 |   +0.27  132 |   +6.20   74 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Cameron Johnson           =  +1.99      504  |   +2.10   23 |   -0.11  175 |   +6.03   75 |  DEN
  42  Jordan Goodwin            =  +1.96      354  |   +1.88   29 |   +0.08  156 |   +9.01   46 |  PHX
  43  LaMelo Ball               =  +1.94      542  |   -0.08  178 |   +2.02   13 |  +12.34   17 |  MIN
  44  Christian Braun           =  +1.90      634  |   +1.49   49 |   +0.41  109 |   +6.51   69 |  DEN
  45  Joel Embiid               =  +1.90      546  |   +0.14  155 |   +1.76   23 |   +7.04   63 |  PHI
  46  Giannis Antetokounmpo     =  +1.87      649  |   +1.55   45 |   +0.32  123 |   +4.72   87 |  MIA
  47  Ajay Mitchell             =  +1.87      578  |   +0.55  113 |   +1.31   47 |   +4.74   86 |  OKC
  48  Joan Beringer             =  +1.85      415  |   +2.31   12 |   -0.46  209 |  +10.26   36 |  MIN
  49  Franz Wagner              =  +1.77      725  |   +1.17   62 |   +0.60   91 |   +2.36  120 |  ORL
  50  Goga Bitadze              =  +1.74      273  |   +0.97   76 |   +0.77   74 |   +7.47   60 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Trey Lyles                =  +1.69      450  |   +1.58   43 |   +0.11  153 |  +10.12   38 |  MIN
  52  Zion Williamson           =  +1.68      663  |   +2.70    4 |   -1.02  262 |   -0.21  159 |  NOP
  53  Kyrie Irving              =  +1.65      560  |   +1.48   51 |   +0.17  143 |   +2.85  116 |  DAL
  54  Devin Vassell             =  +1.63      681  |   +0.15  152 |   +1.48   36 |  +12.44   15 |  SAS
  55  Stephon Castle            =  +1.62      709  |   +1.50   48 |   +0.12  148 |  +12.43   16 |  SAS
  56  Taylor Hendricks          =  +1.61      317  |   +1.58   44 |   +0.03  162 |  +10.06   39 |  MEM
  57  Klay Thompson             =  +1.60      499  |   +2.24   14 |   -0.64  229 |   +5.83   78 |  MIA
  58  Duncan Robinson           =  +1.54      415  |   +1.18   61 |   +0.36  117 |   +8.59   52 |  DET
  59  Jakob Poeltl              =  +1.53      483  |   +1.24   58 |   +0.30  127 |   +3.72   97 |  TOR
  60  Aaron Wiggins             =  +1.52      562  |   +0.12  158 |   +1.41   42 |   +5.83   77 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Quentin Grimes            =  +1.43      570  |   -0.26  193 |   +1.69   26 |   +8.68   50 |  LAL
  62  Josh Green                =  +1.43      397  |   +0.71  103 |   +0.72   78 |   -0.73  171 |  UTA
  63  Daniel Gafford            =  +1.41      510  |   +2.24   15 |   -0.83  246 |   +3.09  109 |  DAL
  64  Zuby Ejiofor              =  +1.35      222  |   -0.10  181 |   +1.45   38 |  +12.62   14 |  ATL
  65  Toumani Camara            =  +1.34      675  |   +0.73  101 |   +0.61   87 |   +7.46   61 |  POR
  66  Jrue Holiday              =  +1.33      618  |   +1.93   25 |   -0.59  223 |   +6.22   73 |  POR
  67  Herbert Jones             =  +1.32      535  |   -1.56  307 |   +2.88    9 |   -0.25  162 |  NOP
  68  Bobby Portis Jr.          =  +1.31      397  |   +0.07  163 |   +1.25   50 |   +4.51   88 |  MIA
  69  Davion Mitchell           =  +1.30      754  |   +1.69   36 |   -0.38  203 |   +3.33  104 |  MIA
  70  Jaylen Clark              =  +1.28      163  |   +0.38  131 |   +0.90   66 |  +14.57    9 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Jerami Grant              =  +1.23      332  |   +1.62   40 |   -0.39  204 |   +9.54   42 |  MEM
  72  Olivier-Maxence Prosper   =  +1.20      202  |   +0.98   75 |   +0.23  138 |  +11.50   25 |  MEM
  73  Jordan Hawkins            =  +1.19      188  |   +0.95   79 |   +0.24  136 |   +6.36   71 |  CHI
  74  Shai Gilgeous-Alexander   =  +1.17      718  |   +2.13   21 |   -0.96  257 |   +3.25  105 |  OKC
  75  Reed Sheppard             =  +1.14      372  |   +1.40   53 |   -0.26  191 |  +10.18   37 |  HOU
  76  Marcus Smart              =  +1.12      349  |   -0.27  194 |   +1.39   44 |  +10.45   34 |  HOU
  77  Aaron Gordon              =  +1.11      546  |   +0.91   83 |   +0.20  140 |   +5.67   80 |  DEN
  78  Andrew Nembhard           =  +1.11      589  |   +1.45   52 |   -0.34  200 |   +0.71  140 |  IND
  79  Isaiah Joe                =  +1.09      258  |   +1.00   73 |   +0.09  155 |   +8.99   47 |  DET
  80  Keldon Johnson            =  +1.08      566  |   +0.15  153 |   +0.93   65 |   +8.94   49 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Georges Niang             =  +1.07      377  |   -0.36  204 |   +1.43   40 |   +3.41  101 |  GSW
  82  Trendon Watford           =  +1.05      189  |   -0.95  268 |   +1.99   14 |   +1.72  131 |  NOP
  83  Onyeka Okongwu            =  +1.03      678  |   +0.85   90 |   +0.18  141 |   +3.40  102 |  ATL
  84  Gradey Dick               =  +1.03      255  |   +0.24  143 |   +0.79   72 |   +3.09  110 |  LAC
  85  Brandon Ingram            =  +1.00      149  |   +0.03  169 |   +0.97   60 |   +2.19  122 |  LAC
  86  Noa Essengue              =  +0.92      263  |   +0.61  111 |   +0.31  124 |   +2.13  123 |  CHI
  87  Ryan Rollins              =  +0.91      535  |   -0.41  214 |   +1.32   46 |   -3.40  208 |  MIL
  88  Javonte Green             =  +0.89      402  |   -0.38  209 |   +1.27   49 |   +6.98   65 |  DET
  89  Collin Gillespie          =  +0.87      524  |   +0.30  137 |   +0.57   94 |   +3.21  106 |  PHX
  90  Bennett Stirtz            =  +0.85      433  |   +0.16  150 |   +0.69   81 |   +3.62   99 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Scoot Henderson           =  +0.84      544  |   -0.76  245 |   +1.60   29 |   +5.79   79 |  POR
  92  Day'Ron Sharpe            =  +0.82      519  |   +1.27   56 |   -0.45  208 |   -2.63  197 |  BKN
  93  Alijah Martin             =  +0.80      240  |   -0.07  177 |   +0.87   68 |   +2.91  114 |  TOR
  94  LeBron James              =  +0.79      590  |   +0.45  125 |   +0.35  120 |   +3.62   98 |  PHI
  95  Tyrese Haliburton         =  +0.79      148  |   +0.52  117 |   +0.27  131 |   +7.41   62 |  IND
  96  Emanuel Sharp             =  +0.78      374  |   +0.10  160 |   +0.68   82 |   -5.38  234 |  SAC
  97  Baylor Scheierman         =  +0.77      409  |   -1.01  274 |   +1.78   22 |   +6.81   66 |  BOS
  98  Tristan da Silva          =  +0.75      534  |   +1.35   54 |   -0.60  224 |   +0.55  144 |  ORL
  99  Gary Payton II            =  +0.75      268  |   -0.68  237 |   +1.43   41 |   +3.35  103 |  GSW
 100  Bam Adebayo               =  +0.74      703  |   +1.61   41 |   -0.86  250 |   +2.66  117 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Rudy Gobert               =  +0.74      620  |   -1.61  311 |   +2.35   11 |   +9.32   43 |  MIN
 102  Luka Garza                =  +0.74      282  |   +0.80   96 |   -0.06  168 |   +7.02   64 |  BOS
 103  Nic Claxton               =  +0.70      228  |   -0.32  200 |   +1.02   57 |   +4.13   90 |  CHI
 104  Jaylon Tyson              =  +0.67      316  |   +0.52  118 |   +0.15  144 |   +2.12  125 |  CLE
 105  Tyler Kolek               =  +0.67      233  |   +0.72  102 |   -0.05  167 |   +7.97   56 |  NYK
 106  Isaiah Hartenstein        =  +0.67      578  |   +0.79   98 |   -0.12  178 |   +1.95  128 |  OKC
 107  Jalen Slawson             =  +0.67      276  |   +0.27  139 |   +0.40  110 |   +1.56  133 |  IND
 108  Jaylen Wells              =  +0.67      603  |   -1.33  293 |   +1.99   15 |   +5.08   83 |  MEM
 109  Tyrese Proctor            =  +0.65      423  |   +1.76   32 |   -1.11  271 |   +1.44  134 |  CLE
 110  Santi Aldama              =  +0.65      182  |   +1.00   74 |   -0.35  202 |   +3.12  108 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Nickeil Alexander-Walker  =  +0.61      690  |   +0.13  156 |   +0.47  104 |   +2.28  121 |  ATL
 112  Brandin Podziemski        =  +0.61      623  |   +0.11  159 |   +0.50  102 |   -1.14  177 |  GSW
 113  Ja Morant                 =  +0.59      187  |   +1.25   57 |   -0.67  232 |   +9.83   41 |  POR
 114  Tari Eason                =  +0.59      523  |   -0.36  206 |   +0.95   63 |   +7.91   57 |  HOU
 115  Josh Dix                  =  +0.58      173  |   +0.23  145 |   +0.35  118 |   +3.52  100 |  OKC
 116  Nikola Jović              =  +0.58      147  |   +0.23  144 |   +0.35  119 |   +5.05   84 |  MIA
 117  Julian Champagnie         =  +0.54      660  |   +1.62   39 |   -1.08  268 |   +8.98   48 |  SAS
 118  Sandro Mamukelashvili     =  +0.53      480  |   +0.88   87 |   -0.35  201 |   +5.58   81 |  LAL
 119  Nikola Jokić              =  +0.49      740  |   +0.05  167 |   +0.44  107 |   +2.60  118 |  DEN
 120  Anthony Davis             =  +0.49      656  |   +1.08   66 |   -0.59  222 |   -3.14  202 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Brook Lopez               =  +0.49      508  |   -0.83  251 |   +1.32   45 |   -3.12  201 |  LAC
 122  Kris Murray               =  +0.48      319  |   -2.00  325 |   +2.48   10 |   +5.97   76 |  MEM
 123  Braden Smith              =  +0.48      224  |   -0.54  226 |   +1.01   58 |   -1.19  181 |  IND
 124  Grant Williams            =  +0.47      149  |   +0.47  122 |   +0.01  165 |   -0.50  167 |  CHA
 125  Desmond Bane              =  +0.47      655  |   +0.46  124 |   +0.01  164 |   +0.49  146 |  ORL
 126  James Harden              =  +0.44      675  |   +0.16  151 |   +0.29  129 |   -0.25  161 |  CLE
 127  Thomas Bryant             =  +0.44      232  |   +0.54  116 |   -0.10  172 |   +2.13  124 |  CLE
 128  Sam Merrill               =  +0.43      377  |   +0.39  128 |   +0.04  160 |   +0.98  137 |  CLE
 129  Myron Gardner             =  +0.41      151  |   +0.55  114 |   -0.15  180 |   +3.86   96 |  MIA
 130  Robert Williams III       =  +0.41      265  |   +1.65   37 |   -1.24  284 |   +3.89   95 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Immanuel Quickley         =  +0.38      585  |   +0.14  154 |   +0.24  137 |   +0.56  143 |  TOR
 132  Kobe Sanders              =  +0.38      385  |   +0.69  106 |   -0.31  199 |   -2.02  193 |  LAC
 133  Al Horford                =  +0.36      303  |   -3.46  334 |   +3.82    3 |   -0.16  157 |  GSW
 134  Scottie Barnes            =  +0.34      524  |   -0.19  188 |   +0.54   96 |   +0.42  148 |  TOR
 135  Matisse Thybulle          =  +0.32      525  |   +0.48  121 |   -0.16  185 |   +6.79   67 |  LAL
 136  Ryan Conwell              =  +0.28      367  |   +0.21  146 |   +0.07  158 |   +2.91  113 |  MIA
 137  Aday Mara                 =  +0.25      380  |   +0.36  134 |   -0.11  176 |   +2.46  119 |  OKC
 138  Mo Bamba                  =  +0.25      327  |   +0.10  161 |   +0.15  145 |   -3.65  213 |  UTA
 139  Christian Anderson        =  +0.24      310  |   -0.30  197 |   +0.54   95 |   -3.34  206 |  CHA
 140  Brandon Williams          =  +0.23      220  |   +3.04    1 |   -2.82  331 |   +0.53  145 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Larry Nance Jr.           =  +0.21      257  |   -1.37  298 |   +1.58   32 |   +0.17  152 |  IND
 142  Danny Wolf                =  +0.19      372  |   +0.66  107 |   -0.47  210 |   -3.94  216 |  BKN
 143  Ace Bailey                =  +0.19      707  |   +0.07  165 |   +0.12  149 |   -5.97  242 |  UTA
 144  Gui Santos                =  +0.17      343  |   +2.15   19 |   -1.98  318 |   -0.91  174 |  GSW
 145  Donovan Mitchell          =  +0.16      705  |   +1.69   34 |   -1.53  303 |   -0.37  165 |  CLE
 146  Keon Ellis                =  +0.16      394  |   -0.45  220 |   +0.61   88 |   -3.52  210 |  BKN
 147  Wendell Carter Jr.        =  +0.15      651  |   -0.39  210 |   +0.53   97 |   -0.50  166 |  ORL
 148  Pascal Siakam             =  +0.11      672  |   -0.39  211 |   +0.51  101 |   -1.43  185 |  IND
 149  Max Christie              =  +0.10      332  |   -0.00  170 |   +0.11  152 |   -0.83  172 |  DAL
 150  Will Richard              =  +0.08      374  |   +0.37  133 |   -0.29  194 |   -1.88  190 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Ty Jerome                 =  +0.05      527  |   -0.09  179 |   +0.14  146 |   +3.07  111 |  MEM
 152  Josh Hart                 =  +0.05      533  |   -1.34  295 |   +1.39   43 |   +1.16  135 |  NYK
 153  Jalen Smith               =  +0.03      466  |   +1.07   67 |   -1.04  264 |   -6.54  250 |  CHI
 154  Peyton Watson             =  +0.03      498  |   -0.80  247 |   +0.83   71 |   -0.17  158 |  CLE
 155  Collin Murray-Boyles      =  +0.02      431  |   +0.81   93 |   -0.80  243 |   -0.96  175 |  TOR
 156  Cade Cunningham           =  +0.01      524  |   +0.55  115 |   -0.54  219 |   +2.87  115 |  DET
 157  Kel'el Ware               =  +0.00      475  |   +0.50  120 |   -0.49  211 |   -5.44  237 |  MIL
 158  Kelly Oubre Jr.           =  -0.01      505  |   +0.51  119 |   -0.52  217 |   -1.32  183 |  IND
 159  GG Jackson                =  -0.01      180  |   +2.65    5 |   -2.66  328 |   +6.32   72 |  MEM
 160  Craig Porter Jr.          =  -0.02      164  |   -0.15  187 |   +0.13  147 |   -0.56  169 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Quenton Jackson           =  -0.02      441  |   -0.59  231 |   +0.57   93 |   -1.17  180 |  IND
 162  Coby White                =  -0.02      307  |   +1.14   63 |   -1.16  274 |   -5.41  235 |  CHA
 163  Meleek Thomas             =  -0.03      433  |   +1.71   33 |   -1.74  311 |   -0.15  156 |  CLE
 164  Tyrese Maxey              =  -0.03      816  |   +0.13  157 |   -0.16  184 |   +1.65  132 |  PHI
 165  Caleb Martin              =  -0.04      330  |   +0.87   88 |   -0.91  253 |   +0.96  138 |  DAL
 166  Jake LaRavia              =  -0.04      544  |   -0.89  262 |   +0.86   69 |   +4.99   85 |  LAL
 167  Khaman Maluach            =  -0.04      394  |   +0.89   86 |   -0.94  255 |   -0.98  176 |  PHX
 168  Jordan Walsh              =  -0.06      292  |   -1.01  272 |   +0.95   62 |   +6.50   70 |  BOS
 169  Anfernee Simons           =  -0.08      526  |   -0.01  171 |   -0.07  170 |   +0.66  141 |  PHI
 170  Kevin Huerter             =  -0.09      540  |   -2.07  328 |   +1.98   19 |   +3.20  107 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Morez Johnson Jr.         =  -0.10      374  |   -1.08  280 |   +0.98   59 |   -1.94  191 |  DAL
 172  Jay Huff                  =  -0.10      261  |   -0.43  215 |   +0.33  122 |   -1.84  188 |  IND
 173  Amen Thompson             =  -0.10      688  |   +0.69  104 |   -0.79  242 |   +6.65   68 |  HOU
 174  Derrick Jones Jr.         =  -0.11      561  |   -0.98  270 |   +0.87   67 |   -6.49  249 |  LAC
 175  Josh Okogie               =  -0.13      394  |   -1.82  320 |   +1.69   27 |   -6.07  245 |  UTA
 176  AJ Dybantsa               =  -0.14      619  |   -0.02  172 |   -0.12  177 |   -5.76  239 |  WAS
 177  Evan Mobley               =  -0.14      385  |   -0.25  191 |   +0.11  150 |   -1.82  187 |  CLE
 178  Bryce McGowens            =  -0.16      156  |   +0.75  100 |   -0.91  252 |   -4.63  224 |  NOP
 179  Keyonte George            =  -0.16      752  |   -0.37  208 |   +0.21  139 |   -6.18  246 |  UTA
 180  De'Anthony Melton         =  -0.16      487  |   +0.95   78 |   -1.11  272 |   -2.19  194 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Charles Bassey            =  -0.16      324  |   -0.90  263 |   +0.74   77 |   -2.78  198 |  GSW
 182  Ryan Kalkbrenner          =  -0.20      341  |   +1.03   69 |   -1.22  282 |   -5.23  233 |  CHA
 183  Kyle Filipowski           =  -0.20      168  |   -0.50  224 |   +0.30  126 |   -4.75  227 |  UTA
 184  Dillon Brooks             =  -0.22      612  |   +0.07  162 |   -0.29  192 |   -4.76  228 |  PHX
 185  Hugo González             =  -0.22      314  |   -1.16  285 |   +0.94   64 |   +4.06   92 |  BOS
 186  Norman Powell             =  -0.22      384  |   -0.34  202 |   +0.11  151 |   -7.02  260 |  CHI
 187  Jamison Battle            =  -0.23      412  |   +0.39  130 |   -0.61  227 |   -1.17  179 |  TOR
 188  Andre Drummond            =  -0.23      246  |   -0.63  235 |   +0.40  111 |   +0.37  149 |  NYK
 189  Jaylen Brown              =  -0.24      532  |   -0.89  261 |   +0.65   84 |   +2.04  126 |  PHI
 190  Miles Bridges             =  -0.24      616  |   +0.06  166 |   -0.30  196 |   -4.05  217 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Kentavious Caldwell-Pope  =  -0.24      575  |   +1.12   64 |   -1.36  296 |   +0.22  151 |  PHI
 192  Anthony Black             =  -0.26      511  |   +0.24  142 |   -0.50  213 |   -0.90  173 |  ORL
 193  Dylan Cardwell            =  -0.26      207  |   -0.97  269 |   +0.70   79 |   -7.06  261 |  SAC
 194  Tre Jones                 =  -0.29      424  |   -1.36  297 |   +1.07   55 |   -3.38  207 |  CHI
 195  Ousmane Dieng             =  -0.29      205  |   +0.91   84 |   -1.20  280 |   -4.94  229 |  MIL
 196  OG Anunoby                =  -0.32      614  |   -0.06  176 |   -0.25  190 |   +1.81  129 |  NYK
 197  Kenrich Williams          =  -0.36      476  |   -1.01  273 |   +0.64   86 |   +0.04  154 |  OKC
 198  Obi Toppin                =  -0.40      381  |   +0.45  126 |   -0.85  248 |   -2.33  195 |  IND
 199  Ronald Holland II         =  -0.41      293  |   -1.10  282 |   +0.70   80 |   +2.93  112 |  DET
 200  Kyle Kuzma                =  -0.42      589  |   -0.99  271 |   +0.57   92 |   -7.36  264 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Jarred Vanderbilt         =  -0.42      187  |   -0.94  267 |   +0.52  100 |   +0.10  153 |  LAL
 202  CJ McCollum               =  -0.45      369  |   -0.31  199 |   -0.15  181 |   +2.00  127 |  ATL
 203  Zach Collins              =  -0.45      148  |   -0.15  186 |   -0.31  198 |   -8.74  279 |  CHI
 204  Kyshawn George            =  -0.47      741  |   +0.69  105 |   -1.16  273 |   -5.09  231 |  WAS
 205  Karlo Matković            =  -0.47      320  |   -0.85  255 |   +0.38  114 |   -4.73  226 |  NOP
 206  Dean Wade                 =  -0.50      401  |   +1.02   71 |   -1.52  302 |   +0.43  147 |  PHI
 207  Tidjane Salaün            =  -0.50      238  |   -0.29  196 |   -0.21  188 |   -7.22  263 |  CHA
 208  Ja'Kobe Walter            =  -0.52      653  |   +0.83   92 |   -1.34  292 |   -1.99  192 |  TOR
 209  Alex Sarr                 =  -0.52      557  |   -0.81  249 |   +0.29  128 |   -5.43  236 |  WAS
 210  Jose Alvarado             =  -0.53      181  |   -0.87  258 |   +0.34  121 |   -3.65  212 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Ziaire Williams           =  -0.56      427  |   +1.60   42 |   -2.15  320 |   +3.93   94 |  LAL
 212  Micah Peavy               =  -0.56      292  |   -0.57  228 |   +0.01  166 |   -1.39  184 |  OKC
 213  Egor Dëmin                =  -0.56      342  |   +0.79   97 |   -1.36  295 |   -5.19  232 |  BKN
 214  Jarrett Allen             =  -0.58      533  |   +0.44  127 |   -1.02  263 |   -1.31  182 |  CLE
 215  Max Strus                 =  -0.60      370  |   -0.40  213 |   -0.19  186 |   -6.94  257 |  LAC
 216  Isaiah Collier            =  -0.61      249  |   -1.38  299 |   +0.77   76 |   -7.12  262 |  UTA
 217  Zaccharie Risacher        =  -0.61      530  |   -2.06  327 |   +1.45   37 |   -2.86  199 |  DAL
 218  Keaton Wagler             =  -0.63      447  |   -0.81  250 |   +0.18  142 |   -4.46  222 |  LAC
 219  Kris Dunn                 =  -0.65      529  |   -0.91  264 |   +0.26  134 |   -6.46  248 |  LAC
 220  Jabari Walker             =  -0.65      310  |   -0.58  229 |   -0.08  171 |   -2.46  196 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Marcus Sasser             =  -0.67      180  |   -0.23  190 |   -0.44  206 |   -6.94  258 |  DAL
 222  Terrence Shannon Jr       =  -0.67      484  |   +0.62  109 |   -1.29  288 |   +4.03   93 |  MIN
 223  Cameron Boozer            =  -0.68      492  |   +1.18   60 |   -1.86  315 |   +4.11   91 |  MEM
 224  Michael Porter Jr.        =  -0.69      671  |   +0.39  129 |   -1.08  269 |   -5.88  241 |  BKN
 225  Draymond Green            =  -0.72      463  |   -2.66  332 |   +1.95   20 |   -4.21  219 |  GSW
 226  Jalen Brunson             =  -0.72      761  |   -0.04  174 |   -0.68  234 |   +0.73  139 |  NYK
 227  Bub Carrington            =  -0.72      293  |   +0.29  138 |   -1.01  258 |   -6.72  253 |  WAS
 228  Luguentz Dort             =  -0.73      538  |   +0.37  132 |   -1.10  270 |   -0.12  155 |  ATL
 229  Isaiah Jackson            =  -0.77      332  |   +0.90   85 |   -1.67  309 |   -9.19  289 |  LAC
 230  Jevon Carter              =  -0.81      223  |   -0.84  254 |   +0.03  161 |   -3.29  204 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Svi Mykhailiuk            =  -0.82      400  |   -0.53  225 |   -0.29  193 |   -6.25  247 |  UTA
 232  Yves Missi                =  -0.83      241  |   -1.20  287 |   +0.37  116 |   -8.44  277 |  NOP
 233  Ivica Zubac               =  -0.87      425  |   +0.18  148 |   -1.05  266 |   -4.70  225 |  IND
 234  Javon Small               =  -0.92      299  |   +1.50   47 |   -2.42  325 |   +0.65  142 |  MEM
 235  Tyler Herro               =  -0.92      667  |   +1.02   70 |   -1.95  316 |   -8.15  274 |  MIL
 236  Jarace Walker             =  -0.93      335  |   -1.34  296 |   +0.41  108 |   -3.70  214 |  IND
 237  Jordan McLaughlin         =  -0.93      167  |   -0.80  248 |   -0.13  179 |   -4.44  221 |  SAS
 238  Dennis Schröder           =  -0.93      270  |   -1.01  275 |   +0.08  157 |   -9.17  288 |  CHA
 239  Trey Murphy III           =  -0.93      463  |   +0.25  141 |   -1.18  278 |   -6.79  255 |  NOP
 240  P.J. Washington           =  -0.93      617  |   -0.26  192 |   -0.68  233 |   -3.31  205 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  AJ Green                  =  -0.98      334  |   -0.46  221 |   -0.52  218 |   -8.58  278 |  MIL
 242  Trevon Brazile            =  -1.00      340  |   -0.84  253 |   -0.16  182 |   -6.06  244 |  DEN
 243  Buddy Hield               =  -1.00      383  |   -0.14  185 |   -0.86  249 |   -6.61  251 |  CHI
 244  RJ Barrett                =  -1.03      477  |   -0.79  246 |   -0.24  189 |   -4.09  218 |  TOR
 245  Jalen Johnson             =  -1.03      648  |   -1.28  292 |   +0.24  135 |   -0.62  170 |  ATL
 246  Jamal Shead               =  -1.04      491  |   -0.28  195 |   -0.77  240 |   -3.53  211 |  TOR
 247  Jalen Suggs               =  -1.05      346  |   -1.43  302 |   +0.38  113 |   -4.39  220 |  ORL
 248  Pelle Larsson             =  -1.05      504  |   -1.58  308 |   +0.52   99 |   -0.53  168 |  MIA
 249  Tim Hardaway Jr.          =  -1.08      180  |   -0.14  184 |   -0.94  256 |   -5.83  240 |  MIA
 250  Miles McBride             =  -1.09      329  |   -0.33  201 |   -0.76  239 |   -1.55  186 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Bones Hyland              =  -1.10      372  |   +0.47  123 |   -1.57  305 |   +1.74  130 |  MIN
 252  Jaylin Williams           =  -1.10      154  |   -0.09  180 |   -1.01  260 |   -8.76  280 |  OKC
 253  Malik Monk                =  -1.12      300  |   -0.60  232 |   -0.51  215 |  -12.65  312 |  SAC
 254  Trae Young                =  -1.14      749  |   -0.70  239 |   -0.44  207 |   -6.72  254 |  WAS
 255  Mikal Bridges             =  -1.15      621  |   -1.80  319 |   +0.65   85 |   -0.30  164 |  NYK
 256  Moussa Diabaté            =  -1.17      519  |   -1.95  323 |   +0.78   73 |   -8.19  275 |  CHA
 257  Daeqwon Plowden           =  -1.18      151  |   -0.62  233 |   -0.56  220 |  -15.54  322 |  SAC
 258  Jaime Jaquez Jr.          =  -1.20      576  |   -0.45  219 |   -0.75  238 |   -9.03  285 |  MIL
 259  Brayden Burries           =  -1.20      536  |   -0.59  230 |   -0.61  226 |   -9.33  290 |  MIL
 260  Bogdan Bogdanović         =  -1.20      254  |   +0.65  108 |   -1.86  314 |   -0.26  163 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Brandon Miller            =  -1.21      568  |   -0.19  189 |   -1.02  261 |   -7.79  269 |  CHA
 262  Carter Bryant             =  -1.21      305  |   -0.05  175 |   -1.16  275 |   -0.23  160 |  SAS
 263  LJ Cryer                  =  -1.27      160  |   +0.03  168 |   -1.31  289 |  -11.57  305 |  GSW
 264  Oso Ighodaro              =  -1.28      454  |   -1.21  289 |   -0.06  169 |   -6.01  243 |  PHX
 265  Walter Clayton Jr.        =  -1.28      364  |   -0.12  182 |   -1.17  277 |   -3.75  215 |  DAL
 266  Zach LaVine               =  -1.29      527  |   -0.40  212 |   -0.90  251 |  -13.74  319 |  SAC
 267  Naz Reid                  =  -1.31      639  |   -1.33  294 |   +0.02  163 |   -7.91  271 |  CHA
 268  John Collins              =  -1.32      538  |   -1.03  276 |   -0.30  197 |   +0.31  150 |  DET
 269  Adem Bona                 =  -1.32      237  |   -1.17  286 |   -0.16  183 |   -8.22  276 |  PHI
 270  Rui Hachimura             =  -1.36      547  |   -0.13  183 |   -1.22  283 |   -8.93  281 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Sion James                =  -1.36      518  |   -1.86  321 |   +0.50  103 |   -7.94  272 |  CHA
 272  Caleb Wilson              =  -1.37      307  |   -0.02  173 |   -1.34  293 |  -11.96  306 |  CHI
 273  Chaney Johnson            =  -1.37      238  |   -2.44  330 |   +1.07   56 |  -12.69  313 |  BKN
 274  Saddiq Bey                =  -1.40      699  |   +0.96   77 |   -2.36  324 |   -6.61  252 |  NOP
 275  Brice Sensabaugh          =  -1.44      453  |   -0.83  252 |   -0.61  225 |   -8.99  283 |  UTA
 276  Noah Clowney              =  -1.44      463  |   +0.35  135 |   -1.79  312 |   -9.04  286 |  BKN
 277  Leaky Black               =  -1.49      297  |   -1.75  317 |   +0.26  133 |  -13.32  316 |  SAC
 278  Darryn Peterson           =  -1.55      718  |   -0.93  266 |   -0.62  228 |   -9.01  284 |  UTA
 279  Isaiah Stewart            =  -1.55      315  |   -1.59  309 |   +0.05  159 |   -1.86  189 |  MEM
 280  Tre Johnson               =  -1.55      393  |   -0.62  234 |   -0.93  254 |   -9.40  291 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Royce O'Neale             =  -1.55      350  |   -1.26  291 |   -0.29  195 |  -10.47  297 |  CHA
 282  Deandre Ayton             =  -1.57      271  |   -0.73  242 |   -0.83  247 |  -11.97  307 |  WAS
 283  Jase Richardson           =  -1.57      249  |   -1.46  304 |   -0.11  173 |   -7.70  268 |  ORL
 284  Julius Randle             =  -1.63      706  |   +0.83   91 |   -2.46  326 |   -7.64  267 |  BKN
 285  Mikel Brown Jr.           =  -1.63      415  |   -1.12  283 |   -0.51  214 |  -10.53  298 |  BKN
 286  De'Andre Hunter           =  -1.67      648  |   -0.92  265 |   -0.75  237 |  -12.58  310 |  SAC
 287  Nolan Traore              =  -1.72      312  |   +0.25  140 |   -1.97  317 |  -10.78  301 |  BKN
 288  Domantas Sabonis          =  -1.72      649  |   -0.47  222 |   -1.25  285 |  -13.51  318 |  SAC
 289  Josh Giddey               =  -1.79      571  |   +0.80   95 |   -2.58  327 |   -9.86  293 |  CHI
 290  Isaac Okoro               =  -1.79      518  |   -1.21  288 |   -0.58  221 |   -9.82  292 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Jordan Poole              =  -1.80      381  |   -0.36  203 |   -1.44  300 |  -10.06  295 |  NOP
 292  Harrison Barnes           =  -1.80      294  |   -1.69  315 |   -0.11  174 |   -1.14  178 |  SAS
 293  Moritz Wagner             =  -1.86      290  |   -1.03  277 |   -0.83  245 |  -12.82  314 |  BKN
 294  Aaron Nesmith             =  -1.95      535  |   -1.46  305 |   -0.50  212 |   -6.96  259 |  IND
 295  Jared McCain              =  -2.05      614  |   -0.73  241 |   -1.32  290 |   -3.29  203 |  OKC
 296  Nate Ament                =  -2.08      382  |   +0.17  149 |   -2.25  322 |  -12.61  311 |  MIL
 297  Derik Queen               =  -2.08      507  |   -0.87  259 |   -1.21  281 |   -9.17  287 |  NOP
 298  Payton Pritchard          =  -2.09      613  |   -1.43  303 |   -0.66  231 |   +1.03  136 |  BOS
 299  Khris Middleton           =  -2.11      210  |   -0.43  217 |   -1.68  310 |  -15.79  325 |  WAS
 300  Nikola Vučević            =  -2.13      220  |   -0.85  256 |   -1.27  287 |  -11.03  304 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Quinten Post              =  -2.13      159  |   +0.21  147 |   -2.34  323 |  -10.74  299 |  MEM
 302  Jaxson Hayes              =  -2.16      448  |   -2.55  331 |   +0.39  112 |  -13.28  315 |  UTA
 303  Keegan Murray             =  -2.19      436  |   -0.87  257 |   -1.33  291 |  -14.20  320 |  SAC
 304  Collin Sexton             =  -2.20      375  |   -1.12  284 |   -1.07  267 |   -3.40  209 |  LAL
 305  Marvin Bagley III         =  -2.23      244  |   -0.74  243 |   -1.49  301 |  -16.02  328 |  DEN
 306  Will Riley                =  -2.24      166  |   -1.07  279 |   -1.16  276 |  -21.11  333 |  WAS
 307  Spencer Jones             =  -2.24      195  |   -1.05  278 |   -1.18  279 |  -19.50  331 |  DEN
 308  Kingston Flemings         =  -2.24      417  |   -0.88  260 |   -1.36  297 |   -5.49  238 |  ATL
 309  Devin Booker              =  -2.27      731  |   -0.69  238 |   -1.58  306 |   -6.86  256 |  PHX
 310  Dejounte Murray           =  -2.27      283  |   -0.43  216 |   -1.84  313 |  -12.55  308 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Myles Turner              =  -2.28      497  |   -1.87  322 |   -0.41  205 |  -12.56  309 |  MIL
 312  Bilal Coulibaly           =  -2.29      518  |   -1.78  318 |   -0.51  216 |   -9.88  294 |  WAS
 313  Matas Buzelis             =  -2.29      604  |   +0.59  112 |   -2.88  333 |  -10.09  296 |  CHI
 314  Bennedict Mathurin        =  -2.34      189  |   -1.64  314 |   -0.70  235 |  -15.94  326 |  NOP
 315  Mario Hezonja             =  -2.38      382  |   -0.71  240 |   -1.67  308 |   -7.61  265 |  CLE
 316  Grayson Allen             =  -2.38      432  |   -1.60  310 |   -0.78  241 |  -10.94  302 |  CHA
 317  Mitchell Robinson         =  -2.40      283  |   -1.70  316 |   -0.70  236 |   -5.06  230 |  BOS
 318  Darius Acuff Jr.          =  -2.43      771  |   -1.08  281 |   -1.35  294 |  -13.43  317 |  SAC
 319  Precious Achiuwa          =  -2.43      409  |   -1.42  301 |   -1.01  259 |  -16.47  329 |  SAC
 320  Leonard Miller            =  -2.45      177  |   -1.40  300 |   -1.05  265 |  -20.15  332 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Lauri Markkanen           =  -2.47      247  |   -1.22  290 |   -1.26  286 |  -17.97  330 |  UTA
 322  Andrew Wiggins            =  -2.69      531  |   +0.07  164 |   -2.76  330 |   -4.47  223 |  MIA
 323  Naji Marshall             =  -2.70      437  |   -2.06  326 |   -0.65  230 |   -8.93  282 |  DAL
 324  Jeremiah Fears            =  -2.72      721  |   -0.67  236 |   -2.05  319 |   -7.81  270 |  NOP
 325  Jalen Green               =  -2.79      547  |   -0.54  227 |   -2.25  321 |  -10.99  303 |  PHX
 326  Kasparas Jakučionis       =  -2.88      316  |   -1.51  306 |   -1.37  298 |  -15.96  327 |  MIL
 327  Nique Clifford            =  -2.98      238  |   -1.61  312 |   -1.37  299 |  -15.55  323 |  OKC
 328  Jamal Cain                =  -3.01      234  |   -2.21  329 |   -0.80  244 |  -15.79  324 |  ORL
 329  Sidy Cissoko              =  -3.05      565  |   -3.15  333 |   +0.09  154 |   -2.88  200 |  POR
 330  Darius Garland            =  -3.23      678  |   -0.36  207 |   -2.87  332 |  -10.76  300 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 04
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  DeMar DeRozan             =  -3.28      385  |   -1.63  313 |   -1.64  307 |  -14.24  321 |  DEN
 332  Yaxel Lendeborg           =  -3.34      672  |   -0.43  218 |   -2.91  334 |   -8.10  273 |  GSW
 333  Luke Kornet               =  -3.49      361  |   -0.76  244 |   -2.73  329 |   -7.64  266 |  SAS
 334  Tyus Jones                =  -3.51      180  |   -1.97  324 |   -1.53  304 |  -28.67  334 |  DEN
```
