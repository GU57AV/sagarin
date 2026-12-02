# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-11-30. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 November 30 Monday, 294 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 133+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.6 points
per 48 minutes; pace = 95.4 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.45      616  |   +2.51    4 |   +3.94    1 |  +23.58    1 |  SAS
   2  De'Aaron Fox              =  +4.92      554  |   +1.96   23 |   +2.96    7 |  +21.95    2 |  SAS
   3  Alex Caruso               =  +4.60      306  |   +1.29   57 |   +3.31    4 |  +19.02    5 |  OKC
   4  Dylan Harper              =  +3.77      526  |   +1.98   22 |   +1.79   20 |  +18.28    6 |  SAS
   5  Luka Dončić               =  +3.67      690  |   +2.54    2 |   +1.13   48 |  +12.67   17 |  LAL
   6  Cam Spencer               =  +3.55      489  |   +2.14   15 |   +1.41   28 |  +13.89   10 |  MEM
   7  Landry Shamet             =  +3.53      554  |   +1.34   49 |   +2.19   14 |  +11.49   24 |  NYK
   8  Stephen Curry             =  +3.45      265  |   +0.19  143 |   +3.26    5 |  +12.34   20 |  GSW
   9  Jaden McDaniels           =  +3.42      707  |   +1.46   43 |   +1.95   19 |  +12.74   16 |  MIN
  10  Neemias Queta             =  +3.33      472  |   +0.58  100 |   +2.75    9 |  +15.88    8 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Jabari Smith Jr.          =  +3.32      687  |   +2.21   14 |   +1.12   51 |  +12.79   15 |  HOU
  12  Zach Edey                 =  +3.22      317  |   -0.61  236 |   +3.84    2 |  +16.33    7 |  MEM
  13  Cooper Flagg              =  +3.14      639  |   +1.11   65 |   +2.03   17 |   +7.20   68 |  DAL
  14  Austin Reaves             =  +3.11      536  |   +2.40    8 |   +0.72   80 |  +12.59   18 |  LAL
  15  Dyson Daniels             =  +3.09      604  |   -0.17  184 |   +3.26    6 |   +8.54   54 |  ATL
  16  Donovan Clingan           =  +2.97      534  |   +1.49   41 |   +1.48   26 |  +10.78   34 |  POR
  17  Walker Kessler            =  +2.82      631  |   +2.21   13 |   +0.61   85 |  +11.38   27 |  LAL
  18  Ajay Mitchell             =  +2.79      547  |   +1.39   45 |   +1.41   29 |   +7.14   69 |  OKC
  19  Kevin Durant              =  +2.75      694  |   +2.28   10 |   +0.47   99 |  +11.65   22 |  HOU
  20  Sam Hauser                =  +2.75      446  |   +1.80   28 |   +0.95   62 |  +14.03    9 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Karl-Anthony Towns        =  +2.73      620  |   +1.78   30 |   +0.95   61 |   +8.63   50 |  NYK
  22  Damian Lillard            =  +2.68      540  |   +1.32   52 |   +1.36   32 |   +9.50   40 |  POR
  23  Paul Reed                 =  +2.62      493  |   +1.47   42 |   +1.15   47 |  +10.95   30 |  DET
  24  Derrick White             =  +2.61      596  |   +1.51   40 |   +1.11   53 |  +11.47   25 |  BOS
  25  Daniss Jenkins            =  +2.57      617  |   +0.56  101 |   +2.00   18 |   +8.40   55 |  DET
  26  Paul George               =  +2.56      510  |   +1.80   29 |   +0.76   78 |  +12.82   14 |  BOS
  27  Fred VanVleet             =  +2.56      541  |   +2.02   18 |   +0.54   92 |  +13.04   12 |  HOU
  28  Daniel Gafford            =  +2.50      444  |   +2.42    7 |   +0.08  154 |   +8.75   48 |  DAL
  29  Ayo Dosunmu               =  +2.39      679  |   -0.43  210 |   +2.82    8 |  +10.89   33 |  MIN
  30  Goga Bitadze              =  +2.36      255  |   +1.57   38 |   +0.78   76 |  +10.92   32 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jamal Murray              =  +2.34      660  |   +1.89   26 |   +0.45  100 |   +7.10   71 |  DEN
  32  Kyrie Irving              =  +2.31      493  |   +1.95   24 |   +0.36  112 |   +7.10   70 |  DAL
  33  Luke Kennard              =  +2.24      300  |   +2.45    6 |   -0.20  185 |   +9.55   39 |  PHX
  34  Giannis Antetokounmpo     =  +2.23      583  |   +1.67   32 |   +0.56   91 |   +5.33   85 |  MIA
  35  Jrue Holiday              =  +2.21      561  |   +2.24   12 |   -0.03  166 |   +8.10   59 |  POR
  36  Alperen Sengun            =  +2.19      625  |   +2.09   17 |   +0.10  148 |  +11.26   28 |  HOU
  37  Corey Kispert             =  +2.16      157  |   +0.84   73 |   +1.31   35 |  +19.33    4 |  ATL
  38  LaMelo Ball               =  +2.08      542  |   -0.16  182 |   +2.23   12 |  +12.27   21 |  MIN
  39  Ausar Thompson            =  +2.03      561  |   +0.67   89 |   +1.36   33 |   +7.82   62 |  DET
  40  Christian Braun           =  +2.01      600  |   +1.35   48 |   +0.66   83 |   +7.22   67 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Ryan Dunn                 =  +1.98      286  |   +0.73   84 |   +1.25   38 |   +8.93   45 |  PHX
  42  Cameron Johnson           =  +1.98      473  |   +2.52    3 |   -0.54  222 |   +7.66   64 |  DEN
  43  Klay Thompson             =  +1.97      442  |   +2.25   11 |   -0.28  190 |   +6.56   77 |  MIA
  44  Cedric Coward             =  +1.97      576  |   +2.13   16 |   -0.17  182 |   +9.42   41 |  MEM
  45  Jayson Tatum              =  +1.96      654  |   +0.34  124 |   +1.62   23 |   +8.80   47 |  BOS
  46  Jonathan Kuminga          =  +1.95      627  |   +0.73   83 |   +1.21   42 |  +10.94   31 |  MIN
  47  Deni Avdija               =  +1.93      577  |   +2.00   20 |   -0.08  171 |   +8.63   49 |  POR
  48  Allen Graves              =  +1.88      343  |   +1.57   36 |   +0.31  119 |   +8.24   58 |  TOR
  49  Joel Embiid               =  +1.77      476  |   +0.29  130 |   +1.48   25 |   +6.97   74 |  PHI
  50  Anthony Edwards           =  +1.75      135  |   +0.65   91 |   +1.10   54 |  +20.56    3 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Jordan Goodwin            =  +1.75      310  |   +1.66   33 |   +0.09  151 |   +8.27   56 |  PHX
  52  Joan Beringer             =  +1.73      357  |   +1.89   25 |   -0.17  181 |  +10.35   35 |  MIN
  53  Patrick Williams          =  +1.68      245  |   +0.45  111 |   +1.23   41 |   +6.68   76 |  CHI
  54  Marcus Smart              =  +1.63      321  |   +0.25  137 |   +1.38   31 |  +12.84   13 |  HOU
  55  Collin Gillespie          =  +1.62      477  |   +0.48  106 |   +1.15   46 |   +4.68   95 |  PHX
  56  Josh Green                =  +1.61      394  |   +0.80   79 |   +0.82   74 |   -0.55  160 |  UTA
  57  Stephon Castle            =  +1.49      675  |   +0.99   69 |   +0.51   96 |  +12.45   19 |  SAS
  58  Taylor Hendricks          =  +1.48      272  |   +1.86   27 |   -0.39  207 |  +11.18   29 |  MEM
  59  Keldon Johnson            =  +1.40      527  |   +0.28  132 |   +1.12   50 |   +9.93   36 |  SAS
  60  Trey Lyles                =  +1.34      406  |   +1.24   61 |   +0.10  147 |   +9.58   38 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Toumani Camara            =  +1.34      603  |   +0.80   77 |   +0.53   93 |   +7.42   66 |  POR
  62  VJ Edgecombe              =  +1.30      682  |   +0.95   71 |   +0.35  114 |   +4.05   97 |  PHI
  63  Alijah Martin             =  +1.29      208  |   +0.00  162 |   +1.29   36 |   +7.85   61 |  TOR
  64  Jerami Grant              =  +1.28      332  |   +1.51   39 |   -0.24  188 |   +9.68   37 |  MEM
  65  Georges Niang             =  +1.26      363  |   -0.23  187 |   +1.49   24 |   +3.76  103 |  GSW
  66  Jaylen Wells              =  +1.25      553  |   -0.79  247 |   +2.04   16 |   +7.57   65 |  MEM
  67  Sam Merrill               =  +1.23      325  |   +0.59   98 |   +0.64   84 |   +3.82  102 |  CLE
  68  Trendon Watford           =  +1.22      171  |   -0.82  253 |   +2.04   15 |   +4.03   98 |  NOP
  69  Onyeka Okongwu            =  +1.20      585  |   +0.84   74 |   +0.36  111 |   +4.83   91 |  ATL
  70  Jaylen Clark              =  +1.18      163  |   +0.31  128 |   +0.87   69 |  +13.57   11 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Duncan Robinson           =  +1.17      388  |   +1.20   62 |   -0.04  167 |   +7.75   63 |  DET
  72  Herbert Jones             =  +1.16      535  |   -1.55  305 |   +2.71   10 |   -1.13  171 |  NOP
  73  Gary Payton II            =  +1.11      254  |   +0.02  159 |   +1.09   55 |   +5.08   88 |  GSW
  74  Andrew Nembhard           =  +1.10      527  |   +1.26   59 |   -0.16  177 |   -0.05  152 |  IND
  75  Franz Wagner              =  +1.07      688  |   +1.44   44 |   -0.36  203 |   +0.86  140 |  ORL
  76  Jaylon Tyson              =  +1.05      257  |   +1.26   58 |   -0.21  186 |   +3.69  105 |  CLE
  77  Tyrese Proctor            =  +1.04      383  |   +2.01   19 |   -0.97  258 |   +2.68  117 |  CLE
  78  Zion Williamson           =  +1.01      628  |   +2.00   21 |   -0.99  261 |   -1.70  181 |  NOP
  79  Zuby Ejiofor              =  +1.01      171  |   -0.16  183 |   +1.16   43 |  +11.40   26 |  ATL
  80  Devin Vassell             =  +0.99      617  |   -0.30  195 |   +1.29   37 |  +11.63   23 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Quentin Grimes            =  +0.97      538  |   -0.34  197 |   +1.31   34 |   +8.05   60 |  LAL
  82  Gradey Dick               =  +0.97      244  |   +0.17  146 |   +0.80   75 |   +2.95  114 |  LAC
  83  Brook Lopez               =  +0.96      464  |   -0.70  242 |   +1.66   22 |   -2.04  186 |  LAC
  84  Sandro Mamukelashvili     =  +0.91      463  |   +1.33   51 |   -0.41  209 |   +7.09   72 |  LAL
  85  Isaiah Joe                =  +0.89      222  |   +0.64   94 |   +0.25  124 |   +9.31   43 |  DET
  86  Noa Essengue              =  +0.88      221  |   +0.79   80 |   +0.10  149 |   +2.35  124 |  CHI
  87  Nic Claxton               =  +0.87      194  |   +0.01  161 |   +0.86   70 |   +5.96   80 |  CHI
  88  Emanuel Sharp             =  +0.87      345  |   +0.09  153 |   +0.78   77 |   -3.53  203 |  SAC
  89  Matisse Thybulle          =  +0.86      514  |   +0.41  118 |   +0.44  101 |   +8.59   52 |  LAL
  90  Reed Sheppard             =  +0.82      351  |   +1.06   68 |   -0.24  187 |   +9.21   44 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Aaron Wiggins             =  +0.82      484  |   -0.15  181 |   +0.97   59 |   +4.28   96 |  ATL
  92  Kris Murray               =  +0.80      259  |   -1.53  304 |   +2.33   11 |   +9.40   42 |  MEM
  93  Jalen Slawson             =  +0.79      264  |   +0.26  134 |   +0.53   94 |   +2.00  128 |  IND
  94  Thomas Bryant             =  +0.78      200  |   +0.80   78 |   -0.02  165 |   +4.86   90 |  CLE
  95  Aaron Gordon              =  +0.73      525  |   +0.55  102 |   +0.18  129 |   +5.23   86 |  DEN
  96  Bobby Portis Jr.          =  +0.71      366  |   +0.11  151 |   +0.60   86 |   +2.52  120 |  MIA
  97  Charles Bassey            =  +0.69      302  |   -0.34  198 |   +1.03   57 |   +0.43  148 |  GSW
  98  Jordan Hawkins            =  +0.68      136  |   +0.26  133 |   +0.42  104 |   +4.81   93 |  CHI
  99  Javonte Green             =  +0.68      394  |   -0.02  165 |   +0.70   81 |   +6.00   79 |  DET
 100  Robert Williams III       =  +0.66      265  |   +1.60   35 |   -0.94  253 |   +5.06   89 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Jakob Poeltl              =  +0.66      425  |   +0.64   95 |   +0.02  161 |   +2.74  116 |  TOR
 102  Tyler Kolek               =  +0.65      223  |   +0.51  105 |   +0.15  134 |   +8.25   57 |  NYK
 103  Olivier-Maxence Prosper   =  +0.65      190  |   +0.54  103 |   +0.11  145 |   +8.56   53 |  MEM
 104  Kobe Sanders              =  +0.63      355  |   +0.60   97 |   +0.03  160 |   -1.18  173 |  LAC
 105  Isaiah Hartenstein        =  +0.62      552  |   +1.17   63 |   -0.55  223 |   +1.99  129 |  OKC
 106  Brandin Podziemski        =  +0.62      587  |   +0.06  156 |   +0.57   90 |   -1.10  170 |  GSW
 107  LeBron James              =  +0.61      516  |   +0.43  116 |   +0.18  130 |   +3.02  113 |  PHI
 108  Gui Santos                =  +0.60      318  |   +2.49    5 |   -1.89  312 |   +0.21  151 |  GSW
 109  Nickeil Alexander-Walker  =  +0.60      596  |   +0.01  160 |   +0.59   89 |   +3.30  108 |  ATL
 110  Josh Dix                  =  +0.56      173  |   +0.26  135 |   +0.30  120 |   +3.64  107 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Nikola Jokić              =  +0.55      701  |   +0.41  119 |   +0.14  137 |   +3.72  104 |  DEN
 112  Shai Gilgeous-Alexander   =  +0.54      682  |   +1.61   34 |   -1.07  273 |   +2.07  127 |  OKC
 113  Ty Jerome                 =  +0.53      472  |   +0.69   86 |   -0.16  178 |   +5.52   82 |  MEM
 114  Mo Bamba                  =  +0.52      327  |   +0.20  142 |   +0.32  116 |   -2.63  193 |  UTA
 115  Santi Aldama              =  +0.49      148  |   +0.44  114 |   +0.06  157 |   +5.75   81 |  DAL
 116  Ryan Conwell              =  +0.48      317  |   +0.35  120 |   +0.13  139 |   +2.94  115 |  MIA
 117  Davion Mitchell           =  +0.43      680  |   +1.33   50 |   -0.90  250 |   +1.53  133 |  MIA
 118  Rudy Gobert               =  +0.43      591  |   -1.77  314 |   +2.20   13 |   +8.60   51 |  MIN
 119  Braden Smith              =  +0.39      198  |   -0.53  224 |   +0.92   64 |   -1.79  182 |  IND
 120  Kenrich Williams          =  +0.39      453  |   -0.70  241 |   +1.09   56 |   +2.12  126 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Luka Garza                =  +0.38      276  |   +0.46  108 |   -0.08  172 |   +5.45   83 |  BOS
 122  Aday Mara                 =  +0.38      359  |   +0.21  141 |   +0.17  131 |   +2.50  121 |  OKC
 123  Ronald Holland II         =  +0.38      280  |   -0.45  214 |   +0.83   72 |   +6.07   78 |  DET
 124  Julian Champagnie         =  +0.38      611  |   +1.25   60 |   -0.87  248 |   +8.88   46 |  SAS
 125  Bennett Stirtz            =  +0.34      413  |   -0.02  166 |   +0.36  113 |   +1.72  132 |  OKC
 126  Tari Eason                =  +0.32      497  |   -0.58  231 |   +0.90   65 |   +6.99   73 |  HOU
 127  Tristan da Silva          =  +0.28      503  |   +0.72   85 |   -0.45  211 |   -0.91  167 |  ORL
 128  Anthony Davis             =  +0.25      619  |   +0.82   75 |   -0.57  225 |   -2.91  195 |  WAS
 129  Donovan Mitchell          =  +0.24      633  |   +1.73   31 |   -1.49  300 |   -0.42  158 |  CLE
 130  Jaylen Brown              =  +0.23      532  |   -0.61  235 |   +0.84   71 |   +2.61  118 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Ryan Rollins              =  +0.21      502  |   -0.61  234 |   +0.82   73 |   -5.57  229 |  MIL
 132  Egor Dëmin                =  +0.20      324  |   +1.35   47 |   -1.15  279 |   -2.27  189 |  BKN
 133  Zaccharie Risacher        =  +0.20      485  |   -1.25  290 |   +1.45   27 |   +0.42  149 |  DAL
 134  Immanuel Quickley         =  +0.20      552  |   -0.10  171 |   +0.30  121 |   +0.41  150 |  TOR
 135  Pelle Larsson             =  +0.18      458  |   -0.98  273 |   +1.16   45 |   +1.84  130 |  MIA
 136  Bam Adebayo               =  +0.14      632  |   +1.31   54 |   -1.17  281 |   +1.11  136 |  MIA
 137  Craig Porter Jr.          =  +0.14      153  |   -0.36  199 |   +0.50   97 |   +0.62  146 |  CLE
 138  Collin Murray-Boyles      =  +0.13      406  |   +0.67   88 |   -0.54  221 |   -0.14  155 |  TOR
 139  Al Horford                =  +0.13      287  |   -3.59  328 |   +3.72    3 |   -1.83  183 |  GSW
 140  Brandon Williams          =  +0.10      202  |   +2.80    1 |   -2.70  324 |   -0.49  159 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Desmond Bane              =  +0.08      619  |   +0.42  117 |   -0.33  198 |   -0.57  161 |  ORL
 142  Josh Hart                 =  +0.08      498  |   -1.33  294 |   +1.40   30 |   +2.39  122 |  NYK
 143  GG Jackson                =  +0.07      180  |   +2.38    9 |   -2.31  319 |   +6.71   75 |  MEM
 144  Terrence Shannon Jr       =  +0.05      425  |   +0.67   90 |   -0.62  230 |   +5.15   87 |  MIN
 145  Jose Alvarado             =  +0.04      159  |   -0.55  227 |   +0.59   88 |   +1.32  135 |  NYK
 146  Scoot Henderson           =  +0.01      483  |   -1.24  288 |   +1.24   39 |   +3.90  100 |  POR
 147  OG Anunoby                =  +0.00      542  |   -0.11  173 |   +0.12  142 |   +3.30  109 |  NYK
 148  Miles McBride             =  -0.01      293  |   +0.15  149 |   -0.16  180 |   +3.26  110 |  NYK
 149  Cade Cunningham           =  -0.02      524  |   +0.62   96 |   -0.64  232 |   +2.36  123 |  DET
 150  Evan Mobley               =  -0.03      385  |   -0.25  192 |   +0.22  126 |   -1.56  179 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Christian Anderson        =  -0.04      288  |   -0.15  180 |   +0.10  146 |   -4.77  216 |  CHA
 152  Larry Nance Jr.           =  -0.05      234  |   -0.93  268 |   +0.88   67 |   -1.55  178 |  IND
 153  Anfernee Simons           =  -0.07      463  |   -0.07  168 |   +0.01  162 |   +0.89  139 |  PHI
 154  Josh Okogie               =  -0.08      361  |   -1.25  289 |   +1.16   44 |   -5.87  236 |  UTA
 155  Kyle Filipowski           =  -0.08      146  |   -0.23  186 |   +0.14  135 |   -3.74  207 |  UTA
 156  Jalen Brunson             =  -0.09      688  |   +0.24  138 |   -0.33  200 |   +2.54  119 |  NYK
 157  Ryan Kalkbrenner          =  -0.10      325  |   +1.30   55 |   -1.40  294 |   -4.66  215 |  CHA
 158  Keyonte George            =  -0.11      672  |   -0.48  217 |   +0.37  109 |   -6.38  241 |  UTA
 159  Caleb Martin              =  -0.11      330  |   +0.78   81 |   -0.90  249 |   +2.12  125 |  DAL
 160  Tre Jones                 =  -0.12      385  |   -1.23  287 |   +1.12   49 |   -2.94  196 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Anthony Black             =  -0.12      479  |   +0.23  139 |   -0.34  201 |   -1.01  168 |  ORL
 162  Baylor Scheierman         =  -0.14      393  |   -1.38  297 |   +1.24   40 |   +3.84  101 |  BOS
 163  AJ Dybantsa               =  -0.14      584  |   +0.04  157 |   -0.18  183 |   -5.48  226 |  WAS
 164  Obi Toppin                =  -0.15      347  |   +0.35  123 |   -0.50  215 |   -2.33  191 |  IND
 165  Kentavious Caldwell-Pope  =  -0.16      496  |   +1.29   56 |   -1.45  298 |   +0.70  145 |  PHI
 166  Scottie Barnes            =  -0.17      486  |   -0.24  188 |   +0.06  155 |   -0.39  157 |  TOR
 167  Kel'el Ware               =  -0.18      445  |   +0.31  129 |   -0.49  214 |   -6.97  251 |  MIL
 168  Meleek Thomas             =  -0.20      391  |   +1.57   37 |   -1.77  308 |   -0.80  165 |  CLE
 169  Ace Bailey                =  -0.21      635  |   -0.38  202 |   +0.17  132 |   -6.83  249 |  UTA
 170  Jake LaRavia              =  -0.21      525  |   -1.11  281 |   +0.89   66 |   +4.81   92 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Hugo González             =  -0.21      304  |   -1.33  295 |   +1.11   52 |   +4.03   99 |  BOS
 172  Pascal Siakam             =  -0.24      606  |   -0.62  237 |   +0.38  107 |   -3.11  197 |  IND
 173  Isaiah Collier            =  -0.24      249  |   -1.22  285 |   +0.98   58 |   -5.49  227 |  UTA
 174  Ousmane Dieng             =  -0.27      182  |   +0.02  158 |   -0.29  192 |   -6.92  250 |  MIL
 175  Jamison Battle            =  -0.29      357  |   +0.11  152 |   -0.39  208 |   -0.06  153 |  TOR
 176  Jarred Vanderbilt         =  -0.30      178  |   -0.81  250 |   +0.51   95 |   +1.00  137 |  LAL
 177  Day'Ron Sharpe            =  -0.31      491  |   +1.07   66 |   -1.37  293 |   -5.64  230 |  BKN
 178  Andre Drummond            =  -0.32      246  |   -0.47  216 |   +0.15  133 |   +0.96  138 |  NYK
 179  Micah Peavy               =  -0.33      275  |   -0.42  209 |   +0.09  150 |   -0.87  166 |  OKC
 180  Wendell Carter Jr.        =  -0.34      616  |   -0.74  245 |   +0.40  106 |   -2.04  187 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Jevon Carter              =  -0.36      223  |   -0.80  248 |   +0.44  102 |   -1.21  175 |  ORL
 182  Svi Mykhailiuk            =  -0.36      400  |   -0.49  220 |   +0.13  140 |   -5.03  219 |  UTA
 183  Peyton Watson             =  -0.36      442  |   -1.12  282 |   +0.76   79 |   -1.86  184 |  CLE
 184  Norman Powell             =  -0.37      384  |   -0.41  206 |   +0.04  159 |   -7.17  252 |  CHI
 185  Will Richard              =  -0.39      362  |   +0.07  155 |   -0.46  212 |   -3.47  202 |  GSW
 186  Yves Missi                =  -0.40      224  |   -0.81  252 |   +0.42  105 |   -6.05  237 |  NOP
 187  Jalen Smith               =  -0.40      409  |   +0.81   76 |   -1.22  282 |   -7.46  256 |  CHI
 188  James Harden              =  -0.41      643  |   -0.04  167 |   -0.36  204 |   -1.98  185 |  CLE
 189  Keon Ellis                =  -0.43      370  |   -0.51  222 |   +0.08  153 |   -5.39  223 |  BKN
 190  Buddy Hield               =  -0.43      336  |   +0.17  145 |   -0.61  228 |   -4.50  213 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Max Strus                 =  -0.44      312  |   -0.11  174 |   -0.33  197 |   -6.67  246 |  LAC
 192  Tidjane Salaün            =  -0.44      227  |   -0.09  170 |   -0.35  202 |   -7.37  255 |  CHA
 193  Dillon Brooks             =  -0.45      554  |   +0.28  131 |   -0.73  236 |   -5.79  235 |  PHX
 194  Kyle Kuzma                =  -0.45      559  |   -0.59  232 |   +0.14  136 |   -8.18  266 |  MIL
 195  Jabari Walker             =  -0.45      264  |   -0.44  212 |   -0.01  164 |   -1.21  174 |  PHI
 196  Ja'Kobe Walter            =  -0.46      599  |   +0.97   70 |   -1.43  297 |   -1.47  177 |  TOR
 197  Draymond Green            =  -0.47      439  |   -2.23  323 |   +1.76   21 |   -3.71  206 |  GSW
 198  Marcus Sasser             =  -0.47      180  |   -0.01  164 |   -0.47  213 |   -4.84  217 |  DAL
 199  Karlo Matković            =  -0.48      320  |   -0.59  233 |   +0.11  144 |   -5.54  228 |  NOP
 200  Jay Huff                  =  -0.49      241  |   -0.81  251 |   +0.32  118 |   -3.65  205 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Zach Collins              =  -0.51      145  |   -0.57  230 |   +0.06  156 |   -8.74  275 |  CHI
 202  Trevon Brazile            =  -0.52      324  |   -0.84  256 |   +0.32  117 |   -3.24  200 |  DEN
 203  Derrick Jones Jr.         =  -0.53      500  |   -1.23  286 |   +0.70   82 |   -8.03  263 |  LAC
 204  Alex Sarr                 =  -0.54      528  |   -0.48  218 |   -0.05  168 |   -5.19  222 |  WAS
 205  Max Christie              =  -0.56      299  |   -0.27  194 |   -0.29  191 |   -2.30  190 |  DAL
 206  Jarace Walker             =  -0.58      335  |   -1.01  277 |   +0.43  103 |   -3.20  198 |  IND
 207  Tyrese Maxey              =  -0.58      705  |   -0.00  163 |   -0.58  226 |   +0.77  143 |  PHI
 208  Dylan Cardwell            =  -0.60      201  |   -0.97  272 |   +0.37  108 |   -9.54  281 |  SAC
 209  Cameron Boozer            =  -0.60      492  |   +1.13   64 |   -1.73  307 |   +4.71   94 |  MEM
 210  Jalen Johnson             =  -0.63      543  |   -0.86  262 |   +0.23  125 |   +0.77  144 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Kyshawn George            =  -0.63      711  |   +0.45  110 |   -1.08  274 |   -5.05  220 |  WAS
 212  Bogdan Bogdanović         =  -0.64      242  |   +0.94   72 |   -1.58  305 |   +1.80  131 |  HOU
 213  De'Anthony Melton         =  -0.64      463  |   +0.15  150 |   -0.79  240 |   -3.53  204 |  GSW
 214  Amen Thompson             =  -0.65      652  |   +0.65   92 |   -1.30  288 |   +5.42   84 |  HOU
 215  Jordan McLaughlin         =  -0.66      155  |   -0.78  246 |   +0.12  141 |   -3.21  199 |  SAS
 216  Brandon Miller            =  -0.68      533  |   -0.08  169 |   -0.60  227 |   -6.71  247 |  CHA
 217  Coby White                =  -0.68      277  |   +0.33  126 |   -1.01  264 |   -8.34  269 |  CHA
 218  Harrison Barnes           =  -0.69      281  |   -0.98  274 |   +0.29  122 |   +3.19  111 |  SAS
 219  Khaman Maluach            =  -0.70      355  |   +0.45  113 |   -1.15  277 |   -3.97  209 |  PHX
 220  CJ McCollum               =  -0.70      369  |   -0.39  205 |   -0.31  194 |   +1.36  134 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Bub Carrington            =  -0.72      293  |   +0.25  136 |   -0.98  259 |   -6.35  240 |  WAS
 222  Jarrett Allen             =  -0.74      469  |   +0.31  127 |   -1.05  269 |   -2.55  192 |  CLE
 223  Ziaire Williams           =  -0.74      402  |   +1.38   46 |   -2.12  315 |   +3.66  106 |  LAL
 224  Trey Murphy III           =  -0.74      428  |   +0.58   99 |   -1.32  289 |   -6.55  245 |  NOP
 225  Danny Wolf                =  -0.75      345  |   +0.35  121 |   -1.10  275 |   -7.80  259 |  BKN
 226  RJ Barrett                =  -0.75      477  |   -0.44  211 |   -0.31  196 |   -3.35  201 |  TOR
 227  Adem Bona                 =  -0.76      187  |   -0.89  265 |   +0.14  138 |   -6.20  238 |  PHI
 228  Miles Bridges             =  -0.76      556  |   -0.51  221 |   -0.25  189 |   -5.68  232 |  PHX
 229  Rui Hachimura             =  -0.77      515  |   +0.16  147 |   -0.93  252 |   -8.59  273 |  LAC
 230  Keaton Wagler             =  -0.77      403  |   -0.71  243 |   -0.06  170 |   -4.99  218 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Jalen Suggs               =  -0.79      323  |   -0.99  275 |   +0.19  128 |   -3.80  208 |  ORL
 232  Michael Porter Jr.        =  -0.80      630  |   +0.35  122 |   -1.15  278 |   -6.46  243 |  BKN
 233  P.J. Washington           =  -0.81      534  |   -0.24  191 |   -0.57  224 |   -1.62  180 |  DAL
 234  Quenton Jackson           =  -0.84      410  |   -1.21  283 |   +0.36  110 |   -4.19  211 |  IND
 235  Payton Pritchard          =  -0.85      587  |   -0.90  266 |   +0.05  158 |   +3.06  112 |  BOS
 236  Jamal Shead               =  -0.86      435  |   -0.41  208 |   -0.44  210 |   -2.14  188 |  TOR
 237  Oso Ighodaro              =  -0.87      408  |   -0.67  239 |   -0.20  184 |   -5.73  233 |  PHX
 238  Kingston Flemings         =  -0.87      340  |   -0.37  201 |   -0.50  216 |   -1.45  176 |  ATL
 239  Dean Wade                 =  -0.87      401  |   +0.68   87 |   -1.55  304 |   -1.14  172 |  PHI
 240  Noah Clowney              =  -0.92      436  |   +0.34  125 |   -1.26  286 |   -8.00  262 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Kevin Huerter             =  -0.97      514  |   -1.91  319 |   +0.94   63 |   +0.84  141 |  DET
 242  Sion James                =  -0.98      505  |   -1.57  307 |   +0.59   87 |   -7.24  254 |  CHA
 243  Luguentz Dort             =  -0.98      478  |   -0.12  176 |   -0.86  247 |   -0.75  164 |  ATL
 244  Bones Hyland              =  -1.01      325  |   +0.47  107 |   -1.48  299 |   +0.79  142 |  MIN
 245  Jaylin Williams           =  -1.03      154  |   -0.24  190 |   -0.79  242 |   -7.91  261 |  OKC
 246  Dennis Schröder           =  -1.06      270  |   -1.00  276 |   -0.06  169 |   -9.26  278 |  CHA
 247  Jordan Poole              =  -1.09      362  |   -0.11  172 |   -0.98  260 |   -8.23  268 |  NOP
 248  Isaiah Jackson            =  -1.13      301  |   +0.65   93 |   -1.78  309 |  -11.45  296 |  LAC
 249  Jaime Jaquez Jr.          =  -1.18      555  |   -0.54  226 |   -0.65  233 |   -9.45  280 |  MIL
 250  Kris Dunn                 =  -1.20      477  |   -1.09  280 |   -0.11  173 |   -8.22  267 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Will Riley                =  -1.20      145  |   -0.38  203 |   -0.83  245 |  -15.98  323 |  WAS
 252  De'Andre Hunter           =  -1.21      613  |   -0.14  177 |   -1.07  271 |  -11.18  293 |  SAC
 253  Jordan Walsh              =  -1.22      274  |   -1.56  306 |   +0.34  115 |   +0.61  147 |  BOS
 254  Trae Young                =  -1.24      719  |   -0.87  264 |   -0.37  205 |   -6.47  244 |  WAS
 255  Kelly Oubre Jr.           =  -1.24      450  |   -0.12  175 |   -1.13  276 |   -5.43  225 |  IND
 256  Leaky Black               =  -1.26      275  |   -0.96  270 |   -0.30  193 |  -12.68  308 |  SAC
 257  LJ Cryer                  =  -1.26      160  |   +0.09  154 |   -1.35  291 |  -11.26  294 |  GSW
 258  Javon Small               =  -1.28      268  |   +1.32   53 |   -2.60  322 |   -0.74  163 |  MEM
 259  Tyler Herro               =  -1.30      632  |   +0.54  104 |   -1.83  311 |   -9.68  283 |  MIL
 260  Mikal Bridges             =  -1.31      549  |   -1.58  308 |   +0.27  123 |   -0.08  154 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Morez Johnson Jr.         =  -1.31      345  |   -1.80  316 |   +0.49   98 |   -5.66  231 |  DAL
 262  Deandre Ayton             =  -1.32      261  |   -0.49  219 |   -0.83  246 |  -10.83  290 |  WAS
 263  Marvin Bagley III         =  -1.33      236  |   -0.32  196 |   -1.01  266 |  -11.48  297 |  DEN
 264  Tim Hardaway Jr.          =  -1.34      180  |   -0.27  193 |   -1.07  270 |   -7.18  253 |  MIA
 265  Zach LaVine               =  -1.34      527  |   -0.68  240 |   -0.66  234 |  -12.51  307 |  SAC
 266  Ivica Zubac               =  -1.34      376  |   -0.54  225 |   -0.80  243 |   -7.66  257 |  IND
 267  AJ Green                  =  -1.35      314  |   -0.83  255 |   -0.52  218 |  -11.66  300 |  MIL
 268  Isaiah Stewart            =  -1.36      274  |   -0.82  254 |   -0.53  219 |   -0.28  156 |  MEM
 269  John Collins              =  -1.39      515  |   -1.27  292 |   -0.13  175 |   -0.65  162 |  DET
 270  Devin Booker              =  -1.41      660  |   -0.15  178 |   -1.26  287 |   -6.42  242 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Chaney Johnson            =  -1.42      238  |   -2.30  325 |   +0.87   68 |  -13.01  311 |  BKN
 272  Malik Monk                =  -1.43      300  |   -0.92  267 |   -0.52  217 |  -13.48  313 |  SAC
 273  Jock Landale              =  -1.45      139  |   -0.84  259 |   -0.61  229 |  -11.76  301 |  ATL
 274  Naji Marshall             =  -1.48      413  |   -1.59  309 |   +0.11  143 |   -5.16  221 |  DAL
 275  Naz Reid                  =  -1.53      607  |   -1.52  303 |   -0.00  163 |   -8.44  272 |  CHA
 276  Julius Randle             =  -1.54      669  |   +0.44  115 |   -1.98  313 |   -8.07  264 |  BKN
 277  Bilal Coulibaly           =  -1.56      499  |   -1.64  312 |   +0.09  152 |   -7.81  260 |  WAS
 278  Derik Queen               =  -1.56      487  |   -0.80  249 |   -0.75  239 |   -8.42  271 |  NOP
 279  Domantas Sabonis          =  -1.59      616  |   -0.22  185 |   -1.36  292 |  -12.49  306 |  SAC
 280  Walter Clayton Jr.        =  -1.59      347  |   -0.55  228 |   -1.04  268 |   -4.46  212 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Isaac Okoro               =  -1.59      473  |   -0.96  269 |   -0.64  231 |   -9.39  279 |  CHI
 282  Brice Sensabaugh          =  -1.60      391  |   -0.65  238 |   -0.95  255 |   -9.72  284 |  UTA
 283  Jase Richardson           =  -1.62      249  |   -1.46  299 |   -0.16  179 |   -8.72  274 |  ORL
 284  Brayden Burries           =  -1.63      517  |   -0.84  258 |   -0.79  241 |  -11.38  295 |  MIL
 285  Nolan Traore              =  -1.63      312  |   +0.17  144 |   -1.80  310 |  -10.99  291 |  BKN
 286  Precious Achiuwa          =  -1.68      402  |   -1.36  296 |   -0.31  195 |  -14.32  316 |  SAC
 287  Moussa Diabaté            =  -1.69      488  |   -2.66  327 |   +0.96   60 |   -9.91  285 |  CHA
 288  Matas Buzelis             =  -1.70      542  |   +1.06   67 |   -2.76  325 |   -9.06  277 |  CHI
 289  Saddiq Bey                =  -1.72      667  |   +0.45  109 |   -2.16  317 |   -7.69  258 |  NOP
 290  Jared McCain              =  -1.77      587  |   -0.96  271 |   -0.81  244 |   -2.86  194 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Darius Acuff Jr.          =  -1.77      737  |   -0.37  200 |   -1.40  296 |  -11.89  304 |  SAC
 292  Nikola Vučević            =  -1.79      205  |   -0.84  260 |   -0.94  254 |  -10.19  287 |  ORL
 293  Caleb Wilson              =  -1.82      307  |   -0.41  207 |   -1.40  295 |  -13.14  312 |  CHI
 294  Dejounte Murray           =  -1.82      283  |   -0.15  179 |   -1.67  306 |  -10.77  289 |  NOP
 295  Moritz Wagner             =  -1.83      290  |   -0.87  263 |   -0.96  257 |  -12.76  309 |  BKN
 296  Darryn Peterson           =  -1.83      641  |   -0.84  261 |   -0.99  262 |  -10.04  286 |  UTA
 297  Aaron Nesmith             =  -1.85      469  |   -1.74  313 |   -0.11  174 |   -8.11  265 |  IND
 298  Royce O'Neale             =  -1.86      350  |   -1.52  302 |   -0.33  199 |  -11.58  299 |  CHA
 299  Carter Bryant             =  -1.89      265  |   -0.55  229 |   -1.34  290 |   -4.64  214 |  SAS
 300  Quinten Post              =  -1.91      159  |   +0.15  148 |   -2.06  314 |   -8.75  276 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Josh Giddey               =  -1.91      514  |   +0.74   82 |   -2.65  323 |  -10.25  288 |  CHI
 302  Nate Ament                =  -1.93      372  |   +0.45  112 |   -2.37  321 |  -13.50  314 |  MIL
 303  Khris Middleton           =  -1.99      207  |   -0.46  215 |   -1.53  302 |  -15.92  322 |  WAS
 304  Mario Hezonja             =  -2.00      367  |   -0.45  213 |   -1.55  303 |   -6.30  239 |  CLE
 305  Keegan Murray             =  -2.02      406  |   -1.01  278 |   -1.01  265 |  -13.92  315 |  SAC
 306  Bennedict Mathurin        =  -2.04      189  |   -1.51  301 |   -0.54  220 |  -15.04  318 |  NOP
 307  Sidy Cissoko              =  -2.14      512  |   -2.34  326 |   +0.21  127 |   -1.10  169 |  POR
 308  Mitchell Robinson         =  -2.21      265  |   -1.46  300 |   -0.75  238 |   -5.42  224 |  BOS
 309  Spencer Jones             =  -2.29      195  |   -1.06  279 |   -1.23  284 |  -18.79  325 |  DEN
 310  Tre Johnson               =  -2.33      369  |   -1.30  293 |   -1.03  267 |  -11.79  302 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Lauri Markkanen           =  -2.33      247  |   -1.26  291 |   -1.07  272 |  -17.77  324 |  UTA
 312  Myles Turner              =  -2.33      497  |   -1.96  320 |   -0.37  206 |  -12.77  310 |  MIL
 313  Collin Sexton             =  -2.37      363  |   -1.22  284 |   -1.15  280 |   -4.12  210 |  LAL
 314  Jaxson Hayes              =  -2.38      395  |   -2.25  324 |   -0.13  176 |  -14.88  317 |  UTA
 315  Grayson Allen             =  -2.50      405  |   -1.79  315 |   -0.71  235 |  -11.87  303 |  CHA
 316  Kasparas Jakučionis       =  -2.57      316  |   -1.61  311 |   -0.95  256 |  -15.18  319 |  MIL
 317  DeMar DeRozan             =  -2.65      375  |   -1.39  298 |   -1.25  285 |  -11.48  298 |  DEN
 318  Jalen Green               =  -2.66      517  |   -0.52  223 |   -2.14  316 |  -11.17  292 |  PHX
 319  Andrew Wiggins            =  -2.69      490  |   +0.21  140 |   -2.90  326 |   -5.76  234 |  MIA
 320  Mikel Brown Jr.           =  -2.74      386  |   -1.82  318 |   -0.92  251 |  -15.20  320 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Jamal Cain                =  -2.81      234  |   -2.07  322 |   -0.74  237 |  -15.52  321 |  ORL
 322  Leonard Miller            =  -2.83      168  |   -1.60  310 |   -1.23  283 |  -23.02  327 |  CHI
 323  Luke Kornet               =  -2.92      336  |   -0.73  244 |   -2.19  318 |   -6.74  248 |  SAS
 324  Tyus Jones                =  -3.01      180  |   -2.00  321 |   -1.01  263 |  -25.51  328 |  DEN
 325  Jeremiah Fears            =  -3.17      687  |   -0.84  257 |   -2.33  320 |   -9.61  282 |  NOP
 326  Yaxel Lendeborg           =  -3.31      638  |   -0.24  189 |   -3.07  327 |   -8.42  270 |  GSW
 327  Nique Clifford            =  -3.32      227  |   -1.81  317 |   -1.51  301 |  -19.06  326 |  OKC
 328  Darius Garland            =  -3.50      625  |   -0.38  204 |   -3.12  328 |  -12.16  305 |  LAC
```
