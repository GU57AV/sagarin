# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-13. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 13 Sunday, 368 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 160+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.6 points
per 48 minutes; pace = 97.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.27      761  |   +2.84    6 |   +4.43    1 |  +23.02    1 |  SAS
   2  De'Aaron Fox              =  +4.70      653  |   +2.45   12 |   +2.25   13 |  +19.32    2 |  SAS
   3  Alex Caruso               =  +4.47      421  |   +1.48   49 |   +2.99    8 |  +14.59    9 |  OKC
   4  Dylan Harper              =  +4.18      600  |   +2.37   13 |   +1.82   21 |  +18.73    3 |  SAS
   5  Stephen Curry             =  +4.15      353  |   +0.73  102 |   +3.42    5 |  +12.93   15 |  GSW
   6  Luka Dončić               =  +4.09      765  |   +2.87    4 |   +1.22   55 |  +11.61   22 |  LAL
   7  Zach Edey                 =  +3.99      403  |   +0.04  166 |   +3.95    2 |  +15.87    5 |  MEM
   8  Cooper Flagg              =  +3.50      757  |   +1.41   55 |   +2.09   15 |   +6.08   75 |  DAL
   9  Karl-Anthony Towns        =  +3.40      754  |   +2.95    3 |   +0.44  113 |   +8.53   43 |  NYK
  10  Landry Shamet             =  +3.36      705  |   +1.79   33 |   +1.57   27 |   +9.05   40 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Cam Spencer               =  +3.35      642  |   +2.01   26 |   +1.34   46 |  +11.16   25 |  MEM
  12  Sam Hauser                =  +3.32      523  |   +2.10   23 |   +1.21   57 |  +14.75    8 |  BOS
  13  Paul Reed                 =  +3.31      530  |   +1.56   44 |   +1.75   23 |  +11.98   19 |  DET
  14  Neemias Queta             =  +3.29      542  |   +0.68  106 |   +2.60   10 |  +15.45    6 |  BOS
  15  Dyson Daniels             =  +3.28      776  |   -0.31  212 |   +3.58    4 |   +6.76   61 |  ATL
  16  Kevin Durant              =  +3.26      835  |   +2.60   10 |   +0.66   91 |  +11.98   20 |  HOU
  17  Deni Avdija               =  +3.21      752  |   +3.03    2 |   +0.19  144 |   +8.03   48 |  POR
  18  Derrick White             =  +3.18      726  |   +1.96   27 |   +1.23   54 |  +12.10   18 |  BOS
  19  Fred VanVleet             =  +2.99      628  |   +2.85    5 |   +0.13  150 |  +13.56   12 |  HOU
  20  Damian Lillard            =  +2.96      540  |   +1.45   51 |   +1.51   32 |   +9.31   38 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Daniss Jenkins            =  +2.95      750  |   +1.50   47 |   +1.46   34 |   +7.87   51 |  DET
  22  Paul George               =  +2.95      611  |   +1.93   28 |   +1.02   66 |  +13.65   11 |  BOS
  23  Walker Kessler            =  +2.86      731  |   +2.31   17 |   +0.54  103 |  +10.04   34 |  LAL
  24  Jaden McDaniels           =  +2.84      843  |   +1.13   68 |   +1.71   25 |  +10.71   29 |  MIN
  25  Jonathan Kuminga          =  +2.81      797  |   +1.29   59 |   +1.53   29 |  +11.00   27 |  MIN
  26  Austin Reaves             =  +2.78      648  |   +2.17   22 |   +0.61   99 |   +9.79   36 |  LAL
  27  Jayson Tatum              =  +2.76      804  |   +1.34   56 |   +1.42   37 |  +10.38   31 |  BOS
  28  Jabari Smith Jr.          =  +2.70      811  |   +1.82   32 |   +0.88   73 |  +11.06   26 |  HOU
  29  Alperen Sengun            =  +2.69      767  |   +2.31   16 |   +0.38  121 |  +11.41   24 |  HOU
  30  Giannis Antetokounmpo     =  +2.57      709  |   +1.44   52 |   +1.13   61 |   +6.82   60 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Ausar Thompson            =  +2.44      688  |   +1.17   66 |   +1.27   51 |   +7.49   56 |  DET
  32  Jamal Murray              =  +2.40      796  |   +2.18   21 |   +0.22  140 |   +6.12   73 |  DEN
  33  Taylor Hendricks          =  +2.36      384  |   +1.57   41 |   +0.79   78 |  +11.65   21 |  MEM
  34  Jahmai Mashack            =  +2.34      169  |   +0.39  132 |   +1.95   17 |  +17.82    4 |  MEM
  35  LaMelo Ball               =  +2.34      542  |   -0.02  177 |   +2.36   12 |  +12.33   16 |  MIN
  36  Ayo Dosunmu               =  +2.33      850  |   -0.73  252 |   +3.06    7 |  +10.06   33 |  MIN
  37  Ajay Mitchell             =  +2.26      681  |   +0.83   97 |   +1.43   36 |   +5.49   76 |  OKC
  38  Luke Kennard              =  +2.25      361  |   +1.57   42 |   +0.68   88 |   +8.01   49 |  PHX
  39  Donovan Clingan           =  +2.25      686  |   +1.21   64 |   +1.04   65 |   +6.63   63 |  POR
  40  Kyrie Irving              =  +2.24      595  |   +1.67   39 |   +0.57  101 |   +4.89   84 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Klay Thompson             =  +2.23      563  |   +2.51   11 |   -0.27  199 |   +7.84   52 |  MIA
  42  Andrew Nembhard           =  +2.23      682  |   +1.71   37 |   +0.52  107 |   +4.20   90 |  IND
  43  Corey Kispert             =  +2.17      249  |   +0.73  100 |   +1.44   35 |  +15.10    7 |  ATL
  44  Allen Graves              =  +2.16      458  |   +1.52   46 |   +0.65   93 |   +6.42   67 |  TOR
  45  Cedric Coward             =  +2.14      729  |   +2.71    8 |   -0.57  223 |   +7.90   50 |  MEM
  46  Herbert Jones             =  +2.12      603  |   -1.26  299 |   +3.38    6 |   +1.40  142 |  NOP
  47  Devin Vassell             =  +2.08      754  |   +0.26  143 |   +1.82   20 |  +13.15   13 |  SAS
  48  Aaron Wiggins             =  +2.07      631  |   -0.10  180 |   +2.16   14 |   +6.33   68 |  ATL
  49  Patrick Williams          =  +2.00      328  |   +0.93   85 |   +1.07   63 |   +6.45   66 |  CHI
  50  Joan Beringer             =  +1.99      431  |   +2.25   19 |   -0.26  196 |  +10.22   32 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Stephon Castle            =  +1.95      781  |   +1.59   40 |   +0.36  124 |  +12.96   14 |  SAS
  52  Jrue Holiday              =  +1.95      618  |   +2.23   20 |   -0.29  201 |   +6.22   71 |  POR
  53  VJ Edgecombe              =  +1.94      852  |   +1.11   71 |   +0.84   75 |   +3.22  105 |  PHI
  54  Trendon Watford           =  +1.92      227  |   -0.76  257 |   +2.68    9 |   +6.28   70 |  NOP
  55  Trey Lyles                =  +1.83      538  |   +1.72   36 |   +0.11  153 |   +9.82   35 |  MIN
  56  Bobby Portis Jr.          =  +1.77      450  |   +0.22  149 |   +1.55   28 |   +6.15   72 |  MIA
  57  Jerami Grant              =  +1.72      349  |   +2.07   24 |   -0.35  205 |  +11.50   23 |  MEM
  58  Daniel Gafford            =  +1.72      541  |   +2.28   18 |   -0.56  221 |   +4.41   87 |  DAL
  59  Franz Wagner              =  +1.70      818  |   +1.05   72 |   +0.66   90 |   +2.82  118 |  ORL
  60  Day'Ron Sharpe            =  +1.69      608  |   +1.45   50 |   +0.24  137 |   +0.52  157 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Ryan Dunn                 =  +1.66      369  |   +0.34  135 |   +1.32   48 |   +5.18   79 |  PHX
  62  Brandin Podziemski        =  +1.65      730  |   +0.71  103 |   +0.94   68 |   +1.86  133 |  GSW
  63  Baylor Scheierman         =  +1.63      474  |   -0.43  219 |   +2.06   16 |   +9.60   37 |  BOS
  64  Zuby Ejiofor              =  +1.60      260  |   +0.24  145 |   +1.35   43 |  +12.13   17 |  ATL
  65  Goga Bitadze              =  +1.57      356  |   +0.88   93 |   +0.69   83 |   +6.11   74 |  ORL
  66  Duncan Robinson           =  +1.56      507  |   +1.57   43 |   -0.01  170 |   +6.95   59 |  DET
  67  Quentin Grimes            =  +1.54      630  |   -0.13  186 |   +1.67   26 |   +8.32   45 |  LAL
  68  Santi Aldama              =  +1.50      203  |   +1.21   63 |   +0.30  129 |   +8.97   41 |  DAL
  69  Pete Nance                =  +1.43      170  |   +2.34   15 |   -0.91  251 |   +2.88  115 |  MIL
  70  Zion Williamson           =  +1.43      769  |   +2.34   14 |   -0.92  252 |   -0.98  181 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Davion Mitchell           =  +1.42      850  |   +1.85   30 |   -0.43  210 |   +4.04   92 |  MIA
  72  Isaiah Joe                =  +1.41      353  |   +1.02   76 |   +0.39  119 |   +7.50   55 |  DET
  73  Bennett Stirtz            =  +1.39      490  |   +0.05  163 |   +1.34   45 |   +5.10   80 |  OKC
  74  Christian Braun           =  +1.38      727  |   +1.55   45 |   -0.17  187 |   +5.27   78 |  DEN
  75  Jaylen Clark              =  +1.37      163  |   +0.40  131 |   +0.97   67 |  +14.55   10 |  MIN
  76  Georges Niang             =  +1.37      444  |   +0.18  156 |   +1.18   59 |   +4.81   85 |  GSW
  77  Tyrese Haliburton         =  +1.34      195  |   +0.73  101 |   +0.61   98 |  +10.45   30 |  IND
  78  Collin Gillespie          =  +1.28      610  |   +0.93   84 |   +0.35  125 |   +1.46  138 |  PHX
  79  Josh Green                =  +1.27      397  |   +0.50  117 |   +0.77   79 |   -0.73  176 |  UTA
  80  Gui Santos                =  +1.18      414  |   +2.75    7 |   -1.57  309 |   +3.33  101 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Jordan Goodwin            =  +1.17      416  |   +1.27   61 |   -0.09  182 |   +3.40   99 |  PHX
  82  Cameron Johnson           =  +1.16      566  |   +1.82   31 |   -0.66  232 |   +3.96   93 |  DEN
  83  Gradey Dick               =  +1.11      255  |   +0.42  126 |   +0.69   84 |   +3.09  110 |  LAC
  84  Javonte Green             =  +1.10      405  |   -0.27  207 |   +1.37   40 |   +7.17   58 |  DET
  85  Scottie Barnes            =  +1.09      636  |   +0.41  129 |   +0.68   89 |   +2.16  129 |  TOR
  86  Olivier-Maxence Prosper   =  +1.08      224  |   +0.67  108 |   +0.41  114 |  +10.94   28 |  MEM
  87  Josh Hart                 =  +1.07      626  |   -0.45  224 |   +1.52   31 |   +3.66   95 |  NYK
  88  Danny Wolf                =  +1.04      463  |   +1.04   73 |   +0.01  166 |   -0.16  167 |  BKN
  89  Jakob Poeltl              =  +1.02      573  |   +1.26   62 |   -0.24  194 |   +2.34  126 |  TOR
  90  Onyeka Okongwu            =  +1.01      740  |   +0.92   87 |   +0.09  155 |   +2.54  121 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Tyler Kolek               =  +0.99      250  |   +0.76   99 |   +0.23  139 |   +9.05   39 |  NYK
  92  Noa Essengue              =  +0.98      310  |   +0.84   95 |   +0.14  149 |   +2.18  128 |  CHI
  93  Aaron Gordon              =  +0.97      621  |   +0.91   89 |   +0.06  160 |   +5.06   81 |  DEN
  94  Isaiah Hartenstein        =  +0.96      637  |   +0.92   86 |   +0.03  162 |   +2.82  117 |  OKC
  95  Keldon Johnson            =  +0.94      582  |   +0.26  144 |   +0.68   87 |   +8.61   42 |  SAS
  96  Tristan da Silva          =  +0.91      624  |   +1.49   48 |   -0.58  227 |   +1.43  141 |  ORL
  97  Tari Eason                =  +0.88      588  |   -0.23  204 |   +1.11   62 |   +8.22   47 |  HOU
  98  Ryan Rollins              =  +0.85      601  |   -0.51  234 |   +1.36   42 |   -4.80  233 |  MIL
  99  Isaiah Collier            =  +0.83      277  |   -0.44  222 |   +1.27   52 |   +0.52  158 |  UTA
 100  Nic Claxton               =  +0.83      294  |   -0.11  184 |   +0.94   69 |   +3.09  109 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Kris Murray               =  +0.81      397  |   -1.62  315 |   +2.43   11 |   +7.45   57 |  MEM
 102  Shai Gilgeous-Alexander   =  +0.79      825  |   +2.02   25 |   -1.22  287 |   +2.93  113 |  OKC
 103  Toumani Camara            =  +0.77      781  |   +0.37  133 |   +0.40  118 |   +4.32   88 |  POR
 104  Jalen Slawson             =  +0.76      303  |   +0.36  134 |   +0.41  116 |   +2.54  122 |  IND
 105  Jordan Hawkins            =  +0.74      228  |   +1.02   75 |   -0.28  200 |   +2.32  127 |  CHI
 106  Ace Bailey                =  +0.74      793  |   +0.34  136 |   +0.40  117 |   -4.58  230 |  UTA
 107  Scoot Henderson           =  +0.73      624  |   -0.80  260 |   +1.53   30 |   +3.48   97 |  POR
 108  Kyle Filipowski           =  +0.72      197  |   +0.21  151 |   +0.51  108 |   +2.77  119 |  UTA
 109  Nickeil Alexander-Walker  =  +0.71      760  |   +0.42  127 |   +0.29  131 |   +1.79  134 |  ATL
 110  Brandon Ingram            =  +0.71      262  |   -0.21  201 |   +0.92   70 |   -4.05  220 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Alijah Martin             =  +0.70      281  |   -0.10  182 |   +0.80   77 |   +2.74  120 |  TOR
 112  Joel Embiid               =  +0.67      608  |   -0.63  242 |   +1.29   49 |   +2.50  124 |  PHI
 113  Larry Nance Jr.           =  +0.67      286  |   -0.81  263 |   +1.47   33 |   +3.29  102 |  IND
 114  Mo Bamba                  =  +0.66      335  |   +0.42  125 |   +0.24  138 |   -1.39  192 |  UTA
 115  Marcus Smart              =  +0.64      416  |   -0.73  251 |   +1.37   41 |   +8.24   46 |  HOU
 116  Bam Adebayo               =  +0.63      791  |   +1.76   34 |   -1.12  276 |   +3.05  111 |  MIA
 117  Coby White                =  +0.63      404  |   +1.73   35 |   -1.10  270 |   -3.14  210 |  CHA
 118  Alex Sarr                 =  +0.62      632  |   -0.44  223 |   +1.07   64 |   -2.75  206 |  WAS
 119  Derrick Jones Jr.         =  +0.62      648  |   -0.58  238 |   +1.19   58 |   -5.41  242 |  LAC
 120  Morez Johnson Jr.         =  +0.60      392  |   -0.72  250 |   +1.33   47 |   +1.11  145 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Nikola Jokić              =  +0.60      837  |   +0.23  147 |   +0.37  122 |   +2.91  114 |  DEN
 122  Desmond Bane              =  +0.58      760  |   +0.68  107 |   -0.10  183 |   +1.45  140 |  ORL
 123  Pascal Siakam             =  +0.57      755  |   +0.29  139 |   +0.28  135 |   +1.17  144 |  IND
 124  Bryce McGowens            =  +0.56      194  |   +0.98   79 |   -0.42  209 |   +0.75  152 |  NOP
 125  Reed Sheppard             =  +0.55      427  |   +1.11   70 |   -0.56  222 |   +7.79   53 |  HOU
 126  Ty Jerome                 =  +0.55      554  |   -0.10  181 |   +0.65   92 |   +4.32   89 |  MEM
 127  Josh Dix                  =  +0.49      173  |   +0.20  153 |   +0.29  134 |   +3.52   96 |  OKC
 128  Nikola Jović              =  +0.46      204  |   +0.41  128 |   +0.04  161 |   +3.28  103 |  MIA
 129  Thomas Bryant             =  +0.45      248  |   +0.45  124 |   -0.00  167 |   +0.49  159 |  CLE
 130  Aday Mara                 =  +0.42      464  |   +0.60  110 |   -0.18  188 |   +3.45   98 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Matisse Thybulle          =  +0.41      576  |   +0.49  118 |   -0.08  178 |   +6.66   62 |  LAL
 132  Wendell Carter Jr.        =  +0.38      740  |   -0.15  189 |   +0.53  105 |   +0.76  151 |  ORL
 133  Sandro Mamukelashvili     =  +0.38      511  |   +1.13   69 |   -0.75  237 |   +4.96   83 |  LAL
 134  Kobe Sanders              =  +0.37      420  |   +0.28  141 |   +0.09  156 |   -2.56  201 |  LAC
 135  LeBron James              =  +0.36      655  |   +0.24  146 |   +0.13  151 |   +1.06  146 |  PHI
 136  Gary Payton II            =  +0.35      292  |   -0.89  270 |   +1.25   53 |   +2.40  125 |  GSW
 137  Charles Bassey            =  +0.34      387  |   -0.47  228 |   +0.81   76 |   +0.57  156 |  GSW
 138  Craig Porter Jr.          =  +0.31      165  |   +0.02  171 |   +0.29  133 |   +0.32  162 |  CLE
 139  Meleek Thomas             =  +0.31      454  |   +1.92   29 |   -1.61  311 |   -0.97  180 |  CLE
 140  Brook Lopez               =  +0.30      584  |   -1.10  285 |   +1.40   38 |   -4.24  225 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Max Christie              =  +0.30      346  |   +0.00  173 |   +0.30  130 |   +0.61  155 |  DAL
 142  Collin Murray-Boyles      =  +0.29      470  |   +0.90   92 |   -0.61  228 |   +0.79  150 |  TOR
 143  Ryan Conwell              =  +0.27      434  |   -0.05  178 |   +0.31  127 |   +3.15  106 |  MIA
 144  Jalen Suggs               =  +0.27      421  |   -0.48  229 |   +0.74   81 |   +1.18  143 |  ORL
 145  Brandon Williams          =  +0.26      266  |   +3.38    1 |   -3.12  340 |   +1.45  139 |  GSW
 146  Jamison Battle            =  +0.25      476  |   +0.91   90 |   -0.66  231 |   +0.92  147 |  TOR
 147  Al Horford                =  +0.25      353  |   -3.41  339 |   +3.66    3 |   +0.37  161 |  GSW
 148  Peyton Watson             =  +0.25      582  |   -0.43  220 |   +0.68   85 |   -1.80  195 |  CLE
 149  Jaylon Tyson              =  +0.22      369  |   +0.31  138 |   -0.09  181 |   -2.08  197 |  CLE
 150  Braden Smith              =  +0.19      237  |   -1.10  284 |   +1.29   50 |   -1.95  196 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Jaylen Brown              =  +0.17      532  |   -0.68  247 |   +0.85   74 |   +2.04  130 |  PHI
 152  Cade Cunningham           =  +0.16      524  |   +0.47  121 |   -0.32  203 |   +2.87  116 |  DET
 153  Mohamed Diawara           =  +0.15      170  |   +0.58  112 |   -0.43  211 |   +5.00   82 |  NYK
 154  Luka Garza                =  +0.14      303  |   +0.71  105 |   -0.57  224 |   +5.38   77 |  BOS
 155  Emanuel Sharp             =  +0.13      413  |   -0.18  194 |   +0.31  126 |   -7.08  265 |  SAC
 156  Julian Champagnie         =  +0.08      722  |   +0.96   81 |   -0.88  249 |   +8.32   44 |  SAS
 157  James Harden              =  +0.05      773  |   +0.04  165 |   +0.01  165 |   -2.89  207 |  CLE
 158  Rudy Gobert               =  +0.04      723  |   -1.77  323 |   +1.81   22 |   +7.54   54 |  MIN
 159  Kelly Oubre Jr.           =  +0.03      600  |   +1.30   58 |   -1.27  293 |   +0.81  149 |  IND
 160  Tre Jones                 =  +0.00      493  |   -1.17  293 |   +1.18   60 |   -2.65  203 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  GG Jackson                =  -0.03      180  |   +2.65    9 |   -2.69  335 |   +6.32   69 |  MEM
 162  Dillon Brooks             =  -0.08      715  |   +0.98   78 |   -1.06  266 |   -5.65  247 |  PHX
 163  Kentavious Caldwell-Pope  =  -0.11      630  |   +0.83   98 |   -0.94  255 |   -0.18  168 |  PHI
 164  Anfernee Simons           =  -0.14      578  |   -0.31  211 |   +0.17  146 |   -0.07  164 |  PHI
 165  Jordan Walsh              =  -0.14      337  |   -0.82  265 |   +0.68   86 |   +6.60   64 |  BOS
 166  Christian Anderson        =  -0.15      347  |   -0.71  249 |   +0.56  102 |   -4.76  232 |  CHA
 167  Dean Wade                 =  -0.16      401  |   +1.19   65 |   -1.35  298 |   +0.43  160 |  PHI
 168  Anthony Davis             =  -0.17      761  |   +0.48  119 |   -0.65  230 |   -4.26  228 |  WAS
 169  Mikel Brown Jr.           =  -0.17      508  |   -0.34  214 |   +0.16  147 |   -4.10  222 |  BKN
 170  Norman Powell             =  -0.17      410  |   -0.18  196 |   +0.01  164 |   -6.95  262 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Caleb Martin              =  -0.18      346  |   +0.93   83 |   -1.12  274 |   +1.57  137 |  DAL
 172  Keon Ellis                =  -0.19      438  |   -0.71  248 |   +0.52  106 |   -4.07  221 |  BKN
 173  Ja'Kobe Walter            =  -0.21      752  |   +0.94   82 |   -1.15  278 |   -0.91  179 |  TOR
 174  Jake LaRavia              =  -0.22      589  |   -1.11  288 |   +0.90   72 |   +4.71   86 |  LAL
 175  Khaman Maluach            =  -0.23      466  |   +1.27   60 |   -1.50  304 |   -3.04  209 |  PHX
 176  Myron Gardner             =  -0.25      196  |   -0.17  191 |   -0.08  180 |   +0.28  163 |  MIA
 177  Jaylen Wells              =  -0.28      675  |   -2.02  328 |   +1.74   24 |   +3.25  104 |  MEM
 178  Quenton Jackson           =  -0.31      441  |   -0.75  256 |   +0.44  112 |   -1.17  186 |  IND
 179  Michael Porter Jr.        =  -0.33      779  |   +0.86   94 |   -1.19  282 |   -3.25  212 |  NOP
 180  Immanuel Quickley         =  -0.33      685  |   +0.20  152 |   -0.54  219 |   -0.42  170 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Dylan Cardwell            =  -0.34      215  |   -0.95  274 |   +0.61   97 |   -7.71  274 |  SAC
 182  Naz Reid                  =  -0.34      747  |   -0.98  278 |   +0.64   94 |   -5.58  245 |  CHA
 183  OG Anunoby                =  -0.35      640  |   -0.50  233 |   +0.15  148 |   +1.65  135 |  NYK
 184  Zach Collins              =  -0.35      160  |   -0.19  198 |   -0.16  185 |   -6.96  264 |  CHI
 185  Amen Thompson             =  -0.36      784  |   +0.47  120 |   -0.84  247 |   +6.60   65 |  HOU
 186  Javon Small               =  -0.37      337  |   +1.69   38 |   -2.06  324 |   +3.69   94 |  MEM
 187  Anthony Black             =  -0.37      596  |   -0.15  188 |   -0.23  191 |   -0.55  172 |  ORL
 188  Kris Dunn                 =  -0.39      579  |   -1.09  283 |   +0.70   82 |   -5.84  252 |  LAC
 189  Karlo Matković            =  -0.39      320  |   -0.80  261 |   +0.41  115 |   -4.73  231 |  NOP
 190  Trevon Brazile            =  -0.40      399  |   -0.53  235 |   +0.12  152 |   -2.73  205 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Buddy Hield               =  -0.41      439  |   -0.15  190 |   -0.26  195 |   -4.57  229 |  CHI
 192  CJ McCollum               =  -0.43      369  |   -0.30  210 |   -0.13  184 |   +2.00  131 |  ATL
 193  Jarred Vanderbilt         =  -0.43      196  |   -0.94  273 |   +0.51  110 |   -0.38  169 |  LAL
 194  Jalen Smith               =  -0.46      532  |   +0.66  109 |   -1.12  275 |   -7.46  271 |  CHI
 195  Ivica Zubac               =  -0.46      517  |   +0.27  142 |   -0.73  234 |   -1.39  191 |  IND
 196  Kyle Kuzma                =  -0.46      631  |   -1.04  282 |   +0.57  100 |   -8.27  284 |  MIL
 197  Kevin Huerter             =  -0.46      627  |   -2.29  333 |   +1.82   19 |   +1.61  136 |  DET
 198  Ryan Kalkbrenner          =  -0.47      378  |   +0.60  111 |   -1.07  268 |   -6.09  256 |  CHA
 199  Keyonte George            =  -0.48      856  |   -0.20  199 |   -0.27  198 |   -6.06  254 |  UTA
 200  Miles Bridges             =  -0.48      697  |   +0.29  140 |   -0.77  238 |   -5.58  244 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Trae Young                =  -0.48      851  |   -0.45  225 |   -0.03  173 |   -5.22  238 |  WAS
 202  Isaiah Jackson            =  -0.48      390  |   +0.83   96 |   -1.31  294 |   -7.85  277 |  LAC
 203  Kyshawn George            =  -0.49      848  |   +0.47  122 |   -0.96  262 |   -4.90  235 |  WAS
 204  Robert Williams III       =  -0.50      314  |   +1.14   67 |   -1.64  313 |   -1.29  190 |  POR
 205  Moussa Diabaté            =  -0.50      616  |   -1.40  305 |   +0.90   71 |   -5.95  253 |  CHA
 206  P.J. Washington           =  -0.50      645  |   -0.01  175 |   -0.50  214 |   -1.50  193 |  DAL
 207  Sam Merrill               =  -0.51      449  |   -0.18  193 |   -0.33  204 |   -3.85  219 |  CLE
 208  Obi Toppin                =  -0.53      443  |   +0.02  170 |   -0.55  220 |   -1.27  189 |  IND
 209  Donovan Mitchell          =  -0.54      808  |   +1.42   54 |   -1.95  320 |   -3.64  215 |  CLE
 210  Cameron Boozer            =  -0.54      492  |   +1.33   57 |   -1.87  318 |   +4.10   91 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Hugo González             =  -0.55      350  |   -1.77  322 |   +1.22   56 |   +3.13  108 |  BOS
 212  Jay Huff                  =  -0.56      282  |   -0.74  253 |   +0.18  145 |   -2.59  202 |  IND
 213  Jamal Shead               =  -0.56      558  |   +0.01  172 |   -0.57  225 |   -1.14  185 |  TOR
 214  Micah Peavy               =  -0.57      303  |   -0.79  258 |   +0.22  141 |   -0.83  177 |  OKC
 215  De'Anthony Melton         =  -0.61      533  |   +0.71  104 |   -1.32  296 |   -2.16  198 |  GSW
 216  AJ Dybantsa               =  -0.63      724  |   -0.44  221 |   -0.19  190 |   -6.30  258 |  WAS
 217  Grant Williams            =  -0.63      206  |   +0.19  155 |   -0.82  246 |   -7.83  276 |  CHA
 218  Jabari Walker             =  -0.64      326  |   -0.57  237 |   -0.07  176 |   -2.72  204 |  PHI
 219  Ja Morant                 =  -0.67      291  |   +0.13  158 |   -0.80  242 |   -0.59  174 |  POR
 220  Kenrich Williams          =  -0.67      552  |   -1.29  301 |   +0.62   96 |   -0.07  165 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Brandon Miller            =  -0.71      665  |   -0.13  187 |   -0.57  226 |   -6.08  255 |  CHA
 222  Marcus Sasser             =  -0.72      180  |   -0.22  203 |   -0.50  215 |   -6.93  261 |  DAL
 223  Kel'el Ware               =  -0.74      562  |   +0.21  150 |   -0.95  259 |   -8.55  289 |  MIL
 224  Jarrett Allen             =  -0.74      613  |   +0.46  123 |   -1.20  284 |   -3.85  218 |  CLE
 225  Tyrese Proctor            =  -0.74      476  |   +0.51  116 |   -1.25  290 |   -4.24  226 |  CLE
 226  Tyrese Maxey              =  -0.75      883  |   +0.19  154 |   -0.94  257 |   -0.62  175 |  PHI
 227  Jevon Carter              =  -0.75      236  |   -0.83  266 |   +0.08  157 |   -2.44  200 |  ORL
 228  Luguentz Dort             =  -0.75      538  |   +0.40  130 |   -1.15  279 |   -0.12  166 |  ATL
 229  Bones Hyland              =  -0.76      459  |   +0.91   91 |   -1.67  314 |   +3.39  100 |  MIN
 230  Svi Mykhailiuk            =  -0.76      418  |   -0.50  232 |   -0.26  197 |   -5.66  248 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Bub Carrington            =  -0.79      293  |   +0.31  137 |   -1.10  271 |   -6.71  259 |  WAS
 232  Will Richard              =  -0.81      401  |   +0.10  159 |   -0.91  250 |   -3.51  213 |  GSW
 233  Tidjane Salaün            =  -0.84      243  |   -0.49  230 |   -0.35  206 |   -8.89  291 |  CHA
 234  Dennis Schröder           =  -0.86      322  |   -1.15  291 |   +0.29  132 |   -7.62  273 |  CHA
 235  Daeqwon Plowden           =  -0.86      166  |   -0.36  215 |   -0.51  216 |  -12.66  324 |  SAC
 236  Tre Johnson               =  -0.87      443  |   -0.39  217 |   -0.48  212 |   -6.95  263 |  WAS
 237  Ziaire Williams           =  -0.88      474  |   +1.43   53 |   -2.32  330 |   +2.97  112 |  LAL
 238  Jayson Kent               =  -0.88      170  |   -0.96  275 |   +0.08  158 |   -4.85  234 |  POR
 239  Josh Okogie               =  -0.89      427  |   -2.24  332 |   +1.34   44 |   -7.25  269 |  UTA
 240  Keaton Wagler             =  -0.90      497  |   -1.11  287 |   +0.21  142 |   -5.44  243 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Adem Bona                 =  -0.92      258  |   -0.75  254 |   -0.17  186 |   -5.73  249 |  PHI
 242  Domantas Sabonis          =  -0.92      727  |   -0.11  183 |   -0.81  245 |  -11.13  314 |  SAC
 243  De'Andre Hunter           =  -0.92      756  |   -0.94  272 |   +0.02  163 |  -10.27  306 |  SAC
 244  Jalen Brunson             =  -0.93      873  |   -0.28  208 |   -0.64  229 |   +0.69  153 |  NYK
 245  Mikal Bridges             =  -0.93      723  |   -1.44  308 |   +0.51  109 |   +0.62  154 |  NYK
 246  Saddiq Bey                =  -0.94      774  |   +1.01   77 |   -1.94  319 |   -5.18  236 |  NOP
 247  Mitchell Robinson         =  -0.95      354  |   -1.25  297 |   +0.30  128 |   +2.51  123 |  BOS
 248  Max Strus                 =  -0.95      439  |   -0.88  269 |   -0.07  177 |   -8.03  279 |  LAC
 249  Brice Sensabaugh          =  -0.96      541  |   -0.18  195 |   -0.78  241 |   -6.29  257 |  UTA
 250  Pelle Larsson             =  -0.96      556  |   -1.20  295 |   +0.24  136 |   +0.89  148 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jarace Walker             =  -0.97      343  |   -1.60  313 |   +0.63   95 |   -3.16  211 |  IND
 252  Evan Mobley               =  -1.00      446  |   -0.82  264 |   -0.19  189 |   -5.83  250 |  CLE
 253  Zaccharie Risacher        =  -1.01      545  |   -2.40  336 |   +1.38   39 |   -3.03  208 |  DAL
 254  T.J. McConnell            =  -1.02      176  |   -0.21  202 |   -0.80  243 |   -8.22  282 |  IND
 255  Trey Murphy III           =  -1.05      566  |   +0.13  157 |   -1.18  281 |   -6.90  260 |  BKN
 256  Yves Missi                =  -1.06      288  |   -1.51  310 |   +0.45  111 |   -8.29  285 |  NOP
 257  Walter Clayton Jr.        =  -1.07      368  |   -0.00  174 |   -1.07  269 |   -2.39  199 |  DAL
 258  Ousmane Dieng             =  -1.08      259  |   +0.91   88 |   -2.00  322 |  -10.14  305 |  MIL
 259  Miles McBride             =  -1.10      378  |   -0.62  241 |   -0.48  213 |   -1.06  183 |  NYK
 260  Terrence Shannon Jr       =  -1.13      544  |   +0.08  161 |   -1.22  285 |   +3.13  107 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Julius Randle             =  -1.17      811  |   +0.51  115 |   -1.68  315 |   -5.21  237 |  BKN
 262  Darryn Peterson           =  -1.19      816  |   -0.65  245 |   -0.53  217 |   -7.57  272 |  UTA
 263  Khris Middleton           =  -1.19      259  |   -0.27  206 |   -0.93  254 |   -9.08  293 |  WAS
 264  Bogdan Bogdanović         =  -1.20      264  |   +0.55  113 |   -1.76  317 |   -0.58  173 |  HOU
 265  RJ Barrett                =  -1.21      529  |   -0.85  268 |   -0.36  207 |   -4.12  223 |  TOR
 266  Draymond Green            =  -1.21      489  |   -3.03  338 |   +1.83   18 |   -4.25  227 |  GSW
 267  Andre Drummond            =  -1.22      281  |   -1.61  314 |   +0.39  120 |   -4.19  224 |  NYK
 268  Tim Hardaway Jr.          =  -1.23      180  |   -0.20  200 |   -1.02  265 |   -5.83  251 |  MIA
 269  Jordan McLaughlin         =  -1.27      193  |   -1.23  296 |   -0.04  174 |   -5.59  246 |  SAS
 270  LJ Cryer                  =  -1.29      163  |   +0.03  167 |   -1.32  295 |  -11.11  313 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Ronald Holland II         =  -1.30      345  |   -1.41  306 |   +0.11  154 |   -1.09  184 |  DET
 272  Jose Alvarado             =  -1.31      207  |   -1.30  302 |   -0.01  168 |   -7.12  266 |  NYK
 273  Josh Giddey               =  -1.33      629  |   +0.96   80 |   -2.30  329 |   -8.88  290 |  CHI
 274  Caleb Wilson              =  -1.38      307  |   +0.09  160 |   -1.47  303 |  -11.95  317 |  CHI
 275  Jaylin Williams           =  -1.42      169  |   -0.50  231 |   -0.92  253 |   -9.28  295 |  OKC
 276  Rui Hachimura             =  -1.44      634  |   -0.17  192 |   -1.27  292 |   -9.00  292 |  LAC
 277  Jock Landale              =  -1.45      166  |   -0.67  246 |   -0.77  240 |   -9.34  296 |  ATL
 278  Isaiah Stewart            =  -1.46      375  |   -1.99  327 |   +0.53  104 |   -1.05  182 |  MEM
 279  Tyler Herro               =  -1.46      767  |   +1.03   74 |   -2.49  332 |   -9.76  302 |  MIL
 280  Zach LaVine               =  -1.48      559  |   -0.24  205 |   -1.23  288 |  -12.64  323 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Jalen Johnson             =  -1.48      694  |   -1.42  307 |   -0.06  175 |   -1.77  194 |  ATL
 282  Carter Bryant             =  -1.51      353  |   -0.40  218 |   -1.11  272 |   -0.44  171 |  SAS
 283  Brayden Burries           =  -1.51      609  |   -0.32  213 |   -1.19  283 |  -11.05  312 |  MIL
 284  Jared McCain              =  -1.52      711  |   +0.04  164 |   -1.56  308 |   -1.22  187 |  OKC
 285  Egor Dëmin                =  -1.53      396  |   +0.54  114 |   -2.07  325 |   -7.18  268 |  BKN
 286  Aaron Nesmith             =  -1.54      632  |   -1.01  280 |   -0.53  218 |   -3.59  214 |  IND
 287  Malik Monk                =  -1.54      320  |   -0.80  259 |   -0.75  236 |  -14.06  329 |  SAC
 288  Jase Richardson           =  -1.57      252  |   -1.56  311 |   -0.01  169 |   -7.78  275 |  ORL
 289  Royce O'Neale             =  -1.58      350  |   -1.29  300 |   -0.29  202 |  -10.46  308 |  CHA
 290  Noah Clowney              =  -1.59      549  |   -0.08  179 |   -1.51  305 |   -7.87  278 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Jaime Jaquez Jr.          =  -1.60      664  |   -0.47  227 |   -1.13  277 |  -10.39  307 |  MIL
 292  AJ Green                  =  -1.65      381  |   -0.59  239 |   -1.07  267 |  -12.02  319 |  MIL
 293  Deandre Ayton             =  -1.69      271  |   -0.75  255 |   -0.94  256 |  -11.96  318 |  WAS
 294  Jordan Poole              =  -1.75      427  |   -0.38  216 |   -1.37  300 |   -9.11  294 |  BKN
 295  Chaney Johnson            =  -1.76      247  |   -2.51  337 |   +0.75   80 |  -14.17  330 |  BKN
 296  Myles Turner              =  -1.84      497  |   -1.83  324 |   -0.01  171 |  -12.55  322 |  MIL
 297  Keegan Murray             =  -1.86      510  |   -1.01  281 |   -0.85  248 |  -12.24  321 |  SAC
 298  Nolan Traore              =  -1.87      312  |   +0.23  148 |   -2.10  326 |  -10.77  311 |  BKN
 299  Derik Queen               =  -1.88      574  |   -0.64  243 |   -1.24  289 |   -7.31  270 |  NOP
 300  Leaky Black               =  -1.89      347  |   -2.08  329 |   +0.19  143 |  -13.76  328 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Sion James                =  -1.89      554  |   -1.96  326 |   +0.08  159 |   -8.47  287 |  CHA
 302  Oso Ighodaro              =  -1.92      505  |   -1.68  319 |   -0.24  193 |   -8.50  288 |  PHX
 303  John Collins              =  -1.92      623  |   -0.97  276 |   -0.95  260 |   -1.25  188 |  DET
 304  Moritz Wagner             =  -1.94      290  |   -0.99  279 |   -0.95  261 |  -12.81  325 |  BKN
 305  Payton Pritchard          =  -1.94      679  |   -1.71  320 |   -0.23  192 |   +1.95  132 |  BOS
 306  Harrison Barnes           =  -1.97      324  |   -1.88  325 |   -0.08  179 |   -0.90  178 |  SAS
 307  Isaac Okoro               =  -1.97      599  |   -1.57  312 |   -0.40  208 |   -9.47  297 |  CHI
 308  Marvin Bagley III         =  -1.98      284  |   -0.55  236 |   -1.43  302 |  -12.19  320 |  DEN
 309  Darius Acuff Jr.          =  -1.99      887  |   -0.97  277 |   -1.02  264 |  -11.67  316 |  SAC
 310  Jaxson Hayes              =  -1.99      519  |   -2.36  335 |   +0.37  123 |  -11.24  315 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Quinten Post              =  -2.05      166  |   +0.08  162 |   -2.13  327 |   -9.74  301 |  MEM
 312  Will Riley                =  -2.06      223  |   -1.25  298 |   -0.81  244 |  -16.01  334 |  WAS
 313  Nikola Vučević            =  -2.15      249  |   -1.16  292 |   -1.00  263 |   -9.97  304 |  ORL
 314  DeMar DeRozan             =  -2.25      459  |   -0.91  271 |   -1.34  297 |   -8.32  286 |  DEN
 315  Kingston Flemings         =  -2.28      481  |   -0.65  244 |   -1.64  312 |   -5.25  240 |  ATL
 316  Spencer Jones             =  -2.29      195  |   -1.18  294 |   -1.11  273 |  -19.48  338 |  DEN
 317  Jalen Green               =  -2.31      637  |   -1.14  290 |   -1.17  280 |   -9.53  298 |  NOP
 318  Collin Sexton             =  -2.33      406  |   -1.11  286 |   -1.22  286 |   -3.68  216 |  LAL
 319  Matas Buzelis             =  -2.37      688  |   +0.03  168 |   -2.39  331 |   -9.70  300 |  CHI
 320  Bennedict Mathurin        =  -2.40      189  |   -1.66  318 |   -0.74  235 |  -15.93  333 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Leonard Miller            =  -2.41      189  |   -1.47  309 |   -0.94  258 |  -17.98  337 |  CHI
 322  Devin Booker              =  -2.45      841  |   -0.29  209 |   -2.16  328 |   -8.03  280 |  PHX
 323  Dejounte Murray           =  -2.50      321  |   -0.46  226 |   -2.04  323 |  -13.02  326 |  PHX
 324  Mario Hezonja             =  -2.52      408  |   -0.81  262 |   -1.71  316 |   -9.66  299 |  CLE
 325  Kasparas Jakučionis       =  -2.63      320  |   -1.36  303 |   -1.26  291 |  -16.30  335 |  MIL
 326  Grayson Allen             =  -2.68      528  |   -1.12  289 |   -1.56  306 |  -10.71  310 |  CHA
 327  Yaxel Lendeborg           =  -2.72      767  |   -0.02  176 |   -2.70  336 |   -5.25  239 |  GSW
 328  Nique Clifford            =  -2.76      249  |   -1.38  304 |   -1.38  301 |  -13.40  327 |  OKC
 329  Andrew Wiggins            =  -2.85      593  |   +0.02  169 |   -2.88  339 |   -3.82  217 |  MIA
 330  Darius Garland            =  -2.86      782  |   -0.12  185 |   -2.74  337 |   -9.88  303 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 13
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Naji Marshall             =  -2.92      456  |   -2.15  331 |   -0.77  239 |   -8.27  283 |  DAL
 332  Nate Ament                =  -2.94      446  |   -0.19  197 |   -2.74  338 |  -15.57  331 |  MIL
 333  Bilal Coulibaly           =  -2.98      587  |   -1.63  316 |   -1.35  299 |  -10.66  309 |  WAS
 334  Jamal Cain                =  -3.02      237  |   -2.30  334 |   -0.72  233 |  -15.75  332 |  ORL
 335  Jeremiah Fears            =  -3.20      793  |   -0.59  240 |   -2.61  334 |   -8.04  281 |  NOP
 336  Precious Achiuwa          =  -3.24      484  |   -1.64  317 |   -1.60  310 |  -17.22  336 |  SAC
 337  Lauri Markkanen           =  -3.33      299  |   -1.77  321 |   -1.56  307 |  -19.68  339 |  UTA
 338  Luke Kornet               =  -3.43      372  |   -0.84  267 |   -2.59  333 |   -7.16  267 |  SAS
 339  Sidy Cissoko              =  -3.67      642  |   -3.64  340 |   -0.02  172 |   -5.40  241 |  POR
 340  Tyus Jones                =  -4.04      187  |   -2.08  330 |   -1.96  321 |  -30.72  340 |  DEN
```
