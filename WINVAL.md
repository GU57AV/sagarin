# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-28. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 28 Monday, 480 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 204+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.5 points
per 48 minutes; pace = 97.6 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.77      957  |   +2.04   27 |   +4.72    2 |  +20.13    1 |  SAS
   2  Zach Edey                 =  +5.33      576  |   +2.31   18 |   +3.02    6 |  +18.13    3 |  MEM
   3  Dyson Daniels             =  +4.96     1000  |   +0.03  179 |   +4.93    1 |   +7.34   48 |  ATL
   4  Derrick White             =  +4.88      914  |   +2.45   13 |   +2.43    9 |  +15.97    6 |  BOS
   5  Paul George               =  +4.81      793  |   +3.07    4 |   +1.74   23 |  +17.68    5 |  BOS
   6  Alex Caruso               =  +4.72      459  |   +1.50   49 |   +3.22    4 |  +15.26    8 |  OKC
   7  Stephen Curry             =  +4.70      543  |   +3.18    3 |   +1.52   33 |   +9.56   25 |  GSW
   8  De'Aaron Fox              =  +4.70      653  |   +2.77    9 |   +1.93   17 |  +19.11    2 |  SAS
   9  Luka Dončić               =  +4.52      897  |   +3.67    2 |   +0.85   69 |  +10.34   20 |  LAL
  10  Neemias Queta             =  +4.05      687  |   +1.68   40 |   +2.38   10 |  +17.80    4 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Landry Shamet             =  +3.99      791  |   +1.82   37 |   +2.16   14 |   +9.42   26 |  NYK
  12  Cooper Flagg              =  +3.94     1023  |   +2.32   17 |   +1.62   31 |   +7.19   50 |  DAL
  13  Alperen Sengun            =  +3.86      935  |   +2.98    5 |   +0.88   65 |  +12.85   13 |  HOU
  14  Dylan Harper              =  +3.76      828  |   +2.03   28 |   +1.72   24 |  +15.59    7 |  SAS
  15  Jamal Murray              =  +3.75     1074  |   +2.89    7 |   +0.86   67 |   +7.64   45 |  DEN
  16  Damian Lillard            =  +3.52      540  |   +2.13   26 |   +1.39   36 |   +9.95   21 |  POR
  17  Karl-Anthony Towns        =  +3.42      995  |   +3.89    1 |   -0.47  230 |   +6.65   55 |  NYK
  18  Sam Merrill               =  +3.31      688  |   +1.96   33 |   +1.34   38 |   +5.91   62 |  CLE
  19  Kevin Durant              =  +3.28     1032  |   +2.38   16 |   +0.90   62 |  +11.73   15 |  HOU
  20  Austin Reaves             =  +3.28      931  |   +2.78    8 |   +0.49  108 |   +8.53   34 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Jaden McDaniels           =  +3.28     1131  |   +1.53   47 |   +1.75   22 |   +8.30   36 |  MIN
  22  Stephon Castle            =  +3.20     1040  |   +1.55   45 |   +1.65   29 |  +13.54    9 |  SAS
  23  LaMelo Ball               =  +3.15      799  |   +0.89   91 |   +2.25   13 |   +9.38   27 |  MIN
  24  Walker Kessler            =  +3.05      985  |   +2.27   21 |   +0.78   74 |   +9.00   30 |  LAL
  25  Fred VanVleet             =  +3.05      768  |   +2.95    6 |   +0.10  161 |  +13.26   10 |  HOU
  26  Paul Reed                 =  +2.85      632  |   +0.56  119 |   +2.29   11 |   +9.20   28 |  DET
  27  Andrew Nembhard           =  +2.72      902  |   +1.86   36 |   +0.85   68 |   +4.71   80 |  IND
  28  Sam Hauser                =  +2.62      664  |   +2.71   10 |   -0.09  189 |  +12.80   14 |  BOS
  29  Klay Thompson             =  +2.58      761  |   +1.88   35 |   +0.70   83 |   +6.05   61 |  MIA
  30  Derrick Jones Jr.         =  +2.55      797  |   -0.43  231 |   +2.98    7 |   -0.32  173 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Gui Santos                =  +2.50      650  |   +1.52   48 |   +0.98   58 |   +4.41   85 |  GSW
  32  Cam Spencer               =  +2.49      904  |   +2.38   15 |   +0.11  159 |   +8.48   35 |  MEM
  33  Patrick Williams          =  +2.48      441  |   +1.33   56 |   +1.15   48 |   +6.84   54 |  CHI
  34  Jayson Tatum              =  +2.44     1015  |   +1.01   81 |   +1.43   34 |  +10.72   18 |  BOS
  35  Daniss Jenkins            =  +2.36     1006  |   +1.93   34 |   +0.43  114 |   +5.27   69 |  DET
  36  Day'Ron Sharpe            =  +2.35      804  |   +1.66   41 |   +0.69   84 |   +1.80  130 |  BKN
  37  Devin Vassell             =  +2.34      979  |   +0.66  108 |   +1.68   28 |  +12.98   12 |  SAS
  38  Donovan Clingan           =  +2.31      868  |   +1.34   55 |   +0.98   59 |   +5.05   73 |  POR
  39  Deni Avdija               =  +2.31     1010  |   +2.28   20 |   +0.03  169 |   +4.36   88 |  POR
  40  Baylor Scheierman         =  +2.30      608  |   -0.41  228 |   +2.70    8 |  +11.43   16 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Jrue Holiday              =  +2.28      774  |   +2.15   25 |   +0.13  156 |   +5.04   74 |  POR
  42  Ryan Dunn                 =  +2.27      544  |   +0.37  134 |   +1.90   18 |   +4.87   75 |  PHX
  43  Desmond Bane              =  +2.26     1024  |   +0.95   86 |   +1.30   43 |   +4.71   79 |  ORL
  44  Duncan Robinson           =  +2.18      749  |   +2.43   14 |   -0.25  198 |   +5.78   64 |  DET
  45  Cedric Coward             =  +2.12      975  |   +2.30   19 |   -0.18  196 |   +7.81   41 |  MEM
  46  Ausar Thompson            =  +2.10      924  |   +1.32   58 |   +0.78   73 |   +5.29   68 |  DET
  47  Joan Beringer             =  +2.10      439  |   +1.97   32 |   +0.13  157 |   +9.76   22 |  MIN
  48  Jordan Goodwin            =  +2.07      604  |   +1.72   38 |   +0.35  120 |   +4.39   86 |  PHX
  49  Trendon Watford           =  +2.06      336  |   -0.96  279 |   +3.02    5 |   +4.82   77 |  NOP
  50  Brandin Podziemski        =  +2.04     1033  |   +1.15   68 |   +0.89   64 |   +0.78  143 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Nikola Jokić              =  +1.95     1108  |   +0.62  111 |   +1.33   39 |   +5.22   70 |  DEN
  52  Kris Murray               =  +1.95      582  |   -0.32  218 |   +2.28   12 |  +10.59   19 |  MEM
  53  Kevin Porter Jr.          =  +1.90      212  |   +0.86   94 |   +1.04   54 |  +13.07   11 |  ORL
  54  Herbert Jones             =  +1.90      750  |   -1.85  330 |   +3.75    3 |   +0.27  156 |  NOP
  55  Jabari Smith Jr.          =  +1.84      943  |   +1.59   43 |   +0.25  137 |   +9.70   23 |  HOU
  56  Zuby Ejiofor              =  +1.81      405  |   +0.91   89 |   +0.91   61 |   +8.63   32 |  ATL
  57  Ace Bailey                =  +1.80     1016  |   +1.54   46 |   +0.26  132 |   -3.13  223 |  UTA
  58  Josh Hart                 =  +1.80      864  |   +0.01  182 |   +1.79   21 |   +4.05   90 |  NYK
  59  Scottie Barnes            =  +1.78      699  |   +1.02   79 |   +0.76   78 |   +2.70  112 |  TOR
  60  Cameron Johnson           =  +1.75      773  |   +2.16   24 |   -0.41  223 |   +5.76   65 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Gary Payton II            =  +1.69      443  |   +0.39  132 |   +1.31   42 |   +4.80   78 |  GSW
  62  Bobby Portis Jr.          =  +1.60      581  |   +0.84   96 |   +0.76   77 |   +3.76   97 |  MIA
  63  Jahmai Mashack            =  +1.57      225  |   +0.37  135 |   +1.20   46 |   +8.86   31 |  MEM
  64  Ajay Mitchell             =  +1.54      722  |   +0.70  105 |   +0.84   70 |   +5.54   67 |  OKC
  65  Santi Aldama              =  +1.53      366  |   +2.17   23 |   -0.64  236 |   +8.10   38 |  DAL
  66  Toumani Camara            =  +1.52     1036  |   -0.19  199 |   +1.71   27 |   +3.57  100 |  POR
  67  VJ Edgecombe              =  +1.51     1060  |   +1.27   59 |   +0.24  140 |   +0.87  141 |  PHI
  68  Giannis Antetokounmpo     =  +1.51      958  |   +1.25   62 |   +0.25  139 |   +3.49  103 |  MIA
  69  Kyrie Irving              =  +1.48      615  |   +1.02   80 |   +0.47  109 |   +3.96   93 |  DAL
  70  Nic Claxton               =  +1.47      466  |   +0.54  122 |   +0.94   60 |   +3.14  109 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Wendell Carter Jr.        =  +1.46      947  |   +0.78  101 |   +0.68   87 |   +3.73   98 |  ORL
  72  Trey Lyles                =  +1.43      715  |   +1.45   51 |   -0.02  177 |   +7.12   52 |  MIN
  73  Jakob Poeltl              =  +1.41      700  |   +0.86   93 |   +0.54  101 |   +1.63  131 |  TOR
  74  Christian Braun           =  +1.36      947  |   +1.11   72 |   +0.25  138 |   +5.75   66 |  DEN
  75  Daniel Gafford            =  +1.35      748  |   +2.66   11 |   -1.31  301 |   +4.84   76 |  DAL
  76  Aaron Wiggins             =  +1.35      670  |   -0.36  223 |   +1.71   26 |   +3.97   92 |  ATL
  77  Jonathan Kuminga          =  +1.33      980  |   +0.06  172 |   +1.27   44 |   +6.61   56 |  MIN
  78  Isaiah Hartenstein        =  +1.32      795  |   +1.46   50 |   -0.13  192 |   +3.98   91 |  OKC
  79  Corey Kispert             =  +1.29      392  |   +0.69  106 |   +0.59   98 |   +7.70   43 |  ATL
  80  Taylor Hendricks          =  +1.25      504  |   +1.03   77 |   +0.22  146 |   +6.08   58 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Bennett Stirtz            =  +1.23      672  |   +0.15  160 |   +1.08   51 |   +3.76   96 |  OKC
  82  Shai Gilgeous-Alexander   =  +1.21     1037  |   +2.56   12 |   -1.35  303 |   +3.92   94 |  OKC
  83  Goga Bitadze              =  +1.21      473  |   +0.59  117 |   +0.62   95 |   +4.44   84 |  ORL
  84  Davion Mitchell           =  +1.20     1076  |   +2.20   22 |   -1.00  274 |   +1.92  126 |  MIA
  85  Danny Wolf                =  +1.20      651  |   +0.51  123 |   +0.69   86 |   +0.64  145 |  BKN
  86  Jalen Slawson             =  +1.15      416  |   +1.12   71 |   +0.04  168 |   +3.33  106 |  IND
  87  Marcus Smart              =  +1.14      557  |   -0.68  252 |   +1.82   20 |   +9.02   29 |  HOU
  88  Tyrese Haliburton         =  +1.12      214  |   +0.61  113 |   +0.51  106 |   +9.65   24 |  IND
  89  Josh Green                =  +1.12      397  |   +0.37  136 |   +0.75   80 |   -1.03  186 |  UTA
  90  Gradey Dick               =  +1.10      372  |   -0.11  195 |   +1.22   45 |   +0.18  159 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Ryan Kalkbrenner          =  +1.07      571  |   +2.01   30 |   -0.94  268 |   +1.38  136 |  CHA
  92  Dean Wade                 =  +1.04      511  |   +1.10   73 |   -0.06  182 |   +2.14  123 |  PHI
  93  Noa Essengue              =  +1.04      364  |   +1.44   52 |   -0.40  221 |   +3.53  102 |  CHI
  94  Alex Sarr                 =  +1.04      859  |   -0.61  248 |   +1.64   30 |   -3.04  221 |  WAS
  95  LeBron James              =  +1.01      788  |   +0.62  112 |   +0.40  118 |   +0.51  148 |  PHI
  96  Zion Williamson           =  +1.01     1013  |   +1.71   39 |   -0.70  241 |   -3.40  226 |  NOP
  97  Franz Wagner              =  +1.01      818  |   +0.79  100 |   +0.22  147 |   +2.38  118 |  ORL
  98  Pascal Siakam             =  +1.00      945  |   +0.85   95 |   +0.15  154 |   +2.35  119 |  IND
  99  Jalen Suggs               =  +0.96      670  |   -0.42  230 |   +1.38   37 |   +4.39   87 |  ORL
 100  Miles Bridges             =  +0.94      965  |   +1.00   83 |   -0.06  181 |   -2.11  203 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Matisse Thybulle          =  +0.94      729  |   +0.31  144 |   +0.64   89 |   +7.71   42 |  LAL
 102  Collin Murray-Boyles      =  +0.92      646  |   +1.27   60 |   -0.35  212 |   +0.55  147 |  TOR
 103  Christian Anderson        =  +0.89      508  |   +0.55  121 |   +0.34  122 |   +1.18  139 |  CHA
 104  Reed Sheppard             =  +0.88      541  |   +0.81   98 |   +0.08  165 |   +8.60   33 |  HOU
 105  Caleb Martin              =  +0.86      550  |   +2.02   29 |   -1.16  286 |   +6.07   59 |  DAL
 106  Collin Gillespie          =  +0.85      686  |   +1.26   61 |   -0.41  222 |   +1.54  134 |  PHX
 107  James Harden              =  +0.79     1055  |   +0.16  159 |   +0.63   91 |   -0.21  171 |  CLE
 108  Jake LaRavia              =  +0.77      820  |   -0.25  209 |   +1.02   56 |   +6.07   60 |  LAL
 109  Bam Adebayo               =  +0.75     1056  |   +1.14   70 |   -0.38  219 |   +1.63  132 |  MIA
 110  Jarrett Allen             =  +0.75      844  |   +0.98   85 |   -0.23  197 |   +0.48  149 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Aday Mara                 =  +0.74      661  |   +0.91   88 |   -0.17  195 |   +3.45  104 |  OKC
 112  Olivier-Maxence Prosper   =  +0.74      250  |   +0.41  131 |   +0.33  123 |   +7.88   40 |  MEM
 113  Ty Jerome                 =  +0.73      554  |   -1.13  293 |   +1.86   19 |   +5.89   63 |  MEM
 114  Jusuf Nurkić              =  +0.71      253  |   +1.06   76 |   -0.35  214 |   -0.62  179 |  UTA
 115  Buddy Hield               =  +0.71      556  |   +0.60  115 |   +0.11  160 |   +0.02  161 |  CHI
 116  Morez Johnson Jr.         =  +0.71      581  |   -0.36  222 |   +1.07   52 |   +3.69   99 |  DAL
 117  Zyon Pullin               =  +0.69      236  |   -0.10  192 |   +0.79   72 |   +7.59   46 |  MIN
 118  Tari Eason                =  +0.69      751  |   +0.34  137 |   +0.34  121 |   +8.20   37 |  HOU
 119  Luka Garza                =  +0.67      374  |   +0.99   84 |   -0.33  205 |   +8.00   39 |  BOS
 120  Mo Bamba                  =  +0.66      341  |   +0.21  153 |   +0.45  111 |   -2.08  202 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Jerami Grant              =  +0.62      524  |   +0.42  130 |   +0.20  150 |   +7.16   51 |  MEM
 122  Javonte Green             =  +0.60      454  |   -0.50  237 |   +1.10   49 |   +4.51   83 |  DET
 123  Khaman Maluach            =  +0.59      651  |   +1.35   54 |   -0.75  251 |   -0.08  166 |  PHX
 124  Onyeka Okongwu            =  +0.59      943  |   +0.30  145 |   +0.29  127 |   +1.25  138 |  ATL
 125  Brook Lopez               =  +0.59      751  |   -0.94  275 |   +1.52   32 |   -3.60  228 |  LAC
 126  Isaiah Joe                =  +0.57      564  |   +1.42   53 |   -0.85  259 |   +3.17  108 |  DET
 127  Quentin Grimes            =  +0.56      880  |   -0.04  187 |   +0.61   97 |   +4.54   82 |  LAL
 128  Cameron Boozer            =  +0.56      580  |   +1.32   57 |   -0.76  252 |   +6.35   57 |  MEM
 129  Ryan Conwell              =  +0.54      597  |   +0.50  125 |   +0.04  167 |   +2.04  124 |  MIA
 130  Alijah Martin             =  +0.53      415  |   -0.45  233 |   +0.98   57 |   -0.06  165 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Jaylen Clark              =  +0.52      242  |   -0.37  225 |   +0.89   63 |   +7.02   53 |  MIN
 132  Jordan Hawkins            =  +0.51      249  |   +0.77  103 |   -0.26  199 |   +1.80  129 |  CHI
 133  Ayo Dosunmu               =  +0.50     1129  |   -0.82  265 |   +1.33   40 |   +5.13   71 |  MIN
 134  Kevin Huerter             =  +0.43      842  |   -1.65  318 |   +2.08   16 |   +2.44  115 |  DET
 135  Grant Williams            =  +0.43      382  |   +1.16   66 |   -0.73  246 |   -0.04  163 |  CHA
 136  Jordan Walsh              =  +0.43      468  |   +0.11  166 |   +0.32  124 |  +10.78   17 |  BOS
 137  T.J. McConnell            =  +0.42      272  |   +0.17  158 |   +0.26  135 |   +2.29  120 |  IND
 138  Joel Embiid               =  +0.42      699  |   -0.09  191 |   +0.51  105 |   +0.34  153 |  PHI
 139  Keldon Johnson            =  +0.41      582  |   -0.09  190 |   +0.50  107 |   +7.68   44 |  SAS
 140  Larry Nance Jr.           =  +0.40      346  |   -0.92  274 |   +1.32   41 |   +3.30  107 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Brandon Williams          =  +0.40      424  |   +1.17   65 |   -0.77  253 |   -0.39  174 |  GSW
 142  Allen Graves              =  +0.40      662  |   +0.19  155 |   +0.21  149 |   -0.60  178 |  TOR
 143  Brandon Miller            =  +0.34      927  |   +1.08   74 |   -0.73  247 |   -2.50  210 |  CHA
 144  Kelly Oubre Jr.           =  +0.32      793  |   +1.06   75 |   -0.73  248 |   +2.03  125 |  IND
 145  Jamison Battle            =  +0.31      574  |   +0.32  142 |   -0.01  175 |   +0.17  160 |  TOR
 146  Julius Randle             =  +0.30     1086  |   +1.02   78 |   -0.71  243 |   -2.58  212 |  BKN
 147  Isaiah Collier            =  +0.30      330  |   -0.56  244 |   +0.86   66 |   -2.54  211 |  UTA
 148  Cade Cunningham           =  +0.30      524  |   +0.33  139 |   -0.04  179 |   +2.55  114 |  DET
 149  Kris Dunn                 =  +0.21      733  |   -0.56  243 |   +0.77   75 |   -2.80  216 |  DEN
 150  Tyler Kolek               =  +0.19      321  |   +0.51  124 |   -0.31  203 |   +4.20   89 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Adem Bona                 =  +0.19      351  |   +0.18  156 |   +0.01  174 |   -1.87  197 |  PHI
 152  Tidjane Salaün            =  +0.19      360  |   +0.17  157 |   +0.02  172 |   -1.55  194 |  CHA
 153  Bryce McGowens            =  +0.18      303  |   -0.19  200 |   +0.37  119 |   -2.66  214 |  NOP
 154  Immanuel Quickley         =  +0.16      933  |   -0.01  186 |   +0.17  151 |   -0.51  177 |  TOR
 155  Jared McCain              =  +0.16      931  |   +1.25   63 |   -1.09  279 |   +2.28  121 |  OKC
 156  Tre Jones                 =  +0.16      634  |   -0.89  272 |   +1.05   53 |   -0.68  180 |  CHI
 157  Kenrich Williams          =  +0.14      748  |   -0.56  242 |   +0.70   82 |   +2.28  122 |  OKC
 158  Zach Collins              =  +0.14      220  |   +0.12  165 |   +0.02  173 |   -1.95  200 |  CHI
 159  Pete Nance                =  +0.13      334  |   +1.60   42 |   -1.48  308 |   -8.33  297 |  MIL
 160  Naz Reid                  =  +0.12      998  |   -0.49  236 |   +0.61   96 |   -2.86  217 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  OG Anunoby                =  +0.11      865  |   -0.30  215 |   +0.42  116 |   +1.80  128 |  NYK
 162  Dennis Schröder           =  +0.08      502  |   -0.38  226 |   +0.46  110 |   -1.41  191 |  CHA
 163  Craig Porter Jr.          =  +0.08      309  |   -0.20  203 |   +0.28  129 |   -0.06  164 |  CLE
 164  Terrence Shannon Jr       =  +0.07      568  |   +0.49  126 |   -0.42  225 |   +5.10   72 |  MIN
 165  Max Christie              =  +0.06      461  |   -0.20  202 |   +0.26  133 |   +1.53  135 |  DAL
 166  Jay Huff                  =  +0.06      340  |   -0.97  280 |   +1.03   55 |   +0.35  152 |  IND
 167  Svi Mykhailiuk            =  +0.06      575  |   +0.47  127 |   -0.42  224 |   -3.87  229 |  UTA
 168  Dylan Cardwell            =  +0.05      240  |   -0.58  246 |   +0.63   92 |   -5.39  257 |  SAC
 169  Mikel Brown Jr.           =  +0.02      729  |   -0.61  249 |   +0.63   90 |   -2.73  215 |  BKN
 170  Jericho Sims              =  -0.00      205  |   -0.12  196 |   +0.11  158 |   -9.07  304 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Jabari Walker             =  -0.00      366  |   +0.05  175 |   -0.05  180 |   -1.59  195 |  PHI
 172  Amen Thompson             =  -0.01      972  |   +0.05  174 |   -0.06  183 |   +7.24   49 |  HOU
 173  P.J. Washington           =  -0.02      672  |   -0.46  234 |   +0.44  113 |   +0.26  157 |  DAL
 174  Obi Toppin                =  -0.04      588  |   +0.03  177 |   -0.07  184 |   +0.83  142 |  IND
 175  Dillon Brooks             =  -0.04      787  |   +1.16   67 |   -1.20  289 |   -4.17  232 |  PHX
 176  Kyle Filipowski           =  -0.05      208  |   -0.32  216 |   +0.27  131 |   -1.52  193 |  UTA
 177  Josh Dix                  =  -0.07      243  |   -0.84  266 |   +0.76   76 |   -0.42  175 |  OKC
 178  Jalen Smith               =  -0.09      613  |   +0.60  114 |   -0.69  240 |   -5.75  258 |  CHI
 179  Scotty Pippen Jr.         =  -0.09      250  |   -0.91  273 |   +0.82   71 |   +2.38  117 |  MEM
 180  Kyle Kuzma                =  -0.11      722  |   -0.73  258 |   +0.62   94 |   -8.17  295 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Daeqwon Plowden           =  -0.12      212  |   -0.21  206 |   +0.09  163 |   -6.65  277 |  SAC
 182  Donovan Mitchell          =  -0.14     1092  |   +1.98   31 |   -2.12  331 |   -1.29  190 |  CLE
 183  Kyshawn George            =  -0.16     1047  |   +1.01   82 |   -1.16  285 |   -4.98  246 |  WAS
 184  Trae Young                =  -0.16     1123  |   -0.79  264 |   +0.63   93 |   -5.27  255 |  WAS
 185  Thomas Bryant             =  -0.16      343  |   +0.69  107 |   -0.85  260 |   -2.32  208 |  CLE
 186  Coby White                =  -0.16      536  |   +1.14   69 |   -1.30  299 |   -4.18  233 |  CHA
 187  Norman Powell             =  -0.17      616  |   -0.20  204 |   +0.03  170 |   -6.09  265 |  CHI
 188  Jaylen Brown              =  -0.18      677  |   -0.61  250 |   +0.43  115 |   -0.17  169 |  PHI
 189  Nickeil Alexander-Walker  =  -0.19      981  |   +0.25  149 |   -0.44  226 |   -0.46  176 |  ATL
 190  Ryan Rollins              =  -0.19      813  |   -0.63  251 |   +0.44  112 |   -8.45  299 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Micah Peavy               =  -0.19      354  |   -0.41  227 |   +0.21  148 |   +0.23  158 |  OKC
 192  Luke Kennard              =  -0.21      436  |   +0.14  163 |   -0.34  211 |   -0.27  172 |  PHX
 193  Ja'Kobe Walter            =  -0.21      990  |   +0.65  110 |   -0.87  262 |   -1.87  198 |  TOR
 194  Kobe Sanders              =  -0.23      591  |   +0.65  109 |   -0.89  263 |   -5.14  250 |  LAC
 195  Jaylen Wells              =  -0.31      854  |   -0.54  241 |   +0.24  141 |   +3.90   95 |  MEM
 196  Rudy Gobert               =  -0.31      998  |   -1.73  324 |   +1.42   35 |   +4.58   81 |  MIN
 197  Julian Strawther          =  -0.32      290  |   +0.06  170 |   -0.38  218 |   -0.91  184 |  DEN
 198  Scoot Henderson           =  -0.32      816  |   -2.04  337 |   +1.71   25 |   +0.42  150 |  POR
 199  Karlo Matković            =  -0.33      323  |   -0.86  267 |   +0.52  102 |   -4.64  240 |  NOP
 200  Tristan da Silva          =  -0.34      884  |   +0.21  154 |   -0.54  231 |   +0.60  146 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Al Horford                =  -0.35      467  |   -2.50  341 |   +2.15   15 |   -2.00  201 |  GSW
 202  Isaiah Jackson            =  -0.36      418  |   +0.83   97 |   -1.19  288 |   -7.63  290 |  LAC
 203  Jevon Carter              =  -0.43      333  |   -0.27  210 |   -0.16  194 |   +0.74  144 |  ORL
 204  Quenton Jackson           =  -0.46      441  |   -1.01  284 |   +0.55  100 |   -0.87  182 |  IND
 205  Jaylon Tyson              =  -0.47      385  |   -0.14  198 |   -0.33  208 |   -2.92  218 |  CLE
 206  Ja Morant                 =  -0.51      492  |   +0.32  141 |   -0.83  257 |   -0.11  167 |  POR
 207  CJ McCollum               =  -0.55      369  |   -0.10  193 |   -0.45  227 |   +1.30  137 |  ATL
 208  Michael Porter Jr.        =  -0.57     1020  |   +0.90   90 |   -1.47  307 |   -4.64  241 |  NOP
 209  Nikola Jović              =  -0.62      346  |   -0.33  219 |   -0.29  200 |   -1.77  196 |  MIA
 210  Javon Small               =  -0.62      463  |   +1.57   44 |   -2.19  337 |   +1.83  127 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Luguentz Dort             =  -0.63      748  |   +0.58  118 |   -1.21  291 |   -0.89  183 |  ATL
 212  Jaime Jaquez Jr.          =  -0.63      664  |   +0.10  168 |   -0.73  244 |   -9.17  306 |  MIL
 213  Keyonte George            =  -0.63     1095  |   +0.34  138 |   -0.97  270 |   -6.00  264 |  UTA
 214  Aaron Gordon              =  -0.64      755  |   +0.45  129 |   -1.09  280 |   +1.60  133 |  LAC
 215  Grant Nelson              =  -0.66      246  |   -0.19  201 |   -0.47  229 |   -7.19  285 |  BKN
 216  Ivica Zubac               =  -0.66      709  |   -0.01  185 |   -0.65  238 |   -0.94  185 |  IND
 217  Bones Hyland              =  -0.69      522  |   +1.18   64 |   -1.86  323 |   +2.98  110 |  MIN
 218  Will Riley                =  -0.69      434  |   -1.09  290 |   +0.40  117 |   -6.99  282 |  WAS
 219  Meleek Thomas             =  -0.69      593  |   +0.92   87 |   -1.61  314 |   -2.44  209 |  CLE
 220  Evan Mobley               =  -0.70      717  |   +0.29  146 |   -0.99  272 |   -2.24  206 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  De'Anthony Melton         =  -0.73      558  |   -0.88  271 |   +0.15  153 |   -4.23  235 |  GSW
 222  Yves Missi                =  -0.73      428  |   -0.72  257 |   -0.01  176 |   -7.96  294 |  NOP
 223  Zaccharie Risacher        =  -0.75      738  |   -1.02  286 |   +0.27  130 |   +0.28  155 |  DAL
 224  Julian Champagnie         =  -0.77      974  |   +0.23  150 |   -1.00  273 |   +7.38   47 |  SAS
 225  Miles McBride             =  -0.78      378  |   -0.41  229 |   -0.36  216 |   +0.02  162 |  NYK
 226  Emanuel Sharp             =  -0.78      511  |   -1.01  282 |   +0.22  144 |   -9.49  310 |  SAC
 227  Tyrese Maxey              =  -0.78     1090  |   +0.05  173 |   -0.84  258 |   -1.91  199 |  PHI
 228  Dominick Barlow           =  -0.79      261  |   -1.02  285 |   +0.23  143 |   -5.16  252 |  PHI
 229  Domantas Sabonis          =  -0.80      908  |   +0.72  104 |   -1.52  309 |  -11.17  324 |  SAC
 230  Braden Smith              =  -0.81      264  |   -1.45  311 |   +0.64   88 |   -6.50  271 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Robert Williams III       =  -0.81      410  |   +0.78  102 |   -1.59  313 |   -2.96  219 |  POR
 232  Jalen Brunson             =  -0.82     1097  |   -0.48  235 |   -0.34  210 |   +0.97  140 |  NYK
 233  Trey Murphy III           =  -0.84      763  |   +0.32  143 |   -1.15  283 |   -5.15  251 |  BKN
 234  Jalen Johnson             =  -0.85      694  |   -1.11  291 |   +0.26  134 |   -1.17  189 |  ATL
 235  Walter Clayton Jr.        =  -0.86      467  |   +0.03  178 |   -0.89  264 |   +0.30  154 |  DAL
 236  Tre Johnson               =  -0.88      566  |   -0.51  238 |   -0.37  217 |   -6.80  279 |  WAS
 237  Peyton Watson             =  -0.91      755  |   -0.34  221 |   -0.57  233 |   -2.23  205 |  CLE
 238  Jordan McLaughlin         =  -0.92      263  |   -1.15  295 |   +0.24  142 |   +0.41  151 |  SAS
 239  Anthony Davis             =  -0.99      934  |   +0.27  148 |   -1.26  296 |   -6.52  272 |  WAS
 240  Keon Ellis                =  -1.00      540  |   -1.27  300 |   +0.28  128 |   -6.37  268 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Jarred Vanderbilt         =  -1.00      247  |   -1.22  298 |   +0.22  145 |   -4.56  239 |  LAL
 242  Kentavious Caldwell-Pope  =  -1.00      751  |   -0.22  207 |   -0.78  255 |   -3.01  220 |  PHI
 243  Carter Bryant             =  -1.00      542  |   -0.44  232 |   -0.56  232 |   +3.44  105 |  SAS
 244  Georges Niang             =  -1.02      583  |   +0.21  152 |   -1.23  293 |   -2.60  213 |  GSW
 245  Brandon Ingram            =  -1.04      416  |   -1.13  292 |   +0.09  162 |  -10.09  315 |  LAC
 246  Malik Monk                =  -1.04      410  |   -0.70  255 |   -0.34  209 |  -10.78  318 |  SAC
 247  Tim Hardaway Jr.          =  -1.07      235  |   -0.32  217 |   -0.75  250 |   -4.22  234 |  MIA
 248  Rui Hachimura             =  -1.12      738  |   +0.02  180 |   -1.14  282 |   -6.38  269 |  DEN
 249  Jase Richardson           =  -1.13      276  |   -1.42  309 |   +0.30  125 |   -4.73  242 |  ORL
 250  Hugo González             =  -1.15      448  |   -1.87  333 |   +0.72   81 |   +2.63  113 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  AJ Dybantsa               =  -1.16      997  |   -0.30  213 |   -0.86  261 |   -7.24  286 |  WAS
 252  Josh Giddey               =  -1.17      832  |   +0.88   92 |   -2.05  329 |   -7.11  284 |  CHI
 253  Aaron Nesmith             =  -1.21      812  |   -0.28  212 |   -0.93  267 |   -1.42  192 |  IND
 254  Saddiq Bey                =  -1.21      966  |   +0.06  171 |   -1.27  298 |   -5.05  249 |  NOP
 255  Zach LaVine               =  -1.22      736  |   +0.59  116 |   -1.81  321 |  -11.64  328 |  SAC
 256  Gary Trent Jr.            =  -1.22      228  |   -1.30  303 |   +0.08  164 |  -11.22  325 |  POR
 257  Anfernee Simons           =  -1.23      688  |   -0.57  245 |   -0.66  239 |   -3.33  224 |  PHI
 258  Jordan Poole              =  -1.25      538  |   +0.29  147 |   -1.54  311 |   -6.84  280 |  BKN
 259  Mitchell Robinson         =  -1.26      476  |   -1.84  329 |   +0.58   99 |   +3.56  101 |  BOS
 260  Grayson Allen             =  -1.26      738  |   -0.12  197 |   -1.14  281 |   -4.39  238 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Keaton Wagler             =  -1.26      647  |   -1.23  299 |   -0.04  178 |   -7.06  283 |  LAC
 262  Myron Gardner             =  -1.27      238  |   -0.94  276 |   -0.32  204 |   -5.76  259 |  MIA
 263  Sandro Mamukelashvili     =  -1.27      634  |   +0.03  176 |   -1.30  300 |   -0.14  168 |  LAL
 264  Sion James                =  -1.28      619  |   -1.43  310 |   +0.16  152 |   -5.27  254 |  CHA
 265  Isaac Okoro               =  -1.29      784  |   -0.96  278 |   -0.33  207 |   -6.56  274 |  CHI
 266  Matas Buzelis             =  -1.31      868  |   +0.55  120 |   -1.87  324 |   -6.53  273 |  CHI
 267  Dejounte Murray           =  -1.32      523  |   -0.08  189 |   -1.24  294 |   -6.60  275 |  PHX
 268  Ousmane Dieng             =  -1.34      394  |   +0.79   99 |   -2.13  332 |  -11.76  331 |  MIL
 269  Harrison Barnes           =  -1.36      398  |   -1.65  321 |   +0.29  126 |   +2.75  111 |  SAS
 270  Darryn Peterson           =  -1.36      826  |   -1.29  301 |   -0.08  187 |   -7.82  292 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Tyrese Proctor            =  -1.37      498  |   +0.01  181 |   -1.38  304 |   -5.94  263 |  CLE
 272  Myles Turner              =  -1.41      497  |   -1.34  305 |   -0.07  185 |  -11.67  329 |  MIL
 273  James Wiseman             =  -1.41      215  |   -2.61  342 |   +1.20   47 |   -8.85  303 |  NYK
 274  Trevon Brazile            =  -1.44      450  |   -0.86  268 |   -0.58  234 |   -4.09  230 |  DEN
 275  Brayden Burries           =  -1.44      825  |   +0.00  183 |   -1.44  306 |  -10.96  320 |  MIL
 276  Jarace Walker             =  -1.45      381  |   -1.30  304 |   -0.14  193 |   -4.28  236 |  IND
 277  Jaxson Hayes              =  -1.46      675  |   -1.51  313 |   +0.05  166 |   -9.16  305 |  UTA
 278  Anthony Black             =  -1.46      852  |   -0.30  214 |   -1.16  284 |   -0.75  181 |  ORL
 279  Khris Middleton           =  -1.47      321  |   -1.39  306 |   -0.08  186 |   -9.59  312 |  WAS
 280  Pelle Larsson             =  -1.49      770  |   -1.74  325 |   +0.26  136 |   -0.19  170 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Andre Drummond            =  -1.50      283  |   -2.02  336 |   +0.51  104 |   -5.05  248 |  NYK
 282  Oso Ighodaro              =  -1.51      689  |   -1.07  287 |   -0.45  228 |   -5.91  262 |  PHX
 283  Charles Bassey            =  -1.51      561  |   -0.78  262 |   -0.74  249 |   -4.74  243 |  GSW
 284  Draymond Green            =  -1.56      622  |   -0.95  277 |   -0.62  235 |   -4.98  245 |  GSW
 285  Keegan Murray             =  -1.59      522  |   -0.86  269 |   -0.73  245 |  -12.02  334 |  SAC
 286  Noah Clowney              =  -1.64      701  |   +0.10  167 |   -1.74  317 |   -7.40  289 |  BKN
 287  Egor Dëmin                =  -1.66      556  |   +0.38  133 |   -2.04  328 |   -6.69  278 |  BKN
 288  Bilal Coulibaly           =  -1.70      750  |   -0.53  239 |   -1.17  287 |   -7.72  291 |  WAS
 289  Chaney Johnson            =  -1.70      248  |   -2.39  340 |   +0.69   85 |  -14.03  340 |  BKN
 290  Ronald Holland II         =  -1.72      483  |   -1.86  332 |   +0.14  155 |   -2.15  204 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Nikola Vučević            =  -1.76      443  |   -0.68  253 |   -1.07  277 |   -3.09  222 |  ORL
 292  RJ Barrett                =  -1.76      773  |   -1.40  307 |   -0.36  215 |   -5.27  256 |  TOR
 293  Devin Booker              =  -1.76     1127  |   -0.00  184 |   -1.76  319 |   -4.91  244 |  PHX
 294  Jayson Kent               =  -1.77      307  |   -1.65  319 |   -0.12  191 |   -6.97  281 |  POR
 295  Baba Miller               =  -1.78      309  |   -0.37  224 |   -1.41  305 |  -11.06  323 |  LAC
 296  Marvin Bagley III         =  -1.79      407  |   -0.70  256 |   -1.09  278 |   -7.89  293 |  DEN
 297  Jaylin Williams           =  -1.80      207  |   -0.75  260 |   -1.04  276 |   -8.44  298 |  OKC
 298  Leaky Black               =  -1.80      397  |   -2.32  339 |   +0.52  103 |  -12.97  337 |  SAC
 299  Nolan Traore              =  -1.81      312  |   +0.33  140 |   -2.14  333 |  -10.44  317 |  BKN
 300  Bub Carrington            =  -1.83      404  |   -0.20  205 |   -1.63  315 |  -10.10  316 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Jose Alvarado             =  -1.83      310  |   -1.85  331 |   +0.03  171 |   -7.35  287 |  NYK
 302  Deandre Ayton             =  -1.84      323  |   -0.59  247 |   -1.25  295 |  -11.46  326 |  WAS
 303  Josh Okogie               =  -1.84      513  |   -2.92  344 |   +1.09   50 |   -9.72  313 |  UTA
 304  Derik Queen               =  -1.84      732  |   -1.20  297 |   -0.64  237 |   -6.31  266 |  NOP
 305  Kasparas Jakučionis       =  -1.87      379  |   -1.47  312 |   -0.40  220 |  -12.74  336 |  MIL
 306  Mikal Bridges             =  -1.95      981  |   -1.65  322 |   -0.30  201 |   -1.12  188 |  NYK
 307  De'Andre Hunter           =  -1.98      951  |   -1.65  320 |   -0.33  206 |  -11.74  330 |  SAC
 308  Jamal Shead               =  -2.02      752  |   -0.24  208 |   -1.78  320 |   -4.99  247 |  TOR
 309  Ziaire Williams           =  -2.02      633  |   +0.15  161 |   -2.17  335 |   -1.11  187 |  LAL
 310  Jamal Cain                =  -2.04      282  |   -1.95  334 |   -0.09  190 |   -8.64  300 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Lauri Markkanen           =  -2.06      537  |   -0.05  188 |   -2.01  326 |  -10.82  319 |  UTA
 312  Kel'el Ware               =  -2.09      779  |   -1.16  296 |   -0.93  266 |  -11.92  332 |  MIL
 313  Royce O'Neale             =  -2.11      370  |   -1.76  326 |   -0.35  213 |   -9.47  309 |  CHA
 314  Tyler Herro               =  -2.12      852  |   +0.47  128 |   -2.59  341 |  -11.49  327 |  MIL
 315  Moussa Diabaté            =  -2.12      740  |   -2.87  343 |   +0.75   79 |   -7.38  288 |  CHA
 316  Jock Landale              =  -2.13      285  |   -0.11  194 |   -2.02  327 |   -8.81  302 |  ATL
 317  Bogdan Bogdanović         =  -2.18      308  |   +0.14  162 |   -2.32  338 |   -3.50  227 |  HOU
 318  Spencer Jones             =  -2.23      216  |   -1.40  308 |   -0.83  256 |  -16.70  344 |  DEN
 319  Nate Ament                =  -2.28      515  |   +0.14  164 |   -2.42  340 |  -14.30  342 |  MIL
 320  John Collins              =  -2.30      784  |   -1.09  288 |   -1.21  290 |   -2.29  207 |  DET


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Leonard Miller            =  -2.30      246  |   -1.29  302 |   -1.01  275 |  -12.42  335 |  CHI
 322  Darius Acuff Jr.          =  -2.30     1098  |   -0.76  261 |   -1.54  310 |  -11.96  333 |  SAC
 323  DeMar DeRozan             =  -2.35      538  |   -1.14  294 |   -1.21  292 |   -6.61  276 |  DEN
 324  Caleb Wilson              =  -2.43      329  |   -0.27  211 |   -2.15  334 |  -14.12  341 |  CHI
 325  Naji Marshall             =  -2.43      579  |   -2.12  338 |   -0.31  202 |   -4.33  237 |  DAL
 326  Max Strus                 =  -2.49      631  |   -1.79  328 |   -0.70  242 |  -11.03  321 |  LAC
 327  Will Richard              =  -2.50      528  |   -0.68  254 |   -1.82  322 |   -8.19  296 |  GSW
 328  Moritz Wagner             =  -2.51      349  |   -1.62  317 |   -0.90  265 |  -13.72  338 |  BKN
 329  Collin Sexton             =  -2.52      540  |   -1.56  315 |   -0.96  269 |   -4.14  231 |  LAL
 330  Kingston Flemings         =  -2.52      710  |   -0.34  220 |   -2.19  336 |   -5.24  253 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Isaiah Stewart            =  -2.55      526  |   -1.78  327 |   -0.77  254 |   -3.36  225 |  MEM
 332  Mario Hezonja             =  -2.56      411  |   -0.97  281 |   -1.59  312 |   -9.22  307 |  CLE
 333  Brice Sensabaugh          =  -2.63      683  |   -0.88  270 |   -1.75  318 |   -9.56  311 |  UTA
 334  Payton Pritchard          =  -2.63      832  |   -1.65  323 |   -0.98  271 |   +2.42  116 |  BOS
 335  Precious Achiuwa          =  -2.73      671  |   -1.09  289 |   -1.64  316 |  -14.01  339 |  SAC
 336  Jaren Jackson Jr.         =  -2.75      237  |   -0.79  263 |   -1.96  325 |  -18.02  345 |  UTA
 337  Jalen Green               =  -2.93      877  |   -1.59  316 |   -1.34  302 |   -9.27  308 |  NOP
 338  Yaxel Lendeborg           =  -3.08     1061  |   -1.01  283 |   -2.07  330 |   -5.83  261 |  GSW
 339  AJ Green                  =  -3.25      551  |   -1.99  335 |   -1.27  297 |  -16.08  343 |  MIL
 340  Darius Garland            =  -3.36      877  |   +0.09  169 |   -3.45  344 |  -10.04  314 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 28
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Nique Clifford            =  -3.47      371  |   -0.73  259 |   -2.73  342 |  -11.05  322 |  OKC
 342  Jeremiah Fears            =  -3.54     1059  |   -0.53  240 |   -3.00  343 |   -8.79  301 |  NOP
 343  Andrew Wiggins            =  -3.70      710  |   +0.23  151 |   -3.92  345 |   -6.49  270 |  MIA
 344  Luke Kornet               =  -3.88      458  |   -1.54  314 |   -2.33  339 |   -5.78  260 |  SAS
 345  Sidy Cissoko              =  -4.19      792  |   -4.11  345 |   -0.08  188 |   -6.32  267 |  POR
```
