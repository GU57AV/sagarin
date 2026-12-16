# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-14. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 14 Monday, 379 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 165+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.8 points
per 48 minutes; pace = 97.8 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.28      761  |   +2.81    8 |   +4.47    1 |  +23.01    1 |  SAS
   2  De'Aaron Fox              =  +4.71      653  |   +2.43   14 |   +2.28   10 |  +19.31    2 |  SAS
   3  Alex Caruso               =  +4.48      421  |   +1.48   46 |   +3.00    7 |  +14.59    9 |  OKC
   4  Stephen Curry             =  +4.28      386  |   +1.16   66 |   +3.13    6 |  +11.94   17 |  GSW
   5  Zach Edey                 =  +4.26      429  |   +0.42  130 |   +3.84    3 |  +16.47    4 |  MEM
   6  Luka Dončić               =  +4.20      765  |   +2.95    5 |   +1.24   53 |  +11.61   18 |  LAL
   7  Dylan Harper              =  +4.20      600  |   +2.36   18 |   +1.84   20 |  +18.72    3 |  SAS
   8  Sam Hauser                =  +3.68      545  |   +2.60   11 |   +1.08   60 |  +15.90    6 |  BOS
   9  Karl-Anthony Towns        =  +3.47      782  |   +3.15    2 |   +0.32  121 |   +8.68   42 |  NYK
  10  Dyson Daniels             =  +3.40      806  |   -0.48  229 |   +3.88    2 |   +6.56   64 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Cooper Flagg              =  +3.40      795  |   +1.46   49 |   +1.94   16 |   +6.32   67 |  DAL
  12  Cam Spencer               =  +3.40      677  |   +2.20   22 |   +1.19   58 |  +11.05   21 |  MEM
  13  Derrick White             =  +3.38      757  |   +2.13   25 |   +1.25   52 |  +12.82   14 |  BOS
  14  Paul Reed                 =  +3.38      530  |   +1.57   40 |   +1.81   22 |  +11.98   16 |  DET
  15  Landry Shamet             =  +3.30      739  |   +1.38   53 |   +1.93   17 |   +8.66   43 |  NYK
  16  Neemias Queta             =  +3.23      569  |   +1.05   77 |   +2.18   12 |  +15.67    7 |  BOS
  17  Deni Avdija               =  +3.21      752  |   +2.99    4 |   +0.22  138 |   +8.02   50 |  POR
  18  Paul George               =  +3.20      636  |   +2.23   20 |   +0.97   67 |  +14.59    8 |  BOS
  19  Fred VanVleet             =  +3.18      628  |   +2.95    6 |   +0.22  137 |  +13.55   11 |  HOU
  20  Jaden McDaniels           =  +3.09      882  |   +1.47   48 |   +1.62   27 |  +10.83   25 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Damian Lillard            =  +3.01      540  |   +1.47   47 |   +1.54   32 |   +9.31   37 |  POR
  22  Kevin Durant              =  +2.88      872  |   +2.22   21 |   +0.66   90 |  +10.87   24 |  HOU
  23  Alperen Sengun            =  +2.84      767  |   +2.37   17 |   +0.47  108 |  +11.41   19 |  HOU
  24  Walker Kessler            =  +2.79      765  |   +2.10   26 |   +0.70   86 |  +10.05   31 |  LAL
  25  Daniss Jenkins            =  +2.71      785  |   +1.29   59 |   +1.41   40 |   +7.30   59 |  DET
  26  Ausar Thompson            =  +2.68      720  |   +1.24   62 |   +1.44   38 |   +7.78   54 |  DET
  27  Patrick Williams          =  +2.65      350  |   +1.36   55 |   +1.29   49 |   +8.34   47 |  CHI
  28  Giannis Antetokounmpo     =  +2.62      742  |   +1.58   39 |   +1.04   64 |   +7.04   61 |  MIA
  29  Klay Thompson             =  +2.61      591  |   +2.82    7 |   -0.21  193 |   +8.72   40 |  MIA
  30  Jabari Smith Jr.          =  +2.60      849  |   +1.91   29 |   +0.68   87 |  +10.31   28 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Austin Reaves             =  +2.58      684  |   +2.15   23 |   +0.43  113 |   +9.49   36 |  LAL
  32  Jayson Tatum              =  +2.57      804  |   +0.98   79 |   +1.59   29 |  +10.37   27 |  BOS
  33  Jamal Murray              =  +2.41      796  |   +2.14   24 |   +0.27  134 |   +6.12   73 |  DEN
  34  Cedric Coward             =  +2.38      765  |   +3.14    3 |   -0.76  238 |   +8.36   46 |  MEM
  35  LaMelo Ball               =  +2.37      572  |   +0.22  151 |   +2.15   13 |  +12.10   15 |  MIN
  36  Jonathan Kuminga          =  +2.33      826  |   +0.91   86 |   +1.43   39 |  +10.07   30 |  MIN
  37  Ajay Mitchell             =  +2.26      681  |   +0.81   97 |   +1.45   37 |   +5.48   78 |  OKC
  38  Ayo Dosunmu               =  +2.26      886  |   -0.68  247 |   +2.94    8 |   +9.73   34 |  MIN
  39  Goga Bitadze              =  +2.26      384  |   +1.52   43 |   +0.73   79 |   +9.09   38 |  ORL
  40  Donovan Clingan           =  +2.25      686  |   +1.18   64 |   +1.07   61 |   +6.63   62 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Andrew Nembhard           =  +2.23      682  |   +1.66   35 |   +0.57   99 |   +4.20   91 |  IND
  42  Jahmai Mashack            =  +2.23      180  |   +0.45  124 |   +1.78   25 |  +16.24    5 |  MEM
  43  Corey Kispert             =  +2.17      268  |   +0.69  107 |   +1.48   35 |  +13.94   10 |  ATL
  44  Kyrie Irving              =  +2.10      595  |   +1.56   41 |   +0.53  101 |   +4.88   84 |  DAL
  45  Allen Graves              =  +2.07      473  |   +1.66   36 |   +0.40  116 |   +5.60   76 |  TOR
  46  Devin Vassell             =  +2.05      754  |   +0.22  149 |   +1.83   21 |  +13.15   12 |  SAS
  47  Luke Kennard              =  +2.05      361  |   +1.41   51 |   +0.64   91 |   +8.01   51 |  PHX
  48  Daniel Gafford            =  +2.03      570  |   +2.43   15 |   -0.40  210 |   +5.61   75 |  DAL
  49  Trendon Watford           =  +2.02      243  |   -0.79  255 |   +2.81    9 |   +6.14   71 |  NOP
  50  Taylor Hendricks          =  +2.01      398  |   +1.49   45 |   +0.52  103 |  +10.22   29 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Day'Ron Sharpe            =  +2.01      635  |   +1.39   52 |   +0.61   95 |   +1.05  141 |  BKN
  52  Stephon Castle            =  +1.98      781  |   +1.58   38 |   +0.40  117 |  +12.95   13 |  SAS
  53  Jrue Holiday              =  +1.95      618  |   +2.24   19 |   -0.29  200 |   +6.21   69 |  POR
  54  Joan Beringer             =  +1.93      439  |   +2.06   27 |   -0.13  185 |  +10.00   32 |  MIN
  55  Ryan Dunn                 =  +1.92      393  |   +0.52  116 |   +1.40   44 |   +6.20   70 |  PHX
  56  Collin Gillespie          =  +1.87      642  |   +1.38   54 |   +0.49  106 |   +3.24  105 |  PHX
  57  Zion Williamson           =  +1.82      803  |   +2.61   10 |   -0.79  242 |   -0.86  172 |  NOP
  58  Herbert Jones             =  +1.80      621  |   -1.60  312 |   +3.40    5 |   +0.61  153 |  NOP
  59  Brandin Podziemski        =  +1.79      760  |   +0.75  102 |   +1.03   65 |   +1.72  137 |  GSW
  60  Aaron Wiggins             =  +1.68      659  |   -0.17  189 |   +1.85   19 |   +4.86   85 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Zuby Ejiofor              =  +1.66      279  |   +0.25  145 |   +1.41   42 |  +11.40   20 |  ATL
  62  Quentin Grimes            =  +1.65      670  |   -0.30  215 |   +1.95   15 |   +8.46   45 |  LAL
  63  VJ Edgecombe              =  +1.64      886  |   +0.97   80 |   +0.66   89 |   +1.69  138 |  PHI
  64  Jerami Grant              =  +1.63      374  |   +2.47   13 |   -0.84  247 |  +10.98   22 |  MEM
  65  Baylor Scheierman         =  +1.60      500  |   -0.48  230 |   +2.08   14 |   +9.97   33 |  BOS
  66  Davion Mitchell           =  +1.57      885  |   +1.82   33 |   -0.25  196 |   +4.41   87 |  MIA
  67  Bobby Portis Jr.          =  +1.55      465  |   +0.25  146 |   +1.30   48 |   +5.25   81 |  MIA
  68  Trey Lyles                =  +1.48      556  |   +1.34   57 |   +0.14  150 |   +8.96   39 |  MIN
  69  Duncan Robinson           =  +1.42      539  |   +1.32   58 |   +0.10  154 |   +6.60   63 |  DET
  70  Christian Braun           =  +1.39      727  |   +1.52   44 |   -0.13  186 |   +5.27   80 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Bennett Stirtz            =  +1.38      490  |   +0.02  169 |   +1.36   46 |   +5.10   82 |  OKC
  72  Tyrese Haliburton         =  +1.37      195  |   +0.74  103 |   +0.63   93 |  +10.44   26 |  IND
  73  Josh Hart                 =  +1.36      653  |   -0.42  223 |   +1.78   23 |   +4.27   90 |  NYK
  74  Santi Aldama              =  +1.32      218  |   +1.15   67 |   +0.17  147 |   +8.12   49 |  DAL
  75  Pete Nance                =  +1.27      196  |   +2.37   16 |   -1.10  273 |   +0.61  152 |  MIL
  76  Josh Green                =  +1.27      397  |   +0.43  129 |   +0.84   73 |   -0.73  170 |  UTA
  77  Jordan Goodwin            =  +1.25      433  |   +1.28   60 |   -0.03  174 |   +3.93   98 |  PHX
  78  Tristan da Silva          =  +1.24      657  |   +1.86   32 |   -0.62  229 |   +3.07  110 |  ORL
  79  Gui Santos                =  +1.23      436  |   +2.63    9 |   -1.40  304 |   +2.94  112 |  GSW
  80  Franz Wagner              =  +1.21      818  |   +0.60  111 |   +0.61   97 |   +2.81  118 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Scottie Barnes            =  +1.19      672  |   +0.24  148 |   +0.95   68 |   +1.85  133 |  TOR
  82  Javonte Green             =  +1.17      405  |   -0.24  202 |   +1.41   43 |   +7.17   60 |  DET
  83  Cameron Johnson           =  +1.17      566  |   +1.81   34 |   -0.64  231 |   +3.96   97 |  DEN
  84  Georges Niang             =  +1.16      460  |   +0.35  135 |   +0.82   75 |   +3.92   99 |  GSW
  85  Isaiah Joe                =  +1.15      388  |   +1.06   76 |   +0.10  155 |   +6.49   65 |  DET
  86  Kris Murray               =  +1.14      423  |   -1.09  284 |   +2.22   11 |   +8.70   41 |  MEM
  87  Tyler Kolek               =  +1.12      262  |   +1.08   74 |   +0.04  166 |   +9.59   35 |  NYK
  88  Noa Essengue              =  +1.12      330  |   +1.17   65 |   -0.05  177 |   +2.69  120 |  CHI
  89  Gradey Dick               =  +1.11      255  |   +0.43  128 |   +0.67   88 |   +3.09  109 |  LAC
  90  Olivier-Maxence Prosper   =  +1.08      224  |   +0.53  114 |   +0.55  100 |  +10.93   23 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Onyeka Okongwu            =  +1.01      768  |   +0.81   96 |   +0.20  142 |   +2.23  126 |  ATL
  92  Aaron Gordon              =  +0.99      621  |   +0.90   87 |   +0.09  157 |   +5.06   83 |  DEN
  93  Isaiah Hartenstein        =  +0.98      637  |   +0.92   85 |   +0.06  162 |   +2.82  117 |  OKC
  94  Keldon Johnson            =  +0.97      582  |   +0.26  143 |   +0.70   83 |   +8.60   44 |  SAS
  95  Nic Claxton               =  +0.96      319  |   +0.04  166 |   +0.91   71 |   +3.44  103 |  CHI
  96  Jakob Poeltl              =  +0.95      602  |   +1.14   68 |   -0.19  192 |   +1.77  135 |  TOR
  97  Nikola Jović              =  +0.93      220  |   +0.79   98 |   +0.14  148 |   +5.84   74 |  MIA
  98  Tari Eason                =  +0.93      624  |   -0.27  213 |   +1.20   57 |   +7.81   53 |  HOU
  99  Ryan Rollins              =  +0.92      633  |   -0.47  226 |   +1.38   45 |   -4.93  240 |  MIL
 100  Jalen Suggs               =  +0.90      452  |   -0.09  183 |   +0.99   66 |   +3.96   96 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Alijah Martin             =  +0.85      297  |   -0.07  181 |   +0.92   70 |   +3.05  111 |  TOR
 102  Gary Payton II            =  +0.83      306  |   -0.37  218 |   +1.20   56 |   +4.08   94 |  GSW
 103  Ace Bailey                =  +0.79      826  |   +0.50  118 |   +0.29  131 |   -4.68  236 |  UTA
 104  Shai Gilgeous-Alexander   =  +0.78      825  |   +2.00   28 |   -1.22  286 |   +2.92  113 |  OKC
 105  Toumani Camara            =  +0.75      781  |   +0.32  136 |   +0.43  112 |   +4.32   88 |  POR
 106  Isaiah Collier            =  +0.75      277  |   -0.49  231 |   +1.24   54 |   +0.52  155 |  UTA
 107  Desmond Bane              =  +0.75      788  |   +0.70  106 |   +0.05  165 |   +2.58  121 |  ORL
 108  Matisse Thybulle          =  +0.72      603  |   +0.53  115 |   +0.20  144 |   +7.55   56 |  LAL
 109  Brandon Ingram            =  +0.72      262  |   -0.22  197 |   +0.94   69 |   -4.05  224 |  LAC
 110  Scoot Henderson           =  +0.72      624  |   -0.84  260 |   +1.56   30 |   +3.48  101 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Jalen Slawson             =  +0.71      303  |   +0.31  138 |   +0.41  115 |   +2.53  123 |  IND
 112  Jordan Hawkins            =  +0.70      228  |   +0.97   81 |   -0.27  198 |   +2.32  125 |  CHI
 113  Kyle Filipowski           =  +0.68      197  |   +0.18  154 |   +0.50  105 |   +2.77  119 |  UTA
 114  Larry Nance Jr.           =  +0.66      286  |   -0.83  259 |   +1.49   33 |   +3.29  104 |  IND
 115  Mo Bamba                  =  +0.65      335  |   +0.41  131 |   +0.24  135 |   -1.39  185 |  UTA
 116  Alex Sarr                 =  +0.64      663  |   -0.10  184 |   +0.74   78 |   -3.43  213 |  WAS
 117  Derrick Jones Jr.         =  +0.63      648  |   -0.59  238 |   +1.23   55 |   -5.41  246 |  LAC
 118  Luka Garza                =  +0.61      324  |   +0.79   99 |   -0.17  191 |   +7.98   52 |  BOS
 119  Nikola Jokić              =  +0.59      837  |   +0.19  152 |   +0.40  118 |   +2.90  114 |  DEN
 120  Coby White                =  +0.58      434  |   +1.55   42 |   -0.96  262 |   -3.06  210 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Bam Adebayo               =  +0.57      826  |   +1.61   37 |   -1.04  268 |   +3.14  107 |  MIA
 122  Pascal Siakam             =  +0.56      755  |   +0.26  142 |   +0.30  129 |   +1.17  140 |  IND
 123  Reed Sheppard             =  +0.55      446  |   +0.78  101 |   -0.22  194 |   +7.53   57 |  HOU
 124  Danny Wolf                =  +0.55      478  |   +0.50  120 |   +0.05  163 |   -1.48  187 |  BKN
 125  Wendell Carter Jr.        =  +0.50      766  |   -0.26  209 |   +0.76   77 |   +1.73  136 |  ORL
 126  Ty Jerome                 =  +0.50      554  |   -0.38  220 |   +0.88   72 |   +4.32   89 |  MEM
 127  Josh Dix                  =  +0.50      173  |   +0.19  153 |   +0.31  126 |   +3.52  100 |  OKC
 128  Charles Bassey            =  +0.47      402  |   -0.23  201 |   +0.71   80 |   +0.78  147 |  GSW
 129  Thomas Bryant             =  +0.46      248  |   +0.44  126 |   +0.02  168 |   +0.49  156 |  CLE
 130  Collin Murray-Boyles      =  +0.44      470  |   +0.99   78 |   -0.55  222 |   +0.79  146 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Jaylen Brown              =  +0.43      532  |   -0.62  242 |   +1.05   63 |   +2.03  127 |  PHI
 132  Aday Mara                 =  +0.42      464  |   +0.59  112 |   -0.17  190 |   +3.45  102 |  OKC
 133  Morez Johnson Jr.         =  +0.40      414  |   -0.86  263 |   +1.26   51 |   +0.94  143 |  DAL
 134  Nickeil Alexander-Walker  =  +0.38      791  |   +0.38  132 |   -0.00  172 |   +0.80  145 |  ATL
 135  Kobe Sanders              =  +0.37      420  |   +0.28  141 |   +0.09  158 |   -2.56  203 |  LAC
 136  Craig Porter Jr.          =  +0.31      165  |   +0.01  170 |   +0.30  128 |   +0.32  158 |  CLE
 137  Brook Lopez               =  +0.30      584  |   -1.11  287 |   +1.41   41 |   -4.23  227 |  LAC
 138  Joel Embiid               =  +0.30      637  |   -0.47  227 |   +0.76   76 |   +0.56  154 |  PHI
 139  Meleek Thomas             =  +0.28      454  |   +1.89   31 |   -1.61  309 |   -0.97  174 |  CLE
 140  Brandon Williams          =  +0.24      281  |   +3.71    1 |   -3.46  339 |   +0.71  149 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Marcus Smart              =  +0.23      449  |   -0.95  270 |   +1.19   59 |   +6.44   66 |  HOU
 142  Peyton Watson             =  +0.23      582  |   -0.47  228 |   +0.70   81 |   -1.80  196 |  CLE
 143  Bryce McGowens            =  +0.23      211  |   +0.65  108 |   -0.42  212 |   -1.11  176 |  NOP
 144  Jaylon Tyson              =  +0.23      369  |   +0.30  139 |   -0.08  182 |   -2.08  200 |  CLE
 145  Cade Cunningham           =  +0.17      524  |   +0.50  117 |   -0.34  205 |   +2.86  115 |  DET
 146  Max Christie              =  +0.16      358  |   -0.05  179 |   +0.21  141 |   +0.70  151 |  DAL
 147  Khaman Maluach            =  +0.16      490  |   +1.42   50 |   -1.27  291 |   -1.15  177 |  PHX
 148  LeBron James              =  +0.15      684  |   +0.14  157 |   +0.01  169 |   -0.39  166 |  PHI
 149  Braden Smith              =  +0.15      237  |   -1.13  288 |   +1.28   50 |   -1.95  198 |  IND
 150  Emanuel Sharp             =  +0.13      413  |   -0.21  195 |   +0.34  120 |   -7.08  267 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Julian Champagnie         =  +0.08      722  |   +0.93   84 |   -0.85  249 |   +8.32   48 |  SAS
 152  Mohamed Diawara           =  +0.08      178  |   +0.32  137 |   -0.24  195 |   +4.11   92 |  NYK
 153  OG Anunoby                =  +0.07      671  |   -0.24  205 |   +0.32  122 |   +2.58  122 |  NYK
 154  Al Horford                =  +0.06      358  |   -3.44  338 |   +3.50    4 |   -0.45  168 |  GSW
 155  Jusuf Nurkić              =  +0.05      168  |   +0.64  109 |   -0.58  226 |   -3.52  215 |  UTA
 156  James Harden              =  +0.05      773  |   +0.00  171 |   +0.05  164 |   -2.89  209 |  CLE
 157  Mikel Brown Jr.           =  +0.05      539  |   -0.23  199 |   +0.27  133 |   -3.62  217 |  BKN
 158  Rudy Gobert               =  +0.03      759  |   -1.75  320 |   +1.78   24 |   +7.42   58 |  MIN
 159  Dean Wade                 =  +0.02      401  |   +1.22   63 |   -1.19  283 |   +0.43  157 |  PHI
 160  Dillon Brooks             =  +0.02      746  |   +1.13   70 |   -1.11  274 |   -4.66  235 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Dominick Barlow           =  +0.02      167  |   -0.36  217 |   +0.38  119 |   -1.42  186 |  PHI
 162  Jordan Walsh              =  +0.01      355  |   -0.30  216 |   +0.32  123 |   +7.65   55 |  BOS
 163  Anthony Black             =  -0.00      627  |   +0.36  134 |   -0.36  207 |   +1.03  142 |  ORL
 164  Kelly Oubre Jr.           =  -0.00      600  |   +1.27   61 |   -1.27  292 |   +0.81  144 |  IND
 165  Sandro Mamukelashvili     =  -0.01      533  |   +0.89   89 |   -0.89  254 |   +3.97   95 |  LAL
 166  Jamison Battle            =  -0.01      506  |   +0.57  113 |   -0.58  225 |   +0.01  160 |  TOR
 167  GG Jackson                =  -0.01      180  |   +2.54   12 |   -2.55  332 |   +6.32   68 |  MEM
 168  Christian Anderson        =  -0.03      363  |   -0.55  233 |   +0.51  104 |   -3.86  222 |  CHA
 169  Moussa Diabaté            =  -0.04      642  |   -1.36  304 |   +1.32   47 |   -4.75  238 |  CHA
 170  Jake LaRavia              =  -0.10      618  |   -0.93  268 |   +0.83   74 |   +5.34   79 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Tidjane Salaün            =  -0.11      258  |   -0.29  214 |   +0.18  146 |   -4.61  234 |  CHA
 172  Tre Jones                 =  -0.11      511  |   -1.18  291 |   +1.07   62 |   -2.76  207 |  CHI
 173  Hugo González             =  -0.11      378  |   -1.57  309 |   +1.46   36 |   +5.56   77 |  BOS
 174  Kyshawn George            =  -0.12      879  |   +0.89   88 |   -1.01  265 |   -4.99  241 |  WAS
 175  Keon Ellis                =  -0.12      461  |   -0.65  245 |   +0.53  102 |   -3.77  219 |  BKN
 176  Ryan Conwell              =  -0.13      454  |   -0.27  212 |   +0.14  149 |   +1.87  132 |  MIA
 177  Grant Williams            =  -0.14      228  |   +0.50  119 |   -0.63  230 |   -4.56  232 |  CHA
 178  Norman Powell             =  -0.16      444  |   -0.17  190 |   +0.01  170 |   -7.03  265 |  CHI
 179  P.J. Washington           =  -0.17      672  |   -0.02  176 |   -0.15  187 |   -0.22  165 |  DAL
 180  Kentavious Caldwell-Pope  =  -0.17      655  |   +0.72  104 |   -0.89  252 |   -1.20  179 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Svi Mykhailiuk            =  -0.24      443  |   -0.19  191 |   -0.04  176 |   -4.38  229 |  UTA
 182  Kevin Huerter             =  -0.26      646  |   -2.18  332 |   +1.92   18 |   +1.94  130 |  DET
 183  Myron Gardner             =  -0.27      196  |   -0.20  193 |   -0.07  181 |   +0.28  159 |  MIA
 184  Ryan Kalkbrenner          =  -0.27      396  |   +0.78  100 |   -1.06  269 |   -5.08  243 |  CHA
 185  Miles Bridges             =  -0.28      730  |   +0.49  121 |   -0.77  240 |   -4.41  230 |  PHX
 186  Trae Young                =  -0.32      882  |   -0.06  180 |   -0.26  197 |   -5.56  249 |  WAS
 187  Michael Porter Jr.        =  -0.33      812  |   +0.86   92 |   -1.18  282 |   -3.37  212 |  NOP
 188  Quenton Jackson           =  -0.33      441  |   -0.77  252 |   +0.45  110 |   -1.17  178 |  IND
 189  Bones Hyland              =  -0.33      484  |   +0.96   83 |   -1.29  293 |   +4.60   86 |  MIN
 190  CJ McCollum               =  -0.34      369  |   -0.25  206 |   -0.09  184 |   +1.99  128 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Dylan Cardwell            =  -0.34      215  |   -0.96  271 |   +0.61   96 |   -7.71  275 |  SAC
 192  Caleb Martin              =  -0.35      374  |   +0.96   82 |   -1.31  297 |   +1.81  134 |  DAL
 193  Ja'Kobe Walter            =  -0.39      782  |   +0.83   93 |   -1.22  287 |   -1.50  189 |  TOR
 194  Kris Dunn                 =  -0.40      579  |   -1.10  285 |   +0.70   82 |   -5.84  255 |  LAC
 195  Karlo Matković            =  -0.40      320  |   -0.83  258 |   +0.43  111 |   -4.73  237 |  NOP
 196  Keyonte George            =  -0.40      894  |   +0.17  155 |   -0.57  223 |   -6.07  260 |  UTA
 197  Kyle Kuzma                =  -0.41      631  |   -1.00  276 |   +0.59   98 |   -8.26  286 |  MIL
 198  Trevon Brazile            =  -0.42      399  |   -0.55  234 |   +0.13  151 |   -2.73  205 |  DEN
 199  Buddy Hield               =  -0.42      452  |   -0.01  174 |   -0.41  211 |   -4.57  233 |  CHI
 200  Amen Thompson             =  -0.43      826  |   +0.44  125 |   -0.88  250 |   +6.14   72 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Jabari Walker             =  -0.45      335  |   -0.56  236 |   +0.12  152 |   -2.80  208 |  PHI
 202  Ivica Zubac               =  -0.47      517  |   +0.24  147 |   -0.71  234 |   -1.39  184 |  IND
 203  Javon Small               =  -0.48      351  |   +1.89   30 |   -2.37  328 |   +3.18  106 |  MEM
 204  Isaiah Jackson            =  -0.48      390  |   +0.82   95 |   -1.30  295 |   -7.85  277 |  LAC
 205  Robert Williams III       =  -0.49      314  |   +1.13   69 |   -1.62  311 |   -1.29  182 |  POR
 206  Jevon Carter              =  -0.49      248  |   -0.70  249 |   +0.21  140 |   -0.09  164 |  ORL
 207  Cameron Boozer            =  -0.50      492  |   +1.11   71 |   -1.61  310 |   +4.10   93 |  MEM
 208  Naz Reid                  =  -0.52      780  |   -1.22  293 |   +0.70   85 |   -5.54  248 |  CHA
 209  Jarred Vanderbilt         =  -0.53      200  |   -1.01  278 |   +0.48  107 |   -1.30  183 |  LAL
 210  Obi Toppin                =  -0.53      443  |   -0.01  172 |   -0.53  220 |   -1.27  181 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Sam Merrill               =  -0.54      449  |   -0.24  204 |   -0.30  201 |   -3.85  221 |  CLE
 212  Walter Clayton Jr.        =  -0.56      389  |   +0.06  163 |   -0.62  228 |   -0.08  163 |  DAL
 213  Dennis Schröder           =  -0.56      334  |   -0.87  265 |   +0.31  127 |   -6.02  257 |  CHA
 214  Donovan Mitchell          =  -0.56      808  |   +1.35   56 |   -1.91  318 |   -3.63  218 |  CLE
 215  Micah Peavy               =  -0.59      303  |   -0.81  257 |   +0.22  136 |   -0.83  171 |  OKC
 216  Jaylen Wells              =  -0.59      698  |   -2.18  331 |   +1.59   28 |   +2.86  116 |  MEM
 217  Jay Huff                  =  -0.60      282  |   -0.79  254 |   +0.18  145 |   -2.59  204 |  IND
 218  Anfernee Simons           =  -0.62      598  |   -0.20  192 |   -0.42  213 |   -1.92  197 |  PHI
 219  Anthony Davis             =  -0.62      794  |   +0.30  140 |   -0.92  256 |   -5.70  252 |  WAS
 220  De'Anthony Melton         =  -0.64      558  |   +1.11   72 |   -1.74  314 |   -2.39  202 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Kenrich Williams          =  -0.68      552  |   -1.30  298 |   +0.62   94 |   -0.07  162 |  OKC
 222  Ja Morant                 =  -0.70      291  |   +0.10  158 |   -0.80  243 |   -0.59  169 |  POR
 223  Jarrett Allen             =  -0.74      613  |   +0.43  127 |   -1.17  280 |   -3.85  220 |  CLE
 224  Jalen Smith               =  -0.76      561  |   +0.38  133 |   -1.13  276 |   -8.22  285 |  CHI
 225  Zaccharie Risacher        =  -0.76      573  |   -2.25  333 |   +1.48   34 |   -1.73  192 |  DAL
 226  Tyrese Proctor            =  -0.77      476  |   +0.47  123 |   -1.24  288 |   -4.24  228 |  CLE
 227  Will Richard              =  -0.78      401  |   -0.08  182 |   -0.69  233 |   -3.51  214 |  GSW
 228  Immanuel Quickley         =  -0.82      717  |   -0.23  200 |   -0.60  227 |   -1.52  190 |  TOR
 229  Jamal Shead               =  -0.83      576  |   +0.09  160 |   -0.92  255 |   -1.97  199 |  TOR
 230  Brice Sensabaugh          =  -0.86      563  |   -0.42  221 |   -0.44  215 |   -6.03  258 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Brandon Miller            =  -0.87      698  |   -0.14  187 |   -0.73  235 |   -5.86  256 |  CHA
 232  Daeqwon Plowden           =  -0.87      166  |   -0.37  219 |   -0.50  217 |  -12.66  322 |  SAC
 233  De'Andre Hunter           =  -0.88      756  |   -0.95  269 |   +0.07  159 |  -10.26  305 |  SAC
 234  Saddiq Bey                =  -0.89      797  |   +0.86   91 |   -1.75  315 |   -5.16  244 |  NOP
 235  Tre Johnson               =  -0.89      462  |   -0.59  237 |   -0.30  202 |   -7.70  274 |  WAS
 236  Keaton Wagler             =  -0.89      497  |   -1.11  286 |   +0.21  139 |   -5.44  247 |  LAC
 237  Domantas Sabonis          =  -0.89      727  |   -0.13  186 |   -0.76  239 |  -11.13  310 |  SAC
 238  Jayson Kent               =  -0.90      170  |   -0.99  275 |   +0.09  156 |   -4.85  239 |  POR
 239  Marcus Sasser             =  -0.91      181  |   -0.26  210 |   -0.65  232 |   -7.71  276 |  DAL
 240  Adem Bona                 =  -0.92      272  |   -0.60  239 |   -0.32  203 |   -6.21  261 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Pelle Larsson             =  -0.92      584  |   -1.21  292 |   +0.29  132 |   +1.44  139 |  MIA
 242  Josh Okogie               =  -0.94      433  |   -2.50  335 |   +1.56   31 |   -7.24  272 |  UTA
 243  Max Strus                 =  -0.95      439  |   -0.89  266 |   -0.06  179 |   -8.03  281 |  LAC
 244  Yves Missi                =  -0.95      305  |   -1.40  306 |   +0.45  109 |   -8.13  282 |  NOP
 245  Mikal Bridges             =  -0.95      764  |   -1.27  295 |   +0.31  125 |   +0.77  148 |  NYK
 246  Tyrese Maxey              =  -0.97      914  |   -0.04  177 |   -0.94  260 |   -1.75  194 |  PHI
 247  AJ Dybantsa               =  -0.99      758  |   -0.61  240 |   -0.38  208 |   -7.60  273 |  WAS
 248  Jarace Walker             =  -1.00      343  |   -1.63  314 |   +0.63   92 |   -3.15  211 |  IND
 249  Mitchell Robinson         =  -1.01      354  |   -1.33  300 |   +0.31  124 |   +2.50  124 |  BOS
 250  Evan Mobley               =  -1.01      446  |   -0.85  262 |   -0.16  188 |   -5.82  253 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  RJ Barrett                =  -1.02      529  |   -0.73  251 |   -0.28  199 |   -4.12  225 |  TOR
 252  Kel'el Ware               =  -1.02      594  |   -0.24  203 |   -0.78  241 |   -9.32  297 |  MIL
 253  Draymond Green            =  -1.02      521  |   -2.74  337 |   +1.71   26 |   -3.89  223 |  GSW
 254  T.J. McConnell            =  -1.02      176  |   -0.22  198 |   -0.80  244 |   -8.21  284 |  IND
 255  Trey Murphy III           =  -1.04      566  |   +0.14  156 |   -1.18  281 |   -6.90  263 |  BKN
 256  Jalen Brunson             =  -1.05      909  |   -0.67  246 |   -0.39  209 |   +0.71  150 |  NYK
 257  Terrence Shannon Jr       =  -1.06      544  |   +0.09  159 |   -1.15  278 |   +3.13  108 |  MIN
 258  Luguentz Dort             =  -1.08      567  |   +0.26  144 |   -1.34  299 |   -1.49  188 |  ATL
 259  Bogdan Bogdanović         =  -1.10      274  |   +0.71  105 |   -1.81  316 |   -0.01  161 |  HOU
 260  Khris Middleton           =  -1.14      264  |   -0.21  196 |   -0.93  259 |   -9.31  296 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Julius Randle             =  -1.16      846  |   +0.48  122 |   -1.64  312 |   -5.07  242 |  BKN
 262  Josh Giddey               =  -1.16      659  |   +1.07   75 |   -2.23  327 |   -8.66  289 |  CHI
 263  Miles McBride             =  -1.19      378  |   -0.64  243 |   -0.55  221 |   -1.06  175 |  NYK
 264  Tim Hardaway Jr.          =  -1.24      180  |   -0.25  207 |   -0.99  264 |   -5.83  254 |  MIA
 265  Egor Dëmin                =  -1.25      423  |   +0.83   94 |   -2.08  324 |   -6.06  259 |  BKN
 266  Jalen Johnson             =  -1.26      694  |   -1.33  301 |   +0.06  161 |   -1.77  195 |  ATL
 267  Jordan McLaughlin         =  -1.27      193  |   -1.24  294 |   -0.03  173 |   -5.59  250 |  SAS
 268  Andre Drummond            =  -1.28      281  |   -1.57  310 |   +0.30  130 |   -4.18  226 |  NYK
 269  Bub Carrington            =  -1.28      310  |   +0.05  164 |   -1.33  298 |   -9.17  294 |  WAS
 270  Ziaire Williams           =  -1.28      491  |   +1.10   73 |   -2.38  329 |   +1.90  131 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Ousmane Dieng             =  -1.31      275  |   +0.63  110 |   -1.94  319 |  -11.23  311 |  MIL
 272  Noah Clowney              =  -1.32      587  |   +0.07  162 |   -1.39  302 |   -7.05  266 |  BKN
 273  Caleb Wilson              =  -1.33      307  |   +0.07  161 |   -1.40  305 |  -11.94  315 |  CHI
 274  Jose Alvarado             =  -1.34      207  |   -1.30  299 |   -0.04  175 |   -7.12  269 |  NYK
 275  Jordan Poole              =  -1.41      450  |   -0.01  173 |   -1.40  303 |   -8.15  283 |  BKN
 276  Rui Hachimura             =  -1.41      634  |   -0.20  194 |   -1.21  284 |   -8.99  293 |  LAC
 277  Jaylin Williams           =  -1.43      169  |   -0.50  232 |   -0.92  258 |   -9.28  295 |  OKC
 278  Darryn Peterson           =  -1.44      826  |   -1.01  277 |   -0.44  214 |   -7.92  279 |  UTA
 279  Zach LaVine               =  -1.47      559  |   -0.25  208 |   -1.22  285 |  -12.64  321 |  SAC
 280  Jared McCain              =  -1.50      711  |   +0.03  167 |   -1.53  307 |   -1.22  180 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Jase Richardson           =  -1.50      256  |   -1.62  313 |   +0.11  153 |   -7.10  268 |  ORL
 282  Carter Bryant             =  -1.52      353  |   -0.42  222 |   -1.10  272 |   -0.44  167 |  SAS
 283  Malik Monk                =  -1.55      320  |   -0.81  256 |   -0.73  236 |  -14.06  328 |  SAC
 284  Jaime Jaquez Jr.          =  -1.55      664  |   -0.46  225 |   -1.09  270 |  -10.39  306 |  MIL
 285  Aaron Nesmith             =  -1.55      632  |   -1.04  282 |   -0.52  218 |   -3.59  216 |  IND
 286  Tyler Herro               =  -1.56      794  |   +0.86   90 |   -2.42  330 |   -9.96  302 |  MIL
 287  Brayden Burries           =  -1.57      634  |   -0.26  211 |   -1.31  296 |  -11.26  312 |  MIL
 288  Deandre Ayton             =  -1.63      271  |   -0.78  253 |   -0.85  248 |  -11.96  316 |  WAS
 289  Ronald Holland II         =  -1.67      361  |   -1.58  311 |   -0.09  183 |   -2.38  201 |  DET
 290  Royce O'Neale             =  -1.68      350  |   -1.33  302 |   -0.34  206 |  -10.46  307 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Isaiah Stewart            =  -1.70      395  |   -1.74  319 |   +0.04  167 |   -1.74  193 |  MEM
 292  Jaxson Hayes              =  -1.71      540  |   -2.13  328 |   +0.42  114 |  -10.54  308 |  UTA
 293  Chaney Johnson            =  -1.81      248  |   -2.52  336 |   +0.70   84 |  -14.33  329 |  BKN
 294  Myles Turner              =  -1.83      497  |   -1.89  323 |   +0.07  160 |  -12.55  319 |  MIL
 295  Keegan Murray             =  -1.84      510  |   -1.03  279 |   -0.81  245 |  -12.23  318 |  SAC
 296  AJ Green                  =  -1.84      403  |   -0.70  250 |   -1.14  277 |  -12.59  320 |  MIL
 297  Leaky Black               =  -1.88      347  |   -2.08  326 |   +0.20  143 |  -13.76  326 |  SAC
 298  Nolan Traore              =  -1.91      312  |   +0.22  150 |   -2.13  326 |  -10.76  309 |  BKN
 299  Harrison Barnes           =  -1.95      324  |   -1.89  322 |   -0.06  178 |   -0.90  173 |  SAS
 300  Moritz Wagner             =  -1.97      290  |   -1.03  280 |   -0.94  261 |  -12.80  323 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Marvin Bagley III         =  -1.98      284  |   -0.56  235 |   -1.41  306 |  -12.18  317 |  DEN
 302  Oso Ighodaro              =  -1.98      526  |   -1.65  316 |   -0.33  204 |   -8.02  280 |  PHX
 303  Darius Acuff Jr.          =  -1.98      887  |   -0.99  274 |   -0.99  263 |  -11.67  314 |  SAC
 304  Jock Landale              =  -2.00      177  |   -0.96  272 |   -1.04  267 |  -13.13  324 |  ATL
 305  Quinten Post              =  -2.00      166  |   -0.01  175 |   -1.99  321 |   -9.74  299 |  MEM
 306  Jalen Green               =  -2.05      667  |   -1.13  289 |   -0.92  257 |   -8.74  290 |  NOP
 307  Collin Sexton             =  -2.07      424  |   -1.05  283 |   -1.01  266 |   -2.74  206 |  LAL
 308  John Collins              =  -2.10      641  |   -1.27  296 |   -0.83  246 |   -1.57  191 |  DET
 309  Payton Pritchard          =  -2.14      679  |   -1.97  325 |   -0.17  189 |   +1.94  129 |  BOS
 310  Derik Queen               =  -2.16      598  |   -1.04  281 |   -1.12  275 |   -7.88  278 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Nikola Vučević            =  -2.21      262  |   -0.96  273 |   -1.24  289 |   -8.95  291 |  ORL
 312  DeMar DeRozan             =  -2.22      459  |   -0.92  267 |   -1.30  294 |   -8.32  288 |  DEN
 313  Sion James                =  -2.22      558  |   -2.15  330 |   -0.07  180 |   -8.95  292 |  CHA
 314  Spencer Jones             =  -2.27      195  |   -1.18  290 |   -1.09  271 |  -19.47  338 |  DEN
 315  Isaac Okoro               =  -2.29      626  |   -1.80  321 |   -0.48  216 |  -10.10  304 |  CHI
 316  Bennedict Mathurin        =  -2.37      189  |   -1.63  315 |   -0.74  237 |  -15.92  332 |  NOP
 317  Will Riley                =  -2.39      241  |   -1.50  307 |   -0.89  253 |  -17.90  335 |  WAS
 318  Leonard Miller            =  -2.40      189  |   -1.51  308 |   -0.89  251 |  -17.97  336 |  CHI
 319  Devin Booker              =  -2.48      874  |   -0.45  224 |   -2.03  322 |   -7.19  271 |  PHX
 320  Matas Buzelis             =  -2.52      710  |   -0.04  178 |   -2.48  331 |  -10.01  303 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Mario Hezonja             =  -2.55      408  |   -0.86  264 |   -1.69  313 |   -9.66  298 |  CLE
 322  Kasparas Jakučionis       =  -2.60      320  |   -1.35  303 |   -1.25  290 |  -16.29  333 |  MIL
 323  Grayson Allen             =  -2.63      557  |   -1.28  297 |   -1.35  300 |   -9.79  300 |  CHA
 324  Kingston Flemings         =  -2.66      515  |   -0.61  241 |   -2.05  323 |   -6.43  262 |  ATL
 325  Naji Marshall             =  -2.67      475  |   -2.14  329 |   -0.52  219 |   -6.95  264 |  DAL
 326  Nique Clifford            =  -2.75      249  |   -1.39  305 |   -1.36  301 |  -13.39  325 |  OKC
 327  Dejounte Murray           =  -2.82      339  |   -0.69  248 |   -2.13  325 |  -13.77  327 |  PHX
 328  Darius Garland            =  -2.86      782  |   -0.15  188 |   -2.70  335 |   -9.87  301 |  LAC
 329  Yaxel Lendeborg           =  -2.89      800  |   +0.05  165 |   -2.94  336 |   -5.63  251 |  GSW
 330  Nate Ament                =  -2.93      478  |   +0.02  168 |   -2.95  337 |  -15.34  331 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 14
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Jamal Cain                =  -2.99      241  |   -2.42  334 |   -0.57  224 |  -14.91  330 |  ORL
 332  Bilal Coulibaly           =  -3.14      599  |   -1.97  324 |   -1.16  279 |  -11.47  313 |  WAS
 333  Andrew Wiggins            =  -3.21      611  |   -0.10  185 |   -3.11  338 |   -4.51  231 |  MIA
 334  Precious Achiuwa          =  -3.24      484  |   -1.66  318 |   -1.58  308 |  -17.21  334 |  SAC
 335  Jeremiah Fears            =  -3.29      823  |   -0.65  244 |   -2.64  334 |   -8.31  287 |  NOP
 336  Luke Kornet               =  -3.43      372  |   -0.84  261 |   -2.59  333 |   -7.15  270 |  SAS
 337  Lauri Markkanen           =  -3.52      334  |   -1.65  317 |   -1.87  317 |  -19.32  337 |  UTA
 338  Sidy Cissoko              =  -3.68      642  |   -3.68  339 |   +0.00  171 |   -5.40  245 |  POR
 339  Tyus Jones                =  -4.04      187  |   -2.09  327 |   -1.96  320 |  -30.71  339 |  DEN
```
