# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-31. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 31 Thursday, 504 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 216+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.5 points
per 48 minutes; pace = 97.6 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.21     1013  |   +2.23   23 |   +4.98    2 |  +20.88    1 |  SAS
   2  Paul George               =  +5.19      826  |   +3.53    3 |   +1.66   29 |  +17.94    3 |  BOS
   3  Alex Caruso               =  +5.12      516  |   +1.58   44 |   +3.54    4 |  +16.01    5 |  OKC
   4  Dyson Daniels             =  +4.91     1072  |   -0.18  198 |   +5.09    1 |   +7.51   44 |  ATL
   5  Zach Edey                 =  +4.75      597  |   +2.09   28 |   +2.66    8 |  +15.97    6 |  MEM
   6  Stephen Curry             =  +4.68      543  |   +3.11    6 |   +1.58   33 |   +9.55   25 |  GSW
   7  Luka Dončić               =  +4.58      969  |   +3.78    1 |   +0.80   74 |  +10.44   19 |  LAL
   8  Cooper Flagg              =  +4.45     1060  |   +2.53   12 |   +1.91   20 |   +8.09   38 |  DAL
   9  Derrick White             =  +4.44      942  |   +1.98   30 |   +2.46   11 |  +15.13    8 |  BOS
  10  Landry Shamet             =  +4.38      815  |   +1.83   38 |   +2.54    9 |   +9.76   23 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  De'Aaron Fox              =  +4.36      653  |   +2.56   11 |   +1.80   22 |  +19.10    2 |  SAS
  12  Jamal Murray              =  +4.21     1111  |   +3.24    4 |   +0.97   57 |   +7.98   39 |  DEN
  13  Damian Lillard            =  +3.86      566  |   +2.13   25 |   +1.73   24 |  +11.00   16 |  POR
  14  Alperen Sengun            =  +3.82     1007  |   +2.95    7 |   +0.88   65 |  +11.32   15 |  HOU
  15  Karl-Anthony Towns        =  +3.61     1064  |   +3.56    2 |   +0.06  162 |   +6.11   58 |  NYK
  16  Austin Reaves             =  +3.61     1003  |   +3.19    5 |   +0.41  116 |   +9.20   28 |  LAL
  17  Stephon Castle            =  +3.56     1104  |   +1.96   33 |   +1.60   32 |  +14.51    9 |  SAS
  18  Neemias Queta             =  +3.53      707  |   +1.28   57 |   +2.25   14 |  +16.50    4 |  BOS
  19  Dylan Harper              =  +3.44      892  |   +1.81   41 |   +1.64   31 |  +15.19    7 |  SAS
  20  Sam Merrill               =  +3.43      719  |   +2.12   26 |   +1.32   41 |   +6.53   53 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Jaden McDaniels           =  +3.30     1168  |   +1.56   45 |   +1.74   23 |   +7.86   40 |  MIN
  22  Walker Kessler            =  +3.15     1018  |   +2.29   20 |   +0.86   67 |   +9.24   27 |  LAL
  23  Fred VanVleet             =  +3.12      798  |   +2.72    8 |   +0.40  121 |  +12.21   14 |  HOU
  24  Devin Vassell             =  +3.04     1040  |   +0.92   88 |   +2.12   15 |  +14.34   10 |  SAS
  25  Paul Reed                 =  +3.04      654  |   +0.63  112 |   +2.41   13 |   +9.84   22 |  DET
  26  LaMelo Ball               =  +2.99      831  |   +1.04   76 |   +1.95   18 |   +8.57   33 |  MIN
  27  Kevin Durant              =  +2.92     1065  |   +2.31   17 |   +0.61   94 |  +10.38   20 |  HOU
  28  Sam Hauser                =  +2.79      682  |   +2.69    9 |   +0.09  155 |  +13.18   11 |  BOS
  29  Patrick Williams          =  +2.72      466  |   +1.07   74 |   +1.65   30 |   +6.58   52 |  CHI
  30  Baylor Scheierman         =  +2.70      634  |   -0.38  225 |   +3.08    6 |  +12.33   12 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Donovan Clingan           =  +2.68      897  |   +1.44   49 |   +1.23   48 |   +6.01   61 |  POR
  32  Daniss Jenkins            =  +2.67     1039  |   +1.93   35 |   +0.74   82 |   +6.20   56 |  DET
  33  Jordan Goodwin            =  +2.67      656  |   +2.26   21 |   +0.41  117 |   +6.15   57 |  PHX
  34  Derrick Jones Jr.         =  +2.58      797  |   -0.51  234 |   +3.09    5 |   -0.32  178 |  DEN
  35  Duncan Robinson           =  +2.53      775  |   +2.24   22 |   +0.30  129 |   +6.89   48 |  DET
  36  Cedric Coward             =  +2.52     1009  |   +2.46   14 |   +0.06  161 |   +7.84   41 |  MEM
  37  Andrew Nembhard           =  +2.46      959  |   +1.98   31 |   +0.48  112 |   +3.67   95 |  IND
  38  Klay Thompson             =  +2.43      813  |   +1.94   34 |   +0.49  110 |   +4.93   72 |  MIA
  39  Jrue Holiday              =  +2.38      804  |   +2.45   15 |   -0.07  183 |   +5.27   69 |  POR
  40  Cam Spencer               =  +2.30      938  |   +2.31   16 |   -0.00  168 |   +7.56   43 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Jayson Tatum              =  +2.26     1050  |   +1.04   75 |   +1.22   50 |  +10.46   18 |  BOS
  42  Brandin Podziemski        =  +2.26     1067  |   +1.37   53 |   +0.89   63 |   +1.17  138 |  GSW
  43  Kevin Porter Jr.          =  +2.22      259  |   +0.82   98 |   +1.40   38 |  +12.28   13 |  ORL
  44  Ausar Thompson            =  +2.19      947  |   +1.16   67 |   +1.03   55 |   +6.01   60 |  DET
  45  Joan Beringer             =  +2.16      439  |   +1.98   32 |   +0.18  147 |   +9.75   24 |  MIN
  46  Kris Murray               =  +2.07      582  |   -0.35  219 |   +2.42   12 |  +10.58   17 |  MEM
  47  Day'Ron Sharpe            =  +2.06      859  |   +1.86   36 |   +0.20  141 |   +1.27  136 |  BKN
  48  Ace Bailey                =  +2.04     1048  |   +1.85   37 |   +0.19  144 |   -2.69  210 |  UTA
  49  Deni Avdija               =  +2.01     1046  |   +2.21   24 |   -0.19  197 |   +4.37   84 |  POR
  50  Zuby Ejiofor              =  +2.01      453  |   +0.91   90 |   +1.10   53 |   +9.19   29 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  VJ Edgecombe              =  +1.96     1118  |   +1.36   54 |   +0.60   97 |   +2.63  114 |  PHI
  52  Santi Aldama              =  +1.94      398  |   +2.31   18 |   -0.36  217 |   +9.28   26 |  DAL
  53  Gui Santos                =  +1.90      677  |   +1.26   59 |   +0.64   92 |   +3.17  104 |  GSW
  54  Gradey Dick               =  +1.88      411  |   +0.72  101 |   +1.16   52 |   +2.29  122 |  LAC
  55  Toumani Camara            =  +1.81     1073  |   -0.10  186 |   +1.91   21 |   +4.28   86 |  POR
  56  Scottie Barnes            =  +1.79      699  |   +0.98   81 |   +0.81   73 |   +2.70  112 |  TOR
  57  Desmond Bane              =  +1.76     1076  |   +0.38  137 |   +1.38   39 |   +3.76   93 |  ORL
  58  Trendon Watford           =  +1.75      373  |   -1.29  303 |   +3.04    7 |   +2.57  115 |  NOP
  59  Herbert Jones             =  +1.73      767  |   -1.90  330 |   +3.63    3 |   +0.03  165 |  NOP
  60  Jabari Smith Jr.          =  +1.71     1014  |   +1.42   52 |   +0.29  130 |   +8.34   35 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Nikola Jokić              =  +1.68     1138  |   +0.36  140 |   +1.32   40 |   +4.90   75 |  DEN
  62  Bam Adebayo               =  +1.68     1129  |   +1.72   42 |   -0.04  177 |   +2.11  123 |  MIA
  63  Gary Payton II            =  +1.67      443  |   +0.37  138 |   +1.30   43 |   +4.80   79 |  GSW
  64  Ryan Dunn                 =  +1.67      581  |   +0.20  159 |   +1.47   35 |   +3.73   94 |  PHX
  65  Jahmai Mashack            =  +1.66      225  |   +0.35  143 |   +1.31   42 |   +8.86   30 |  MEM
  66  Cameron Johnson           =  +1.58      808  |   +2.11   27 |   -0.53  228 |   +5.31   68 |  DEN
  67  Christian Braun           =  +1.47      984  |   +1.24   60 |   +0.23  137 |   +5.73   63 |  DEN
  68  Ajay Mitchell             =  +1.47      722  |   +0.61  115 |   +0.86   68 |   +5.54   65 |  OKC
  69  LeBron James              =  +1.47      811  |   +0.65  109 |   +0.82   70 |   +2.70  111 |  PHI
  70  Dean Wade                 =  +1.46      552  |   +1.15   68 |   +0.31  127 |   +3.82   92 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Isaiah Hartenstein        =  +1.45      853  |   +1.60   43 |   -0.15  193 |   +4.68   80 |  OKC
  72  Shai Gilgeous-Alexander   =  +1.43     1109  |   +2.59   10 |   -1.15  282 |   +4.62   82 |  OKC
  73  Miles Bridges             =  +1.43     1040  |   +1.44   51 |   -0.01  170 |   -0.86  188 |  PHX
  74  Collin Gillespie          =  +1.39      742  |   +1.54   47 |   -0.15  194 |   +3.26  102 |  PHX
  75  Jonathan Kuminga          =  +1.38      980  |   -0.04  178 |   +1.43   37 |   +6.61   51 |  MIN
  76  Aaron Wiggins             =  +1.37      670  |   -0.33  214 |   +1.69   27 |   +3.97   89 |  ATL
  77  Nic Claxton               =  +1.35      521  |   +0.42  134 |   +0.93   60 |   +1.72  131 |  CHI
  78  Kyrie Irving              =  +1.34      615  |   +0.93   86 |   +0.40  120 |   +3.95   90 |  DAL
  79  Marcus Smart              =  +1.32      606  |   -0.66  248 |   +1.99   16 |   +8.39   34 |  HOU
  80  Jalen Slawson             =  +1.32      439  |   +1.44   50 |   -0.12  190 |   +3.62   96 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Alex Sarr                 =  +1.30      891  |   -0.39  226 |   +1.69   28 |   -2.83  213 |  WAS
  82  Goga Bitadze              =  +1.23      473  |   +0.62  113 |   +0.61   96 |   +4.44   83 |  ORL
  83  Matisse Thybulle          =  +1.23      775  |   +0.46  129 |   +0.77   78 |   +8.72   32 |  LAL
  84  Bobby Portis Jr.          =  +1.21      585  |   +0.62  114 |   +0.59   99 |   +2.48  118 |  MIA
  85  Trey Lyles                =  +1.18      730  |   +1.27   58 |   -0.09  186 |   +6.32   55 |  MIN
  86  Josh Hart                 =  +1.16      933  |   -0.01  176 |   +1.17   51 |   +2.33  121 |  NYK
  87  Taylor Hendricks          =  +1.14      528  |   +1.07   73 |   +0.07  159 |   +5.17   70 |  MEM
  88  Josh Green                =  +1.14      397  |   +0.32  145 |   +0.82   69 |   -1.03  190 |  UTA
  89  Adem Bona                 =  +1.13      388  |   +0.54  123 |   +0.59   98 |   +1.98  124 |  PHI
  90  Corey Kispert             =  +1.12      437  |   +0.71  103 |   +0.41  118 |   +7.45   45 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Franz Wagner              =  +1.11      818  |   +0.86   92 |   +0.25  134 |   +2.37  120 |  ORL
  92  Jake LaRavia              =  +1.08      866  |   -0.63  246 |   +1.71   25 |   +7.11   46 |  LAL
  93  Pascal Siakam             =  +1.05     1003  |   +1.20   63 |   -0.15  192 |   +1.89  126 |  IND
  94  Danny Wolf                =  +1.04      704  |   +0.36  141 |   +0.68   88 |   +0.57  155 |  BKN
  95  Jakob Poeltl              =  +1.02      731  |   +0.83   96 |   +0.19  142 |   +1.07  142 |  TOR
  96  Morez Johnson Jr.         =  +0.99      608  |   -0.25  203 |   +1.23   49 |   +4.88   76 |  DAL
  97  Collin Murray-Boyles      =  +0.95      677  |   +1.49   48 |   -0.53  229 |   +1.10  141 |  TOR
  98  Brook Lopez               =  +0.95      792  |   -0.76  257 |   +1.71   26 |   -3.35  225 |  LAC
  99  Christian Anderson        =  +0.94      559  |   +0.43  133 |   +0.51  105 |   +0.95  146 |  CHA
 100  Wendell Carter Jr.        =  +0.94     1000  |   +0.55  122 |   +0.39  123 |   +2.69  113 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Tari Eason                =  +0.94      751  |   +0.43  132 |   +0.51  106 |   +8.19   37 |  HOU
 102  Jarrett Allen             =  +0.94      874  |   +1.00   79 |   -0.07  182 |   +1.17  137 |  CLE
 103  Davion Mitchell           =  +0.92     1146  |   +2.08   29 |   -1.17  284 |   +1.13  140 |  MIA
 104  Allen Graves              =  +0.92      687  |   +0.26  152 |   +0.65   89 |   +0.71  153 |  TOR
 105  Isaiah Joe                =  +0.91      595  |   +1.19   64 |   -0.28  206 |   +4.82   78 |  DET
 106  Ty Jerome                 =  +0.87      554  |   -1.09  286 |   +1.96   17 |   +5.89   62 |  MEM
 107  Luka Garza                =  +0.81      379  |   +1.12   71 |   -0.30  209 |   +8.82   31 |  BOS
 108  Dennis Schröder           =  +0.81      557  |   -0.13  192 |   +0.94   59 |   -0.01  172 |  CHA
 109  Joel Embiid               =  +0.79      727  |   -0.14  193 |   +0.93   61 |   +2.44  119 |  PHI
 110  Daniel Gafford            =  +0.78      780  |   +2.47   13 |   -1.69  311 |   +4.11   88 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Mo Bamba                  =  +0.78      369  |   +0.57  119 |   +0.21  139 |   -1.94  199 |  UTA
 112  Caleb Martin              =  +0.77      573  |   +1.81   39 |   -1.04  270 |   +6.08   59 |  DAL
 113  Aday Mara                 =  +0.76      717  |   +1.09   72 |   -0.32  212 |   +3.95   91 |  OKC
 114  Ryan Kalkbrenner          =  +0.75      595  |   +1.81   40 |   -1.06  275 |   +0.63  154 |  CHA
 115  Jusuf Nurkić              =  +0.74      253  |   +1.02   77 |   -0.28  207 |   -0.62  182 |  UTA
 116  Jerami Grant              =  +0.74      545  |   +0.40  135 |   +0.34  125 |   +6.64   49 |  MEM
 117  James Harden              =  +0.73     1091  |   +0.26  154 |   +0.47  113 |   +0.11  163 |  CLE
 118  Jalen Suggs               =  +0.67      728  |   -0.57  240 |   +1.24   47 |   +3.30  101 |  ORL
 119  Brandon Miller            =  +0.67      990  |   +1.21   62 |   -0.54  230 |   -1.98  201 |  CHA
 120  Bennett Stirtz            =  +0.66      721  |   -0.07  183 |   +0.73   83 |   +2.91  108 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Onyeka Okongwu            =  +0.62     1004  |   +0.43  131 |   +0.18  146 |   +1.87  127 |  ATL
 122  Buddy Hield               =  +0.60      601  |   +0.53  125 |   +0.08  158 |   -0.71  183 |  CHI
 123  Jaylen Clark              =  +0.58      242  |   -0.36  223 |   +0.94   58 |   +7.01   47 |  MIN
 124  Giannis Antetokounmpo     =  +0.55     1025  |   +0.72  102 |   -0.17  196 |   +1.47  133 |  MIA
 125  Olivier-Maxence Prosper   =  +0.55      257  |   +0.44  130 |   +0.11  153 |   +6.50   54 |  MEM
 126  Noa Essengue              =  +0.53      398  |   +0.94   85 |   -0.41  220 |   +1.01  144 |  CHI
 127  Jordan Hawkins            =  +0.52      249  |   +0.83   97 |   -0.31  210 |   +1.79  129 |  CHI
 128  Jamison Battle            =  +0.50      588  |   +0.10  166 |   +0.40  122 |   +0.72  152 |  TOR
 129  Kevin Huerter             =  +0.50      866  |   -1.42  308 |   +1.91   19 |   +2.82  109 |  DET
 130  Khaman Maluach            =  +0.48      684  |   +1.22   61 |   -0.74  247 |   +0.01  168 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Brandon Williams          =  +0.47      447  |   +0.79   99 |   -0.32  211 |   -0.16  175 |  GSW
 132  Kris Dunn                 =  +0.47      768  |   -0.33  216 |   +0.80   76 |   -1.98  200 |  DEN
 133  Tidjane Salaün            =  +0.42      385  |   +0.26  153 |   +0.16  148 |   -0.78  185 |  CHA
 134  Daeqwon Plowden           =  +0.41      235  |   +0.20  158 |   +0.21  140 |   -4.43  241 |  SAC
 135  Reed Sheppard             =  +0.41      595  |   +0.65  110 |   -0.24  201 |   +6.61   50 |  HOU
 136  Ayo Dosunmu               =  +0.41     1160  |   -0.85  264 |   +1.26   45 |   +4.65   81 |  MIN
 137  Tyler Kolek               =  +0.41      326  |   +0.51  126 |   -0.11  188 |   +4.91   74 |  NYK
 138  Max Christie              =  +0.39      480  |   -0.25  206 |   +0.65   91 |   +2.95  107 |  DAL
 139  Cameron Boozer            =  +0.39      605  |   +1.14   70 |   -0.75  248 |   +5.48   67 |  MEM
 140  Zion Williamson           =  +0.37     1045  |   +1.18   65 |   -0.81  252 |   -4.55  244 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Alijah Martin             =  +0.37      425  |   -0.52  236 |   +0.89   62 |   -0.38  179 |  TOR
 142  Jared McCain              =  +0.37      998  |   +1.35   55 |   -0.98  266 |   +3.21  103 |  OKC
 143  OG Anunoby                =  +0.35      905  |   -0.08  184 |   +0.43  115 |   +1.85  128 |  NYK
 144  Grant Williams            =  +0.32      405  |   +1.00   80 |   -0.68  241 |   -0.19  177 |  CHA
 145  Mikel Brown Jr.           =  +0.32      786  |   -0.49  231 |   +0.80   75 |   -1.90  198 |  BKN
 146  Zyon Pullin               =  +0.30      256  |   -0.58  241 |   +0.88   66 |   +4.92   73 |  MIN
 147  Kelly Oubre Jr.           =  +0.30      852  |   +1.01   78 |   -0.71  245 |   +1.39  134 |  IND
 148  Ryan Conwell              =  +0.28      621  |   +0.29  147 |   -0.01  169 |   +0.93  147 |  MIA
 149  Julian Strawther          =  +0.27      312  |   +0.31  146 |   -0.04  179 |   +1.57  132 |  DEN
 150  Cade Cunningham           =  +0.26      524  |   +0.39  136 |   -0.13  191 |   +2.55  116 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Grant Nelson              =  +0.24      270  |   +0.01  173 |   +0.23  136 |   -2.11  205 |  BKN
 152  Craig Porter Jr.          =  +0.23      331  |   +0.08  168 |   +0.15  150 |   +0.98  145 |  CLE
 153  Dylan Cardwell            =  +0.19      266  |   -0.42  228 |   +0.61   95 |   -5.38  257 |  SAC
 154  Isaiah Collier            =  +0.19      342  |   -0.63  245 |   +0.82   72 |   -3.01  221 |  UTA
 155  Jay Huff                  =  +0.18      353  |   -0.70  254 |   +0.88   64 |   +0.89  148 |  IND
 156  Quentin Grimes            =  +0.17      941  |   +0.21  157 |   -0.04  175 |   +4.12   87 |  LAL
 157  Keldon Johnson            =  +0.16      582  |   -0.29  210 |   +0.45  114 |   +7.67   42 |  SAS
 158  Jordan Walsh              =  +0.16      475  |   +0.08  169 |   +0.08  157 |   +9.94   21 |  BOS
 159  Julius Randle             =  +0.16     1149  |   +0.97   82 |   -0.82  253 |   -2.55  207 |  BKN
 160  Luke Kennard              =  +0.15      475  |   +0.37  139 |   -0.21  199 |   +1.75  130 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  T.J. McConnell            =  +0.12      304  |   -0.11  187 |   +0.23  135 |   +0.48  156 |  IND
 162  Terrence Shannon Jr       =  +0.12      568  |   +0.47  128 |   -0.35  216 |   +5.10   71 |  MIN
 163  Jericho Sims              =  +0.10      224  |   -0.13  191 |   +0.23  138 |   -8.88  300 |  MIL
 164  Donovan Mitchell          =  +0.09     1127  |   +2.30   19 |   -2.21  334 |   -0.57  181 |  CLE
 165  Immanuel Quickley         =  +0.06      933  |   -0.12  190 |   +0.19  145 |   -0.51  180 |  TOR
 166  Javonte Green             =  +0.02      461  |   -0.71  255 |   +0.72   84 |   +3.07  105 |  DET
 167  Zach Collins              =  +0.01      246  |   +0.04  170 |   -0.03  172 |   -3.26  223 |  CHI
 168  Kenrich Williams          =  +0.01      798  |   -0.81  261 |   +0.82   71 |   +2.53  117 |  OKC
 169  Tyrese Maxey              =  -0.01     1151  |   +0.56  121 |   -0.57  232 |   +0.19  161 |  PHI
 170  Nickeil Alexander-Walker  =  -0.01     1048  |   +0.26  150 |   -0.28  205 |   +0.41  157 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Dillon Brooks             =  -0.08      787  |   +0.97   83 |   -1.04  272 |   -4.17  234 |  PHX
 172  Kyshawn George            =  -0.08     1047  |   +0.96   84 |   -1.04  271 |   -4.98  251 |  WAS
 173  Kyle Kuzma                =  -0.08      722  |   -0.83  262 |   +0.75   80 |   -8.17  298 |  MIL
 174  Naz Reid                  =  -0.10     1069  |   -0.58  242 |   +0.48  111 |   -3.16  222 |  CHA
 175  Obi Toppin                =  -0.10      627  |   -0.21  200 |   +0.10  154 |   +0.23  160 |  IND
 176  Tristan da Silva          =  -0.11      946  |   +0.36  142 |   -0.46  224 |   +0.87  149 |  ORL
 177  Svi Mykhailiuk            =  -0.12      602  |   +0.13  164 |   -0.25  202 |   -4.30  239 |  UTA
 178  Norman Powell             =  -0.12      672  |   -0.09  185 |   -0.03  173 |   -6.14  268 |  CHI
 179  Micah Peavy               =  -0.13      354  |   -0.44  230 |   +0.31  126 |   +0.39  158 |  OKC
 180  Josh Dix                  =  -0.14      247  |   -0.90  270 |   +0.75   79 |   -0.81  186 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Jalen Smith               =  -0.15      613  |   +0.53  124 |   -0.68  242 |   -5.75  262 |  CHI
 182  Ryan Rollins              =  -0.16      813  |   -0.74  256 |   +0.58  100 |   -8.45  299 |  MIL
 183  Evan Mobley               =  -0.16      749  |   +0.68  105 |   -0.84  257 |   -0.75  184 |  CLE
 184  P.J. Washington           =  -0.16      672  |   -0.53  237 |   +0.36  124 |   +0.26  159 |  DAL
 185  Ja'Kobe Walter            =  -0.17     1027  |   +0.57  118 |   -0.75  249 |   -1.46  193 |  TOR
 186  Bryce McGowens            =  -0.20      358  |   -0.69  252 |   +0.50  108 |   -5.61  259 |  NOP
 187  Ja Morant                 =  -0.21      523  |   +0.67  106 |   -0.88  261 |   +1.15  139 |  POR
 188  Coby White                =  -0.22      536  |   +1.16   66 |   -1.37  302 |   -4.18  235 |  CHA
 189  Karlo Matković            =  -0.22      334  |   -0.91  273 |   +0.69   86 |   -4.21  236 |  NOP
 190  Rudy Gobert               =  -0.23     1038  |   -1.68  323 |   +1.45   36 |   +4.30   85 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Larry Nance Jr.           =  -0.24      364  |   -1.21  296 |   +0.98   56 |   +0.86  150 |  IND
 192  Nikola Jović              =  -0.27      389  |   -0.54  238 |   +0.27  133 |   -1.07  191 |  MIA
 193  Tre Jones                 =  -0.28      683  |   -1.35  304 |   +1.07   54 |   -2.02  203 |  CHI
 194  Thomas Bryant             =  -0.29      349  |   +0.63  111 |   -0.92  265 |   -2.59  208 |  CLE
 195  Al Horford                =  -0.33      486  |   -2.81  340 |   +2.48   10 |   -1.81  196 |  GSW
 196  Jaylen Wells              =  -0.34      879  |   -0.41  227 |   +0.07  160 |   +3.53   98 |  MEM
 197  Quenton Jackson           =  -0.35      441  |   -1.06  283 |   +0.71   85 |   -0.87  189 |  IND
 198  Jordan McLaughlin         =  -0.36      271  |   -0.66  247 |   +0.30  128 |   +3.32  100 |  SAS
 199  Isaiah Jackson            =  -0.41      428  |   +0.86   93 |   -1.26  295 |   -7.99  296 |  LAC
 200  Zaccharie Risacher        =  -0.41      765  |   -0.91  271 |   +0.51  107 |   +1.37  135 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Pete Nance                =  -0.43      365  |   +1.30   56 |   -1.73  314 |  -10.46  315 |  MIL
 202  Jevon Carter              =  -0.45      352  |   +0.09  167 |   -0.54  231 |   +0.74  151 |  ORL
 203  Michael Porter Jr.        =  -0.46     1020  |   +0.90   91 |   -1.36  299 |   -4.64  246 |  NOP
 204  Trae Young                =  -0.46     1155  |   -1.01  279 |   +0.55  103 |   -5.70  260 |  WAS
 205  Jabari Walker             =  -0.47      390  |   -0.06  182 |   -0.41  221 |   -2.85  216 |  PHI
 206  Amen Thompson             =  -0.48     1047  |   -0.00  175 |   -0.47  225 |   +5.52   66 |  HOU
 207  Jaylon Tyson              =  -0.50      385  |   -0.23  201 |   -0.27  204 |   -2.92  218 |  CLE
 208  Dominick Barlow           =  -0.50      319  |   -1.05  282 |   +0.55  104 |   -1.75  194 |  PHI
 209  Yves Missi                =  -0.53      445  |   -0.49  232 |   -0.04  176 |   -7.56  291 |  NOP
 210  Trey Murphy III           =  -0.55      823  |   +0.59  117 |   -1.13  280 |   -4.14  233 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Kobe Sanders              =  -0.56      646  |   +0.65  107 |   -1.21  291 |   -5.84  264 |  LAC
 212  Domantas Sabonis          =  -0.56      943  |   +0.65  108 |   -1.21  292 |  -12.19  326 |  SAC
 213  Jaylen Brown              =  -0.57      714  |   -0.69  251 |   +0.12  151 |   +0.00  171 |  PHI
 214  Julian Champagnie         =  -0.57     1038  |   +0.26  155 |   -0.83  256 |   +8.29   36 |  SAS
 215  Emanuel Sharp             =  -0.59      541  |   -0.68  249 |   +0.09  156 |   -9.70  310 |  SAC
 216  Mitchell Robinson         =  -0.62      495  |   -1.18  295 |   +0.56  101 |   +5.64   64 |  BOS
 217  Will Riley                =  -0.62      434  |   -1.12  289 |   +0.50  109 |   -6.99  283 |  WAS
 218  Luguentz Dort             =  -0.63      806  |   +0.47  127 |   -1.10  278 |   -0.12  174 |  ATL
 219  Carter Bryant             =  -0.63      590  |   +0.02  172 |   -0.65  237 |   +4.87   77 |  SAS
 220  Braden Smith              =  -0.64      270  |   -1.27  300 |   +0.64   93 |   -5.82  263 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jaime Jaquez Jr.          =  -0.65      664  |   +0.02  171 |   -0.66  239 |   -9.16  305 |  MIL
 222  Scoot Henderson           =  -0.65      830  |   -2.16  336 |   +1.51   34 |   +0.01  167 |  POR
 223  CJ McCollum               =  -0.66      405  |   -0.15  194 |   -0.51  226 |   +1.94  125 |  ATL
 224  Tim Hardaway Jr.          =  -0.68      253  |   -0.36  222 |   -0.33  213 |   -2.84  214 |  MIA
 225  Bones Hyland              =  -0.69      522  |   +1.15   69 |   -1.84  317 |   +2.98  106 |  MIN
 226  Nikola Vučević            =  -0.70      496  |   -0.30  212 |   -0.40  219 |   +0.15  162 |  ORL
 227  Miles McBride             =  -0.71      378  |   -0.38  224 |   -0.33  214 |   +0.02  166 |  NYK
 228  Javon Small               =  -0.73      477  |   +1.56   46 |   -2.29  336 |   +1.02  143 |  MEM
 229  Keyonte George            =  -0.73     1132  |   +0.18  161 |   -0.91  263 |   -5.90  266 |  UTA
 230  Matas Buzelis             =  -0.74      929  |   +0.68  104 |   -1.42  303 |   -5.84  265 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Saddiq Bey                =  -0.77      997  |   +0.28  149 |   -1.05  273 |   -4.52  243 |  NOP
 232  De'Anthony Melton         =  -0.81      558  |   -0.93  274 |   +0.12  152 |   -4.22  238 |  GSW
 233  Tre Johnson               =  -0.86      594  |   -0.33  217 |   -0.53  227 |   -6.67  280 |  WAS
 234  Bennedict Mathurin        =  -0.89      251  |   -0.85  266 |   -0.04  178 |   -6.72  281 |  NOP
 235  Anthony Davis             =  -0.91      934  |   +0.23  156 |   -1.15  281 |   -6.52  277 |  WAS
 236  Jalen Johnson             =  -0.92      694  |   -1.11  288 |   +0.19  143 |   -1.17  192 |  ATL
 237  Hugo González             =  -0.96      457  |   -1.51  314 |   +0.56  102 |   +3.54   97 |  BOS
 238  Isaac Okoro               =  -0.97      823  |   -0.52  235 |   -0.45  223 |   -6.05  267 |  CHI
 239  Malik Monk                =  -0.99      453  |   -0.28  208 |   -0.71  244 |  -10.88  319 |  SAC
 240  Keon Ellis                =  -0.99      546  |   -1.28  302 |   +0.29  131 |   -6.22  271 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Meleek Thomas             =  -1.01      612  |   +0.91   89 |   -1.92  321 |   -2.91  217 |  CLE
 242  Jarred Vanderbilt         =  -1.04      251  |   -1.08  285 |   +0.04  165 |   -4.84  247 |  LAL
 243  Robert Williams III       =  -1.04      427  |   +0.84   95 |   -1.88  318 |   -3.56  228 |  POR
 244  Anthony Black             =  -1.05      908  |   -0.19  199 |   -0.87  259 |   -0.12  173 |  ORL
 245  Scotty Pippen Jr.         =  -1.09      268  |   -1.08  284 |   -0.01  171 |   -2.84  215 |  MEM
 246  Pelle Larsson             =  -1.10      814  |   -1.50  313 |   +0.41  119 |   +0.01  170 |  MIA
 247  Aaron Gordon              =  -1.10      805  |   +0.18  160 |   -1.28  296 |   +0.08  164 |  LAC
 248  Georges Niang             =  -1.11      605  |   +0.11  165 |   -1.22  293 |   -2.67  209 |  GSW
 249  Rui Hachimura             =  -1.12      738  |   -0.05  181 |   -1.06  274 |   -6.38  275 |  DEN
 250  James Wiseman             =  -1.14      251  |   -1.93  331 |   +0.79   77 |   -7.28  288 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jarace Walker             =  -1.20      386  |   -1.14  292 |   -0.06  181 |   -3.58  229 |  IND
 252  Aaron Nesmith             =  -1.24      872  |   -0.17  197 |   -1.07  277 |   -1.80  195 |  IND
 253  Josh Giddey               =  -1.26      882  |   +0.92   87 |   -2.19  333 |   -7.14  286 |  CHI
 254  Jalen Brunson             =  -1.27     1173  |   -0.63  244 |   -0.64  236 |   +0.01  169 |  NYK
 255  Jase Richardson           =  -1.28      288  |   -1.28  301 |   -0.00  167 |   -5.03  253 |  ORL
 256  Sandro Mamukelashvili     =  -1.31      669  |   -0.27  207 |   -1.03  269 |   -0.19  176 |  LAL
 257  Gary Trent Jr.            =  -1.33      238  |   -1.13  291 |   -0.20  198 |  -11.29  321 |  POR
 258  Grayson Allen             =  -1.36      793  |   -0.29  211 |   -1.06  276 |   -4.58  245 |  CHA
 259  Egor Dëmin                =  -1.37      588  |   +0.77  100 |   -2.14  330 |   -5.71  261 |  BKN
 260  Brayden Burries           =  -1.37      899  |   +0.26  151 |   -1.63  309 |  -11.20  320 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Darryn Peterson           =  -1.38      826  |   -1.39  307 |   +0.01  166 |   -7.82  295 |  UTA
 262  Walter Clayton Jr.        =  -1.40      476  |   -0.15  195 |   -1.25  294 |   -0.85  187 |  DAL
 263  RJ Barrett                =  -1.41      809  |   -0.99  278 |   -0.42  222 |   -4.21  237 |  TOR
 264  Ousmane Dieng             =  -1.42      441  |   +0.86   94 |   -2.27  335 |  -12.34  328 |  MIL
 265  Kentavious Caldwell-Pope  =  -1.42      784  |   -0.25  205 |   -1.17  285 |   -3.00  220 |  PHI
 266  Andre Drummond            =  -1.42      288  |   -2.11  334 |   +0.68   87 |   -5.14  255 |  NYK
 267  Peyton Watson             =  -1.42      783  |   -0.69  250 |   -0.73  246 |   -2.69  211 |  CLE
 268  Khris Middleton           =  -1.43      321  |   -1.37  306 |   -0.06  180 |   -9.58  308 |  WAS
 269  Oso Ighodaro              =  -1.43      728  |   -0.81  260 |   -0.62  235 |   -4.85  248 |  PHX
 270  Myles Turner              =  -1.43      497  |   -1.36  305 |   -0.08  184 |  -11.66  322 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Marvin Bagley III         =  -1.44      426  |   -0.31  213 |   -1.13  279 |   -6.18  269 |  DEN
 272  Bilal Coulibaly           =  -1.45      780  |   -0.25  204 |   -1.20  287 |   -7.33  290 |  WAS
 273  Myron Gardner             =  -1.46      290  |   -1.17  293 |   -0.29  208 |   -6.51  276 |  MIA
 274  Trevon Brazile            =  -1.47      450  |   -0.88  267 |   -0.59  234 |   -4.08  232 |  DEN
 275  Keaton Wagler             =  -1.47      697  |   -1.26  299 |   -0.22  200 |   -7.25  287 |  LAC
 276  Sion James                =  -1.48      662  |   -1.45  309 |   -0.03  174 |   -5.33  256 |  CHA
 277  Tyrese Proctor            =  -1.48      499  |   -0.11  188 |   -1.37  300 |   -6.23  272 |  CLE
 278  Jordan Poole              =  -1.48      572  |   +0.60  116 |   -2.09  328 |   -7.02  285 |  BKN
 279  Charles Bassey            =  -1.49      590  |   -0.70  253 |   -0.79  251 |   -4.33  240 |  GSW
 280  Ivica Zubac               =  -1.49      761  |   -0.50  233 |   -0.99  267 |   -2.73  212 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Jaxson Hayes              =  -1.51      675  |   -1.56  317 |   +0.05  164 |   -9.15  303 |  UTA
 282  Jamal Cain                =  -1.53      331  |   -1.58  318 |   +0.05  163 |   -5.42  258 |  ORL
 283  Leaky Black               =  -1.54      397  |   -2.19  337 |   +0.65   90 |  -12.96  331 |  SAC
 284  Derik Queen               =  -1.54      787  |   -0.95  276 |   -0.59  233 |   -6.18  270 |  NOP
 285  AJ Dybantsa               =  -1.55     1029  |   -0.34  218 |   -1.21  289 |   -7.76  293 |  WAS
 286  Harrison Barnes           =  -1.55      398  |   -1.83  329 |   +0.28  132 |   +2.75  110 |  SAS
 287  Noah Clowney              =  -1.63      712  |   -0.05  179 |   -1.58  307 |   -7.29  289 |  BKN
 288  Jose Alvarado             =  -1.63      340  |   -1.79  328 |   +0.15  149 |   -6.53  278 |  NYK
 289  Jaylin Williams           =  -1.67      223  |   -0.84  263 |   -0.83  255 |   -6.99  284 |  OKC
 290  Moussa Diabaté            =  -1.68      794  |   -2.97  341 |   +1.29   44 |   -6.37  274 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Bub Carrington            =  -1.69      428  |   -0.35  220 |   -1.34  298 |   -9.64  309 |  WAS
 292  Draymond Green            =  -1.70      622  |   -1.05  281 |   -0.65  238 |   -4.98  250 |  GSW
 293  Baba Miller               =  -1.70      328  |   -0.33  215 |   -1.37  301 |  -10.38  312 |  LAC
 294  Chaney Johnson            =  -1.71      248  |   -2.45  339 |   +0.75   81 |  -14.02  339 |  BKN
 295  Nolan Traore              =  -1.73      312  |   +0.29  148 |   -2.01  324 |  -10.43  313 |  BKN
 296  Lauri Markkanen           =  -1.73      572  |   +0.33  144 |   -2.06  326 |   -9.43  306 |  UTA
 297  Brandon Ingram            =  -1.73      475  |   -1.48  312 |   -0.25  203 |  -12.03  324 |  LAC
 298  Zach LaVine               =  -1.75      792  |   -0.00  174 |   -1.75  315 |  -13.72  336 |  SAC
 299  Anfernee Simons           =  -1.76      738  |   -0.91  272 |   -0.84  258 |   -3.56  226 |  PHI
 300  Keegan Murray             =  -1.76      552  |   -0.89  268 |   -0.88  260 |  -13.36  333 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Ronald Holland II         =  -1.81      507  |   -1.70  324 |   -0.11  189 |   -1.82  197 |  DET
 302  Jayson Kent               =  -1.81      307  |   -1.73  325 |   -0.08  185 |   -6.97  282 |  POR
 303  Dejounte Murray           =  -1.88      544  |   -0.42  229 |   -1.46  305 |   -7.78  294 |  PHX
 304  Devin Booker              =  -1.98     1202  |   +0.14  163 |   -2.13  329 |   -4.50  242 |  PHX
 305  Nate Ament                =  -2.01      568  |   +0.16  162 |   -2.17  331 |  -13.91  338 |  MIL
 306  Kasparas Jakučionis       =  -2.02      416  |   -1.68  322 |   -0.34  215 |  -13.35  332 |  MIL
 307  Tyler Herro               =  -2.08      922  |   +0.56  120 |   -2.65  339 |  -11.70  323 |  MIL
 308  Bogdan Bogdanović         =  -2.10      329  |   -0.05  180 |   -2.05  325 |   -3.29  224 |  HOU
 309  Deandre Ayton             =  -2.11      335  |   -0.95  275 |   -1.16  283 |  -12.52  330 |  WAS
 310  Naji Marshall             =  -2.14      603  |   -2.04  333 |   -0.09  187 |   -2.99  219 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Josh Okogie               =  -2.16      529  |   -3.40  342 |   +1.24   46 |  -10.67  316 |  UTA
 312  Kel'el Ware               =  -2.16      851  |   -0.99  277 |   -1.17  286 |  -12.30  327 |  MIL
 313  Leonard Miller            =  -2.19      246  |   -1.18  294 |   -1.01  268 |  -12.41  329 |  CHI
 314  Jamal Shead               =  -2.23      786  |   -0.24  202 |   -1.99  322 |   -4.91  249 |  TOR
 315  Kingston Flemings         =  -2.29      771  |   -0.28  209 |   -2.01  323 |   -3.72  230 |  ATL
 316  Royce O'Neale             =  -2.31      376  |   -1.65  320 |   -0.66  240 |  -10.13  311 |  CHA
 317  Collin Sexton             =  -2.37      557  |   -1.66  321 |   -0.70  243 |   -3.56  227 |  LAL
 318  Mikal Bridges             =  -2.37     1051  |   -1.55  316 |   -0.82  254 |   -2.03  204 |  NYK
 319  Payton Pritchard          =  -2.38      867  |   -1.59  319 |   -0.79  250 |   +3.34   99 |  BOS
 320  Brice Sensabaugh          =  -2.43      705  |   -0.54  239 |   -1.89  319 |   -9.16  304 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Jock Landale              =  -2.43      303  |   -0.35  221 |   -2.08  327 |   -8.97  301 |  ATL
 322  DeMar DeRozan             =  -2.44      538  |   -1.24  298 |   -1.21  288 |   -6.61  279 |  DEN
 323  Max Strus                 =  -2.45      685  |   -1.54  315 |   -0.91  264 |  -10.86  318 |  LAC
 324  John Collins              =  -2.48      784  |   -1.04  280 |   -1.43  304 |   -2.29  206 |  DET
 325  Will Richard              =  -2.56      540  |   -0.89  269 |   -1.67  310 |   -8.08  297 |  GSW
 326  Ziaire Williams           =  -2.58      661  |   -0.17  196 |   -2.41  337 |   -1.99  202 |  LAL
 327  De'Andre Hunter           =  -2.59      981  |   -2.20  338 |   -0.39  218 |  -13.70  335 |  SAC
 328  Yaxel Lendeborg           =  -2.64     1097  |   -0.80  259 |   -1.83  316 |   -5.01  252 |  GSW
 329  Isaiah Stewart            =  -2.66      543  |   -1.75  326 |   -0.91  262 |   -3.78  231 |  MEM
 330  Darius Acuff Jr.          =  -2.69     1162  |   -0.80  258 |   -1.89  320 |  -13.50  334 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Mario Hezonja             =  -2.70      412  |   -1.11  287 |   -1.60  308 |   -9.55  307 |  CLE
 332  Moritz Wagner             =  -2.75      367  |   -1.45  310 |   -1.30  297 |  -13.88  337 |  BKN
 333  Jaren Jackson Jr.         =  -2.93      257  |   -1.23  297 |   -1.70  312 |  -17.58  343 |  UTA
 334  AJ Green                  =  -2.99      613  |   -1.78  327 |   -1.21  290 |  -15.57  341 |  MIL
 335  Caleb Wilson              =  -3.03      370  |   -0.85  265 |   -2.18  332 |  -15.45  340 |  CHI
 336  Jeremiah Fears            =  -3.46     1128  |   -0.59  243 |   -2.87  341 |   -9.11  302 |  NOP
 337  Darius Garland            =  -3.58      905  |   -0.04  177 |   -3.54  342 |  -10.45  314 |  LAC
 338  Jalen Green               =  -3.62      944  |   -2.13  335 |   -1.49  306 |  -10.69  317 |  NOP
 339  Precious Achiuwa          =  -3.64      713  |   -1.94  332 |   -1.70  313 |  -16.70  342 |  SAC
 340  Nique Clifford            =  -3.93      384  |   -1.13  290 |   -2.80  340 |  -12.17  325 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Luke Kornet               =  -3.97      493  |   -1.47  311 |   -2.51  338 |   -5.07  254 |  SAS
 342  Andrew Wiggins            =  -4.18      716  |   -0.12  189 |   -4.06  343 |   -7.72  292 |  MIA
 343  Sidy Cissoko              =  -4.26      803  |   -4.11  343 |   -0.15  195 |   -6.34  273 |  POR
```
