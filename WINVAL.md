# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-12. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 12 Saturday, 362 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 159+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.5 points
per 48 minutes; pace = 97.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.18      722  |   +2.95    3 |   +4.24    1 |  +23.47    1 |  SAS
   2  De'Aaron Fox              =  +4.69      653  |   +2.32   15 |   +2.37   12 |  +19.32    2 |  SAS
   3  Alex Caruso               =  +4.45      391  |   +1.55   44 |   +2.91    8 |  +15.11    7 |  OKC
   4  Dylan Harper              =  +4.19      600  |   +2.26   18 |   +1.93   17 |  +18.73    3 |  SAS
   5  Stephen Curry             =  +4.14      353  |   +0.72  102 |   +3.42    5 |  +12.93   15 |  GSW
   6  Luka Dončić               =  +4.07      765  |   +2.85    5 |   +1.23   55 |  +11.61   23 |  LAL
   7  Zach Edey                 =  +3.97      403  |   +0.03  166 |   +3.94    2 |  +15.87    5 |  MEM
   8  Derrick White             =  +3.55      690  |   +2.24   19 |   +1.30   49 |  +13.02   14 |  BOS
   9  Cooper Flagg              =  +3.51      757  |   +1.40   54 |   +2.10   15 |   +6.08   74 |  DAL
  10  Karl-Anthony Towns        =  +3.36      754  |   +2.94    4 |   +0.43  111 |   +8.53   49 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Cam Spencer               =  +3.35      642  |   +2.01   26 |   +1.34   48 |  +11.16   27 |  MEM
  12  Landry Shamet             =  +3.34      705  |   +1.78   32 |   +1.56   30 |   +9.05   45 |  NYK
  13  Daniss Jenkins            =  +3.32      717  |   +1.53   45 |   +1.78   23 |   +9.33   41 |  DET
  14  Neemias Queta             =  +3.29      542  |   +0.72  103 |   +2.58    9 |  +15.45    6 |  BOS
  15  Dyson Daniels             =  +3.27      776  |   -0.32  211 |   +3.58    4 |   +6.76   64 |  ATL
  16  Deni Avdija               =  +3.21      752  |   +3.02    2 |   +0.19  146 |   +8.03   52 |  POR
  17  Paul Reed                 =  +3.15      530  |   +1.53   46 |   +1.61   27 |  +11.98   20 |  DET
  18  Kevin Durant              =  +3.13      797  |   +2.45   11 |   +0.68   88 |  +12.23   18 |  HOU
  19  Damian Lillard            =  +2.95      540  |   +1.43   52 |   +1.52   36 |   +9.31   42 |  POR
  20  Paul George               =  +2.93      611  |   +1.92   29 |   +1.01   65 |  +13.65   10 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Sam Hauser                =  +2.85      493  |   +1.72   34 |   +1.13   60 |  +13.63   11 |  BOS
  22  Walker Kessler            =  +2.84      731  |   +2.30   16 |   +0.55  103 |  +10.04   36 |  LAL
  23  Jaden McDaniels           =  +2.83      843  |   +1.11   72 |   +1.72   25 |  +10.71   30 |  MIN
  24  Jabari Smith Jr.          =  +2.81      777  |   +1.96   27 |   +0.86   74 |  +11.58   24 |  HOU
  25  Jonathan Kuminga          =  +2.80      797  |   +1.26   61 |   +1.54   33 |  +11.00   28 |  MIN
  26  Austin Reaves             =  +2.76      648  |   +2.15   24 |   +0.61   96 |   +9.79   38 |  LAL
  27  Ausar Thompson            =  +2.75      658  |   +1.22   62 |   +1.53   34 |   +8.85   47 |  DET
  28  Fred VanVleet             =  +2.62      594  |   +2.64    9 |   -0.02  169 |  +13.07   13 |  HOU
  29  Jayson Tatum              =  +2.59      766  |   +1.01   78 |   +1.57   28 |  +10.11   34 |  BOS
  30  Giannis Antetokounmpo     =  +2.58      709  |   +1.45   50 |   +1.13   59 |   +6.82   61 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Alperen Sengun            =  +2.52      734  |   +2.16   22 |   +0.36  126 |  +11.54   25 |  HOU
  32  Jamal Murray              =  +2.37      796  |   +2.16   23 |   +0.22  144 |   +6.13   72 |  DEN
  33  Taylor Hendricks          =  +2.37      384  |   +1.56   41 |   +0.81   79 |  +11.65   22 |  MEM
  34  Jahmai Mashack            =  +2.36      169  |   +0.40  127 |   +1.95   16 |  +17.83    4 |  MEM
  35  Ayo Dosunmu               =  +2.32      850  |   -0.75  256 |   +3.08    7 |  +10.06   35 |  MIN
  36  LaMelo Ball               =  +2.32      542  |   -0.03  176 |   +2.35   13 |  +12.33   17 |  MIN
  37  Ajay Mitchell             =  +2.29      646  |   +0.85   93 |   +1.43   40 |   +5.51   76 |  OKC
  38  Allen Graves              =  +2.29      445  |   +1.68   38 |   +0.60   97 |   +6.78   63 |  TOR
  39  Luke Kennard              =  +2.27      361  |   +1.56   43 |   +0.72   85 |   +8.01   54 |  PHX
  40  Donovan Clingan           =  +2.22      686  |   +1.19   65 |   +1.03   64 |   +6.63   66 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Kyrie Irving              =  +2.21      595  |   +1.65   39 |   +0.56  100 |   +4.89   83 |  DAL
  42  Klay Thompson             =  +2.21      563  |   +2.50   10 |   -0.29  203 |   +7.84   56 |  MIA
  43  Corey Kispert             =  +2.17      249  |   +0.73  101 |   +1.44   39 |  +15.10    8 |  ATL
  44  Cedric Coward             =  +2.13      729  |   +2.70    7 |   -0.57  220 |   +7.90   55 |  MEM
  45  Aaron Wiggins             =  +2.04      631  |   -0.12  185 |   +2.16   14 |   +6.33   67 |  ATL
  46  Joan Beringer             =  +1.99      431  |   +2.24   20 |   -0.24  196 |  +10.22   33 |  MIN
  47  Patrick Williams          =  +1.97      312  |   +0.56  111 |   +1.41   41 |   +6.31   69 |  CHI
  48  Jrue Holiday              =  +1.94      618  |   +2.22   21 |   -0.28  201 |   +6.22   70 |  POR
  49  Stephon Castle            =  +1.94      741  |   +1.64   40 |   +0.30  130 |  +13.08   12 |  SAS
  50  VJ Edgecombe              =  +1.92      852  |   +1.09   73 |   +0.82   77 |   +3.22  106 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Trey Lyles                =  +1.85      538  |   +1.72   35 |   +0.13  152 |   +9.82   37 |  MIN
  52  Bobby Portis Jr.          =  +1.77      450  |   +0.22  145 |   +1.55   31 |   +6.15   71 |  MIA
  53  Duncan Robinson           =  +1.77      475  |   +1.56   42 |   +0.20  145 |   +8.32   51 |  DET
  54  Devin Vassell             =  +1.76      716  |   +0.22  146 |   +1.54   32 |  +12.69   16 |  SAS
  55  Ryan Dunn                 =  +1.72      369  |   +0.36  134 |   +1.36   44 |   +5.18   79 |  PHX
  56  Daniel Gafford            =  +1.72      541  |   +2.27   17 |   -0.55  219 |   +4.41   86 |  DAL
  57  Herbert Jones             =  +1.71      579  |   -1.45  307 |   +3.16    6 |   +0.16  165 |  NOP
  58  Jerami Grant              =  +1.70      349  |   +2.06   25 |   -0.36  208 |  +11.50   26 |  MEM
  59  Franz Wagner              =  +1.69      818  |   +1.05   76 |   +0.65   91 |   +2.82  116 |  ORL
  60  Brandin Podziemski        =  +1.65      730  |   +0.69  104 |   +0.95   70 |   +1.86  132 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Andrew Nembhard           =  +1.63      644  |   +1.39   55 |   +0.24  139 |   +2.67  119 |  IND
  62  Trendon Watford           =  +1.63      216  |   -0.77  260 |   +2.40   11 |   +4.22   90 |  NOP
  63  Zuby Ejiofor              =  +1.60      260  |   +0.25  142 |   +1.35   46 |  +12.13   19 |  ATL
  64  Goga Bitadze              =  +1.56      356  |   +0.87   91 |   +0.69   87 |   +6.11   73 |  ORL
  65  Marcus Smart              =  +1.56      393  |   -0.27  204 |   +1.83   19 |  +11.69   21 |  HOU
  66  Zion Williamson           =  +1.54      734  |   +2.45   12 |   -0.91  251 |   -1.16  184 |  NOP
  67  Quentin Grimes            =  +1.54      630  |   -0.13  186 |   +1.68   26 |   +8.32   50 |  LAL
  68  Isaiah Joe                =  +1.51      321  |   +1.14   68 |   +0.38  119 |   +9.16   43 |  DET
  69  Santi Aldama              =  +1.50      203  |   +1.21   63 |   +0.30  133 |   +8.97   46 |  DAL
  70  Day'Ron Sharpe            =  +1.46      581  |   +1.34   57 |   +0.12  153 |   +0.63  151 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Tyrese Haliburton         =  +1.45      195  |   +0.83   95 |   +0.61   95 |  +10.45   32 |  IND
  72  Pete Nance                =  +1.43      170  |   +2.34   14 |   -0.91  252 |   +2.88  113 |  MIL
  73  Bennett Stirtz            =  +1.43      466  |   +0.39  130 |   +1.04   63 |   +5.27   78 |  OKC
  74  Davion Mitchell           =  +1.40      850  |   +1.84   30 |   -0.44  210 |   +4.04   94 |  MIA
  75  Jaylen Clark              =  +1.38      163  |   +0.40  128 |   +0.98   68 |  +14.56    9 |  MIN
  76  Georges Niang             =  +1.37      444  |   +0.17  155 |   +1.20   56 |   +4.81   84 |  GSW
  77  Christian Braun           =  +1.35      727  |   +1.53   47 |   -0.17  189 |   +5.27   77 |  DEN
  78  Collin Gillespie          =  +1.31      610  |   +0.94   82 |   +0.37  123 |   +1.46  137 |  PHX
  79  Josh Green                =  +1.27      397  |   +0.48  116 |   +0.78   80 |   -0.73  176 |  UTA
  80  Reed Sheppard             =  +1.26      414  |   +1.51   48 |   -0.25  197 |  +10.65   31 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Tari Eason                =  +1.22      565  |   +0.02  170 |   +1.20   57 |   +9.65   39 |  HOU
  82  Jordan Goodwin            =  +1.19      416  |   +1.27   59 |   -0.08  176 |   +3.40  100 |  PHX
  83  Gui Santos                =  +1.19      414  |   +2.75    6 |   -1.56  306 |   +3.33  103 |  GSW
  84  Danny Wolf                =  +1.18      431  |   +0.95   81 |   +0.22  141 |   +0.94  145 |  BKN
  85  Cameron Johnson           =  +1.16      566  |   +1.82   31 |   -0.66  228 |   +3.96   95 |  DEN
  86  Baylor Scheierman         =  +1.14      444  |   -0.71  250 |   +1.85   18 |   +8.02   53 |  BOS
  87  Shai Gilgeous-Alexander   =  +1.12      789  |   +2.37   13 |   -1.25  285 |   +3.37  102 |  OKC
  88  Olivier-Maxence Prosper   =  +1.08      224  |   +0.66  107 |   +0.42  112 |  +10.94   29 |  MEM
  89  Josh Hart                 =  +1.06      626  |   -0.45  222 |   +1.50   37 |   +3.66   97 |  NYK
  90  Gradey Dick               =  +1.05      255  |   +0.33  136 |   +0.72   84 |   +3.09  109 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Onyeka Okongwu            =  +1.01      740  |   +0.92   85 |   +0.09  155 |   +2.54  120 |  ATL
  92  Tyler Kolek               =  +0.97      250  |   +0.76  100 |   +0.22  143 |   +9.05   44 |  NYK
  93  Javonte Green             =  +0.97      405  |   -0.28  207 |   +1.26   53 |   +7.17   60 |  DET
  94  Aaron Gordon              =  +0.94      621  |   +0.89   90 |   +0.06  160 |   +5.06   80 |  DEN
  95  Scottie Barnes            =  +0.92      601  |   +0.36  133 |   +0.56  101 |   +2.18  126 |  TOR
  96  Isaiah Hartenstein        =  +0.92      637  |   +0.86   92 |   +0.05  161 |   +2.82  115 |  OKC
  97  Alijah Martin             =  +0.91      264  |   +0.07  163 |   +0.84   76 |   +4.16   91 |  TOR
  98  Noa Essengue              =  +0.90      295  |   +0.53  113 |   +0.37  122 |   +1.65  134 |  CHI
  99  Jordan Hawkins            =  +0.89      200  |   +1.06   75 |   -0.17  188 |   +4.27   89 |  CHI
 100  Tristan da Silva          =  +0.89      624  |   +1.49   49 |   -0.59  224 |   +1.43  140 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Keldon Johnson            =  +0.87      582  |   +0.10  157 |   +0.77   81 |   +8.61   48 |  SAS
 102  Ryan Rollins              =  +0.86      601  |   -0.51  232 |   +1.37   43 |   -4.80  232 |  MIL
 103  Isaiah Collier            =  +0.85      277  |   -0.43  218 |   +1.28   52 |   +0.52  155 |  UTA
 104  Brandon Ingram            =  +0.84      221  |   -0.02  175 |   +0.87   73 |   -2.55  201 |  LAC
 105  Kris Murray               =  +0.81      397  |   -1.63  315 |   +2.44   10 |   +7.45   58 |  MEM
 106  Jalen Slawson             =  +0.77      289  |   +0.18  154 |   +0.60   98 |   +2.51  121 |  IND
 107  Toumani Camara            =  +0.75      781  |   +0.37  131 |   +0.39  117 |   +4.32   87 |  POR
 108  Jakob Poeltl              =  +0.75      540  |   +1.06   74 |   -0.32  205 |   +2.08  128 |  TOR
 109  Ace Bailey                =  +0.73      793  |   +0.34  135 |   +0.39  115 |   -4.58  228 |  UTA
 110  Kyle Filipowski           =  +0.73      197  |   +0.21  147 |   +0.51  107 |   +2.77  117 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Scoot Henderson           =  +0.72      624  |   -0.81  263 |   +1.53   35 |   +3.48   99 |  POR
 112  Nickeil Alexander-Walker  =  +0.72      760  |   +0.42  125 |   +0.30  131 |   +1.79  133 |  ATL
 113  Julian Champagnie         =  +0.71      692  |   +1.44   51 |   -0.73  235 |   +9.49   40 |  SAS
 114  Mo Bamba                  =  +0.66      335  |   +0.41  126 |   +0.25  138 |   -1.39  187 |  UTA
 115  Joel Embiid               =  +0.64      608  |   -0.65  243 |   +1.29   51 |   +2.50  122 |  PHI
 116  Morez Johnson Jr.         =  +0.63      392  |   -0.72  252 |   +1.35   47 |   +1.11  143 |  DAL
 117  Coby White                =  +0.63      404  |   +1.72   36 |   -1.09  269 |   -3.14  210 |  CHA
 118  Alex Sarr                 =  +0.62      632  |   -0.44  219 |   +1.06   61 |   -2.75  205 |  WAS
 119  Emanuel Sharp             =  +0.61      394  |   +0.21  148 |   +0.41  113 |   -5.48  242 |  SAC
 120  Nikola Jokić              =  +0.61      837  |   +0.24  144 |   +0.37  121 |   +2.91  112 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Bam Adebayo               =  +0.61      791  |   +1.75   33 |   -1.14  274 |   +3.05  110 |  MIA
 122  Kobe Sanders              =  +0.59      406  |   +0.56  112 |   +0.03  163 |   -1.69  192 |  LAC
 123  Desmond Bane              =  +0.58      760  |   +0.68  106 |   -0.10  181 |   +1.45  139 |  ORL
 124  Nic Claxton               =  +0.57      270  |   -0.44  220 |   +1.01   66 |   +2.25  125 |  CHI
 125  Brook Lopez               =  +0.55      557  |   -1.02  280 |   +1.57   29 |   -3.59  213 |  LAC
 126  Ty Jerome                 =  +0.52      554  |   -0.11  184 |   +0.62   94 |   +4.32   88 |  MEM
 127  Larry Nance Jr.           =  +0.51      276  |   -0.95  273 |   +1.45   38 |   +2.30  124 |  IND
 128  Josh Dix                  =  +0.48      173  |   +0.18  152 |   +0.30  129 |   +3.52   98 |  OKC
 129  Nikola Jović              =  +0.45      204  |   +0.42  124 |   +0.03  162 |   +3.28  104 |  MIA
 130  Braden Smith              =  +0.45      228  |   -0.86  267 |   +1.30   50 |   -0.96  179 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Thomas Bryant             =  +0.43      248  |   +0.46  121 |   -0.03  170 |   +0.49  156 |  CLE
 132  Pascal Siakam             =  +0.40      725  |   +0.08  162 |   +0.32  128 |   +0.26  164 |  IND
 133  Jamison Battle            =  +0.40      459  |   +1.12   71 |   -0.72  233 |   +1.35  141 |  TOR
 134  Matisse Thybulle          =  +0.39      576  |   +0.48  118 |   -0.08  178 |   +6.66   65 |  LAL
 135  Sandro Mamukelashvili     =  +0.39      511  |   +1.13   70 |   -0.74  236 |   +4.96   82 |  LAL
 136  Wendell Carter Jr.        =  +0.38      740  |   -0.14  188 |   +0.53  105 |   +0.76  149 |  ORL
 137  LeBron James              =  +0.36      655  |   +0.25  141 |   +0.11  154 |   +1.06  144 |  PHI
 138  Gary Payton II            =  +0.36      292  |   -0.89  268 |   +1.25   54 |   +2.40  123 |  GSW
 139  Derrick Jones Jr.         =  +0.34      616  |   -0.71  249 |   +1.05   62 |   -5.91  250 |  LAC
 140  Charles Bassey            =  +0.34      387  |   -0.48  229 |   +0.82   78 |   +0.57  154 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Craig Porter Jr.          =  +0.30      165  |   +0.02  169 |   +0.28  136 |   +0.32  162 |  CLE
 142  Collin Murray-Boyles      =  +0.30      470  |   +0.90   89 |   -0.59  223 |   +0.79  147 |  TOR
 143  Luka Garza                =  +0.30      286  |   +0.51  114 |   -0.21  191 |   +5.67   75 |  BOS
 144  Max Christie              =  +0.29      346  |   +0.00  172 |   +0.29  134 |   +0.61  153 |  DAL
 145  Ryan Conwell              =  +0.28      434  |   -0.04  179 |   +0.33  127 |   +3.15  107 |  MIA
 146  Meleek Thomas             =  +0.28      454  |   +1.92   28 |   -1.64  310 |   -0.97  180 |  CLE
 147  Jalen Suggs               =  +0.28      421  |   -0.47  227 |   +0.75   82 |   +1.18  142 |  ORL
 148  Brandon Williams          =  +0.26      266  |   +3.37    1 |   -3.11  338 |   +1.45  138 |  GSW
 149  Al Horford                =  +0.25      353  |   -3.41  337 |   +3.66    3 |   +0.37  159 |  GSW
 150  Aday Mara                 =  +0.24      431  |   +0.27  140 |   -0.03  171 |   +2.76  118 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Peyton Watson             =  +0.20      582  |   -0.46  225 |   +0.66   89 |   -1.80  194 |  CLE
 152  Jaylon Tyson              =  +0.19      369  |   +0.29  138 |   -0.10  180 |   -2.08  197 |  CLE
 153  Jaylen Brown              =  +0.16      532  |   -0.68  248 |   +0.84   75 |   +2.04  129 |  PHI
 154  Mohamed Diawara           =  +0.13      170  |   +0.57  109 |   -0.44  209 |   +5.00   81 |  NYK
 155  Kelly Oubre Jr.           =  +0.09      569  |   +1.18   66 |   -1.09  268 |   +0.32  161 |  IND
 156  Jordan Walsh              =  +0.06      324  |   -0.64  242 |   +0.70   86 |   +7.35   59 |  BOS
 157  Rudy Gobert               =  +0.04      723  |   -1.78  322 |   +1.82   20 |   +7.55   57 |  MIN
 158  Michael Porter Jr.        =  +0.04      745  |   +0.97   80 |   -0.93  253 |   -2.71  202 |  BKN
 159  James Harden              =  +0.02      773  |   +0.02  171 |   +0.01  164 |   -2.89  206 |  CLE
 160  Bryce McGowens            =  +0.01      171  |   +1.15   67 |   -1.14  273 |   -3.70  216 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Immanuel Quickley         =  -0.01      652  |   +0.27  139 |   -0.28  202 |   +0.38  158 |  TOR
 162  GG Jackson                =  -0.04      180  |   +2.65    8 |   -2.69  331 |   +6.32   68 |  MEM
 163  Cade Cunningham           =  -0.04      524  |   +0.47  119 |   -0.51  215 |   +2.87  114 |  DET
 164  Norman Powell             =  -0.07      410  |   -0.22  201 |   +0.15  148 |   -6.95  263 |  CHI
 165  Kentavious Caldwell-Pope  =  -0.10      630  |   +0.84   94 |   -0.94  257 |   -0.18  168 |  PHI
 166  Dillon Brooks             =  -0.10      715  |   +0.93   84 |   -1.03  264 |   -5.65  245 |  PHX
 167  Anfernee Simons           =  -0.13      578  |   -0.30  208 |   +0.17  147 |   -0.07  166 |  PHI
 168  Dean Wade                 =  -0.17      401  |   +1.20   64 |   -1.37  299 |   +0.43  157 |  PHI
 169  Christian Anderson        =  -0.17      347  |   -0.72  251 |   +0.55  102 |   -4.76  231 |  CHA
 170  Caleb Martin              =  -0.17      346  |   +0.94   83 |   -1.11  272 |   +1.57  136 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Anthony Davis             =  -0.19      761  |   +0.48  117 |   -0.67  231 |   -4.26  226 |  WAS
 172  Khaman Maluach            =  -0.20      466  |   +1.27   60 |   -1.46  302 |   -3.04  209 |  PHX
 173  Quenton Jackson           =  -0.21      441  |   -0.65  244 |   +0.44  110 |   -1.17  185 |  IND
 174  Hugo González             =  -0.21      333  |   -1.36  298 |   +1.15   58 |   +4.15   92 |  BOS
 175  Jake LaRavia              =  -0.21      589  |   -1.11  287 |   +0.90   71 |   +4.71   85 |  LAL
 176  Jay Huff                  =  -0.25      280  |   -0.53  235 |   +0.29  135 |   -1.55  191 |  IND
 177  Myron Gardner             =  -0.25      196  |   -0.16  190 |   -0.09  179 |   +0.28  163 |  MIA
 178  Dylan Cardwell            =  -0.28      210  |   -1.02  279 |   +0.74   83 |   -7.17  268 |  SAC
 179  Amen Thompson             =  -0.28      746  |   +0.56  110 |   -0.85  248 |   +6.80   62 |  HOU
 180  Zach Collins              =  -0.29      160  |   -0.17  191 |   -0.12  183 |   -6.96  265 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Jaylen Wells              =  -0.29      675  |   -2.03  327 |   +1.74   24 |   +3.25  105 |  MEM
 182  Naz Reid                  =  -0.35      747  |   -1.00  277 |   +0.65   92 |   -5.58  244 |  CHA
 183  Mikel Brown Jr.           =  -0.36      478  |   -0.50  230 |   +0.15  149 |   -4.25  224 |  BKN
 184  Keon Ellis                =  -0.36      428  |   -0.75  255 |   +0.39  116 |   -4.27  227 |  BKN
 185  Javon Small               =  -0.36      337  |   +1.69   37 |   -2.05  321 |   +3.69   96 |  MEM
 186  Ja'Kobe Walter            =  -0.36      716  |   +0.82   97 |   -1.18  278 |   -1.07  183 |  TOR
 187  OG Anunoby                =  -0.37      640  |   -0.51  233 |   +0.14  150 |   +1.65  135 |  NYK
 188  Karlo Matković            =  -0.37      320  |   -0.77  259 |   +0.40  114 |   -4.73  230 |  NOP
 189  Anthony Black             =  -0.38      596  |   -0.14  189 |   -0.23  194 |   -0.55  171 |  ORL
 190  Trevon Brazile            =  -0.39      399  |   -0.52  234 |   +0.13  151 |   -2.73  204 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Tre Jones                 =  -0.40      468  |   -1.40  303 |   +1.00   67 |   -3.97  221 |  CHI
 192  Jarred Vanderbilt         =  -0.43      196  |   -0.94  272 |   +0.52  106 |   -0.38  169 |  LAL
 193  CJ McCollum               =  -0.43      369  |   -0.30  210 |   -0.12  184 |   +2.00  130 |  ATL
 194  Obi Toppin                =  -0.45      425  |   +0.09  160 |   -0.54  218 |   -1.44  189 |  IND
 195  Ryan Kalkbrenner          =  -0.46      378  |   +0.59  108 |   -1.06  265 |   -6.09  254 |  CHA
 196  Kyle Kuzma                =  -0.48      631  |   -1.05  282 |   +0.57   99 |   -8.27  280 |  MIL
 197  Keyonte George            =  -0.49      856  |   -0.21  200 |   -0.27  200 |   -6.06  252 |  UTA
 198  Robert Williams III       =  -0.50      314  |   +1.13   69 |   -1.63  309 |   -1.29  186 |  POR
 199  Trae Young                =  -0.50      851  |   -0.45  223 |   -0.05  172 |   -5.22  238 |  WAS
 200  Miles Bridges             =  -0.50      697  |   +0.24  143 |   -0.74  237 |   -5.58  243 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Kevin Huerter             =  -0.51      602  |   -2.33  332 |   +1.82   21 |   +2.09  127 |  DET
 202  Moussa Diabaté            =  -0.52      616  |   -1.42  304 |   +0.89   72 |   -5.95  251 |  CHA
 203  P.J. Washington           =  -0.53      645  |   -0.02  174 |   -0.51  214 |   -1.50  190 |  DAL
 204  Kyshawn George            =  -0.53      848  |   +0.45  122 |   -0.98  260 |   -4.90  234 |  WAS
 205  Sam Merrill               =  -0.54      449  |   -0.19  193 |   -0.35  207 |   -3.85  220 |  CLE
 206  Max Strus                 =  -0.56      415  |   -0.39  215 |   -0.16  185 |   -6.97  266 |  LAC
 207  Jalen Smith               =  -0.57      508  |   +0.76   99 |   -1.33  292 |   -7.97  277 |  CHI
 208  Cameron Boozer            =  -0.58      492  |   +1.32   58 |   -1.89  317 |   +4.10   93 |  MEM
 209  Micah Peavy               =  -0.58      303  |   -0.81  264 |   +0.23  140 |   -0.83  177 |  OKC
 210  Donovan Mitchell          =  -0.59      808  |   +1.38   56 |   -1.97  319 |   -3.64  214 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Kris Dunn                 =  -0.60      565  |   -1.07  283 |   +0.47  109 |   -6.48  258 |  LAC
 212  De'Anthony Melton         =  -0.63      533  |   +0.69  105 |   -1.32  291 |   -2.16  198 |  GSW
 213  AJ Dybantsa               =  -0.64      724  |   -0.42  217 |   -0.21  192 |   -6.30  257 |  WAS
 214  Jabari Walker             =  -0.64      326  |   -0.57  237 |   -0.08  175 |   -2.72  203 |  PHI
 215  Grant Williams            =  -0.65      206  |   +0.18  153 |   -0.83  247 |   -7.83  276 |  CHA
 216  Ja Morant                 =  -0.68      291  |   +0.13  156 |   -0.80  243 |   -0.59  173 |  POR
 217  Isaiah Jackson            =  -0.69      365  |   +0.83   96 |   -1.52  303 |   -8.75  288 |  LAC
 218  Marcus Sasser             =  -0.70      180  |   -0.21  199 |   -0.49  212 |   -6.94  262 |  DAL
 219  Brandon Miller            =  -0.71      665  |   -0.14  187 |   -0.57  221 |   -6.08  253 |  CHA
 220  Bones Hyland              =  -0.74      459  |   +0.90   87 |   -1.64  311 |   +3.40  101 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Kel'el Ware               =  -0.74      562  |   +0.20  150 |   -0.94  256 |   -8.55  285 |  MIL
 222  Luguentz Dort             =  -0.75      538  |   +0.40  129 |   -1.15  276 |   -0.12  167 |  ATL
 223  Keaton Wagler             =  -0.75      480  |   -1.03  281 |   +0.28  137 |   -4.94  235 |  LAC
 224  Jevon Carter              =  -0.75      236  |   -0.84  265 |   +0.09  156 |   -2.44  200 |  ORL
 225  Svi Mykhailiuk            =  -0.76      418  |   -0.51  231 |   -0.25  198 |   -5.66  246 |  UTA
 226  Tyrese Maxey              =  -0.76      883  |   +0.20  149 |   -0.96  259 |   -0.62  175 |  PHI
 227  Tyrese Proctor            =  -0.78      476  |   +0.49  115 |   -1.28  287 |   -4.24  223 |  CLE
 228  Jarrett Allen             =  -0.78      613  |   +0.43  123 |   -1.22  284 |   -3.85  219 |  CLE
 229  Bub Carrington            =  -0.79      293  |   +0.31  137 |   -1.10  270 |   -6.71  260 |  WAS
 230  Will Richard              =  -0.80      401  |   +0.10  159 |   -0.89  249 |   -3.51  212 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Ivica Zubac               =  -0.82      481  |   -0.03  177 |   -0.79  241 |   -3.01  207 |  IND
 232  Tidjane Salaün            =  -0.82      243  |   -0.48  228 |   -0.35  206 |   -8.89  289 |  CHA
 233  Jamal Shead               =  -0.83      538  |   -0.08  182 |   -0.76  238 |   -1.85  195 |  TOR
 234  Dennis Schröder           =  -0.85      322  |   -1.15  289 |   +0.30  132 |   -7.62  272 |  CHA
 235  Jayson Kent               =  -0.88      170  |   -0.96  275 |   +0.08  157 |   -4.85  233 |  POR
 236  Kenrich Williams          =  -0.88      527  |   -1.53  310 |   +0.65   90 |   -0.62  174 |  OKC
 237  Buddy Hield               =  -0.88      421  |   -0.24  203 |   -0.63  226 |   -6.25  255 |  CHI
 238  Tre Johnson               =  -0.88      443  |   -0.39  214 |   -0.49  211 |   -6.95  264 |  WAS
 239  Domantas Sabonis          =  -0.88      708  |   -0.08  183 |   -0.81  245 |  -11.26  313 |  SAC
 240  Ziaire Williams           =  -0.89      474  |   +1.42   53 |   -2.32  328 |   +2.97  111 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Josh Okogie               =  -0.90      427  |   -2.25  330 |   +1.36   45 |   -7.25  269 |  UTA
 242  Adem Bona                 =  -0.90      258  |   -0.73  253 |   -0.17  187 |   -5.73  247 |  PHI
 243  Jarace Walker             =  -0.92      343  |   -1.55  311 |   +0.63   93 |   -3.16  211 |  IND
 244  Brice Sensabaugh          =  -0.96      541  |   -0.20  196 |   -0.76  239 |   -6.29  256 |  UTA
 245  Evan Mobley               =  -0.96      446  |   -0.80  261 |   -0.16  186 |   -5.83  248 |  CLE
 246  Jalen Brunson             =  -0.97      873  |   -0.30  209 |   -0.67  230 |   +0.69  150 |  NYK
 247  Mikal Bridges             =  -0.97      723  |   -1.46  308 |   +0.49  108 |   +0.62  152 |  NYK
 248  Julius Randle             =  -0.99      779  |   +0.79   98 |   -1.78  313 |   -4.63  229 |  BKN
 249  Pelle Larsson             =  -0.99      556  |   -1.21  293 |   +0.22  142 |   +0.89  146 |  MIA
 250  Zaccharie Risacher        =  -0.99      545  |   -2.40  334 |   +1.40   42 |   -3.03  208 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jordan McLaughlin         =  -1.02      178  |   -0.95  274 |   -0.06  173 |   -4.97  236 |  SAS
 252  Yves Missi                =  -1.02      269  |   -1.38  301 |   +0.37  124 |   -9.01  290 |  NOP
 253  Ronald Holland II         =  -1.02      326  |   -1.40  302 |   +0.37  120 |   +0.32  160 |  DET
 254  Daeqwon Plowden           =  -1.04      164  |   -0.45  224 |   -0.59  222 |  -13.72  326 |  SAC
 255  Walter Clayton Jr.        =  -1.06      368  |   +0.00  173 |   -1.06  267 |   -2.39  199 |  DAL
 256  Ousmane Dieng             =  -1.09      259  |   +0.90   88 |   -1.99  320 |  -10.15  301 |  MIL
 257  De'Andre Hunter           =  -1.11      722  |   -0.84  266 |   -0.27  199 |  -10.84  308 |  SAC
 258  Miles McBride             =  -1.12      378  |   -0.62  240 |   -0.49  213 |   -1.06  182 |  NYK
 259  Terrence Shannon Jr       =  -1.14      544  |   +0.07  164 |   -1.20  281 |   +3.13  108 |  MIN
 260  RJ Barrett                =  -1.14      500  |   -0.90  269 |   -0.24  195 |   -3.78  217 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Darryn Peterson           =  -1.19      816  |   -0.66  246 |   -0.53  217 |   -7.57  271 |  UTA
 262  Khris Middleton           =  -1.20      259  |   -0.27  205 |   -0.93  254 |   -9.08  291 |  WAS
 263  Tim Hardaway Jr.          =  -1.23      180  |   -0.20  197 |   -1.02  262 |   -5.83  249 |  MIA
 264  Draymond Green            =  -1.23      489  |   -3.04  336 |   +1.82   22 |   -4.25  225 |  GSW
 265  Andre Drummond            =  -1.23      281  |   -1.61  314 |   +0.38  118 |   -4.19  222 |  NYK
 266  Trey Murphy III           =  -1.24      532  |   -0.05  180 |   -1.18  277 |   -7.31  270 |  NOP
 267  Mitchell Robinson         =  -1.27      326  |   -1.19  292 |   -0.08  177 |   +0.76  148 |  BOS
 268  LJ Cryer                  =  -1.28      163  |   +0.03  167 |   -1.31  290 |  -11.11  311 |  GSW
 269  Caleb Wilson              =  -1.29      307  |   +0.06  165 |   -1.35  296 |  -11.95  314 |  CHI
 270  Josh Giddey               =  -1.29      603  |   +0.99   79 |   -2.28  327 |   -9.11  292 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Malik Monk                =  -1.32      312  |   -0.63  241 |   -0.69  232 |  -13.21  324 |  SAC
 272  Jose Alvarado             =  -1.32      207  |   -1.30  296 |   -0.02  166 |   -7.13  267 |  NYK
 273  Bogdan Bogdanović         =  -1.34      264  |   +0.46  120 |   -1.79  314 |   -0.58  172 |  HOU
 274  Jock Landale              =  -1.44      166  |   -0.67  247 |   -0.77  240 |   -9.34  293 |  ATL
 275  Isaiah Stewart            =  -1.45      375  |   -1.99  326 |   +0.54  104 |   -1.05  181 |  MEM
 276  Tyler Herro               =  -1.47      767  |   +1.02   77 |   -2.49  330 |   -9.76  298 |  MIL
 277  Saddiq Bey                =  -1.49      758  |   +0.91   86 |   -2.40  329 |   -6.65  259 |  NOP
 278  Jordan Poole              =  -1.49      419  |   -0.28  206 |   -1.21  282 |   -8.70  287 |  NOP
 279  Jalen Johnson             =  -1.50      694  |   -1.43  306 |   -0.07  174 |   -1.77  193 |  ATL
 280  Egor Dëmin                =  -1.51      379  |   +0.37  132 |   -1.88  316 |   -6.78  261 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Brayden Burries           =  -1.51      609  |   -0.32  212 |   -1.19  279 |  -11.05  310 |  MIL
 282  Chaney Johnson            =  -1.51      238  |   -2.48  335 |   +0.97   69 |  -12.68  321 |  BKN
 283  Rui Hachimura             =  -1.54      601  |   -0.21  198 |   -1.33  294 |   -9.39  294 |  LAC
 284  Jase Richardson           =  -1.57      252  |   -1.56  312 |   -0.00  165 |   -7.78  275 |  ORL
 285  Carter Bryant             =  -1.58      322  |   -0.23  202 |   -1.35  297 |   -1.43  188 |  SAS
 286  Royce O'Neale             =  -1.58      350  |   -1.28  295 |   -0.30  204 |  -10.46  303 |  CHA
 287  Jaime Jaquez Jr.          =  -1.61      664  |   -0.46  226 |   -1.14  275 |  -10.39  302 |  MIL
 288  AJ Green                  =  -1.65      381  |   -0.59  238 |   -1.06  266 |  -12.02  316 |  MIL
 289  Deandre Ayton             =  -1.69      271  |   -0.75  257 |   -0.93  255 |  -11.96  315 |  WAS
 290  Zach LaVine               =  -1.69      527  |   -0.40  216 |   -1.29  289 |  -13.73  327 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Jared McCain              =  -1.71      681  |   -0.19  192 |   -1.53  304 |   -1.85  196 |  OKC
 292  John Collins              =  -1.74      590  |   -1.10  285 |   -0.64  227 |   -0.40  170 |  DET
 293  Payton Pritchard          =  -1.80      679  |   -1.61  313 |   -0.20  190 |   +1.95  131 |  BOS
 294  Harrison Barnes           =  -1.84      305  |   -1.72  320 |   -0.12  182 |   -0.96  178 |  SAS
 295  Myles Turner              =  -1.85      497  |   -1.84  323 |   -0.02  167 |  -12.56  320 |  MIL
 296  Leaky Black               =  -1.88      328  |   -1.95  324 |   +0.07  159 |  -14.24  328 |  SAC
 297  Isaac Okoro               =  -1.89      571  |   -1.38  300 |   -0.51  216 |   -9.70  296 |  CHI
 298  Sion James                =  -1.91      554  |   -1.97  325 |   +0.07  158 |   -8.47  282 |  CHA
 299  Keegan Murray             =  -1.91      510  |   -1.09  284 |   -0.82  246 |  -12.24  319 |  SAC
 300  Oso Ighodaro              =  -1.93      505  |   -1.71  319 |   -0.22  193 |   -8.50  284 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Noah Clowney              =  -1.93      521  |   -0.06  181 |   -1.87  315 |   -8.48  283 |  BKN
 302  Aaron Nesmith             =  -1.94      598  |   -1.32  297 |   -0.62  225 |   -5.22  237 |  IND
 303  Marvin Bagley III         =  -1.96      284  |   -0.54  236 |   -1.42  301 |  -12.19  318 |  DEN
 304  Nolan Traore              =  -1.97      312  |   +0.19  151 |   -2.16  326 |  -10.77  307 |  BKN
 305  Moritz Wagner             =  -1.97      290  |   -1.01  278 |   -0.96  258 |  -12.81  322 |  BKN
 306  Jaxson Hayes              =  -2.00      519  |   -2.36  333 |   +0.36  125 |  -11.24  312 |  UTA
 307  Darius Acuff Jr.          =  -2.03      849  |   -1.00  276 |   -1.03  263 |  -12.02  317 |  SAC
 308  Derik Queen               =  -2.03      546  |   -0.75  254 |   -1.29  288 |   -8.68  286 |  NOP
 309  Quinten Post              =  -2.05      166  |   +0.08  161 |   -2.13  325 |   -9.74  297 |  MEM
 310  Will Riley                =  -2.06      223  |   -1.26  294 |   -0.81  244 |  -16.01  332 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Nikola Vučević            =  -2.16      249  |   -1.16  290 |   -1.00  261 |   -9.97  299 |  ORL
 312  DeMar DeRozan             =  -2.24      459  |   -0.91  270 |   -1.33  293 |   -8.33  281 |  DEN
 313  Spencer Jones             =  -2.28      195  |   -1.17  291 |   -1.10  271 |  -19.49  336 |  DEN
 314  Kingston Flemings         =  -2.29      481  |   -0.66  245 |   -1.63  308 |   -5.25  240 |  ATL
 315  Jalen Green               =  -2.29      611  |   -0.92  271 |   -1.37  300 |  -10.08  300 |  NOP
 316  Bennedict Mathurin        =  -2.30      189  |   -1.63  316 |   -0.67  229 |  -15.93  331 |  NOP
 317  Collin Sexton             =  -2.32      406  |   -1.11  286 |   -1.21  283 |   -3.68  215 |  LAL
 318  Leonard Miller            =  -2.32      189  |   -1.42  305 |   -0.90  250 |  -17.98  335 |  CHI
 319  Devin Booker              =  -2.45      841  |   -0.33  213 |   -2.12  324 |   -8.03  278 |  PHX
 320  Dejounte Murray           =  -2.50      321  |   -0.44  221 |   -2.05  322 |  -13.02  323 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Mario Hezonja             =  -2.52      408  |   -0.81  262 |   -1.71  312 |   -9.66  295 |  CLE
 322  Kasparas Jakučionis       =  -2.63      320  |   -1.37  299 |   -1.26  286 |  -16.30  333 |  MIL
 323  Jeremiah Fears            =  -2.67      770  |   -0.61  239 |   -2.05  323 |   -7.74  274 |  NOP
 324  Grayson Allen             =  -2.68      528  |   -1.13  288 |   -1.55  305 |  -10.71  306 |  CHA
 325  Yaxel Lendeborg           =  -2.73      767  |   -0.04  178 |   -2.69  332 |   -5.25  239 |  GSW
 326  Nique Clifford            =  -2.81      246  |   -1.48  309 |   -1.33  295 |  -13.72  325 |  OKC
 327  Precious Achiuwa          =  -2.84      459  |   -1.65  318 |   -1.19  280 |  -16.67  334 |  SAC
 328  Andrew Wiggins            =  -2.86      593  |   +0.03  168 |   -2.88  335 |   -3.83  218 |  MIA
 329  Matas Buzelis             =  -2.90      651  |   +0.10  158 |   -3.00  337 |  -11.00  309 |  CHI
 330  Nate Ament                =  -2.92      446  |   -0.20  195 |   -2.73  333 |  -15.57  329 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 12
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Naji Marshall             =  -2.95      456  |   -2.16  329 |   -0.79  242 |   -8.27  279 |  DAL
 332  Bilal Coulibaly           =  -2.99      587  |   -1.63  317 |   -1.35  298 |  -10.67  305 |  WAS
 333  Jamal Cain                =  -3.03      237  |   -2.31  331 |   -0.72  234 |  -15.75  330 |  ORL
 334  Darius Garland            =  -3.14      744  |   -0.19  194 |   -2.95  336 |  -10.54  304 |  LAC
 335  Lauri Markkanen           =  -3.34      299  |   -1.77  321 |   -1.57  307 |  -19.69  337 |  UTA
 336  Luke Kornet               =  -3.56      361  |   -0.76  258 |   -2.80  334 |   -7.63  273 |  SAS
 337  Sidy Cissoko              =  -3.67      642  |   -3.65  338 |   -0.02  168 |   -5.40  241 |  POR
 338  Tyus Jones                =  -4.04      187  |   -2.08  328 |   -1.96  318 |  -30.73  338 |  DEN
```
