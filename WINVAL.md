# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-15. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 15 Tuesday, 381 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 165+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.8 points
per 48 minutes; pace = 97.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.03      792  |   +2.66    8 |   +4.36    1 |  +21.70    1 |  SAS
   2  De'Aaron Fox              =  +4.88      653  |   +2.51   13 |   +2.36   10 |  +19.31    2 |  SAS
   3  Alex Caruso               =  +4.47      421  |   +1.47   47 |   +2.99    7 |  +14.59    9 |  OKC
   4  Dylan Harper              =  +4.37      600  |   +2.45   15 |   +1.93   16 |  +18.72    3 |  SAS
   5  Stephen Curry             =  +4.30      386  |   +1.17   66 |   +3.13    6 |  +11.94   16 |  GSW
   6  Zach Edey                 =  +4.25      429  |   +0.41  130 |   +3.83    3 |  +16.48    4 |  MEM
   7  Luka Dončić               =  +4.18      765  |   +2.95    4 |   +1.23   54 |  +11.61   17 |  LAL
   8  Sam Hauser                =  +3.67      545  |   +2.60   11 |   +1.08   60 |  +15.91    6 |  BOS
   9  Karl-Anthony Towns        =  +3.48      782  |   +3.15    2 |   +0.33  121 |   +8.69   42 |  NYK
  10  Dyson Daniels             =  +3.39      806  |   -0.48  230 |   +3.88    2 |   +6.56   63 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Cam Spencer               =  +3.38      677  |   +2.20   22 |   +1.18   58 |  +11.05   21 |  MEM
  12  Cooper Flagg              =  +3.38      795  |   +1.45   49 |   +1.92   18 |   +6.32   66 |  DAL
  13  Derrick White             =  +3.37      757  |   +2.13   24 |   +1.24   52 |  +12.82   12 |  BOS
  14  Paul Reed                 =  +3.37      530  |   +1.57   41 |   +1.80   21 |  +11.98   15 |  DET
  15  Landry Shamet             =  +3.29      739  |   +1.37   55 |   +1.92   17 |   +8.66   43 |  NYK
  16  Neemias Queta             =  +3.22      569  |   +1.05   77 |   +2.18   12 |  +15.67    7 |  BOS
  17  Paul George               =  +3.19      636  |   +2.22   20 |   +0.97   66 |  +14.59    8 |  BOS
  18  Fred VanVleet             =  +3.17      628  |   +2.95    5 |   +0.22  138 |  +13.56   11 |  HOU
  19  Damian Lillard            =  +3.15      540  |   +1.58   39 |   +1.57   31 |   +9.31   37 |  POR
  20  Jaden McDaniels           =  +3.07      882  |   +1.45   48 |   +1.61   27 |  +10.83   25 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Kevin Durant              =  +2.86      872  |   +2.21   21 |   +0.65   90 |  +10.88   24 |  HOU
  22  Alperen Sengun            =  +2.83      767  |   +2.37   19 |   +0.46  109 |  +11.41   19 |  HOU
  23  Deni Avdija               =  +2.82      789  |   +2.93    6 |   -0.10  185 |   +6.80   61 |  POR
  24  Walker Kessler            =  +2.78      765  |   +2.09   25 |   +0.69   86 |  +10.05   31 |  LAL
  25  Daniss Jenkins            =  +2.71      785  |   +1.29   59 |   +1.42   40 |   +7.30   58 |  DET
  26  Ausar Thompson            =  +2.69      720  |   +1.24   62 |   +1.44   38 |   +7.78   53 |  DET
  27  Patrick Williams          =  +2.64      350  |   +1.36   56 |   +1.29   49 |   +8.34   47 |  CHI
  28  Giannis Antetokounmpo     =  +2.62      742  |   +1.58   40 |   +1.04   63 |   +7.04   60 |  MIA
  29  Klay Thompson             =  +2.61      591  |   +2.82    7 |   -0.21  192 |   +8.72   40 |  MIA
  30  Jabari Smith Jr.          =  +2.59      849  |   +1.91   30 |   +0.68   87 |  +10.31   28 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jayson Tatum              =  +2.57      804  |   +0.98   79 |   +1.58   30 |  +10.38   27 |  BOS
  32  Austin Reaves             =  +2.56      684  |   +2.14   23 |   +0.42  115 |   +9.49   36 |  LAL
  33  LaMelo Ball               =  +2.37      572  |   +0.22  149 |   +2.15   13 |  +12.10   14 |  MIN
  34  Cedric Coward             =  +2.37      765  |   +3.14    3 |   -0.77  240 |   +8.36   46 |  MEM
  35  Jonathan Kuminga          =  +2.32      826  |   +0.90   86 |   +1.42   39 |  +10.07   30 |  MIN
  36  Jamal Murray              =  +2.28      829  |   +1.97   29 |   +0.31  128 |   +5.93   72 |  DEN
  37  Ajay Mitchell             =  +2.26      681  |   +0.81   96 |   +1.45   37 |   +5.49   78 |  OKC
  38  Goga Bitadze              =  +2.26      384  |   +1.52   44 |   +0.73   79 |   +9.09   38 |  ORL
  39  Ayo Dosunmu               =  +2.24      886  |   -0.69  248 |   +2.93    8 |   +9.73   34 |  MIN
  40  Andrew Nembhard           =  +2.23      682  |   +1.66   36 |   +0.57   99 |   +4.20   91 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Jahmai Mashack            =  +2.22      180  |   +0.45  124 |   +1.77   24 |  +16.24    5 |  MEM
  42  Corey Kispert             =  +2.17      268  |   +0.69  107 |   +1.48   35 |  +13.95   10 |  ATL
  43  Jrue Holiday              =  +2.10      618  |   +2.39   17 |   -0.29  200 |   +6.21   68 |  POR
  44  Kyrie Irving              =  +2.07      595  |   +1.55   42 |   +0.52  102 |   +4.89   84 |  DAL
  45  Allen Graves              =  +2.06      473  |   +1.66   37 |   +0.40  117 |   +5.60   76 |  TOR
  46  Luke Kennard              =  +2.05      361  |   +1.41   51 |   +0.64   91 |   +8.01   49 |  PHX
  47  Daniel Gafford            =  +2.01      570  |   +2.42   16 |   -0.41  211 |   +5.61   75 |  DAL
  48  Trendon Watford           =  +2.01      243  |   -0.80  256 |   +2.81    9 |   +6.14   70 |  NOP
  49  Day'Ron Sharpe            =  +2.00      635  |   +1.39   53 |   +0.61   96 |   +1.05  141 |  BKN
  50  Taylor Hendricks          =  +2.00      398  |   +1.49   46 |   +0.51  103 |  +10.22   29 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Stephon Castle            =  +2.00      817  |   +1.68   35 |   +0.32  122 |  +12.29   13 |  SAS
  52  Donovan Clingan           =  +1.95      713  |   +1.21   64 |   +0.73   80 |   +5.65   74 |  POR
  53  Joan Beringer             =  +1.92      439  |   +2.06   26 |   -0.14  186 |  +10.00   32 |  MIN
  54  Ryan Dunn                 =  +1.92      393  |   +0.52  116 |   +1.40   44 |   +6.20   69 |  PHX
  55  Collin Gillespie          =  +1.86      642  |   +1.38   54 |   +0.48  107 |   +3.24  104 |  PHX
  56  Zion Williamson           =  +1.82      803  |   +2.61   10 |   -0.79  243 |   -0.86  172 |  NOP
  57  Herbert Jones             =  +1.78      621  |   -1.60  312 |   +3.39    5 |   +0.61  154 |  NOP
  58  Brandin Podziemski        =  +1.78      760  |   +0.75  102 |   +1.03   64 |   +1.72  137 |  GSW
  59  Aaron Wiggins             =  +1.67      659  |   -0.17  189 |   +1.84   20 |   +4.86   85 |  ATL
  60  Zuby Ejiofor              =  +1.65      279  |   +0.24  146 |   +1.40   43 |  +11.40   20 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Quentin Grimes            =  +1.64      670  |   -0.31  217 |   +1.95   15 |   +8.46   45 |  LAL
  62  VJ Edgecombe              =  +1.64      886  |   +0.97   80 |   +0.66   89 |   +1.69  138 |  PHI
  63  Jerami Grant              =  +1.63      374  |   +2.47   14 |   -0.84  247 |  +10.98   22 |  MEM
  64  Baylor Scheierman         =  +1.60      500  |   -0.48  229 |   +2.08   14 |   +9.98   33 |  BOS
  65  Davion Mitchell           =  +1.56      885  |   +1.82   33 |   -0.25  195 |   +4.41   88 |  MIA
  66  Bobby Portis Jr.          =  +1.54      465  |   +0.25  144 |   +1.30   48 |   +5.25   81 |  MIA
  67  Trey Lyles                =  +1.47      556  |   +1.34   57 |   +0.13  151 |   +8.97   39 |  MIN
  68  Duncan Robinson           =  +1.43      539  |   +1.33   58 |   +0.10  155 |   +6.60   62 |  DET
  69  Devin Vassell             =  +1.38      790  |   -0.23  202 |   +1.61   28 |  +11.49   18 |  SAS
  70  Bennett Stirtz            =  +1.38      490  |   +0.03  166 |   +1.35   46 |   +5.10   83 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Tyrese Haliburton         =  +1.37      195  |   +0.73  103 |   +0.63   93 |  +10.45   26 |  IND
  72  Josh Hart                 =  +1.36      653  |   -0.42  224 |   +1.78   22 |   +4.27   90 |  NYK
  73  Christian Braun           =  +1.34      759  |   +1.41   52 |   -0.07  181 |   +5.19   82 |  DEN
  74  Cameron Johnson           =  +1.32      592  |   +2.02   27 |   -0.70  234 |   +4.42   87 |  DEN
  75  Santi Aldama              =  +1.31      218  |   +1.15   67 |   +0.16  147 |   +8.12   48 |  DAL
  76  Pete Nance                =  +1.27      196  |   +2.37   18 |   -1.10  273 |   +0.61  153 |  MIL
  77  Josh Green                =  +1.26      397  |   +0.42  129 |   +0.84   72 |   -0.73  170 |  UTA
  78  Jordan Goodwin            =  +1.25      433  |   +1.29   60 |   -0.04  175 |   +3.94   98 |  PHX
  79  Tristan da Silva          =  +1.24      657  |   +1.86   32 |   -0.62  229 |   +3.07  109 |  ORL
  80  Gui Santos                =  +1.23      436  |   +2.64    9 |   -1.40  304 |   +2.94  112 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Franz Wagner              =  +1.21      818  |   +0.60  111 |   +0.61   97 |   +2.82  117 |  ORL
  82  Scottie Barnes            =  +1.19      672  |   +0.24  145 |   +0.95   67 |   +1.85  133 |  TOR
  83  Javonte Green             =  +1.17      405  |   -0.24  204 |   +1.41   41 |   +7.17   59 |  DET
  84  Isaiah Joe                =  +1.17      388  |   +1.06   76 |   +0.11  154 |   +6.50   64 |  DET
  85  Georges Niang             =  +1.16      460  |   +0.35  135 |   +0.82   74 |   +3.92   99 |  GSW
  86  Kris Murray               =  +1.12      423  |   -1.09  284 |   +2.21   11 |   +8.70   41 |  MEM
  87  Aaron Gordon              =  +1.12      648  |   +1.09   73 |   +0.03  165 |   +5.32   80 |  DEN
  88  Noa Essengue              =  +1.12      330  |   +1.17   65 |   -0.05  178 |   +2.69  120 |  CHI
  89  Tyler Kolek               =  +1.12      262  |   +1.08   74 |   +0.04  163 |   +9.59   35 |  NYK
  90  Gradey Dick               =  +1.10      255  |   +0.43  128 |   +0.67   88 |   +3.09  108 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Olivier-Maxence Prosper   =  +1.08      224  |   +0.53  114 |   +0.55  100 |  +10.93   23 |  MEM
  92  Onyeka Okongwu            =  +1.01      768  |   +0.81   97 |   +0.20  142 |   +2.23  126 |  ATL
  93  Keldon Johnson            =  +1.00      582  |   +0.27  141 |   +0.72   81 |   +8.61   44 |  SAS
  94  Isaiah Hartenstein        =  +0.97      637  |   +0.91   85 |   +0.05  160 |   +2.82  116 |  OKC
  95  Toumani Camara            =  +0.96      816  |   +0.18  152 |   +0.78   75 |   +4.12   92 |  POR
  96  Nic Claxton               =  +0.96      319  |   +0.04  165 |   +0.91   70 |   +3.44  102 |  CHI
  97  Jakob Poeltl              =  +0.95      602  |   +1.14   68 |   -0.19  191 |   +1.77  135 |  TOR
  98  Nikola Jović              =  +0.93      220  |   +0.78   98 |   +0.14  148 |   +5.84   73 |  MIA
  99  Tari Eason                =  +0.92      624  |   -0.27  213 |   +1.19   57 |   +7.81   52 |  HOU
 100  Ryan Rollins              =  +0.91      633  |   -0.47  228 |   +1.38   45 |   -4.93  240 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Jalen Suggs               =  +0.90      452  |   -0.09  182 |   +0.99   65 |   +3.96   97 |  ORL
 102  Alijah Martin             =  +0.85      297  |   -0.07  180 |   +0.92   69 |   +3.05  110 |  TOR
 103  Gary Payton II            =  +0.83      306  |   -0.36  220 |   +1.20   56 |   +4.08   95 |  GSW
 104  Shai Gilgeous-Alexander   =  +0.78      825  |   +2.01   28 |   -1.23  287 |   +2.92  113 |  OKC
 105  Ace Bailey                =  +0.76      826  |   +0.48  121 |   +0.27  135 |   -4.68  237 |  UTA
 106  Isaiah Collier            =  +0.75      277  |   -0.49  231 |   +1.24   53 |   +0.52  156 |  UTA
 107  Desmond Bane              =  +0.74      788  |   +0.70  106 |   +0.05  162 |   +2.58  121 |  ORL
 108  Jalen Slawson             =  +0.71      303  |   +0.31  138 |   +0.41  116 |   +2.53  123 |  IND
 109  Matisse Thybulle          =  +0.71      603  |   +0.52  115 |   +0.19  144 |   +7.55   55 |  LAL
 110  Brandon Ingram            =  +0.71      262  |   -0.23  201 |   +0.94   68 |   -4.05  225 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Jordan Hawkins            =  +0.70      228  |   +0.97   81 |   -0.27  198 |   +2.32  125 |  CHI
 112  Kyle Filipowski           =  +0.69      197  |   +0.19  151 |   +0.50  105 |   +2.77  118 |  UTA
 113  Larry Nance Jr.           =  +0.66      286  |   -0.83  260 |   +1.49   33 |   +3.29  103 |  IND
 114  Alex Sarr                 =  +0.64      663  |   -0.10  183 |   +0.74   78 |   -3.43  217 |  WAS
 115  Mo Bamba                  =  +0.63      335  |   +0.39  131 |   +0.23  136 |   -1.39  183 |  UTA
 116  Derrick Jones Jr.         =  +0.61      648  |   -0.61  238 |   +1.22   55 |   -5.41  246 |  LAC
 117  Luka Garza                =  +0.61      324  |   +0.78  101 |   -0.17  190 |   +7.99   50 |  BOS
 118  Coby White                =  +0.59      434  |   +1.55   43 |   -0.96  263 |   -3.06  212 |  CHA
 119  Pascal Siakam             =  +0.56      755  |   +0.26  143 |   +0.30  131 |   +1.17  140 |  IND
 120  Bam Adebayo               =  +0.56      826  |   +1.60   38 |   -1.04  268 |   +3.14  106 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Reed Sheppard             =  +0.56      446  |   +0.78   99 |   -0.22  193 |   +7.53   56 |  HOU
 122  Scoot Henderson           =  +0.56      653  |   -1.09  285 |   +1.65   26 |   +2.74  119 |  POR
 123  Danny Wolf                =  +0.54      478  |   +0.49  119 |   +0.05  161 |   -1.48  185 |  BKN
 124  Nikola Jokić              =  +0.53      871  |   +0.06  161 |   +0.47  108 |   +2.94  111 |  DEN
 125  Wendell Carter Jr.        =  +0.50      766  |   -0.26  209 |   +0.76   77 |   +1.73  136 |  ORL
 126  Josh Dix                  =  +0.50      173  |   +0.19  150 |   +0.31  126 |   +3.52  100 |  OKC
 127  Ty Jerome                 =  +0.49      554  |   -0.38  222 |   +0.87   71 |   +4.32   89 |  MEM
 128  Thomas Bryant             =  +0.48      248  |   +0.44  125 |   +0.04  164 |   +0.49  157 |  CLE
 129  Charles Bassey            =  +0.48      402  |   -0.24  203 |   +0.71   82 |   +0.78  148 |  GSW
 130  Collin Murray-Boyles      =  +0.45      470  |   +1.00   78 |   -0.55  222 |   +0.79  147 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Jaylen Brown              =  +0.43      532  |   -0.62  242 |   +1.05   62 |   +2.04  127 |  PHI
 132  Aday Mara                 =  +0.42      464  |   +0.59  112 |   -0.17  189 |   +3.45  101 |  OKC
 133  Morez Johnson Jr.         =  +0.40      414  |   -0.86  262 |   +1.26   51 |   +0.94  143 |  DAL
 134  Nickeil Alexander-Walker  =  +0.37      791  |   +0.38  133 |   -0.01  170 |   +0.80  146 |  ATL
 135  Kobe Sanders              =  +0.36      420  |   +0.28  140 |   +0.09  156 |   -2.56  204 |  LAC
 136  Craig Porter Jr.          =  +0.31      165  |   +0.01  170 |   +0.30  130 |   +0.32  159 |  CLE
 137  Joel Embiid               =  +0.30      637  |   -0.47  227 |   +0.77   76 |   +0.56  155 |  PHI
 138  Brook Lopez               =  +0.29      584  |   -1.12  288 |   +1.40   42 |   -4.23  228 |  LAC
 139  Brandon Williams          =  +0.24      281  |   +3.71    1 |   -3.47  339 |   +0.71  150 |  GSW
 140  Marcus Smart              =  +0.23      449  |   -0.95  267 |   +1.18   59 |   +6.44   65 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Bryce McGowens            =  +0.23      211  |   +0.64  108 |   -0.42  212 |   -1.11  174 |  NOP
 142  Khaman Maluach            =  +0.16      490  |   +1.42   50 |   -1.26  292 |   -1.15  175 |  PHX
 143  Max Christie              =  +0.15      358  |   -0.05  178 |   +0.21  141 |   +0.70  152 |  DAL
 144  Cade Cunningham           =  +0.15      524  |   +0.50  118 |   -0.35  206 |   +2.86  114 |  DET
 145  Braden Smith              =  +0.15      237  |   -1.13  289 |   +1.28   50 |   -1.95  196 |  IND
 146  LeBron James              =  +0.14      684  |   +0.13  155 |   +0.01  167 |   -0.39  167 |  PHI
 147  Emanuel Sharp             =  +0.13      413  |   -0.21  195 |   +0.34  120 |   -7.08  267 |  SAC
 148  Mohamed Diawara           =  +0.08      178  |   +0.32  136 |   -0.24  194 |   +4.12   93 |  NYK
 149  OG Anunoby                =  +0.07      671  |   -0.25  207 |   +0.32  123 |   +2.58  122 |  NYK
 150  Al Horford                =  +0.06      358  |   -3.43  338 |   +3.49    4 |   -0.45  168 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Jusuf Nurkić              =  +0.05      168  |   +0.64  109 |   -0.59  225 |   -3.52  219 |  UTA
 152  Jaylon Tyson              =  +0.05      382  |   +0.31  137 |   -0.26  197 |   -2.48  203 |  CLE
 153  Mikel Brown Jr.           =  +0.05      539  |   -0.23  200 |   +0.28  134 |   -3.63  221 |  BKN
 154  James Harden              =  +0.04      809  |   +0.05  163 |   -0.01  171 |   -2.85  209 |  CLE
 155  Julian Champagnie         =  +0.04      754  |   +0.94   84 |   -0.90  253 |   +7.92   51 |  SAS
 156  Rudy Gobert               =  +0.02      759  |   -1.76  320 |   +1.78   23 |   +7.42   57 |  MIN
 157  Meleek Thomas             =  +0.02      471  |   +1.72   34 |   -1.70  312 |   -1.58  190 |  CLE
 158  Dillon Brooks             =  +0.02      746  |   +1.13   69 |   -1.11  275 |   -4.66  236 |  PHX
 159  Dominick Barlow           =  +0.01      167  |   -0.36  219 |   +0.37  118 |   -1.42  184 |  PHI
 160  Jordan Walsh              =  +0.01      355  |   -0.30  216 |   +0.32  124 |   +7.66   54 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Dean Wade                 =  +0.01      401  |   +1.22   63 |   -1.20  284 |   +0.43  158 |  PHI
 162  Kelly Oubre Jr.           =  +0.00      600  |   +1.27   61 |   -1.27  293 |   +0.81  145 |  IND
 163  Anthony Black             =  -0.00      627  |   +0.36  134 |   -0.36  207 |   +1.03  142 |  ORL
 164  Jamison Battle            =  -0.01      506  |   +0.57  113 |   -0.58  224 |   +0.01  161 |  TOR
 165  Sandro Mamukelashvili     =  -0.01      533  |   +0.89   87 |   -0.90  254 |   +3.97   96 |  LAL
 166  GG Jackson                =  -0.02      180  |   +2.54   12 |   -2.56  332 |   +6.32   67 |  MEM
 167  Christian Anderson        =  -0.04      363  |   -0.55  233 |   +0.51  104 |   -3.86  223 |  CHA
 168  Moussa Diabaté            =  -0.04      642  |   -1.36  304 |   +1.32   47 |   -4.75  239 |  CHA
 169  Tidjane Salaün            =  -0.11      258  |   -0.29  215 |   +0.18  146 |   -4.62  235 |  CHA
 170  Tre Jones                 =  -0.11      511  |   -1.18  292 |   +1.07   61 |   -2.76  207 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Hugo González             =  -0.11      378  |   -1.57  309 |   +1.46   36 |   +5.57   77 |  BOS
 172  Jake LaRavia              =  -0.12      618  |   -0.94  266 |   +0.83   73 |   +5.34   79 |  LAL
 173  Kyshawn George            =  -0.12      879  |   +0.89   88 |   -1.01  266 |   -4.99  241 |  WAS
 174  Keon Ellis                =  -0.13      461  |   -0.66  244 |   +0.53  101 |   -3.77  222 |  BKN
 175  Ryan Conwell              =  -0.13      454  |   -0.27  214 |   +0.14  150 |   +1.87  132 |  MIA
 176  Grant Williams            =  -0.14      228  |   +0.50  117 |   -0.63  231 |   -4.56  233 |  CHA
 177  Peyton Watson             =  -0.14      603  |   -0.56  234 |   +0.43  113 |   -2.32  200 |  CLE
 178  Norman Powell             =  -0.16      444  |   -0.17  190 |   +0.01  168 |   -7.03  265 |  CHI
 179  Kentavious Caldwell-Pope  =  -0.17      655  |   +0.72  104 |   -0.89  250 |   -1.20  177 |  PHI
 180  P.J. Washington           =  -0.20      672  |   -0.03  175 |   -0.17  187 |   -0.22  166 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Svi Mykhailiuk            =  -0.23      443  |   -0.19  191 |   -0.04  176 |   -4.38  230 |  UTA
 182  Sam Merrill               =  -0.24      479  |   -0.21  194 |   -0.03  173 |   -2.98  211 |  CLE
 183  Trevon Brazile            =  -0.26      420  |   -0.61  239 |   +0.35  119 |   -2.12  199 |  DEN
 184  Myron Gardner             =  -0.27      196  |   -0.20  193 |   -0.07  182 |   +0.28  160 |  MIA
 185  Ryan Kalkbrenner          =  -0.27      396  |   +0.78  100 |   -1.06  270 |   -5.09  243 |  CHA
 186  Kevin Huerter             =  -0.28      646  |   -2.19  332 |   +1.91   19 |   +1.95  130 |  DET
 187  Donovan Mitchell          =  -0.28      844  |   +1.51   45 |   -1.79  316 |   -3.13  213 |  CLE
 188  Miles Bridges             =  -0.29      730  |   +0.48  120 |   -0.77  239 |   -4.41  231 |  PHX
 189  Trae Young                =  -0.31      882  |   -0.06  179 |   -0.26  196 |   -5.56  249 |  WAS
 190  CJ McCollum               =  -0.33      369  |   -0.24  205 |   -0.09  184 |   +1.99  128 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Michael Porter Jr.        =  -0.33      812  |   +0.85   91 |   -1.18  282 |   -3.37  216 |  NOP
 192  Quenton Jackson           =  -0.33      441  |   -0.78  252 |   +0.45  111 |   -1.17  176 |  IND
 193  Bones Hyland              =  -0.34      484  |   +0.95   83 |   -1.29  294 |   +4.60   86 |  MIN
 194  Dylan Cardwell            =  -0.34      215  |   -0.96  270 |   +0.61   95 |   -7.71  276 |  SAC
 195  Caleb Martin              =  -0.36      374  |   +0.96   82 |   -1.31  297 |   +1.81  134 |  DAL
 196  Karlo Matković            =  -0.39      320  |   -0.83  259 |   +0.43  112 |   -4.73  238 |  NOP
 197  Ja'Kobe Walter            =  -0.39      782  |   +0.83   93 |   -1.23  286 |   -1.50  187 |  TOR
 198  Kris Dunn                 =  -0.39      579  |   -1.10  286 |   +0.71   83 |   -5.84  253 |  LAC
 199  Buddy Hield               =  -0.41      452  |   -0.01  173 |   -0.41  210 |   -4.57  234 |  CHI
 200  Kyle Kuzma                =  -0.42      631  |   -1.00  274 |   +0.59   98 |   -8.27  287 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Keyonte George            =  -0.42      894  |   +0.16  153 |   -0.59  226 |   -6.07  258 |  UTA
 202  Amen Thompson             =  -0.44      826  |   +0.44  126 |   -0.88  249 |   +6.14   71 |  HOU
 203  Jabari Walker             =  -0.46      335  |   -0.57  235 |   +0.11  152 |   -2.80  208 |  PHI
 204  Ivica Zubac               =  -0.47      517  |   +0.24  147 |   -0.71  235 |   -1.39  182 |  IND
 205  Javon Small               =  -0.47      351  |   +1.90   31 |   -2.37  328 |   +3.18  105 |  MEM
 206  Jarrett Allen             =  -0.48      645  |   +0.48  122 |   -0.96  262 |   -3.30  215 |  CLE
 207  Isaiah Jackson            =  -0.48      390  |   +0.82   95 |   -1.30  295 |   -7.85  278 |  LAC
 208  Cameron Boozer            =  -0.49      492  |   +1.11   70 |   -1.60  310 |   +4.10   94 |  MEM
 209  Jevon Carter              =  -0.49      248  |   -0.70  250 |   +0.21  140 |   -0.09  165 |  ORL
 210  Naz Reid                  =  -0.53      780  |   -1.23  294 |   +0.70   85 |   -5.54  248 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Jarred Vanderbilt         =  -0.53      200  |   -1.02  276 |   +0.49  106 |   -1.30  180 |  LAL
 212  Obi Toppin                =  -0.54      443  |   -0.01  172 |   -0.53  219 |   -1.27  179 |  IND
 213  Walter Clayton Jr.        =  -0.55      389  |   +0.06  160 |   -0.62  228 |   -0.08  164 |  DAL
 214  Dennis Schröder           =  -0.56      334  |   -0.87  263 |   +0.31  129 |   -6.03  255 |  CHA
 215  Micah Peavy               =  -0.58      303  |   -0.80  257 |   +0.22  137 |   -0.83  171 |  OKC
 216  Jaylen Wells              =  -0.60      698  |   -2.19  331 |   +1.59   29 |   +2.86  115 |  MEM
 217  Ja Morant                 =  -0.60      325  |   +0.02  168 |   -0.62  230 |   -0.57  169 |  POR
 218  Robert Williams III       =  -0.61      329  |   +0.85   92 |   -1.45  307 |   -1.98  198 |  POR
 219  Jay Huff                  =  -0.61      282  |   -0.79  255 |   +0.18  145 |   -2.59  205 |  IND
 220  Anfernee Simons           =  -0.62      598  |   -0.19  192 |   -0.42  213 |   -1.92  195 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Anthony Davis             =  -0.62      794  |   +0.30  139 |   -0.92  255 |   -5.70  251 |  WAS
 222  De'Anthony Melton         =  -0.65      558  |   +1.10   72 |   -1.75  314 |   -2.39  202 |  GSW
 223  Kenrich Williams          =  -0.68      552  |   -1.30  298 |   +0.61   94 |   -0.07  163 |  OKC
 224  Jalen Smith               =  -0.75      561  |   +0.38  132 |   -1.13  276 |   -8.22  286 |  CHI
 225  Zaccharie Risacher        =  -0.78      573  |   -2.26  333 |   +1.48   34 |   -1.73  191 |  DAL
 226  Will Richard              =  -0.79      401  |   -0.09  181 |   -0.70  233 |   -3.51  218 |  GSW
 227  Evan Mobley               =  -0.81      481  |   -0.78  253 |   -0.03  172 |   -5.16  245 |  CLE
 228  Immanuel Quickley         =  -0.82      717  |   -0.23  199 |   -0.59  227 |   -1.52  188 |  TOR
 229  Tyrese Proctor            =  -0.82      481  |   +0.43  127 |   -1.26  291 |   -4.31  229 |  CLE
 230  Jamal Shead               =  -0.83      576  |   +0.09  156 |   -0.92  256 |   -1.97  197 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Brice Sensabaugh          =  -0.85      563  |   -0.41  223 |   -0.45  214 |   -6.03  256 |  UTA
 232  Daeqwon Plowden           =  -0.87      166  |   -0.37  221 |   -0.50  217 |  -12.66  322 |  SAC
 233  Brandon Miller            =  -0.87      698  |   -0.14  186 |   -0.73  236 |   -5.86  254 |  CHA
 234  De'Andre Hunter           =  -0.89      756  |   -0.95  268 |   +0.06  159 |  -10.27  305 |  SAC
 235  Saddiq Bey                =  -0.90      797  |   +0.87   89 |   -1.76  315 |   -5.16  244 |  NOP
 236  Keaton Wagler             =  -0.90      497  |   -1.11  287 |   +0.22  139 |   -5.44  247 |  LAC
 237  Tre Johnson               =  -0.90      462  |   -0.59  237 |   -0.30  201 |   -7.70  275 |  WAS
 238  Adem Bona                 =  -0.91      272  |   -0.59  236 |   -0.32  202 |   -6.21  260 |  PHI
 239  Marcus Sasser             =  -0.92      181  |   -0.27  212 |   -0.65  232 |   -7.71  277 |  DAL
 240  Domantas Sabonis          =  -0.92      727  |   -0.14  187 |   -0.78  241 |  -11.13  311 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Pelle Larsson             =  -0.92      584  |   -1.21  293 |   +0.29  133 |   +1.44  139 |  MIA
 242  Jordan McLaughlin         =  -0.93      208  |   -1.07  283 |   +0.14  149 |   -2.94  210 |  SAS
 243  Josh Okogie               =  -0.94      433  |   -2.50  335 |   +1.55   32 |   -7.24  272 |  UTA
 244  Max Strus                 =  -0.96      439  |   -0.90  265 |   -0.06  179 |   -8.03  282 |  LAC
 245  Mikal Bridges             =  -0.96      764  |   -1.27  296 |   +0.31  127 |   +0.77  149 |  NYK
 246  Yves Missi                =  -0.96      305  |   -1.41  306 |   +0.45  110 |   -8.13  283 |  NOP
 247  Tyrese Maxey              =  -0.97      914  |   -0.03  176 |   -0.94  261 |   -1.75  193 |  PHI
 248  AJ Dybantsa               =  -0.99      758  |   -0.62  240 |   -0.38  208 |   -7.60  274 |  WAS
 249  Jarace Walker             =  -1.00      343  |   -1.63  315 |   +0.63   92 |   -3.15  214 |  IND
 250  Mitchell Robinson         =  -1.01      354  |   -1.33  300 |   +0.31  125 |   +2.51  124 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  RJ Barrett                =  -1.02      529  |   -0.74  251 |   -0.28  199 |   -4.12  226 |  TOR
 252  T.J. McConnell            =  -1.03      176  |   -0.22  198 |   -0.80  244 |   -8.21  285 |  IND
 253  Kel'el Ware               =  -1.03      594  |   -0.25  206 |   -0.79  242 |   -9.32  297 |  MIL
 254  Draymond Green            =  -1.05      521  |   -2.75  337 |   +1.70   25 |   -3.89  224 |  GSW
 255  Trey Murphy III           =  -1.05      566  |   +0.15  154 |   -1.20  283 |   -6.90  263 |  BKN
 256  Jalen Brunson             =  -1.06      909  |   -0.67  246 |   -0.39  209 |   +0.71  151 |  NYK
 257  Terrence Shannon Jr       =  -1.07      544  |   +0.09  157 |   -1.16  280 |   +3.13  107 |  MIN
 258  Luguentz Dort             =  -1.07      567  |   +0.26  142 |   -1.34  299 |   -1.49  186 |  ATL
 259  Bogdan Bogdanović         =  -1.10      274  |   +0.71  105 |   -1.81  317 |   -0.01  162 |  HOU
 260  Khris Middleton           =  -1.14      264  |   -0.21  196 |   -0.93  259 |   -9.31  296 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Josh Giddey               =  -1.15      659  |   +1.07   75 |   -2.23  327 |   -8.66  289 |  CHI
 262  Julius Randle             =  -1.16      846  |   +0.48  123 |   -1.63  311 |   -5.07  242 |  BKN
 263  Miles McBride             =  -1.19      378  |   -0.64  243 |   -0.55  221 |   -1.06  173 |  NYK
 264  Carter Bryant             =  -1.22      379  |   -0.11  185 |   -1.11  274 |   +0.88  144 |  SAS
 265  Tim Hardaway Jr.          =  -1.24      180  |   -0.26  208 |   -0.99  264 |   -5.83  252 |  MIA
 266  Egor Dëmin                =  -1.25      423  |   +0.83   94 |   -2.08  324 |   -6.06  257 |  BKN
 267  Jalen Johnson             =  -1.26      694  |   -1.33  301 |   +0.07  157 |   -1.77  194 |  ATL
 268  Bub Carrington            =  -1.28      310  |   +0.05  164 |   -1.33  298 |   -9.17  294 |  WAS
 269  Andre Drummond            =  -1.29      281  |   -1.58  311 |   +0.30  132 |   -4.18  227 |  NYK
 270  Ziaire Williams           =  -1.29      491  |   +1.10   71 |   -2.39  329 |   +1.90  131 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Jayson Kent               =  -1.29      196  |   -0.97  272 |   -0.33  203 |   -6.63  262 |  POR
 272  Ousmane Dieng             =  -1.31      275  |   +0.63  110 |   -1.93  319 |  -11.23  312 |  MIL
 273  Noah Clowney              =  -1.32      587  |   +0.07  158 |   -1.39  302 |   -7.05  266 |  BKN
 274  Caleb Wilson              =  -1.34      307  |   +0.07  159 |   -1.41  306 |  -11.94  316 |  CHI
 275  Jose Alvarado             =  -1.34      207  |   -1.30  299 |   -0.04  174 |   -7.12  269 |  NYK
 276  Jordan Poole              =  -1.41      450  |   +0.00  171 |   -1.41  305 |   -8.16  284 |  BKN
 277  Jaylin Williams           =  -1.43      169  |   -0.50  232 |   -0.92  257 |   -9.28  295 |  OKC
 278  Rui Hachimura             =  -1.43      634  |   -0.21  197 |   -1.22  285 |   -8.99  293 |  LAC
 279  Darryn Peterson           =  -1.46      826  |   -1.01  275 |   -0.45  215 |   -7.92  280 |  UTA
 280  Zach LaVine               =  -1.50      559  |   -0.26  210 |   -1.24  288 |  -12.64  321 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Jase Richardson           =  -1.51      256  |   -1.62  313 |   +0.11  153 |   -7.10  268 |  ORL
 282  Jared McCain              =  -1.51      711  |   +0.02  167 |   -1.54  308 |   -1.22  178 |  OKC
 283  Jaime Jaquez Jr.          =  -1.54      664  |   -0.46  226 |   -1.09  272 |  -10.39  306 |  MIL
 284  Aaron Nesmith             =  -1.55      632  |   -1.04  280 |   -0.52  218 |   -3.59  220 |  IND
 285  Malik Monk                =  -1.55      320  |   -0.82  258 |   -0.74  237 |  -14.06  328 |  SAC
 286  Tyler Herro               =  -1.57      794  |   +0.86   90 |   -2.43  330 |   -9.96  302 |  MIL
 287  Brayden Burries           =  -1.57      634  |   -0.26  211 |   -1.31  296 |  -11.27  313 |  MIL
 288  Deandre Ayton             =  -1.64      271  |   -0.79  254 |   -0.85  248 |  -11.96  317 |  WAS
 289  Ronald Holland II         =  -1.65      361  |   -1.57  310 |   -0.08  183 |   -2.38  201 |  DET
 290  Royce O'Neale             =  -1.68      350  |   -1.34  302 |   -0.34  205 |  -10.46  307 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Isaiah Stewart            =  -1.71      395  |   -1.74  319 |   +0.03  166 |   -1.74  192 |  MEM
 292  Jaxson Hayes              =  -1.72      540  |   -2.13  328 |   +0.42  114 |  -10.54  309 |  UTA
 293  Marvin Bagley III         =  -1.75      298  |   -0.34  218 |   -1.40  303 |  -10.47  308 |  DEN
 294  Chaney Johnson            =  -1.81      248  |   -2.51  336 |   +0.71   84 |  -14.33  329 |  BKN
 295  Myles Turner              =  -1.82      497  |   -1.89  322 |   +0.07  158 |  -12.55  319 |  MIL
 296  AJ Green                  =  -1.83      403  |   -0.70  249 |   -1.13  277 |  -12.60  320 |  MIL
 297  Keegan Murray             =  -1.85      510  |   -1.03  277 |   -0.82  245 |  -12.24  318 |  SAC
 298  Leaky Black               =  -1.88      347  |   -2.07  325 |   +0.20  143 |  -13.76  326 |  SAC
 299  Nolan Traore              =  -1.91      312  |   +0.22  148 |   -2.13  325 |  -10.77  310 |  BKN
 300  Moritz Wagner             =  -1.97      290  |   -1.03  278 |   -0.94  260 |  -12.80  323 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Oso Ighodaro              =  -1.99      526  |   -1.64  316 |   -0.34  204 |   -8.02  281 |  PHX
 302  Quinten Post              =  -2.00      166  |   -0.01  174 |   -1.99  320 |   -9.74  299 |  MEM
 303  Darius Acuff Jr.          =  -2.01      887  |   -1.00  273 |   -1.00  265 |  -11.67  315 |  SAC
 304  Jock Landale              =  -2.01      177  |   -0.96  269 |   -1.05  269 |  -13.13  324 |  ATL
 305  Jalen Green               =  -2.07      667  |   -1.14  290 |   -0.93  258 |   -8.74  290 |  NOP
 306  Collin Sexton             =  -2.08      424  |   -1.06  281 |   -1.02  267 |   -2.74  206 |  LAL
 307  John Collins              =  -2.10      641  |   -1.27  295 |   -0.83  246 |   -1.57  189 |  DET
 308  DeMar DeRozan             =  -2.14      481  |   -1.06  282 |   -1.07  271 |   -7.58  273 |  DEN
 309  Payton Pritchard          =  -2.14      679  |   -1.97  324 |   -0.17  188 |   +1.95  129 |  BOS
 310  Harrison Barnes           =  -2.14      337  |   -2.09  326 |   -0.05  177 |   -1.31  181 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Derik Queen               =  -2.17      598  |   -1.03  279 |   -1.13  278 |   -7.88  279 |  NOP
 312  Nikola Vučević            =  -2.21      262  |   -0.97  271 |   -1.24  289 |   -8.95  291 |  ORL
 313  Sion James                =  -2.22      558  |   -2.15  330 |   -0.07  180 |   -8.95  292 |  CHA
 314  Isaac Okoro               =  -2.29      626  |   -1.81  321 |   -0.48  216 |  -10.10  304 |  CHI
 315  Spencer Jones             =  -2.31      195  |   -1.16  291 |   -1.15  279 |  -19.48  338 |  DEN
 316  Bennedict Mathurin        =  -2.37      189  |   -1.62  314 |   -0.74  238 |  -15.92  332 |  NOP
 317  Will Riley                =  -2.39      241  |   -1.50  307 |   -0.89  252 |  -17.91  335 |  WAS
 318  Leonard Miller            =  -2.40      189  |   -1.51  308 |   -0.89  251 |  -17.97  336 |  CHI
 319  Devin Booker              =  -2.49      874  |   -0.45  225 |   -2.04  322 |   -7.19  271 |  PHX
 320  Matas Buzelis             =  -2.52      710  |   -0.04  177 |   -2.48  331 |  -10.01  303 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Mario Hezonja             =  -2.59      408  |   -0.88  264 |   -1.72  313 |   -9.66  298 |  CLE
 322  Kasparas Jakučionis       =  -2.60      320  |   -1.34  303 |   -1.26  290 |  -16.29  333 |  MIL
 323  Grayson Allen             =  -2.63      557  |   -1.28  297 |   -1.35  300 |   -9.79  300 |  CHA
 324  Kingston Flemings         =  -2.68      515  |   -0.62  241 |   -2.06  323 |   -6.43  261 |  ATL
 325  Naji Marshall             =  -2.68      475  |   -2.15  329 |   -0.53  220 |   -6.95  264 |  DAL
 326  Nique Clifford            =  -2.76      249  |   -1.40  305 |   -1.37  301 |  -13.39  325 |  OKC
 327  Dejounte Murray           =  -2.83      339  |   -0.69  247 |   -2.14  326 |  -13.77  327 |  PHX
 328  Darius Garland            =  -2.87      782  |   -0.17  188 |   -2.71  335 |   -9.88  301 |  LAC
 329  Yaxel Lendeborg           =  -2.89      800  |   +0.05  162 |   -2.94  336 |   -5.63  250 |  GSW
 330  Nate Ament                =  -2.94      478  |   +0.02  169 |   -2.96  337 |  -15.34  331 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 15
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Jamal Cain                =  -3.00      241  |   -2.43  334 |   -0.57  223 |  -14.91  330 |  ORL
 332  Bilal Coulibaly           =  -3.14      599  |   -1.97  323 |   -1.16  281 |  -11.47  314 |  WAS
 333  Andrew Wiggins            =  -3.21      611  |   -0.11  184 |   -3.11  338 |   -4.51  232 |  MIA
 334  Precious Achiuwa          =  -3.24      484  |   -1.66  318 |   -1.58  309 |  -17.21  334 |  SAC
 335  Jeremiah Fears            =  -3.30      823  |   -0.66  245 |   -2.65  334 |   -8.31  288 |  NOP
 336  Luke Kornet               =  -3.40      372  |   -0.84  261 |   -2.57  333 |   -7.15  270 |  SAS
 337  Lauri Markkanen           =  -3.53      334  |   -1.66  317 |   -1.87  318 |  -19.32  337 |  UTA
 338  Sidy Cissoko              =  -3.99      666  |   -3.99  339 |   -0.00  169 |   -6.12  259 |  POR
 339  Tyus Jones                =  -4.10      187  |   -2.10  327 |   -2.01  321 |  -30.72  339 |  DEN
```
