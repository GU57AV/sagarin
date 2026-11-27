# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · [College basketball ratings](README.md)

Through 2026-11-25. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 November 25 Wednesday, 269 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 119+ minutes. Ratings are pulled toward average by 2000 possessions' worth of evidence
(ridge regression), so short-minute players sit near zero. Home court = +1.7 points per
48 minutes; pace = 98.2 possessions per team per 48.

________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.49      550  |   +2.46    8 |   +4.03    1 |  +25.53    1 |  SAS
   2  De'Aaron Fox              =  +5.26      464  |   +2.10   19 |   +3.16    6 |  +24.31    2 |  SAS
   3  Alex Caruso               =  +4.79      257  |   +0.91   74 |   +3.88    2 |  +21.73    3 |  OKC
   4  Landry Shamet             =  +4.53      488  |   +1.66   36 |   +2.87    9 |  +16.20    9 |  NYK
   5  Neemias Queta             =  +4.21      397  |   +1.56   41 |   +2.65   11 |  +21.42    4 |  BOS
   6  Dylan Harper              =  +3.68      475  |   +1.89   25 |   +1.79   18 |  +19.32    7 |  SAS
   7  Jaden McDaniels           =  +3.66      649  |   +1.63   39 |   +2.03   16 |  +13.97   14 |  MIN
   8  Jabari Smith Jr.          =  +3.66      625  |   +2.47    7 |   +1.19   35 |  +12.93   22 |  HOU
   9  Sam Hauser                =  +3.50      380  |   +2.14   14 |   +1.36   32 |  +19.52    6 |  BOS
  10  Stephen Curry             =  +3.40      265  |   -0.00  161 |   +3.41    5 |  +12.70   23 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Luka Dončić               =  +3.27      578  |   +2.98    3 |   +0.28  124 |  +13.60   16 |  LAL
  12  Dyson Daniels             =  +3.09      538  |   +0.15  138 |   +2.94    7 |   +8.72   58 |  ATL
  13  Cooper Flagg              =  +3.06      566  |   +0.91   75 |   +2.15   14 |   +7.33   70 |  DAL
  14  Walker Kessler            =  +3.00      529  |   +2.26   13 |   +0.74   77 |  +13.37   18 |  LAL
  15  Damian Lillard            =  +2.91      540  |   +1.27   51 |   +1.64   21 |   +9.78   48 |  POR
  16  Paul George               =  +2.91      455  |   +2.34   11 |   +0.57   90 |  +16.14   10 |  BOS
  17  Austin Reaves             =  +2.87      423  |   +2.40   10 |   +0.48  102 |  +14.11   12 |  LAL
  18  Karl-Anthony Towns        =  +2.81      553  |   +1.72   31 |   +1.09   44 |  +10.62   37 |  NYK
  19  Cam Spencer               =  +2.80      435  |   +1.67   34 |   +1.13   37 |  +13.41   17 |  MEM
  20  Derrick White             =  +2.77      510  |   +1.66   35 |   +1.11   41 |  +14.05   13 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Jrue Holiday              =  +2.76      493  |   +2.85    4 |   -0.09  175 |   +9.01   55 |  POR
  22  Zach Edey                 =  +2.75      305  |   -1.01  272 |   +3.76    3 |  +15.46   11 |  MEM
  23  Donovan Clingan           =  +2.70      467  |   +1.74   30 |   +0.96   56 |   +9.93   47 |  POR
  24  Kevin Durant              =  +2.65      637  |   +2.12   17 |   +0.53   96 |  +10.89   32 |  HOU
  25  Kyrie Irving              =  +2.49      464  |   +2.06   20 |   +0.43  108 |   +7.31   71 |  DAL
  26  Ajay Mitchell             =  +2.48      479  |   +1.05   67 |   +1.44   28 |   +6.88   75 |  OKC
  27  Daniss Jenkins            =  +2.44      522  |   +0.69   91 |   +1.75   19 |   +8.87   57 |  DET
  28  Paul Reed                 =  +2.44      442  |   +1.01   71 |   +1.42   29 |  +11.10   31 |  DET
  29  Fred VanVleet             =  +2.41      486  |   +1.83   29 |   +0.58   88 |  +12.40   25 |  HOU
  30  Jamal Murray              =  +2.38      591  |   +1.96   23 |   +0.43  110 |   +7.43   69 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Ausar Thompson            =  +2.30      470  |   +0.73   88 |   +1.57   22 |   +9.26   54 |  DET
  32  Ayo Dosunmu               =  +2.24      605  |   -0.56  226 |   +2.79   10 |  +11.57   30 |  MIN
  33  Goga Bitadze              =  +2.17      197  |   +1.64   38 |   +0.53   97 |  +11.64   29 |  ORL
  34  Christian Braun           =  +2.16      537  |   +1.39   48 |   +0.78   73 |   +7.68   65 |  DEN
  35  Daniel Gafford            =  +2.16      405  |   +2.31   12 |   -0.15  179 |   +7.92   64 |  DAL
  36  Luke Kennard              =  +2.14      275  |   +2.61    6 |   -0.47  209 |  +10.22   43 |  PHX
  37  LaMelo Ball               =  +2.11      542  |   -0.14  177 |   +2.25   13 |  +12.62   24 |  MIN
  38  Alperen Sengun            =  +2.04      558  |   +1.98   21 |   +0.06  155 |  +10.43   42 |  HOU
  39  Gui Santos                =  +2.02      293  |   +3.09    1 |   -1.07  269 |   +6.81   76 |  GSW
  40  Joan Beringer             =  +1.96      322  |   +2.12   16 |   -0.16  181 |  +12.10   27 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Jonathan Kuminga          =  +1.93      555  |   +0.67   93 |   +1.25   34 |  +11.80   28 |  MIN
  42  Cedric Coward             =  +1.91      517  |   +2.64    5 |   -0.72  236 |  +10.56   39 |  MEM
  43  Allen Graves              =  +1.87      287  |   +1.08   63 |   +0.79   70 |   +8.01   62 |  TOR
  44  Javonte Green             =  +1.83      328  |   +0.49  108 |   +1.35   33 |  +10.59   38 |  DET
  45  Jayson Tatum              =  +1.82      552  |   +0.38  117 |   +1.44   27 |  +10.55   40 |  BOS
  46  Trey Lyles                =  +1.81      362  |   +1.42   46 |   +0.38  113 |  +12.26   26 |  MIN
  47  Anthony Edwards           =  +1.75      135  |   +0.68   92 |   +1.08   46 |  +21.16    5 |  MIN
  48  Collin Gillespie          =  +1.74      419  |   +0.81   81 |   +0.93   60 |   +5.63   89 |  PHX
  49  Ryan Dunn                 =  +1.73      263  |   +0.78   84 |   +0.95   58 |   +8.45   60 |  PHX
  50  Corey Kispert             =  +1.71      126  |   +0.78   83 |   +0.93   59 |  +19.16    8 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Alijah Martin             =  +1.71      196  |   +0.31  123 |   +1.40   30 |   +9.55   52 |  TOR
  52  Herbert Jones             =  +1.66      469  |   -1.23  285 |   +2.88    8 |   -0.13  159 |  NOP
  53  Jaylen Wells              =  +1.65      501  |   -0.46  216 |   +2.11   15 |   +9.58   49 |  MEM
  54  Deni Avdija               =  +1.60      525  |   +1.87   26 |   -0.28  188 |   +7.68   66 |  POR
  55  Andrew Nembhard           =  +1.59      463  |   +1.84   28 |   -0.25  186 |   +2.12  133 |  IND
  56  VJ Edgecombe              =  +1.55      619  |   +1.20   56 |   +0.35  117 |   +4.85   99 |  PHI
  57  Klay Thompson             =  +1.52      391  |   +1.98   22 |   -0.46  207 |   +5.54   93 |  MIA
  58  Giannis Antetokounmpo     =  +1.52      519  |   +1.48   44 |   +0.03  164 |   +3.89  112 |  MIA
  59  Patrick Williams          =  +1.50      221  |   +0.38  115 |   +1.12   38 |   +5.85   87 |  CHI
  60  Cameron Johnson           =  +1.48      382  |   +2.14   15 |   -0.67  227 |   +6.36   80 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Sam Merrill               =  +1.41      305  |   +0.79   82 |   +0.61   86 |   +4.93   96 |  CLE
  62  Stephon Castle            =  +1.40      572  |   +0.94   72 |   +0.46  103 |  +13.04   20 |  SAS
  63  Jerami Grant              =  +1.30      332  |   +1.51   43 |   -0.21  183 |   +9.96   46 |  MEM
  64  Devin Vassell             =  +1.30      523  |   -0.18  182 |   +1.48   25 |  +13.03   21 |  SAS
  65  Marcus Smart              =  +1.29      275  |   +0.10  144 |   +1.19   36 |  +10.71   34 |  HOU
  66  Gary Payton II            =  +1.26      225  |   -0.28  193 |   +1.54   23 |   +7.18   72 |  GSW
  67  Isaiah Hartenstein        =  +1.25      487  |   +1.36   50 |   -0.11  178 |   +3.77  116 |  OKC
  68  Shai Gilgeous-Alexander   =  +1.24      611  |   +1.94   24 |   -0.71  233 |   +3.70  117 |  OKC
  69  Jordan Hawkins            =  +1.19      120  |   +0.61   98 |   +0.57   91 |   +9.57   50 |  CHI
  70  Duncan Robinson           =  +1.18      367  |   +1.18   57 |   +0.00  166 |   +7.98   63 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Braden Smith              =  +1.18      177  |   +0.11  143 |   +1.07   47 |   +3.83  115 |  IND
  72  Zion Williamson           =  +1.17      559  |   +2.11   18 |   -0.93  256 |   -1.82  181 |  NOP
  73  Josh Green                =  +1.17      341  |   +0.47  109 |   +0.69   80 |   -1.62  176 |  UTA
  74  Jaylon Tyson              =  +1.15      232  |   +1.15   60 |   -0.00  167 |   +4.38  105 |  CLE
  75  Olivier-Maxence Prosper   =  +1.12      165  |   +0.58  102 |   +0.54   95 |  +13.26   19 |  MEM
  76  Keldon Johnson            =  +1.12      466  |   +0.45  110 |   +0.66   84 |   +8.97   56 |  SAS
  77  Ty Jerome                 =  +1.11      418  |   +1.01   70 |   +0.10  147 |   +8.40   61 |  MEM
  78  Jaylen Clark              =  +1.10      163  |   +0.25  127 |   +0.85   66 |  +13.96   15 |  MIN
  79  Georges Niang             =  +1.10      329  |   -0.28  191 |   +1.38   31 |   +3.83  114 |  GSW
  80  Noa Essengue              =  +1.07      208  |   +0.93   73 |   +0.14  142 |   +2.78  126 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Brandon Williams          =  +1.06      175  |   +3.05    2 |   -1.99  314 |   +6.54   78 |  GSW
  82  Toumani Camara            =  +1.05      539  |   +0.63   97 |   +0.43  109 |   +6.38   79 |  POR
  83  Jordan Goodwin            =  +1.05      263  |   +1.46   45 |   -0.41  200 |   +6.23   81 |  PHX
  84  Thomas Bryant             =  +1.03      188  |   +1.08   64 |   -0.05  171 |   +6.08   84 |  CLE
  85  Matisse Thybulle          =  +1.02      448  |   +0.36  118 |   +0.67   83 |  +10.05   44 |  LAL
  86  Brandin Podziemski        =  +1.02      518  |   +0.58  101 |   +0.44  106 |   +0.58  152 |  GSW
  87  Kobe Sanders              =  +0.98      346  |   +0.77   87 |   +0.21  133 |   +0.14  156 |  LAC
  88  Onyeka Okongwu            =  +0.98      525  |   +0.77   85 |   +0.21  135 |   +4.29  107 |  ATL
  89  Aaron Wiggins             =  +0.96      441  |   -0.06  169 |   +1.02   50 |   +4.26  108 |  ATL
  90  Joel Embiid               =  +0.96      448  |   +0.20  133 |   +0.76   74 |   +4.59  104 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Graham Ike                =  +0.95      123  |   +0.03  157 |   +0.92   61 |   +9.56   51 |  GSW
  92  Taylor Hendricks          =  +0.94      229  |   +1.72   32 |   -0.78  243 |  +10.67   36 |  MEM
  93  Quentin Grimes            =  +0.93      466  |   -0.04  167 |   +0.97   55 |   +8.70   59 |  LAL
  94  Gradey Dick               =  +0.90      244  |   +0.07  152 |   +0.83   68 |   +3.03  121 |  LAC
  95  Tyler Kolek               =  +0.88      206  |   +0.59  100 |   +0.29  123 |  +10.68   35 |  NYK
  96  Emanuel Sharp             =  +0.88      305  |   +0.04  156 |   +0.84   67 |   -3.64  201 |  SAC
  97  Nic Claxton               =  +0.87      176  |   -0.09  172 |   +0.96   57 |   +5.88   85 |  CHI
  98  Isaiah Joe                =  +0.86      131  |   +0.08  150 |   +0.79   71 |  +10.44   41 |  DET
  99  Josh Dix                  =  +0.83      168  |   +0.38  116 |   +0.45  105 |   +5.55   92 |  OKC
 100  Mo Bamba                  =  +0.77      323  |   +0.22  131 |   +0.54   94 |   -1.68  177 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Robert Williams III       =  +0.75      249  |   +1.38   49 |   -0.62  221 |   +5.56   91 |  POR
 102  Nikola Jović              =  +0.74      129  |   +0.26  126 |   +0.48  101 |   +6.22   82 |  MIA
 103  Jalen Slawson             =  +0.74      230  |   +0.65   94 |   +0.09  149 |   +2.84  124 |  IND
 104  Sandro Mamukelashvili     =  +0.71      406  |   +1.53   42 |   -0.81  247 |   +7.01   73 |  LAL
 105  Nikola Jokić              =  +0.68      590  |   +0.45  111 |   +0.22  132 |   +3.88  113 |  DEN
 106  Jose Alvarado             =  +0.62      129  |   -0.13  176 |   +0.75   76 |   +7.52   68 |  NYK
 107  Aaron Gordon              =  +0.59      466  |   +0.34  121 |   +0.25  128 |   +4.81  101 |  DEN
 108  Al Horford                =  +0.58      251  |   -3.01  327 |   +3.60    4 |   +0.97  146 |  GSW
 109  Zuby Ejiofor              =  +0.58      135  |   -0.30  195 |   +0.88   63 |  +10.02   45 |  ATL
 110  Davion Mitchell           =  +0.55      607  |   +1.26   52 |   -0.71  234 |   +1.76  136 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Tyrese Proctor            =  +0.51      366  |   +1.85   27 |   -1.33  290 |   +1.02  143 |  CLE
 112  Bobby Portis Jr.          =  +0.50      333  |   +0.15  136 |   +0.34  118 |   +2.01  134 |  MIA
 113  Charles Bassey            =  +0.49      256  |   -0.52  223 |   +1.01   52 |   +0.59  151 |  GSW
 114  Jalen Brunson             =  +0.49      617  |   +0.30  124 |   +0.18  137 |   +4.87   97 |  NYK
 115  Tyrese Haliburton         =  +0.48      132  |   +0.12  141 |   +0.35  116 |   +5.58   90 |  IND
 116  Franz Wagner              =  +0.47      621  |   +0.90   76 |   -0.43  202 |   -1.56  174 |  ORL
 117  Kentavious Caldwell-Pope  =  +0.45      450  |   +1.23   53 |   -0.78  244 |   +2.84  125 |  PHI
 118  Kris Murray               =  +0.45      197  |   -1.45  298 |   +1.90   17 |  +10.87   33 |  MEM
 119  Jaylen Brown              =  +0.43      532  |   -0.69  236 |   +1.12   40 |   +2.68  127 |  PHI
 120  Rudy Gobert               =  +0.42      530  |   -1.98  320 |   +2.41   12 |   +9.34   53 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Ryan Conwell              =  +0.38      274  |   +0.28  125 |   +0.10  146 |   +2.87  123 |  MIA
 122  Christian Anderson        =  +0.36      248  |   -0.20  184 |   +0.56   93 |   -2.79  188 |  CHA
 123  Brook Lopez               =  +0.36      408  |   -0.70  239 |   +1.06   48 |   -4.21  213 |  LAC
 124  Day'Ron Sharpe            =  +0.35      414  |   +1.41   47 |   -1.05  267 |   -2.91  191 |  BKN
 125  Desmond Bane              =  +0.34      556  |   +0.89   77 |   -0.55  216 |   -1.35  171 |  ORL
 126  Jakob Poeltl              =  +0.33      363  |   +0.22  130 |   +0.11  145 |   +0.58  153 |  TOR
 127  AJ Dybantsa               =  +0.30      515  |   +0.24  129 |   +0.06  154 |   -3.86  207 |  WAS
 128  Caleb Martin              =  +0.30      316  |   +1.11   61 |   -0.82  248 |   +3.46  120 |  DAL
 129  Donovan Mitchell          =  +0.27      598  |   +1.68   33 |   -1.41  298 |   -0.20  161 |  CLE
 130  Egor Dëmin                =  +0.25      265  |   +1.21   55 |   -0.95  258 |   -1.48  172 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Peyton Watson             =  +0.25      415  |   -0.86  259 |   +1.12   39 |   +0.15  155 |  CLE
 132  OG Anunoby                =  +0.24      510  |   -0.08  171 |   +0.33  121 |   +5.16   95 |  NYK
 133  Bennett Stirtz            =  +0.24      369  |   +0.05  155 |   +0.19  136 |   +1.70  138 |  OKC
 134  Bam Adebayo               =  +0.24      557  |   +1.07   65 |   -0.83  249 |   +1.35  142 |  MIA
 135  Aday Mara                 =  +0.22      359  |   +0.16  135 |   +0.06  153 |   +2.57  129 |  OKC
 136  LeBron James              =  +0.20      489  |   +0.24  128 |   -0.03  169 |   +1.56  139 |  PHI
 137  Anthony Black             =  +0.19      460  |   +0.17  134 |   +0.02  165 |   -1.54  173 |  ORL
 138  Adem Bona                 =  +0.16      146  |   -0.54  224 |   +0.70   79 |   +1.72  137 |  PHI
 139  Craig Porter Jr.          =  +0.14      153  |   -0.36  203 |   +0.50   99 |   +0.64  149 |  CLE
 140  Reed Sheppard             =  +0.12      316  |   +0.83   79 |   -0.70  232 |   +5.86   86 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Luka Garza                =  +0.11      239  |   +0.07  151 |   +0.04  162 |   +5.84   88 |  BOS
 142  Ryan Kalkbrenner          =  +0.11      281  |   +1.22   54 |   -1.11  273 |   -4.64  218 |  CHA
 143  Pascal Siakam             =  +0.10      551  |   -0.42  209 |   +0.52   98 |   -1.75  180 |  IND
 144  Josh Hart                 =  +0.10      466  |   -1.37  292 |   +1.46   26 |   +3.62  118 |  NYK
 145  Terrence Shannon Jr       =  +0.09      365  |   +0.55  104 |   -0.46  208 |   +6.14   83 |  MIN
 146  Payton Pritchard          =  +0.08      498  |   -0.36  202 |   +0.44  107 |   +6.70   77 |  BOS
 147  GG Jackson                =  +0.07      180  |   +2.42    9 |   -2.35  320 |   +6.91   74 |  MEM
 148  Nickeil Alexander-Walker  =  +0.05      537  |   -0.36  204 |   +0.42  112 |   +1.86  135 |  ATL
 149  Keon Ellis                =  +0.04      308  |   -0.38  206 |   +0.42  111 |   -3.73  205 |  BKN
 150  James Harden              =  +0.01      609  |   +0.05  154 |   -0.04  170 |   -0.96  168 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Keyonte George            =  +0.01      595  |   -0.45  214 |   +0.45  104 |   -6.71  243 |  UTA
 152  Tre Jones                 =  +0.00      349  |   -0.92  264 |   +0.92   62 |   -3.21  198 |  CHI
 153  Obi Toppin                =  -0.01      310  |   +0.63   96 |   -0.64  224 |   -1.26  170 |  IND
 154  Kenrich Williams          =  -0.02      410  |   -0.90  262 |   +0.88   64 |   +1.39  141 |  OKC
 155  Yves Missi                =  -0.06      181  |   -0.34  198 |   +0.28  126 |   -5.36  227 |  NOP
 156  Ryan Rollins              =  -0.09      400  |   -0.81  253 |   +0.72   78 |   -6.55  239 |  MIL
 157  Miles Bridges             =  -0.11      495  |   -0.44  212 |   +0.33  120 |   -3.95  208 |  PHX
 158  Micah Peavy               =  -0.12      236  |   -0.26  188 |   +0.14  143 |   -0.37  165 |  OKC
 159  Zaccharie Risacher        =  -0.14      429  |   -1.65  307 |   +1.50   24 |   -0.73  167 |  DAL
 160  Danny Wolf                =  -0.15      274  |   +0.50  107 |   -0.65  226 |   -4.90  222 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Evan Mobley               =  -0.16      385  |   -0.22  186 |   +0.06  157 |   -1.61  175 |  CLE
 162  Larry Nance Jr.           =  -0.18      216  |   -0.86  258 |   +0.68   82 |   -1.72  179 |  IND
 163  Derrick Jones Jr.         =  -0.18      445  |   -0.83  255 |   +0.65   85 |   -8.77  262 |  LAC
 164  Anthony Davis             =  -0.19      581  |   +0.61   99 |   -0.79  246 |   -2.99  193 |  WAS
 165  Dillon Brooks             =  -0.19      498  |   +0.10  146 |   -0.29  191 |   -4.70  220 |  PHX
 166  Josh Okogie               =  -0.23      329  |   -1.25  286 |   +1.02   51 |   -6.63  241 |  UTA
 167  Isaiah Collier            =  -0.24      249  |   -1.29  287 |   +1.04   49 |   -5.65  232 |  UTA
 168  Cade Cunningham           =  -0.25      524  |   +0.44  113 |   -0.69  231 |   +2.43  131 |  DET
 169  Julian Champagnie         =  -0.27      515  |   +1.05   66 |   -1.32  288 |   +7.52   67 |  SAS
 170  Javon Small               =  -0.28      236  |   +1.66   37 |   -1.94  313 |   +4.86   98 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Alex Sarr                 =  -0.29      478  |   -0.34  200 |   +0.05  158 |   -3.97  210 |  WAS
 172  Jabari Walker             =  -0.30      218  |   +0.09  148 |   -0.38  196 |   +0.84  147 |  PHI
 173  Jalen Smith               =  -0.30      379  |   +1.04   68 |   -1.34  292 |   -7.85  252 |  CHI
 174  RJ Barrett                =  -0.32      477  |   -0.11  175 |   -0.21  184 |   -3.45  200 |  TOR
 175  Tari Eason                =  -0.32      460  |   -1.07  277 |   +0.75   75 |   +4.36  106 |  HOU
 176  Anfernee Simons           =  -0.32      420  |   +0.00  159 |   -0.32  193 |   +0.64  148 |  PHI
 177  Keaton Wagler             =  -0.33      370  |   -0.46  217 |   +0.14  144 |   -3.68  203 |  LAC
 178  Jake LaRavia              =  -0.33      440  |   -0.93  265 |   +0.59   87 |   +5.30   94 |  LAL
 179  Miles McBride             =  -0.34      275  |   -0.06  170 |   -0.28  189 |   +2.96  122 |  NYK
 180  Tristan da Silva          =  -0.34      447  |   -0.01  163 |   -0.33  194 |   -3.85  206 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Kevin Huerter             =  -0.35      463  |   -1.36  291 |   +1.01   53 |   +2.61  128 |  DET
 182  Norman Powell             =  -0.36      384  |   -0.44  211 |   +0.09  151 |   -7.38  249 |  CHI
 183  Scottie Barnes            =  -0.36      412  |   -0.39  207 |   +0.04  163 |   -2.65  185 |  TOR
 184  Draymond Green            =  -0.36      386  |   -2.10  322 |   +1.74   20 |   -2.97  192 |  GSW
 185  Immanuel Quickley         =  -0.37      481  |   -0.42  210 |   +0.06  156 |   -2.66  186 |  TOR
 186  Ronald Holland II         =  -0.37      218  |   -0.94  266 |   +0.57   92 |   +2.43  130 |  DET
 187  Pelle Larsson             =  -0.39      398  |   -1.48  299 |   +1.08   45 |   -0.14  160 |  MIA
 188  CJ McCollum               =  -0.40      369  |   -0.34  199 |   -0.06  172 |   +1.40  140 |  ATL
 189  Kyshawn George            =  -0.41      648  |   +0.53  105 |   -0.94  257 |   -3.96  209 |  WAS
 190  Svi Mykhailiuk            =  -0.41      372  |   -0.60  229 |   +0.18  138 |   -5.41  228 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Will Richard              =  -0.43      331  |   -0.10  174 |   -0.33  195 |   -3.20  197 |  GSW
 192  Marcus Sasser             =  -0.44      179  |   +0.01  158 |   -0.45  205 |   -4.98  223 |  DAL
 193  Harrison Barnes           =  -0.44      261  |   -0.70  238 |   +0.26  127 |   +3.99  111 |  SAS
 194  Meleek Thomas             =  -0.45      367  |   +1.17   58 |   -1.62  306 |   -1.70  178 |  CLE
 195  Karlo Matković            =  -0.48      306  |   -0.72  240 |   +0.24  131 |   -5.63  231 |  NOP
 196  Ace Bailey                =  -0.48      577  |   -0.73  242 |   +0.25  130 |   -7.74  251 |  UTA
 197  Tidjane Salaün            =  -0.50      216  |   -0.09  173 |   -0.41  198 |   -7.58  250 |  CHA
 198  Zach Collins              =  -0.51      145  |   -0.60  230 |   +0.09  148 |   -8.99  264 |  CHI
 199  Baylor Scheierman         =  -0.51      342  |   -1.62  305 |   +1.11   42 |   +4.16  109 |  BOS
 200  Jarred Vanderbilt         =  -0.53      155  |   -0.68  235 |   +0.16  141 |   -0.34  163 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Hugo González             =  -0.53      241  |   -1.39  295 |   +0.86   65 |   +4.14  110 |  BOS
 202  Andre Drummond            =  -0.54      246  |   -0.57  228 |   +0.04  161 |   +0.99  145 |  NYK
 203  Oso Ighodaro              =  -0.56      348  |   -0.77  246 |   +0.21  134 |   -4.35  215 |  PHX
 204  Jay Huff                  =  -0.57      219  |   -0.85  257 |   +0.28  125 |   -3.66  202 |  IND
 205  Kyle Kuzma                =  -0.57      503  |   -0.47  219 |   -0.10  177 |   -8.73  261 |  MIL
 206  Jamison Battle            =  -0.60      313  |   +0.08  149 |   -0.68  229 |   -2.84  190 |  TOR
 207  Isaiah Stewart            =  -0.60      255  |   -0.44  213 |   -0.16  180 |   +3.56  119 |  MEM
 208  Trevon Brazile            =  -0.60      284  |   -0.91  263 |   +0.31  122 |   -3.16  196 |  DEN
 209  Cameron Boozer            =  -0.61      492  |   +1.03   69 |   -1.64  308 |   +4.85  100 |  MEM
 210  Quenton Jackson           =  -0.61      387  |   -1.09  279 |   +0.48  100 |   -3.14  195 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Amen Thompson             =  -0.64      587  |   +0.55  103 |   -1.19  280 |   +4.72  102 |  HOU
 212  Collin Murray-Boyles      =  -0.65      354  |   +0.35  120 |   -1.00  262 |   -4.20  212 |  TOR
 213  Dylan Cardwell            =  -0.66      155  |   -1.03  273 |   +0.38  115 |   -9.82  275 |  SAC
 214  Ziaire Williams           =  -0.69      349  |   +1.57   40 |   -2.26  319 |   +4.63  103 |  LAL
 215  Trey Murphy III           =  -0.69      359  |   +0.77   86 |   -1.46  300 |   -6.81  246 |  NOP
 216  Jordan McLaughlin         =  -0.70      142  |   -0.79  248 |   +0.09  150 |   -4.14  211 |  SAS
 217  Buddy Hield               =  -0.76      304  |   -0.00  160 |   -0.76  240 |   -6.60  240 |  CHI
 218  Jarace Walker             =  -0.76      310  |   -1.34  290 |   +0.58   89 |   -3.08  194 |  IND
 219  Scoot Henderson           =  -0.77      418  |   -1.86  317 |   +1.09   43 |   +0.99  144 |  POR
 220  Michael Porter Jr.        =  -0.78      524  |   +0.10  147 |   -0.87  253 |   -5.86  234 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jarrett Allen             =  -0.78      436  |   +0.13  139 |   -0.91  255 |   -2.45  184 |  CLE
 222  Jevon Carter              =  -0.82      191  |   -1.00  270 |   +0.18  139 |   -5.89  235 |  ORL
 223  Walter Clayton Jr.        =  -0.82      311  |   -0.34  197 |   -0.49  212 |   -1.91  182 |  DAL
 224  Bones Hyland              =  -0.82      273  |   +0.52  106 |   -1.35  294 |   +2.38  132 |  MIN
 225  Dean Wade                 =  -0.82      401  |   +0.64   95 |   -1.46  301 |   -1.17  169 |  PHI
 226  Max Strus                 =  -0.84      264  |   -0.19  183 |   -0.64  223 |   -9.09  266 |  LAC
 227  Khaman Maluach            =  -0.85      319  |   +0.72   89 |   -1.57  303 |   -4.98  224 |  PHX
 228  Jamal Shead               =  -0.86      397  |   -0.46  218 |   -0.39  197 |   -3.70  204 |  TOR
 229  Tyrese Maxey              =  -0.90      650  |   -0.04  168 |   -0.85  250 |   +0.14  157 |  PHI
 230  P.J. Washington           =  -0.91      488  |   -0.26  187 |   -0.65  225 |   -2.33  183 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Bogdan Bogdanović         =  -0.92      229  |   +0.85   78 |   -1.77  311 |   -0.73  166 |  HOU
 232  Dennis Schröder           =  -0.99      270  |   -0.89  261 |   -0.10  176 |   -9.53  270 |  CHA
 233  Julius Randle             =  -0.99      568  |   +0.35  119 |   -1.34  291 |   -6.67  242 |  BKN
 234  Kris Dunn                 =  -0.99      434  |   -1.04  274 |   +0.05  160 |   -8.51  259 |  LAC
 235  Kel'el Ware               =  -1.00      365  |   -0.57  227 |   -0.43  203 |   -9.73  272 |  MIL
 236  Max Christie              =  -1.02      257  |   -0.42  208 |   -0.60  220 |   -4.63  217 |  DAL
 237  Ja'Kobe Walter            =  -1.02      539  |   +0.32  122 |   -1.34  293 |   -4.30  214 |  TOR
 238  Tim Hardaway Jr.          =  -1.03      167  |   +0.06  153 |   -1.09  271 |   -6.15  236 |  MIA
 239  Ivica Zubac               =  -1.03      318  |   -0.28  192 |   -0.75  239 |   -6.73  244 |  IND
 240  Deandre Ayton             =  -1.04      230  |   -0.49  220 |   -0.54  215 |   -9.10  267 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Jalen Johnson             =  -1.05      478  |   -1.10  280 |   +0.05  159 |   -0.35  164 |  ATL
 242  John Collins              =  -1.07      436  |   -0.65  233 |   -0.42  201 |   +0.04  158 |  DET
 243  Sion James                =  -1.07      465  |   -1.85  316 |   +0.78   72 |   -8.25  256 |  CHA
 244  Trae Young                =  -1.09      657  |   -0.83  254 |   -0.26  187 |   -5.50  229 |  WAS
 245  Coby White                =  -1.09      215  |   -0.03  166 |   -1.06  268 |  -12.53  300 |  CHA
 246  Nate Ament                =  -1.10      323  |   +1.16   59 |   -2.26  318 |  -11.18  289 |  MIL
 247  Jaylin Williams           =  -1.14      154  |   -0.26  189 |   -0.88  254 |   -8.14  254 |  OKC
 248  Rui Hachimura             =  -1.15      444  |   +0.12  142 |   -1.27  285 |  -11.28  290 |  LAC
 249  Wendell Carter Jr.        =  -1.17      551  |   -1.33  289 |   +0.16  140 |   -5.16  226 |  ORL
 250  Kelly Oubre Jr.           =  -1.18      396  |   -0.02  164 |   -1.17  278 |   -4.81  221 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Brandon Miller            =  -1.21      468  |   -0.65  234 |   -0.55  217 |   -9.01  265 |  CHA
 252  Tyler Herro               =  -1.21      565  |   +0.22  132 |   -1.42  299 |   -9.78  274 |  MIL
 253  Jase Richardson           =  -1.22      245  |   -1.14  282 |   -0.08  173 |   -8.07  253 |  ORL
 254  Sidy Cissoko              =  -1.22      446  |   -1.55  303 |   +0.33  119 |   -0.25  162 |  POR
 255  Jordan Poole              =  -1.22      296  |   -0.01  162 |   -1.21  282 |  -10.16  278 |  NOP
 256  De'Anthony Melton         =  -1.24      406  |   +0.45  112 |   -1.69  309 |   -5.14  225 |  GSW
 257  De'Andre Hunter           =  -1.24      547  |   -0.21  185 |   -1.03  265 |  -11.50  293 |  SAC
 258  Morez Johnson Jr.         =  -1.27      296  |   -1.96  319 |   +0.69   81 |   -5.86  233 |  DAL
 259  Bub Carrington            =  -1.27      279  |   +0.10  145 |   -1.37  295 |   -8.28  257 |  WAS
 260  Jalen Suggs               =  -1.28      262  |   -1.07  276 |   -0.21  185 |   -8.34  258 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Leaky Black               =  -1.30      247  |   -1.01  271 |   -0.29  190 |  -13.05  305 |  SAC
 262  Devin Booker              =  -1.33      587  |   -0.16  178 |   -1.18  279 |   -6.25  237 |  PHX
 263  LJ Cryer                  =  -1.34      158  |   -0.03  165 |   -1.31  287 |  -11.39  292 |  GSW
 264  Marvin Bagley III         =  -1.34      188  |   -0.38  205 |   -0.97  260 |  -12.15  296 |  DEN
 265  Isaac Okoro               =  -1.36      449  |   -0.83  256 |   -0.53  214 |   -9.31  268 |  CHI
 266  Jock Landale              =  -1.37      139  |   -0.79  251 |   -0.58  218 |  -12.10  295 |  ATL
 267  Darryn Peterson           =  -1.37      574  |   -0.79  249 |   -0.58  219 |   -9.85  276 |  UTA
 268  Isaiah Jackson            =  -1.37      274  |   +0.39  114 |   -1.77  310 |  -13.21  308 |  LAC
 269  Zach LaVine               =  -1.40      527  |   -0.76  244 |   -0.64  222 |  -12.88  304 |  SAC
 270  Jaime Jaquez Jr.          =  -1.40      520  |   -0.54  225 |   -0.86  251 |  -10.29  280 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Mikal Bridges             =  -1.42      486  |   -1.67  309 |   +0.25  129 |   +0.52  154 |  NYK
 272  Jordan Walsh              =  -1.43      257  |   -1.80  315 |   +0.38  114 |   +0.63  150 |  BOS
 273  Khris Middleton           =  -1.44      182  |   -0.31  196 |   -1.13  274 |  -12.20  297 |  WAS
 274  Bilal Coulibaly           =  -1.48      446  |   -1.55  302 |   +0.07  152 |   -7.08  247 |  WAS
 275  Ousmane Dieng             =  -1.48      123  |   -0.72  241 |   -0.76  241 |  -19.70  324 |  MIL
 276  Malik Monk                =  -1.49      273  |   -0.97  268 |   -0.52  213 |  -13.87  310 |  SAC
 277  Chaney Johnson            =  -1.54      226  |   -2.35  325 |   +0.81   69 |  -14.07  311 |  BKN
 278  Kingston Flemings         =  -1.55      285  |   -0.80  252 |   -0.75  238 |   -4.64  219 |  ATL
 279  Domantas Sabonis          =  -1.60      569  |   -0.27  190 |   -1.33  289 |  -12.85  303 |  SAC
 280  Moussa Diabaté            =  -1.60      458  |   -2.57  326 |   +0.97   54 |  -10.20  279 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Luguentz Dort             =  -1.65      421  |   -0.50  221 |   -1.15  276 |   -3.25  199 |  ATL
 282  Noah Clowney              =  -1.65      370  |   -0.17  181 |   -1.48  302 |  -10.57  282 |  BKN
 283  Quinten Post              =  -1.65      145  |   +0.13  140 |   -1.78  312 |   -7.34  248 |  MEM
 284  Naz Reid                  =  -1.68      540  |   -1.66  308 |   -0.02  168 |   -9.77  273 |  CHA
 285  Royce O'Neale             =  -1.69      343  |   -1.49  300 |   -0.20  182 |  -11.11  287 |  CHA
 286  Precious Achiuwa          =  -1.74      347  |   -1.45  297 |   -0.30  192 |  -14.73  314 |  SAC
 287  AJ Green                  =  -1.74      262  |   -0.98  269 |   -0.76  242 |  -14.64  313 |  MIL
 288  Dejounte Murray           =  -1.77      283  |   -0.16  179 |   -1.60  304 |  -11.08  285 |  NOP
 289  Naji Marshall             =  -1.77      362  |   -1.69  311 |   -0.08  174 |   -6.78  245 |  DAL
 290  Matas Buzelis             =  -1.78      507  |   +1.10   62 |   -2.88  324 |  -10.00  277 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Jared McCain              =  -1.78      531  |   -1.08  278 |   -0.71  235 |   -2.77  187 |  OKC
 292  Aaron Nesmith             =  -1.83      410  |   -1.40  296 |   -0.43  204 |   -8.18  255 |  IND
 293  Brayden Burries           =  -1.84      437  |   -0.79  250 |   -1.05  266 |  -12.82  302 |  MIL
 294  Darius Acuff Jr.          =  -1.85      659  |   -0.46  215 |   -1.39  296 |  -12.24  298 |  SAC
 295  Spencer Jones             =  -1.89      167  |   -0.88  260 |   -1.01  264 |  -18.49  323 |  DEN
 296  Caleb Wilson              =  -1.91      307  |   -0.52  222 |   -1.40  297 |  -13.52  309 |  CHI
 297  Moritz Wagner             =  -1.92      290  |   -0.78  247 |   -1.14  275 |  -13.13  306 |  BKN
 298  Nolan Traore              =  -1.93      312  |   +0.15  137 |   -2.08  316 |  -11.30  291 |  BKN
 299  Bennedict Mathurin        =  -1.95      183  |   -1.54  301 |   -0.41  199 |  -15.48  316 |  NOP
 300  Mario Hezonja             =  -1.96      356  |   -0.35  201 |   -1.61  305 |   -6.47  238 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Josh Giddey               =  -2.02      514  |   +0.70   90 |   -2.72  322 |  -10.55  281 |  CHI
 302  Keegan Murray             =  -2.04      354  |   -1.07  275 |   -0.97  261 |  -14.32  312 |  SAC
 303  Collin Sexton             =  -2.04      323  |   -1.37  293 |   -0.67  228 |   -2.82  189 |  LAL
 304  Andrew Wiggins            =  -2.09      444  |   +0.81   80 |   -2.91  325 |   -4.52  216 |  MIA
 305  Brice Sensabaugh          =  -2.10      345  |   -0.94  267 |   -1.16  277 |  -12.27  299 |  UTA
 306  Tre Johnson               =  -2.18      339  |   -1.32  288 |   -0.86  252 |  -11.06  284 |  WAS
 307  Derik Queen               =  -2.18      421  |   -1.18  283 |   -1.00  263 |  -11.04  283 |  NOP
 308  Myles Turner              =  -2.24      453  |   -1.78  314 |   -0.46  206 |  -13.19  307 |  MIL
 309  Jaxson Hayes              =  -2.25      353  |   -1.77  313 |   -0.48  211 |  -15.69  318 |  UTA
 310  Carter Bryant             =  -2.38      203  |   -0.76  245 |   -1.62  307 |   -9.32  269 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  DeMar DeRozan             =  -2.39      332  |   -1.11  281 |   -1.28  286 |  -11.51  294 |  DEN
 312  Mitchell Robinson         =  -2.42      245  |   -1.63  306 |   -0.79  245 |   -5.58  230 |  BOS
 313  Grayson Allen             =  -2.45      353  |   -1.72  312 |   -0.74  237 |  -12.74  301 |  CHA
 314  Nikola Vučević            =  -2.46      160  |   -1.22  284 |   -1.24  284 |  -18.03  321 |  ORL
 315  Lauri Markkanen           =  -2.49      247  |   -1.38  294 |   -1.11  272 |  -18.29  322 |  UTA
 316  Kasparas Jakučionis       =  -2.55      316  |   -1.60  304 |   -0.95  259 |  -15.62  317 |  MIL
 317  Mikel Brown Jr.           =  -2.59      304  |   -2.11  324 |   -0.48  210 |  -15.85  319 |  BKN
 318  Jamal Cain                =  -2.63      228  |   -1.94  318 |   -0.69  230 |  -16.11  320 |  ORL
 319  Jalen Green               =  -2.74      474  |   -0.74  243 |   -1.99  315 |  -11.10  286 |  PHX
 320  Jeremiah Fears            =  -2.81      585  |   -0.62  231 |   -2.20  317 |   -9.60  271 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                                  WINVAL  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Leonard Miller            =  -2.89      168  |   -1.67  310 |   -1.22  283 |  -23.69  326 |  CHI
 322  Saddiq Bey                =  -2.96      582  |   -0.17  180 |   -2.79  323 |  -11.12  288 |  NOP
 323  Luke Kornet               =  -3.13      289  |   -0.70  237 |   -2.43  321 |   -8.55  260 |  SAS
 324  Tyus Jones                =  -3.17      169  |   -2.11  323 |   -1.07  270 |  -26.25  327 |  DEN
 325  Nique Clifford            =  -3.27      194  |   -2.06  321 |   -1.21  281 |  -20.41  325 |  OKC
 326  Yaxel Lendeborg           =  -3.53      570  |   -0.30  194 |   -3.23  326 |   -8.91  263 |  GSW
 327  Darius Garland            =  -3.97      559  |   -0.62  232 |   -3.35  327 |  -14.75  315 |  LAC
```
