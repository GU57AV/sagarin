# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-20. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 20 Sunday, 423 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 178+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.5 points
per 48 minutes; pace = 97.8 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.13      888  |   +2.52   18 |   +4.61    1 |  +20.77    1 |  SAS
   2  De'Aaron Fox              =  +4.92      653  |   +2.67   12 |   +2.25   12 |  +19.30    2 |  SAS
   3  Stephen Curry             =  +4.70      450  |   +1.71   41 |   +2.98    7 |  +11.94   14 |  GSW
   4  Luka Dončić               =  +4.36      837  |   +3.62    1 |   +0.74   82 |  +11.25   21 |  LAL
   5  Alex Caruso               =  +4.23      429  |   +1.15   73 |   +3.08    5 |  +14.31    7 |  OKC
   6  Derrick White             =  +4.06      820  |   +2.78   10 |   +1.28   41 |  +13.86    9 |  BOS
   7  Zach Edey                 =  +3.91      499  |   +0.07  170 |   +3.84    3 |  +13.94    8 |  MEM
   8  Cooper Flagg              =  +3.89      908  |   +2.02   29 |   +1.87   18 |   +6.94   57 |  DAL
   9  Walker Kessler            =  +3.78      864  |   +2.88    8 |   +0.90   67 |  +11.40   18 |  LAL
  10  Paul George               =  +3.76      690  |   +2.94    6 |   +0.82   74 |  +15.57    5 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Dyson Daniels             =  +3.67      908  |   -0.51  230 |   +4.18    2 |   +6.43   63 |  ATL
  12  Landry Shamet             =  +3.60      768  |   +1.44   55 |   +2.16   14 |   +8.84   38 |  NYK
  13  Dylan Harper              =  +3.59      698  |   +1.81   36 |   +1.78   21 |  +15.75    4 |  SAS
  14  Neemias Queta             =  +3.58      609  |   +1.14   75 |   +2.44   10 |  +16.55    3 |  BOS
  15  Klay Thompson             =  +3.51      667  |   +2.94    5 |   +0.56  107 |  +10.54   26 |  MIA
  16  Karl-Anthony Towns        =  +3.49      851  |   +3.35    2 |   +0.14  156 |   +8.16   43 |  NYK
  17  Austin Reaves             =  +3.38      797  |   +2.89    7 |   +0.49  114 |  +10.30   28 |  LAL
  18  Alperen Sengun            =  +3.38      863  |   +2.68   11 |   +0.70   90 |  +12.69   12 |  HOU
  19  Sam Hauser                =  +3.37      616  |   +2.63   14 |   +0.74   83 |  +14.69    6 |  BOS
  20  Paul Reed                 =  +3.24      548  |   +1.27   65 |   +1.97   17 |  +10.84   24 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Cam Spencer               =  +3.22      772  |   +2.04   27 |   +1.18   49 |   +9.19   35 |  MEM
  22  Patrick Williams          =  +3.06      423  |   +1.84   35 |   +1.22   48 |   +8.88   37 |  CHI
  23  LaMelo Ball               =  +3.04      643  |   +0.94   89 |   +2.11   15 |  +11.26   20 |  MIN
  24  Fred VanVleet             =  +3.04      713  |   +3.02    4 |   +0.02  173 |  +13.74   10 |  HOU
  25  Damian Lillard            =  +3.01      540  |   +1.50   49 |   +1.51   31 |   +9.30   33 |  POR
  26  Jaden McDaniels           =  +2.98      960  |   +1.72   40 |   +1.25   45 |   +9.24   34 |  MIN
  27  Jabari Smith Jr.          =  +2.97      914  |   +2.25   23 |   +0.72   87 |  +11.52   16 |  HOU
  28  Giannis Antetokounmpo     =  +2.90      841  |   +1.55   47 |   +1.35   36 |   +7.73   48 |  MIA
  29  Deni Avdija               =  +2.89      865  |   +2.83    9 |   +0.06  167 |   +6.96   56 |  POR
  30  Jordan Goodwin            =  +2.82      507  |   +2.35   21 |   +0.47  116 |   +8.12   44 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Kevin Durant              =  +2.78      966  |   +2.08   26 |   +0.71   89 |  +11.43   17 |  HOU
  32  Andrew Nembhard           =  +2.59      781  |   +1.92   34 |   +0.67   94 |   +4.93   80 |  IND
  33  Jrue Holiday              =  +2.57      652  |   +2.64   13 |   -0.07  181 |   +7.49   50 |  POR
  34  Jayson Tatum              =  +2.57      910  |   +1.31   63 |   +1.25   46 |  +10.53   27 |  BOS
  35  Stephon Castle            =  +2.54      913  |   +1.95   32 |   +0.59  103 |  +12.86   11 |  SAS
  36  Allen Graves              =  +2.29      562  |   +1.61   43 |   +0.68   93 |   +5.11   79 |  TOR
  37  Ausar Thompson            =  +2.24      809  |   +1.35   59 |   +0.89   68 |   +6.14   68 |  DET
  38  Day'Ron Sharpe            =  +2.20      723  |   +1.43   56 |   +0.77   79 |   +1.49  134 |  BKN
  39  Ryan Dunn                 =  +2.15      453  |   +0.51  118 |   +1.64   26 |   +6.36   64 |  PHX
  40  Baylor Scheierman         =  +2.13      548  |   -0.60  239 |   +2.72    8 |  +11.10   23 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Corey Kispert             =  +2.12      345  |   +1.05   82 |   +1.08   57 |  +11.68   15 |  ATL
  42  Daniss Jenkins            =  +2.12      883  |   +1.31   64 |   +0.81   75 |   +5.49   75 |  DET
  43  Joan Beringer             =  +2.07      439  |   +2.04   28 |   +0.03  171 |  +10.00   30 |  MIN
  44  Donovan Clingan           =  +2.07      774  |   +1.45   53 |   +0.62  100 |   +6.06   69 |  POR
  45  Brandin Podziemski        =  +2.05      862  |   +0.99   86 |   +1.07   58 |   +1.69  131 |  GSW
  46  Zuby Ejiofor              =  +1.97      335  |   +0.63  110 |   +1.35   37 |  +11.30   19 |  ATL
  47  Bennett Stirtz            =  +1.89      569  |   +0.37  138 |   +1.52   30 |   +6.04   70 |  OKC
  48  Santi Aldama              =  +1.87      297  |   +1.98   30 |   -0.11  185 |   +9.49   32 |  DAL
  49  Jahmai Mashack            =  +1.87      219  |   +0.39  136 |   +1.48   32 |  +10.25   29 |  MEM
  50  Nic Claxton               =  +1.86      379  |   +0.24  152 |   +1.62   27 |   +6.34   65 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Devin Vassell             =  +1.85      883  |   -0.02  177 |   +1.87   19 |  +12.18   13 |  SAS
  52  Ajay Mitchell             =  +1.85      722  |   +0.77   98 |   +1.09   55 |   +5.14   78 |  OKC
  53  Ayo Dosunmu               =  +1.83      967  |   -0.65  245 |   +2.49    9 |   +7.75   47 |  MIN
  54  Cedric Coward             =  +1.82      858  |   +2.58   17 |   -0.76  242 |   +6.47   62 |  MEM
  55  VJ Edgecombe              =  +1.81      926  |   +1.24   66 |   +0.57  105 |   +2.02  123 |  PHI
  56  Franz Wagner              =  +1.80      818  |   +1.03   84 |   +0.77   78 |   +2.81  111 |  ORL
  57  Bobby Portis Jr.          =  +1.77      514  |   +0.32  145 |   +1.45   33 |   +5.59   74 |  MIA
  58  Gary Payton II            =  +1.76      366  |   +0.09  166 |   +1.67   24 |   +6.98   55 |  GSW
  59  Jamal Murray              =  +1.74      907  |   +1.92   33 |   -0.18  196 |   +4.26   92 |  DEN
  60  Trey Lyles                =  +1.73      599  |   +1.41   57 |   +0.32  132 |   +8.61   40 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Daniel Gafford            =  +1.64      647  |   +2.49   19 |   -0.85  256 |   +4.92   81 |  DAL
  62  Shai Gilgeous-Alexander   =  +1.61      928  |   +2.62   15 |   -1.01  271 |   +4.37   87 |  OKC
  63  Zion Williamson           =  +1.60      915  |   +2.35   22 |   -0.75  239 |   -1.74  192 |  NOP
  64  Luke Kennard              =  +1.54      375  |   +0.94   88 |   +0.60  102 |   +6.68   58 |  PHX
  65  Quentin Grimes            =  +1.54      770  |   -0.15  191 |   +1.70   23 |   +7.67   49 |  LAL
  66  Duncan Robinson           =  +1.50      632  |   +1.78   38 |   -0.28  201 |   +5.36   76 |  DET
  67  Kyrie Irving              =  +1.50      615  |   +1.45   54 |   +0.05  168 |   +3.96   97 |  DAL
  68  Taylor Hendricks          =  +1.44      443  |   +1.45   51 |   -0.01  176 |   +6.50   61 |  MEM
  69  Trendon Watford           =  +1.42      271  |   -0.85  261 |   +2.26   11 |   +2.90  107 |  NOP
  70  Jalen Slawson             =  +1.40      364  |   +0.78   95 |   +0.62  101 |   +4.80   84 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Josh Green                =  +1.40      397  |   +0.41  134 |   +0.99   60 |   -0.73  170 |  UTA
  72  Davion Mitchell           =  +1.39      954  |   +1.97   31 |   -0.58  229 |   +4.32   90 |  MIA
  73  Tyrese Haliburton         =  +1.38      214  |   +0.65  108 |   +0.73   85 |  +10.65   25 |  IND
  74  Goga Bitadze              =  +1.37      473  |   +0.68  106 |   +0.69   92 |   +4.70   85 |  ORL
  75  Collin Gillespie          =  +1.37      642  |   +1.16   72 |   +0.20  149 |   +3.24  102 |  PHX
  76  Aaron Gordon              =  +1.36      648  |   +1.33   62 |   +0.03  170 |   +5.32   77 |  DEN
  77  Jonathan Kuminga          =  +1.35      897  |   +0.36  139 |   +0.98   62 |   +7.29   52 |  MIN
  78  Josh Hart                 =  +1.32      720  |   -0.06  181 |   +1.38   35 |   +4.04   95 |  NYK
  79  Aaron Wiggins             =  +1.31      670  |   -0.29  207 |   +1.60   28 |   +4.02   96 |  ATL
  80  Jerami Grant              =  +1.29      436  |   +2.47   20 |   -1.17  288 |   +8.53   42 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Noa Essengue              =  +1.26      338  |   +1.41   58 |   -0.15  190 |   +4.37   88 |  CHI
  82  Christian Braun           =  +1.25      825  |   +1.12   79 |   +0.14  158 |   +4.34   89 |  DEN
  83  Ace Bailey                =  +1.22      920  |   +1.12   78 |   +0.10  163 |   -4.70  238 |  UTA
  84  Cameron Johnson           =  +1.20      648  |   +1.76   39 |   -0.56  228 |   +3.61   98 |  DEN
  85  Tari Eason                =  +1.18      698  |   +0.04  172 |   +1.14   51 |   +8.84   39 |  HOU
  86  Scottie Barnes            =  +1.17      699  |   +0.35  142 |   +0.82   73 |   +1.72  129 |  TOR
  87  Herbert Jones             =  +1.16      681  |   -1.84  322 |   +3.00    6 |   -0.94  176 |  NOP
  88  Sam Merrill               =  +1.16      563  |   +0.52  117 |   +0.64   98 |   +0.86  148 |  CLE
  89  Onyeka Okongwu            =  +1.14      859  |   +0.83   94 |   +0.31  133 |   +2.23  118 |  ATL
  90  Reed Sheppard             =  +1.13      508  |   +0.76   99 |   +0.37  126 |   +9.08   36 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Alijah Martin             =  +1.13      345  |   -0.01  176 |   +1.14   52 |   +3.58   99 |  TOR
  92  Jaylen Clark              =  +1.12      191  |   +0.27  149 |   +0.85   70 |  +11.10   22 |  MIN
  93  Toumani Camara            =  +1.12      892  |   +0.33  144 |   +0.79   77 |   +4.64   86 |  POR
  94  Olivier-Maxence Prosper   =  +1.11      229  |   +0.61  112 |   +0.49  113 |   +9.80   31 |  MEM
  95  Isaiah Hartenstein        =  +1.05      697  |   +1.33   61 |   -0.28  203 |   +3.33  100 |  OKC
  96  Nikola Jokić              =  +1.04      947  |   +0.08  168 |   +0.96   65 |   +3.00  106 |  DEN
  97  Keldon Johnson            =  +1.03      582  |   +0.48  120 |   +0.55  110 |   +8.60   41 |  SAS
  98  Javonte Green             =  +1.02      412  |   -0.25  203 |   +1.27   43 |   +6.34   66 |  DET
  99  Larry Nance Jr.           =  +0.95      312  |   -0.36  217 |   +1.31   39 |   +4.88   82 |  IND
 100  Gui Santos                =  +0.95      512  |   +2.23   24 |   -1.28  298 |   +1.83  128 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Pascal Siakam             =  +0.93      850  |   +0.42  131 |   +0.51  112 |   +2.15  120 |  IND
 102  Isaiah Joe                =  +0.92      446  |   +0.98   87 |   -0.06  179 |   +4.86   83 |  DET
 103  Tristan da Silva          =  +0.91      751  |   +0.70  104 |   +0.21  146 |   +1.28  140 |  ORL
 104  Tyler Kolek               =  +0.91      288  |   +0.68  105 |   +0.23  144 |   +8.03   45 |  NYK
 105  Gradey Dick               =  +0.90      299  |   -0.01  174 |   +0.90   66 |   +0.71  152 |  LAC
 106  Bryce McGowens            =  +0.84      241  |   +0.58  113 |   +0.27  140 |   +0.54  154 |  NOP
 107  Jakob Poeltl              =  +0.79      647  |   +1.00   85 |   -0.21  198 |   +1.19  144 |  TOR
 108  Coby White                =  +0.78      498  |   +1.60   44 |   -0.83  251 |   -1.95  198 |  CHA
 109  Danny Wolf                =  +0.78      551  |   +0.40  135 |   +0.38  125 |   -0.44  168 |  BKN
 110  Kris Murray               =  +0.77      508  |   -1.39  308 |   +2.16   13 |   +6.51   60 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Ty Jerome                 =  +0.76      554  |   -0.23  201 |   +0.98   61 |   +4.32   91 |  MEM
 112  Collin Murray-Boyles      =  +0.76      529  |   +1.56   46 |   -0.80  248 |   +1.29  139 |  TOR
 113  Thomas Bryant             =  +0.73      288  |   +1.12   77 |   -0.39  210 |   +1.50  133 |  CLE
 114  Dean Wade                 =  +0.71      424  |   +1.48   50 |   -0.77  243 |   +2.16  119 |  PHI
 115  Pete Nance                =  +0.70      262  |   +1.45   52 |   -0.75  241 |   -3.86  225 |  MIL
 116  Craig Porter Jr.          =  +0.69      222  |   +0.33  143 |   +0.35  131 |   +2.79  112 |  CLE
 117  Mo Bamba                  =  +0.67      341  |   +0.41  133 |   +0.26  141 |   -1.95  197 |  UTA
 118  Ryan Kalkbrenner          =  +0.67      460  |   +1.51   48 |   -0.84  255 |   -0.94  177 |  CHA
 119  Alex Sarr                 =  +0.65      738  |   -0.57  236 |   +1.22   47 |   -3.61  222 |  WAS
 120  Jalen Suggs               =  +0.64      546  |   -0.38  221 |   +1.02   59 |   +1.96  126 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  LeBron James              =  +0.64      722  |   +0.43  128 |   +0.21  147 |   +0.69  153 |  PHI
 122  Nikola Jović              =  +0.59      277  |   +0.44  126 |   +0.16  152 |   +4.17   93 |  MIA
 123  Derrick Jones Jr.         =  +0.58      689  |   -1.22  292 |   +1.79   20 |   -6.05  266 |  DEN
 124  Kyle Filipowski           =  +0.57      204  |   +0.19  157 |   +0.38  124 |   +1.24  143 |  UTA
 125  Nickeil Alexander-Walker  =  +0.50      892  |   +0.36  141 |   +0.14  157 |   +0.78  150 |  ATL
 126  Morez Johnson Jr.         =  +0.50      487  |   -0.78  254 |   +1.27   42 |   +2.39  114 |  DAL
 127  Joel Embiid               =  +0.49      668  |   -0.06  182 |   +0.55  109 |   +1.17  145 |  PHI
 128  Desmond Bane              =  +0.46      891  |   +0.44  125 |   +0.02  172 |   +0.97  147 |  ORL
 129  Bam Adebayo               =  +0.46      934  |   +1.19   70 |   -0.73  237 |   +3.27  101 |  MIA
 130  Jordan Hawkins            =  +0.39      242  |   +0.87   93 |   -0.48  218 |   +1.41  136 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Cade Cunningham           =  +0.38      524  |   +0.43  127 |   -0.05  177 |   +2.86  109 |  DET
 132  Scoot Henderson           =  +0.38      704  |   -1.32  299 |   +1.70   22 |   +2.90  108 |  POR
 133  Ja'Kobe Walter            =  +0.37      880  |   +1.09   80 |   -0.72  236 |   -0.43  167 |  TOR
 134  Marcus Smart              =  +0.36      512  |   -0.90  266 |   +1.26   44 |   +7.28   53 |  HOU
 135  Isaiah Collier            =  +0.36      314  |   -0.63  240 |   +0.98   63 |   -2.68  209 |  UTA
 136  Emanuel Sharp             =  +0.34      458  |   -0.63  243 |   +0.97   64 |   -6.02  265 |  SAC
 137  Mikel Brown Jr.           =  +0.33      634  |   -0.48  226 |   +0.81   76 |   -2.55  208 |  BKN
 138  Josh Dix                  =  +0.31      190  |   -0.09  183 |   +0.40  122 |   +1.99  124 |  OKC
 139  Brook Lopez               =  +0.29      652  |   -0.78  255 |   +1.08   56 |   -5.20  246 |  LAC
 140  Tidjane Salaün            =  +0.27      302  |   +0.15  162 |   +0.12  160 |   -1.89  196 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Amen Thompson             =  +0.26      910  |   +0.62  111 |   -0.36  209 |   +7.98   46 |  HOU
 142  OG Anunoby                =  +0.25      738  |   -0.11  184 |   +0.36  129 |   +2.86  110 |  NYK
 143  Jake LaRavia              =  +0.25      717  |   -0.51  229 |   +0.75   81 |   +5.98   71 |  LAL
 144  Matisse Thybulle          =  +0.23      634  |   -0.04  179 |   +0.27  139 |   +7.40   51 |  LAL
 145  Tre Jones                 =  +0.21      568  |   -0.90  265 |   +1.11   54 |   -0.81  172 |  CHI
 146  Brandon Ingram            =  +0.19      327  |   -0.37  218 |   +0.56  108 |   -6.58  270 |  LAC
 147  Charles Bassey            =  +0.18      474  |   -0.58  237 |   +0.76   80 |   +0.01  162 |  GSW
 148  Kobe Sanders              =  +0.18      499  |   +0.71  103 |   -0.53  225 |   -4.06  230 |  LAC
 149  Dennis Schröder           =  +0.18      391  |   -0.34  214 |   +0.51  111 |   -2.31  201 |  CHA
 150  Buddy Hield               =  +0.14      506  |   +0.39  137 |   -0.24  199 |   -1.72  191 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Luka Garza                =  +0.11      362  |   +0.91   91 |   -0.79  247 |   +5.82   72 |  BOS
 152  Miles Bridges             =  +0.10      827  |   +0.92   90 |   -0.82  249 |   -3.12  216 |  PHX
 153  Dillon Brooks             =  +0.10      787  |   +1.09   81 |   -0.99  268 |   -3.88  226 |  PHX
 154  GG Jackson                =  +0.10      180  |   +2.59   16 |   -2.49  333 |   +6.31   67 |  MEM
 155  Jevon Carter              =  +0.09      284  |   -0.13  188 |   +0.22  145 |   +2.06  122 |  ORL
 156  Wendell Carter Jr.        =  +0.07      822  |   -0.22  200 |   +0.30  137 |   +0.13  161 |  ORL
 157  Khaman Maluach            =  +0.03      564  |   +1.04   83 |   -1.01  272 |   -1.39  187 |  PHX
 158  Grant Williams            =  +0.01      290  |   +0.51  119 |   -0.50  220 |   -2.44  205 |  CHA
 159  Isaiah Jackson            =  -0.03      418  |   +1.15   74 |   -1.18  289 |   -7.04  278 |  LAC
 160  Peyton Watson             =  -0.04      677  |   -0.34  213 |   +0.30  135 |   -1.66  189 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  James Harden              =  -0.05      912  |   -0.30  209 |   +0.25  142 |   -2.44  204 |  CLE
 162  Al Horford                =  -0.06      413  |   -3.48  340 |   +3.42    4 |   -1.22  185 |  GSW
 163  Kevin Huerter             =  -0.06      731  |   -2.07  330 |   +2.01   16 |   +1.88  127 |  DET
 164  Donovan Mitchell          =  -0.07      950  |   +2.13   25 |   -2.20  329 |   -2.19  199 |  CLE
 165  Georges Niang             =  -0.10      505  |   -0.34  216 |   +0.24  143 |   +0.27  159 |  GSW
 166  Naz Reid                  =  -0.11      891  |   -0.83  257 |   +0.72   88 |   -3.93  227 |  CHA
 167  Caleb Martin              =  -0.14      462  |   +1.58   45 |   -1.72  314 |   +3.22  103 |  DAL
 168  Ryan Rollins              =  -0.15      718  |   -0.98  273 |   +0.83   72 |   -7.60  283 |  MIL
 169  Rudy Gobert               =  -0.15      817  |   -1.44  309 |   +1.29   40 |   +5.76   73 |  MIN
 170  Braden Smith              =  -0.16      243  |   -1.30  297 |   +1.14   50 |   -3.29  219 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Kenrich Williams          =  -0.16      638  |   -1.03  277 |   +0.86   69 |   +1.70  130 |  OKC
 172  Zaccharie Risacher        =  -0.19      654  |   -1.63  319 |   +1.45   34 |   +0.52  155 |  DAL
 173  Cameron Boozer            =  -0.19      492  |   +1.35   60 |   -1.54  307 |   +4.10   94 |  MEM
 174  Jaylon Tyson              =  -0.20      385  |   +0.14  164 |   -0.33  204 |   -2.82  214 |  CLE
 175  Kyle Kuzma                =  -0.21      691  |   -0.77  253 |   +0.56  106 |   -8.09  290 |  MIL
 176  P.J. Washington           =  -0.21      672  |   -0.33  211 |   +0.11  162 |   -0.22  164 |  DAL
 177  Norman Powell             =  -0.22      526  |   -0.52  232 |   +0.30  136 |   -6.68  275 |  CHI
 178  Ivica Zubac               =  -0.22      598  |   +0.42  129 |   -0.65  232 |   -0.30  165 |  IND
 179  Jamal Shead               =  -0.23      654  |   +0.77   97 |   -1.01  270 |   -0.62  169 |  TOR
 180  Jaylen Brown              =  -0.23      557  |   -0.96  271 |   +0.73   86 |   +0.42  157 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Ja Morant                 =  -0.24      400  |   +0.29  147 |   -0.54  226 |   +1.31  138 |  POR
 182  Kelly Oubre Jr.           =  -0.25      680  |   +1.20   69 |   -1.45  304 |   +0.75  151 |  IND
 183  Jamison Battle            =  -0.26      528  |   +0.21  154 |   -0.48  217 |   -0.37  166 |  TOR
 184  CJ McCollum               =  -0.29      369  |   -0.13  186 |   -0.16  192 |   +1.99  125 |  ATL
 185  Svi Mykhailiuk            =  -0.29      504  |   -0.18  194 |   -0.11  184 |   -5.50  250 |  UTA
 186  Dylan Cardwell            =  -0.30      224  |   -0.88  262 |   +0.58  104 |   -7.34  281 |  SAC
 187  Tre Johnson               =  -0.31      488  |   -0.21  198 |   -0.10  183 |   -5.70  256 |  WAS
 188  Christian Anderson        =  -0.34      421  |   -0.49  228 |   +0.16  153 |   -3.79  224 |  CHA
 189  Brandon Williams          =  -0.34      334  |   +3.21    3 |   -3.55  341 |   -2.45  206 |  GSW
 190  Karlo Matković            =  -0.36      320  |   -0.76  252 |   +0.40  121 |   -4.72  239 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Meleek Thomas             =  -0.36      532  |   +1.62   42 |   -1.98  323 |   -2.36  202 |  CLE
 192  Walter Clayton Jr.        =  -0.37      432  |   +0.13  165 |   -0.51  221 |   +1.36  137 |  DAL
 193  Trae Young                =  -0.38      988  |   -0.32  210 |   -0.06  178 |   -5.73  259 |  WAS
 194  Myron Gardner             =  -0.39      209  |   -0.28  206 |   -0.11  186 |   -0.19  163 |  MIA
 195  Gary Trent Jr.            =  -0.39      182  |   -0.26  204 |   -0.13  189 |   -8.25  294 |  MIL
 196  De'Anthony Melton         =  -0.39      558  |   +1.21   68 |   -1.60  309 |   -2.39  203 |  GSW
 197  T.J. McConnell            =  -0.40      224  |   +0.22  153 |   -0.62  230 |   -2.79  212 |  IND
 198  Baba Miller               =  -0.40      229  |   +0.74  100 |   -1.15  286 |   -5.55  252 |  LAC
 199  Jabari Walker             =  -0.40      335  |   -0.52  234 |   +0.12  161 |   -2.80  213 |  PHI
 200  Robert Williams III       =  -0.42      365  |   +0.72  102 |   -1.14  285 |   -0.95  179 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Quenton Jackson           =  -0.43      441  |   -0.90  267 |   +0.47  115 |   -1.17  183 |  IND
 202  Jarrett Allen             =  -0.45      728  |   +0.26  151 |   -0.71  233 |   -2.73  211 |  CLE
 203  Jay Huff                  =  -0.45      302  |   -1.14  286 |   +0.69   91 |   -1.64  188 |  IND
 204  Kris Dunn                 =  -0.46      611  |   -1.08  281 |   +0.62   99 |   -6.32  269 |  DEN
 205  Jusuf Nurkić              =  -0.47      236  |   +0.57  114 |   -1.04  277 |   -6.71  276 |  UTA
 206  Julius Randle             =  -0.48      956  |   +0.54  115 |   -1.02  273 |   -3.72  223 |  BKN
 207  Max Christie              =  -0.48      386  |   -0.63  241 |   +0.15  154 |   -1.25  186 |  DAL
 208  Aday Mara                 =  -0.48      546  |   +0.42  130 |   -0.90  261 |   +1.24  142 |  OKC
 209  Moussa Diabaté            =  -0.50      719  |   -1.82  321 |   +1.32   38 |   -4.86  243 |  CHA
 210  Ryan Conwell              =  -0.50      525  |   -0.38  220 |   -0.13  188 |   +1.15  146 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Jalen Smith               =  -0.52      613  |   +0.47  124 |   -0.98  265 |   -7.17  280 |  CHI
 212  Tyrese Maxey              =  -0.53      947  |   +0.26  150 |   -0.79  246 |   -1.04  180 |  PHI
 213  Michael Porter Jr.        =  -0.53      904  |   +1.24   67 |   -1.77  316 |   -3.96  229 |  NOP
 214  Evan Mobley               =  -0.54      581  |   -0.01  175 |   -0.53  223 |   -3.31  220 |  CLE
 215  Adem Bona                 =  -0.54      276  |   -0.37  219 |   -0.17  194 |   -4.65  237 |  PHI
 216  Jarred Vanderbilt         =  -0.54      211  |   -1.20  290 |   +0.66   96 |   -1.68  190 |  LAL
 217  Yves Missi                =  -0.55      363  |   -0.91  268 |   +0.36  127 |   -6.77  277 |  NOP
 218  Trevon Brazile            =  -0.58      450  |   -0.65  244 |   +0.07  165 |   -3.18  218 |  DEN
 219  Jordan Walsh              =  -0.60      416  |   -0.42  223 |   -0.17  195 |   +6.57   59 |  BOS
 220  Jaylen Wells              =  -0.60      769  |   -2.26  335 |   +1.66   25 |   +2.10  121 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Anthony Davis             =  -0.61      867  |   +0.47  123 |   -1.07  280 |   -5.95  263 |  WAS
 222  Marcus Sasser             =  -0.61      192  |   -0.18  193 |   -0.43  213 |   -5.22  248 |  DAL
 223  Julian Champagnie         =  -0.61      849  |   +0.42  132 |   -1.03  275 |   +7.17   54 |  SAS
 224  Khris Middleton           =  -0.63      306  |   -0.70  249 |   +0.07  164 |   -6.64  274 |  WAS
 225  Kyshawn George            =  -0.64      975  |   +0.63  109 |   -1.27  297 |   -5.70  257 |  WAS
 226  Domantas Sabonis          =  -0.64      821  |   +0.47  122 |   -1.11  284 |  -10.39  310 |  SAC
 227  Micah Peavy               =  -0.67      303  |   -0.97  272 |   +0.30  134 |   -0.83  174 |  OKC
 228  AJ Dybantsa               =  -0.68      863  |   -0.34  215 |   -0.34  205 |   -7.06  279 |  WAS
 229  Zach Collins              =  -0.69      182  |   -0.15  190 |   -0.54  227 |   -7.80  287 |  CHI
 230  Brayden Burries           =  -0.71      732  |   +0.29  146 |   -1.00  269 |   -9.14  300 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Obi Toppin                =  -0.72      505  |   +0.07  169 |   -0.79  245 |   -1.11  182 |  IND
 232  Kentavious Caldwell-Pope  =  -0.79      671  |   +0.16  161 |   -0.95  263 |   -2.20  200 |  PHI
 233  Terrence Shannon Jr       =  -0.80      544  |   +0.04  171 |   -0.84  253 |   +3.13  104 |  MIN
 234  Jordan McLaughlin         =  -0.80      245  |   -1.26  295 |   +0.46  119 |   -0.95  178 |  SAS
 235  Keaton Wagler             =  -0.81      575  |   -1.27  296 |   +0.47  118 |   -5.67  255 |  LAC
 236  Dominick Barlow           =  -0.83      185  |   -1.11  282 |   +0.28  138 |   -5.80  261 |  PHI
 237  Keon Ellis                =  -0.85      504  |   -1.50  311 |   +0.65   97 |   -5.88  262 |  BKN
 238  Brandon Miller            =  -0.85      785  |   -0.15  189 |   -0.71  234 |   -4.83  242 |  CHA
 239  Luguentz Dort             =  -0.87      663  |   +0.19  158 |   -1.05  279 |   -0.91  175 |  ATL
 240  Oso Ighodaro              =  -0.87      592  |   -0.89  264 |   +0.02  174 |   -4.12  231 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Javon Small               =  -0.90      401  |   +1.79   37 |   -2.70  335 |   +0.33  158 |  MEM
 242  Tyrese Proctor            =  -0.91      484  |   +0.28  148 |   -1.19  291 |   -4.57  236 |  CLE
 243  Ousmane Dieng             =  -0.92      344  |   +1.17   71 |   -2.09  328 |   -9.23  301 |  MIL
 244  Bones Hyland              =  -0.92      503  |   +0.89   92 |   -1.81  317 |   +2.58  113 |  MIN
 245  Jared McCain              =  -0.95      801  |   +0.53  116 |   -1.48  306 |   +0.19  160 |  OKC
 246  Keyonte George            =  -0.95      985  |   -0.12  185 |   -0.83  252 |   -7.39  282 |  UTA
 247  Grant Nelson              =  -0.96      182  |   +0.36  140 |   -1.32  299 |  -10.56  314 |  BKN
 248  Jase Richardson           =  -0.98      264  |   -1.19  288 |   +0.21  148 |   -4.81  240 |  ORL
 249  Jalen Brunson             =  -1.01      985  |   -0.52  233 |   -0.49  219 |   +0.82  149 |  NYK
 250  Pelle Larsson             =  -1.02      670  |   -1.46  310 |   +0.44  120 |   +2.28  116 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Anfernee Simons           =  -1.04      610  |   -0.58  238 |   -0.45  215 |   -2.68  210 |  PHI
 252  Jose Alvarado             =  -1.05      225  |   -1.23  293 |   +0.18  151 |   -5.21  247 |  NYK
 253  Trey Murphy III           =  -1.06      667  |   -0.20  196 |   -0.85  257 |   -5.96  264 |  BKN
 254  De'Andre Hunter           =  -1.06      863  |   -1.06  279 |   +0.00  175 |  -10.22  308 |  SAC
 255  Darryn Peterson           =  -1.06      826  |   -0.99  274 |   -0.07  180 |   -7.92  288 |  UTA
 256  Anthony Black             =  -1.09      717  |   -0.18  192 |   -0.91  262 |   -1.83  195 |  ORL
 257  Jarace Walker             =  -1.09      354  |   -1.56  316 |   +0.47  117 |   -3.05  215 |  IND
 258  Saddiq Bey                =  -1.13      861  |   +0.48  121 |   -1.61  310 |   -5.51  251 |  NOP
 259  Tim Hardaway Jr.          =  -1.14      215  |   -0.27  205 |   -0.87  258 |   -3.36  221 |  MIA
 260  Leaky Black               =  -1.15      382  |   -1.98  326 |   +0.83   71 |  -10.62  316 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Miles McBride             =  -1.16      378  |   -0.69  247 |   -0.47  216 |   -1.06  181 |  NYK
 262  Sandro Mamukelashvili     =  -1.17      578  |   +0.16  160 |   -1.33  300 |   +1.45  135 |  LAL
 263  Ziaire Williams           =  -1.17      555  |   +0.78   96 |   -1.95  321 |   +2.25  117 |  LAL
 264  Jalen Johnson             =  -1.17      694  |   -1.20  291 |   +0.03  169 |   -1.77  193 |  ATL
 265  Egor Dëmin                =  -1.17      469  |   +1.13   76 |   -2.30  330 |   -5.77  260 |  BKN
 266  Mitchell Robinson         =  -1.17      418  |   -1.35  302 |   +0.18  150 |   +3.04  105 |  BOS
 267  Immanuel Quickley         =  -1.18      812  |   -0.83  258 |   -0.35  206 |   -2.46  207 |  TOR
 268  Draymond Green            =  -1.18      546  |   -2.75  338 |   +1.56   29 |   -4.48  233 |  GSW
 269  Will Richard              =  -1.19      451  |   -0.21  199 |   -0.98  264 |   -4.94  244 |  GSW
 270  Carter Bryant             =  -1.20      457  |   -0.84  260 |   -0.35  207 |   +1.66  132 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Bub Carrington            =  -1.20      345  |   +0.03  173 |   -1.23  294 |   -8.20  292 |  WAS
 272  Mikal Bridges             =  -1.21      831  |   -1.33  300 |   +0.12  159 |   +0.42  156 |  NYK
 273  Andre Drummond            =  -1.27      281  |   -1.62  318 |   +0.36  130 |   -4.18  232 |  NYK
 274  Jaime Jaquez Jr.          =  -1.29      664  |   -0.30  208 |   -0.98  266 |  -10.38  309 |  MIL
 275  Josh Giddey               =  -1.29      742  |   +0.73  101 |   -2.02  324 |   -8.09  291 |  CHI
 276  Brice Sensabaugh          =  -1.38      628  |   -0.54  235 |   -0.84  254 |   -7.78  286 |  UTA
 277  Jordan Poole              =  -1.40      502  |   -0.03  178 |   -1.37  302 |   -7.72  284 |  BKN
 278  RJ Barrett                =  -1.41      637  |   -1.13  285 |   -0.28  202 |   -4.82  241 |  TOR
 279  Deandre Ayton             =  -1.42      291  |   -0.63  242 |   -0.79  244 |  -10.17  306 |  WAS
 280  Jaylin Williams           =  -1.45      207  |   -0.43  224 |   -1.02  274 |   -6.60  272 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Caleb Wilson              =  -1.46      307  |   +0.09  167 |   -1.55  308 |  -11.94  323 |  CHI
 282  Ronald Holland II         =  -1.48      416  |   -1.55  314 |   +0.06  166 |   -1.83  194 |  DET
 283  Hugo González             =  -1.56      427  |   -2.22  333 |   +0.66   95 |   +1.25  141 |  BOS
 284  Jayson Kent               =  -1.58      248  |   -1.06  278 |   -0.52  222 |   -6.18  268 |  POR
 285  Isaac Okoro               =  -1.59      711  |   -1.34  301 |   -0.25  200 |   -7.78  285 |  CHI
 286  Nikola Vučević            =  -1.61      338  |   -0.44  225 |   -1.16  287 |   -5.55  253 |  ORL
 287  John Collins              =  -1.62      731  |   -0.89  263 |   -0.73  238 |   -0.81  173 |  DET
 288  Collin Sexton             =  -1.64      475  |   -1.19  289 |   -0.45  214 |   -0.79  171 |  LAL
 289  Malik Monk                =  -1.65      360  |   -0.94  269 |   -0.71  235 |  -13.21  331 |  SAC
 290  Rui Hachimura             =  -1.68      686  |   -0.69  248 |   -0.99  267 |   -9.68  302 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Zach LaVine               =  -1.69      649  |   -0.23  202 |   -1.46  305 |  -12.57  327 |  SAC
 292  Kel'el Ware               =  -1.74      690  |   -0.69  246 |   -1.05  278 |  -10.53  313 |  MIL
 293  Myles Turner              =  -1.75      497  |   -1.89  323 |   +0.15  155 |  -12.54  326 |  MIL
 294  Tyler Herro               =  -1.76      822  |   +0.67  107 |   -2.43  332 |  -10.84  319 |  MIL
 295  Chaney Johnson            =  -1.79      248  |   -2.53  337 |   +0.74   84 |  -14.51  333 |  BKN
 296  Josh Okogie               =  -1.82      471  |   -2.94  339 |   +1.12   53 |  -10.63  317 |  UTA
 297  Aaron Nesmith             =  -1.82      719  |   -0.95  270 |   -0.87  260 |   -3.13  217 |  IND
 298  Nolan Traore              =  -1.87      312  |   +0.21  155 |   -2.08  327 |  -10.76  318 |  BKN
 299  Royce O'Neale             =  -1.88      350  |   -1.52  312 |   -0.35  208 |  -10.45  311 |  CHA
 300  Max Strus                 =  -1.90      521  |   -1.26  294 |   -0.64  231 |  -10.57  315 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Jaxson Hayes              =  -1.90      602  |   -2.26  336 |   +0.36  128 |  -11.41  321 |  UTA
 302  Moritz Wagner             =  -1.93      309  |   -1.54  313 |   -0.40  211 |  -12.44  325 |  BKN
 303  Grayson Allen             =  -1.96      660  |   -0.74  250 |   -1.22  293 |   -6.62  273 |  CHA
 304  Jock Landale              =  -1.99      230  |   -0.75  251 |   -1.24  295 |   -9.98  305 |  ATL
 305  Payton Pritchard          =  -2.03      741  |   -1.95  325 |   -0.08  182 |   +2.33  115 |  BOS
 306  Darius Acuff Jr.          =  -2.06      991  |   -1.02  276 |   -1.04  276 |  -11.27  320 |  SAC
 307  Will Riley                =  -2.08      319  |   -1.91  324 |   -0.16  193 |  -13.61  332 |  WAS
 308  Keegan Murray             =  -2.11      522  |   -1.01  275 |   -1.09  283 |  -12.88  329 |  SAC
 309  AJ Green                  =  -2.18      459  |   -1.31  298 |   -0.87  259 |  -13.16  330 |  MIL
 310  Marvin Bagley III         =  -2.20      329  |   -0.49  227 |   -1.71  313 |  -12.01  324 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Spencer Jones             =  -2.20      195  |   -1.11  284 |   -1.08  281 |  -19.46  340 |  DEN
 312  Noah Clowney              =  -2.20      642  |   -0.13  187 |   -2.07  326 |   -8.67  299 |  BKN
 313  Sion James                =  -2.24      575  |   -2.12  331 |   -0.12  187 |   -8.20  293 |  CHA
 314  Matas Buzelis             =  -2.24      788  |   -0.21  197 |   -2.04  325 |   -8.63  298 |  CHI
 315  Devin Booker              =  -2.25      985  |   -0.51  231 |   -1.74  315 |   -5.73  258 |  PHX
 316  Dejounte Murray           =  -2.27      423  |   -0.41  222 |   -1.86  319 |  -10.21  307 |  PHX
 317  Isaiah Stewart            =  -2.28      458  |   -2.07  329 |   -0.21  197 |   -3.95  228 |  MEM
 318  Harrison Barnes           =  -2.30      371  |   -2.15  332 |   -0.16  191 |   -1.18  184 |  SAS
 319  Bennedict Mathurin        =  -2.31      189  |   -1.56  315 |   -0.75  240 |  -15.91  337 |  NOP
 320  Bogdan Bogdanović         =  -2.35      290  |   -0.04  180 |   -2.31  331 |   -4.49  235 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  DeMar DeRozan             =  -2.40      515  |   -1.19  287 |   -1.21  292 |   -8.39  297 |  DEN
 322  Jalen Green               =  -2.44      762  |   -1.07  280 |   -1.36  301 |   -8.32  295 |  NOP
 323  Derik Queen               =  -2.45      656  |   -1.37  304 |   -1.09  282 |   -8.33  296 |  NOP
 324  Bilal Coulibaly           =  -2.57      660  |   -1.38  307 |   -1.18  290 |   -9.76  303 |  WAS
 325  Kasparas Jakučionis       =  -2.58      353  |   -1.76  320 |   -0.83  250 |  -15.43  336 |  MIL
 326  Jamal Cain                =  -2.58      248  |   -2.06  328 |   -0.53  224 |  -12.72  328 |  ORL
 327  Leonard Miller            =  -2.62      217  |   -1.38  306 |   -1.24  296 |  -16.36  338 |  CHI
 328  Naji Marshall             =  -2.67      552  |   -2.24  334 |   -0.43  212 |   -5.29  249 |  DAL
 329  Kingston Flemings         =  -2.73      619  |   -0.84  259 |   -1.90  320 |   -5.63  254 |  ATL
 330  Precious Achiuwa          =  -2.77      572  |   -1.36  303 |   -1.41  303 |  -14.58  334 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Mario Hezonja             =  -2.78      411  |   -1.11  283 |   -1.67  311 |   -9.92  304 |  CLE
 332  Nate Ament                =  -2.79      478  |   +0.16  159 |   -2.95  337 |  -15.33  335 |  MIL
 333  Darius Garland            =  -3.01      869  |   +0.15  163 |   -3.16  339 |  -10.52  312 |  LAC
 334  Nique Clifford            =  -3.05      303  |   -1.37  305 |   -1.68  312 |  -11.76  322 |  OKC
 335  Jeremiah Fears            =  -3.06      923  |   -0.33  212 |   -2.72  336 |   -8.01  289 |  NOP
 336  Andrew Wiggins            =  -3.08      627  |   +0.20  156 |   -3.28  340 |   -4.49  234 |  MIA
 337  Yaxel Lendeborg           =  -3.23      892  |   -0.20  195 |   -3.03  338 |   -6.09  267 |  GSW
 338  Luke Kornet               =  -3.38      397  |   -0.79  256 |   -2.59  334 |   -6.58  271 |  SAS
 339  Lauri Markkanen           =  -3.43      422  |   -1.61  317 |   -1.82  318 |  -17.15  339 |  UTA
 340  Sidy Cissoko              =  -3.87      707  |   -4.26  341 |   +0.40  123 |   -5.19  245 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Tyus Jones                =  -4.01      187  |   -2.04  327 |   -1.97  322 |  -30.69  341 |  DEN
```
