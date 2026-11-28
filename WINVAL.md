# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-11-27. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 November 27 Friday, 280 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 122+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.7 points
per 48 minutes; pace = 98.1 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.47      585  |   +2.33   12 |   +4.14    1 |  +24.41    1 |  SAS
   2  De'Aaron Fox              =  +5.53      494  |   +2.05   19 |   +3.47    5 |  +23.97    2 |  SAS
   3  Alex Caruso               =  +4.81      257  |   +0.95   69 |   +3.86    3 |  +21.72    3 |  OKC
   4  Landry Shamet             =  +4.30      526  |   +1.48   44 |   +2.82   10 |  +14.70   11 |  NYK
   5  Neemias Queta             =  +3.97      430  |   +1.08   64 |   +2.89    9 |  +19.47    5 |  BOS
   6  Jabari Smith Jr.          =  +3.67      625  |   +2.52    7 |   +1.15   42 |  +12.92   19 |  HOU
   7  Dylan Harper              =  +3.50      499  |   +1.83   30 |   +1.67   22 |  +18.20    6 |  SAS
   8  Stephen Curry             =  +3.50      265  |   +0.12  145 |   +3.38    6 |  +12.69   21 |  GSW
   9  Jaden McDaniels           =  +3.49      678  |   +1.50   41 |   +1.99   18 |  +13.10   17 |  MIN
  10  Sam Hauser                =  +3.34      405  |   +2.12   15 |   +1.22   38 |  +18.06    7 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Luka Dončić               =  +3.30      617  |   +2.79    2 |   +0.51  103 |  +12.51   24 |  LAL
  12  Cam Spencer               =  +3.30      463  |   +1.91   27 |   +1.38   31 |  +14.19   12 |  MEM
  13  Zach Edey                 =  +3.28      317  |   -0.73  243 |   +4.01    2 |  +16.80    9 |  MEM
  14  Paul Reed                 =  +3.24      465  |   +1.44   45 |   +1.80   19 |  +13.30   16 |  DET
  15  Cooper Flagg              =  +3.22      608  |   +1.15   60 |   +2.06   15 |   +7.41   69 |  DAL
  16  Donovan Clingan           =  +3.18      498  |   +1.63   35 |   +1.55   24 |  +11.62   30 |  POR
  17  Austin Reaves             =  +3.03      459  |   +2.48   10 |   +0.55   94 |  +12.99   18 |  LAL
  18  Walker Kessler            =  +2.84      564  |   +2.31   13 |   +0.52   99 |  +11.88   28 |  LAL
  19  Karl-Anthony Towns        =  +2.82      587  |   +1.62   37 |   +1.20   39 |  +10.23   39 |  NYK
  20  Derrick White             =  +2.82      541  |   +1.50   42 |   +1.32   34 |  +13.50   14 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Paul George               =  +2.75      484  |   +1.93   25 |   +0.82   75 |  +15.02   10 |  BOS
  22  Dyson Daniels             =  +2.73      575  |   -0.38  205 |   +3.10    7 |   +7.43   68 |  ATL
  23  Jrue Holiday              =  +2.70      527  |   +2.59    5 |   +0.10  148 |   +9.41   51 |  POR
  24  Daniss Jenkins            =  +2.69      550  |   +0.50  109 |   +2.19   14 |   +9.26   52 |  DET
  25  Kevin Durant              =  +2.67      637  |   +2.18   14 |   +0.49  105 |  +10.88   33 |  HOU
  26  Damian Lillard            =  +2.65      540  |   +1.26   55 |   +1.38   32 |   +9.77   44 |  POR
  27  Jamal Murray              =  +2.60      626  |   +2.08   18 |   +0.52  100 |   +8.52   61 |  DEN
  28  Daniel Gafford            =  +2.55      426  |   +2.50    9 |   +0.05  160 |   +9.00   54 |  DAL
  29  Ajay Mitchell             =  +2.47      479  |   +1.07   65 |   +1.39   30 |   +6.88   76 |  OKC
  30  Ayo Dosunmu               =  +2.45      642  |   -0.45  214 |   +2.90    8 |  +11.20   32 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Fred VanVleet             =  +2.42      486  |   +1.87   29 |   +0.55   93 |  +12.39   25 |  HOU
  32  Kyrie Irving              =  +2.34      464  |   +2.00   21 |   +0.35  120 |   +7.31   72 |  DAL
  33  Cameron Johnson           =  +2.25      410  |   +2.55    6 |   -0.30  197 |   +9.47   49 |  DEN
  34  Allen Graves              =  +2.22      320  |   +1.52   40 |   +0.70   84 |   +9.95   41 |  TOR
  35  Goga Bitadze              =  +2.18      197  |   +1.66   34 |   +0.51  102 |  +11.64   29 |  ORL
  36  Christian Braun           =  +2.17      569  |   +1.34   50 |   +0.83   73 |   +8.52   62 |  DEN
  37  LaMelo Ball               =  +2.13      542  |   -0.15  179 |   +2.28   12 |  +12.62   23 |  MIN
  38  Luke Kennard              =  +2.08      286  |   +2.63    4 |   -0.55  217 |   +9.63   46 |  PHX
  39  Ausar Thompson            =  +2.05      496  |   +0.75   87 |   +1.30   35 |   +8.40   63 |  DET
  40  Alperen Sengun            =  +2.04      558  |   +2.03   20 |   +0.01  167 |  +10.43   37 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Deni Avdija               =  +2.03      562  |   +2.09   16 |   -0.06  175 |   +9.14   53 |  POR
  42  Jonathan Kuminga          =  +1.99      595  |   +0.75   86 |   +1.24   36 |  +11.25   31 |  MIN
  43  Cedric Coward             =  +1.98      545  |   +2.51    8 |   -0.53  213 |  +10.30   38 |  MEM
  44  Ryan Dunn                 =  +1.98      275  |   +0.95   70 |   +1.03   54 |   +9.53   48 |  PHX
  45  Collin Gillespie          =  +1.84      449  |   +0.68   92 |   +1.16   41 |   +5.79   88 |  PHX
  46  Anthony Edwards           =  +1.79      135  |   +0.68   90 |   +1.11   45 |  +21.15    4 |  MIN
  47  Joan Beringer             =  +1.76      335  |   +1.95   24 |   -0.19  185 |  +10.65   36 |  MIN
  48  Jordan Goodwin            =  +1.73      288  |   +1.76   32 |   -0.03  172 |   +8.87   55 |  PHX
  49  Jayson Tatum              =  +1.72      590  |   +0.08  150 |   +1.64   23 |   +9.89   42 |  BOS
  50  Joel Embiid               =  +1.71      476  |   +0.31  123 |   +1.39   29 |   +7.17   73 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Alijah Martin             =  +1.69      203  |   +0.29  125 |   +1.39   28 |   +9.74   45 |  TOR
  52  Corey Kispert             =  +1.68      138  |   +0.71   88 |   +0.96   57 |  +17.05    8 |  ATL
  53  Giannis Antetokounmpo     =  +1.66      551  |   +1.54   39 |   +0.12  145 |   +3.91  113 |  MIA
  54  VJ Edgecombe              =  +1.55      651  |   +1.05   66 |   +0.50  104 |   +5.59   89 |  PHI
  55  Patrick Williams          =  +1.50      221  |   +0.40  118 |   +1.10   46 |   +5.85   87 |  CHI
  56  Jaylen Wells              =  +1.50      526  |   -0.54  222 |   +2.04   17 |   +8.87   56 |  MEM
  57  Sam Merrill               =  +1.41      305  |   +0.82   83 |   +0.59   89 |   +4.92   97 |  CLE
  58  Andrew Nembhard           =  +1.39      489  |   +1.63   36 |   -0.24  191 |   +0.47  152 |  IND
  59  Taylor Hendricks          =  +1.38      249  |   +1.98   23 |   -0.60  224 |  +11.96   27 |  MEM
  60  Devin Vassell             =  +1.37      558  |   -0.07  171 |   +1.43   27 |  +12.66   22 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Trey Lyles                =  +1.34      385  |   +1.27   52 |   +0.07  154 |   +9.85   43 |  MIN
  62  Georges Niang             =  +1.33      343  |   -0.04  168 |   +1.37   33 |   +3.97  112 |  GSW
  63  Klay Thompson             =  +1.32      412  |   +1.92   26 |   -0.60  222 |   +4.69  101 |  MIA
  64  Olivier-Maxence Prosper   =  +1.27      183  |   +0.94   74 |   +0.33  124 |  +13.38   15 |  MEM
  65  Josh Green                =  +1.27      365  |   +0.58  105 |   +0.69   85 |   -2.18  185 |  UTA
  66  Jerami Grant              =  +1.27      332  |   +1.49   43 |   -0.22  189 |   +9.95   40 |  MEM
  67  Marcus Smart              =  +1.26      275  |   +0.10  148 |   +1.17   40 |  +10.70   35 |  HOU
  68  Isaiah Hartenstein        =  +1.25      487  |   +1.39   46 |   -0.14  183 |   +3.77  114 |  OKC
  69  Duncan Robinson           =  +1.23      367  |   +1.27   54 |   -0.04  174 |   +7.97   65 |  DET
  70  Shai Gilgeous-Alexander   =  +1.22      611  |   +1.99   22 |   -0.77  242 |   +3.70  115 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Stephon Castle            =  +1.21      608  |   +0.85   80 |   +0.37  116 |  +12.22   26 |  SAS
  72  Zion Williamson           =  +1.21      590  |   +2.08   17 |   -0.87  251 |   -1.75  182 |  NOP
  73  Toumani Camara            =  +1.21      570  |   +0.84   81 |   +0.37  115 |   +7.35   70 |  POR
  74  Herbert Jones             =  +1.19      503  |   -1.58  308 |   +2.77   11 |   -0.95  168 |  NOP
  75  Isaiah Joe                =  +1.18      158  |   +0.45  113 |   +0.73   80 |  +12.88   20 |  DET
  76  Gui Santos                =  +1.17      301  |   +2.78    3 |   -1.61  305 |   +2.44  130 |  GSW
  77  Jaylen Clark              =  +1.16      163  |   +0.29  127 |   +0.87   69 |  +13.96   13 |  MIN
  78  Jaylon Tyson              =  +1.16      232  |   +1.18   59 |   -0.02  171 |   +4.38  107 |  CLE
  79  Onyeka Okongwu            =  +1.15      558  |   +0.57  107 |   +0.58   90 |   +4.20  110 |  ATL
  80  Matisse Thybulle          =  +1.09      469  |   +0.44  116 |   +0.66   86 |   +9.45   50 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Javonte Green             =  +1.08      356  |   +0.16  138 |   +0.92   64 |   +8.13   64 |  DET
  82  Trendon Watford           =  +1.08      125  |   -0.63  231 |   +1.70   21 |   +4.96   95 |  NOP
  83  Noa Essengue              =  +1.05      208  |   +0.95   71 |   +0.11  147 |   +2.78  125 |  CHI
  84  Thomas Bryant             =  +1.02      188  |   +1.10   63 |   -0.08  179 |   +6.08   81 |  CLE
  85  Keldon Johnson            =  +1.02      485  |   +0.12  146 |   +0.90   66 |   +8.64   60 |  SAS
  86  Gary Payton II            =  +0.99      242  |   -0.01  161 |   +1.00   55 |   +4.51  105 |  GSW
  87  Brook Lopez               =  +0.99      436  |   -0.55  223 |   +1.54   25 |   -2.11  184 |  LAC
  88  Graham Ike                =  +0.98      123  |   +0.04  157 |   +0.94   61 |   +9.56   47 |  GSW
  89  Gradey Dick               =  +0.97      244  |   +0.15  141 |   +0.82   74 |   +3.03  122 |  LAC
  90  Jalen Slawson             =  +0.91      251  |   +0.53  108 |   +0.38  114 |   +2.77  126 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Ryan Conwell              =  +0.91      299  |   +0.48  110 |   +0.43  110 |   +4.59  102 |  MIA
  92  Aaron Gordon              =  +0.90      494  |   +0.57  106 |   +0.33  122 |   +6.61   78 |  DEN
  93  Emanuel Sharp             =  +0.88      305  |   +0.08  149 |   +0.79   76 |   -3.63  202 |  SAC
  94  Nic Claxton               =  +0.86      176  |   -0.08  173 |   +0.94   59 |   +5.88   85 |  CHI
  95  Josh Dix                  =  +0.84      168  |   +0.38  119 |   +0.46  108 |   +5.55   91 |  OKC
  96  Sandro Mamukelashvili     =  +0.84      419  |   +1.28   51 |   -0.45  209 |   +6.99   74 |  LAL
  97  Mo Bamba                  =  +0.83      323  |   +0.28  129 |   +0.56   92 |   -1.68  180 |  UTA
  98  Nikola Jokić              =  +0.79      626  |   +0.59  103 |   +0.20  134 |   +4.93   96 |  DEN
  99  Brandin Podziemski        =  +0.78      553  |   +0.18  137 |   +0.61   88 |   -1.00  170 |  GSW
 100  Kobe Sanders              =  +0.73      349  |   +0.63   96 |   +0.10  150 |   -0.80  167 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Quentin Grimes            =  +0.72      492  |   -0.34  201 |   +1.06   50 |   +7.58   66 |  LAL
 102  Aaron Wiggins             =  +0.71      462  |   -0.13  176 |   +0.85   72 |   +3.49  118 |  ATL
 103  Nikola Jović              =  +0.68      129  |   +0.27  131 |   +0.41  111 |   +6.22   80 |  MIA
 104  Kris Murray               =  +0.68      226  |   -1.36  298 |   +2.04   16 |  +10.74   34 |  MEM
 105  Ty Jerome                 =  +0.67      445  |   +0.95   72 |   -0.27  195 |   +6.78   77 |  MEM
 106  Robert Williams III       =  +0.61      265  |   +1.57   38 |   -0.95  260 |   +5.20   93 |  POR
 107  Zuby Ejiofor              =  +0.61      150  |   -0.25  191 |   +0.86   71 |   +8.83   59 |  ATL
 108  Davion Mitchell           =  +0.60      643  |   +1.21   56 |   -0.60  226 |   +1.67  140 |  MIA
 109  Jayson Kent               =  +0.59      123  |   -0.63  232 |   +1.22   37 |   +7.31   71 |  POR
 110  Charles Bassey            =  +0.58      279  |   -0.56  225 |   +1.14   44 |   -0.32  159 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Tyler Kolek               =  +0.57      214  |   +0.33  122 |   +0.24  129 |   +8.84   58 |  NYK
 112  Tyrese Haliburton         =  +0.56      132  |   +0.22  132 |   +0.34  121 |   +5.58   90 |  IND
 113  Jalen Brunson             =  +0.56      657  |   +0.35  120 |   +0.21  131 |   +4.74   99 |  NYK
 114  Brandon Williams          =  +0.55      188  |   +3.00    1 |   -2.45  323 |   +2.00  138 |  GSW
 115  Bobby Portis Jr.          =  +0.53      348  |   +0.13  142 |   +0.39  113 |   +2.04  137 |  MIA
 116  Jakob Poeltl              =  +0.52      398  |   +0.61  100 |   -0.09  180 |   +2.28  133 |  TOR
 117  Santi Aldama              =  +0.51      126  |   +0.45  115 |   +0.06  156 |   +5.91   84 |  DAL
 118  Tyrese Proctor            =  +0.51      366  |   +1.88   28 |   -1.37  291 |   +1.02  147 |  CLE
 119  LeBron James              =  +0.47      516  |   +0.43  117 |   +0.04  161 |   +3.11  121 |  PHI
 120  Franz Wagner              =  +0.47      621  |   +0.93   76 |   -0.46  210 |   -1.56  176 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Rudy Gobert               =  +0.43      565  |   -1.82  319 |   +2.25   13 |   +8.84   57 |  MIN
 122  Bam Adebayo               =  +0.42      594  |   +1.20   57 |   -0.78  243 |   +1.44  142 |  MIA
 123  Braden Smith              =  +0.41      198  |   -0.54  220 |   +0.95   58 |   -1.84  183 |  IND
 124  Christian Anderson        =  +0.39      248  |   -0.16  181 |   +0.55   95 |   -2.78  193 |  CHA
 125  Nickeil Alexander-Walker  =  +0.39      569  |   -0.37  204 |   +0.76   78 |   +2.32  132 |  ATL
 126  Kentavious Caldwell-Pope  =  +0.38      471  |   +1.35   49 |   -0.97  262 |   +3.25  120 |  PHI
 127  Desmond Bane              =  +0.37      556  |   +0.94   73 |   -0.58  221 |   -1.35  174 |  ORL
 128  OG Anunoby                =  +0.33      510  |   +0.06  154 |   +0.28  127 |   +5.16   94 |  NYK
 129  Jose Alvarado             =  +0.33      144  |   -0.20  187 |   +0.53   98 |   +4.59  103 |  NYK
 130  AJ Dybantsa               =  +0.30      515  |   +0.30  124 |   +0.01  168 |   -3.85  209 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Donovan Mitchell          =  +0.30      598  |   +1.74   33 |   -1.44  299 |   -0.20  157 |  CLE
 132  Peyton Watson             =  +0.26      415  |   -0.82  256 |   +1.08   47 |   +0.15  155 |  CLE
 133  Aday Mara                 =  +0.26      359  |   +0.20  133 |   +0.06  157 |   +2.57  128 |  OKC
 134  Bennett Stirtz            =  +0.25      369  |   +0.06  152 |   +0.19  136 |   +1.69  139 |  OKC
 135  Ronald Holland II         =  +0.24      238  |   -0.69  238 |   +0.93   62 |   +6.23   79 |  DET
 136  Al Horford                =  +0.24      271  |   -3.38  330 |   +3.62    4 |   -1.63  178 |  GSW
 137  Anthony Black             =  +0.18      460  |   +0.19  136 |   -0.01  170 |   -1.54  175 |  ORL
 138  Luka Garza                =  +0.17      254  |   +0.16  139 |   +0.01  166 |   +5.91   83 |  BOS
 139  Zaccharie Risacher        =  +0.16      460  |   -1.29  291 |   +1.45   26 |   +0.43  153 |  DAL
 140  Craig Porter Jr.          =  +0.15      153  |   -0.34  202 |   +0.49  106 |   +0.64  150 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Reed Sheppard             =  +0.12      316  |   +0.87   79 |   -0.75  237 |   +5.85   86 |  HOU
 142  Ryan Kalkbrenner          =  +0.12      281  |   +1.27   53 |   -1.15  281 |   -4.63  219 |  CHA
 143  Day'Ron Sharpe            =  +0.11      434  |   +1.36   48 |   -1.25  287 |   -4.58  217 |  BKN
 144  Larry Nance Jr.           =  +0.11      224  |   -0.66  236 |   +0.77   77 |   -0.76  166 |  IND
 145  Jaylen Brown              =  +0.09      532  |   -0.64  233 |   +0.72   81 |   +2.68  127 |  PHI
 146  Terrence Shannon Jr       =  +0.07      395  |   +0.69   89 |   -0.62  228 |   +5.30   92 |  MIN
 147  GG Jackson                =  +0.03      180  |   +2.40   11 |   -2.37  322 |   +6.90   75 |  MEM
 148  James Harden              =  +0.03      609  |   +0.11  147 |   -0.07  178 |   -0.96  169 |  CLE
 149  Tre Jones                 =  -0.00      349  |   -0.88  261 |   +0.88   68 |   -3.21  199 |  CHI
 150  Kenrich Williams          =  -0.01      410  |   -0.87  260 |   +0.87   70 |   +1.39  146 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Scottie Barnes            =  -0.01      448  |   -0.14  178 |   +0.13  142 |   -0.43  161 |  TOR
 152  Ryan Rollins              =  -0.03      430  |   -1.07  279 |   +1.04   53 |   -6.61  243 |  MIL
 153  Anfernee Simons           =  -0.05      445  |   -0.05  169 |   -0.00  169 |   +2.05  136 |  PHI
 154  Kyle Filipowski           =  -0.06      132  |   -0.17  183 |   +0.11  146 |   -3.84  206 |  UTA
 155  Immanuel Quickley         =  -0.06      519  |   -0.20  186 |   +0.14  140 |   -0.67  164 |  TOR
 156  Josh Okogie               =  -0.10      341  |   -1.17  284 |   +1.07   49 |   -5.97  237 |  UTA
 157  Caleb Martin              =  -0.11      330  |   +0.82   84 |   -0.93  257 |   +2.18  135 |  DAL
 158  Cade Cunningham           =  -0.11      524  |   +0.64   95 |   -0.75  238 |   +2.43  131 |  DET
 159  Egor Dëmin                =  -0.12      282  |   +1.01   67 |   -1.13  280 |   -3.85  208 |  BKN
 160  Evan Mobley               =  -0.13      385  |   -0.19  185 |   +0.05  159 |   -1.61  177 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Payton Pritchard          =  -0.14      533  |   -0.68  237 |   +0.54   96 |   +6.00   82 |  BOS
 162  Scoot Henderson           =  -0.15      449  |   -1.29  293 |   +1.14   43 |   +3.47  119 |  POR
 163  Micah Peavy               =  -0.15      236  |   -0.27  193 |   +0.12  144 |   -0.37  160 |  OKC
 164  Will Richard              =  -0.17      353  |   +0.05  155 |   -0.22  187 |   -2.93  195 |  GSW
 165  Anthony Davis             =  -0.17      581  |   +0.63   97 |   -0.81  246 |   -2.99  198 |  WAS
 166  Julian Champagnie         =  -0.18      546  |   +0.91   77 |   -1.08  272 |   +7.54   67 |  SAS
 167  Obi Toppin                =  -0.18      325  |   +0.47  111 |   -0.65  230 |   -2.54  190 |  IND
 168  Tyrese Maxey              =  -0.20      679  |   +0.06  153 |   -0.26  194 |   +2.24  134 |  PHI
 169  Pascal Siakam             =  -0.20      576  |   -0.55  224 |   +0.36  118 |   -3.39  200 |  IND
 170  Yves Missi                =  -0.24      212  |   -0.57  227 |   +0.33  123 |   -5.44  227 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Jamison Battle            =  -0.25      336  |   +0.28  130 |   -0.53  214 |   -0.53  163 |  TOR
 172  Adem Bona                 =  -0.26      160  |   -0.80  252 |   +0.54   97 |   -1.11  171 |  PHI
 173  Jalen Smith               =  -0.27      379  |   +1.11   62 |   -1.38  292 |   -7.84  254 |  CHI
 174  Isaiah Collier            =  -0.27      249  |   -1.27  289 |   +1.00   56 |   -5.64  231 |  UTA
 175  Alex Sarr                 =  -0.27      478  |   -0.30  197 |   +0.03  163 |   -3.97  211 |  WAS
 176  Miles McBride             =  -0.29      275  |   +0.02  158 |   -0.31  198 |   +2.96  124 |  NYK
 177  Baylor Scheierman         =  -0.29      354  |   -1.37  299 |   +1.07   48 |   +4.58  104 |  BOS
 178  Jabari Walker             =  -0.30      241  |   -0.40  206 |   +0.10  149 |   +1.39  145 |  PHI
 179  Keyonte George            =  -0.31      633  |   -0.51  217 |   +0.20  133 |   -7.56  251 |  UTA
 180  Tari Eason                =  -0.32      460  |   -1.02  272 |   +0.70   83 |   +4.35  108 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Josh Hart                 =  -0.32      498  |   -1.38  300 |   +1.06   51 |   +2.45  129 |  NYK
 182  Tristan da Silva          =  -0.33      447  |   +0.04  156 |   -0.37  204 |   -3.85  207 |  ORL
 183  Norman Powell             =  -0.36      384  |   -0.41  208 |   +0.05  158 |   -7.38  248 |  CHI
 184  Keon Ellis                =  -0.36      325  |   -0.65  235 |   +0.29  126 |   -5.74  233 |  BKN
 185  Pelle Larsson             =  -0.38      428  |   -1.29  292 |   +0.91   65 |   -0.21  158 |  MIA
 186  Kyshawn George            =  -0.39      648  |   +0.58  104 |   -0.97  263 |   -3.96  210 |  WAS
 187  Svi Mykhailiuk            =  -0.40      400  |   -0.54  221 |   +0.14  139 |   -5.18  223 |  UTA
 188  Derrick Jones Jr.         =  -0.41      474  |   -1.12  281 |   +0.71   82 |   -8.48  264 |  LAC
 189  Jarred Vanderbilt         =  -0.42      161  |   -0.77  247 |   +0.35  119 |   +0.20  154 |  LAL
 190  Kyle Kuzma                =  -0.44      533  |   -0.52  218 |   +0.08  153 |   -8.42  262 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Meleek Thomas             =  -0.44      367  |   +1.19   58 |   -1.63  308 |   -1.70  181 |  CLE
 192  Karlo Matković            =  -0.45      306  |   -0.64  234 |   +0.19  135 |   -5.63  230 |  NOP
 193  Andre Drummond            =  -0.47      246  |   -0.50  216 |   +0.02  164 |   +0.99  148 |  NYK
 194  Tidjane Salaün            =  -0.49      216  |   -0.05  170 |   -0.43  208 |   -7.58  252 |  CHA
 195  Hugo González             =  -0.49      257  |   -1.55  307 |   +1.05   52 |   +4.26  109 |  BOS
 196  Collin Murray-Boyles      =  -0.50      379  |   +0.33  121 |   -0.83  247 |   -2.67  191 |  TOR
 197  Jake LaRavia              =  -0.50      474  |   -1.07  278 |   +0.57   91 |   +4.05  111 |  LAL
 198  CJ McCollum               =  -0.50      369  |   -0.15  180 |   -0.35  203 |   +1.40  144 |  ATL
 199  Zach Collins              =  -0.50      145  |   -0.59  228 |   +0.09  152 |   -8.99  266 |  CHI
 200  Javon Small               =  -0.51      253  |   +1.80   31 |   -2.30  320 |   +3.49  117 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Jay Huff                  =  -0.51      241  |   -0.84  257 |   +0.32  125 |   -3.75  205 |  IND
 202  Marcus Sasser             =  -0.51      179  |   -0.02  163 |   -0.50  211 |   -4.98  220 |  DAL
 203  Miles Bridges             =  -0.52      525  |   -0.45  213 |   -0.07  176 |   -5.20  224 |  PHX
 204  RJ Barrett                =  -0.53      477  |   -0.29  195 |   -0.24  192 |   -3.45  201 |  TOR
 205  Draymond Green            =  -0.55      413  |   -2.29  327 |   +1.74   20 |   -4.29  213 |  GSW
 206  Jarace Walker             =  -0.57      325  |   -1.18  285 |   +0.61   87 |   -2.95  196 |  IND
 207  Khaman Maluach            =  -0.57      334  |   +0.84   82 |   -1.41  296 |   -3.75  204 |  PHX
 208  Max Christie              =  -0.60      277  |   -0.28  194 |   -0.32  199 |   -2.37  187 |  DAL
 209  Ace Bailey                =  -0.61      601  |   -0.73  244 |   +0.12  143 |   -8.44  263 |  UTA
 210  Danny Wolf                =  -0.62      296  |   +0.28  128 |   -0.90  256 |   -7.46  250 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Ziaire Williams           =  -0.62      365  |   +1.37   47 |   -1.99  316 |   +4.42  106 |  LAL
 212  Dillon Brooks             =  -0.63      526  |   -0.07  172 |   -0.56  219 |   -6.07  238 |  PHX
 213  Amen Thompson             =  -0.63      587  |   +0.59  102 |   -1.22  284 |   +4.72  100 |  HOU
 214  Max Strus                 =  -0.63      287  |   -0.03  165 |   -0.60  223 |   -7.68  253 |  LAC
 215  Isaiah Stewart            =  -0.65      255  |   -0.45  212 |   -0.20  186 |   +3.56  116 |  MEM
 216  Dylan Cardwell            =  -0.65      155  |   -1.01  271 |   +0.36  117 |   -9.81  278 |  SAC
 217  Harrison Barnes           =  -0.66      264  |   -0.87  259 |   +0.21  132 |   +3.00  123 |  SAS
 218  Jordan McLaughlin         =  -0.70      142  |   -0.72  241 |   +0.02  165 |   -4.14  212 |  SAS
 219  Cameron Boozer            =  -0.71      492  |   +1.01   68 |   -1.71  310 |   +4.85   98 |  MEM
 220  Buddy Hield               =  -0.75      304  |   +0.01  160 |   -0.76  241 |   -6.59  242 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jamal Shead               =  -0.77      415  |   -0.36  203 |   -0.41  207 |   -2.51  189 |  TOR
 222  Jalen Johnson             =  -0.77      514  |   -1.21  286 |   +0.43  109 |   -0.07  156 |  ATL
 223  Jarrett Allen             =  -0.78      436  |   +0.16  140 |   -0.94  259 |   -2.45  188 |  CLE
 224  Keaton Wagler             =  -0.78      384  |   -0.75  245 |   -0.03  173 |   -5.05  221 |  LAC
 225  Jevon Carter              =  -0.80      191  |   -0.98  268 |   +0.18  137 |   -5.89  235 |  ORL
 226  Kevin Huerter             =  -0.84      487  |   -1.77  318 |   +0.93   63 |   +1.57  141 |  DET
 227  Quenton Jackson           =  -0.84      410  |   -1.25  288 |   +0.41  112 |   -4.31  214 |  IND
 228  P.J. Washington           =  -0.86      513  |   -0.23  189 |   -0.62  227 |   -1.66  179 |  DAL
 229  Trey Murphy III           =  -0.86      393  |   +0.63   99 |   -1.49  301 |   -6.88  244 |  NOP
 230  Ja'Kobe Walter            =  -0.87      563  |   +0.67   94 |   -1.53  303 |   -2.88  194 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Oso Ighodaro              =  -0.88      381  |   -0.92  264 |   +0.04  162 |   -5.65  232 |  PHX
 232  Bogdan Bogdanović         =  -0.91      229  |   +0.88   78 |   -1.78  312 |   -0.72  165 |  HOU
 233  Jordan Poole              =  -0.92      319  |   -0.03  166 |   -0.88  254 |   -7.93  255 |  NOP
 234  Trevon Brazile            =  -0.92      288  |   -1.09  280 |   +0.17  138 |   -4.52  215 |  DEN
 235  Julius Randle             =  -0.99      599  |   +0.63   98 |   -1.62  306 |   -7.38  249 |  BKN
 236  Dennis Schröder           =  -1.00      270  |   -0.90  262 |   -0.10  182 |   -9.52  274 |  CHA
 237  Deandre Ayton             =  -1.02      230  |   -0.47  215 |   -0.55  218 |   -9.10  270 |  WAS
 238  Tim Hardaway Jr.          =  -1.03      176  |   -0.04  167 |   -0.99  264 |   -5.91  236 |  MIA
 239  Bones Hyland              =  -1.07      301  |   +0.47  112 |   -1.53  304 |   +0.81  149 |  MIN
 240  Trae Young                =  -1.07      657  |   -0.78  249 |   -0.29  196 |   -5.50  228 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Dean Wade                 =  -1.07      401  |   +0.67   93 |   -1.74  311 |   -1.17  172 |  PHI
 242  Sion James                =  -1.08      465  |   -1.82  320 |   +0.75   79 |   -8.25  258 |  CHA
 243  Mikal Bridges             =  -1.08      520  |   -1.59  309 |   +0.52  101 |   +1.44  143 |  NYK
 244  De'Anthony Melton         =  -1.09      433  |   +0.02  159 |   -1.11  278 |   -5.39  226 |  GSW
 245  Coby White                =  -1.11      215  |   -0.02  162 |   -1.09  274 |  -12.53  304 |  CHA
 246  Michael Porter Jr.        =  -1.12      555  |   +0.20  135 |   -1.32  289 |   -7.31  247 |  BKN
 247  Rui Hachimura             =  -1.12      482  |   -0.03  164 |   -1.09  276 |  -10.14  282 |  LAC
 248  Jaylin Williams           =  -1.14      154  |   -0.26  192 |   -0.88  252 |   -8.14  257 |  OKC
 249  Jaime Jaquez Jr.          =  -1.16      555  |   -0.45  211 |   -0.71  236 |   -9.72  276 |  MIL
 250  Wendell Carter Jr.        =  -1.17      551  |   -1.30  295 |   +0.13  141 |   -5.16  222 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Brandon Miller            =  -1.21      468  |   -0.60  229 |   -0.60  225 |   -9.01  269 |  CHA
 252  Jase Richardson           =  -1.24      245  |   -1.13  282 |   -0.10  181 |   -8.07  256 |  ORL
 253  Luguentz Dort             =  -1.25      450  |   -0.23  190 |   -1.01  266 |   -2.26  186 |  ATL
 254  De'Andre Hunter           =  -1.27      547  |   -0.18  184 |   -1.09  275 |  -11.50  294 |  SAC
 255  Bub Carrington            =  -1.27      279  |   +0.13  144 |   -1.39  295 |   -8.28  260 |  WAS
 256  Kingston Flemings         =  -1.28      310  |   -0.94  266 |   -0.33  202 |   -3.68  203 |  ATL
 257  Jalen Suggs               =  -1.29      262  |   -1.04  275 |   -0.26  193 |   -8.33  261 |  ORL
 258  Tyler Herro               =  -1.31      600  |   +0.61  101 |   -1.92  314 |   -9.96  280 |  MIL
 259  Leaky Black               =  -1.31      247  |   -0.99  269 |   -0.32  201 |  -13.04  309 |  SAC
 260  Isaac Okoro               =  -1.31      449  |   -0.77  246 |   -0.54  216 |   -9.31  272 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Devin Booker              =  -1.31      625  |   -0.10  175 |   -1.22  283 |   -6.28  239 |  PHX
 262  LJ Cryer                  =  -1.32      160  |   +0.06  151 |   -1.38  293 |  -11.58  295 |  GSW
 263  Kris Dunn                 =  -1.32      456  |   -1.16  283 |   -0.16  184 |   -8.86  265 |  LAC
 264  Nate Ament                =  -1.33      336  |   +0.93   75 |   -2.27  319 |  -12.37  303 |  MIL
 265  Kel'el Ware               =  -1.34      385  |   -0.54  219 |   -0.80  245 |  -11.22  292 |  MIL
 266  Jordan Walsh              =  -1.35      257  |   -1.62  311 |   +0.27  128 |   +0.63  151 |  BOS
 267  Morez Johnson Jr.         =  -1.36      322  |   -1.85  321 |   +0.49  107 |   -5.82  234 |  DAL
 268  Isaiah Jackson            =  -1.36      284  |   +0.45  114 |   -1.82  313 |  -13.13  311 |  LAC
 269  Chaney Johnson            =  -1.41      238  |   -2.30  328 |   +0.89   67 |  -13.38  313 |  BKN
 270  Zach LaVine               =  -1.41      527  |   -0.71  240 |   -0.70  234 |  -12.87  308 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Khris Middleton           =  -1.42      182  |   -0.31  198 |   -1.11  277 |  -12.19  301 |  WAS
 272  Kelly Oubre Jr.           =  -1.43      413  |   -0.32  199 |   -1.11  279 |   -6.46  240 |  IND
 273  Jock Landale              =  -1.44      139  |   -0.77  248 |   -0.66  231 |  -12.09  299 |  ATL
 274  Marvin Bagley III         =  -1.45      200  |   -0.45  210 |   -1.00  265 |  -12.15  300 |  DEN
 275  Bilal Coulibaly           =  -1.46      446  |   -1.53  304 |   +0.07  155 |   -7.08  245 |  WAS
 276  Malik Monk                =  -1.48      273  |   -0.94  265 |   -0.54  215 |  -13.87  315 |  SAC
 277  Ousmane Dieng             =  -1.49      123  |   -0.71  239 |   -0.78  244 |  -19.69  327 |  MIL
 278  Naji Marshall             =  -1.53      393  |   -1.63  313 |   +0.10  151 |   -5.31  225 |  DAL
 279  Ivica Zubac               =  -1.54      342  |   -0.85  258 |   -0.70  233 |   -9.26  271 |  IND
 280  Noah Clowney              =  -1.60      391  |   -0.08  174 |   -1.52  302 |  -10.73  286 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Moussa Diabaté            =  -1.61      458  |   -2.55  329 |   +0.94   60 |  -10.19  283 |  CHA
 282  Domantas Sabonis          =  -1.62      569  |   -0.23  188 |   -1.39  294 |  -12.85  307 |  SAC
 283  AJ Green                  =  -1.63      267  |   -1.06  277 |   -0.57  220 |  -14.21  316 |  MIL
 284  John Collins              =  -1.64      461  |   -0.99  270 |   -0.64  229 |   -1.22  173 |  DET
 285  Walter Clayton Jr.        =  -1.65      329  |   -0.57  226 |   -1.08  271 |   -4.59  218 |  DAL
 286  Royce O'Neale             =  -1.67      343  |   -1.44  302 |   -0.22  188 |  -11.11  291 |  CHA
 287  Naz Reid                  =  -1.68      540  |   -1.61  310 |   -0.07  177 |   -9.76  277 |  CHA
 288  Brayden Burries           =  -1.69      465  |   -0.81  254 |   -0.88  255 |  -12.53  305 |  MIL
 289  Sidy Cissoko              =  -1.72      476  |   -1.95  324 |   +0.23  130 |   -0.51  162 |  POR
 290  Precious Achiuwa          =  -1.74      347  |   -1.41  301 |   -0.32  200 |  -14.72  318 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Matas Buzelis             =  -1.75      507  |   +1.15   61 |   -2.90  328 |   -9.99  281 |  CHI
 292  Nolan Traore              =  -1.75      312  |   +0.20  134 |   -1.96  315 |  -11.30  293 |  BKN
 293  Jared McCain              =  -1.78      531  |   -1.02  273 |   -0.76  240 |   -2.77  192 |  OKC
 294  Brice Sensabaugh          =  -1.81      365  |   -0.72  242 |   -1.09  273 |  -10.81  287 |  UTA
 295  Dejounte Murray           =  -1.82      283  |   -0.14  177 |   -1.68  309 |  -11.08  290 |  NOP
 296  Darryn Peterson           =  -1.82      608  |   -0.97  267 |   -0.85  249 |  -10.94  288 |  UTA
 297  Moritz Wagner             =  -1.83      290  |   -0.79  251 |   -1.04  268 |  -13.12  310 |  BKN
 298  Caleb Wilson              =  -1.85      307  |   -0.43  209 |   -1.42  298 |  -13.51  314 |  CHI
 299  Darius Acuff Jr.          =  -1.85      659  |   -0.40  207 |   -1.46  300 |  -12.23  302 |  SAC
 300  Myles Turner              =  -1.89      482  |   -1.66  315 |   -0.23  190 |  -11.98  297 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Mario Hezonja             =  -1.95      356  |   -0.32  200 |   -1.63  307 |   -6.47  241 |  CLE
 302  Quinten Post              =  -1.96      159  |   +0.13  143 |   -2.09  317 |   -9.00  267 |  MEM
 303  Derik Queen               =  -1.98      437  |   -1.05  276 |   -0.93  258 |   -9.83  279 |  NOP
 304  Josh Giddey               =  -1.98      514  |   +0.77   85 |   -2.75  326 |  -10.55  285 |  CHI
 305  Collin Sexton             =  -1.99      338  |   -1.31  296 |   -0.68  232 |   -2.97  197 |  LAL
 306  Aaron Nesmith             =  -2.01      434  |   -1.62  312 |   -0.39  205 |   -9.37  273 |  IND
 307  Bennedict Mathurin        =  -2.04      183  |   -1.53  305 |   -0.51  212 |  -15.47  319 |  NOP
 308  Keegan Murray             =  -2.07      354  |   -1.04  274 |   -1.03  267 |  -14.32  317 |  SAC
 309  Carter Bryant             =  -2.13      217  |   -0.80  253 |   -1.32  290 |   -7.17  246 |  SAS
 310  Andrew Wiggins            =  -2.15      468  |   +0.68   91 |   -2.84  327 |   -4.54  216 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Tre Johnson               =  -2.17      339  |   -1.29  290 |   -0.88  253 |  -11.05  289 |  WAS
 312  Spencer Jones             =  -2.17      184  |   -0.91  263 |   -1.26  288 |  -18.68  326 |  DEN
 313  Saddiq Bey                =  -2.20      607  |   +0.29  126 |   -2.49  324 |   -9.00  268 |  NOP
 314  Jaxson Hayes              =  -2.29      375  |   -1.89  322 |   -0.40  206 |  -15.58  320 |  UTA
 315  Mitchell Robinson         =  -2.36      245  |   -1.49  303 |   -0.87  250 |   -5.58  229 |  BOS
 316  Lauri Markkanen           =  -2.37      247  |   -1.30  294 |   -1.07  270 |  -18.28  325 |  UTA
 317  Grayson Allen             =  -2.46      353  |   -1.70  316 |   -0.76  239 |  -12.73  306 |  CHA
 318  Nikola Vučević            =  -2.46      160  |   -1.24  287 |   -1.23  285 |  -18.02  324 |  ORL
 319  Kasparas Jakučionis       =  -2.50      316  |   -1.53  306 |   -0.96  261 |  -15.61  321 |  MIL
 320  Mikel Brown Jr.           =  -2.61      329  |   -1.76  317 |   -0.85  248 |  -15.95  322 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Jamal Cain                =  -2.63      228  |   -1.91  323 |   -0.71  235 |  -16.10  323 |  ORL
 322  DeMar DeRozan             =  -2.76      354  |   -1.34  297 |   -1.42  297 |  -12.09  298 |  DEN
 323  Jalen Green               =  -2.79      493  |   -0.63  230 |   -2.16  318 |  -11.65  296 |  PHX
 324  Leonard Miller            =  -2.89      168  |   -1.66  314 |   -1.23  286 |  -23.68  329 |  CHI
 325  Tyus Jones                =  -3.12      169  |   -2.07  326 |   -1.05  269 |  -26.24  330 |  DEN
 326  Luke Kornet               =  -3.14      302  |   -0.79  250 |   -2.34  321 |   -8.26  259 |  SAS
 327  Nique Clifford            =  -3.23      194  |   -2.02  325 |   -1.21  282 |  -20.40  328 |  OKC
 328  Jeremiah Fears            =  -3.42      613  |   -0.82  255 |   -2.60  325 |  -10.39  284 |  NOP
 329  Yaxel Lendeborg           =  -3.63      600  |   -0.16  182 |   -3.46  330 |   -9.65  275 |  GSW
 330  Darius Garland            =  -3.63      591  |   -0.30  196 |   -3.33  329 |  -13.22  312 |  LAC
```
