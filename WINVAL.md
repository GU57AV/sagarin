# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-21. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 21 Monday, 433 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 184+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.6 points
per 48 minutes; pace = 97.8 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.00      888  |   +2.49   17 |   +4.52    1 |  +20.77    1 |  SAS
   2  De'Aaron Fox              =  +4.88      653  |   +2.66   12 |   +2.22   14 |  +19.30    2 |  SAS
   3  Stephen Curry             =  +4.71      450  |   +1.76   39 |   +2.95    7 |  +11.94   14 |  GSW
   4  Luka Dončić               =  +4.67      873  |   +3.73    1 |   +0.94   67 |  +11.62   16 |  LAL
   5  Alex Caruso               =  +4.24      429  |   +1.19   68 |   +3.05    6 |  +14.31    8 |  OKC
   6  Zach Edey                 =  +4.23      514  |   +0.06  170 |   +4.17    3 |  +14.90    6 |  MEM
   7  Derrick White             =  +4.10      820  |   +2.81    8 |   +1.29   40 |  +13.86    9 |  BOS
   8  Cooper Flagg              =  +3.88      908  |   +2.03   29 |   +1.85   19 |   +6.94   52 |  DAL
   9  Dylan Harper              =  +3.80      730  |   +2.15   25 |   +1.65   21 |  +15.92    4 |  SAS
  10  Paul George               =  +3.78      690  |   +2.95    5 |   +0.83   74 |  +15.57    5 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Dyson Daniels             =  +3.72      908  |   -0.47  232 |   +4.18    2 |   +6.43   59 |  ATL
  12  Walker Kessler            =  +3.69      898  |   +2.68   11 |   +1.01   61 |  +11.13   20 |  LAL
  13  Landry Shamet             =  +3.67      768  |   +1.51   50 |   +2.15   15 |   +8.84   37 |  NYK
  14  Neemias Queta             =  +3.57      609  |   +1.15   70 |   +2.42   11 |  +16.55    3 |  BOS
  15  Klay Thompson             =  +3.44      697  |   +2.91    6 |   +0.53  113 |  +10.04   28 |  MIA
  16  Karl-Anthony Towns        =  +3.39      887  |   +3.36    2 |   +0.02  170 |   +7.34   45 |  NYK
  17  Alperen Sengun            =  +3.39      863  |   +2.72    9 |   +0.67   94 |  +12.69   12 |  HOU
  18  Sam Hauser                =  +3.37      616  |   +2.65   13 |   +0.72   86 |  +14.69    7 |  BOS
  19  Cam Spencer               =  +3.36      806  |   +1.99   30 |   +1.37   36 |   +9.54   31 |  MEM
  20  Paul Reed                 =  +3.24      548  |   +1.28   63 |   +1.96   17 |  +10.84   22 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Damian Lillard            =  +3.19      540  |   +1.66   41 |   +1.53   27 |   +9.30   34 |  POR
  22  Jordan Goodwin            =  +3.13      531  |   +2.52   14 |   +0.60  104 |   +8.59   40 |  PHX
  23  Fred VanVleet             =  +3.06      713  |   +3.05    4 |   +0.00  173 |  +13.74   10 |  HOU
  24  Jaden McDaniels           =  +3.03      992  |   +1.88   35 |   +1.15   49 |   +8.87   36 |  MIN
  25  Jabari Smith Jr.          =  +2.97      914  |   +2.28   19 |   +0.69   90 |  +11.52   17 |  HOU
  26  Austin Reaves             =  +2.91      834  |   +2.51   15 |   +0.40  122 |   +9.44   33 |  LAL
  27  LaMelo Ball               =  +2.91      678  |   +0.99   85 |   +1.91   18 |  +10.21   26 |  MIN
  28  Andrew Nembhard           =  +2.83      818  |   +2.08   28 |   +0.75   83 |   +4.85   84 |  IND
  29  Stephon Castle            =  +2.83      944  |   +1.99   31 |   +0.84   72 |  +13.26   11 |  SAS
  30  Kevin Durant              =  +2.80      966  |   +2.11   26 |   +0.69   91 |  +11.43   18 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Deni Avdija               =  +2.69      897  |   +2.83    7 |   -0.14  189 |   +6.05   65 |  POR
  32  Jayson Tatum              =  +2.62      910  |   +1.36   59 |   +1.26   44 |  +10.53   24 |  BOS
  33  Patrick Williams          =  +2.56      441  |   +1.43   55 |   +1.13   51 |   +6.69   54 |  CHI
  34  Giannis Antetokounmpo     =  +2.48      870  |   +1.58   46 |   +0.90   70 |   +7.00   50 |  MIA
  35  Jamal Murray              =  +2.40      933  |   +2.27   22 |   +0.13  156 |   +5.89   68 |  DEN
  36  Jrue Holiday              =  +2.33      680  |   +2.22   24 |   +0.10  161 |   +6.38   60 |  POR
  37  Allen Graves              =  +2.29      562  |   +1.63   42 |   +0.66   96 |   +5.11   78 |  TOR
  38  Ausar Thompson            =  +2.28      809  |   +1.39   56 |   +0.89   71 |   +6.14   64 |  DET
  39  Nic Claxton               =  +2.20      411  |   +0.70  103 |   +1.50   29 |   +6.15   62 |  CHI
  40  Donovan Clingan           =  +2.17      795  |   +1.56   48 |   +0.61  103 |   +5.72   71 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Corey Kispert             =  +2.16      345  |   +1.08   76 |   +1.08   57 |  +11.68   15 |  ATL
  42  Daniss Jenkins            =  +2.15      883  |   +1.35   60 |   +0.79   77 |   +5.49   74 |  DET
  43  Baylor Scheierman         =  +2.14      548  |   -0.57  240 |   +2.71    8 |  +11.10   21 |  BOS
  44  Joan Beringer             =  +2.09      439  |   +2.09   27 |   +0.00  171 |  +10.00   29 |  MIN
  45  VJ Edgecombe              =  +2.06      963  |   +1.59   44 |   +0.47  118 |   +2.10  120 |  PHI
  46  Brandin Podziemski        =  +2.04      862  |   +1.02   82 |   +1.01   62 |   +1.69  132 |  GSW
  47  Day'Ron Sharpe            =  +2.02      723  |   +1.47   53 |   +0.55  109 |   +1.49  137 |  BKN
  48  Zuby Ejiofor              =  +2.00      335  |   +0.66  106 |   +1.34   38 |  +11.30   19 |  ATL
  49  Ryan Dunn                 =  +1.98      471  |   +0.38  137 |   +1.60   23 |   +5.78   70 |  PHX
  50  Bobby Portis Jr.          =  +1.90      533  |   +0.52  117 |   +1.37   35 |   +6.00   67 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Bennett Stirtz            =  +1.87      569  |   +0.40  134 |   +1.47   30 |   +6.04   66 |  OKC
  52  Santi Aldama              =  +1.85      297  |   +1.99   32 |   -0.14  187 |   +9.49   32 |  DAL
  53  Jahmai Mashack            =  +1.84      219  |   +0.46  120 |   +1.39   34 |  +10.25   25 |  MEM
  54  Ajay Mitchell             =  +1.83      722  |   +0.78   97 |   +1.05   60 |   +5.14   76 |  OKC
  55  Gary Payton II            =  +1.75      366  |   +0.10  167 |   +1.65   22 |   +6.98   51 |  GSW
  56  Cedric Coward             =  +1.73      889  |   +2.34   18 |   -0.61  234 |   +6.60   55 |  MEM
  57  Devin Vassell             =  +1.69      883  |   -0.06  186 |   +1.75   20 |  +12.17   13 |  SAS
  58  Sam Merrill               =  +1.66      597  |   +0.74  100 |   +0.92   69 |   +2.18  118 |  CLE
  59  Shai Gilgeous-Alexander   =  +1.65      928  |   +2.68   10 |   -1.03  275 |   +4.37   88 |  OKC
  60  Daniel Gafford            =  +1.64      647  |   +2.49   16 |   -0.86  256 |   +4.92   82 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Christian Braun           =  +1.63      844  |   +1.37   58 |   +0.26  137 |   +5.65   72 |  DEN
  62  Nikola Jokić              =  +1.62      976  |   +0.27  146 |   +1.35   37 |   +4.50   87 |  DEN
  63  Cameron Johnson           =  +1.54      668  |   +1.83   37 |   -0.29  203 |   +5.06   81 |  DEN
  64  Duncan Robinson           =  +1.52      632  |   +1.82   38 |   -0.30  204 |   +5.36   75 |  DET
  65  Zion Williamson           =  +1.52      944  |   +2.28   20 |   -0.76  248 |   -2.13  198 |  NOP
  66  Kyrie Irving              =  +1.51      615  |   +1.48   52 |   +0.03  168 |   +3.96   93 |  DAL
  67  Franz Wagner              =  +1.50      818  |   +0.80   95 |   +0.70   89 |   +2.81  110 |  ORL
  68  Trey Lyles                =  +1.49      621  |   +1.28   62 |   +0.21  145 |   +7.96   43 |  MIN
  69  Josh Green                =  +1.43      397  |   +0.43  126 |   +1.00   63 |   -0.73  172 |  UTA
  70  Ayo Dosunmu               =  +1.42      991  |   -0.86  262 |   +2.28   13 |   +6.81   53 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Herbert Jones             =  +1.38      693  |   -1.74  323 |   +3.13    5 |   -0.73  174 |  NOP
  72  Tyrese Haliburton         =  +1.38      214  |   +0.67  105 |   +0.71   87 |  +10.65   23 |  IND
  73  Quentin Grimes            =  +1.36      790  |   -0.21  202 |   +1.57   24 |   +7.24   47 |  LAL
  74  Josh Hart                 =  +1.34      755  |   -0.05  183 |   +1.39   33 |   +3.75   97 |  NYK
  75  Noa Essengue              =  +1.32      352  |   +1.50   51 |   -0.18  196 |   +4.04   91 |  CHI
  76  Taylor Hendricks          =  +1.31      455  |   +1.21   67 |   +0.10  162 |   +6.15   63 |  MEM
  77  Ryan Kalkbrenner          =  +1.29      486  |   +1.72   40 |   -0.43  215 |   +1.57  134 |  CHA
  78  Aaron Wiggins             =  +1.28      670  |   -0.28  215 |   +1.55   26 |   +4.02   92 |  ATL
  79  Goga Bitadze              =  +1.24      473  |   +0.57  116 |   +0.67   93 |   +4.70   86 |  ORL
  80  Davion Mitchell           =  +1.23      987  |   +1.96   34 |   -0.72  241 |   +4.10   90 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Trendon Watford           =  +1.22      291  |   -1.34  301 |   +2.56    9 |   +1.75  128 |  NOP
  82  Olivier-Maxence Prosper   =  +1.21      241  |   +0.62  110 |   +0.60  105 |  +10.18   27 |  MEM
  83  Ace Bailey                =  +1.21      920  |   +1.15   69 |   +0.06  163 |   -4.69  242 |  UTA
  84  Jerami Grant              =  +1.21      462  |   +1.97   33 |   -0.76  247 |   +8.45   41 |  MEM
  85  Collin Gillespie          =  +1.20      642  |   +1.07   77 |   +0.14  155 |   +3.24  104 |  PHX
  86  Onyeka Okongwu            =  +1.18      859  |   +0.86   92 |   +0.32  132 |   +2.23  117 |  ATL
  87  Scottie Barnes            =  +1.18      699  |   +0.36  138 |   +0.81   75 |   +1.72  130 |  TOR
  88  Luke Kennard              =  +1.17      393  |   +0.95   87 |   +0.22  143 |   +5.12   77 |  PHX
  89  Derrick Jones Jr.         =  +1.16      707  |   -1.17  284 |   +2.33   12 |   -4.47  238 |  DEN
  90  Tari Eason                =  +1.15      698  |   +0.05  172 |   +1.10   54 |   +8.84   38 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Jalen Slawson             =  +1.14      380  |   +0.86   91 |   +0.28  135 |   +3.72   99 |  IND
  92  Alijah Martin             =  +1.11      345  |   +0.00  178 |   +1.11   53 |   +3.58  101 |  TOR
  93  Reed Sheppard             =  +1.09      508  |   +0.78   98 |   +0.32  133 |   +9.08   35 |  HOU
  94  Jonathan Kuminga          =  +1.09      926  |   +0.17  158 |   +0.92   68 |   +6.51   57 |  MIN
  95  Isaiah Hartenstein        =  +1.07      697  |   +1.39   57 |   -0.31  205 |   +3.33  103 |  OKC
  96  Larry Nance Jr.           =  +1.07      317  |   -0.26  211 |   +1.33   39 |   +5.57   73 |  IND
  97  Jalen Suggs               =  +1.03      571  |   -0.05  185 |   +1.09   56 |   +3.78   96 |  ORL
  98  Javonte Green             =  +1.02      412  |   -0.22  205 |   +1.24   46 |   +6.34   61 |  DET
  99  Danny Wolf                =  +1.00      576  |   +0.41  129 |   +0.59  106 |   +0.26  158 |  BKN
 100  Jaylen Clark              =  +1.00      208  |   +0.22  155 |   +0.78   78 |   +9.63   30 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Desmond Bane              =  +0.99      918  |   +0.78   96 |   +0.21  146 |   +2.52  113 |  ORL
 102  Isaiah Joe                =  +0.96      446  |   +1.02   80 |   -0.07  177 |   +4.86   83 |  DET
 103  Keldon Johnson            =  +0.94      582  |   +0.44  123 |   +0.50  116 |   +8.60   39 |  SAS
 104  Gui Santos                =  +0.94      512  |   +2.27   21 |   -1.33  302 |   +1.83  126 |  GSW
 105  Kris Murray               =  +0.87      536  |   -1.63  317 |   +2.50   10 |   +7.21   48 |  MEM
 106  Pascal Siakam             =  +0.87      886  |   +0.44  122 |   +0.43  119 |   +1.74  129 |  IND
 107  Toumani Camara            =  +0.87      923  |   +0.08  168 |   +0.80   76 |   +3.74   98 |  POR
 108  Jakob Poeltl              =  +0.81      647  |   +1.02   81 |   -0.21  198 |   +1.19  145 |  TOR
 109  Bryce McGowens            =  +0.80      255  |   +0.26  148 |   +0.54  111 |   -0.05  164 |  NOP
 110  Nikola Jović              =  +0.78      299  |   +0.23  153 |   +0.55  110 |   +5.08   79 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Pete Nance                =  +0.77      292  |   +1.55   49 |   -0.78  250 |   -4.20  236 |  MIL
 112  Thomas Bryant             =  +0.76      305  |   +1.13   71 |   -0.37  210 |   +1.55  135 |  CLE
 113  Collin Murray-Boyles      =  +0.74      529  |   +1.58   47 |   -0.84  255 |   +1.29  141 |  TOR
 114  Gradey Dick               =  +0.73      318  |   -0.24  210 |   +0.97   64 |   -0.99  179 |  LAC
 115  Craig Porter Jr.          =  +0.69      251  |   +0.07  169 |   +0.62  102 |   +2.83  109 |  CLE
 116  Mo Bamba                  =  +0.69      341  |   +0.44  124 |   +0.25  139 |   -1.95  197 |  UTA
 117  Alex Sarr                 =  +0.68      738  |   -0.54  237 |   +1.22   47 |   -3.61  227 |  WAS
 118  Joel Embiid               =  +0.68      668  |   +0.03  176 |   +0.64  100 |   +1.17  146 |  PHI
 119  Ty Jerome                 =  +0.66      554  |   -0.07  190 |   +0.73   84 |   +4.32   89 |  MEM
 120  LeBron James              =  +0.64      756  |   +0.59  111 |   +0.05  166 |   +0.54  153 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Coby White                =  +0.61      523  |   +1.86   36 |   -1.25  295 |   -2.35  201 |  CHA
 122  Dennis Schröder           =  +0.60      409  |   -0.66  248 |   +1.25   45 |   -0.54  170 |  CHA
 123  Kyle Filipowski           =  +0.57      204  |   +0.20  157 |   +0.36  127 |   +1.24  144 |  UTA
 124  Bam Adebayo               =  +0.56      970  |   +1.29   61 |   -0.73  242 |   +3.43  102 |  MIA
 125  Tristan da Silva          =  +0.54      782  |   +0.65  108 |   -0.11  184 |   +1.41  139 |  ORL
 126  Jake LaRavia              =  +0.54      750  |   -0.23  207 |   +0.77   82 |   +6.51   58 |  LAL
 127  Nickeil Alexander-Walker  =  +0.52      892  |   +0.39  136 |   +0.13  157 |   +0.78  151 |  ATL
 128  Morez Johnson Jr.         =  +0.51      487  |   -0.76  255 |   +1.27   42 |   +2.39  114 |  DAL
 129  Matisse Thybulle          =  +0.48      657  |   +0.31  143 |   +0.17  150 |   +7.94   44 |  LAL
 130  Miles Bridges             =  +0.43      865  |   +1.09   74 |   -0.66  235 |   -2.46  205 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Jordan Hawkins            =  +0.41      242  |   +0.91   90 |   -0.50  228 |   +1.41  138 |  CHI
 132  Wendell Carter Jr.        =  +0.41      848  |   -0.00  179 |   +0.41  120 |   +1.54  136 |  ORL
 133  Ja'Kobe Walter            =  +0.39      880  |   +1.12   72 |   -0.74  243 |   -0.43  167 |  TOR
 134  Cade Cunningham           =  +0.34      524  |   +0.42  128 |   -0.08  180 |   +2.86  108 |  DET
 135  Isaiah Collier            =  +0.34      314  |   -0.61  244 |   +0.96   66 |   -2.68  210 |  UTA
 136  Marcus Smart              =  +0.34      512  |   -0.88  264 |   +1.22   48 |   +7.28   46 |  HOU
 137  Jevon Carter              =  +0.33      301  |   -0.06  187 |   +0.39  124 |   +3.64  100 |  ORL
 138  Josh Dix                  =  +0.32      190  |   -0.07  189 |   +0.39  125 |   +1.99  122 |  OKC
 139  Tyler Kolek               =  +0.31      308  |   +0.40  133 |   -0.09  182 |   +4.79   85 |  NYK
 140  Naz Reid                  =  +0.28      928  |   -0.49  233 |   +0.77   81 |   -2.97  213 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Amen Thompson             =  +0.26      910  |   +0.65  107 |   -0.40  212 |   +7.98   42 |  HOU
 142  Charles Bassey            =  +0.17      474  |   -0.56  238 |   +0.73   85 |   +0.01  163 |  GSW
 143  Kris Dunn                 =  +0.16      631  |   -0.93  267 |   +1.09   55 |   -4.76  245 |  DEN
 144  Mikel Brown Jr.           =  +0.15      634  |   -0.50  234 |   +0.66   97 |   -2.55  208 |  BKN
 145  Julian Strawther          =  +0.14      193  |   +0.32  141 |   -0.19  197 |   -0.73  173 |  DEN
 146  Luka Garza                =  +0.12      362  |   +0.92   88 |   -0.80  251 |   +5.82   69 |  BOS
 147  Dean Wade                 =  +0.11      445  |   +1.00   83 |   -0.88  259 |   +0.07  161 |  PHI
 148  Jaylen Brown              =  +0.09      589  |   -0.62  245 |   +0.71   88 |   +0.88  148 |  PHI
 149  Christian Anderson        =  +0.08      439  |   -0.46  230 |   +0.54  112 |   -1.86  195 |  CHA
 150  Tre Jones                 =  +0.08      588  |   -1.19  289 |   +1.28   41 |   -1.37  187 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Scoot Henderson           =  +0.08      736  |   -1.49  309 |   +1.57   25 |   +1.89  124 |  POR
 152  OG Anunoby                =  +0.08      772  |   -0.22  204 |   +0.29  134 |   +2.17  119 |  NYK
 153  Donovan Mitchell          =  +0.04      985  |   +2.23   23 |   -2.19  334 |   -1.73  191 |  CLE
 154  Kelly Oubre Jr.           =  +0.02      709  |   +1.44   54 |   -1.42  308 |   +1.16  147 |  IND
 155  Khaman Maluach            =  -0.03      587  |   +1.05   79 |   -1.08  282 |   -1.42  188 |  PHX
 156  Isaiah Jackson            =  -0.03      418  |   +1.24   66 |   -1.28  297 |   -7.04  276 |  LAC
 157  Kyle Kuzma                =  -0.05      691  |   -0.70  250 |   +0.65   99 |   -8.08  293 |  MIL
 158  Kevin Huerter             =  -0.05      731  |   -2.03  330 |   +1.98   16 |   +1.88  125 |  DET
 159  Al Horford                =  -0.06      413  |   -3.45  343 |   +3.39    4 |   -1.22  182 |  GSW
 160  Aaron Gordon              =  -0.08      671  |   +0.62  109 |   -0.70  239 |   +3.00  107 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Buddy Hield               =  -0.10      519  |   +0.12  163 |   -0.22  199 |   -2.50  207 |  CHI
 162  Emanuel Sharp             =  -0.11      484  |   -0.77  256 |   +0.66   95 |   -7.74  289 |  SAC
 163  Peyton Watson             =  -0.11      677  |   -0.35  224 |   +0.24  142 |   -1.66  190 |  CLE
 164  Norman Powell             =  -0.11      562  |   -0.32  219 |   +0.21  144 |   -6.14  266 |  CHI
 165  Georges Niang             =  -0.11      505  |   -0.31  218 |   +0.20  148 |   +0.27  156 |  GSW
 166  Jarrett Allen             =  -0.12      760  |   +0.40  132 |   -0.52  229 |   -1.94  196 |  CLE
 167  Tidjane Salaün            =  -0.12      317  |   -0.04  182 |   -0.08  181 |   -3.06  217 |  CHA
 168  Dylan Cardwell            =  -0.12      239  |   -0.70  251 |   +0.57  108 |   -6.67  271 |  SAC
 169  Braden Smith              =  -0.14      243  |   -1.27  294 |   +1.13   52 |   -3.29  223 |  IND
 170  Caleb Martin              =  -0.14      462  |   +1.58   45 |   -1.73  321 |   +3.22  105 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Zaccharie Risacher        =  -0.16      654  |   -1.60  315 |   +1.44   31 |   +0.52  154 |  DAL
 172  Dillon Brooks             =  -0.16      787  |   +1.00   84 |   -1.16  287 |   -3.88  234 |  PHX
 173  James Harden              =  -0.17      947  |   -0.33  221 |   +0.16  153 |   -2.30  199 |  CLE
 174  Kenrich Williams          =  -0.18      638  |   -1.01  274 |   +0.83   73 |   +1.70  131 |  OKC
 175  Adem Bona                 =  -0.19      301  |   -0.17  194 |   -0.02  175 |   -3.06  216 |  PHI
 176  P.J. Washington           =  -0.22      672  |   -0.33  222 |   +0.11  159 |   -0.22  165 |  DAL
 177  Jaylon Tyson              =  -0.23      385  |   +0.15  160 |   -0.38  211 |   -2.82  212 |  CLE
 178  Jamal Shead               =  -0.24      654  |   +0.81   94 |   -1.04  277 |   -0.62  171 |  TOR
 179  Obi Toppin                =  -0.25      525  |   +0.16  159 |   -0.41  213 |   +0.14  160 |  IND
 180  Myron Gardner             =  -0.25      214  |   -0.27  213 |   +0.02  169 |   +0.70  152 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Jamison Battle            =  -0.26      528  |   +0.24  150 |   -0.50  227 |   -0.37  166 |  TOR
 182  CJ McCollum               =  -0.27      369  |   -0.11  191 |   -0.17  192 |   +1.99  123 |  ATL
 183  Julius Randle             =  -0.28      978  |   +0.71  101 |   -0.98  266 |   -3.13  218 |  BKN
 184  Cameron Boozer            =  -0.28      512  |   +1.11   73 |   -1.39  305 |   +3.95   94 |  MEM
 185  Svi Mykhailiuk            =  -0.30      504  |   -0.15  193 |   -0.14  188 |   -5.50  254 |  UTA
 186  Tre Johnson               =  -0.30      488  |   -0.17  195 |   -0.14  186 |   -5.70  258 |  WAS
 187  Grant Williams            =  -0.32      301  |   +0.12  162 |   -0.45  217 |   -3.26  222 |  CHA
 188  Rudy Gobert               =  -0.33      853  |   -1.47  308 |   +1.14   50 |   +5.06   80 |  MIN
 189  Brook Lopez               =  -0.35      672  |   -1.12  278 |   +0.77   79 |   -6.52  268 |  LAC
 190  Brandon Williams          =  -0.36      334  |   +3.22    3 |   -3.58  344 |   -2.45  204 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Jay Huff                  =  -0.36      312  |   -1.32  297 |   +0.96   65 |   -1.29  185 |  IND
 192  Ryan Conwell              =  -0.37      540  |   -0.34  223 |   -0.03  176 |   +1.77  127 |  MIA
 193  Trae Young                =  -0.37      988  |   -0.29  216 |   -0.08  179 |   -5.73  260 |  WAS
 194  Karlo Matković            =  -0.38      320  |   -0.71  252 |   +0.34  129 |   -4.72  244 |  NOP
 195  Evan Mobley               =  -0.38      617  |   +0.04  174 |   -0.42  214 |   -2.60  209 |  CLE
 196  Walter Clayton Jr.        =  -0.39      432  |   +0.14  161 |   -0.53  231 |   +1.36  140 |  DAL
 197  De'Anthony Melton         =  -0.41      558  |   +1.25   65 |   -1.65  317 |   -2.39  202 |  GSW
 198  Michael Porter Jr.        =  -0.41      935  |   +1.06   78 |   -1.48  309 |   -3.66  230 |  NOP
 199  Ja Morant                 =  -0.43      417  |   +0.04  175 |   -0.47  221 |   +0.31  155 |  POR
 200  Kobe Sanders              =  -0.43      518  |   +0.42  127 |   -0.86  257 |   -6.33  267 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Gary Trent Jr.            =  -0.45      201  |   -0.39  225 |   -0.07  178 |   -8.71  301 |  MIL
 202  Jusuf Nurkić              =  -0.46      236  |   +0.58  113 |   -1.03  276 |   -6.71  272 |  UTA
 203  Jabari Walker             =  -0.46      341  |   -0.58  241 |   +0.13  158 |   -3.16  219 |  PHI
 204  Scotty Pippen Jr.         =  -0.46      186  |   -1.73  322 |   +1.26   43 |   -0.80  175 |  MEM
 205  Ryan Rollins              =  -0.47      751  |   -0.98  270 |   +0.52  114 |   -8.42  298 |  MIL
 206  Quenton Jackson           =  -0.48      441  |   -0.88  265 |   +0.40  123 |   -1.17  181 |  IND
 207  Max Christie              =  -0.49      386  |   -0.63  246 |   +0.14  154 |   -1.25  183 |  DAL
 208  Terrence Shannon Jr       =  -0.49      568  |   +0.28  145 |   -0.77  249 |   +3.82   95 |  MIN
 209  T.J. McConnell            =  -0.50      224  |   +0.22  156 |   -0.72  240 |   -2.79  211 |  IND
 210  Aday Mara                 =  -0.50      546  |   +0.44  125 |   -0.94  263 |   +1.24  143 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Daeqwon Plowden           =  -0.53      185  |   -0.24  209 |   -0.29  202 |   -9.74  306 |  SAC
 212  Jordan Walsh              =  -0.58      416  |   -0.42  227 |   -0.16  191 |   +6.57   56 |  BOS
 213  Jaylen Wells              =  -0.59      780  |   -2.02  328 |   +1.43   32 |   +2.31  116 |  MEM
 214  Keon Ellis                =  -0.60      526  |   -1.18  286 |   +0.59  107 |   -4.72  243 |  BKN
 215  Anthony Davis             =  -0.60      867  |   +0.49  119 |   -1.09  283 |   -5.95  262 |  WAS
 216  Kyshawn George            =  -0.61      975  |   +0.67  104 |   -1.28  298 |   -5.70  259 |  WAS
 217  Ivica Zubac               =  -0.61      623  |   +0.41  130 |   -1.02  271 |   -1.36  186 |  IND
 218  Khris Middleton           =  -0.62      306  |   -0.67  249 |   +0.05  167 |   -6.64  270 |  WAS
 219  Marcus Sasser             =  -0.63      192  |   -0.18  198 |   -0.44  216 |   -5.22  252 |  DAL
 220  Oso Ighodaro              =  -0.63      615  |   -0.61  242 |   -0.02  174 |   -3.32  224 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jalen Smith               =  -0.64      613  |   +0.35  139 |   -0.99  268 |   -7.17  278 |  CHI
 222  Robert Williams III       =  -0.65      374  |   +0.71  102 |   -1.36  303 |   -2.31  200 |  POR
 223  AJ Dybantsa               =  -0.66      863  |   -0.32  220 |   -0.34  208 |   -7.06  277 |  WAS
 224  Jose Alvarado             =  -0.66      254  |   -1.14  281 |   +0.48  117 |   -3.00  214 |  NYK
 225  Yves Missi                =  -0.68      386  |   -1.18  285 |   +0.51  115 |   -7.33  281 |  NOP
 226  Micah Peavy               =  -0.70      303  |   -0.97  269 |   +0.27  136 |   -0.83  177 |  OKC
 227  Grant Nelson              =  -0.71      206  |   +0.40  135 |   -1.11  284 |   -7.21  280 |  BKN
 228  Kentavious Caldwell-Pope  =  -0.71      693  |   -0.22  206 |   -0.49  226 |   -2.40  203 |  PHI
 229  Brandon Ingram            =  -0.73      351  |   -0.98  271 |   +0.26  138 |  -10.01  310 |  LAC
 230  Julian Champagnie         =  -0.78      884  |   +0.28  144 |   -1.06  280 |   +7.05   49 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Baba Miller               =  -0.78      252  |   +0.45  121 |   -1.23  292 |   -7.42  284 |  LAC
 232  Meleek Thomas             =  -0.80      550  |   +1.26   64 |   -2.06  331 |   -3.19  221 |  CLE
 233  Domantas Sabonis          =  -0.81      843  |   +0.57  115 |   -1.38  304 |  -11.26  320 |  SAC
 234  Luguentz Dort             =  -0.82      663  |   +0.23  152 |   -1.05  278 |   -0.91  178 |  ATL
 235  Zach Collins              =  -0.82      187  |   -0.29  217 |   -0.53  232 |   -8.62  299 |  CHI
 236  Anthony Black             =  -0.83      745  |   +0.12  164 |   -0.94  264 |   -0.51  168 |  ORL
 237  Bones Hyland              =  -0.88      503  |   +0.95   86 |   -1.83  323 |   +2.58  112 |  MIN
 238  Tyrese Proctor            =  -0.89      484  |   +0.34  140 |   -1.23  293 |   -4.57  241 |  CLE
 239  Trevon Brazile            =  -0.90      450  |   -0.72  253 |   -0.18  194 |   -3.18  220 |  DEN
 240  Brayden Burries           =  -0.91      765  |   +0.11  165 |   -1.02  272 |   -9.61  305 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Ousmane Dieng             =  -0.92      371  |   +1.08   75 |   -2.00  330 |   -9.38  304 |  MIL
 242  Keyonte George            =  -0.93      985  |   -0.06  188 |   -0.87  258 |   -7.38  283 |  UTA
 243  Jarred Vanderbilt         =  -0.93      222  |   -1.26  293 |   +0.33  130 |   -3.71  231 |  LAL
 244  Jared McCain              =  -0.94      801  |   +0.58  114 |   -1.51  311 |   +0.19  159 |  OKC
 245  Javon Small               =  -0.95      415  |   +1.60   43 |   -2.55  337 |   +0.26  157 |  MEM
 246  Tyrese Maxey              =  -0.96      983  |   +0.11  166 |   -1.06  281 |   -1.83  193 |  PHI
 247  Egor Dëmin                =  -0.96      499  |   +0.92   89 |   -1.88  325 |   -4.44  237 |  BKN
 248  Jalen Brunson             =  -0.98      985  |   -0.45  229 |   -0.53  230 |   +0.82  150 |  NYK
 249  Moussa Diabaté            =  -0.98      740  |   -2.03  329 |   +1.05   59 |   -5.67  257 |  CHA
 250  Carter Bryant             =  -0.99      484  |   -0.51  235 |   -0.49  225 |   +2.66  111 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Rui Hachimura             =  -1.01      708  |   -0.27  212 |   -0.74  244 |   -7.54  285 |  DEN
 252  Jordan McLaughlin         =  -1.01      259  |   -1.25  291 |   +0.25  140 |   -1.26  184 |  SAS
 253  Trey Murphy III           =  -1.05      667  |   -0.04  180 |   -1.01  270 |   -5.96  263 |  BKN
 254  Darryn Peterson           =  -1.07      826  |   -0.96  268 |   -0.11  185 |   -7.92  292 |  UTA
 255  Jordan Poole              =  -1.08      520  |   +0.40  131 |   -1.49  310 |   -6.94  275 |  BKN
 256  Miles McBride             =  -1.12      378  |   -0.65  247 |   -0.47  220 |   -1.06  180 |  NYK
 257  Jarace Walker             =  -1.12      354  |   -1.53  312 |   +0.41  121 |   -3.05  215 |  IND
 258  Dominick Barlow           =  -1.13      199  |   -1.33  298 |   +0.21  147 |   -7.65  287 |  PHI
 259  Mitchell Robinson         =  -1.16      418  |   -1.34  300 |   +0.18  149 |   +3.04  106 |  BOS
 260  Brandon Miller            =  -1.16      816  |   -0.18  197 |   -0.98  267 |   -5.02  250 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Pelle Larsson             =  -1.16      703  |   -1.53  313 |   +0.37  126 |   +2.08  121 |  MIA
 262  Tim Hardaway Jr.          =  -1.17      215  |   -0.28  214 |   -0.89  261 |   -3.36  225 |  MIA
 263  Jalen Johnson             =  -1.18      694  |   -1.19  287 |   +0.00  172 |   -1.77  192 |  ATL
 264  Immanuel Quickley         =  -1.18      812  |   -0.82  259 |   -0.36  209 |   -2.46  206 |  TOR
 265  Bub Carrington            =  -1.19      345  |   +0.06  171 |   -1.24  294 |   -8.20  294 |  WAS
 266  Jase Richardson           =  -1.20      276  |   -1.31  295 |   +0.11  160 |   -5.16  251 |  ORL
 267  Jaime Jaquez Jr.          =  -1.20      664  |   -0.23  208 |   -0.97  265 |  -10.38  312 |  MIL
 268  Will Richard              =  -1.21      451  |   -0.21  201 |   -1.01  269 |   -4.94  249 |  GSW
 269  Draymond Green            =  -1.22      546  |   -2.74  341 |   +1.51   28 |   -4.48  239 |  GSW
 270  James Wiseman             =  -1.25      184  |   -2.02  327 |   +0.77   80 |   -8.94  303 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Andre Drummond            =  -1.28      281  |   -1.61  316 |   +0.33  131 |   -4.18  235 |  NYK
 272  Mikal Bridges             =  -1.28      867  |   -1.34  302 |   +0.06  165 |   +0.02  162 |  NYK
 273  Josh Giddey               =  -1.31      777  |   +0.83   93 |   -2.14  332 |   -7.73  288 |  CHI
 274  Anfernee Simons           =  -1.32      624  |   -0.83  260 |   -0.49  224 |   -3.62  228 |  PHI
 275  Saddiq Bey                =  -1.32      887  |   +0.23  154 |   -1.55  313 |   -5.93  261 |  NOP
 276  Ziaire Williams           =  -1.33      578  |   +0.59  112 |   -1.92  327 |   +1.67  133 |  LAL
 277  Sandro Mamukelashvili     =  -1.37      589  |   +0.04  173 |   -1.41  306 |   +0.85  149 |  LAL
 278  Brice Sensabaugh          =  -1.39      628  |   -0.51  236 |   -0.88  260 |   -7.78  290 |  UTA
 279  Deandre Ayton             =  -1.41      291  |   -0.61  243 |   -0.80  252 |  -10.17  311 |  WAS
 280  Isaac Okoro               =  -1.41      736  |   -1.16  283 |   -0.25  200 |   -7.38  282 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  De'Andre Hunter           =  -1.43      890  |   -1.15  282 |   -0.27  201 |  -11.35  322 |  SAC
 282  Grayson Allen             =  -1.43      696  |   -0.41  226 |   -1.02  273 |   -4.87  248 |  CHA
 283  Ronald Holland II         =  -1.43      416  |   -1.50  310 |   +0.06  164 |   -1.83  194 |  DET
 284  Jaylin Williams           =  -1.45      207  |   -0.42  228 |   -1.03  274 |   -6.60  269 |  OKC
 285  RJ Barrett                =  -1.45      637  |   -1.13  279 |   -0.32  206 |   -4.82  246 |  TOR
 286  Keaton Wagler             =  -1.50      606  |   -1.66  319 |   +0.16  152 |   -7.79  291 |  LAC
 287  Malik Monk                =  -1.53      379  |   -0.78  257 |   -0.74  245 |  -12.83  331 |  SAC
 288  Nikola Vučević            =  -1.54      364  |   -0.21  203 |   -1.33  301 |   -3.86  232 |  ORL
 289  Caleb Wilson              =  -1.55      307  |   +0.01  177 |   -1.56  314 |  -11.94  327 |  CHI
 290  Hugo González             =  -1.55      427  |   -2.21  335 |   +0.65   98 |   +1.25  142 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  John Collins              =  -1.61      731  |   -0.86  263 |   -0.75  246 |   -0.81  176 |  DET
 292  Zach LaVine               =  -1.61      667  |   -0.19  200 |   -1.42  307 |  -12.92  333 |  SAC
 293  Leaky Black               =  -1.63      397  |   -2.32  339 |   +0.69   92 |  -12.67  330 |  SAC
 294  Tyler Herro               =  -1.67      822  |   +0.75   99 |   -2.42  336 |  -10.84  318 |  MIL
 295  Matas Buzelis             =  -1.70      819  |   +0.23  151 |   -1.94  328 |   -7.55  286 |  CHI
 296  Myles Turner              =  -1.73      497  |   -1.89  324 |   +0.16  151 |  -12.54  329 |  MIL
 297  Jayson Kent               =  -1.73      269  |   -1.06  276 |   -0.68  236 |   -6.78  273 |  POR
 298  Noah Clowney              =  -1.74      666  |   -0.05  184 |   -1.69  319 |   -7.21  279 |  BKN
 299  Moritz Wagner             =  -1.79      326  |   -1.32  296 |   -0.47  222 |  -11.12  319 |  BKN
 300  Dejounte Murray           =  -1.80      454  |   -0.17  196 |   -1.63  316 |   -8.62  300 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Devin Booker              =  -1.81     1022  |   -0.18  199 |   -1.63  315 |   -4.85  247 |  PHX
 302  Josh Okogie               =  -1.86      471  |   -2.93  342 |   +1.07   58 |  -10.63  316 |  UTA
 303  Collin Sexton             =  -1.88      487  |   -1.19  288 |   -0.69  237 |   -1.48  189 |  LAL
 304  Keegan Murray             =  -1.89      522  |   -0.99  272 |   -0.90  262 |  -12.88  332 |  SAC
 305  Jaxson Hayes              =  -1.91      602  |   -2.25  337 |   +0.34  128 |  -11.41  323 |  UTA
 306  Chaney Johnson            =  -1.91      248  |   -2.55  340 |   +0.64  101 |  -14.86  337 |  BKN
 307  Nolan Traore              =  -1.91      312  |   +0.25  149 |   -2.17  333 |  -10.76  317 |  BKN
 308  Aaron Nesmith             =  -1.96      752  |   -1.26  292 |   -0.70  238 |   -3.50  226 |  IND
 309  Royce O'Neale             =  -1.96      350  |   -1.51  311 |   -0.45  218 |  -10.45  314 |  CHA
 310  Jock Landale              =  -1.97      230  |   -0.74  254 |   -1.23  291 |   -9.98  309 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Marvin Bagley III         =  -1.98      348  |   -0.46  231 |   -1.52  312 |  -10.38  313 |  DEN
 312  Max Strus                 =  -2.03      541  |   -1.46  306 |   -0.57  233 |  -11.35  321 |  LAC
 313  Payton Pritchard          =  -2.04      741  |   -1.94  326 |   -0.10  183 |   +2.33  115 |  BOS
 314  Will Riley                =  -2.07      319  |   -1.89  325 |   -0.18  195 |  -13.61  334 |  WAS
 315  Kel'el Ware               =  -2.11      715  |   -0.86  261 |   -1.25  296 |  -11.44  324 |  MIL
 316  DeMar DeRozan             =  -2.17      532  |   -1.12  277 |   -1.06  279 |   -6.86  274 |  DEN
 317  Harrison Barnes           =  -2.20      377  |   -2.05  331 |   -0.15  190 |   -0.53  169 |  SAS
 318  Bennedict Mathurin        =  -2.28      189  |   -1.47  307 |   -0.81  253 |  -15.91  340 |  NOP
 319  Sion James                =  -2.29      575  |   -2.12  334 |   -0.17  193 |   -8.20  295 |  CHA
 320  Spencer Jones             =  -2.31      204  |   -1.14  280 |   -1.17  289 |  -18.86  343 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Darius Acuff Jr.          =  -2.31     1020  |   -1.01  273 |   -1.30  299 |  -12.17  328 |  SAC
 322  Bogdan Bogdanović         =  -2.37      290  |   -0.04  181 |   -2.33  335 |   -4.49  240 |  HOU
 323  Nate Ament                =  -2.40      497  |   +0.50  118 |   -2.89  340 |  -14.28  336 |  MIL
 324  Isaiah Stewart            =  -2.43      479  |   -2.09  333 |   -0.33  207 |   -3.87  233 |  MEM
 325  Jamal Cain                =  -2.52      254  |   -2.07  332 |   -0.45  219 |  -11.85  326 |  ORL
 326  AJ Green                  =  -2.52      490  |   -1.35  303 |   -1.17  288 |  -14.03  335 |  MIL
 327  Bilal Coulibaly           =  -2.53      660  |   -1.33  299 |   -1.19  290 |   -9.76  307 |  WAS
 328  Kasparas Jakučionis       =  -2.54      353  |   -1.71  321 |   -0.83  254 |  -15.43  339 |  MIL
 329  Jalen Green               =  -2.56      796  |   -1.45  305 |   -1.11  285 |   -8.30  297 |  NOP
 330  Naji Marshall             =  -2.69      552  |   -2.22  336 |   -0.48  223 |   -5.29  253 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Kingston Flemings         =  -2.71      619  |   -0.80  258 |   -1.91  326 |   -5.63  255 |  ATL
 332  Derik Queen               =  -2.77      672  |   -1.63  318 |   -1.13  286 |   -8.91  302 |  NOP
 333  Andrew Wiggins            =  -2.77      645  |   +0.26  147 |   -3.03  341 |   -3.66  229 |  MIA
 334  Mario Hezonja             =  -2.80      411  |   -1.05  275 |   -1.75  322 |   -9.92  308 |  CLE
 335  Precious Achiuwa          =  -2.92      596  |   -1.23  290 |   -1.69  318 |  -15.23  338 |  SAC
 336  Leonard Miller            =  -3.00      226  |   -1.69  320 |   -1.31  300 |  -18.04  342 |  CHI
 337  Nique Clifford            =  -3.06      303  |   -1.36  304 |   -1.70  320 |  -11.76  325 |  OKC
 338  Darius Garland            =  -3.06      869  |   +0.31  142 |   -3.37  343 |  -10.52  315 |  LAC
 339  Jeremiah Fears            =  -3.22      959  |   -0.57  239 |   -2.65  339 |   -8.28  296 |  NOP
 340  Yaxel Lendeborg           =  -3.24      892  |   -0.15  192 |   -3.09  342 |   -6.09  264 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Lauri Markkanen           =  -3.43      422  |   -1.57  314 |   -1.86  324 |  -17.15  341 |  UTA
 342  Luke Kornet               =  -3.53      419  |   -0.93  266 |   -2.60  338 |   -6.12  265 |  SAS
 343  Sidy Cissoko              =  -3.98      731  |   -4.23  344 |   +0.24  141 |   -5.66  256 |  POR
 344  Tyus Jones                =  -4.20      192  |   -2.25  338 |   -1.95  329 |  -31.02  344 |  DEN
```
