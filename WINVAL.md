# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-27. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 December 27 Sunday, 476 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 202+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.5 points
per 48 minutes; pace = 97.6 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.77      957  |   +2.04   30 |   +4.74    2 |  +20.13    1 |  SAS
   2  Zach Edey                 =  +5.30      576  |   +2.29   20 |   +3.01    6 |  +18.13    3 |  MEM
   3  Dyson Daniels             =  +4.95     1000  |   +0.02  179 |   +4.93    1 |   +7.34   48 |  ATL
   4  De'Aaron Fox              =  +4.70      653  |   +2.77    8 |   +1.94   17 |  +19.11    2 |  SAS
   5  Alex Caruso               =  +4.69      459  |   +1.48   47 |   +3.21    4 |  +15.25    8 |  OKC
   6  Stephen Curry             =  +4.65      543  |   +3.14    3 |   +1.51   33 |   +9.55   24 |  GSW
   7  Derrick White             =  +4.59      881  |   +2.43   13 |   +2.16   14 |  +15.52    7 |  BOS
   8  Paul George               =  +4.57      758  |   +3.03    4 |   +1.54   30 |  +17.30    5 |  BOS
   9  Luka Dončić               =  +4.49      897  |   +3.65    2 |   +0.84   71 |  +10.34   19 |  LAL
  10  Landry Shamet             =  +3.98      791  |   +1.81   37 |   +2.16   15 |   +9.42   25 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Neemias Queta             =  +3.94      664  |   +1.30   56 |   +2.64    9 |  +17.62    4 |  BOS
  12  Cooper Flagg              =  +3.94     1023  |   +2.31   18 |   +1.63   29 |   +7.19   50 |  DAL
  13  Alperen Sengun            =  +3.84      935  |   +2.96    6 |   +0.88   67 |  +12.84   14 |  HOU
  14  Dylan Harper              =  +3.79      828  |   +2.04   29 |   +1.75   21 |  +15.59    6 |  SAS
  15  Jamal Murray              =  +3.60     1037  |   +2.65   10 |   +0.94   62 |   +8.01   38 |  DEN
  16  Damian Lillard            =  +3.51      540  |   +2.12   27 |   +1.39   38 |   +9.95   20 |  POR
  17  Karl-Anthony Towns        =  +3.40      995  |   +3.88    1 |   -0.48  229 |   +6.65   54 |  NYK
  18  Kevin Durant              =  +3.29     1032  |   +2.37   15 |   +0.91   65 |  +11.73   16 |  HOU
  19  Austin Reaves             =  +3.28      931  |   +2.78    7 |   +0.50  103 |   +8.52   34 |  LAL
  20  Sam Merrill               =  +3.18      656  |   +1.75   39 |   +1.43   37 |   +6.41   59 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Stephon Castle            =  +3.17     1040  |   +1.54   44 |   +1.63   27 |  +13.54    9 |  SAS
  22  Fred VanVleet             =  +3.08      768  |   +2.96    5 |   +0.12  159 |  +13.26   11 |  HOU
  23  Walker Kessler            =  +3.06      985  |   +2.27   22 |   +0.79   73 |   +9.00   30 |  LAL
  24  LaMelo Ball               =  +2.95      772  |   +0.69  109 |   +2.26   12 |   +9.05   28 |  MIN
  25  Jaden McDaniels           =  +2.85     1097  |   +1.31   54 |   +1.54   31 |   +7.85   40 |  MIN
  26  Paul Reed                 =  +2.85      632  |   +0.55  120 |   +2.29   10 |   +9.20   27 |  DET
  27  Sam Hauser                =  +2.81      647  |   +2.62   11 |   +0.19  149 |  +13.35   10 |  BOS
  28  Baylor Scheierman         =  +2.80      592  |   -0.34  218 |   +3.14    5 |  +12.74   15 |  BOS
  29  Andrew Nembhard           =  +2.73      902  |   +1.86   36 |   +0.87   68 |   +4.71   79 |  IND
  30  Jayson Tatum              =  +2.65      981  |   +1.00   80 |   +1.64   26 |  +10.91   17 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Derrick Jones Jr.         =  +2.59      791  |   -0.41  229 |   +3.00    7 |   -0.13  167 |  DEN
  32  Klay Thompson             =  +2.57      761  |   +1.87   35 |   +0.70   81 |   +6.05   64 |  MIA
  33  Gui Santos                =  +2.52      622  |   +1.51   46 |   +1.01   57 |   +4.77   77 |  GSW
  34  Patrick Williams          =  +2.48      441  |   +1.33   52 |   +1.16   46 |   +6.84   53 |  CHI
  35  Cam Spencer               =  +2.48      904  |   +2.36   16 |   +0.12  158 |   +8.48   35 |  MEM
  36  Jordan Goodwin            =  +2.45      581  |   +1.81   38 |   +0.64   88 |   +5.47   69 |  PHX
  37  Devin Vassell             =  +2.35      979  |   +0.66  110 |   +1.69   25 |  +12.98   13 |  SAS
  38  Daniss Jenkins            =  +2.35     1006  |   +1.91   34 |   +0.44  111 |   +5.27   71 |  DET
  39  Deni Avdija               =  +2.32     1010  |   +2.28   21 |   +0.04  171 |   +4.36   84 |  POR
  40  Day'Ron Sharpe            =  +2.31      804  |   +1.64   40 |   +0.68   82 |   +1.80  132 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Donovan Clingan           =  +2.29      868  |   +1.31   55 |   +0.97   59 |   +5.05   74 |  POR
  42  Jrue Holiday              =  +2.28      774  |   +2.15   26 |   +0.14  156 |   +5.04   75 |  POR
  43  Nikola Jokić              =  +2.27     1072  |   +0.98   83 |   +1.29   42 |   +5.95   65 |  DEN
  44  Desmond Bane              =  +2.22     1024  |   +0.93   86 |   +1.29   41 |   +4.71   78 |  ORL
  45  Duncan Robinson           =  +2.17      749  |   +2.43   14 |   -0.26  200 |   +5.78   67 |  DET
  46  Brandin Podziemski        =  +2.16     1002  |   +1.20   62 |   +0.96   60 |   +1.27  138 |  GSW
  47  Joan Beringer             =  +2.16      439  |   +2.02   32 |   +0.14  155 |   +9.76   21 |  MIN
  48  Cedric Coward             =  +2.14      975  |   +2.29   19 |   -0.15  195 |   +7.81   41 |  MEM
  49  Ausar Thompson            =  +2.08      924  |   +1.30   57 |   +0.78   74 |   +5.29   70 |  DET
  50  Scottie Barnes            =  +2.08      699  |   +1.10   70 |   +0.98   58 |   +2.70  112 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Kris Murray               =  +1.93      582  |   -0.34  220 |   +2.27   11 |  +10.59   18 |  MEM
  52  Kevin Porter Jr.          =  +1.92      212  |   +0.88   89 |   +1.04   53 |  +13.07   12 |  ORL
  53  Cameron Johnson           =  +1.91      748  |   +2.25   23 |   -0.35  216 |   +6.51   56 |  DEN
  54  Jabari Smith Jr.          =  +1.83      943  |   +1.58   42 |   +0.25  136 |   +9.70   22 |  HOU
  55  Zion Williamson           =  +1.82      983  |   +2.34   17 |   -0.51  230 |   -1.89  197 |  NOP
  56  Zuby Ejiofor              =  +1.81      405  |   +0.91   87 |   +0.91   66 |   +8.63   32 |  ATL
  57  Ace Bailey                =  +1.80     1016  |   +1.54   45 |   +0.26  133 |   -3.13  221 |  UTA
  58  Josh Hart                 =  +1.79      864  |   +0.01  181 |   +1.78   20 |   +4.05   87 |  NYK
  59  Herbert Jones             =  +1.65      729  |   -1.86  332 |   +3.51    3 |   -0.17  169 |  NOP
  60  Bobby Portis Jr.          =  +1.61      581  |   +0.84   92 |   +0.77   75 |   +3.76   94 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Jonathan Kuminga          =  +1.61      980  |   +0.16  160 |   +1.44   36 |   +6.61   55 |  MIN
  62  Trendon Watford           =  +1.60      320  |   -1.26  298 |   +2.86    8 |   +3.13  109 |  NOP
  63  Ryan Dunn                 =  +1.60      515  |   +0.11  167 |   +1.48   35 |   +3.34  104 |  PHX
  64  Jahmai Mashack            =  +1.56      225  |   +0.36  135 |   +1.20   45 |   +8.86   31 |  MEM
  65  Christian Braun           =  +1.56      912  |   +1.15   65 |   +0.40  117 |   +6.42   57 |  DEN
  66  Ajay Mitchell             =  +1.54      722  |   +0.70  107 |   +0.85   70 |   +5.54   68 |  OKC
  67  Santi Aldama              =  +1.54      366  |   +2.17   25 |   -0.63  236 |   +8.09   37 |  DAL
  68  Toumani Camara            =  +1.50     1036  |   -0.20  198 |   +1.70   23 |   +3.57   99 |  POR
  69  Kyrie Irving              =  +1.49      615  |   +1.03   78 |   +0.46  108 |   +3.96   90 |  DAL
  70  VJ Edgecombe              =  +1.49     1060  |   +1.25   59 |   +0.23  143 |   +0.87  143 |  PHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Giannis Antetokounmpo     =  +1.48      958  |   +1.25   60 |   +0.24  141 |   +3.49  101 |  MIA
  72  Nic Claxton               =  +1.47      466  |   +0.53  122 |   +0.94   64 |   +3.14  108 |  CHI
  73  Wendell Carter Jr.        =  +1.43      947  |   +0.76  103 |   +0.67   83 |   +3.73   95 |  ORL
  74  Daniel Gafford            =  +1.34      748  |   +2.65    9 |   -1.31  300 |   +4.84   76 |  DAL
  75  Aaron Wiggins             =  +1.33      670  |   -0.37  224 |   +1.70   24 |   +3.97   89 |  ATL
  76  Isaiah Hartenstein        =  +1.32      795  |   +1.45   49 |   -0.13  192 |   +3.98   88 |  OKC
  77  Corey Kispert             =  +1.29      392  |   +0.70  106 |   +0.59   97 |   +7.69   45 |  ATL
  78  Collin Gillespie          =  +1.26      669  |   +1.44   50 |   -0.18  197 |   +2.32  119 |  PHX
  79  Taylor Hendricks          =  +1.26      504  |   +1.03   77 |   +0.23  144 |   +6.08   61 |  MEM
  80  Gary Payton II            =  +1.25      427  |   +0.10  170 |   +1.15   47 |   +3.71   96 |  GSW


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Bennett Stirtz            =  +1.24      672  |   +0.15  164 |   +1.09   49 |   +3.76   93 |  OKC
  82  Goga Bitadze              =  +1.23      473  |   +0.61  113 |   +0.61   93 |   +4.44   82 |  ORL
  83  Shai Gilgeous-Alexander   =  +1.21     1037  |   +2.55   12 |   -1.33  303 |   +3.92   91 |  OKC
  84  Danny Wolf                =  +1.20      651  |   +0.50  127 |   +0.70   80 |   +0.64  148 |  BKN
  85  Davion Mitchell           =  +1.18     1076  |   +2.19   24 |   -1.01  271 |   +1.92  127 |  MIA
  86  Jalen Slawson             =  +1.15      416  |   +1.11   69 |   +0.04  170 |   +3.33  105 |  IND
  87  Allen Graves              =  +1.14      644  |   +0.79   95 |   +0.35  123 |   +0.70  146 |  TOR
  88  Marcus Smart              =  +1.14      557  |   -0.69  254 |   +1.82   19 |   +9.02   29 |  HOU
  89  Josh Green                =  +1.12      397  |   +0.36  137 |   +0.76   76 |   -1.03  185 |  UTA
  90  Tyrese Haliburton         =  +1.12      214  |   +0.61  116 |   +0.51  102 |   +9.65   23 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Trey Lyles                =  +1.09      691  |   +1.28   58 |   -0.18  198 |   +6.41   58 |  MIN
  92  Gradey Dick               =  +1.08      372  |   -0.14  196 |   +1.21   43 |   +0.18  162 |  LAC
  93  Ryan Kalkbrenner          =  +1.07      571  |   +2.02   33 |   -0.95  267 |   +1.38  136 |  CHA
  94  Noa Essengue              =  +1.04      364  |   +1.45   48 |   -0.41  224 |   +3.53  100 |  CHI
  95  Dean Wade                 =  +1.04      511  |   +1.10   71 |   -0.06  184 |   +2.14  123 |  PHI
  96  Alex Sarr                 =  +1.02      859  |   -0.61  250 |   +1.63   28 |   -3.04  219 |  WAS
  97  LeBron James              =  +1.01      788  |   +0.62  111 |   +0.39  120 |   +0.51  150 |  PHI
  98  Franz Wagner              =  +0.99      818  |   +0.79  100 |   +0.21  148 |   +2.38  117 |  ORL
  99  Pascal Siakam             =  +0.98      945  |   +0.84   93 |   +0.14  154 |   +2.35  118 |  IND
 100  Matisse Thybulle          =  +0.95      729  |   +0.31  145 |   +0.65   86 |   +7.70   44 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Jalen Suggs               =  +0.94      670  |   -0.43  231 |   +1.37   39 |   +4.39   83 |  ORL
 102  Christian Anderson        =  +0.92      508  |   +0.57  119 |   +0.35  122 |   +1.18  141 |  CHA
 103  Reed Sheppard             =  +0.88      541  |   +0.80   94 |   +0.08  166 |   +8.59   33 |  HOU
 104  Caleb Martin              =  +0.87      550  |   +2.03   31 |   -1.16  284 |   +6.07   62 |  DAL
 105  Jake LaRavia              =  +0.80      820  |   -0.24  205 |   +1.04   55 |   +6.07   63 |  LAL
 106  Bam Adebayo               =  +0.75     1056  |   +1.13   66 |   -0.39  219 |   +1.63  133 |  MIA
 107  Olivier-Maxence Prosper   =  +0.74      250  |   +0.41  132 |   +0.33  124 |   +7.88   39 |  MEM
 108  Ty Jerome                 =  +0.74      554  |   -1.15  292 |   +1.89   18 |   +5.89   66 |  MEM
 109  Jusuf Nurkić              =  +0.73      253  |   +1.07   72 |   -0.34  213 |   -0.62  176 |  UTA
 110  Aday Mara                 =  +0.73      661  |   +0.89   88 |   -0.16  196 |   +3.45  102 |  OKC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Buddy Hield               =  +0.71      556  |   +0.61  115 |   +0.10  162 |   +0.02  163 |  CHI
 112  Morez Johnson Jr.         =  +0.70      581  |   -0.37  223 |   +1.07   51 |   +3.69   98 |  DAL
 113  Tari Eason                =  +0.70      751  |   +0.35  139 |   +0.35  121 |   +8.20   36 |  HOU
 114  Kris Dunn                 =  +0.70      703  |   -0.26  206 |   +0.96   61 |   -1.85  195 |  DEN
 115  Zyon Pullin               =  +0.67      219  |   +0.27  147 |   +0.40  119 |   +7.78   42 |  MIN
 116  Mo Bamba                  =  +0.67      341  |   +0.21  155 |   +0.46  109 |   -2.08  201 |  UTA
 117  Jerami Grant              =  +0.64      524  |   +0.41  134 |   +0.23  145 |   +7.16   51 |  MEM
 118  Javonte Green             =  +0.62      454  |   -0.51  238 |   +1.13   48 |   +4.51   81 |  DET
 119  Cameron Boozer            =  +0.61      580  |   +1.32   53 |   -0.71  245 |   +6.35   60 |  MEM
 120  Jamison Battle            =  +0.60      552  |   +0.44  131 |   +0.16  152 |   +0.65  147 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Jaylen Clark              =  +0.60      242  |   -0.35  221 |   +0.94   63 |   +7.02   52 |  MIN
 122  Quentin Grimes            =  +0.59      880  |   -0.04  186 |   +0.64   89 |   +4.54   80 |  LAL
 123  Onyeka Okongwu            =  +0.59      943  |   +0.30  146 |   +0.29  127 |   +1.25  139 |  ATL
 124  Luka Garza                =  +0.58      369  |   +0.97   84 |   -0.39  221 |   +7.72   43 |  BOS
 125  Isaiah Joe                =  +0.58      564  |   +1.43   51 |   -0.85  258 |   +3.17  107 |  DET
 126  Ayo Dosunmu               =  +0.57     1096  |   -0.93  273 |   +1.51   34 |   +5.10   72 |  MIN
 127  Brook Lopez               =  +0.55      751  |   -0.96  277 |   +1.52   32 |   -3.60  228 |  LAC
 128  Ryan Conwell              =  +0.55      597  |   +0.50  125 |   +0.04  168 |   +2.04  124 |  MIA
 129  Jarrett Allen             =  +0.53      817  |   +0.94   85 |   -0.41  223 |   +0.33  156 |  CLE
 130  Jordan Hawkins            =  +0.51      249  |   +0.78  102 |   -0.26  201 |   +1.80  131 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Jakob Poeltl              =  +0.46      671  |   +0.41  133 |   +0.05  167 |   -0.71  178 |  TOR
 132  Grant Williams            =  +0.44      382  |   +1.16   64 |   -0.72  247 |   -0.04  165 |  CHA
 133  T.J. McConnell            =  +0.44      272  |   +0.17  158 |   +0.26  132 |   +2.29  120 |  IND
 134  Kevin Huerter             =  +0.43      842  |   -1.64  319 |   +2.07   16 |   +2.44  115 |  DET
 135  James Harden              =  +0.42     1019  |   -0.00  182 |   +0.42  114 |   -0.35  172 |  CLE
 136  Larry Nance Jr.           =  +0.41      346  |   -0.92  271 |   +1.33   40 |   +3.30  106 |  IND
 137  Thomas Bryant             =  +0.41      332  |   +0.70  108 |   -0.28  202 |   +0.27  159 |  CLE
 138  Keldon Johnson            =  +0.41      582  |   -0.09  189 |   +0.50  104 |   +7.68   46 |  SAS
 139  Joel Embiid               =  +0.40      699  |   -0.09  190 |   +0.49  105 |   +0.34  155 |  PHI
 140  Kelly Oubre Jr.           =  +0.32      793  |   +1.05   75 |   -0.72  248 |   +2.03  125 |  IND


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Brandon Miller            =  +0.32      927  |   +1.05   73 |   -0.74  251 |   -2.50  210 |  CHA
 142  Cade Cunningham           =  +0.29      524  |   +0.33  142 |   -0.04  178 |   +2.55  114 |  DET
 143  Alijah Martin             =  +0.29      398  |   -0.34  219 |   +0.63   92 |   -0.76  180 |  TOR
 144  Isaiah Collier            =  +0.28      330  |   -0.57  246 |   +0.85   69 |   -2.54  211 |  UTA
 145  Julius Randle             =  +0.28     1086  |   +1.01   79 |   -0.73  249 |   -2.58  212 |  BKN
 146  Julian Strawther          =  +0.27      264  |   +0.53  124 |   -0.26  199 |   +1.90  128 |  DEN
 147  Luke Kennard              =  +0.25      421  |   +0.35  138 |   -0.10  190 |   +1.22  140 |  PHX
 148  Adem Bona                 =  +0.20      351  |   +0.18  157 |   +0.02  175 |   -1.87  196 |  PHI
 149  Tyler Kolek               =  +0.20      321  |   +0.50  126 |   -0.30  204 |   +4.20   85 |  NYK
 150  Tidjane Salaün            =  +0.19      360  |   +0.17  159 |   +0.02  172 |   -1.55  192 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Terrence Shannon Jr       =  +0.19      568  |   +0.53  123 |   -0.34  212 |   +5.10   73 |  MIN
 152  Tre Jones                 =  +0.16      634  |   -0.89  269 |   +1.05   52 |   -0.68  177 |  CHI
 153  Jared McCain              =  +0.14      931  |   +1.23   61 |   -1.09  277 |   +2.28  121 |  OKC
 154  Miles Bridges             =  +0.14      930  |   +0.71  105 |   -0.57  234 |   -3.50  225 |  PHX
 155  Kenrich Williams          =  +0.14      748  |   -0.57  244 |   +0.71   79 |   +2.28  122 |  OKC
 156  Zach Collins              =  +0.13      220  |   +0.11  168 |   +0.01  176 |   -1.95  199 |  CHI
 157  Pete Nance                =  +0.12      334  |   +1.59   41 |   -1.47  308 |   -8.33  297 |  MIL
 158  Naz Reid                  =  +0.12      998  |   -0.49  236 |   +0.61   95 |   -2.86  214 |  CHA
 159  Donovan Mitchell          =  +0.11     1056  |   +2.05   28 |   -1.93  325 |   -0.60  175 |  CLE
 160  OG Anunoby                =  +0.10      865  |   -0.32  214 |   +0.41  116 |   +1.80  130 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Dennis Schröder           =  +0.09      502  |   -0.39  226 |   +0.48  106 |   -1.41  189 |  CHA
 162  Max Christie              =  +0.08      461  |   -0.19  197 |   +0.28  130 |   +1.53  135 |  DAL
 163  Jay Huff                  =  +0.07      340  |   -0.97  279 |   +1.04   54 |   +0.35  154 |  IND
 164  Dylan Cardwell            =  +0.06      240  |   -0.58  247 |   +0.64   87 |   -5.39  257 |  SAC
 165  Svi Mykhailiuk            =  +0.06      575  |   +0.47  129 |   -0.41  225 |   -3.87  230 |  UTA
 166  Mikel Brown Jr.           =  +0.03      729  |   -0.61  249 |   +0.63   90 |   -2.73  213 |  BKN
 167  Craig Porter Jr.          =  +0.01      291  |   -0.62  251 |   +0.63   91 |   +0.39  153 |  CLE
 168  Jericho Sims              =  -0.00      205  |   -0.11  194 |   +0.11  160 |   -9.07  304 |  MIL
 169  Jabari Walker             =  -0.00      366  |   +0.05  174 |   -0.05  180 |   -1.59  193 |  PHI
 170  Bryce McGowens            =  -0.00      296  |   -0.28  209 |   +0.28  128 |   -3.40  224 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  P.J. Washington           =  -0.01      672  |   -0.45  234 |   +0.44  110 |   +0.26  160 |  DAL
 172  Amen Thompson             =  -0.02      972  |   +0.03  176 |   -0.06  182 |   +7.24   49 |  HOU
 173  Dillon Brooks             =  -0.03      787  |   +1.11   68 |   -1.14  281 |   -4.17  235 |  PHX
 174  Obi Toppin                =  -0.03      588  |   +0.03  178 |   -0.06  181 |   +0.83  144 |  IND
 175  Jordan Walsh              =  -0.05      450  |   -0.23  203 |   +0.18  150 |   +9.24   26 |  BOS
 176  Kyle Filipowski           =  -0.05      208  |   -0.32  215 |   +0.28  131 |   -1.52  191 |  UTA
 177  Josh Dix                  =  -0.08      243  |   -0.84  265 |   +0.76   77 |   -0.42  173 |  OKC
 178  Scotty Pippen Jr.         =  -0.10      250  |   -0.91  270 |   +0.82   72 |   +2.38  116 |  MEM
 179  Jalen Smith               =  -0.10      613  |   +0.60  117 |   -0.70  241 |   -5.75  259 |  CHI
 180  Khaman Maluach            =  -0.10      622  |   +1.03   76 |   -1.14  280 |   -2.13  202 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Daeqwon Plowden           =  -0.12      212  |   -0.21  200 |   +0.09  164 |   -6.65  276 |  SAC
 182  Ja'Kobe Walter            =  -0.13      969  |   +0.79   99 |   -0.91  264 |   -2.41  208 |  TOR
 183  Kyle Kuzma                =  -0.15      722  |   -0.76  261 |   +0.61   96 |   -8.17  295 |  MIL
 184  Kyshawn George            =  -0.17     1047  |   +0.99   81 |   -1.16  285 |   -4.98  247 |  WAS
 185  Trae Young                =  -0.18     1123  |   -0.79  264 |   +0.61   94 |   -5.27  256 |  WAS
 186  Collin Murray-Boyles      =  -0.18      616  |   +0.87   90 |   -1.05  275 |   -2.34  206 |  TOR
 187  Coby White                =  -0.18      536  |   +1.13   67 |   -1.31  301 |   -4.18  236 |  CHA
 188  Micah Peavy               =  -0.19      354  |   -0.41  227 |   +0.21  147 |   +0.23  161 |  OKC
 189  Nickeil Alexander-Walker  =  -0.19      981  |   +0.24  150 |   -0.44  227 |   -0.46  174 |  ATL
 190  Norman Powell             =  -0.20      616  |   -0.22  202 |   +0.02  174 |   -6.09  264 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Jaylen Brown              =  -0.21      677  |   -0.63  252 |   +0.42  115 |   -0.17  170 |  PHI
 192  Ryan Rollins              =  -0.21      813  |   -0.64  253 |   +0.43  112 |   -8.45  299 |  MIL
 193  Evan Mobley               =  -0.22      683  |   +0.50  128 |   -0.71  244 |   -0.87  182 |  CLE
 194  Kobe Sanders              =  -0.28      591  |   +0.62  112 |   -0.89  261 |   -5.14  250 |  LAC
 195  Al Horford                =  -0.29      467  |   -2.49  341 |   +2.20   13 |   -2.00  200 |  GSW
 196  Michael Porter Jr.        =  -0.31      995  |   +0.99   82 |   -1.30  299 |   -3.86  229 |  NOP
 197  Jaylen Wells              =  -0.31      854  |   -0.56  242 |   +0.25  138 |   +3.90   92 |  MEM
 198  Scoot Henderson           =  -0.33      816  |   -2.05  336 |   +1.71   22 |   +0.42  151 |  POR
 199  Tristan da Silva          =  -0.35      884  |   +0.20  156 |   -0.55  232 |   +0.60  149 |  ORL
 200  Isaiah Jackson            =  -0.41      418  |   +0.79   97 |   -1.20  290 |   -7.63  291 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Jevon Carter              =  -0.42      333  |   -0.27  207 |   -0.15  194 |   +0.74  145 |  ORL
 202  Immanuel Quickley         =  -0.45      903  |   -0.55  241 |   +0.10  163 |   -2.26  204 |  TOR
 203  Brandon Williams          =  -0.46      402  |   +0.78  101 |   -1.24  294 |   -2.87  215 |  GSW
 204  Quenton Jackson           =  -0.46      441  |   -1.02  281 |   +0.55   99 |   -0.87  181 |  IND
 205  Jaylon Tyson              =  -0.50      385  |   -0.11  192 |   -0.39  222 |   -2.92  216 |  CLE
 206  Ja Morant                 =  -0.51      492  |   +0.31  144 |   -0.82  255 |   -0.11  166 |  POR
 207  CJ McCollum               =  -0.54      369  |   -0.10  191 |   -0.44  226 |   +1.30  137 |  ATL
 208  Bones Hyland              =  -0.58      522  |   +1.20   63 |   -1.78  321 |   +2.98  110 |  MIN
 209  Javon Small               =  -0.61      463  |   +1.56   43 |   -2.17  336 |   +1.83  129 |  MEM
 210  Nikola Jović              =  -0.62      346  |   -0.34  217 |   -0.29  203 |   -1.77  194 |  MIA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Keyonte George            =  -0.62     1095  |   +0.33  141 |   -0.96  269 |   -6.00  263 |  UTA
 212  Luguentz Dort             =  -0.62      748  |   +0.58  118 |   -1.20  289 |   -0.89  183 |  ATL
 213  Rudy Gobert               =  -0.63      962  |   -1.66  322 |   +1.03   56 |   +4.17   86 |  MIN
 214  Jaime Jaquez Jr.          =  -0.65      664  |   +0.07  172 |   -0.73  250 |   -9.17  306 |  MIL
 215  Ivica Zubac               =  -0.68      709  |   -0.02  183 |   -0.66  239 |   -0.94  184 |  IND
 216  Grant Nelson              =  -0.68      246  |   -0.21  201 |   -0.47  228 |   -7.18  285 |  BKN
 217  Will Riley                =  -0.68      434  |   -1.08  286 |   +0.40  118 |   -6.99  282 |  WAS
 218  Karlo Matković            =  -0.70      320  |   -1.12  291 |   +0.42  113 |   -5.95  262 |  NOP
 219  Zaccharie Risacher        =  -0.75      738  |   -1.03  284 |   +0.28  129 |   +0.28  158 |  DAL
 220  Julian Champagnie         =  -0.76      974  |   +0.22  153 |   -0.98  270 |   +7.38   47 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Miles McBride             =  -0.77      378  |   -0.41  228 |   -0.36  217 |   +0.02  164 |  NYK
 222  Meleek Thomas             =  -0.77      587  |   +1.05   74 |   -1.82  323 |   -2.40  207 |  CLE
 223  De'Anthony Melton         =  -0.78      558  |   -0.92  272 |   +0.14  157 |   -4.23  238 |  GSW
 224  Dominick Barlow           =  -0.78      261  |   -1.02  283 |   +0.24  142 |   -5.16  252 |  PHI
 225  Aaron Gordon              =  -0.79      755  |   +0.34  140 |   -1.12  279 |   +1.60  134 |  LAC
 226  Tyrese Maxey              =  -0.79     1090  |   +0.05  173 |   -0.84  257 |   -1.91  198 |  PHI
 227  Domantas Sabonis          =  -0.79      908  |   +0.72  104 |   -1.51  310 |  -11.17  324 |  SAC
 228  Braden Smith              =  -0.80      264  |   -1.45  311 |   +0.65   85 |   -6.50  270 |  IND
 229  Robert Williams III       =  -0.80      410  |   +0.79   98 |   -1.59  313 |   -2.96  217 |  POR
 230  Emanuel Sharp             =  -0.82      511  |   -1.04  285 |   +0.22  146 |   -9.49  310 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Oso Ighodaro              =  -0.82      671  |   -0.74  258 |   -0.08  187 |   -4.40  242 |  PHX
 232  Jalen Brunson             =  -0.84     1097  |   -0.50  237 |   -0.34  215 |   +0.97  142 |  NYK
 233  Jalen Johnson             =  -0.85      694  |   -1.10  288 |   +0.25  137 |   -1.17  188 |  ATL
 234  Walter Clayton Jr.        =  -0.85      467  |   +0.03  177 |   -0.88  260 |   +0.30  157 |  DAL
 235  Trey Murphy III           =  -0.87      763  |   +0.23  152 |   -1.10  278 |   -5.14  251 |  BKN
 236  Tre Johnson               =  -0.89      566  |   -0.52  239 |   -0.37  218 |   -6.80  278 |  WAS
 237  Jordan McLaughlin         =  -0.90      263  |   -1.16  293 |   +0.26  134 |   +0.41  152 |  SAS
 238  Tyrese Proctor            =  -0.93      486  |   +0.22  154 |   -1.15  282 |   -4.57  244 |  CLE
 239  Carter Bryant             =  -0.98      542  |   -0.44  232 |   -0.54  231 |   +3.44  103 |  SAS
 240  Jarred Vanderbilt         =  -0.98      247  |   -1.22  295 |   +0.24  140 |   -4.56  243 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Kentavious Caldwell-Pope  =  -1.00      751  |   -0.23  204 |   -0.77  254 |   -3.01  218 |  PHI
 242  Brandon Ingram            =  -1.00      416  |   -1.11  290 |   +0.11  161 |  -10.09  315 |  LAC
 243  Anthony Davis             =  -1.02      934  |   +0.25  149 |   -1.27  297 |   -6.52  271 |  WAS
 244  Yves Missi                =  -1.03      422  |   -1.00  280 |   -0.04  179 |   -8.33  296 |  NOP
 245  Keon Ellis                =  -1.04      540  |   -1.29  301 |   +0.25  135 |   -6.37  267 |  BKN
 246  Malik Monk                =  -1.06      410  |   -0.72  256 |   -0.34  210 |  -10.78  318 |  SAC
 247  Tim Hardaway Jr.          =  -1.08      235  |   -0.33  216 |   -0.75  253 |   -4.22  237 |  MIA
 248  Mitchell Robinson         =  -1.13      456  |   -1.60  317 |   +0.47  107 |   +3.70   97 |  BOS
 249  Jase Richardson           =  -1.13      276  |   -1.44  310 |   +0.30  126 |   -4.73  245 |  ORL
 250  Jordan Poole              =  -1.15      538  |   +0.27  148 |   -1.41  305 |   -6.84  279 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  AJ Dybantsa               =  -1.16      997  |   -0.29  211 |   -0.87  259 |   -7.24  287 |  WAS
 252  Hugo González             =  -1.16      443  |   -1.71  325 |   +0.56   98 |   +2.55  113 |  BOS
 253  Peyton Watson             =  -1.17      725  |   -0.85  266 |   -0.32  208 |   -2.46  209 |  CLE
 254  Zach LaVine               =  -1.19      736  |   +0.61  114 |   -1.80  322 |  -11.64  328 |  SAC
 255  Josh Giddey               =  -1.20      832  |   +0.87   91 |   -2.07  331 |   -7.11  284 |  CHI
 256  Rui Hachimura             =  -1.21      738  |   -0.04  185 |   -1.17  288 |   -6.38  268 |  DEN
 257  Gary Trent Jr.            =  -1.21      228  |   -1.30  304 |   +0.09  165 |  -11.22  325 |  POR
 258  Aaron Nesmith             =  -1.22      812  |   -0.28  208 |   -0.94  266 |   -1.42  190 |  IND
 259  Anfernee Simons           =  -1.23      688  |   -0.57  245 |   -0.65  238 |   -3.33  222 |  PHI
 260  Sion James                =  -1.25      619  |   -1.41  308 |   +0.16  151 |   -5.26  255 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Jamal Shead               =  -1.26      727  |   +0.16  161 |   -1.42  306 |   -3.94  231 |  TOR
 262  Grayson Allen             =  -1.27      738  |   -0.12  195 |   -1.15  283 |   -4.39  241 |  CHA
 263  Charles Bassey            =  -1.27      531  |   -0.56  243 |   -0.71  243 |   -3.96  232 |  GSW
 264  Sandro Mamukelashvili     =  -1.27      634  |   +0.02  180 |   -1.29  298 |   -0.14  168 |  LAL
 265  Myron Gardner             =  -1.28      238  |   -0.95  275 |   -0.33  209 |   -5.76  260 |  MIA
 266  Isaac Okoro               =  -1.30      784  |   -0.96  276 |   -0.34  211 |   -6.56  273 |  CHI
 267  Keaton Wagler             =  -1.30      647  |   -1.27  300 |   -0.04  177 |   -7.06  283 |  LAC
 268  Matas Buzelis             =  -1.32      868  |   +0.55  121 |   -1.87  324 |   -6.53  272 |  CHI
 269  Harrison Barnes           =  -1.34      398  |   -1.66  323 |   +0.31  125 |   +2.75  111 |  SAS
 270  Ousmane Dieng             =  -1.35      394  |   +0.79   96 |   -2.14  332 |  -11.76  331 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Darryn Peterson           =  -1.36      826  |   -1.30  303 |   -0.06  183 |   -7.82  293 |  UTA
 272  Georges Niang             =  -1.36      559  |   -0.05  187 |   -1.32  302 |   -3.57  227 |  GSW
 273  James Wiseman             =  -1.41      215  |   -2.61  342 |   +1.20   44 |   -8.85  303 |  NYK
 274  Myles Turner              =  -1.42      497  |   -1.34  306 |   -0.08  188 |  -11.67  329 |  MIL
 275  Saddiq Bey                =  -1.43      943  |   +0.11  169 |   -1.54  312 |   -5.52  258 |  NOP
 276  Jarace Walker             =  -1.45      381  |   -1.32  305 |   -0.13  193 |   -4.28  239 |  IND
 277  Khris Middleton           =  -1.47      321  |   -1.39  307 |   -0.08  186 |   -9.59  312 |  WAS
 278  Anthony Black             =  -1.48      852  |   -0.31  213 |   -1.17  287 |   -0.75  179 |  ORL
 279  Jaxson Hayes              =  -1.48      675  |   -1.52  314 |   +0.04  169 |   -9.16  305 |  UTA
 280  Brayden Burries           =  -1.49      825  |   -0.04  184 |   -1.45  307 |  -10.96  320 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Marvin Bagley III         =  -1.49      389  |   -0.45  233 |   -1.04  274 |   -6.94  280 |  DEN
 282  Andre Drummond            =  -1.50      283  |   -2.01  335 |   +0.52  101 |   -5.05  249 |  NYK
 283  Devin Booker              =  -1.51     1088  |   +0.16  162 |   -1.67  316 |   -5.02  248 |  PHX
 284  Trevon Brazile            =  -1.51      450  |   -0.95  274 |   -0.56  233 |   -4.09  233 |  DEN
 285  Pelle Larsson             =  -1.51      770  |   -1.76  327 |   +0.24  139 |   -0.19  171 |  MIA
 286  Keegan Murray             =  -1.58      522  |   -0.86  267 |   -0.72  246 |  -12.02  334 |  SAC
 287  Noah Clowney              =  -1.66      701  |   +0.08  171 |   -1.74  320 |   -7.40  290 |  BKN
 288  Draymond Green            =  -1.67      622  |   -1.02  282 |   -0.65  237 |   -4.98  246 |  GSW
 289  Bilal Coulibaly           =  -1.70      750  |   -0.53  240 |   -1.17  286 |   -7.72  292 |  WAS
 290  Egor Dëmin                =  -1.70      556  |   +0.36  136 |   -2.06  330 |   -6.69  277 |  BKN


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Ronald Holland II         =  -1.70      483  |   -1.86  331 |   +0.15  153 |   -2.15  203 |  DET
 292  Chaney Johnson            =  -1.72      248  |   -2.38  340 |   +0.66   84 |  -14.03  340 |  BKN
 293  Nikola Vučević            =  -1.76      443  |   -0.69  255 |   -1.06  276 |   -3.09  220 |  ORL
 294  Baba Miller               =  -1.77      309  |   -0.37  225 |   -1.39  304 |  -11.06  323 |  LAC
 295  Will Richard              =  -1.77      513  |   -0.29  212 |   -1.48  309 |   -6.31  265 |  GSW
 296  Leaky Black               =  -1.78      397  |   -2.31  339 |   +0.54  100 |  -12.97  337 |  SAC
 297  Jayson Kent               =  -1.78      307  |   -1.65  321 |   -0.13  191 |   -6.97  281 |  POR
 298  Jaylin Williams           =  -1.78      207  |   -0.75  260 |   -1.03  273 |   -8.44  298 |  OKC
 299  Bub Carrington            =  -1.82      404  |   -0.20  199 |   -1.62  315 |  -10.10  316 |  WAS
 300  Jose Alvarado             =  -1.82      310  |   -1.84  330 |   +0.02  173 |   -7.35  288 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Josh Okogie               =  -1.84      513  |   -2.93  344 |   +1.09   50 |   -9.72  313 |  UTA
 302  Deandre Ayton             =  -1.85      323  |   -0.60  248 |   -1.25  295 |  -11.46  326 |  WAS
 303  RJ Barrett                =  -1.85      737  |   -1.24  296 |   -0.61  235 |   -6.60  274 |  TOR
 304  Nolan Traore              =  -1.85      312  |   +0.31  143 |   -2.17  335 |  -10.44  317 |  BKN
 305  Kasparas Jakučionis       =  -1.86      379  |   -1.47  312 |   -0.39  220 |  -12.74  336 |  MIL
 306  De'Andre Hunter           =  -1.96      951  |   -1.65  320 |   -0.31  206 |  -11.74  330 |  SAC
 307  Mikal Bridges             =  -1.99      981  |   -1.67  324 |   -0.31  207 |   -1.12  187 |  NYK
 308  Ziaire Williams           =  -2.01      633  |   +0.15  165 |   -2.16  333 |   -1.11  186 |  LAL
 309  Jamal Cain                =  -2.04      282  |   -1.94  333 |   -0.10  189 |   -8.64  300 |  ORL
 310  Royce O'Neale             =  -2.09      370  |   -1.75  326 |   -0.34  214 |   -9.47  309 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Lauri Markkanen           =  -2.10      537  |   -0.08  188 |   -2.03  329 |  -10.82  319 |  UTA
 312  Kel'el Ware               =  -2.12      779  |   -1.18  294 |   -0.93  265 |  -11.92  332 |  MIL
 313  Jock Landale              =  -2.12      285  |   -0.11  193 |   -2.01  328 |   -8.81  302 |  ATL
 314  Moussa Diabaté            =  -2.12      740  |   -2.88  343 |   +0.76   78 |   -7.37  289 |  CHA
 315  Dejounte Murray           =  -2.13      493  |   -0.46  235 |   -1.67  317 |   -9.41  308 |  PHX
 316  Tyler Herro               =  -2.14      852  |   +0.45  130 |   -2.59  341 |  -11.49  327 |  MIL
 317  Derik Queen               =  -2.15      712  |   -1.25  297 |   -0.90  262 |   -7.20  286 |  NOP
 318  Bogdan Bogdanović         =  -2.18      308  |   +0.14  166 |   -2.31  338 |   -3.50  226 |  HOU
 319  Spencer Jones             =  -2.25      216  |   -1.42  309 |   -0.83  256 |  -16.70  344 |  DEN
 320  Nate Ament                =  -2.26      515  |   +0.15  163 |   -2.41  340 |  -14.30  342 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Darius Acuff Jr.          =  -2.29     1098  |   -0.77  262 |   -1.52  311 |  -11.96  333 |  SAC
 322  John Collins              =  -2.30      784  |   -1.10  287 |   -1.20  291 |   -2.29  205 |  DET
 323  Leonard Miller            =  -2.31      246  |   -1.29  302 |   -1.01  272 |  -12.42  335 |  CHI
 324  Naji Marshall             =  -2.43      579  |   -2.12  338 |   -0.31  205 |   -4.33  240 |  DAL
 325  Caleb Wilson              =  -2.44      329  |   -0.29  210 |   -2.16  334 |  -14.12  341 |  CHI
 326  Max Strus                 =  -2.48      631  |   -1.80  329 |   -0.68  240 |  -11.03  321 |  LAC
 327  DeMar DeRozan             =  -2.49      538  |   -1.26  299 |   -1.23  293 |   -6.61  275 |  DEN
 328  Moritz Wagner             =  -2.52      349  |   -1.62  318 |   -0.91  263 |  -13.72  338 |  BKN
 329  Isaiah Stewart            =  -2.53      526  |   -1.78  328 |   -0.75  252 |   -3.36  223 |  MEM
 330  Collin Sexton             =  -2.53      540  |   -1.58  316 |   -0.95  268 |   -4.14  234 |  LAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Kingston Flemings         =  -2.54      710  |   -0.36  222 |   -2.18  337 |   -5.24  254 |  ATL
 332  Brice Sensabaugh          =  -2.62      683  |   -0.88  268 |   -1.74  319 |   -9.55  311 |  UTA
 333  Mario Hezonja             =  -2.66      411  |   -0.97  278 |   -1.69  318 |   -9.22  307 |  CLE
 334  Yaxel Lendeborg           =  -2.69     1029  |   -0.72  257 |   -1.96  327 |   -5.22  253 |  GSW
 335  Precious Achiuwa          =  -2.70      671  |   -1.10  289 |   -1.60  314 |  -14.01  339 |  SAC
 336  Jalen Green               =  -2.73      850  |   -1.51  313 |   -1.22  292 |   -8.80  301 |  NOP
 337  Jaren Jackson Jr.         =  -2.75      237  |   -0.78  263 |   -1.96  326 |  -18.02  345 |  UTA
 338  Payton Pritchard          =  -2.76      798  |   -2.05  337 |   -0.71  242 |   +2.00  126 |  BOS
 339  Jeremiah Fears            =  -3.13     1030  |   -0.43  230 |   -2.71  342 |   -8.00  294 |  NOP
 340  AJ Green                  =  -3.26      551  |   -2.00  334 |   -1.26  296 |  -16.08  343 |  MIL


2026-27 NBA (WINVAL-style replica)    through games of 2026 December 27
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Darius Garland            =  -3.43      877  |   +0.03  175 |   -3.47  344 |  -10.04  314 |  LAC
 342  Nique Clifford            =  -3.48      371  |   -0.75  259 |   -2.73  343 |  -11.05  322 |  OKC
 343  Andrew Wiggins            =  -3.67      710  |   +0.24  151 |   -3.91  345 |   -6.49  269 |  MIA
 344  Luke Kornet               =  -3.87      458  |   -1.54  315 |   -2.33  339 |   -5.78  261 |  SAS
 345  Sidy Cissoko              =  -4.19      792  |   -4.12  345 |   -0.07  185 |   -6.32  266 |  POR
```
