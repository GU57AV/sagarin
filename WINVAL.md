# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-10. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 10 Thursday, 354 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 153+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.6 points
per 48 minutes; pace = 97.9 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.19      722  |   +2.96    2 |   +4.23    1 |  +23.47    1 |  SAS
   2  De'Aaron Fox              =  +4.70      653  |   +2.33   15 |   +2.36   12 |  +19.32    2 |  SAS
   3  Alex Caruso               =  +4.47      391  |   +1.58   40 |   +2.89    8 |  +15.11    7 |  OKC
   4  Dylan Harper              =  +4.20      600  |   +2.28   17 |   +1.92   16 |  +18.73    3 |  SAS
   5  Luka Dončić               =  +4.09      765  |   +2.85    3 |   +1.24   53 |  +11.61   21 |  LAL
   6  Stephen Curry             =  +3.96      323  |   +0.77   98 |   +3.19    6 |  +13.01   15 |  GSW
   7  Landry Shamet             =  +3.86      679  |   +2.05   23 |   +1.81   21 |  +10.65   27 |  NYK
   8  Zach Edey                 =  +3.81      380  |   -0.26  207 |   +4.07    2 |  +14.98    8 |  MEM
   9  Derrick White             =  +3.52      690  |   +2.22   19 |   +1.30   50 |  +13.02   14 |  BOS
  10  Cooper Flagg              =  +3.51      757  |   +1.41   54 |   +2.09   15 |   +6.08   70 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Dyson Daniels             =  +3.49      749  |   -0.09  188 |   +3.58    4 |   +7.25   58 |  ATL
  12  Deni Avdija               =  +3.33      717  |   +2.85    4 |   +0.47  108 |   +8.80   47 |  POR
  13  Cam Spencer               =  +3.32      613  |   +1.96   26 |   +1.37   45 |  +10.38   32 |  MEM
  14  Daniss Jenkins            =  +3.32      717  |   +1.53   44 |   +1.79   23 |   +9.33   42 |  DET
  15  Neemias Queta             =  +3.30      542  |   +0.72  103 |   +2.58    9 |  +15.45    6 |  BOS
  16  Kevin Durant              =  +3.14      797  |   +2.47    9 |   +0.67   83 |  +12.23   18 |  HOU
  17  Paul Reed                 =  +3.12      530  |   +1.51   47 |   +1.61   30 |  +11.98   19 |  DET
  18  Karl-Anthony Towns        =  +2.97      723  |   +2.70    6 |   +0.27  139 |   +8.26   51 |  NYK
  19  Paul George               =  +2.92      611  |   +1.91   28 |   +1.01   63 |  +13.65   10 |  BOS
  20  Damian Lillard            =  +2.88      540  |   +1.50   48 |   +1.38   42 |   +9.31   43 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Sam Hauser                =  +2.88      493  |   +1.73   31 |   +1.15   56 |  +13.63   11 |  BOS
  22  Walker Kessler            =  +2.88      731  |   +2.34   14 |   +0.54  105 |  +10.04   36 |  LAL
  23  Austin Reaves             =  +2.81      648  |   +2.17   22 |   +0.64   87 |   +9.79   37 |  LAL
  24  Jabari Smith Jr.          =  +2.81      777  |   +1.97   25 |   +0.84   72 |  +11.58   22 |  HOU
  25  Jonathan Kuminga          =  +2.80      762  |   +1.02   77 |   +1.78   25 |  +11.08   24 |  MIN
  26  Ausar Thompson            =  +2.73      658  |   +1.20   62 |   +1.53   36 |   +8.85   46 |  DET
  27  Jaden McDaniels           =  +2.73      813  |   +0.95   83 |   +1.78   24 |  +10.56   28 |  MIN
  28  Fred VanVleet             =  +2.62      594  |   +2.67    7 |   -0.05  171 |  +13.07   13 |  HOU
  29  Jayson Tatum              =  +2.58      766  |   +1.00   78 |   +1.58   31 |  +10.11   35 |  BOS
  30  Alperen Sengun            =  +2.51      734  |   +2.18   21 |   +0.33  128 |  +11.54   23 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Donovan Clingan           =  +2.49      655  |   +1.16   65 |   +1.32   47 |   +7.51   55 |  POR
  32  Giannis Antetokounmpo     =  +2.43      676  |   +1.55   42 |   +0.88   69 |   +6.39   66 |  MIA
  33  Ayo Dosunmu               =  +2.41      814  |   -0.92  270 |   +3.33    5 |  +10.14   34 |  MIN
  34  LaMelo Ball               =  +2.37      542  |   +0.22  147 |   +2.15   13 |  +12.33   17 |  MIN
  35  Corey Kispert             =  +2.33      229  |   +0.79   95 |   +1.54   34 |  +16.24    4 |  ATL
  36  Ajay Mitchell             =  +2.31      646  |   +0.88   88 |   +1.43   39 |   +5.51   74 |  OKC
  37  Allen Graves              =  +2.28      445  |   +1.67   33 |   +0.60   94 |   +6.78   62 |  TOR
  38  Luke Kennard              =  +2.22      361  |   +1.65   37 |   +0.57   98 |   +8.01   53 |  PHX
  39  Kyrie Irving              =  +2.21      595  |   +1.65   35 |   +0.56  101 |   +4.89   80 |  DAL
  40  Taylor Hendricks          =  +2.17      363  |   +1.58   39 |   +0.58   96 |  +10.52   29 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Jamal Murray              =  +2.09      764  |   +1.93   27 |   +0.15  152 |   +4.85   82 |  DEN
  42  Jahmai Mashack            =  +2.06      158  |   +0.35  134 |   +1.71   26 |  +15.74    5 |  MEM
  43  Joan Beringer             =  +2.06      431  |   +2.39   13 |   -0.33  204 |  +10.22   33 |  MIN
  44  Stephon Castle            =  +1.98      741  |   +1.65   36 |   +0.32  129 |  +13.08   12 |  SAS
  45  Patrick Williams          =  +1.97      312  |   +0.56  112 |   +1.41   40 |   +6.31   68 |  CHI
  46  Klay Thompson             =  +1.91      541  |   +2.42   11 |   -0.50  217 |   +6.91   60 |  MIA
  47  Bobby Portis Jr.          =  +1.89      435  |   +0.35  133 |   +1.54   35 |   +6.70   63 |  MIA
  48  VJ Edgecombe              =  +1.88      814  |   +1.13   68 |   +0.75   76 |   +3.83   95 |  PHI
  49  Jrue Holiday              =  +1.85      618  |   +2.28   16 |   -0.43  210 |   +6.22   69 |  POR
  50  Cedric Coward             =  +1.79      699  |   +2.18   20 |   -0.39  207 |   +6.63   65 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Devin Vassell             =  +1.79      716  |   +0.23  143 |   +1.56   33 |  +12.69   16 |  SAS
  52  Duncan Robinson           =  +1.79      475  |   +1.54   43 |   +0.25  141 |   +8.32   50 |  DET
  53  Franz Wagner              =  +1.74      800  |   +1.09   73 |   +0.65   86 |   +2.34  117 |  ORL
  54  Ryan Dunn                 =  +1.74      350  |   +0.42  128 |   +1.32   48 |   +5.99   71 |  PHX
  55  Herbert Jones             =  +1.72      579  |   -1.43  309 |   +3.15    7 |   +0.16  163 |  NOP
  56  Trey Lyles                =  +1.71      509  |   +1.56   41 |   +0.16  151 |   +9.51   40 |  MIN
  57  Daniel Gafford            =  +1.71      541  |   +2.27   18 |   -0.56  222 |   +4.41   85 |  DAL
  58  Christian Braun           =  +1.69      698  |   +1.53   46 |   +0.16  150 |   +4.87   81 |  DEN
  59  Jordan Goodwin            =  +1.68      394  |   +1.45   50 |   +0.23  144 |   +5.87   72 |  PHX
  60  Andrew Nembhard           =  +1.65      644  |   +1.39   56 |   +0.26  140 |   +2.67  114 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Trendon Watford           =  +1.62      216  |   -0.77  258 |   +2.39   11 |   +4.22   88 |  NOP
  62  Marcus Smart              =  +1.55      393  |   -0.27  209 |   +1.81   22 |  +11.69   20 |  HOU
  63  Quentin Grimes            =  +1.54      630  |   -0.13  190 |   +1.68   28 |   +8.32   49 |  LAL
  64  Santi Aldama              =  +1.51      203  |   +1.22   61 |   +0.29  134 |   +8.97   45 |  DAL
  65  Aaron Wiggins             =  +1.51      596  |   -0.20  196 |   +1.71   27 |   +5.19   77 |  ATL
  66  Zion Williamson           =  +1.50      734  |   +2.46   10 |   -0.96  258 |   -1.16  183 |  NOP
  67  Isaiah Joe                =  +1.50      321  |   +1.15   66 |   +0.34  127 |   +9.16   44 |  DET
  68  Tyrese Haliburton         =  +1.46      195  |   +0.83   91 |   +0.63   89 |  +10.45   31 |  IND
  69  Day'Ron Sharpe            =  +1.44      581  |   +1.33   58 |   +0.11  155 |   +0.63  151 |  BKN
  70  Bennett Stirtz            =  +1.44      466  |   +0.40  129 |   +1.03   60 |   +5.27   76 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Jaylen Clark              =  +1.42      163  |   +0.48  121 |   +0.94   67 |  +14.55    9 |  MIN
  72  Brandin Podziemski        =  +1.37      693  |   +0.61  108 |   +0.76   75 |   +1.17  140 |  GSW
  73  Goga Bitadze              =  +1.36      328  |   +1.07   74 |   +0.29  135 |   +5.49   75 |  ORL
  74  Jerami Grant              =  +1.32      332  |   +1.73   32 |   -0.40  208 |   +9.53   39 |  MEM
  75  Reed Sheppard             =  +1.27      414  |   +1.53   45 |   -0.26  195 |  +10.65   26 |  HOU
  76  Davion Mitchell           =  +1.22      812  |   +1.85   30 |   -0.62  226 |   +3.61   99 |  MIA
  77  Tari Eason                =  +1.22      565  |   +0.02  170 |   +1.20   54 |   +9.65   38 |  HOU
  78  Baylor Scheierman         =  +1.18      444  |   -0.69  244 |   +1.87   18 |   +8.02   52 |  BOS
  79  Ace Bailey                =  +1.18      775  |   +0.56  111 |   +0.62   91 |   -3.31  211 |  UTA
  80  Danny Wolf                =  +1.16      431  |   +0.96   82 |   +0.20  147 |   +0.94  144 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Shai Gilgeous-Alexander   =  +1.15      789  |   +2.40   12 |   -1.25  286 |   +3.37  102 |  OKC
  82  Zuby Ejiofor              =  +1.14      233  |   -0.23  203 |   +1.37   44 |  +10.87   25 |  ATL
  83  Olivier-Maxence Prosper   =  +1.10      220  |   +0.75  102 |   +0.36  123 |  +10.48   30 |  MEM
  84  Josh Green                =  +1.10      397  |   +0.49  118 |   +0.60   93 |   -0.73  173 |  UTA
  85  Joel Embiid               =  +1.09      573  |   -0.38  220 |   +1.47   37 |   +4.12   92 |  PHI
  86  Onyeka Okongwu            =  +1.09      715  |   +0.85   90 |   +0.24  143 |   +2.83  110 |  ATL
  87  Georges Niang             =  +1.06      426  |   +0.08  163 |   +0.98   65 |   +3.86   94 |  GSW
  88  Collin Gillespie          =  +1.04      583  |   +0.48  119 |   +0.56   99 |   +1.60  134 |  PHX
  89  Cameron Johnson           =  +1.04      543  |   +1.66   34 |   -0.62  227 |   +2.72  113 |  DEN
  90  Gradey Dick               =  +1.04      255  |   +0.32  137 |   +0.72   79 |   +3.09  106 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Toumani Camara            =  +1.03      744  |   +0.48  120 |   +0.54  104 |   +5.07   78 |  POR
  92  Javonte Green             =  +0.96      405  |   -0.30  212 |   +1.25   52 |   +7.17   59 |  DET
  93  Alijah Martin             =  +0.94      264  |   +0.08  162 |   +0.86   70 |   +4.16   90 |  TOR
  94  Isaiah Hartenstein        =  +0.94      637  |   +0.89   86 |   +0.05  163 |   +2.82  111 |  OKC
  95  Noa Essengue              =  +0.91      295  |   +0.53  114 |   +0.38  118 |   +1.65  132 |  CHI
  96  Jordan Hawkins            =  +0.89      200  |   +1.05   76 |   -0.16  185 |   +4.27   87 |  CHI
  97  Scottie Barnes            =  +0.88      601  |   +0.34  135 |   +0.55  103 |   +2.18  123 |  TOR
  98  Keldon Johnson            =  +0.88      582  |   +0.11  158 |   +0.77   73 |   +8.61   48 |  SAS
  99  Al Horford                =  +0.84      332  |   -3.22  337 |   +4.07    3 |   +2.59  115 |  GSW
 100  Brandon Ingram            =  +0.84      221  |   +0.00  173 |   +0.84   71 |   -2.55  203 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Gui Santos                =  +0.83      389  |   +2.65    8 |   -1.83  318 |   +2.12  124 |  GSW
 102  Josh Hart                 =  +0.83      594  |   -0.48  229 |   +1.31   49 |   +3.70   96 |  NYK
 103  Tristan da Silva          =  +0.82      592  |   +1.25   60 |   -0.43  209 |   +0.84  146 |  ORL
 104  Bam Adebayo               =  +0.79      760  |   +1.87   29 |   -1.08  268 |   +3.09  107 |  MIA
 105  Jalen Slawson             =  +0.77      289  |   +0.17  152 |   +0.60   92 |   +2.51  116 |  IND
 106  Jakob Poeltl              =  +0.75      540  |   +1.06   75 |   -0.31  203 |   +2.08  126 |  TOR
 107  Julian Champagnie         =  +0.71      692  |   +1.44   52 |   -0.73  239 |   +9.49   41 |  SAS
 108  Aaron Gordon              =  +0.70      595  |   +0.62  107 |   +0.08  158 |   +3.67   97 |  DEN
 109  Ty Jerome                 =  +0.70      554  |   +0.11  156 |   +0.58   97 |   +4.32   86 |  MEM
 110  Tyler Kolek               =  +0.68      233  |   +0.65  104 |   +0.03  165 |   +7.96   54 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Morez Johnson Jr.         =  +0.64      392  |   -0.71  246 |   +1.35   46 |   +1.11  141 |  DAL
 112  Ryan Rollins              =  +0.62      581  |   -0.45  222 |   +1.07   58 |   -4.82  232 |  MIL
 113  Emanuel Sharp             =  +0.60      394  |   +0.21  148 |   +0.39  114 |   -5.48  245 |  SAC
 114  Kobe Sanders              =  +0.59      406  |   +0.57  110 |   +0.02  166 |   -1.69  190 |  LAC
 115  Scoot Henderson           =  +0.59      599  |   -1.07  285 |   +1.66   29 |   +3.62   98 |  POR
 116  Ryan Conwell              =  +0.58      406  |   +0.17  154 |   +0.42  113 |   +4.20   89 |  MIA
 117  Brandon Williams          =  +0.57      253  |   +3.46    1 |   -2.89  335 |   +3.12  105 |  GSW
 118  Nic Claxton               =  +0.56      270  |   -0.47  228 |   +1.03   62 |   +2.25  121 |  CHI
 119  Brook Lopez               =  +0.55      557  |   -1.01  276 |   +1.56   32 |   -3.59  215 |  LAC
 120  Baba Miller               =  +0.54      156  |   +0.77   97 |   -0.23  192 |   +2.21  122 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Larry Nance Jr.           =  +0.52      276  |   -0.95  272 |   +1.46   38 |   +2.30  119 |  IND
 122  Desmond Bane              =  +0.51      724  |   +0.65  105 |   -0.14  184 |   +0.72  149 |  ORL
 123  Meleek Thomas             =  +0.48      433  |   +1.99   24 |   -1.51  305 |   -0.15  165 |  CLE
 124  Josh Dix                  =  +0.48      173  |   +0.17  151 |   +0.30  131 |   +3.52  100 |  OKC
 125  Braden Smith              =  +0.45      228  |   -0.84  264 |   +1.29   51 |   -0.96  176 |  IND
 126  LeBron James              =  +0.44      622  |   +0.23  145 |   +0.21  146 |   +1.81  131 |  PHI
 127  Jamison Battle            =  +0.42      459  |   +1.12   71 |   -0.70  234 |   +1.35  138 |  TOR
 128  Pascal Siakam             =  +0.42      725  |   +0.07  164 |   +0.35  126 |   +0.26  162 |  IND
 129  Anthony Davis             =  +0.42      729  |   +0.80   93 |   -0.38  206 |   -3.03  209 |  WAS
 130  Matisse Thybulle          =  +0.42      576  |   +0.50  117 |   -0.08  174 |   +6.66   64 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Thomas Bryant             =  +0.41      248  |   +0.42  127 |   -0.01  169 |   +0.49  155 |  CLE
 132  Sandro Mamukelashvili     =  +0.39      511  |   +1.13   67 |   -0.74  240 |   +4.96   79 |  LAL
 133  James Harden              =  +0.37      736  |   +0.27  140 |   +0.10  156 |   -2.20  199 |  CLE
 134  Nickeil Alexander-Walker  =  +0.36      726  |   -0.07  186 |   +0.43  111 |   +1.30  139 |  ATL
 135  Derrick Jones Jr.         =  +0.35      616  |   -0.69  245 |   +1.04   59 |   -5.91  250 |  LAC
 136  Kyle Filipowski           =  +0.34      192  |   -0.03  179 |   +0.37  120 |   +0.32  158 |  UTA
 137  Kris Murray               =  +0.34      369  |   -2.06  327 |   +2.40   10 |   +4.79   83 |  MEM
 138  Luka Garza                =  +0.32      286  |   +0.51  116 |   -0.19  190 |   +5.67   73 |  BOS
 139  Collin Murray-Boyles      =  +0.32      470  |   +0.91   84 |   -0.59  224 |   +0.79  147 |  TOR
 140  Craig Porter Jr.          =  +0.31      165  |   +0.01  172 |   +0.30  133 |   +0.32  161 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Max Christie              =  +0.30      346  |   -0.00  175 |   +0.30  132 |   +0.61  153 |  DAL
 142  Isaiah Collier            =  +0.26      267  |   -0.74  251 |   +1.00   64 |   -2.09  197 |  UTA
 143  Gary Payton II            =  +0.26      282  |   -0.90  267 |   +1.16   55 |   +1.62  133 |  GSW
 144  Mo Bamba                  =  +0.26      330  |   +0.17  153 |   +0.09  157 |   -2.88  206 |  UTA
 145  Aday Mara                 =  +0.25      431  |   +0.28  139 |   -0.03  170 |   +2.76  112 |  OKC
 146  Nikola Jović              =  +0.21      187  |   +0.33  136 |   -0.11  180 |   +2.27  120 |  MIA
 147  Christian Anderson        =  +0.17      326  |   -0.46  226 |   +0.64   88 |   -3.61  216 |  CHA
 148  Jaylon Tyson              =  +0.15      369  |   +0.23  144 |   -0.08  175 |   -2.08  196 |  CLE
 149  Kelly Oubre Jr.           =  +0.12      569  |   +1.18   64 |   -1.05  263 |   +0.32  160 |  IND
 150  Coby White                =  +0.11      371  |   +1.61   38 |   -1.50  304 |   -5.52  246 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Wendell Carter Jr.        =  +0.10      709  |   -0.65  238 |   +0.75   77 |   -0.32  166 |  ORL
 152  Alex Sarr                 =  +0.07      605  |   -0.59  233 |   +0.67   84 |   -3.61  217 |  WAS
 153  Michael Porter Jr.        =  +0.06      745  |   +0.97   80 |   -0.91  255 |   -2.71  205 |  BKN
 154  Jordan Walsh              =  +0.04      324  |   -0.65  239 |   +0.70   80 |   +7.35   57 |  BOS
 155  GG Jackson                =  +0.04      180  |   +2.71    5 |   -2.67  333 |   +6.32   67 |  MEM
 156  Anfernee Simons           =  +0.03      554  |   -0.19  195 |   +0.22  145 |   +0.62  152 |  PHI
 157  Jaylen Brown              =  +0.02      532  |   -0.75  254 |   +0.77   74 |   +2.04  127 |  PHI
 158  Bryce McGowens            =  +0.00      171  |   +1.13   69 |   -1.13  273 |   -3.70  220 |  NOP
 159  Rudy Gobert               =  +0.00      688  |   -2.15  330 |   +2.15   14 |   +7.44   56 |  MIN
 160  Nikola Jokić              =  -0.01      807  |   -0.05  183 |   +0.04  164 |   +1.09  142 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Peyton Watson             =  -0.01      551  |   -0.66  241 |   +0.65   85 |   -2.06  194 |  CLE
 162  Cade Cunningham           =  -0.03      524  |   +0.44  124 |   -0.46  212 |   +2.87  109 |  DET
 163  Jaylen Wells              =  -0.03      655  |   -1.86  324 |   +1.83   19 |   +3.12  104 |  MEM
 164  Immanuel Quickley         =  -0.03      652  |   +0.24  142 |   -0.27  198 |   +0.38  157 |  TOR
 165  Norman Powell             =  -0.04      410  |   -0.21  198 |   +0.17  149 |   -6.95  265 |  CHI
 166  Robert Williams III       =  -0.05      301  |   +1.38   57 |   -1.43  302 |   +0.67  150 |  POR
 167  Trevon Brazile            =  -0.08      377  |   -0.36  217 |   +0.28  137 |   -2.46  201 |  DEN
 168  Ryan Kalkbrenner          =  -0.10      365  |   +0.79   94 |   -0.89  252 |   -5.10  236 |  CHA
 169  AJ Dybantsa               =  -0.11      689  |   -0.13  189 |   +0.02  167 |   -5.23  239 |  WAS
 170  Mohamed Diawara           =  -0.12      159  |   +0.35  132 |   -0.48  213 |   +3.39  101 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Khaman Maluach            =  -0.16      447  |   +1.11   72 |   -1.27  287 |   -2.61  204 |  PHX
 172  Caleb Martin              =  -0.17      346  |   +0.96   81 |   -1.13  274 |   +1.57  135 |  DAL
 173  Dillon Brooks             =  -0.18      684  |   +0.52  115 |   -0.69  232 |   -5.45  244 |  PHX
 174  Jake LaRavia              =  -0.19      589  |   -1.09  287 |   +0.89   68 |   +4.71   84 |  LAL
 175  Quenton Jackson           =  -0.20      441  |   -0.65  237 |   +0.44  110 |   -1.17  184 |  IND
 176  Grant Williams            =  -0.21      187  |   +0.45  122 |   -0.66  230 |   -6.04  251 |  CHA
 177  Hugo González             =  -0.22      333  |   -1.36  302 |   +1.14   57 |   +4.15   91 |  BOS
 178  Jay Huff                  =  -0.25      280  |   -0.54  232 |   +0.28  136 |   -1.55  189 |  IND
 179  Amen Thompson             =  -0.27      746  |   +0.61  109 |   -0.88  248 |   +6.80   61 |  HOU
 180  Jalen Suggs               =  -0.27      394  |   -0.83  262 |   +0.56  100 |   -1.05  178 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Zach Collins              =  -0.29      160  |   -0.16  193 |   -0.13  181 |   -6.96  266 |  CHI
 182  Dylan Cardwell            =  -0.29      210  |   -1.03  280 |   +0.74   78 |   -7.17  270 |  SAC
 183  Dean Wade                 =  -0.30      401  |   +1.13   70 |   -1.43  301 |   +0.43  156 |  PHI
 184  Charles Bassey            =  -0.31      363  |   -0.67  242 |   +0.36  124 |   -2.19  198 |  GSW
 185  Tyrese Maxey              =  -0.31      849  |   +0.23  146 |   -0.54  221 |   +0.50  154 |  PHI
 186  Myron Gardner             =  -0.32      169  |   -0.01  176 |   -0.30  202 |   -1.13  182 |  MIA
 187  Anthony Black             =  -0.32      566  |   +0.20  149 |   -0.52  220 |   -0.99  177 |  ORL
 188  Keon Ellis                =  -0.34      428  |   -0.76  255 |   +0.42  112 |   -4.27  228 |  BKN
 189  Kentavious Caldwell-Pope  =  -0.35      600  |   +0.89   87 |   -1.24  283 |   -0.36  167 |  PHI
 190  Ja'Kobe Walter            =  -0.36      716  |   +0.82   92 |   -1.18  276 |   -1.07  181 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Tre Jones                 =  -0.37      468  |   -1.40  305 |   +1.03   61 |   -3.97  224 |  CHI
 192  Mikel Brown Jr.           =  -0.37      478  |   -0.52  230 |   +0.15  153 |   -4.25  226 |  BKN
 193  Keyonte George            =  -0.37      824  |   -0.27  210 |   -0.10  178 |   -5.28  241 |  UTA
 194  Karlo Matković            =  -0.38      320  |   -0.76  256 |   +0.38  116 |   -4.73  231 |  NOP
 195  OG Anunoby                =  -0.39      614  |   -0.46  225 |   +0.07  160 |   +1.81  130 |  NYK
 196  Obi Toppin                =  -0.42      425  |   +0.10  159 |   -0.52  219 |   -1.44  187 |  IND
 197  Jarred Vanderbilt         =  -0.43      196  |   -0.94  271 |   +0.51  107 |   -0.38  168 |  LAL
 198  Kyshawn George            =  -0.46      815  |   +0.75  101 |   -1.21  279 |   -4.60  229 |  WAS
 199  Jabari Walker             =  -0.46      319  |   -0.47  227 |   +0.01  168 |   -1.75  191 |  PHI
 200  CJ McCollum               =  -0.46      369  |   -0.28  211 |   -0.18  187 |   +2.00  128 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Kel'el Ware               =  -0.48      535  |   +0.42  126 |   -0.90  254 |   -7.22  271 |  MIL
 202  Cameron Boozer            =  -0.49      492  |   +1.42   53 |   -1.90  321 |   +4.10   93 |  MEM
 203  P.J. Washington           =  -0.52      645  |   -0.02  177 |   -0.50  216 |   -1.50  188 |  DAL
 204  Kevin Huerter             =  -0.53      602  |   -2.34  333 |   +1.81   20 |   +2.09  125 |  DET
 205  Ousmane Dieng             =  -0.54      242  |   +1.20   63 |   -1.74  313 |   -6.58  256 |  MIL
 206  Luguentz Dort             =  -0.54      538  |   +0.55  113 |   -1.09  270 |   -0.12  164 |  ATL
 207  Max Strus                 =  -0.54      415  |   -0.38  219 |   -0.17  186 |   -6.97  267 |  LAC
 208  Donovan Mitchell          =  -0.55      771  |   +1.41   55 |   -1.96  322 |   -3.40  212 |  CLE
 209  Andre Drummond            =  -0.56      269  |   -1.24  293 |   +0.68   81 |   -0.54  170 |  NYK
 210  Sam Merrill               =  -0.56      421  |   -0.21  199 |   -0.35  205 |   -3.89  223 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Trae Young                =  -0.57      817  |   -0.30  214 |   -0.27  196 |   -5.27  240 |  WAS
 212  Micah Peavy               =  -0.57      303  |   -0.81  259 |   +0.24  142 |   -0.83  174 |  OKC
 213  Jalen Smith               =  -0.57      508  |   +0.76  100 |   -1.33  294 |   -7.97  277 |  CHI
 214  Kyle Kuzma                =  -0.58      631  |   -1.10  288 |   +0.52  106 |   -8.27  280 |  MIL
 215  Miles Bridges             =  -0.58      668  |   -0.09  187 |   -0.49  215 |   -5.38  242 |  PHX
 216  De'Anthony Melton         =  -0.59      509  |   +0.76   99 |   -1.35  297 |   -2.48  202 |  GSW
 217  Kris Dunn                 =  -0.60      565  |   -1.06  283 |   +0.46  109 |   -6.48  255 |  LAC
 218  Tyrese Proctor            =  -0.65      470  |   +0.63  106 |   -1.28  288 |   -3.78  222 |  CLE
 219  Isaiah Jackson            =  -0.67      365  |   +0.85   89 |   -1.52  306 |   -8.75  287 |  LAC
 220  Javon Small               =  -0.68      318  |   +1.50   49 |   -2.19  325 |   +1.54  136 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Marcus Sasser             =  -0.69      180  |   -0.21  200 |   -0.48  214 |   -6.94  264 |  DAL
 222  Jalen Brunson             =  -0.70      836  |   +0.04  166 |   -0.74  241 |   +1.50  137 |  NYK
 223  Naz Reid                  =  -0.72      715  |   -1.09  286 |   +0.37  121 |   -6.81  263 |  CHA
 224  Josh Okogie               =  -0.73      413  |   -2.11  328 |   +1.37   43 |   -6.79  262 |  UTA
 225  Darryn Peterson           =  -0.74      782  |   -0.63  236 |   -0.11  179 |   -6.33  254 |  UTA
 226  Moussa Diabaté            =  -0.74      586  |   -1.34  300 |   +0.59   95 |   -7.29  272 |  CHA
 227  Keaton Wagler             =  -0.75      480  |   -1.02  278 |   +0.27  138 |   -4.94  233 |  LAC
 228  Will Richard              =  -0.76      401  |   +0.12  155 |   -0.88  249 |   -3.51  214 |  GSW
 229  Ivica Zubac               =  -0.77      481  |   -0.02  178 |   -0.75  243 |   -3.01  207 |  IND
 230  Brice Sensabaugh          =  -0.77      511  |   -0.05  182 |   -0.73  237 |   -5.73  248 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Jarrett Allen             =  -0.80      589  |   +0.44  125 |   -1.23  282 |   -3.70  219 |  CLE
 232  Jamal Shead               =  -0.80      538  |   -0.06  185 |   -0.74  242 |   -1.85  192 |  TOR
 233  Bub Carrington            =  -0.81      293  |   +0.25  141 |   -1.06  265 |   -6.71  260 |  WAS
 234  Tidjane Salaün            =  -0.83      243  |   -0.53  231 |   -0.30  200 |   -8.89  288 |  CHA
 235  Jevon Carter              =  -0.84      230  |   -0.91  269 |   +0.08  159 |   -3.40  213 |  ORL
 236  Kenrich Williams          =  -0.84      527  |   -1.52  313 |   +0.68   82 |   -0.62  172 |  OKC
 237  Evan Mobley               =  -0.87      410  |   -0.73  250 |   -0.14  183 |   -5.66  247 |  CLE
 238  Ziaire Williams           =  -0.87      474  |   +1.45   51 |   -2.32  329 |   +2.97  108 |  LAL
 239  Domantas Sabonis          =  -0.88      708  |   -0.04  181 |   -0.83  246 |  -11.26  312 |  SAC
 240  Buddy Hield               =  -0.90      421  |   -0.26  206 |   -0.64  229 |   -6.25  253 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Pelle Larsson             =  -0.90      556  |   -1.28  297 |   +0.38  117 |   +0.89  145 |  MIA
 242  Mikal Bridges             =  -0.92      685  |   -1.27  296 |   +0.35  125 |   +0.95  143 |  NYK
 243  Jarace Walker             =  -0.92      343  |   -1.55  314 |   +0.63   90 |   -3.16  210 |  IND
 244  Ja Morant                 =  -0.95      252  |   +0.02  169 |   -0.97  260 |   -1.42  185 |  POR
 245  Jose Alvarado             =  -0.98      201  |   -1.05  281 |   +0.07  161 |   -5.07  235 |  NYK
 246  Zaccharie Risacher        =  -0.99      545  |   -2.39  334 |   +1.40   41 |   -3.03  208 |  DAL
 247  Bones Hyland              =  -0.99      425  |   +0.36  131 |   -1.35  298 |   +2.34  118 |  MIN
 248  Julius Randle             =  -1.00      779  |   +0.78   96 |   -1.78  315 |   -4.63  230 |  BKN
 249  Yves Missi                =  -1.01      269  |   -1.38  304 |   +0.37  119 |   -9.01  290 |  NOP
 250  Svi Mykhailiuk            =  -1.01      400  |   -0.72  248 |   -0.29  199 |   -6.25  252 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jordan McLaughlin         =  -1.03      178  |   -0.96  273 |   -0.07  173 |   -4.97  234 |  SAS
 252  Ronald Holland II         =  -1.03      326  |   -1.42  308 |   +0.38  115 |   +0.32  159 |  DET
 253  Daeqwon Plowden           =  -1.05      164  |   -0.46  224 |   -0.59  223 |  -13.72  327 |  SAC
 254  Jalen Johnson             =  -1.05      685  |   -1.25  295 |   +0.20  148 |   -1.05  179 |  ATL
 255  Walter Clayton Jr.        =  -1.06      368  |   -0.00  174 |   -1.06  267 |   -2.39  200 |  DAL
 256  Terrence Shannon Jr       =  -1.07      544  |   +0.31  138 |   -1.38  300 |   +3.13  103 |  MIN
 257  Adem Bona                 =  -1.08      250  |   -0.83  263 |   -0.25  194 |   -6.58  257 |  PHI
 258  T.J. McConnell            =  -1.10      158  |   -0.36  218 |   -0.73  238 |  -10.02  298 |  IND
 259  Dennis Schröder           =  -1.11      301  |   -1.24  294 |   +0.13  154 |   -9.60  293 |  CHA
 260  Sion James                =  -1.11      546  |   -1.66  317 |   +0.56  102 |   -7.07  268 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Draymond Green            =  -1.12      489  |   -3.03  336 |   +1.91   17 |   -4.25  227 |  GSW
 262  De'Andre Hunter           =  -1.12      722  |   -0.82  260 |   -0.30  201 |  -10.84  308 |  SAC
 263  RJ Barrett                =  -1.13      500  |   -0.88  266 |   -0.24  193 |   -3.78  221 |  TOR
 264  Jaylin Williams           =  -1.15      154  |   -0.15  191 |   -1.01  262 |   -8.75  286 |  OKC
 265  Miles McBride             =  -1.16      378  |   -0.72  249 |   -0.44  211 |   -1.06  180 |  NYK
 266  Tyler Herro               =  -1.19      735  |   +1.25   59 |   -2.44  331 |   -8.91  289 |  MIL
 267  Brayden Burries           =  -1.22      584  |   -0.32  215 |   -0.90  253 |   -9.64  294 |  MIL
 268  LJ Cryer                  =  -1.24      163  |   +0.04  167 |   -1.28  289 |  -11.11  311 |  GSW
 269  Caleb Wilson              =  -1.25      307  |   +0.06  165 |   -1.31  291 |  -11.95  317 |  CHI
 270  Tim Hardaway Jr.          =  -1.25      180  |   -0.25  205 |   -1.00  261 |   -5.83  249 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Trey Murphy III           =  -1.26      532  |   -0.04  180 |   -1.22  280 |   -7.31  273 |  NOP
 272  Mitchell Robinson         =  -1.28      326  |   -1.19  292 |   -0.08  176 |   +0.76  148 |  BOS
 273  Josh Giddey               =  -1.32      603  |   +0.97   79 |   -2.29  328 |   -9.11  291 |  CHI
 274  Bogdan Bogdanović         =  -1.33      264  |   +0.45  123 |   -1.78  314 |   -0.58  171 |  HOU
 275  Malik Monk                =  -1.33      312  |   -0.62  235 |   -0.71  236 |  -13.21  325 |  SAC
 276  Tre Johnson               =  -1.36      428  |   -0.66  240 |   -0.70  235 |   -8.29  282 |  WAS
 277  AJ Green                  =  -1.37      366  |   -0.71  247 |   -0.66  231 |  -10.22  301 |  MIL
 278  Brandon Miller            =  -1.40      629  |   -0.35  216 |   -1.05  264 |   -8.28  281 |  CHA
 279  Isaiah Stewart            =  -1.47      356  |   -1.78  321 |   +0.31  130 |   -2.06  195 |  MEM
 280  Egor Dëmin                =  -1.50      379  |   +0.37  130 |   -1.86  320 |   -6.78  261 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Jordan Poole              =  -1.50      419  |   -0.30  213 |   -1.20  277 |   -8.70  285 |  NOP
 282  Chaney Johnson            =  -1.51      238  |   -2.48  335 |   +0.98   66 |  -12.68  322 |  BKN
 283  Saddiq Bey                =  -1.53      758  |   +0.90   85 |   -2.43  330 |   -6.65  259 |  NOP
 284  Rui Hachimura             =  -1.55      601  |   -0.22  201 |   -1.33  293 |   -9.39  292 |  LAC
 285  Khris Middleton           =  -1.55      238  |   -0.21  197 |   -1.35  295 |  -11.39  314 |  WAS
 286  Jase Richardson           =  -1.57      250  |   -1.50  312 |   -0.07  172 |   -8.23  278 |  ORL
 287  Royce O'Neale             =  -1.57      350  |   -1.35  301 |   -0.22  191 |  -10.46  303 |  CHA
 288  Carter Bryant             =  -1.58      322  |   -0.24  204 |   -1.35  296 |   -1.43  186 |  SAS
 289  Jaime Jaquez Jr.          =  -1.62      633  |   -0.69  243 |   -0.93  256 |  -10.08  299 |  MIL
 290  Oso Ighodaro              =  -1.64      491  |   -1.45  310 |   -0.19  188 |   -7.44  274 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Zach LaVine               =  -1.67      527  |   -0.42  221 |   -1.25  285 |  -13.73  328 |  SAC
 292  Jared McCain              =  -1.68      681  |   -0.15  192 |   -1.53  308 |   -1.85  193 |  OKC
 293  Marvin Bagley III         =  -1.69      269  |   -0.45  223 |   -1.24  284 |  -11.95  316 |  DEN
 294  Deandre Ayton             =  -1.70      271  |   -0.82  261 |   -0.88  250 |  -11.96  318 |  WAS
 295  John Collins              =  -1.76      590  |   -1.12  290 |   -0.64  228 |   -0.40  169 |  DET
 296  Payton Pritchard          =  -1.79      679  |   -1.60  315 |   -0.19  189 |   +1.95  129 |  BOS
 297  Harrison Barnes           =  -1.86      305  |   -1.73  320 |   -0.13  182 |   -0.96  175 |  SAS
 298  Leaky Black               =  -1.88      328  |   -1.94  325 |   +0.06  162 |  -14.24  329 |  SAC
 299  Isaac Okoro               =  -1.89      571  |   -1.37  303 |   -0.51  218 |   -9.70  296 |  CHI
 300  Jaxson Hayes              =  -1.90      500  |   -2.26  332 |   +0.37  122 |  -10.73  306 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Keegan Murray             =  -1.91      510  |   -1.06  284 |   -0.85  247 |  -12.24  320 |  SAC
 302  Aaron Nesmith             =  -1.92      598  |   -1.32  299 |   -0.60  225 |   -5.22  238 |  IND
 303  Noah Clowney              =  -1.92      521  |   -0.06  184 |   -1.86  319 |   -8.48  283 |  BKN
 304  Myles Turner              =  -1.93      497  |   -1.84  323 |   -0.09  177 |  -12.56  321 |  MIL
 305  Nolan Traore              =  -1.99      312  |   +0.18  150 |   -2.17  324 |  -10.77  307 |  BKN
 306  Moritz Wagner             =  -1.99      290  |   -1.02  277 |   -0.96  259 |  -12.81  323 |  BKN
 307  Devin Booker              =  -2.01      805  |   -0.23  202 |   -1.78  316 |   -7.09  269 |  PHX
 308  Darius Acuff Jr.          =  -2.04      849  |   -0.98  274 |   -1.06  266 |  -12.02  319 |  SAC
 309  Derik Queen               =  -2.05      546  |   -0.75  252 |   -1.31  290 |   -8.68  284 |  NOP
 310  Dejounte Murray           =  -2.08      301  |   -0.27  208 |   -1.81  317 |  -11.68  315 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Quinten Post              =  -2.10      162  |   +0.11  157 |   -2.21  326 |  -10.93  309 |  MEM
 312  Nikola Vučević            =  -2.16      238  |   -1.06  282 |   -1.10  271 |  -10.71  305 |  ORL
 313  Spencer Jones             =  -2.23      195  |   -1.12  291 |   -1.11  272 |  -19.48  337 |  DEN
 314  Nate Ament                =  -2.25      423  |   +0.01  171 |   -2.27  327 |  -13.03  324 |  MIL
 315  Will Riley                =  -2.27      203  |   -1.31  298 |   -0.95  257 |  -18.48  335 |  WAS
 316  Leonard Miller            =  -2.30      189  |   -1.41  307 |   -0.89  251 |  -17.98  334 |  CHI
 317  Bennedict Mathurin        =  -2.33      189  |   -1.64  316 |   -0.69  233 |  -15.93  330 |  NOP
 318  Collin Sexton             =  -2.34      406  |   -1.11  289 |   -1.23  281 |   -3.68  218 |  LAL
 319  Yaxel Lendeborg           =  -2.38      731  |   +0.09  161 |   -2.47  332 |   -5.15  237 |  GSW
 320  Jalen Green               =  -2.43      611  |   -0.76  257 |   -1.67  309 |  -10.08  300 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  DeMar DeRozan             =  -2.46      438  |   -0.99  275 |   -1.48  303 |   -9.86  297 |  DEN
 322  Kingston Flemings         =  -2.56      442  |   -1.03  279 |   -1.53  307 |   -6.64  258 |  ATL
 323  Mario Hezonja             =  -2.58      408  |   -0.85  265 |   -1.72  312 |   -9.66  295 |  CLE
 324  Grayson Allen             =  -2.61      501  |   -0.90  268 |   -1.71  311 |  -11.26  313 |  CHA
 325  Jeremiah Fears            =  -2.67      770  |   -0.60  234 |   -2.07  323 |   -7.74  276 |  NOP
 326  Kasparas Jakučionis       =  -2.78      320  |   -1.41  306 |   -1.38  299 |  -16.30  332 |  MIL
 327  Nique Clifford            =  -2.79      246  |   -1.47  311 |   -1.32  292 |  -13.72  326 |  OKC
 328  Bilal Coulibaly           =  -2.80      565  |   -1.71  319 |   -1.09  269 |  -10.30  302 |  WAS
 329  Precious Achiuwa          =  -2.88      459  |   -1.67  318 |   -1.20  278 |  -16.67  333 |  SAC
 330  Matas Buzelis             =  -2.90      651  |   +0.10  160 |   -3.00  338 |  -11.00  310 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 10
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Andrew Wiggins            =  -2.90      574  |   +0.03  168 |   -2.93  336 |   -4.13  225 |  MIA
 332  Naji Marshall             =  -2.95      456  |   -2.14  329 |   -0.80  245 |   -8.27  279 |  DAL
 333  Lauri Markkanen           =  -2.97      276  |   -1.82  322 |   -1.15  275 |  -18.59  336 |  UTA
 334  Jamal Cain                =  -3.05      235  |   -2.26  331 |   -0.79  244 |  -16.30  331 |  ORL
 335  Darius Garland            =  -3.13      744  |   -0.18  194 |   -2.95  337 |  -10.54  304 |  LAC
 336  Luke Kornet               =  -3.55      361  |   -0.75  253 |   -2.80  334 |   -7.63  275 |  SAS
 337  Tyus Jones                =  -3.64      184  |   -1.96  326 |   -1.68  310 |  -28.56  338 |  DEN
 338  Sidy Cissoko              =  -3.72      613  |   -3.45  338 |   -0.27  197 |   -5.40  243 |  POR
```
