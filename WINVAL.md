# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-03. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 03 Thursday, 324 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 140+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.5 points
per 48 minutes; pace = 98.0 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.56      651  |   +2.44    8 |   +4.12    1 |  +23.45    1 |  SAS
   2  Alex Caruso               =  +4.90      333  |   +1.49   47 |   +3.42    5 |  +18.31    4 |  OKC
   3  Dylan Harper              =  +4.42      556  |   +2.20   15 |   +2.22   14 |  +19.52    2 |  SAS
   4  Landry Shamet             =  +4.27      610  |   +1.92   26 |   +2.35   12 |  +11.69   22 |  NYK
   5  De'Aaron Fox              =  +4.21      587  |   +1.97   23 |   +2.23   13 |  +19.02    3 |  SAS
   6  Neemias Queta             =  +3.88      496  |   +0.88   86 |   +3.00    8 |  +17.40    5 |  BOS
   7  Luka Dončić               =  +3.66      728  |   +2.49    7 |   +1.17   49 |  +11.75   20 |  LAL
   8  Cam Spencer               =  +3.64      544  |   +2.15   18 |   +1.49   34 |  +12.81   14 |  MEM
   9  Stephen Curry             =  +3.58      265  |   +0.32  137 |   +3.27    7 |  +12.88   13 |  GSW
  10  Zach Edey                 =  +3.52      339  |   -0.36  210 |   +3.89    2 |  +15.72    7 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Deni Avdija               =  +3.25      645  |   +2.73    2 |   +0.53   98 |  +11.07   29 |  POR
  12  Karl-Anthony Towns        =  +3.23      652  |   +2.28   13 |   +0.96   59 |   +8.66   51 |  NYK
  13  Ayo Dosunmu               =  +3.19      745  |   -0.48  226 |   +3.67    4 |  +12.15   18 |  MIN
  14  Kevin Durant              =  +3.18      733  |   +2.56    6 |   +0.62   85 |  +12.13   19 |  HOU
  15  Donovan Clingan           =  +3.11      600  |   +1.63   38 |   +1.49   35 |  +10.82   30 |  POR
  16  Sam Hauser                =  +3.08      465  |   +1.77   31 |   +1.31   44 |  +14.73    8 |  BOS
  17  Jaden McDaniels           =  +3.02      774  |   +1.05   69 |   +1.97   20 |  +11.72   21 |  MIN
  18  Dyson Daniels             =  +2.96      675  |   -0.34  201 |   +3.30    6 |   +7.22   63 |  ATL
  19  Derrick White             =  +2.92      624  |   +1.82   30 |   +1.11   52 |  +12.18   17 |  BOS
  20  Walker Kessler            =  +2.88      663  |   +2.42    9 |   +0.46  106 |  +10.69   31 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Austin Reaves             =  +2.86      574  |   +2.59    5 |   +0.28  132 |  +10.64   32 |  LAL
  22  Paul Reed                 =  +2.86      518  |   +1.34   55 |   +1.52   33 |  +11.39   25 |  DET
  23  Jabari Smith Jr.          =  +2.84      711  |   +2.04   22 |   +0.81   70 |  +11.67   23 |  HOU
  24  Luke Kennard              =  +2.76      347  |   +2.16   16 |   +0.60   89 |  +11.34   26 |  PHX
  25  Fred VanVleet             =  +2.69      541  |   +2.33   11 |   +0.36  120 |  +13.13   10 |  HOU
  26  Cooper Flagg              =  +2.62      679  |   +0.51  120 |   +2.11   15 |   +4.55   88 |  DAL
  27  Allen Graves              =  +2.57      409  |   +2.13   20 |   +0.44  108 |   +7.78   58 |  TOR
  28  Daniss Jenkins            =  +2.57      652  |   +0.92   80 |   +1.65   26 |   +8.46   53 |  DET
  29  Damian Lillard            =  +2.42      540  |   +1.21   60 |   +1.21   48 |   +9.32   44 |  POR
  30  Patrick Williams          =  +2.41      276  |   +0.81   92 |   +1.60   29 |   +9.19   45 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jayson Tatum              =  +2.38      692  |   +0.63  108 |   +1.74   23 |   +9.92   39 |  BOS
  32  Ryan Dunn                 =  +2.37      311  |   +0.79   96 |   +1.58   31 |  +10.33   34 |  PHX
  33  Paul George               =  +2.36      543  |   +1.70   34 |   +0.66   82 |  +12.89   12 |  BOS
  34  Jonathan Kuminga          =  +2.35      696  |   +0.93   79 |   +1.42   38 |  +11.33   27 |  MIN
  35  Alperen Sengun            =  +2.31      664  |   +1.93   24 |   +0.37  115 |  +11.08   28 |  HOU
  36  VJ Edgecombe              =  +2.26      748  |   +1.40   52 |   +0.86   65 |   +5.89   77 |  PHI
  37  Ausar Thompson            =  +2.24      594  |   +1.09   65 |   +1.14   51 |   +8.35   54 |  DET
  38  Jamal Murray              =  +2.16      696  |   +1.89   28 |   +0.27  134 |   +6.20   74 |  DEN
  39  Cedric Coward             =  +2.15      637  |   +2.36   10 |   -0.21  189 |   +8.26   55 |  MEM
  40  Corey Kispert             =  +2.07      186  |   +0.73  100 |   +1.34   42 |  +16.66    6 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Cameron Johnson           =  +2.00      504  |   +2.11   21 |   -0.11  176 |   +6.03   75 |  DEN
  42  Jordan Goodwin            =  +1.96      354  |   +1.88   29 |   +0.08  157 |   +9.01   46 |  PHX
  43  LaMelo Ball               =  +1.94      542  |   -0.07  177 |   +2.01   16 |  +12.34   16 |  MIN
  44  Christian Braun           =  +1.90      634  |   +1.49   46 |   +0.41  113 |   +6.51   69 |  DEN
  45  Giannis Antetokounmpo     =  +1.88      649  |   +1.57   44 |   +0.31  127 |   +4.72   87 |  MIA
  46  Ajay Mitchell             =  +1.86      578  |   +0.55  115 |   +1.31   45 |   +4.74   86 |  OKC
  47  Joan Beringer             =  +1.85      415  |   +2.31   12 |   -0.47  212 |  +10.26   36 |  MIN
  48  Stephon Castle            =  +1.81      675  |   +1.47   48 |   +0.34  124 |  +13.01   11 |  SAS
  49  Franz Wagner              =  +1.77      725  |   +1.18   63 |   +0.59   90 |   +2.36  122 |  ORL
  50  Joel Embiid               =  +1.74      511  |   +0.18  154 |   +1.56   32 |   +7.43   61 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Goga Bitadze              =  +1.73      273  |   +0.97   74 |   +0.76   75 |   +7.47   59 |  ORL
  52  Zion Williamson           =  +1.69      663  |   +2.70    3 |   -1.01  259 |   -0.21  160 |  NOP
  53  Trey Lyles                =  +1.69      450  |   +1.58   42 |   +0.11  150 |  +10.12   37 |  MIN
  54  Klay Thompson             =  +1.61      499  |   +2.25   14 |   -0.64  231 |   +5.83   78 |  MIA
  55  Taylor Hendricks          =  +1.61      317  |   +1.58   43 |   +0.03  163 |  +10.06   38 |  MEM
  56  Kyrie Irving              =  +1.57      530  |   +1.46   49 |   +0.10  151 |   +3.19  111 |  DAL
  57  Duncan Robinson           =  +1.56      415  |   +1.19   61 |   +0.37  117 |   +8.59   52 |  DET
  58  Devin Vassell             =  +1.55      649  |   +0.14  159 |   +1.41   39 |  +12.54   15 |  SAS
  59  Jakob Poeltl              =  +1.54      483  |   +1.25   59 |   +0.29  129 |   +3.72  102 |  TOR
  60  Daniel Gafford            =  +1.52      477  |   +1.91   27 |   -0.40  208 |   +4.24   92 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Quentin Grimes            =  +1.44      570  |   -0.26  194 |   +1.69   24 |   +8.68   49 |  LAL
  62  Josh Green                =  +1.43      397  |   +0.73  102 |   +0.70   79 |   -0.73  173 |  UTA
  63  Toumani Camara            =  +1.34      675  |   +0.73  101 |   +0.61   88 |   +7.46   60 |  POR
  64  Jrue Holiday              =  +1.33      618  |   +1.93   25 |   -0.60  226 |   +6.22   73 |  POR
  65  Herbert Jones             =  +1.32      535  |   -1.56  307 |   +2.88    9 |   -0.25  163 |  NOP
  66  Onyeka Okongwu            =  +1.32      650  |   +0.88   85 |   +0.43  109 |   +4.02   97 |  ATL
  67  Bobby Portis Jr.          =  +1.31      397  |   +0.07  167 |   +1.24   47 |   +4.51   89 |  MIA
  68  Davion Mitchell           =  +1.30      754  |   +1.69   36 |   -0.39  205 |   +3.33  107 |  MIA
  69  Jaylen Clark              =  +1.29      163  |   +0.39  132 |   +0.90   64 |  +14.57    9 |  MIN
  70  Jerami Grant              =  +1.22      332  |   +1.61   39 |   -0.39  207 |   +9.54   41 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Olivier-Maxence Prosper   =  +1.21      202  |   +0.98   73 |   +0.23  140 |  +11.50   24 |  MEM
  72  Jordan Hawkins            =  +1.20      188  |   +0.96   77 |   +0.24  138 |   +6.36   71 |  CHI
  73  Reed Sheppard             =  +1.17      372  |   +1.34   56 |   -0.16  185 |  +10.31   35 |  HOU
  74  Shai Gilgeous-Alexander   =  +1.17      718  |   +2.14   19 |   -0.97  258 |   +3.25  108 |  OKC
  75  Marcus Smart              =  +1.13      349  |   -0.25  192 |   +1.38   41 |  +10.45   33 |  HOU
  76  Aaron Gordon              =  +1.11      546  |   +0.91   82 |   +0.20  141 |   +5.67   80 |  DEN
  77  Andrew Nembhard           =  +1.11      589  |   +1.46   50 |   -0.36  204 |   +0.71  143 |  IND
  78  Isaiah Joe                =  +1.08      258  |   +0.99   72 |   +0.09  153 |   +8.99   47 |  DET
  79  Georges Niang             =  +1.07      377  |   -0.36  208 |   +1.43   36 |   +3.41  105 |  GSW
  80  Trendon Watford           =  +1.04      189  |   -0.95  267 |   +2.00   17 |   +1.72  133 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Gradey Dick               =  +1.03      255  |   +0.25  144 |   +0.78   71 |   +3.09  112 |  LAC
  82  Keldon Johnson            =  +1.01      545  |   +0.24  146 |   +0.77   73 |   +8.75   48 |  SAS
  83  Brandon Ingram            =  +1.00      149  |   +0.03  172 |   +0.97   58 |   +2.19  124 |  LAC
  84  Aaron Wiggins             =  +0.98      531  |   +0.05  170 |   +0.93   62 |   +4.29   91 |  ATL
  85  LeBron James              =  +0.96      554  |   +0.48  123 |   +0.48  104 |   +4.45   90 |  PHI
  86  Noa Essengue              =  +0.93      263  |   +0.61  110 |   +0.32  126 |   +2.13  125 |  CHI
  87  Javonte Green             =  +0.88      402  |   -0.39  214 |   +1.27   46 |   +6.98   65 |  DET
  88  Collin Gillespie          =  +0.87      524  |   +0.30  138 |   +0.57   94 |   +3.21  109 |  PHX
  89  Zuby Ejiofor              =  +0.87      202  |   -0.18  188 |   +1.05   55 |   +9.45   42 |  ATL
  90  Scoot Henderson           =  +0.85      544  |   -0.75  246 |   +1.60   28 |   +5.79   79 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Bennett Stirtz            =  +0.84      433  |   +0.16  158 |   +0.69   80 |   +3.62  103 |  OKC
  92  Day'Ron Sharpe            =  +0.81      519  |   +1.27   57 |   -0.46  210 |   -2.63  198 |  BKN
  93  Ryan Rollins              =  +0.80      535  |   -0.34  203 |   +1.15   50 |   -3.72  216 |  MIL
  94  Tyrese Haliburton         =  +0.79      148  |   +0.52  118 |   +0.27  133 |   +7.41   62 |  IND
  95  Alijah Martin             =  +0.79      240  |   -0.06  176 |   +0.86   67 |   +2.91  116 |  TOR
  96  Emanuel Sharp             =  +0.78      374  |   +0.11  162 |   +0.67   81 |   -5.38  235 |  SAC
  97  Baylor Scheierman         =  +0.77      409  |   -1.01  276 |   +1.78   22 |   +6.81   66 |  BOS
  98  Gary Payton II            =  +0.75      268  |   -0.68  239 |   +1.43   37 |   +3.35  106 |  GSW
  99  Rudy Gobert               =  +0.75      620  |   -1.61  311 |   +2.35   11 |   +9.33   43 |  MIN
 100  Tristan da Silva          =  +0.74      534  |   +1.35   54 |   -0.60  227 |   +0.55  146 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Bam Adebayo               =  +0.74      703  |   +1.60   40 |   -0.87  251 |   +2.66  118 |  MIA
 102  Luka Garza                =  +0.73      282  |   +0.79   95 |   -0.07  171 |   +7.02   64 |  BOS
 103  Nic Claxton               =  +0.71      228  |   -0.32  200 |   +1.03   56 |   +4.13   93 |  CHI
 104  Jaylon Tyson              =  +0.67      316  |   +0.53  117 |   +0.15  144 |   +2.12  127 |  CLE
 105  Jalen Slawson             =  +0.67      276  |   +0.26  141 |   +0.41  111 |   +1.56  136 |  IND
 106  Tyler Kolek               =  +0.66      233  |   +0.71  103 |   -0.05  169 |   +7.97   56 |  NYK
 107  Isaiah Hartenstein        =  +0.66      578  |   +0.79   97 |   -0.13  181 |   +1.95  130 |  OKC
 108  Jaylen Wells              =  +0.66      603  |   -1.33  294 |   +1.99   18 |   +5.08   82 |  MEM
 109  Tyrese Proctor            =  +0.64      423  |   +1.77   32 |   -1.12  274 |   +1.44  137 |  CLE
 110  Baba Miller               =  +0.64      142  |   +0.60  111 |   +0.04  161 |   +3.80  101 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Nickeil Alexander-Walker  =  +0.62      659  |   +0.16  157 |   +0.46  105 |   +2.42  121 |  ATL
 112  Santi Aldama              =  +0.61      150  |   +0.79   98 |   -0.18  187 |   +4.84   85 |  DAL
 113  Brandin Podziemski        =  +0.60      623  |   +0.12  161 |   +0.49  103 |   -1.14  178 |  GSW
 114  Ja Morant                 =  +0.59      187  |   +1.25   58 |   -0.66  234 |   +9.83   40 |  POR
 115  Tari Eason                =  +0.59      523  |   -0.35  205 |   +0.94   61 |   +7.91   57 |  HOU
 116  Josh Dix                  =  +0.58      173  |   +0.23  147 |   +0.34  122 |   +3.52  104 |  OKC
 117  Nikola Jović              =  +0.58      147  |   +0.23  148 |   +0.35  121 |   +5.05   83 |  MIA
 118  Sandro Mamukelashvili     =  +0.53      480  |   +0.87   87 |   -0.34  202 |   +5.58   81 |  LAL
 119  Anthony Davis             =  +0.51      656  |   +1.09   66 |   -0.58  224 |   -3.14  203 |  WAS
 120  Nikola Jokić              =  +0.50      740  |   +0.05  169 |   +0.44  107 |   +2.61  119 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Kris Murray               =  +0.49      319  |   -1.99  327 |   +2.48   10 |   +5.97   76 |  MEM
 122  Brook Lopez               =  +0.48      508  |   -0.83  253 |   +1.31   43 |   -3.12  202 |  LAC
 123  Grant Williams            =  +0.47      149  |   +0.47  125 |   +0.00  167 |   -0.50  168 |  CHA
 124  Desmond Bane              =  +0.47      655  |   +0.47  126 |   +0.00  166 |   +0.49  148 |  ORL
 125  Braden Smith              =  +0.46      224  |   -0.55  231 |   +1.01   57 |   -1.19  182 |  IND
 126  James Harden              =  +0.45      675  |   +0.16  156 |   +0.29  130 |   -0.25  161 |  CLE
 127  Sam Merrill               =  +0.45      377  |   +0.40  130 |   +0.05  159 |   +0.98  140 |  CLE
 128  Thomas Bryant             =  +0.44      232  |   +0.55  116 |   -0.11  175 |   +2.13  126 |  CLE
 129  Myron Gardner             =  +0.41      151  |   +0.55  114 |   -0.14  182 |   +3.86  100 |  MIA
 130  Robert Williams III       =  +0.40      265  |   +1.65   37 |   -1.25  288 |   +3.89   99 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Immanuel Quickley         =  +0.38      585  |   +0.14  160 |   +0.24  139 |   +0.56  145 |  TOR
 132  Kobe Sanders              =  +0.38      385  |   +0.69  105 |   -0.31  200 |   -2.02  194 |  LAC
 133  Al Horford                =  +0.36      303  |   -3.46  335 |   +3.82    3 |   -0.16  158 |  GSW
 134  Scottie Barnes            =  +0.34      524  |   -0.20  189 |   +0.54   96 |   +0.42  150 |  TOR
 135  Matisse Thybulle          =  +0.32      525  |   +0.48  122 |   -0.16  186 |   +6.79   67 |  LAL
 136  Julian Champagnie         =  +0.30      639  |   +1.42   51 |   -1.12  275 |   +8.68   50 |  SAS
 137  Ryan Conwell              =  +0.29      367  |   +0.21  151 |   +0.08  155 |   +2.91  115 |  MIA
 138  Mo Bamba                  =  +0.25      327  |   +0.11  163 |   +0.14  145 |   -3.65  214 |  UTA
 139  Aday Mara                 =  +0.25      380  |   +0.36  135 |   -0.12  177 |   +2.46  120 |  OKC
 140  Christian Anderson        =  +0.24      310  |   -0.30  197 |   +0.54   95 |   -3.34  207 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Brandon Williams          =  +0.23      220  |   +3.04    1 |   -2.81  332 |   +0.53  147 |  GSW
 142  Larry Nance Jr.           =  +0.21      257  |   -1.37  299 |   +1.58   30 |   +0.17  153 |  IND
 143  Ace Bailey                =  +0.19      707  |   +0.09  164 |   +0.10  152 |   -5.97  244 |  UTA
 144  Danny Wolf                =  +0.19      372  |   +0.67  107 |   -0.48  214 |   -3.94  217 |  BKN
 145  Max Christie              =  +0.18      315  |   +0.22  150 |   -0.04  168 |   -0.26  164 |  DAL
 146  Donovan Mitchell          =  +0.17      705  |   +1.69   35 |   -1.52  303 |   -0.37  166 |  CLE
 147  Gui Santos                =  +0.17      343  |   +2.15   17 |   -1.98  318 |   -0.91  175 |  GSW
 148  Keon Ellis                =  +0.17      394  |   -0.44  220 |   +0.61   87 |   -3.52  210 |  BKN
 149  Wendell Carter Jr.        =  +0.15      651  |   -0.38  213 |   +0.53   97 |   -0.50  167 |  ORL
 150  Kentavious Caldwell-Pope  =  +0.14      551  |   +1.36   53 |   -1.22  286 |   +1.68  134 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Tyrese Maxey              =  +0.13      776  |   +0.25  142 |   -0.12  179 |   +2.29  123 |  PHI
 152  Pascal Siakam             =  +0.12      672  |   -0.38  212 |   +0.50  101 |   -1.43  186 |  IND
 153  Anfernee Simons           =  +0.11      506  |   +0.17  155 |   -0.06  170 |   +1.67  135 |  PHI
 154  Will Richard              =  +0.08      374  |   +0.38  134 |   -0.30  197 |   -1.88  191 |  GSW
 155  Josh Hart                 =  +0.06      533  |   -1.33  295 |   +1.39   40 |   +1.16  138 |  NYK
 156  Ty Jerome                 =  +0.05      527  |   -0.08  179 |   +0.14  146 |   +3.07  113 |  MEM
 157  Jalen Smith               =  +0.03      466  |   +1.08   67 |   -1.05  266 |   -6.54  253 |  CHI
 158  Peyton Watson             =  +0.03      498  |   -0.80  248 |   +0.83   69 |   -0.17  159 |  CLE
 159  Kel'el Ware               =  +0.02      475  |   +0.48  121 |   -0.46  211 |   -5.44  238 |  MIL
 160  Collin Murray-Boyles      =  +0.02      431  |   +0.81   91 |   -0.79  244 |   -0.96  176 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Cade Cunningham           =  +0.02      524  |   +0.56  113 |   -0.55  222 |   +2.87  117 |  DET
 162  Caleb Martin              =  -0.00      330  |   +1.04   70 |   -1.04  265 |   +0.96  141 |  DAL
 163  GG Jackson                =  -0.01      180  |   +2.65    4 |   -2.66  329 |   +6.32   72 |  MEM
 164  Kelly Oubre Jr.           =  -0.01      505  |   +0.51  119 |   -0.52  219 |   -1.32  184 |  IND
 165  Quenton Jackson           =  -0.02      441  |   -0.59  234 |   +0.57   93 |   -1.17  181 |  IND
 166  Craig Porter Jr.          =  -0.02      164  |   -0.15  185 |   +0.12  147 |   -0.56  170 |  CLE
 167  Meleek Thomas             =  -0.03      433  |   +1.71   33 |   -1.75  312 |   -0.15  157 |  CLE
 168  Coby White                =  -0.03      307  |   +1.13   64 |   -1.16  278 |   -5.41  236 |  CHA
 169  Jake LaRavia              =  -0.04      544  |   -0.89  261 |   +0.85   68 |   +4.99   84 |  LAL
 170  Khaman Maluach            =  -0.04      394  |   +0.89   84 |   -0.93  254 |   -0.98  177 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Jordan Walsh              =  -0.06      292  |   -1.00  273 |   +0.95   60 |   +6.50   70 |  BOS
 172  Kevin Huerter             =  -0.09      540  |   -2.06  329 |   +1.97   19 |   +3.20  110 |  DET
 173  Amen Thompson             =  -0.11      688  |   +0.71  104 |   -0.82  246 |   +6.65   68 |  HOU
 174  Jay Huff                  =  -0.11      261  |   -0.45  222 |   +0.33  125 |   -1.84  189 |  IND
 175  Derrick Jones Jr.         =  -0.12      561  |   -0.98  271 |   +0.86   66 |   -6.49  252 |  LAC
 176  Josh Okogie               =  -0.13      394  |   -1.81  322 |   +1.68   25 |   -6.07  247 |  UTA
 177  AJ Dybantsa               =  -0.14      619  |   -0.02  174 |   -0.12  178 |   -5.76  239 |  WAS
 178  Evan Mobley               =  -0.14      385  |   -0.25  193 |   +0.12  148 |   -1.82  188 |  CLE
 179  De'Anthony Melton         =  -0.16      487  |   +0.96   76 |   -1.12  273 |   -2.19  196 |  GSW
 180  Keyonte George            =  -0.16      752  |   -0.35  206 |   +0.20  142 |   -6.18  248 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Bryce McGowens            =  -0.16      156  |   +0.75   99 |   -0.91  252 |   -4.63  225 |  NOP
 182  Charles Bassey            =  -0.16      324  |   -0.89  262 |   +0.73   76 |   -2.78  200 |  GSW
 183  Ryan Kalkbrenner          =  -0.19      341  |   +1.02   71 |   -1.22  283 |   -5.23  234 |  CHA
 184  Kyle Filipowski           =  -0.20      168  |   -0.50  227 |   +0.31  128 |   -4.75  228 |  UTA
 185  Dillon Brooks             =  -0.21      612  |   +0.08  165 |   -0.29  194 |   -4.76  229 |  PHX
 186  Andre Drummond            =  -0.21      246  |   -0.62  236 |   +0.41  112 |   +0.37  151 |  NYK
 187  Jamison Battle            =  -0.23      412  |   +0.39  131 |   -0.62  229 |   -1.17  180 |  TOR
 188  Hugo González             =  -0.23      314  |   -1.15  287 |   +0.92   63 |   +4.06   95 |  BOS
 189  Norman Powell             =  -0.23      384  |   -0.34  204 |   +0.12  149 |   -7.02  263 |  CHI
 190  Miles Bridges             =  -0.24      616  |   +0.06  168 |   -0.30  198 |   -4.05  218 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Dylan Cardwell            =  -0.26      207  |   -0.97  269 |   +0.71   77 |   -7.06  264 |  SAC
 192  Anthony Black             =  -0.26      511  |   +0.24  145 |   -0.50  216 |   -0.90  174 |  ORL
 193  Tre Jones                 =  -0.28      424  |   -1.35  298 |   +1.07   53 |   -3.38  208 |  CHI
 194  Ousmane Dieng             =  -0.29      205  |   +0.91   81 |   -1.21  282 |   -4.94  230 |  MIL
 195  OG Anunoby                =  -0.32      614  |   -0.07  178 |   -0.25  192 |   +1.81  131 |  NYK
 196  Jaylen Brown              =  -0.35      532  |   -0.97  270 |   +0.62   86 |   +2.04  128 |  PHI
 197  Kenrich Williams          =  -0.37      476  |   -1.01  277 |   +0.64   84 |   +0.04  156 |  OKC
 198  Zaccharie Risacher        =  -0.38      507  |   -2.00  328 |   +1.62   27 |   -2.08  195 |  DAL
 199  Obi Toppin                =  -0.39      381  |   +0.45  127 |   -0.84  249 |   -2.33  197 |  IND
 200  CJ McCollum               =  -0.41      369  |   -0.31  198 |   -0.10  173 |   +2.00  129 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Ronald Holland II         =  -0.41      293  |   -1.11  283 |   +0.70   78 |   +2.93  114 |  DET
 202  Kyle Kuzma                =  -0.41      589  |   -1.00  272 |   +0.59   92 |   -7.36  267 |  MIL
 203  Jarred Vanderbilt         =  -0.42      187  |   -0.95  266 |   +0.52   99 |   +0.10  154 |  LAL
 204  Zach Collins              =  -0.45      148  |   -0.15  186 |   -0.31  199 |   -8.74  281 |  CHI
 205  Karlo Matković            =  -0.47      320  |   -0.85  256 |   +0.38  114 |   -4.73  227 |  NOP
 206  Kyshawn George            =  -0.47      741  |   +0.69  106 |   -1.16  277 |   -5.09  232 |  WAS
 207  Ja'Kobe Walter            =  -0.51      653  |   +0.83   89 |   -1.34  296 |   -1.99  193 |  TOR
 208  Tidjane Salaün            =  -0.51      238  |   -0.30  196 |   -0.21  190 |   -7.22  266 |  CHA
 209  Luguentz Dort             =  -0.52      534  |   +0.45  128 |   -0.97  257 |   +0.05  155 |  ATL
 210  Alex Sarr                 =  -0.52      557  |   -0.81  250 |   +0.29  131 |   -5.43  237 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Morez Johnson Jr.         =  -0.52      360  |   -1.11  284 |   +0.59   91 |   -3.26  204 |  DAL
 212  Jose Alvarado             =  -0.52      181  |   -0.87  258 |   +0.34  123 |   -3.65  213 |  NYK
 213  Ziaire Williams           =  -0.56      427  |   +1.60   41 |   -2.15  321 |   +3.93   98 |  LAL
 214  Egor Dëmin                =  -0.56      342  |   +0.79   94 |   -1.35  298 |   -5.19  233 |  BKN
 215  Micah Peavy               =  -0.56      292  |   -0.57  232 |   +0.01  165 |   -1.39  185 |  OKC
 216  Jarrett Allen             =  -0.58      533  |   +0.44  129 |   -1.02  262 |   -1.31  183 |  CLE
 217  Dean Wade                 =  -0.59      401  |   +0.95   78 |   -1.55  305 |   +0.43  149 |  PHI
 218  Max Strus                 =  -0.60      370  |   -0.39  215 |   -0.21  188 |   -6.94  260 |  LAC
 219  Isaiah Collier            =  -0.61      249  |   -1.37  300 |   +0.76   74 |   -7.12  265 |  UTA
 220  Keaton Wagler             =  -0.64      447  |   -0.81  251 |   +0.18  143 |   -4.46  223 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jabari Walker             =  -0.64      298  |   -0.32  199 |   -0.32  201 |   -1.94  192 |  PHI
 222  Kris Dunn                 =  -0.65      529  |   -0.91  264 |   +0.26  135 |   -6.46  250 |  LAC
 223  Terrence Shannon Jr       =  -0.66      484  |   +0.62  109 |   -1.29  292 |   +4.03   96 |  MIN
 224  Cameron Boozer            =  -0.68      492  |   +1.18   62 |   -1.86  315 |   +4.11   94 |  MEM
 225  Marcus Sasser             =  -0.68      180  |   -0.21  191 |   -0.47  213 |   -6.94  261 |  DAL
 226  Michael Porter Jr.        =  -0.69      671  |   +0.39  133 |   -1.08  272 |   -5.88  243 |  BKN
 227  Jalen Brunson             =  -0.71      761  |   -0.03  175 |   -0.68  236 |   +0.73  142 |  NYK
 228  Draymond Green            =  -0.72      463  |   -2.66  333 |   +1.94   21 |   -4.21  220 |  GSW
 229  Bub Carrington            =  -0.75      293  |   +0.27  139 |   -1.02  260 |   -6.72  256 |  WAS
 230  Isaiah Jackson            =  -0.78      332  |   +0.90   83 |   -1.67  310 |   -9.19  290 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Jevon Carter              =  -0.81      223  |   -0.85  255 |   +0.03  162 |   -3.29  206 |  ORL
 232  Svi Mykhailiuk            =  -0.82      400  |   -0.52  228 |   -0.30  196 |   -6.25  249 |  UTA
 233  P.J. Washington           =  -0.82      578  |   -0.47  225 |   -0.35  203 |   -2.71  199 |  DAL
 234  Tyler Herro               =  -0.82      667  |   +1.06   68 |   -1.88  316 |   -8.01  275 |  MIL
 235  Yves Missi                =  -0.84      241  |   -1.19  288 |   +0.36  119 |   -8.44  279 |  NOP
 236  Ivica Zubac               =  -0.86      425  |   +0.20  153 |   -1.06  269 |   -4.70  226 |  IND
 237  Javon Small               =  -0.92      299  |   +1.50   45 |   -2.42  325 |   +0.65  144 |  MEM
 238  Jarace Walker             =  -0.92      335  |   -1.34  297 |   +0.42  110 |   -3.70  215 |  IND
 239  Dennis Schröder           =  -0.93      270  |   -1.01  275 |   +0.08  156 |   -9.17  289 |  CHA
 240  Jordan McLaughlin         =  -0.93      167  |   -0.80  249 |   -0.13  180 |   -4.44  222 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Trey Murphy III           =  -0.93      463  |   +0.25  143 |   -1.18  280 |   -6.79  258 |  NOP
 242  Adem Bona                 =  -0.94      224  |   -1.00  274 |   +0.06  158 |   -5.86  242 |  PHI
 243  AJ Green                  =  -0.95      334  |   -0.45  223 |   -0.50  217 |   -8.58  280 |  MIL
 244  Jalen Johnson             =  -0.97      614  |   -1.22  292 |   +0.25  137 |   -0.59  171 |  ATL
 245  Trevon Brazile            =  -0.99      340  |   -0.84  254 |   -0.16  183 |   -6.06  246 |  DEN
 246  Buddy Hield               =  -1.00      383  |   -0.14  184 |   -0.86  250 |   -6.61  254 |  CHI
 247  RJ Barrett                =  -1.02      477  |   -0.79  247 |   -0.23  191 |   -4.09  219 |  TOR
 248  Jamal Shead               =  -1.05      491  |   -0.27  195 |   -0.78  242 |   -3.53  211 |  TOR
 249  Pelle Larsson             =  -1.05      504  |   -1.57  308 |   +0.52  100 |   -0.53  169 |  MIA
 250  Jalen Suggs               =  -1.05      346  |   -1.42  303 |   +0.37  116 |   -4.39  221 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Tim Hardaway Jr.          =  -1.08      180  |   -0.14  183 |   -0.95  256 |   -5.83  241 |  MIA
 252  Bones Hyland              =  -1.09      372  |   +0.47  124 |   -1.56  306 |   +1.74  132 |  MIN
 253  Miles McBride             =  -1.10      329  |   -0.34  202 |   -0.76  241 |   -1.55  187 |  NYK
 254  Malik Monk                =  -1.11      300  |   -0.59  233 |   -0.52  221 |  -12.65  312 |  SAC
 255  Jaylin Williams           =  -1.12      154  |   -0.09  180 |   -1.03  264 |   -8.76  282 |  OKC
 256  Mikal Bridges             =  -1.14      621  |   -1.80  321 |   +0.66   83 |   -0.30  165 |  NYK
 257  Carter Bryant             =  -1.15      291  |   -0.10  181 |   -1.05  268 |   -0.25  162 |  SAS
 258  Trae Young                =  -1.15      749  |   -0.71  242 |   -0.44  209 |   -6.72  257 |  WAS
 259  Brayden Burries           =  -1.17      536  |   -0.54  230 |   -0.64  232 |   -9.34  291 |  MIL
 260  Moussa Diabaté            =  -1.18      519  |   -1.96  325 |   +0.78   72 |   -8.19  277 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Daeqwon Plowden           =  -1.18      151  |   -0.62  235 |   -0.56  223 |  -15.54  323 |  SAC
 262  Brandon Miller            =  -1.21      568  |   -0.20  190 |   -1.02  261 |   -7.79  271 |  CHA
 263  Jaime Jaquez Jr.          =  -1.22      576  |   -0.46  224 |   -0.76  240 |   -9.03  286 |  MIL
 264  Walter Clayton Jr.        =  -1.22      359  |   -0.15  187 |   -1.07  270 |   -3.56  212 |  DAL
 265  Bogdan Bogdanović         =  -1.26      254  |   +0.82   90 |   -2.08  320 |   -0.68  172 |  HOU
 266  Oso Ighodaro              =  -1.27      454  |   -1.20  289 |   -0.08  172 |   -6.01  245 |  PHX
 267  LJ Cryer                  =  -1.28      160  |   +0.04  171 |   -1.32  294 |  -11.58  306 |  GSW
 268  Zach LaVine               =  -1.29      527  |   -0.37  211 |   -0.92  253 |  -13.74  320 |  SAC
 269  Naz Reid                  =  -1.31      639  |   -1.34  296 |   +0.02  164 |   -7.91  273 |  CHA
 270  John Collins              =  -1.31      538  |   -1.02  278 |   -0.30  195 |   +0.31  152 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Rui Hachimura             =  -1.36      547  |   -0.13  182 |   -1.23  287 |   -8.93  283 |  LAC
 272  Caleb Wilson              =  -1.36      307  |   -0.02  173 |   -1.35  297 |  -11.96  307 |  CHI
 273  Sion James                =  -1.37      518  |   -1.86  323 |   +0.49  102 |   -7.94  274 |  CHA
 274  Chaney Johnson            =  -1.37      238  |   -2.44  331 |   +1.06   54 |  -12.69  313 |  BKN
 275  Saddiq Bey                =  -1.41      699  |   +0.96   75 |   -2.37  324 |   -6.61  255 |  NOP
 276  Brice Sensabaugh          =  -1.44      453  |   -0.83  252 |   -0.61  228 |   -9.00  284 |  UTA
 277  Noah Clowney              =  -1.44      463  |   +0.34  136 |   -1.79  313 |   -9.04  287 |  BKN
 278  Leaky Black               =  -1.48      297  |   -1.73  318 |   +0.25  136 |  -13.32  317 |  SAC
 279  Isaiah Stewart            =  -1.54      315  |   -1.59  309 |   +0.05  160 |   -1.86  190 |  MEM
 280  Darryn Peterson           =  -1.55      718  |   -0.91  263 |   -0.64  233 |   -9.01  285 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Royce O'Neale             =  -1.56      350  |   -1.26  293 |   -0.29  193 |  -10.47  298 |  CHA
 282  Tre Johnson               =  -1.57      393  |   -0.63  237 |   -0.94  255 |   -9.40  292 |  WAS
 283  Jase Richardson           =  -1.57      249  |   -1.46  306 |   -0.11  174 |   -7.70  270 |  ORL
 284  Deandre Ayton             =  -1.58      271  |   -0.75  245 |   -0.84  248 |  -11.97  308 |  WAS
 285  Mikel Brown Jr.           =  -1.63      415  |   -1.13  286 |   -0.51  218 |  -10.53  299 |  BKN
 286  Julius Randle             =  -1.63      706  |   +0.84   88 |   -2.47  326 |   -7.64  269 |  BKN
 287  De'Andre Hunter           =  -1.67      648  |   -0.92  265 |   -0.75  239 |  -12.58  311 |  SAC
 288  Domantas Sabonis          =  -1.71      649  |   -0.45  221 |   -1.27  289 |  -13.51  319 |  SAC
 289  Nolan Traore              =  -1.71      312  |   +0.26  140 |   -1.97  317 |  -10.78  302 |  BKN
 290  Josh Giddey               =  -1.78      571  |   +0.81   93 |   -2.59  328 |   -9.86  294 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Isaac Okoro               =  -1.79      518  |   -1.20  290 |   -0.59  225 |   -9.82  293 |  CHI
 292  Harrison Barnes           =  -1.80      294  |   -1.64  314 |   -0.16  184 |   -1.14  179 |  SAS
 293  Jordan Poole              =  -1.80      381  |   -0.35  207 |   -1.45  301 |  -10.06  296 |  NOP
 294  Moritz Wagner             =  -1.86      290  |   -1.04  279 |   -0.83  247 |  -12.82  314 |  BKN
 295  Aaron Nesmith             =  -1.95      535  |   -1.45  305 |   -0.50  215 |   -6.96  262 |  IND
 296  Jared McCain              =  -2.05      614  |   -0.73  243 |   -1.32  295 |   -3.29  205 |  OKC
 297  Derik Queen               =  -2.09      507  |   -0.87  259 |   -1.22  284 |   -9.17  288 |  NOP
 298  Payton Pritchard          =  -2.10      613  |   -1.43  304 |   -0.66  235 |   +1.03  139 |  BOS
 299  Khris Middleton           =  -2.10      210  |   -0.42  218 |   -1.68  311 |  -15.79  326 |  WAS
 300  Quinten Post              =  -2.13      159  |   +0.21  152 |   -2.34  323 |  -10.75  300 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Nikola Vučević            =  -2.14      220  |   -0.86  257 |   -1.28  291 |  -11.03  305 |  ORL
 302  Jaxson Hayes              =  -2.16      448  |   -2.52  332 |   +0.36  118 |  -13.28  316 |  UTA
 303  Kingston Flemings         =  -2.19      386  |   -0.97  268 |   -1.22  285 |   -5.77  240 |  ATL
 304  Keegan Murray             =  -2.19      436  |   -0.88  260 |   -1.31  293 |  -14.20  321 |  SAC
 305  Collin Sexton             =  -2.20      375  |   -1.13  285 |   -1.07  271 |   -3.40  209 |  LAL
 306  Marvin Bagley III         =  -2.23      244  |   -0.74  244 |   -1.49  302 |  -16.02  329 |  DEN
 307  Spencer Jones             =  -2.24      195  |   -1.05  280 |   -1.19  281 |  -19.50  332 |  DEN
 308  Will Riley                =  -2.25      166  |   -1.08  282 |   -1.17  279 |  -21.11  334 |  WAS
 309  Devin Booker              =  -2.27      731  |   -0.69  240 |   -1.58  307 |   -6.86  259 |  PHX
 310  Myles Turner              =  -2.27      497  |   -1.88  324 |   -0.39  206 |  -12.56  310 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Dejounte Murray           =  -2.27      283  |   -0.43  219 |   -1.84  314 |  -12.55  309 |  NOP
 312  Nate Ament                =  -2.27      382  |   +0.22  149 |   -2.50  327 |  -13.21  315 |  MIL
 313  Matas Buzelis             =  -2.29      604  |   +0.59  112 |   -2.88  334 |  -10.09  297 |  CHI
 314  Bilal Coulibaly           =  -2.31      518  |   -1.79  319 |   -0.52  220 |   -9.88  295 |  WAS
 315  Bennedict Mathurin        =  -2.34      189  |   -1.64  315 |   -0.70  237 |  -15.94  328 |  NOP
 316  Mario Hezonja             =  -2.37      382  |   -0.70  241 |   -1.67  309 |   -7.61  268 |  CLE
 317  Grayson Allen             =  -2.37      432  |   -1.59  310 |   -0.78  243 |  -10.94  303 |  CHA
 318  Mitchell Robinson         =  -2.40      283  |   -1.70  317 |   -0.70  238 |   -5.06  231 |  BOS
 319  Naji Marshall             =  -2.41      432  |   -1.79  320 |   -0.62  230 |   -8.26  278 |  DAL
 320  Darius Acuff Jr.          =  -2.43      771  |   -1.06  281 |   -1.36  299 |  -13.43  318 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Precious Achiuwa          =  -2.43      409  |   -1.41  302 |   -1.03  263 |  -16.47  330 |  SAC
 322  Leonard Miller            =  -2.45      177  |   -1.40  301 |   -1.05  267 |  -20.15  333 |  CHI
 323  Lauri Markkanen           =  -2.48      247  |   -1.20  291 |   -1.28  290 |  -17.97  331 |  UTA
 324  Andrew Wiggins            =  -2.69      531  |   +0.08  166 |   -2.77  331 |   -4.47  224 |  MIA
 325  Jeremiah Fears            =  -2.72      721  |   -0.67  238 |   -2.05  319 |   -7.81  272 |  NOP
 326  Jalen Green               =  -2.79      547  |   -0.53  229 |   -2.25  322 |  -10.99  304 |  PHX
 327  Kasparas Jakučionis       =  -2.81      316  |   -1.68  316 |   -1.13  276 |  -15.80  327 |  MIL
 328  Nique Clifford            =  -2.99      238  |   -1.62  312 |   -1.37  300 |  -15.55  324 |  OKC
 329  Jamal Cain                =  -3.01      234  |   -2.21  330 |   -0.80  245 |  -15.79  325 |  ORL
 330  Sidy Cissoko              =  -3.06      565  |   -3.15  334 |   +0.09  154 |   -2.88  201 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 03
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Luke Kornet               =  -3.15      349  |   -0.40  216 |   -2.75  330 |   -6.48  251 |  SAS
 332  Darius Garland            =  -3.23      678  |   -0.36  209 |   -2.87  333 |  -10.76  301 |  LAC
 333  DeMar DeRozan             =  -3.28      385  |   -1.64  313 |   -1.64  308 |  -14.24  322 |  DEN
 334  Yaxel Lendeborg           =  -3.34      672  |   -0.42  217 |   -2.92  335 |   -8.10  276 |  GSW
 335  Tyus Jones                =  -3.51      180  |   -1.97  326 |   -1.54  304 |  -28.67  335 |  DEN
```
