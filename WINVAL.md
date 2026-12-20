# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-18. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 18 Friday, 409 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 177+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.6 points
per 48 minutes; pace = 97.8 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +7.19      853  |   +2.69   13 |   +4.49    1 |  +21.08    1 |  SAS
   2  De'Aaron Fox              =  +4.94      653  |   +2.59   15 |   +2.35   10 |  +19.30    2 |  SAS
   3  Stephen Curry             =  +4.46      419  |   +1.35   60 |   +3.11    5 |  +11.37   19 |  GSW
   4  Luka Dončić               =  +4.37      837  |   +3.54    2 |   +0.83   81 |  +11.26   22 |  LAL
   5  Alex Caruso               =  +4.31      429  |   +1.25   66 |   +3.06    6 |  +14.32    8 |  OKC
   6  Paul George               =  +4.01      658  |   +2.78   10 |   +1.23   50 |  +16.51    4 |  BOS
   7  Derrick White             =  +3.94      784  |   +2.52   18 |   +1.42   35 |  +14.20    9 |  BOS
   8  Dyson Daniels             =  +3.81      841  |   -0.45  225 |   +4.25    2 |   +6.94   59 |  ATL
   9  Dylan Harper              =  +3.77      664  |   +2.00   28 |   +1.77   18 |  +16.30    5 |  SAS
  10  Landry Shamet             =  +3.62      768  |   +1.45   56 |   +2.17   13 |   +8.85   40 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Neemias Queta             =  +3.52      609  |   +1.19   73 |   +2.34   11 |  +16.56    3 |  BOS
  12  Paul Reed                 =  +3.51      530  |   +1.55   45 |   +1.96   16 |  +11.97   16 |  DET
  13  Karl-Anthony Towns        =  +3.51      851  |   +3.34    3 |   +0.17  150 |   +8.16   43 |  NYK
  14  Sam Hauser                =  +3.49      603  |   +2.79    9 |   +0.71   88 |  +15.06    6 |  BOS
  15  Zach Edey                 =  +3.47      474  |   +0.08  163 |   +3.39    3 |  +12.92   11 |  MEM
  16  Walker Kessler            =  +3.39      829  |   +2.58   16 |   +0.80   82 |  +11.08   25 |  LAL
  17  Kevin Durant              =  +3.36      931  |   +2.24   22 |   +1.12   55 |  +12.68   13 |  HOU
  18  Austin Reaves             =  +3.33      761  |   +2.94    5 |   +0.39  124 |  +10.46   27 |  LAL
  19  Cooper Flagg              =  +3.33      875  |   +1.84   34 |   +1.49   32 |   +5.67   75 |  DAL
  20  Alperen Sengun            =  +3.23      827  |   +2.74   11 |   +0.49  109 |  +12.91   12 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Klay Thompson             =  +3.12      640  |   +2.82    8 |   +0.30  133 |   +9.59   32 |  MIA
  22  Cam Spencer               =  +3.12      736  |   +1.99   29 |   +1.13   54 |   +9.44   34 |  MEM
  23  Damian Lillard            =  +3.06      540  |   +1.51   50 |   +1.56   27 |   +9.30   36 |  POR
  24  Fred VanVleet             =  +3.03      679  |   +3.04    4 |   -0.01  174 |  +14.42    7 |  HOU
  25  LaMelo Ball               =  +3.02      643  |   +0.91   89 |   +2.12   14 |  +11.27   21 |  MIN
  26  Jaden McDaniels           =  +2.94      960  |   +1.70   37 |   +1.24   49 |   +9.25   37 |  MIN
  27  Patrick Williams          =  +2.90      396  |   +1.59   44 |   +1.31   44 |   +9.46   33 |  CHI
  28  Deni Avdija               =  +2.89      825  |   +2.91    6 |   -0.02  176 |   +6.91   60 |  POR
  29  Jayson Tatum              =  +2.89      874  |   +1.35   61 |   +1.53   30 |  +11.24   23 |  BOS
  30  Jabari Smith Jr.          =  +2.87      902  |   +2.11   25 |   +0.76   85 |  +11.64   17 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Giannis Antetokounmpo     =  +2.80      808  |   +1.50   51 |   +1.30   45 |   +7.25   56 |  MIA
  32  Andrew Nembhard           =  +2.51      748  |   +1.82   35 |   +0.68   92 |   +4.75   84 |  IND
  33  Day'Ron Sharpe            =  +2.42      696  |   +1.55   46 |   +0.87   74 |   +1.52  134 |  BKN
  34  Daniss Jenkins            =  +2.41      852  |   +1.23   70 |   +1.18   52 |   +6.33   65 |  DET
  35  Corey Kispert             =  +2.33      293  |   +0.95   87 |   +1.38   38 |  +13.68   10 |  ATL
  36  Ryan Dunn                 =  +2.24      433  |   +0.46  126 |   +1.77   17 |   +6.80   62 |  PHX
  37  Ausar Thompson            =  +2.19      779  |   +1.13   79 |   +1.06   59 |   +6.45   63 |  DET
  38  Allen Graves              =  +2.17      532  |   +1.46   53 |   +0.71   86 |   +5.32   77 |  TOR
  39  Donovan Clingan           =  +2.10      743  |   +1.46   54 |   +0.64   96 |   +6.02   70 |  POR
  40  Jahmai Mashack            =  +2.07      208  |   +0.47  125 |   +1.59   26 |  +12.48   14 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Cedric Coward             =  +2.07      822  |   +2.83    7 |   -0.76  243 |   +6.99   58 |  MEM
  42  Joan Beringer             =  +2.06      439  |   +2.04   27 |   +0.01  169 |  +10.00   29 |  MIN
  43  Ajay Mitchell             =  +2.03      722  |   +0.96   86 |   +1.08   58 |   +5.14   78 |  OKC
  44  Stephon Castle            =  +2.02      881  |   +1.69   39 |   +0.34  128 |  +11.98   15 |  SAS
  45  Jrue Holiday              =  +1.97      618  |   +2.36   21 |   -0.38  208 |   +6.21   67 |  POR
  46  Nic Claxton               =  +1.95      357  |   +0.51  116 |   +1.44   33 |   +7.76   50 |  CHI
  47  Jamal Murray              =  +1.94      868  |   +1.88   33 |   +0.06  162 |   +4.98   82 |  DEN
  48  Jordan Goodwin            =  +1.93      487  |   +1.89   32 |   +0.04  166 |   +5.72   73 |  PHX
  49  Luke Kennard              =  +1.88      361  |   +1.28   64 |   +0.60  102 |   +8.00   46 |  PHX
  50  Zion Williamson           =  +1.86      875  |   +2.65   14 |   -0.80  250 |   -0.79  172 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  VJ Edgecombe              =  +1.82      926  |   +1.22   71 |   +0.60  101 |   +2.02  123 |  PHI
  52  Baylor Scheierman         =  +1.80      530  |   -0.69  245 |   +2.48    8 |  +10.39   28 |  BOS
  53  Santi Aldama              =  +1.79      272  |   +1.70   38 |   +0.09  159 |   +9.12   38 |  DAL
  54  Ayo Dosunmu               =  +1.77      967  |   -0.70  248 |   +2.47    9 |   +7.75   51 |  MIN
  55  Zuby Ejiofor              =  +1.77      299  |   +0.43  129 |   +1.34   43 |  +11.45   18 |  ATL
  56  Taylor Hendricks          =  +1.76      432  |   +1.53   49 |   +0.23  141 |   +8.01   45 |  MEM
  57  Kyrie Irving              =  +1.71      615  |   +1.53   48 |   +0.18  149 |   +3.96   97 |  DAL
  58  Trey Lyles                =  +1.70      599  |   +1.39   58 |   +0.31  129 |   +8.62   41 |  MIN
  59  Franz Wagner              =  +1.68      818  |   +0.83   95 |   +0.84   79 |   +2.81  108 |  ORL
  60  Davion Mitchell           =  +1.67      922  |   +2.07   26 |   -0.40  210 |   +4.37   86 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Brandin Podziemski        =  +1.59      828  |   +0.70  103 |   +0.89   73 |   +0.53  151 |  GSW
  62  Bobby Portis Jr.          =  +1.57      495  |   +0.22  148 |   +1.35   42 |   +5.04   80 |  MIA
  63  Duncan Robinson           =  +1.55      598  |   +1.67   41 |   -0.11  186 |   +6.19   68 |  DET
  64  Collin Gillespie          =  +1.55      642  |   +1.18   74 |   +0.37  125 |   +3.24  101 |  PHX
  65  Goga Bitadze              =  +1.52      450  |   +1.06   82 |   +0.46  113 |   +5.71   74 |  ORL
  66  Bennett Stirtz            =  +1.48      540  |   -0.07  179 |   +1.56   28 |   +5.12   79 |  OKC
  67  Gary Payton II            =  +1.48      347  |   -0.17  192 |   +1.65   23 |   +5.82   71 |  GSW
  68  Josh Green                =  +1.47      397  |   +0.44  128 |   +1.03   61 |   -0.73  171 |  UTA
  69  Tari Eason                =  +1.47      670  |   +0.23  147 |   +1.24   48 |   +9.81   30 |  HOU
  70  Daniel Gafford            =  +1.46      627  |   +2.57   17 |   -1.11  281 |   +4.06   94 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Quentin Grimes            =  +1.44      733  |   -0.28  209 |   +1.72   20 |   +7.80   48 |  LAL
  72  Trendon Watford           =  +1.43      271  |   -0.88  261 |   +2.31   12 |   +2.90  104 |  NOP
  73  Jerami Grant              =  +1.42      416  |   +2.70   12 |   -1.27  294 |   +9.40   35 |  MEM
  74  Devin Vassell             =  +1.42      852  |   -0.26  204 |   +1.67   22 |  +11.32   20 |  SAS
  75  Christian Braun           =  +1.40      792  |   +1.36   59 |   +0.05  165 |   +4.95   83 |  DEN
  76  Tyrese Haliburton         =  +1.39      214  |   +0.68  105 |   +0.71   89 |  +10.66   26 |  IND
  77  Cameron Johnson           =  +1.34      619  |   +1.93   31 |   -0.59  230 |   +4.18   91 |  DEN
  78  Scottie Barnes            =  +1.32      699  |   +0.32  142 |   +1.01   63 |   +1.72  130 |  TOR
  79  Josh Hart                 =  +1.32      720  |   -0.07  178 |   +1.39   37 |   +4.04   95 |  NYK
  80  Jonathan Kuminga          =  +1.32      897  |   +0.34  139 |   +0.98   67 |   +7.29   54 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Jalen Slawson             =  +1.27      351  |   +0.41  132 |   +0.86   76 |   +4.28   89 |  IND
  82  Shai Gilgeous-Alexander   =  +1.25      890  |   +2.22   23 |   -0.97  269 |   +3.75   98 |  OKC
  83  Aaron Gordon              =  +1.24      648  |   +1.18   75 |   +0.06  163 |   +5.32   76 |  DEN
  84  Javonte Green             =  +1.23      405  |   -0.27  207 |   +1.50   31 |   +7.17   57 |  DET
  85  Onyeka Okongwu            =  +1.21      797  |   +0.82   97 |   +0.39  121 |   +2.43  114 |  ATL
  86  Noa Essengue              =  +1.20      338  |   +1.41   57 |   -0.20  195 |   +4.37   87 |  CHI
  87  Aaron Wiggins             =  +1.18      670  |   -0.37  221 |   +1.55   29 |   +4.02   96 |  ATL
  88  Gradey Dick               =  +1.18      282  |   +0.33  140 |   +0.85   78 |   +2.12  119 |  LAC
  89  Coby White                =  +1.15      462  |   +1.64   43 |   -0.48  217 |   -0.63  169 |  CHA
  90  Jaylen Clark              =  +1.12      191  |   +0.26  145 |   +0.86   75 |  +11.11   24 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Olivier-Maxence Prosper   =  +1.04      229  |   +0.54  115 |   +0.50  108 |   +9.80   31 |  MEM
  92  Alijah Martin             =  +1.03      330  |   +0.07  167 |   +0.95   69 |   +3.47  100 |  TOR
  93  Keldon Johnson            =  +1.02      582  |   +0.38  135 |   +0.63   99 |   +8.60   42 |  SAS
  94  Pascal Siakam             =  +1.02      814  |   +0.38  136 |   +0.64   98 |   +2.12  120 |  IND
  95  Tristan da Silva          =  +1.01      715  |   +1.10   80 |   -0.08  184 |   +1.85  128 |  ORL
  96  Toumani Camara            =  +0.98      853  |   +0.13  157 |   +0.85   77 |   +4.28   90 |  POR
  97  Herbert Jones             =  +0.96      672  |   -2.06  327 |   +3.02    7 |   -1.04  176 |  NOP
  98  Jakob Poeltl              =  +0.95      647  |   +1.00   83 |   -0.04  181 |   +1.19  142 |  TOR
  99  Reed Sheppard             =  +0.93      488  |   +0.90   90 |   +0.04  167 |   +8.87   39 |  HOU
 100  Gui Santos                =  +0.92      488  |   +2.40   20 |   -1.48  304 |   +1.26  139 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Tyler Kolek               =  +0.91      288  |   +0.67  106 |   +0.24  140 |   +8.04   44 |  NYK
 102  Ryan Kalkbrenner          =  +0.87      443  |   +1.69   40 |   -0.82  251 |   -0.03  160 |  CHA
 103  Larry Nance Jr.           =  +0.85      296  |   -0.58  235 |   +1.43   34 |   +4.49   85 |  IND
 104  Jalen Suggs               =  +0.84      514  |   -0.18  193 |   +1.02   62 |   +2.85  107 |  ORL
 105  Ace Bailey                =  +0.82      886  |   +0.87   93 |   -0.06  183 |   -5.49  251 |  UTA
 106  Isaiah Joe                =  +0.81      419  |   +0.78  101 |   +0.03  168 |   +5.04   81 |  DET
 107  Sam Merrill               =  +0.75      541  |   +0.22  149 |   +0.54  106 |   -0.10  163 |  CLE
 108  Isaiah Hartenstein        =  +0.70      667  |   +1.09   81 |   -0.39  209 |   +2.51  112 |  OKC
 109  Dean Wade                 =  +0.68      424  |   +1.47   52 |   -0.79  247 |   +2.17  117 |  PHI
 110  Ty Jerome                 =  +0.67      554  |   -0.32  214 |   +1.00   64 |   +4.32   88 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  LeBron James              =  +0.67      722  |   +0.48  124 |   +0.19  147 |   +0.69  150 |  PHI
 112  Mo Bamba                  =  +0.65      341  |   +0.40  133 |   +0.26  139 |   -1.95  198 |  UTA
 113  Kris Murray               =  +0.64      477  |   -1.32  299 |   +1.97   15 |   +6.18   69 |  MEM
 114  Desmond Bane              =  +0.63      856  |   +0.49  120 |   +0.14  153 |   +1.58  133 |  ORL
 115  Alex Sarr                 =  +0.63      710  |   -0.30  211 |   +0.93   70 |   -3.69  223 |  WAS
 116  Bryce McGowens            =  +0.62      218  |   +0.62  107 |   -0.00  173 |   +0.45  152 |  NOP
 117  Collin Murray-Boyles      =  +0.61      498  |   +1.54   47 |   -0.93  262 |   +1.06  144 |  TOR
 118  James Harden              =  +0.61      878  |   +0.13  158 |   +0.49  111 |   -1.63  193 |  CLE
 119  Kyle Filipowski           =  +0.57      204  |   +0.18  152 |   +0.39  122 |   +1.24  140 |  UTA
 120  Nikola Jović              =  +0.56      252  |   +0.60  110 |   -0.04  180 |   +3.62   99 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Pete Nance                =  +0.56      242  |   +1.65   42 |   -1.09  280 |   -4.25  230 |  MIL
 122  Bam Adebayo               =  +0.56      900  |   +1.25   67 |   -0.69  238 |   +3.10  103 |  MIA
 123  Nickeil Alexander-Walker  =  +0.54      824  |   +0.42  131 |   +0.12  155 |   +1.00  147 |  ATL
 124  Nikola Jokić              =  +0.53      910  |   -0.12  184 |   +0.64   97 |   +2.62  109 |  DEN
 125  Jordan Hawkins            =  +0.52      232  |   +0.81  100 |   -0.29  199 |   +2.28  116 |  CHI
 126  Brandon Ingram            =  +0.51      297  |   -0.48  228 |   +0.99   65 |   -5.56  254 |  LAC
 127  Joel Embiid               =  +0.51      668  |   -0.06  175 |   +0.57  104 |   +1.17  143 |  PHI
 128  Thomas Bryant             =  +0.51      276  |   +0.88   92 |   -0.38  206 |   -0.04  161 |  CLE
 129  Khaman Maluach            =  +0.50      542  |   +1.46   55 |   -0.96  266 |   -0.18  165 |  PHX
 130  Danny Wolf                =  +0.48      530  |   +0.42  130 |   +0.05  164 |   -1.62  192 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Tre Jones                 =  +0.46      547  |   -0.91  263 |   +1.37   39 |   +0.09  158 |  CHI
 132  Christian Anderson        =  +0.46      407  |   -0.22  200 |   +0.68   93 |   -1.09  180 |  CHA
 133  Georges Niang             =  +0.43      488  |   -0.00  173 |   +0.43  116 |   +1.27  138 |  GSW
 134  Emanuel Sharp             =  +0.41      445  |   -0.48  230 |   +0.90   71 |   -5.69  256 |  SAC
 135  Luka Garza                =  +0.41      342  |   +0.95   88 |   -0.54  223 |   +6.81   61 |  BOS
 136  Dillon Brooks             =  +0.40      787  |   +1.17   76 |   -0.77  245 |   -3.88  225 |  PHX
 137  Marcus Smart              =  +0.39      491  |   -0.81  256 |   +1.20   51 |   +7.79   49 |  HOU
 138  Derrick Jones Jr.         =  +0.39      668  |   -0.96  267 |   +1.35   41 |   -6.38  268 |  LAC
 139  Isaiah Collier            =  +0.38      314  |   -0.61  238 |   +0.99   66 |   -2.68  209 |  UTA
 140  Cade Cunningham           =  +0.36      524  |   +0.48  123 |   -0.12  188 |   +2.86  105 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Jake LaRavia              =  +0.35      680  |   -0.34  216 |   +0.69   90 |   +6.39   64 |  LAL
 142  Matisse Thybulle          =  +0.30      634  |   -0.04  174 |   +0.34  127 |   +7.40   53 |  LAL
 143  OG Anunoby                =  +0.26      738  |   -0.12  185 |   +0.39  123 |   +2.86  106 |  NYK
 144  Scoot Henderson           =  +0.23      675  |   -1.39  303 |   +1.62   25 |   +2.39  115 |  POR
 145  Charles Bassey            =  +0.22      445  |   -0.67  241 |   +0.89   72 |   -0.68  170 |  GSW
 146  Brook Lopez               =  +0.19      624  |   -1.23  291 |   +1.42   36 |   -5.34  249 |  LAC
 147  Walter Clayton Jr.        =  +0.18      413  |   +0.12  160 |   +0.06  161 |   +2.45  113 |  DAL
 148  Miles Bridges             =  +0.16      789  |   +0.96   85 |   -0.80  249 |   -3.23  216 |  PHX
 149  Mohamed Diawara           =  +0.15      178  |   +0.36  138 |   -0.21  197 |   +4.11   92 |  NYK
 150  Naz Reid                  =  +0.12      848  |   -0.71  249 |   +0.84   80 |   -3.36  218 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Ryan Rollins              =  +0.11      689  |   -0.95  266 |   +1.06   60 |   -6.84  273 |  MIL
 152  Norman Powell             =  +0.09      500  |   -0.31  213 |   +0.40  119 |   -5.50  252 |  CHI
 153  Kobe Sanders              =  +0.07      470  |   +0.07  166 |   -0.00  171 |   -4.30  231 |  LAC
 154  Mikel Brown Jr.           =  +0.07      602  |   -0.42  224 |   +0.49  110 |   -3.75  224 |  BKN
 155  Grant Williams            =  +0.07      277  |   +0.68  104 |   -0.62  232 |   -1.79  196 |  CHA
 156  Jevon Carter              =  +0.06      284  |   -0.22  199 |   +0.27  135 |   +2.06  122 |  ORL
 157  Isaiah Jackson            =  +0.03      410  |   +1.23   68 |   -1.20  289 |   -6.86  274 |  LAC
 158  Kyle Kuzma                =  +0.03      665  |   -0.62  239 |   +0.65   95 |   -7.45  286 |  MIL
 159  Wendell Carter Jr.        =  +0.03      787  |   -0.24  203 |   +0.28  134 |   +0.39  155 |  ORL
 160  Amen Thompson             =  +0.03      879  |   +0.60  111 |   -0.57  227 |   +7.94   47 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Donovan Mitchell          =  +0.01      913  |   +2.12   24 |   -2.11  322 |   -2.28  206 |  CLE
 162  GG Jackson                =  +0.01      180  |   +2.52   19 |   -2.51  331 |   +6.32   66 |  MEM
 163  Dennis Schröder           =  +0.01      375  |   -0.22  198 |   +0.22  142 |   -2.97  213 |  CHA
 164  Kelly Oubre Jr.           =  -0.00      654  |   +1.30   63 |   -1.30  295 |   +1.06  145 |  IND
 165  P.J. Washington           =  -0.03      672  |   -0.24  201 |   +0.21  144 |   -0.22  167 |  DAL
 166  Morez Johnson Jr.         =  -0.03      452  |   -1.00  271 |   +0.97   68 |   +0.23  157 |  DAL
 167  Jusuf Nurkić              =  -0.05      216  |   +0.81   99 |   -0.86  255 |   -4.80  242 |  UTA
 168  Buddy Hield               =  -0.05      488  |   +0.09  162 |   -0.15  190 |   -1.96  199 |  CHI
 169  Brandon Williams          =  -0.08      315  |   +3.54    1 |   -3.62  339 |   -1.84  197 |  GSW
 170  Jarrett Allen             =  -0.09      701  |   +0.48  122 |   -0.57  225 |   -2.10  201 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Jamison Battle            =  -0.09      506  |   +0.50  118 |   -0.59  229 |   +0.01  159 |  TOR
 172  Craig Porter Jr.          =  -0.10      196  |   -0.06  176 |   -0.04  179 |   -2.43  208 |  CLE
 173  Tidjane Salaün            =  -0.11      290  |   -0.08  181 |   -0.03  178 |   -3.37  219 |  CHA
 174  Baba Miller               =  -0.12      203  |   +0.50  117 |   -0.62  233 |   -4.10  228 |  LAC
 175  Ja'Kobe Walter            =  -0.12      848  |   +0.83   96 |   -0.95  264 |   -1.26  183 |  TOR
 176  Braden Smith              =  -0.13      243  |   -1.22  290 |   +1.09   57 |   -3.30  217 |  IND
 177  Rudy Gobert               =  -0.17      817  |   -1.46  307 |   +1.29   46 |   +5.76   72 |  MIN
 178  Kenrich Williams          =  -0.18      610  |   -1.31  298 |   +1.13   53 |   +1.37  137 |  OKC
 179  Max Christie              =  -0.18      374  |   -0.59  236 |   +0.41  118 |   -0.61  168 |  DAL
 180  Meleek Thomas             =  -0.19      512  |   +1.81   36 |   -2.00  319 |   -2.17  203 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Al Horford                =  -0.19      395  |   -3.43  338 |   +3.23    4 |   -2.02  200 |  GSW
 182  Ryan Conwell              =  -0.21      501  |   -0.20  195 |   -0.02  175 |   +1.41  136 |  MIA
 183  Jaylon Tyson              =  -0.22      385  |   +0.11  161 |   -0.33  201 |   -2.82  212 |  CLE
 184  Jaylen Brown              =  -0.25      557  |   -0.96  268 |   +0.71   87 |   +0.42  154 |  PHI
 185  Julian Champagnie         =  -0.25      816  |   +0.59  112 |   -0.84  253 |   +7.45   52 |  SAS
 186  Aday Mara                 =  -0.26      521  |   +0.62  108 |   -0.87  256 |   +1.87  127 |  OKC
 187  CJ McCollum               =  -0.31      369  |   -0.19  194 |   -0.12  187 |   +1.99  125 |  ATL
 188  Tre Johnson               =  -0.31      488  |   -0.27  206 |   -0.04  182 |   -5.70  258 |  WAS
 189  Kevin Huerter             =  -0.31      702  |   -2.04  326 |   +1.72   19 |   +1.67  132 |  DET
 190  Jamal Shead               =  -0.32      627  |   +0.61  109 |   -0.92  261 |   -0.89  174 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  De'Anthony Melton         =  -0.32      558  |   +1.21   72 |   -1.53  307 |   -2.39  207 |  GSW
 192  Cameron Boozer            =  -0.32      492  |   +1.23   69 |   -1.55  308 |   +4.10   93 |  MEM
 193  Ja Morant                 =  -0.33      361  |   +0.15  155 |   -0.48  215 |   +0.69  149 |  POR
 194  Trae Young                =  -0.33      951  |   -0.11  183 |   -0.22  198 |   -5.75  259 |  WAS
 195  Dylan Cardwell            =  -0.35      219  |   -0.82  257 |   +0.46  112 |   -7.53  287 |  SAC
 196  Peyton Watson             =  -0.36      651  |   -0.51  232 |   +0.15  151 |   -2.26  205 |  CLE
 197  Myron Gardner             =  -0.38      209  |   -0.28  208 |   -0.10  185 |   -0.19  166 |  MIA
 198  Quenton Jackson           =  -0.39      441  |   -0.78  255 |   +0.40  120 |   -1.17  182 |  IND
 199  Karlo Matković            =  -0.40      320  |   -0.84  258 |   +0.43  115 |   -4.72  239 |  NOP
 200  Jabari Walker             =  -0.41      335  |   -0.54  234 |   +0.13  154 |   -2.80  211 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Robert Williams III       =  -0.42      344  |   +0.72  102 |   -1.14  285 |   -1.32  186 |  POR
 202  Marcus Sasser             =  -0.42      190  |   -0.08  180 |   -0.34  202 |   -4.52  235 |  DAL
 203  Jordan Walsh              =  -0.43      397  |   -0.63  240 |   +0.20  146 |   +7.26   55 |  BOS
 204  Keon Ellis                =  -0.43      486  |   -1.11  283 |   +0.68   91 |   -4.99  244 |  BKN
 205  Jay Huff                  =  -0.43      302  |   -1.11  280 |   +0.68   94 |   -1.64  194 |  IND
 206  Michael Porter Jr.        =  -0.46      874  |   +1.15   78 |   -1.61  311 |   -3.63  222 |  NOP
 207  Kyshawn George            =  -0.46      942  |   +0.85   94 |   -1.32  296 |   -5.56  253 |  WAS
 208  Svi Mykhailiuk            =  -0.47      482  |   -0.26  205 |   -0.21  196 |   -5.91  266 |  UTA
 209  Yves Missi                =  -0.47      344  |   -0.67  243 |   +0.20  145 |   -5.76  260 |  NOP
 210  Luguentz Dort             =  -0.48      600  |   +0.49  119 |   -0.98  271 |   -0.18  164 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Jarred Vanderbilt         =  -0.49      200  |   -1.05  273 |   +0.56  105 |   -1.30  185 |  LAL
 212  Jordan McLaughlin         =  -0.50      237  |   -1.00  272 |   +0.50  107 |   +0.23  156 |  SAS
 213  T.J. McConnell            =  -0.51      208  |   -0.15  187 |   -0.36  204 |   -3.97  226 |  IND
 214  Tyrese Maxey              =  -0.51      947  |   +0.28  144 |   -0.79  246 |   -1.04  177 |  PHI
 215  Anthony Davis             =  -0.52      832  |   +0.45  127 |   -0.97  268 |   -5.86  264 |  WAS
 216  Adem Bona                 =  -0.53      276  |   -0.37  222 |   -0.15  191 |   -4.65  237 |  PHI
 217  Caleb Martin              =  -0.54      434  |   +1.32   62 |   -1.87  315 |   +1.24  141 |  DAL
 218  Brayden Burries           =  -0.55      699  |   +0.28  143 |   -0.83  252 |   -8.70  298 |  MIL
 219  Micah Peavy               =  -0.57      303  |   -0.87  260 |   +0.30  130 |   -0.83  173 |  OKC
 220  Ivica Zubac               =  -0.57      569  |   -0.06  177 |   -0.51  220 |   -1.27  184 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Javon Small               =  -0.60      389  |   +1.96   30 |   -2.56  332 |   +1.79  129 |  MEM
 222  Moussa Diabaté            =  -0.63      683  |   -1.93  324 |   +1.29   47 |   -5.05  245 |  CHA
 223  Trevon Brazile            =  -0.65      450  |   -0.74  253 |   +0.10  158 |   -3.18  215 |  DEN
 224  AJ Dybantsa               =  -0.66      826  |   -0.32  215 |   -0.34  203 |   -7.14  278 |  WAS
 225  Jalen Smith               =  -0.67      613  |   +0.37  137 |   -1.03  276 |   -7.18  280 |  CHI
 226  Evan Mobley               =  -0.67      545  |   -0.16  190 |   -0.51  221 |   -4.06  227 |  CLE
 227  Jaylen Wells              =  -0.70      746  |   -2.39  332 |   +1.69   21 |   +2.10  121 |  MEM
 228  Domantas Sabonis          =  -0.76      785  |   +0.20  151 |   -0.96  267 |  -10.43  310 |  SAC
 229  Zaccharie Risacher        =  -0.76      621  |   -1.86  321 |   +1.10   56 |   -1.43  190 |  DAL
 230  Keaton Wagler             =  -0.76      547  |   -1.19  287 |   +0.43  117 |   -5.69  257 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Obi Toppin                =  -0.77      488  |   +0.00  172 |   -0.77  244 |   -1.45  191 |  IND
 232  Kentavious Caldwell-Pope  =  -0.78      671  |   +0.14  156 |   -0.92  260 |   -2.20  204 |  PHI
 233  Terrence Shannon Jr       =  -0.80      544  |   +0.05  168 |   -0.85  254 |   +3.13  102 |  MIN
 234  Kris Dunn                 =  -0.81      595  |   -1.11  281 |   +0.30  132 |   -7.16  279 |  LAC
 235  Pelle Larsson             =  -0.82      640  |   -1.41  304 |   +0.59  103 |   +2.02  124 |  MIA
 236  Dominick Barlow           =  -0.83      185  |   -1.09  278 |   +0.27  136 |   -5.80  262 |  PHI
 237  Brice Sensabaugh          =  -0.85      609  |   -0.35  219 |   -0.50  219 |   -6.65  272 |  UTA
 238  Brandon Miller            =  -0.85      747  |   -0.29  210 |   -0.56  224 |   -4.68  238 |  CHA
 239  Khris Middleton           =  -0.88      293  |   -0.45  226 |   -0.43  212 |   -8.01  290 |  WAS
 240  Egor Dëmin                =  -0.89      444  |   +1.28   65 |   -2.17  325 |   -5.33  248 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Bones Hyland              =  -0.93      503  |   +0.89   91 |   -1.82  314 |   +2.58  110 |  MIN
 242  Sandro Mamukelashvili     =  -0.93      559  |   +0.32  141 |   -1.26  293 |   +1.94  126 |  LAL
 243  Immanuel Quickley         =  -0.95      783  |   -0.48  229 |   -0.47  214 |   -2.12  202 |  TOR
 244  Julius Randle             =  -0.97      918  |   +0.56  114 |   -1.53  306 |   -4.77  240 |  BKN
 245  Tyrese Proctor            =  -0.97      484  |   +0.26  146 |   -1.22  291 |   -4.57  236 |  CLE
 246  Jalen Brunson             =  -0.98      985  |   -0.50  231 |   -0.48  216 |   +0.82  148 |  NYK
 247  Anthony Black             =  -0.98      691  |   -0.08  182 |   -0.90  258 |   -1.33  187 |  ORL
 248  Darryn Peterson           =  -1.00      826  |   -0.99  269 |   -0.00  172 |   -7.92  288 |  UTA
 249  Will Richard              =  -1.01      435  |   +0.01  171 |   -1.02  275 |   -4.79  241 |  GSW
 250  Jase Richardson           =  -1.02      264  |   -1.23  292 |   +0.22  143 |   -4.82  243 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Anfernee Simons           =  -1.02      610  |   -0.59  237 |   -0.42  211 |   -2.69  210 |  PHI
 252  De'Andre Hunter           =  -1.03      825  |   -1.10  279 |   +0.08  160 |  -10.05  304 |  SAC
 253  Saddiq Bey                =  -1.03      844  |   +0.49  121 |   -1.52  305 |   -5.24  247 |  NOP
 254  Josh Giddey               =  -1.04      718  |   +0.97   84 |   -2.02  321 |   -7.40  285 |  CHI
 255  Jared McCain              =  -1.05      771  |   +0.38  134 |   -1.43  299 |   -0.06  162 |  OKC
 256  Draymond Green            =  -1.05      546  |   -2.69  337 |   +1.64   24 |   -4.49  233 |  GSW
 257  Jose Alvarado             =  -1.06      225  |   -1.25  294 |   +0.18  148 |   -5.21  246 |  NYK
 258  Jarace Walker             =  -1.06      354  |   -1.50  309 |   +0.44  114 |   -3.05  214 |  IND
 259  Bub Carrington            =  -1.08      330  |   +0.04  169 |   -1.13  283 |   -7.97  289 |  WAS
 260  Ousmane Dieng             =  -1.10      320  |   +1.17   77 |   -2.27  328 |  -10.14  305 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Hugo González             =  -1.10      418  |   -1.90  322 |   +0.79   83 |   +2.55  111 |  BOS
 262  Carter Bryant             =  -1.11      427  |   -0.48  227 |   -0.63  235 |   +1.44  135 |  SAS
 263  Jordan Poole              =  -1.13      486  |   +0.08  164 |   -1.21  290 |   -7.14  277 |  BKN
 264  Trey Murphy III           =  -1.14      634  |   -0.16  191 |   -0.97  270 |   -6.52  270 |  BKN
 265  Tim Hardaway Jr.          =  -1.15      199  |   -0.21  197 |   -0.94  263 |   -4.34  232 |  MIA
 266  Miles McBride             =  -1.15      378  |   -0.69  246 |   -0.46  213 |   -1.06  179 |  NYK
 267  Leaky Black               =  -1.16      370  |   -1.78  319 |   +0.62  100 |  -10.56  313 |  SAC
 268  Mikal Bridges             =  -1.18      831  |   -1.33  300 |   +0.15  152 |   +0.42  153 |  NYK
 269  LJ Cryer                  =  -1.21      178  |   +0.21  150 |   -1.42  298 |  -10.44  311 |  GSW
 270  Jayson Kent               =  -1.27      230  |   -0.88  262 |   -0.38  207 |   -5.66  255 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Josh Okogie               =  -1.27      457  |   -2.62  336 |   +1.35   40 |   -9.11  299 |  UTA
 272  Andre Drummond            =  -1.27      281  |   -1.62  315 |   +0.35  126 |   -4.18  229 |  NYK
 273  Jalen Johnson             =  -1.28      694  |   -1.28  296 |   +0.00  170 |   -1.77  195 |  ATL
 274  Jaime Jaquez Jr.          =  -1.36      664  |   -0.35  220 |   -1.00  272 |  -10.39  308 |  MIL
 275  Jaylin Williams           =  -1.36      207  |   -0.35  217 |   -1.02  273 |   -6.60  271 |  OKC
 276  Ronald Holland II         =  -1.38      398  |   -1.36  302 |   -0.02  177 |   -1.40  189 |  DET
 277  Ziaire Williams           =  -1.40      523  |   +0.81   98 |   -2.21  326 |   +1.70  131 |  LAL
 278  Deandre Ayton             =  -1.41      291  |   -0.70  247 |   -0.71  240 |  -10.18  306 |  WAS
 279  Mitchell Robinson         =  -1.43      392  |   -1.55  310 |   +0.11  156 |   +2.13  118 |  BOS
 280  Isaiah Stewart            =  -1.45      436  |   -1.71  317 |   +0.27  137 |   -1.34  188 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Keyonte George            =  -1.48      949  |   -0.39  223 |   -1.09  279 |   -8.35  295 |  UTA
 282  Isaac Okoro               =  -1.49      687  |   -1.34  301 |   -0.16  192 |   -7.23  282 |  CHI
 283  Caleb Wilson              =  -1.56      307  |   +0.03  170 |   -1.60  310 |  -11.94  319 |  CHI
 284  Oso Ighodaro              =  -1.60      567  |   -1.29  297 |   -0.31  200 |   -6.43  269 |  PHX
 285  Kel'el Ware               =  -1.63      658  |   -0.72  250 |   -0.91  259 |  -10.20  307 |  MIL
 286  Rui Hachimura             =  -1.64      653  |   -0.52  233 |   -1.12  282 |   -9.83  301 |  LAC
 287  Marvin Bagley III         =  -1.65      318  |   -0.21  196 |   -1.44  300 |   -9.87  302 |  DEN
 288  Malik Monk                =  -1.66      350  |   -0.94  265 |   -0.73  241 |  -13.32  327 |  SAC
 289  Collin Sexton             =  -1.69      452  |   -1.06  274 |   -0.62  234 |   -1.16  181 |  LAL
 290  Nikola Vučević            =  -1.69      307  |   -0.67  242 |   -1.02  274 |   -5.85  263 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Zach LaVine               =  -1.74      615  |   -0.35  218 |   -1.39  297 |  -12.66  323 |  SAC
 292  Chaney Johnson            =  -1.77      248  |   -2.56  335 |   +0.78   84 |  -14.52  330 |  BKN
 293  RJ Barrett                =  -1.79      601  |   -1.21  289 |   -0.58  228 |   -5.77  261 |  TOR
 294  Myles Turner              =  -1.81      497  |   -1.92  323 |   +0.11  157 |  -12.55  322 |  MIL
 295  Aaron Nesmith             =  -1.83      688  |   -1.14  284 |   -0.70  239 |   -3.56  221 |  IND
 296  Nolan Traore              =  -1.84      312  |   +0.17  153 |   -2.01  320 |  -10.76  314 |  BKN
 297  AJ Green                  =  -1.87      440  |   -1.07  275 |   -0.79  248 |  -12.23  320 |  MIL
 298  John Collins              =  -1.88      701  |   -1.20  288 |   -0.67  237 |   -1.06  178 |  DET
 299  Moritz Wagner             =  -1.88      296  |   -1.25  293 |   -0.63  236 |  -12.83  325 |  BKN
 300  Tyler Herro               =  -1.88      822  |   +0.59  113 |   -2.47  330 |  -10.85  315 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Royce O'Neale             =  -1.92      350  |   -1.55  311 |   -0.36  205 |  -10.46  312 |  CHA
 302  Jock Landale              =  -1.93      196  |   -0.74  252 |   -1.19  286 |  -11.43  318 |  ATL
 303  Noah Clowney              =  -1.96      633  |   -0.15  186 |   -1.81  313 |   -8.29  294 |  BKN
 304  Max Strus                 =  -2.00      485  |   -1.43  306 |   -0.57  226 |  -11.22  316 |  LAC
 305  Bogdan Bogdanović         =  -2.09      284  |   +0.15  154 |   -2.24  327 |   -3.50  220 |  HOU
 306  Harrison Barnes           =  -2.10      351  |   -1.93  325 |   -0.18  194 |   -0.98  175 |  SAS
 307  Matas Buzelis             =  -2.12      763  |   -0.15  188 |   -1.97  318 |   -8.16  292 |  CHI
 308  Darius Acuff Jr.          =  -2.13      958  |   -1.09  277 |   -1.04  277 |  -11.26  317 |  SAC
 309  Keegan Murray             =  -2.13      522  |   -1.00  270 |   -1.13  284 |  -12.88  326 |  SAC
 310  Jaxson Hayes              =  -2.22      574  |   -2.48  334 |   +0.26  138 |  -12.47  321 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Spencer Jones             =  -2.22      195  |   -1.15  286 |   -1.08  278 |  -19.47  337 |  DEN
 312  Grayson Allen             =  -2.24      621  |   -0.77  254 |   -1.48  302 |   -7.10  276 |  CHA
 313  DeMar DeRozan             =  -2.28      502  |   -1.08  276 |   -1.20  288 |   -8.03  291 |  DEN
 314  Bennedict Mathurin        =  -2.30      189  |   -1.57  312 |   -0.73  242 |  -15.92  335 |  NOP
 315  Sion James                =  -2.34      575  |   -2.19  331 |   -0.14  189 |   -8.20  293 |  CHA
 316  Leonard Miller            =  -2.36      196  |   -1.41  305 |   -0.95  265 |  -15.85  334 |  CHI
 317  Will Riley                =  -2.38      297  |   -1.79  320 |   -0.59  231 |  -15.82  333 |  WAS
 318  Bilal Coulibaly           =  -2.49      643  |   -1.60  313 |   -0.90  257 |   -9.77  300 |  WAS
 319  Derik Queen               =  -2.52      632  |   -1.27  295 |   -1.24  292 |   -8.37  296 |  NOP
 320  Naji Marshall             =  -2.58      529  |   -2.41  333 |   -0.17  193 |   -5.86  265 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Jamal Cain                =  -2.60      248  |   -2.10  329 |   -0.49  218 |  -12.72  324 |  ORL
 322  Kingston Flemings         =  -2.61      550  |   -0.67  244 |   -1.94  316 |   -5.93  267 |  ATL
 323  Jalen Green               =  -2.62      730  |   -1.14  285 |   -1.48  303 |   -8.66  297 |  NOP
 324  Payton Pritchard          =  -2.64      710  |   -2.11  330 |   -0.53  222 |   +1.02  146 |  BOS
 325  Mario Hezonja             =  -2.79      411  |   -1.11  282 |   -1.68  312 |   -9.92  303 |  CLE
 326  Kasparas Jakučionis       =  -2.82      339  |   -1.62  314 |   -1.20  287 |  -16.58  336 |  MIL
 327  Darius Garland            =  -2.84      832  |   -0.24  202 |   -2.60  333 |  -10.41  309 |  LAC
 328  Devin Booker              =  -2.86      946  |   -0.74  251 |   -2.12  323 |   -6.98  275 |  PHX
 329  Nate Ament                =  -2.90      478  |   +0.08  165 |   -2.97  336 |  -15.34  332 |  MIL
 330  Jeremiah Fears            =  -2.91      886  |   -0.16  189 |   -2.75  335 |   -7.37  284 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 18
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Precious Achiuwa          =  -2.94      538  |   -1.47  308 |   -1.47  301 |  -15.08  331 |  SAC
 332  Andrew Wiggins            =  -3.16      627  |   +0.12  159 |   -3.29  338 |   -4.49  234 |  MIA
 333  Dejounte Murray           =  -3.23      391  |   -0.93  264 |   -2.30  329 |  -13.53  328 |  PHX
 334  Nique Clifford            =  -3.30      280  |   -1.72  318 |   -1.58  309 |  -13.78  329 |  OKC
 335  Luke Kornet               =  -3.48      384  |   -0.86  259 |   -2.62  334 |   -7.29  283 |  SAS
 336  Yaxel Lendeborg           =  -3.53      858  |   -0.31  212 |   -3.22  337 |   -7.19  281 |  GSW
 337  Sidy Cissoko              =  -3.80      693  |   -4.11  339 |   +0.30  131 |   -5.35  250 |  POR
 338  Lauri Markkanen           =  -3.83      387  |   -1.67  316 |   -2.15  324 |  -19.55  338 |  UTA
 339  Tyus Jones                =  -4.05      187  |   -2.08  328 |   -1.97  317 |  -30.71  339 |  DEN
```
