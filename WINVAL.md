# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-11-28. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 November 28 Saturday, 285 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 127+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.8 points
per 48 minutes; pace = 98.0 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.47      585  |   +2.33   12 |   +4.14    1 |  +24.38    1 |  SAS
   2  De'Aaron Fox              =  +5.51      494  |   +2.04   21 |   +3.48    4 |  +23.95    2 |  SAS
   3  Alex Caruso               =  +4.72      281  |   +1.32   51 |   +3.41    5 |  +19.54    4 |  OKC
   4  Landry Shamet             =  +4.28      526  |   +1.47   43 |   +2.81   10 |  +14.68   11 |  NYK
   5  Neemias Queta             =  +3.96      430  |   +1.07   68 |   +2.89    9 |  +19.45    5 |  BOS
   6  Stephen Curry             =  +3.50      265  |   +0.12  149 |   +3.39    6 |  +12.68   23 |  GSW
   7  Jaden McDaniels           =  +3.49      678  |   +1.49   41 |   +2.00   18 |  +13.09   20 |  MIN
   8  Dylan Harper              =  +3.49      499  |   +1.82   29 |   +1.68   21 |  +18.19    6 |  SAS
   9  Jabari Smith Jr.          =  +3.42      652  |   +2.28   14 |   +1.13   44 |  +13.15   19 |  HOU
  10  Sam Hauser                =  +3.35      405  |   +2.12   16 |   +1.23   38 |  +18.04    7 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Luka Dončić               =  +3.31      617  |   +2.78    2 |   +0.53   95 |  +12.50   27 |  LAL
  12  Zach Edey                 =  +3.28      317  |   -0.74  245 |   +4.02    2 |  +16.78    9 |  MEM
  13  Cam Spencer               =  +3.27      463  |   +1.89   27 |   +1.38   33 |  +14.18   12 |  MEM
  14  Paul Reed                 =  +3.24      465  |   +1.42   45 |   +1.83   19 |  +13.29   17 |  DET
  15  Cooper Flagg              =  +3.23      608  |   +1.14   62 |   +2.08   15 |   +7.40   69 |  DAL
  16  Donovan Clingan           =  +3.17      498  |   +1.60   35 |   +1.57   23 |  +11.61   32 |  POR
  17  Austin Reaves             =  +3.02      459  |   +2.48    9 |   +0.54   92 |  +12.97   21 |  LAL
  18  Ajay Mitchell             =  +2.84      512  |   +1.42   44 |   +1.42   29 |   +7.34   71 |  OKC
  19  Walker Kessler            =  +2.84      564  |   +2.31   13 |   +0.52   96 |  +11.87   31 |  LAL
  20  Derrick White             =  +2.83      541  |   +1.49   40 |   +1.34   34 |  +13.49   14 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Kevin Durant              =  +2.82      662  |   +2.36   11 |   +0.46  102 |  +11.97   29 |  HOU
  22  Karl-Anthony Towns        =  +2.81      587  |   +1.61   34 |   +1.20   39 |  +10.22   39 |  NYK
  23  Paul George               =  +2.74      484  |   +1.92   25 |   +0.82   76 |  +15.01   10 |  BOS
  24  Dyson Daniels             =  +2.71      575  |   -0.40  207 |   +3.12    7 |   +7.42   68 |  ATL
  25  Jrue Holiday              =  +2.69      527  |   +2.57    5 |   +0.12  144 |   +9.40   51 |  POR
  26  Daniss Jenkins            =  +2.67      550  |   +0.47  106 |   +2.19   14 |   +9.25   52 |  DET
  27  Damian Lillard            =  +2.65      540  |   +1.25   55 |   +1.40   30 |   +9.76   44 |  POR
  28  Fred VanVleet             =  +2.63      509  |   +2.08   17 |   +0.55   91 |  +13.40   15 |  HOU
  29  Jamal Murray              =  +2.60      626  |   +2.07   18 |   +0.53   93 |   +8.51   61 |  DEN
  30  Daniel Gafford            =  +2.55      426  |   +2.48    8 |   +0.07  154 |   +8.99   54 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Goga Bitadze              =  +2.46      230  |   +1.60   36 |   +0.86   72 |  +12.54   26 |  ORL
  32  Ayo Dosunmu               =  +2.43      642  |   -0.47  215 |   +2.90    8 |  +11.19   35 |  MIN
  33  Kyrie Irving              =  +2.36      464  |   +1.99   22 |   +0.37  113 |   +7.30   72 |  DAL
  34  Cameron Johnson           =  +2.27      410  |   +2.55    6 |   -0.28  191 |   +9.46   49 |  DEN
  35  Alperen Sengun            =  +2.22      589  |   +2.15   15 |   +0.06  157 |  +11.57   33 |  HOU
  36  Allen Graves              =  +2.19      320  |   +1.49   39 |   +0.70   81 |   +9.95   41 |  TOR
  37  Christian Braun           =  +2.17      569  |   +1.33   50 |   +0.84   74 |   +8.51   62 |  DEN
  38  LaMelo Ball               =  +2.12      542  |   -0.16  185 |   +2.29   12 |  +12.61   25 |  MIN
  39  Luke Kennard              =  +2.09      286  |   +2.62    4 |   -0.53  215 |   +9.62   46 |  PHX
  40  Ausar Thompson            =  +2.04      496  |   +0.73   87 |   +1.31   35 |   +8.39   63 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Ryan Dunn                 =  +2.00      275  |   +0.95   73 |   +1.05   52 |   +9.52   47 |  PHX
  42  Deni Avdija               =  +2.00      562  |   +2.06   20 |   -0.05  172 |   +9.13   53 |  POR
  43  Jonathan Kuminga          =  +1.99      595  |   +0.74   86 |   +1.25   36 |  +11.24   34 |  MIN
  44  Cedric Coward             =  +1.97      545  |   +2.49    7 |   -0.52  213 |  +10.29   38 |  MEM
  45  Joel Embiid               =  +1.88      476  |   +0.34  121 |   +1.55   25 |   +7.16   74 |  PHI
  46  Collin Gillespie          =  +1.85      449  |   +0.68   93 |   +1.18   40 |   +5.79   86 |  PHX
  47  Anthony Edwards           =  +1.83      135  |   +0.70   88 |   +1.13   45 |  +21.13    3 |  MIN
  48  Joan Beringer             =  +1.77      335  |   +1.94   24 |   -0.17  182 |  +10.64   37 |  MIN
  49  Jayson Tatum              =  +1.74      590  |   +0.07  153 |   +1.67   22 |   +9.89   42 |  BOS
  50  Jordan Goodwin            =  +1.74      288  |   +1.75   31 |   -0.02  167 |   +8.87   55 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Patrick Williams          =  +1.70      245  |   +0.46  111 |   +1.24   37 |   +6.86   77 |  CHI
  52  Marcus Smart              =  +1.68      296  |   +0.24  137 |   +1.44   28 |  +13.19   18 |  HOU
  53  Alijah Martin             =  +1.68      203  |   +0.28  129 |   +1.40   31 |   +9.73   45 |  TOR
  54  Giannis Antetokounmpo     =  +1.66      551  |   +1.54   38 |   +0.12  143 |   +3.91  109 |  MIA
  55  Corey Kispert             =  +1.65      138  |   +0.69   89 |   +0.96   57 |  +17.03    8 |  ATL
  56  Jaylen Wells              =  +1.49      526  |   -0.56  226 |   +2.05   17 |   +8.86   56 |  MEM
  57  Sam Merrill               =  +1.39      305  |   +0.81   84 |   +0.59   87 |   +4.92   94 |  CLE
  58  Trey Lyles                =  +1.37      385  |   +1.27   54 |   +0.11  147 |   +9.84   43 |  MIN
  59  Taylor Hendricks          =  +1.37      249  |   +1.96   23 |   -0.59  224 |  +11.95   30 |  MEM
  60  Devin Vassell             =  +1.37      558  |   -0.08  173 |   +1.45   27 |  +12.64   24 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  VJ Edgecombe              =  +1.35      682  |   +0.99   70 |   +0.36  115 |   +4.17  106 |  PHI
  62  Georges Niang             =  +1.35      343  |   -0.04  167 |   +1.38   32 |   +3.97  108 |  GSW
  63  Klay Thompson             =  +1.33      412  |   +1.91   26 |   -0.58  222 |   +4.69   97 |  MIA
  64  Josh Green                =  +1.28      365  |   +0.58   99 |   +0.70   82 |   -2.18  183 |  UTA
  65  Olivier-Maxence Prosper   =  +1.26      183  |   +0.93   75 |   +0.33  121 |  +13.37   16 |  MEM
  66  Jerami Grant              =  +1.24      332  |   +1.48   42 |   -0.23  188 |   +9.95   40 |  MEM
  67  Isaiah Joe                =  +1.22      158  |   +0.47  109 |   +0.75   79 |  +12.87   22 |  DET
  68  Stephon Castle            =  +1.22      608  |   +0.84   79 |   +0.37  112 |  +12.21   28 |  SAS
  69  Toumani Camara            =  +1.20      570  |   +0.82   81 |   +0.38  109 |   +7.34   70 |  POR
  70  Zion Williamson           =  +1.19      590  |   +2.06   19 |   -0.87  249 |   -1.74  178 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Jaylen Clark              =  +1.18      163  |   +0.30  126 |   +0.88   69 |  +13.94   13 |  MIN
  72  Gui Santos                =  +1.18      301  |   +2.78    3 |   -1.60  304 |   +2.44  122 |  GSW
  73  Duncan Robinson           =  +1.18      367  |   +1.22   56 |   -0.05  170 |   +7.97   65 |  DET
  74  Herbert Jones             =  +1.17      503  |   -1.60  306 |   +2.77   11 |   -0.95  165 |  NOP
  75  Andrew Nembhard           =  +1.16      527  |   +1.31   52 |   -0.15  179 |   -0.06  154 |  IND
  76  Jaylon Tyson              =  +1.15      232  |   +1.17   61 |   -0.02  166 |   +4.37  103 |  CLE
  77  Onyeka Okongwu            =  +1.12      558  |   +0.54  104 |   +0.59   86 |   +4.19  105 |  ATL
  78  Matisse Thybulle          =  +1.10      469  |   +0.43  115 |   +0.67   83 |   +9.44   50 |  LAL
  79  Javonte Green             =  +1.10      356  |   +0.16  143 |   +0.94   59 |   +8.12   64 |  DET
  80  Keldon Johnson            =  +1.02      485  |   +0.11  150 |   +0.91   66 |   +8.63   60 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Thomas Bryant             =  +1.02      188  |   +1.09   65 |   -0.07  173 |   +6.07   83 |  CLE
  82  Gary Payton II            =  +0.99      242  |   -0.01  163 |   +1.01   55 |   +4.50  101 |  GSW
  83  Brook Lopez               =  +0.99      436  |   -0.57  227 |   +1.55   24 |   -2.11  182 |  LAC
  84  Gradey Dick               =  +0.96      244  |   +0.13  146 |   +0.83   75 |   +3.03  116 |  LAC
  85  Noa Essengue              =  +0.92      221  |   +0.82   82 |   +0.11  149 |   +2.41  124 |  CHI
  86  Ryan Conwell              =  +0.92      299  |   +0.47  107 |   +0.44  103 |   +4.59   98 |  MIA
  87  Aaron Gordon              =  +0.91      494  |   +0.56  102 |   +0.34  119 |   +6.60   79 |  DEN
  88  Emanuel Sharp             =  +0.88      305  |   +0.07  152 |   +0.80   77 |   -3.63  201 |  SAC
  89  Nic Claxton               =  +0.87      194  |   +0.00  162 |   +0.86   71 |   +6.13   82 |  CHI
  90  Mo Bamba                  =  +0.85      323  |   +0.28  128 |   +0.57   90 |   -1.68  176 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Sandro Mamukelashvili     =  +0.85      419  |   +1.28   53 |   -0.43  207 |   +6.99   75 |  LAL
  92  Reed Sheppard             =  +0.84      335  |   +1.09   66 |   -0.25  189 |   +9.47   48 |  HOU
  93  Brandin Podziemski        =  +0.80      553  |   +0.18  141 |   +0.62   84 |   -1.00  167 |  GSW
  94  Nikola Jokić              =  +0.80      626  |   +0.58  100 |   +0.21  131 |   +4.93   93 |  DEN
  95  Jalen Slawson             =  +0.79      264  |   +0.26  134 |   +0.52   97 |   +2.06  130 |  IND
  96  Franz Wagner              =  +0.77      651  |   +1.07   67 |   -0.30  193 |   +0.16  151 |  ORL
  97  Aaron Wiggins             =  +0.75      462  |   -0.14  179 |   +0.88   67 |   +3.49  113 |  ATL
  98  Kobe Sanders              =  +0.75      349  |   +0.63   96 |   +0.11  145 |   -0.80  163 |  LAC
  99  Quentin Grimes            =  +0.71      492  |   -0.35  200 |   +1.07   50 |   +7.57   66 |  LAL
 100  Ty Jerome                 =  +0.69      445  |   +0.94   74 |   -0.25  190 |   +6.78   78 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Jordan Hawkins            =  +0.69      136  |   +0.27  132 |   +0.42  104 |   +4.95   92 |  CHI
 102  Kris Murray               =  +0.68      226  |   -1.38  295 |   +2.06   16 |  +10.73   36 |  MEM
 103  Nikola Jović              =  +0.66      129  |   +0.26  136 |   +0.40  108 |   +6.21   81 |  MIA
 104  LeBron James              =  +0.66      516  |   +0.47  108 |   +0.19  134 |   +3.10  115 |  PHI
 105  Isaiah Hartenstein        =  +0.65      519  |   +1.21   57 |   -0.56  219 |   +2.04  131 |  OKC
 106  Robert Williams III       =  +0.61      265  |   +1.56   37 |   -0.95  255 |   +5.20   90 |  POR
 107  Josh Dix                  =  +0.60      173  |   +0.27  131 |   +0.33  122 |   +3.74  110 |  OKC
 108  Davion Mitchell           =  +0.60      643  |   +1.19   58 |   -0.60  225 |   +1.67  136 |  MIA
 109  Charles Bassey            =  +0.59      279  |   -0.56  225 |   +1.14   42 |   -0.32  158 |  GSW
 110  Zuby Ejiofor              =  +0.58      150  |   -0.27  195 |   +0.85   73 |   +8.83   59 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Tyler Kolek               =  +0.57      214  |   +0.34  122 |   +0.24  128 |   +8.83   58 |  NYK
 112  Tyrese Haliburton         =  +0.57      132  |   +0.22  138 |   +0.35  118 |   +5.58   87 |  IND
 113  Jalen Brunson             =  +0.56      657  |   +0.34  120 |   +0.22  129 |   +4.74   96 |  NYK
 114  Brandon Williams          =  +0.54      188  |   +2.99    1 |   -2.45  321 |   +2.00  133 |  GSW
 115  Bobby Portis Jr.          =  +0.54      348  |   +0.13  147 |   +0.41  106 |   +2.04  132 |  MIA
 116  Shai Gilgeous-Alexander   =  +0.53      646  |   +1.65   33 |   -1.12  274 |   +2.13  129 |  OKC
 117  Tyrese Proctor            =  +0.51      366  |   +1.88   28 |   -1.37  287 |   +1.02  141 |  CLE
 118  Jakob Poeltl              =  +0.49      398  |   +0.58  101 |   -0.09  177 |   +2.28  126 |  TOR
 119  Desmond Bane              =  +0.48      585  |   +1.03   69 |   -0.55  218 |   +0.09  153 |  ORL
 120  Rudy Gobert               =  +0.44      565  |   -1.83  316 |   +2.27   13 |   +8.84   57 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Bam Adebayo               =  +0.40      594  |   +1.18   59 |   -0.78  239 |   +1.44  138 |  MIA
 122  Braden Smith              =  +0.39      198  |   -0.54  222 |   +0.93   61 |   -1.84  180 |  IND
 123  Kenrich Williams          =  +0.38      432  |   -0.73  243 |   +1.11   46 |   +2.18  128 |  OKC
 124  Aday Mara                 =  +0.37      359  |   +0.20  140 |   +0.17  136 |   +2.57  120 |  OKC
 125  Nickeil Alexander-Walker  =  +0.37      569  |   -0.40  205 |   +0.76   78 |   +2.32  125 |  ATL
 126  Bennett Stirtz            =  +0.36      386  |   -0.02  165 |   +0.38  110 |   +1.77  135 |  OKC
 127  OG Anunoby                =  +0.33      510  |   +0.05  157 |   +0.28  125 |   +5.15   91 |  NYK
 128  Jose Alvarado             =  +0.31      144  |   -0.22  188 |   +0.53   94 |   +4.58   99 |  NYK
 129  Tari Eason                =  +0.31      483  |   -0.59  232 |   +0.91   65 |   +7.19   73 |  HOU
 130  Anthony Davis             =  +0.28      581  |   +0.85   78 |   -0.57  220 |   -2.99  196 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Jaylen Brown              =  +0.27      532  |   -0.62  234 |   +0.88   68 |   +2.68  119 |  PHI
 132  Donovan Mitchell          =  +0.26      598  |   +1.70   32 |   -1.44  294 |   -0.20  156 |  CLE
 133  Ryan Rollins              =  +0.26      468  |   -0.61  233 |   +0.87   70 |   -5.72  232 |  MIL
 134  Peyton Watson             =  +0.26      415  |   -0.83  254 |   +1.09   47 |   +0.15  152 |  CLE
 135  Al Horford                =  +0.24      271  |   -3.38  328 |   +3.62    3 |   -1.63  174 |  GSW
 136  Ronald Holland II         =  +0.24      238  |   -0.71  239 |   +0.95   58 |   +6.22   80 |  DET
 137  Egor Dëmin                =  +0.23      304  |   +1.39   46 |   -1.16  278 |   -2.34  185 |  BKN
 138  Zaccharie Risacher        =  +0.19      460  |   -1.28  288 |   +1.47   26 |   +0.43  149 |  DAL
 139  Luka Garza                =  +0.18      254  |   +0.15  144 |   +0.02  163 |   +5.91   85 |  BOS
 140  Craig Porter Jr.          =  +0.15      153  |   -0.36  201 |   +0.51   99 |   +0.64  147 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Terrence Shannon Jr       =  +0.06      395  |   +0.68   92 |   -0.62  228 |   +5.30   89 |  MIN
 142  GG Jackson                =  +0.04      180  |   +2.41   10 |   -2.37  319 |   +6.90   76 |  MEM
 143  James Harden              =  +0.01      609  |   +0.09  151 |   -0.07  174 |   -0.95  166 |  CLE
 144  Scottie Barnes            =  +0.01      448  |   -0.15  182 |   +0.15  137 |   -0.43  159 |  TOR
 145  Tristan da Silva          =  -0.01      474  |   +0.29  127 |   -0.30  195 |   -1.78  179 |  ORL
 146  Larry Nance Jr.           =  -0.03      234  |   -0.94  265 |   +0.92   63 |   -1.59  172 |  IND
 147  Anfernee Simons           =  -0.04      463  |   -0.05  172 |   +0.02  164 |   +0.91  143 |  PHI
 148  Kyle Filipowski           =  -0.06      132  |   -0.17  186 |   +0.11  146 |   -3.83  205 |  UTA
 149  Christian Anderson        =  -0.06      265  |   -0.16  183 |   +0.10  152 |   -4.90  215 |  CHA
 150  Josh Okogie               =  -0.09      341  |   -1.17  282 |   +1.09   49 |   -5.96  236 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Immanuel Quickley         =  -0.09      519  |   -0.23  189 |   +0.14  140 |   -0.67  162 |  TOR
 152  Ryan Kalkbrenner          =  -0.10      307  |   +1.35   48 |   -1.45  296 |   -4.78  214 |  CHA
 153  Tre Jones                 =  -0.11      385  |   -1.25  286 |   +1.14   43 |   -3.02  197 |  CHI
 154  Caleb Martin              =  -0.11      330  |   +0.82   83 |   -0.92  252 |   +2.18  127 |  DAL
 155  Payton Pritchard          =  -0.11      533  |   -0.68  238 |   +0.57   89 |   +6.00   84 |  BOS
 156  Obi Toppin                =  -0.13      347  |   +0.37  117 |   -0.50  209 |   -2.40  187 |  IND
 157  Scoot Henderson           =  -0.14      449  |   -1.30  289 |   +1.16   41 |   +3.47  114 |  POR
 158  Cade Cunningham           =  -0.15      524  |   +0.61   98 |   -0.76  238 |   +2.43  123 |  DET
 159  Will Richard              =  -0.15      353  |   +0.06  155 |   -0.21  185 |   -2.93  193 |  GSW
 160  Kentavious Caldwell-Pope  =  -0.15      496  |   +1.34   49 |   -1.49  298 |   +0.72  146 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  AJ Dybantsa               =  -0.17      551  |   +0.05  156 |   -0.22  186 |   -5.63  229 |  WAS
 162  Evan Mobley               =  -0.17      385  |   -0.24  191 |   +0.07  155 |   -1.61  173 |  CLE
 163  Julian Champagnie         =  -0.17      546  |   +0.90   76 |   -1.08  269 |   +7.54   67 |  SAS
 164  Anthony Black             =  -0.20      460  |   -0.05  170 |   -0.15  181 |   -1.54  171 |  ORL
 165  Kel'el Ware               =  -0.21      416  |   +0.31  125 |   -0.51  212 |   -7.16  247 |  MIL
 166  Pascal Siakam             =  -0.21      606  |   -0.62  235 |   +0.41  107 |   -3.20  198 |  IND
 167  Yves Missi                =  -0.25      212  |   -0.58  230 |   +0.33  120 |   -5.44  224 |  NOP
 168  Jamison Battle            =  -0.26      336  |   +0.26  135 |   -0.51  211 |   -0.53  161 |  TOR
 169  Isaiah Collier            =  -0.26      249  |   -1.27  287 |   +1.01   54 |   -5.64  230 |  UTA
 170  Ousmane Dieng             =  -0.27      151  |   +0.02  158 |   -0.29  192 |   -7.11  246 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Keyonte George            =  -0.29      633  |   -0.51  220 |   +0.22  130 |   -7.55  251 |  UTA
 172  Miles McBride             =  -0.29      275  |   +0.02  159 |   -0.31  196 |   +2.95  118 |  NYK
 173  Baylor Scheierman         =  -0.30      354  |   -1.39  297 |   +1.09   48 |   +4.58  100 |  BOS
 174  Day'Ron Sharpe            =  -0.32      463  |   +1.11   64 |   -1.42  292 |   -5.79  233 |  BKN
 175  Josh Hart                 =  -0.32      498  |   -1.38  296 |   +1.06   51 |   +2.45  121 |  NYK
 176  Micah Peavy               =  -0.32      260  |   -0.43  209 |   +0.11  148 |   -0.90  164 |  OKC
 177  Norman Powell             =  -0.33      384  |   -0.37  202 |   +0.04  160 |   -7.37  249 |  CHI
 178  Pelle Larsson             =  -0.39      428  |   -1.30  290 |   +0.91   64 |   -0.21  157 |  MIA
 179  Svi Mykhailiuk            =  -0.40      400  |   -0.55  223 |   +0.15  138 |   -5.17  218 |  UTA
 180  Keon Ellis                =  -0.40      349  |   -0.50  217 |   +0.10  151 |   -5.54  225 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Buddy Hield               =  -0.41      336  |   +0.21  139 |   -0.62  227 |   -4.63  213 |  CHI
 182  Jarred Vanderbilt         =  -0.42      161  |   -0.77  248 |   +0.36  116 |   +0.20  150 |  LAL
 183  Jalen Smith               =  -0.42      409  |   +0.86   77 |   -1.28  283 |   -7.67  253 |  CHI
 184  Jevon Carter              =  -0.42      217  |   -0.78  249 |   +0.35  117 |   -1.98  181 |  ORL
 185  Derrick Jones Jr.         =  -0.43      474  |   -1.15  280 |   +0.72   80 |   -8.47  266 |  LAC
 186  Karlo Matković            =  -0.45      306  |   -0.65  237 |   +0.20  133 |   -5.63  228 |  NOP
 187  Kyle Kuzma                =  -0.46      533  |   -0.59  231 |   +0.13  142 |   -8.41  264 |  MIL
 188  Meleek Thomas             =  -0.47      367  |   +1.18   60 |   -1.64  307 |   -1.70  177 |  CLE
 189  Andre Drummond            =  -0.47      246  |   -0.50  216 |   +0.03  161 |   +0.99  142 |  NYK
 190  CJ McCollum               =  -0.48      369  |   -0.14  180 |   -0.34  199 |   +1.40  140 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Tidjane Salaün            =  -0.48      216  |   -0.11  178 |   -0.37  202 |   -7.57  252 |  CHA
 192  Collin Murray-Boyles      =  -0.48      379  |   +0.32  124 |   -0.80  241 |   -2.67  191 |  TOR
 193  Jake LaRavia              =  -0.49      474  |   -1.07  278 |   +0.58   88 |   +4.05  107 |  LAL
 194  Zach Collins              =  -0.50      145  |   -0.57  228 |   +0.08  153 |   -8.98  271 |  CHI
 195  Jabari Walker             =  -0.50      264  |   -0.47  214 |   -0.03  169 |   -1.24  170 |  PHI
 196  Marcus Sasser             =  -0.50      179  |   -0.02  164 |   -0.49  208 |   -4.97  216 |  DAL
 197  RJ Barrett                =  -0.51      477  |   -0.28  196 |   -0.23  187 |   -3.45  200 |  TOR
 198  Hugo González             =  -0.51      257  |   -1.56  302 |   +1.05   53 |   +4.25  104 |  BOS
 199  Miles Bridges             =  -0.51      525  |   -0.46  213 |   -0.05  171 |   -5.19  220 |  PHX
 200  Draymond Green            =  -0.53      413  |   -2.29  325 |   +1.76   20 |   -4.28  207 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Wendell Carter Jr.        =  -0.54      578  |   -0.79  250 |   +0.26  126 |   -2.64  190 |  ORL
 202  Javon Small               =  -0.54      253  |   +1.75   30 |   -2.29  317 |   +3.49  112 |  MEM
 203  Jay Huff                  =  -0.54      241  |   -0.85  257 |   +0.31  123 |   -3.75  204 |  IND
 204  Khaman Maluach            =  -0.56      334  |   +0.83   80 |   -1.39  291 |   -3.74  203 |  PHX
 205  Tyrese Maxey              =  -0.58      705  |   +0.01  161 |   -0.59  223 |   +0.79  145 |  PHI
 206  Alex Sarr                 =  -0.58      507  |   -0.50  219 |   -0.08  175 |   -5.33  222 |  WAS
 207  Max Christie              =  -0.59      277  |   -0.29  197 |   -0.30  194 |   -2.37  186 |  DAL
 208  Ace Bailey                =  -0.60      601  |   -0.74  244 |   +0.14  141 |   -8.43  265 |  UTA
 209  Ziaire Williams           =  -0.61      365  |   +1.36   47 |   -1.97  313 |   +4.42  102 |  LAL
 210  Dillon Brooks             =  -0.62      526  |   -0.09  174 |   -0.53  217 |   -6.06  237 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Max Strus                 =  -0.62      287  |   -0.04  169 |   -0.58  221 |   -7.67  254 |  LAC
 212  Jarace Walker             =  -0.64      335  |   -1.06  277 |   +0.42  105 |   -3.29  199 |  IND
 213  Isaiah Stewart            =  -0.64      255  |   -0.46  211 |   -0.18  184 |   +3.56  111 |  MEM
 214  Harrison Barnes           =  -0.65      264  |   -0.87  258 |   +0.21  132 |   +3.00  117 |  SAS
 215  Dylan Cardwell            =  -0.65      155  |   -1.02  273 |   +0.36  114 |   -9.80  279 |  SAC
 216  Kyshawn George            =  -0.67      678  |   +0.46  113 |   -1.13  275 |   -5.19  219 |  WAS
 217  Bogdan Bogdanović         =  -0.67      242  |   +0.96   72 |   -1.64  306 |   +1.85  134 |  HOU
 218  Amen Thompson             =  -0.69      613  |   +0.67   94 |   -1.36  286 |   +5.57   88 |  HOU
 219  Coby White                =  -0.69      246  |   +0.33  123 |   -1.02  263 |   -8.57  267 |  CHA
 220  Jordan McLaughlin         =  -0.70      142  |   -0.72  242 |   +0.02  162 |   -4.14  206 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jalen Johnson             =  -0.72      514  |   -1.21  283 |   +0.49  101 |   -0.07  155 |  ATL
 222  Brandon Miller            =  -0.72      501  |   -0.10  176 |   -0.62  229 |   -6.90  245 |  CHA
 223  Cameron Boozer            =  -0.73      492  |   +0.98   71 |   -1.71  309 |   +4.84   95 |  MEM
 224  Bub Carrington            =  -0.75      293  |   +0.26  133 |   -1.01  262 |   -6.53  241 |  WAS
 225  Adem Bona                 =  -0.76      187  |   -0.90  261 |   +0.14  139 |   -6.38  239 |  PHI
 226  Jamal Shead               =  -0.76      415  |   -0.37  203 |   -0.40  206 |   -2.51  189 |  TOR
 227  Keaton Wagler             =  -0.77      384  |   -0.76  247 |   -0.01  165 |   -5.04  217 |  LAC
 228  Jarrett Allen             =  -0.79      436  |   +0.15  145 |   -0.94  253 |   -2.45  188 |  CLE
 229  Danny Wolf                =  -0.80      320  |   +0.35  118 |   -1.16  276 |   -8.01  257 |  BKN
 230  Michael Porter Jr.        =  -0.82      592  |   +0.38  116 |   -1.20  280 |   -6.63  242 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Kevin Huerter             =  -0.84      487  |   -1.78  314 |   +0.94   60 |   +1.57  137 |  DET
 232  P.J. Washington           =  -0.85      513  |   -0.24  190 |   -0.61  226 |   -1.66  175 |  DAL
 233  Trey Murphy III           =  -0.85      393  |   +0.63   97 |   -1.48  297 |   -6.88  244 |  NOP
 234  Oso Ighodaro              =  -0.86      381  |   -0.92  263 |   +0.06  159 |   -5.64  231 |  PHX
 235  Quenton Jackson           =  -0.87      410  |   -1.24  285 |   +0.37  111 |   -4.31  208 |  IND
 236  Ja'Kobe Walter            =  -0.87      563  |   +0.65   95 |   -1.52  300 |   -2.88  192 |  TOR
 237  Jalen Suggs               =  -0.88      290  |   -0.94  264 |   +0.06  158 |   -4.42  209 |  ORL
 238  Jordan Poole              =  -0.90      319  |   -0.03  166 |   -0.86  247 |   -7.92  256 |  NOP
 239  Trevon Brazile            =  -0.91      288  |   -1.09  279 |   +0.18  135 |   -4.51  210 |  DEN
 240  Dean Wade                 =  -0.91      401  |   +0.69   90 |   -1.60  303 |   -1.17  168 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Noah Clowney              =  -0.94      415  |   +0.35  119 |   -1.29  284 |   -8.22  260 |  BKN
 242  Sion James                =  -1.01      488  |   -1.60  307 |   +0.60   85 |   -7.44  250 |  CHA
 243  Tim Hardaway Jr.          =  -1.03      176  |   -0.04  168 |   -0.99  258 |   -5.90  235 |  MIA
 244  Bones Hyland              =  -1.05      301  |   +0.46  110 |   -1.51  299 |   +0.81  144 |  MIN
 245  Mikal Bridges             =  -1.07      520  |   -1.59  305 |   +0.52   98 |   +1.44  139 |  NYK
 246  Jaylin Williams           =  -1.08      154  |   -0.25  193 |   -0.83  244 |   -8.13  259 |  OKC
 247  De'Anthony Melton         =  -1.08      433  |   +0.02  160 |   -1.10  273 |   -5.38  223 |  GSW
 248  Dennis Schröder           =  -1.10      270  |   -1.02  274 |   -0.08  176 |   -9.51  275 |  CHA
 249  Rui Hachimura             =  -1.13      482  |   -0.05  171 |   -1.08  271 |  -10.13  282 |  LAC
 250  Jaime Jaquez Jr.          =  -1.21      555  |   -0.55  224 |   -0.67  232 |   -9.71  278 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Kelly Oubre Jr.           =  -1.25      450  |   -0.10  175 |   -1.16  277 |   -5.58  227 |  IND
 252  De'Andre Hunter           =  -1.26      547  |   -0.17  187 |   -1.08  272 |  -11.49  291 |  SAC
 253  Luguentz Dort             =  -1.26      450  |   -0.26  194 |   -1.00  260 |   -2.26  184 |  ATL
 254  Will Riley                =  -1.27      129  |   -0.40  206 |   -0.87  248 |  -16.43  323 |  WAS
 255  Devin Booker              =  -1.30      625  |   -0.11  177 |   -1.19  279 |   -6.27  238 |  PHX
 256  LJ Cryer                  =  -1.30      160  |   +0.07  154 |   -1.37  288 |  -11.58  292 |  GSW
 257  Trae Young                =  -1.30      688  |   -0.91  262 |   -0.39  204 |   -6.65  243 |  WAS
 258  Kingston Flemings         =  -1.31      310  |   -0.96  268 |   -0.35  200 |   -3.68  202 |  ATL
 259  Leaky Black               =  -1.31      247  |   -1.00  271 |   -0.32  198 |  -13.03  305 |  SAC
 260  Kris Dunn                 =  -1.32      456  |   -1.17  281 |   -0.15  180 |   -8.85  269 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Jordan Walsh              =  -1.34      257  |   -1.62  309 |   +0.29  124 |   +0.63  148 |  BOS
 262  Ivica Zubac               =  -1.34      376  |   -0.53  221 |   -0.80  240 |   -7.87  255 |  IND
 263  Tyler Herro               =  -1.34      600  |   +0.54  103 |   -1.88  312 |   -9.95  281 |  MIL
 264  Morez Johnson Jr.         =  -1.35      322  |   -1.85  318 |   +0.50  100 |   -5.81  234 |  DAL
 265  AJ Green                  =  -1.37      291  |   -0.84  256 |   -0.53  214 |  -11.99  296 |  MIL
 266  Isaiah Jackson            =  -1.37      284  |   +0.44  114 |   -1.81  310 |  -13.12  307 |  LAC
 267  Deandre Ayton             =  -1.38      251  |   -0.50  218 |   -0.87  250 |  -11.13  289 |  WAS
 268  Jock Landale              =  -1.39      139  |   -0.75  246 |   -0.64  231 |  -12.08  298 |  ATL
 269  Chaney Johnson            =  -1.40      238  |   -2.32  326 |   +0.92   62 |  -13.37  310 |  BKN
 270  Zach LaVine               =  -1.41      527  |   -0.71  241 |   -0.69  235 |  -12.86  304 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Marvin Bagley III         =  -1.43      200  |   -0.44  210 |   -0.99  259 |  -12.14  300 |  DEN
 272  Malik Monk                =  -1.49      273  |   -0.95  266 |   -0.53  216 |  -13.86  313 |  SAC
 273  Naji Marshall             =  -1.51      393  |   -1.62  308 |   +0.10  150 |   -5.31  221 |  DAL
 274  Julius Randle             =  -1.56      634  |   +0.47  105 |   -2.03  314 |   -8.30  262 |  BKN
 275  Jase Richardson           =  -1.58      249  |   -1.40  298 |   -0.18  183 |   -8.96  270 |  ORL
 276  Naz Reid                  =  -1.59      578  |   -1.57  304 |   -0.03  168 |   -8.68  268 |  CHA
 277  Domantas Sabonis          =  -1.62      569  |   -0.24  192 |   -1.38  289 |  -12.84  303 |  SAC
 278  Bilal Coulibaly           =  -1.63      473  |   -1.69  312 |   +0.06  156 |   -8.03  258 |  WAS
 279  John Collins              =  -1.63      461  |   -1.00  272 |   -0.63  230 |   -1.22  169 |  DET
 280  Isaac Okoro               =  -1.64      473  |   -0.96  267 |   -0.68  234 |   -9.65  277 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Walter Clayton Jr.        =  -1.65      329  |   -0.58  229 |   -1.08  270 |   -4.58  212 |  DAL
 282  Brayden Burries           =  -1.66      502  |   -0.83  253 |   -0.82  242 |  -11.69  294 |  MIL
 283  Nolan Traore              =  -1.69      312  |   +0.18  142 |   -1.87  311 |  -11.29  290 |  BKN
 284  Sidy Cissoko              =  -1.73      476  |   -1.97  322 |   +0.24  127 |   -0.51  160 |  POR
 285  Precious Achiuwa          =  -1.73      347  |   -1.42  299 |   -0.31  197 |  -14.71  316 |  SAC
 286  Matas Buzelis             =  -1.73      542  |   +1.13   63 |   -2.86  326 |   -9.31  274 |  CHI
 287  Moussa Diabaté            =  -1.75      458  |   -2.75  327 |   +1.00   56 |  -10.18  283 |  CHA
 288  Brice Sensabaugh          =  -1.78      365  |   -0.71  240 |   -1.07  267 |  -10.80  286 |  UTA
 289  Darryn Peterson           =  -1.80      608  |   -0.97  269 |   -0.83  245 |  -10.93  287 |  UTA
 290  Dejounte Murray           =  -1.81      283  |   -0.14  181 |   -1.66  308 |  -11.07  288 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Jared McCain              =  -1.81      562  |   -0.99  270 |   -0.83  243 |   -2.94  194 |  OKC
 292  Caleb Wilson              =  -1.82      307  |   -0.39  204 |   -1.43  293 |  -13.50  311 |  CHI
 293  Darius Acuff Jr.          =  -1.86      659  |   -0.41  208 |   -1.44  295 |  -12.22  302 |  SAC
 294  Aaron Nesmith             =  -1.86      469  |   -1.76  313 |   -0.10  178 |   -8.33  263 |  IND
 295  Moritz Wagner             =  -1.87      290  |   -0.89  259 |   -0.98  256 |  -13.11  306 |  BKN
 296  Royce O'Neale             =  -1.91      350  |   -1.56  303 |   -0.35  201 |  -11.90  295 |  CHA
 297  Josh Giddey               =  -1.93      514  |   +0.80   85 |   -2.74  324 |  -10.54  285 |  CHI
 298  Derik Queen               =  -1.96      437  |   -1.04  276 |   -0.92  251 |   -9.82  280 |  NOP
 299  Quinten Post              =  -1.97      159  |   +0.12  148 |   -2.09  315 |   -8.99  272 |  MEM
 300  Nate Ament                =  -1.98      356  |   +0.46  112 |   -2.44  320 |  -13.87  314 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Mario Hezonja             =  -1.98      356  |   -0.35  199 |   -1.63  305 |   -6.46  240 |  CLE
 302  Collin Sexton             =  -1.99      338  |   -1.32  292 |   -0.67  233 |   -2.97  195 |  LAL
 303  Bennedict Mathurin        =  -2.03      183  |   -1.53  301 |   -0.50  210 |  -15.46  317 |  NOP
 304  Khris Middleton           =  -2.04      191  |   -0.46  212 |   -1.58  302 |  -16.36  322 |  WAS
 305  Keegan Murray             =  -2.07      354  |   -1.04  275 |   -1.03  264 |  -14.30  315 |  SAC
 306  Carter Bryant             =  -2.13      217  |   -0.81  252 |   -1.32  285 |   -7.17  248 |  SAS
 307  Spencer Jones             =  -2.14      184  |   -0.90  260 |   -1.25  282 |  -18.66  325 |  DEN
 308  Andrew Wiggins            =  -2.14      468  |   +0.68   91 |   -2.83  325 |   -4.53  211 |  MIA
 309  Saddiq Bey                =  -2.20      607  |   +0.28  130 |   -2.47  322 |   -8.99  273 |  NOP
 310  Nikola Vučević            =  -2.22      186  |   -1.21  284 |   -1.01  261 |  -13.62  312 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Jaxson Hayes              =  -2.28      375  |   -1.89  320 |   -0.39  203 |  -15.56  318 |  UTA
 312  Mitchell Robinson         =  -2.36      245  |   -1.50  300 |   -0.85  246 |   -5.57  226 |  BOS
 313  Myles Turner              =  -2.36      497  |   -1.97  321 |   -0.40  205 |  -13.13  308 |  MIL
 314  Lauri Markkanen           =  -2.38      247  |   -1.30  291 |   -1.07  268 |  -18.27  324 |  UTA
 315  Tre Johnson               =  -2.40      354  |   -1.33  293 |   -1.07  266 |  -12.11  299 |  WAS
 316  Grayson Allen             =  -2.56      379  |   -1.81  315 |   -0.75  236 |  -12.20  301 |  CHA
 317  Kasparas Jakučionis       =  -2.64      316  |   -1.66  311 |   -0.99  257 |  -15.60  319 |  MIL
 318  DeMar DeRozan             =  -2.73      354  |   -1.34  294 |   -1.39  290 |  -12.08  297 |  DEN
 319  Jalen Green               =  -2.77      493  |   -0.63  236 |   -2.14  316 |  -11.64  293 |  PHX
 320  Jamal Cain                =  -2.78      234  |   -2.02  323 |   -0.76  237 |  -15.95  321 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Mikel Brown Jr.           =  -2.79      355  |   -1.85  317 |   -0.94  254 |  -15.62  320 |  BKN
 322  Leonard Miller            =  -2.86      168  |   -1.62  310 |   -1.24  281 |  -23.66  327 |  CHI
 323  Tyus Jones                =  -3.10      169  |   -2.07  324 |   -1.03  265 |  -26.22  328 |  DEN
 324  Luke Kornet               =  -3.13      302  |   -0.80  251 |   -2.33  318 |   -8.25  261 |  SAS
 325  Nique Clifford            =  -3.38      210  |   -1.86  319 |   -1.53  301 |  -19.59  326 |  OKC
 326  Jeremiah Fears            =  -3.43      613  |   -0.83  255 |   -2.59  323 |  -10.38  284 |  NOP
 327  Yaxel Lendeborg           =  -3.61      600  |   -0.16  184 |   -3.44  328 |   -9.64  276 |  GSW
 328  Darius Garland            =  -3.64      591  |   -0.32  198 |   -3.31  327 |  -13.21  309 |  LAC
```
