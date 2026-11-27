# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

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

Players with 119+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.9 points
per 48 minutes; pace = 98.2 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.48      550  |   +2.45    8 |   +4.03    1 |  +25.53    1 |  SAS
   2  De'Aaron Fox              =  +5.24      464  |   +2.09   19 |   +3.15    6 |  +24.31    2 |  SAS
   3  Alex Caruso               =  +4.79      257  |   +0.91   75 |   +3.88    2 |  +21.73    3 |  OKC
   4  Landry Shamet             =  +4.52      488  |   +1.65   37 |   +2.87    9 |  +16.20    9 |  NYK
   5  Neemias Queta             =  +4.23      397  |   +1.57   40 |   +2.66   11 |  +21.42    4 |  BOS
   6  Dylan Harper              =  +3.67      475  |   +1.89   25 |   +1.79   18 |  +19.32    7 |  SAS
   7  Jabari Smith Jr.          =  +3.66      625  |   +2.47    7 |   +1.19   35 |  +12.93   22 |  HOU
   8  Jaden McDaniels           =  +3.65      649  |   +1.62   39 |   +2.03   16 |  +13.97   14 |  MIN
   9  Sam Hauser                =  +3.50      380  |   +2.15   14 |   +1.36   32 |  +19.52    6 |  BOS
  10  Stephen Curry             =  +3.39      265  |   -0.01  162 |   +3.40    5 |  +12.70   23 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Luka Dončić               =  +3.25      578  |   +2.97    3 |   +0.27  126 |  +13.60   16 |  LAL
  12  Dyson Daniels             =  +3.09      538  |   +0.15  137 |   +2.95    7 |   +8.72   58 |  ATL
  13  Cooper Flagg              =  +3.06      566  |   +0.91   74 |   +2.15   14 |   +7.33   70 |  DAL
  14  Walker Kessler            =  +3.00      529  |   +2.26   13 |   +0.74   77 |  +13.37   18 |  LAL
  15  Damian Lillard            =  +2.93      540  |   +1.28   51 |   +1.65   21 |   +9.78   48 |  POR
  16  Paul George               =  +2.91      455  |   +2.33   11 |   +0.57   91 |  +16.14   10 |  BOS
  17  Austin Reaves             =  +2.88      423  |   +2.40   10 |   +0.48  101 |  +14.11   12 |  LAL
  18  Karl-Anthony Towns        =  +2.81      553  |   +1.72   32 |   +1.09   45 |  +10.62   37 |  NYK
  19  Cam Spencer               =  +2.80      435  |   +1.67   34 |   +1.13   37 |  +13.41   17 |  MEM
  20  Derrick White             =  +2.78      510  |   +1.66   35 |   +1.12   38 |  +14.05   13 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Jrue Holiday              =  +2.77      493  |   +2.85    4 |   -0.08  175 |   +9.01   55 |  POR
  22  Zach Edey                 =  +2.75      305  |   -1.01  271 |   +3.76    3 |  +15.46   11 |  MEM
  23  Donovan Clingan           =  +2.71      467  |   +1.75   30 |   +0.97   55 |   +9.93   47 |  POR
  24  Kevin Durant              =  +2.65      637  |   +2.12   16 |   +0.53   96 |  +10.89   32 |  HOU
  25  Kyrie Irving              =  +2.50      464  |   +2.06   20 |   +0.44  107 |   +7.31   71 |  DAL
  26  Ajay Mitchell             =  +2.48      479  |   +1.04   67 |   +1.43   28 |   +6.88   75 |  OKC
  27  Daniss Jenkins            =  +2.45      522  |   +0.70   91 |   +1.76   19 |   +8.87   57 |  DET
  28  Paul Reed                 =  +2.45      442  |   +1.02   70 |   +1.43   29 |  +11.10   31 |  DET
  29  Fred VanVleet             =  +2.40      486  |   +1.82   29 |   +0.58   90 |  +12.40   25 |  HOU
  30  Jamal Murray              =  +2.38      591  |   +1.96   23 |   +0.42  110 |   +7.43   69 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Ausar Thompson            =  +2.31      470  |   +0.74   88 |   +1.57   22 |   +9.26   54 |  DET
  32  Ayo Dosunmu               =  +2.23      605  |   -0.56  226 |   +2.79   10 |  +11.57   30 |  MIN
  33  Goga Bitadze              =  +2.17      197  |   +1.64   38 |   +0.53   97 |  +11.64   29 |  ORL
  34  Christian Braun           =  +2.16      537  |   +1.39   48 |   +0.77   73 |   +7.68   65 |  DEN
  35  Daniel Gafford            =  +2.15      405  |   +2.31   12 |   -0.16  179 |   +7.92   64 |  DAL
  36  Luke Kennard              =  +2.13      275  |   +2.60    6 |   -0.47  209 |  +10.22   43 |  PHX
  37  LaMelo Ball               =  +2.10      542  |   -0.14  177 |   +2.24   13 |  +12.62   24 |  MIN
  38  Gui Santos                =  +2.03      293  |   +3.10    1 |   -1.06  269 |   +6.81   76 |  GSW
  39  Alperen Sengun            =  +2.02      558  |   +1.97   22 |   +0.05  157 |  +10.43   42 |  HOU
  40  Joan Beringer             =  +1.95      322  |   +2.11   17 |   -0.16  181 |  +12.10   27 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Jonathan Kuminga          =  +1.92      555  |   +0.67   93 |   +1.25   34 |  +11.80   28 |  MIN
  42  Cedric Coward             =  +1.91      517  |   +2.64    5 |   -0.73  236 |  +10.56   39 |  MEM
  43  Allen Graves              =  +1.86      287  |   +1.08   63 |   +0.79   71 |   +8.01   62 |  TOR
  44  Javonte Green             =  +1.85      328  |   +0.50  108 |   +1.35   33 |  +10.59   38 |  DET
  45  Jayson Tatum              =  +1.83      552  |   +0.38  116 |   +1.45   27 |  +10.55   40 |  BOS
  46  Trey Lyles                =  +1.80      362  |   +1.42   46 |   +0.38  113 |  +12.26   26 |  MIN
  47  Anthony Edwards           =  +1.78      135  |   +0.69   92 |   +1.09   46 |  +21.16    5 |  MIN
  48  Collin Gillespie          =  +1.73      419  |   +0.81   80 |   +0.92   61 |   +5.63   89 |  PHX
  49  Corey Kispert             =  +1.72      126  |   +0.79   83 |   +0.93   59 |  +19.16    8 |  ATL
  50  Ryan Dunn                 =  +1.71      263  |   +0.78   84 |   +0.94   58 |   +8.45   60 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Alijah Martin             =  +1.71      196  |   +0.31  123 |   +1.40   30 |   +9.55   52 |  TOR
  52  Jaylen Wells              =  +1.65      501  |   -0.46  215 |   +2.11   15 |   +9.58   49 |  MEM
  53  Herbert Jones             =  +1.65      469  |   -1.23  285 |   +2.88    8 |   -0.13  159 |  NOP
  54  Deni Avdija               =  +1.60      525  |   +1.88   26 |   -0.27  188 |   +7.68   66 |  POR
  55  Andrew Nembhard           =  +1.59      463  |   +1.84   28 |   -0.25  186 |   +2.12  133 |  IND
  56  VJ Edgecombe              =  +1.55      619  |   +1.20   56 |   +0.35  117 |   +4.85   99 |  PHI
  57  Klay Thompson             =  +1.53      391  |   +1.99   21 |   -0.45  207 |   +5.54   93 |  MIA
  58  Giannis Antetokounmpo     =  +1.51      519  |   +1.48   44 |   +0.03  164 |   +3.89  112 |  MIA
  59  Patrick Williams          =  +1.49      221  |   +0.37  117 |   +1.12   40 |   +5.85   87 |  CHI
  60  Cameron Johnson           =  +1.48      382  |   +2.14   15 |   -0.66  227 |   +6.36   80 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Sam Merrill               =  +1.41      305  |   +0.79   82 |   +0.61   86 |   +4.93   96 |  CLE
  62  Stephon Castle            =  +1.41      572  |   +0.94   72 |   +0.47  103 |  +13.04   20 |  SAS
  63  Jerami Grant              =  +1.31      332  |   +1.51   43 |   -0.20  183 |   +9.96   46 |  MEM
  64  Devin Vassell             =  +1.29      523  |   -0.18  182 |   +1.47   25 |  +13.03   21 |  SAS
  65  Marcus Smart              =  +1.28      275  |   +0.10  147 |   +1.18   36 |  +10.71   34 |  HOU
  66  Gary Payton II            =  +1.27      225  |   -0.28  193 |   +1.54   23 |   +7.18   72 |  GSW
  67  Isaiah Hartenstein        =  +1.25      487  |   +1.36   50 |   -0.11  178 |   +3.77  116 |  OKC
  68  Shai Gilgeous-Alexander   =  +1.24      611  |   +1.94   24 |   -0.71  234 |   +3.70  117 |  OKC
  69  Jordan Hawkins            =  +1.18      120  |   +0.61   98 |   +0.57   92 |   +9.57   50 |  CHI
  70  Duncan Robinson           =  +1.18      367  |   +1.18   57 |   -0.00  167 |   +7.98   63 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Braden Smith              =  +1.17      177  |   +0.11  144 |   +1.07   47 |   +3.83  115 |  IND
  72  Josh Green                =  +1.17      341  |   +0.47  109 |   +0.69   80 |   -1.62  176 |  UTA
  73  Jaylon Tyson              =  +1.16      232  |   +1.16   60 |   +0.00  166 |   +4.38  105 |  CLE
  74  Zion Williamson           =  +1.15      559  |   +2.09   18 |   -0.94  257 |   -1.82  181 |  NOP
  75  Keldon Johnson            =  +1.12      466  |   +0.46  110 |   +0.66   84 |   +8.97   56 |  SAS
  76  Ty Jerome                 =  +1.12      418  |   +1.02   71 |   +0.10  146 |   +8.40   61 |  MEM
  77  Olivier-Maxence Prosper   =  +1.12      165  |   +0.58  101 |   +0.54   95 |  +13.26   19 |  MEM
  78  Jaylen Clark              =  +1.10      163  |   +0.25  127 |   +0.85   66 |  +13.96   15 |  MIN
  79  Georges Niang             =  +1.10      329  |   -0.28  192 |   +1.38   31 |   +3.83  114 |  GSW
  80  Noa Essengue              =  +1.08      208  |   +0.93   73 |   +0.15  142 |   +2.78  126 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Toumani Camara            =  +1.07      539  |   +0.63   96 |   +0.43  109 |   +6.38   79 |  POR
  82  Brandon Williams          =  +1.06      175  |   +3.05    2 |   -1.99  315 |   +6.54   78 |  GSW
  83  Jordan Goodwin            =  +1.05      263  |   +1.46   45 |   -0.41  199 |   +6.23   81 |  PHX
  84  Thomas Bryant             =  +1.02      188  |   +1.08   64 |   -0.05  172 |   +6.08   84 |  CLE
  85  Matisse Thybulle          =  +1.02      448  |   +0.36  118 |   +0.67   83 |  +10.05   44 |  LAL
  86  Brandin Podziemski        =  +1.01      518  |   +0.57  102 |   +0.44  108 |   +0.58  152 |  GSW
  87  Onyeka Okongwu            =  +0.98      525  |   +0.77   85 |   +0.21  135 |   +4.29  107 |  ATL
  88  Kobe Sanders              =  +0.98      346  |   +0.76   87 |   +0.21  133 |   +0.14  156 |  LAC
  89  Aaron Wiggins             =  +0.97      441  |   -0.05  169 |   +1.02   50 |   +4.26  108 |  ATL
  90  Joel Embiid               =  +0.96      448  |   +0.20  133 |   +0.76   74 |   +4.59  104 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Graham Ike                =  +0.96      123  |   +0.03  157 |   +0.93   60 |   +9.56   51 |  GSW
  92  Taylor Hendricks          =  +0.95      229  |   +1.72   31 |   -0.78  243 |  +10.67   36 |  MEM
  93  Quentin Grimes            =  +0.91      466  |   -0.05  167 |   +0.96   56 |   +8.70   59 |  LAL
  94  Gradey Dick               =  +0.89      244  |   +0.06  152 |   +0.83   68 |   +3.03  121 |  LAC
  95  Tyler Kolek               =  +0.88      206  |   +0.59  100 |   +0.29  123 |  +10.68   35 |  NYK
  96  Emanuel Sharp             =  +0.87      305  |   +0.04  156 |   +0.83   67 |   -3.64  201 |  SAC
  97  Isaiah Joe                =  +0.87      131  |   +0.08  150 |   +0.79   70 |  +10.44   41 |  DET
  98  Nic Claxton               =  +0.86      176  |   -0.09  173 |   +0.95   57 |   +5.88   85 |  CHI
  99  Josh Dix                  =  +0.84      168  |   +0.38  115 |   +0.46  104 |   +5.55   92 |  OKC
 100  Mo Bamba                  =  +0.76      323  |   +0.22  130 |   +0.54   94 |   -1.68  177 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Robert Williams III       =  +0.76      249  |   +1.38   49 |   -0.62  221 |   +5.56   91 |  POR
 102  Nikola Jović              =  +0.73      129  |   +0.25  126 |   +0.47  102 |   +6.22   82 |  MIA
 103  Jalen Slawson             =  +0.73      230  |   +0.64   94 |   +0.08  151 |   +2.84  124 |  IND
 104  Sandro Mamukelashvili     =  +0.71      406  |   +1.53   42 |   -0.81  247 |   +7.01   73 |  LAL
 105  Nikola Jokić              =  +0.67      590  |   +0.45  111 |   +0.22  132 |   +3.88  113 |  DEN
 106  Jose Alvarado             =  +0.61      129  |   -0.13  176 |   +0.75   76 |   +7.52   68 |  NYK
 107  Aaron Gordon              =  +0.59      466  |   +0.34  121 |   +0.25  128 |   +4.81  101 |  DEN
 108  Zuby Ejiofor              =  +0.58      135  |   -0.30  195 |   +0.88   63 |  +10.02   45 |  ATL
 109  Al Horford                =  +0.58      251  |   -3.02  327 |   +3.59    4 |   +0.97  146 |  GSW
 110  Davion Mitchell           =  +0.55      607  |   +1.26   52 |   -0.71  235 |   +1.76  136 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Tyrese Proctor            =  +0.51      366  |   +1.85   27 |   -1.34  291 |   +1.02  143 |  CLE
 112  Tyrese Haliburton         =  +0.49      132  |   +0.13  140 |   +0.36  116 |   +5.58   90 |  IND
 113  Bobby Portis Jr.          =  +0.49      333  |   +0.15  136 |   +0.34  118 |   +2.01  134 |  MIA
 114  Jalen Brunson             =  +0.49      617  |   +0.30  124 |   +0.18  137 |   +4.87   97 |  NYK
 115  Charles Bassey            =  +0.49      256  |   -0.53  223 |   +1.01   53 |   +0.59  151 |  GSW
 116  Franz Wagner              =  +0.48      621  |   +0.90   76 |   -0.42  202 |   -1.56  174 |  ORL
 117  Kentavious Caldwell-Pope  =  +0.45      450  |   +1.23   53 |   -0.78  244 |   +2.84  125 |  PHI
 118  Kris Murray               =  +0.43      197  |   -1.46  298 |   +1.89   17 |  +10.87   33 |  MEM
 119  Jaylen Brown              =  +0.43      532  |   -0.69  236 |   +1.12   39 |   +2.68  127 |  PHI
 120  Rudy Gobert               =  +0.41      530  |   -1.99  320 |   +2.40   12 |   +9.34   53 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Ryan Conwell              =  +0.38      274  |   +0.28  125 |   +0.10  147 |   +2.87  123 |  MIA
 122  Day'Ron Sharpe            =  +0.36      414  |   +1.41   47 |   -1.05  266 |   -2.91  191 |  BKN
 123  Christian Anderson        =  +0.36      248  |   -0.20  184 |   +0.56   93 |   -2.79  188 |  CHA
 124  Brook Lopez               =  +0.35      408  |   -0.70  239 |   +1.06   48 |   -4.21  213 |  LAC
 125  Desmond Bane              =  +0.35      556  |   +0.90   77 |   -0.55  216 |   -1.35  171 |  ORL
 126  Jakob Poeltl              =  +0.32      363  |   +0.22  131 |   +0.10  145 |   +0.58  153 |  TOR
 127  AJ Dybantsa               =  +0.31      515  |   +0.24  128 |   +0.07  153 |   -3.86  207 |  WAS
 128  Caleb Martin              =  +0.30      316  |   +1.11   61 |   -0.81  248 |   +3.46  120 |  DAL
 129  Donovan Mitchell          =  +0.27      598  |   +1.68   33 |   -1.41  298 |   -0.20  161 |  CLE
 130  OG Anunoby                =  +0.26      510  |   -0.07  171 |   +0.33  120 |   +5.16   95 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Peyton Watson             =  +0.25      415  |   -0.86  259 |   +1.12   41 |   +0.15  155 |  CLE
 132  Egor Dëmin                =  +0.25      265  |   +1.21   55 |   -0.96  259 |   -1.48  172 |  BKN
 133  Bennett Stirtz            =  +0.25      369  |   +0.05  155 |   +0.20  136 |   +1.70  138 |  OKC
 134  Bam Adebayo               =  +0.24      557  |   +1.07   65 |   -0.82  249 |   +1.35  142 |  MIA
 135  Aday Mara                 =  +0.22      359  |   +0.16  135 |   +0.07  154 |   +2.57  129 |  OKC
 136  Anthony Black             =  +0.22      460  |   +0.19  134 |   +0.03  165 |   -1.54  173 |  ORL
 137  LeBron James              =  +0.20      489  |   +0.23  129 |   -0.04  169 |   +1.56  139 |  PHI
 138  Adem Bona                 =  +0.15      146  |   -0.54  224 |   +0.69   79 |   +1.72  137 |  PHI
 139  Craig Porter Jr.          =  +0.14      153  |   -0.36  203 |   +0.50   99 |   +0.64  149 |  CLE
 140  Reed Sheppard             =  +0.12      316  |   +0.83   79 |   -0.70  233 |   +5.86   86 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Luka Garza                =  +0.12      239  |   +0.08  151 |   +0.04  161 |   +5.84   88 |  BOS
 142  Pascal Siakam             =  +0.11      551  |   -0.42  208 |   +0.53   98 |   -1.75  180 |  IND
 143  Ryan Kalkbrenner          =  +0.11      281  |   +1.22   54 |   -1.12  273 |   -4.64  218 |  CHA
 144  Payton Pritchard          =  +0.09      498  |   -0.35  201 |   +0.44  106 |   +6.70   77 |  BOS
 145  Josh Hart                 =  +0.09      466  |   -1.37  292 |   +1.46   26 |   +3.62  118 |  NYK
 146  Terrence Shannon Jr       =  +0.07      365  |   +0.54  104 |   -0.47  208 |   +6.14   83 |  MIN
 147  GG Jackson                =  +0.07      180  |   +2.42    9 |   -2.35  320 |   +6.91   74 |  MEM
 148  Nickeil Alexander-Walker  =  +0.06      537  |   -0.36  204 |   +0.42  112 |   +1.86  135 |  ATL
 149  Keon Ellis                =  +0.05      308  |   -0.38  206 |   +0.42  111 |   -3.73  205 |  BKN
 150  Keyonte George            =  +0.01      595  |   -0.44  213 |   +0.46  105 |   -6.71  243 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Tre Jones                 =  +0.01      349  |   -0.92  263 |   +0.92   62 |   -3.21  198 |  CHI
 152  James Harden              =  +0.01      609  |   +0.05  154 |   -0.04  170 |   -0.96  168 |  CLE
 153  Obi Toppin                =  -0.01      310  |   +0.63   97 |   -0.64  222 |   -1.26  170 |  IND
 154  Kenrich Williams          =  -0.01      410  |   -0.90  262 |   +0.88   64 |   +1.39  141 |  OKC
 155  Yves Missi                =  -0.06      181  |   -0.34  199 |   +0.28  124 |   -5.36  227 |  NOP
 156  Ryan Rollins              =  -0.09      400  |   -0.81  253 |   +0.72   78 |   -6.55  239 |  MIL
 157  Micah Peavy               =  -0.11      236  |   -0.26  187 |   +0.14  143 |   -0.37  165 |  OKC
 158  Miles Bridges             =  -0.11      495  |   -0.44  212 |   +0.33  121 |   -3.95  208 |  PHX
 159  Zaccharie Risacher        =  -0.14      429  |   -1.65  307 |   +1.51   24 |   -0.73  167 |  DAL
 160  Danny Wolf                =  -0.14      274  |   +0.50  107 |   -0.65  225 |   -4.90  222 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Evan Mobley               =  -0.16      385  |   -0.22  186 |   +0.06  156 |   -1.61  175 |  CLE
 162  Larry Nance Jr.           =  -0.17      216  |   -0.85  258 |   +0.68   82 |   -1.72  179 |  IND
 163  Derrick Jones Jr.         =  -0.18      445  |   -0.83  255 |   +0.65   85 |   -8.77  262 |  LAC
 164  Dillon Brooks             =  -0.19      498  |   +0.10  146 |   -0.29  190 |   -4.70  220 |  PHX
 165  Anthony Davis             =  -0.20      581  |   +0.60   99 |   -0.80  246 |   -2.99  193 |  WAS
 166  Josh Okogie               =  -0.23      329  |   -1.25  286 |   +1.02   52 |   -6.63  241 |  UTA
 167  Isaiah Collier            =  -0.25      249  |   -1.29  287 |   +1.04   49 |   -5.65  232 |  UTA
 168  Cade Cunningham           =  -0.25      524  |   +0.44  113 |   -0.69  231 |   +2.43  131 |  DET
 169  Julian Champagnie         =  -0.27      515  |   +1.05   66 |   -1.32  288 |   +7.52   67 |  SAS
 170  Javon Small               =  -0.29      236  |   +1.66   36 |   -1.94  313 |   +4.86   98 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Alex Sarr                 =  -0.30      478  |   -0.35  200 |   +0.05  159 |   -3.97  210 |  WAS
 172  Jabari Walker             =  -0.30      218  |   +0.08  149 |   -0.39  196 |   +0.84  147 |  PHI
 173  Tari Eason                =  -0.31      460  |   -1.07  275 |   +0.76   75 |   +4.36  106 |  HOU
 174  RJ Barrett                =  -0.31      477  |   -0.10  175 |   -0.21  184 |   -3.45  200 |  TOR
 175  Jalen Smith               =  -0.31      379  |   +1.03   68 |   -1.34  292 |   -7.85  252 |  CHI
 176  Anfernee Simons           =  -0.32      420  |   +0.00  159 |   -0.32  193 |   +0.64  148 |  PHI
 177  Keaton Wagler             =  -0.33      370  |   -0.46  217 |   +0.14  144 |   -3.68  203 |  LAC
 178  Jake LaRavia              =  -0.33      440  |   -0.93  265 |   +0.60   87 |   +5.30   94 |  LAL
 179  Miles McBride             =  -0.33      275  |   -0.06  170 |   -0.28  189 |   +2.96  122 |  NYK
 180  Norman Powell             =  -0.33      384  |   -0.43  211 |   +0.10  149 |   -7.38  249 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Kevin Huerter             =  -0.34      463  |   -1.35  291 |   +1.02   51 |   +2.61  128 |  DET
 182  Tristan da Silva          =  -0.34      447  |   -0.01  163 |   -0.33  195 |   -3.85  206 |  ORL
 183  Scottie Barnes            =  -0.35      412  |   -0.39  207 |   +0.04  162 |   -2.65  185 |  TOR
 184  Ronald Holland II         =  -0.36      218  |   -0.93  266 |   +0.58   89 |   +2.43  130 |  DET
 185  Draymond Green            =  -0.37      386  |   -2.10  322 |   +1.73   20 |   -2.97  192 |  GSW
 186  Immanuel Quickley         =  -0.37      481  |   -0.43  210 |   +0.06  155 |   -2.66  186 |  TOR
 187  Pelle Larsson             =  -0.38      398  |   -1.47  299 |   +1.09   44 |   -0.14  160 |  MIA
 188  CJ McCollum               =  -0.39      369  |   -0.34  197 |   -0.05  171 |   +1.40  140 |  ATL
 189  Kyshawn George            =  -0.40      648  |   +0.54  105 |   -0.94  256 |   -3.96  209 |  WAS
 190  Will Richard              =  -0.42      331  |   -0.09  172 |   -0.33  194 |   -3.20  197 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Svi Mykhailiuk            =  -0.42      372  |   -0.60  230 |   +0.18  139 |   -5.41  228 |  UTA
 192  Harrison Barnes           =  -0.44      261  |   -0.70  237 |   +0.26  127 |   +3.99  111 |  SAS
 193  Marcus Sasser             =  -0.44      179  |   +0.01  158 |   -0.45  206 |   -4.98  223 |  DAL
 194  Meleek Thomas             =  -0.46      367  |   +1.16   58 |   -1.63  306 |   -1.70  178 |  CLE
 195  Karlo Matković            =  -0.49      306  |   -0.72  240 |   +0.23  131 |   -5.63  231 |  NOP
 196  Ace Bailey                =  -0.49      577  |   -0.74  242 |   +0.24  130 |   -7.74  251 |  UTA
 197  Zach Collins              =  -0.50      145  |   -0.60  229 |   +0.10  148 |   -8.99  264 |  CHI
 198  Baylor Scheierman         =  -0.51      342  |   -1.62  305 |   +1.11   42 |   +4.16  109 |  BOS
 199  Tidjane Salaün            =  -0.51      216  |   -0.10  174 |   -0.41  200 |   -7.58  250 |  CHA
 200  Jarred Vanderbilt         =  -0.52      155  |   -0.68  235 |   +0.16  141 |   -0.34  163 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Hugo González             =  -0.53      241  |   -1.39  295 |   +0.86   65 |   +4.14  110 |  BOS
 202  Andre Drummond            =  -0.54      246  |   -0.58  228 |   +0.04  163 |   +0.99  145 |  NYK
 203  Oso Ighodaro              =  -0.56      348  |   -0.77  246 |   +0.21  134 |   -4.35  215 |  PHX
 204  Kyle Kuzma                =  -0.57      503  |   -0.47  219 |   -0.10  176 |   -8.73  261 |  MIL
 205  Jay Huff                  =  -0.57      219  |   -0.85  257 |   +0.28  125 |   -3.66  202 |  IND
 206  Jamison Battle            =  -0.60      313  |   +0.08  148 |   -0.68  229 |   -2.84  190 |  TOR
 207  Isaiah Stewart            =  -0.60      255  |   -0.44  214 |   -0.16  180 |   +3.56  119 |  MEM
 208  Quenton Jackson           =  -0.60      387  |   -1.09  279 |   +0.49  100 |   -3.14  195 |  IND
 209  Trevon Brazile            =  -0.61      284  |   -0.92  264 |   +0.31  122 |   -3.16  196 |  DEN
 210  Cameron Boozer            =  -0.61      492  |   +1.03   69 |   -1.64  308 |   +4.85  100 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Amen Thompson             =  -0.64      587  |   +0.55  103 |   -1.19  280 |   +4.72  102 |  HOU
 212  Collin Murray-Boyles      =  -0.65      354  |   +0.35  120 |   -0.99  262 |   -4.20  212 |  TOR
 213  Dylan Cardwell            =  -0.68      155  |   -1.04  274 |   +0.37  115 |   -9.82  275 |  SAC
 214  Trey Murphy III           =  -0.69      359  |   +0.77   86 |   -1.46  300 |   -6.81  246 |  NOP
 215  Jordan McLaughlin         =  -0.70      142  |   -0.78  248 |   +0.09  150 |   -4.14  211 |  SAS
 216  Ziaire Williams           =  -0.70      349  |   +1.57   41 |   -2.26  318 |   +4.63  103 |  LAL
 217  Scoot Henderson           =  -0.75      418  |   -1.85  317 |   +1.10   43 |   +0.99  144 |  POR
 218  Buddy Hield               =  -0.75      304  |   +0.00  160 |   -0.75  239 |   -6.60  240 |  CHI
 219  Jarace Walker             =  -0.76      310  |   -1.34  290 |   +0.58   88 |   -3.08  194 |  IND
 220  Michael Porter Jr.        =  -0.77      524  |   +0.10  145 |   -0.87  253 |   -5.86  234 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jarrett Allen             =  -0.77      436  |   +0.13  139 |   -0.91  255 |   -2.45  184 |  CLE
 222  Jevon Carter              =  -0.81      191  |   -0.99  270 |   +0.18  138 |   -5.89  235 |  ORL
 223  Walter Clayton Jr.        =  -0.83      311  |   -0.34  198 |   -0.49  212 |   -1.91  182 |  DAL
 224  Dean Wade                 =  -0.84      401  |   +0.63   95 |   -1.47  301 |   -1.17  169 |  PHI
 225  Max Strus                 =  -0.84      264  |   -0.20  183 |   -0.64  223 |   -9.09  266 |  LAC
 226  Bones Hyland              =  -0.84      273  |   +0.52  106 |   -1.36  294 |   +2.38  132 |  MIN
 227  Khaman Maluach            =  -0.85      319  |   +0.72   89 |   -1.57  303 |   -4.98  224 |  PHX
 228  Jamal Shead               =  -0.86      397  |   -0.46  218 |   -0.39  197 |   -3.70  204 |  TOR
 229  Tyrese Maxey              =  -0.91      650  |   -0.05  168 |   -0.86  250 |   +0.14  157 |  PHI
 230  Bogdan Bogdanović         =  -0.91      229  |   +0.85   78 |   -1.76  310 |   -0.73  166 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  P.J. Washington           =  -0.91      488  |   -0.26  188 |   -0.65  226 |   -2.33  183 |  DAL
 232  Julius Randle             =  -0.98      568  |   +0.35  119 |   -1.33  290 |   -6.67  242 |  BKN
 233  Dennis Schröder           =  -0.99      270  |   -0.89  261 |   -0.10  177 |   -9.53  270 |  CHA
 234  Kris Dunn                 =  -0.99      434  |   -1.04  273 |   +0.05  158 |   -8.51  259 |  LAC
 235  Kel'el Ware               =  -1.00      365  |   -0.57  227 |   -0.43  204 |   -9.73  272 |  MIL
 236  Max Christie              =  -1.02      257  |   -0.42  209 |   -0.60  220 |   -4.63  217 |  DAL
 237  Ja'Kobe Walter            =  -1.02      539  |   +0.32  122 |   -1.35  293 |   -4.30  214 |  TOR
 238  Ivica Zubac               =  -1.03      318  |   -0.27  191 |   -0.75  238 |   -6.73  244 |  IND
 239  Tim Hardaway Jr.          =  -1.03      167  |   +0.06  153 |   -1.09  271 |   -6.15  236 |  MIA
 240  Deandre Ayton             =  -1.03      230  |   -0.49  220 |   -0.54  215 |   -9.10  267 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Jalen Johnson             =  -1.05      478  |   -1.10  280 |   +0.05  160 |   -0.35  164 |  ATL
 242  John Collins              =  -1.06      436  |   -0.64  233 |   -0.41  201 |   +0.04  158 |  DET
 243  Sion James                =  -1.06      465  |   -1.85  316 |   +0.79   72 |   -8.25  256 |  CHA
 244  Trae Young                =  -1.08      657  |   -0.83  254 |   -0.26  187 |   -5.50  229 |  WAS
 245  Coby White                =  -1.09      215  |   -0.03  166 |   -1.06  268 |  -12.53  300 |  CHA
 246  Nate Ament                =  -1.11      323  |   +1.16   59 |   -2.27  319 |  -11.18  289 |  MIL
 247  Rui Hachimura             =  -1.14      444  |   +0.12  142 |   -1.26  285 |  -11.28  290 |  LAC
 248  Jaylin Williams           =  -1.14      154  |   -0.26  189 |   -0.88  254 |   -8.14  254 |  OKC
 249  Wendell Carter Jr.        =  -1.16      551  |   -1.33  289 |   +0.17  140 |   -5.16  226 |  ORL
 250  Kelly Oubre Jr.           =  -1.19      396  |   -0.02  164 |   -1.17  278 |   -4.81  221 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Brandon Miller            =  -1.21      468  |   -0.65  234 |   -0.55  217 |   -9.01  265 |  CHA
 252  Jase Richardson           =  -1.21      245  |   -1.13  282 |   -0.08  174 |   -8.07  253 |  ORL
 253  Tyler Herro               =  -1.21      565  |   +0.21  132 |   -1.43  299 |   -9.78  274 |  MIL
 254  Sidy Cissoko              =  -1.21      446  |   -1.55  303 |   +0.33  119 |   -0.25  162 |  POR
 255  Jordan Poole              =  -1.22      296  |   -0.01  161 |   -1.22  283 |  -10.16  278 |  NOP
 256  De'Andre Hunter           =  -1.24      547  |   -0.21  185 |   -1.03  265 |  -11.50  293 |  SAC
 257  De'Anthony Melton         =  -1.24      406  |   +0.45  112 |   -1.69  309 |   -5.14  225 |  GSW
 258  Bub Carrington            =  -1.26      279  |   +0.11  143 |   -1.37  295 |   -8.28  257 |  WAS
 259  Morez Johnson Jr.         =  -1.26      296  |   -1.96  319 |   +0.69   81 |   -5.86  233 |  DAL
 260  Jalen Suggs               =  -1.30      262  |   -1.08  278 |   -0.22  185 |   -8.34  258 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Leaky Black               =  -1.32      247  |   -1.02  272 |   -0.30  192 |  -13.05  305 |  SAC
 262  LJ Cryer                  =  -1.32      158  |   -0.02  165 |   -1.30  287 |  -11.39  292 |  GSW
 263  Devin Booker              =  -1.34      587  |   -0.16  178 |   -1.18  279 |   -6.25  237 |  PHX
 264  Marvin Bagley III         =  -1.34      188  |   -0.38  205 |   -0.97  260 |  -12.15  296 |  DEN
 265  Isaac Okoro               =  -1.36      449  |   -0.83  256 |   -0.53  214 |   -9.31  268 |  CHI
 266  Jock Landale              =  -1.37      139  |   -0.79  251 |   -0.58  218 |  -12.10  295 |  ATL
 267  Isaiah Jackson            =  -1.37      274  |   +0.39  114 |   -1.77  311 |  -13.21  308 |  LAC
 268  Darryn Peterson           =  -1.38      574  |   -0.79  249 |   -0.59  219 |   -9.85  276 |  UTA
 269  Jaime Jaquez Jr.          =  -1.41      520  |   -0.54  225 |   -0.86  252 |  -10.29  280 |  MIL
 270  Zach LaVine               =  -1.41      527  |   -0.76  245 |   -0.65  224 |  -12.88  304 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Mikal Bridges             =  -1.43      486  |   -1.67  310 |   +0.24  129 |   +0.52  154 |  NYK
 272  Jordan Walsh              =  -1.43      257  |   -1.81  315 |   +0.38  114 |   +0.63  150 |  BOS
 273  Khris Middleton           =  -1.45      182  |   -0.32  196 |   -1.13  274 |  -12.20  297 |  WAS
 274  Bilal Coulibaly           =  -1.48      446  |   -1.54  302 |   +0.07  152 |   -7.08  247 |  WAS
 275  Ousmane Dieng             =  -1.48      123  |   -0.72  241 |   -0.76  241 |  -19.70  324 |  MIL
 276  Malik Monk                =  -1.50      273  |   -0.98  268 |   -0.52  213 |  -13.87  310 |  SAC
 277  Chaney Johnson            =  -1.52      226  |   -2.34  325 |   +0.82   69 |  -14.07  311 |  BKN
 278  Kingston Flemings         =  -1.55      285  |   -0.80  252 |   -0.75  240 |   -4.64  219 |  ATL
 279  Moussa Diabaté            =  -1.58      458  |   -2.56  326 |   +0.97   54 |  -10.20  279 |  CHA
 280  Domantas Sabonis          =  -1.59      569  |   -0.27  190 |   -1.32  289 |  -12.85  303 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Luguentz Dort             =  -1.64      421  |   -0.49  221 |   -1.15  276 |   -3.25  199 |  ATL
 282  Noah Clowney              =  -1.64      370  |   -0.17  180 |   -1.48  302 |  -10.57  282 |  BKN
 283  Quinten Post              =  -1.65      145  |   +0.13  141 |   -1.78  312 |   -7.34  248 |  MEM
 284  Royce O'Neale             =  -1.68      343  |   -1.49  300 |   -0.19  182 |  -11.11  287 |  CHA
 285  Naz Reid                  =  -1.68      540  |   -1.66  308 |   -0.02  168 |   -9.77  273 |  CHA
 286  Precious Achiuwa          =  -1.74      347  |   -1.45  297 |   -0.30  191 |  -14.73  314 |  SAC
 287  AJ Green                  =  -1.75      262  |   -0.98  269 |   -0.76  242 |  -14.64  313 |  MIL
 288  Naji Marshall             =  -1.76      362  |   -1.69  311 |   -0.08  173 |   -6.78  245 |  DAL
 289  Dejounte Murray           =  -1.77      283  |   -0.16  179 |   -1.61  304 |  -11.08  285 |  NOP
 290  Jared McCain              =  -1.77      531  |   -1.07  276 |   -0.70  232 |   -2.77  187 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Matas Buzelis             =  -1.78      507  |   +1.10   62 |   -2.88  324 |  -10.00  277 |  CHI
 292  Aaron Nesmith             =  -1.82      410  |   -1.39  296 |   -0.43  203 |   -8.18  255 |  IND
 293  Brayden Burries           =  -1.84      437  |   -0.79  250 |   -1.05  267 |  -12.82  302 |  MIL
 294  Darius Acuff Jr.          =  -1.86      659  |   -0.46  216 |   -1.40  297 |  -12.24  298 |  SAC
 295  Spencer Jones             =  -1.89      167  |   -0.88  260 |   -1.01  264 |  -18.49  323 |  DEN
 296  Caleb Wilson              =  -1.90      307  |   -0.51  222 |   -1.39  296 |  -13.52  309 |  CHI
 297  Moritz Wagner             =  -1.92      290  |   -0.78  247 |   -1.13  275 |  -13.13  306 |  BKN
 298  Nolan Traore              =  -1.94      312  |   +0.15  138 |   -2.09  316 |  -11.30  291 |  BKN
 299  Bennedict Mathurin        =  -1.95      183  |   -1.54  301 |   -0.41  198 |  -15.48  316 |  NOP
 300  Mario Hezonja             =  -1.98      356  |   -0.36  202 |   -1.62  305 |   -6.47  238 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Josh Giddey               =  -2.02      514  |   +0.70   90 |   -2.72  322 |  -10.55  281 |  CHI
 302  Collin Sexton             =  -2.04      323  |   -1.37  293 |   -0.67  228 |   -2.82  189 |  LAL
 303  Keegan Murray             =  -2.05      354  |   -1.07  277 |   -0.98  261 |  -14.32  312 |  SAC
 304  Andrew Wiggins            =  -2.11      444  |   +0.81   81 |   -2.91  325 |   -4.52  216 |  MIA
 305  Brice Sensabaugh          =  -2.11      345  |   -0.94  267 |   -1.16  277 |  -12.27  299 |  UTA
 306  Tre Johnson               =  -2.17      339  |   -1.31  288 |   -0.86  251 |  -11.06  284 |  WAS
 307  Derik Queen               =  -2.19      421  |   -1.18  283 |   -1.01  263 |  -11.04  283 |  NOP
 308  Myles Turner              =  -2.22      453  |   -1.77  313 |   -0.45  205 |  -13.19  307 |  MIL
 309  Jaxson Hayes              =  -2.26      353  |   -1.78  314 |   -0.48  211 |  -15.69  318 |  UTA
 310  Carter Bryant             =  -2.38      203  |   -0.76  244 |   -1.63  307 |   -9.32  269 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  DeMar DeRozan             =  -2.39      332  |   -1.11  281 |   -1.28  286 |  -11.51  294 |  DEN
 312  Mitchell Robinson         =  -2.43      245  |   -1.64  306 |   -0.79  245 |   -5.58  230 |  BOS
 313  Nikola Vučević            =  -2.45      160  |   -1.22  284 |   -1.23  284 |  -18.03  321 |  ORL
 314  Grayson Allen             =  -2.45      353  |   -1.72  312 |   -0.74  237 |  -12.74  301 |  CHA
 315  Lauri Markkanen           =  -2.48      247  |   -1.37  294 |   -1.10  272 |  -18.29  322 |  UTA
 316  Kasparas Jakučionis       =  -2.55      316  |   -1.60  304 |   -0.96  258 |  -15.62  317 |  MIL
 317  Mikel Brown Jr.           =  -2.59      304  |   -2.11  324 |   -0.48  210 |  -15.85  319 |  BKN
 318  Jamal Cain                =  -2.62      228  |   -1.94  318 |   -0.69  230 |  -16.11  320 |  ORL
 319  Jalen Green               =  -2.73      474  |   -0.74  243 |   -1.99  314 |  -11.10  286 |  PHX
 320  Jeremiah Fears            =  -2.82      585  |   -0.62  232 |   -2.20  317 |   -9.60  271 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 25
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Leonard Miller            =  -2.87      168  |   -1.66  309 |   -1.21  282 |  -23.69  326 |  CHI
 322  Saddiq Bey                =  -2.97      582  |   -0.18  181 |   -2.80  323 |  -11.12  288 |  NOP
 323  Luke Kornet               =  -3.14      289  |   -0.70  238 |   -2.43  321 |   -8.55  260 |  SAS
 324  Tyus Jones                =  -3.18      169  |   -2.11  323 |   -1.07  270 |  -26.25  327 |  DEN
 325  Nique Clifford            =  -3.25      194  |   -2.05  321 |   -1.20  281 |  -20.41  325 |  OKC
 326  Yaxel Lendeborg           =  -3.53      570  |   -0.30  194 |   -3.23  326 |   -8.91  263 |  GSW
 327  Darius Garland            =  -3.97      559  |   -0.62  231 |   -3.35  327 |  -14.75  315 |  LAC
```
