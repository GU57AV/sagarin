# WINVAL-style NBA player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [Men's D-I](WINVAL_MEN.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-11-29. Regenerate with `python -m winval page --markdown > WINVAL.md`.

```
WINVAL-STYLE NBA PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md

Through games of 2026 November 29 Sunday, 294 games.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
48 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.

Players with 127+ minutes. Ratings are pulled toward average by 2000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +1.6 points
per 48 minutes; pace = 97.6 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Victor Wembanyama         =  +6.60      616  |   +2.57    4 |   +4.03    1 |  +24.14    1 |  SAS
   2  De'Aaron Fox              =  +5.04      520  |   +2.00   23 |   +3.03    7 |  +22.46    2 |  SAS
   3  Alex Caruso               =  +4.71      281  |   +1.32   57 |   +3.39    4 |  +19.46    5 |  OKC
   4  Dylan Harper              =  +3.86      526  |   +2.03   22 |   +1.83   20 |  +18.71    6 |  SAS
   5  Luka Dončić               =  +3.76      653  |   +2.60    2 |   +1.16   48 |  +12.97   17 |  LAL
   6  Cam Spencer               =  +3.63      489  |   +2.19   15 |   +1.45   28 |  +14.22   10 |  MEM
   7  Landry Shamet             =  +3.61      554  |   +1.37   49 |   +2.25   14 |  +11.76   25 |  NYK
   8  Stephen Curry             =  +3.53      265  |   +0.19  145 |   +3.34    5 |  +12.63   20 |  GSW
   9  Jaden McDaniels           =  +3.50      707  |   +1.50   43 |   +2.00   19 |  +13.04   16 |  MIN
  10  Neemias Queta             =  +3.41      451  |   +0.59  101 |   +2.82    9 |  +16.25    8 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Jabari Smith Jr.          =  +3.40      652  |   +2.26   14 |   +1.14   51 |  +13.09   15 |  HOU
  12  Zach Edey                 =  +3.30      317  |   -0.63  238 |   +3.93    2 |  +16.72    7 |  MEM
  13  Cooper Flagg              =  +3.21      608  |   +1.13   66 |   +2.08   17 |   +7.37   69 |  DAL
  14  Austin Reaves             =  +3.19      496  |   +2.45    8 |   +0.73   80 |  +12.89   18 |  LAL
  15  Dyson Daniels             =  +3.16      604  |   -0.17  186 |   +3.33    6 |   +8.74   55 |  ATL
  16  Donovan Clingan           =  +3.04      534  |   +1.53   41 |   +1.51   26 |  +11.04   35 |  POR
  17  Walker Kessler            =  +2.88      599  |   +2.26   13 |   +0.62   85 |  +11.65   28 |  LAL
  18  Ajay Mitchell             =  +2.86      512  |   +1.42   45 |   +1.44   29 |   +7.31   70 |  OKC
  19  Kevin Durant              =  +2.81      662  |   +2.34   10 |   +0.48   99 |  +11.92   22 |  HOU
  20  Sam Hauser                =  +2.81      432  |   +1.85   28 |   +0.97   62 |  +14.36    9 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Karl-Anthony Towns        =  +2.79      620  |   +1.82   30 |   +0.97   61 |   +8.83   51 |  NYK
  22  Damian Lillard            =  +2.75      540  |   +1.36   52 |   +1.39   32 |   +9.73   41 |  POR
  23  Paul Reed                 =  +2.68      493  |   +1.51   42 |   +1.17   47 |  +11.21   31 |  DET
  24  Derrick White             =  +2.67      568  |   +1.54   40 |   +1.13   53 |  +11.74   26 |  BOS
  25  Daniss Jenkins            =  +2.63      584  |   +0.58  102 |   +2.05   18 |   +8.60   56 |  DET
  26  Paul George               =  +2.62      510  |   +1.84   29 |   +0.78   78 |  +13.12   14 |  BOS
  27  Fred VanVleet             =  +2.62      509  |   +2.06   18 |   +0.55   92 |  +13.35   12 |  HOU
  28  Daniel Gafford            =  +2.56      426  |   +2.47    7 |   +0.08  156 |   +8.95   49 |  DAL
  29  Ayo Dosunmu               =  +2.44      679  |   -0.44  212 |   +2.89    8 |  +11.14   34 |  MIN
  30  Goga Bitadze              =  +2.41      255  |   +1.61   38 |   +0.80   76 |  +11.18   33 |  ORL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jamal Murray              =  +2.40      660  |   +1.94   26 |   +0.46  100 |   +7.26   72 |  DEN
  32  Kyrie Irving              =  +2.37      464  |   +2.00   24 |   +0.37  113 |   +7.27   71 |  DAL
  33  Luke Kennard              =  +2.30      300  |   +2.51    6 |   -0.21  186 |   +9.77   40 |  PHX
  34  Giannis Antetokounmpo     =  +2.28      583  |   +1.71   32 |   +0.57   91 |   +5.46   87 |  MIA
  35  Jrue Holiday              =  +2.27      561  |   +2.29   12 |   -0.03  167 |   +8.29   60 |  POR
  36  Alperen Sengun            =  +2.24      589  |   +2.14   17 |   +0.10  150 |  +11.52   29 |  HOU
  37  Corey Kispert             =  +2.21      157  |   +0.86   74 |   +1.34   35 |  +19.79    4 |  ATL
  38  LaMelo Ball               =  +2.12      542  |   -0.16  184 |   +2.29   12 |  +12.55   21 |  MIN
  39  Ausar Thompson            =  +2.07      532  |   +0.69   90 |   +1.39   33 |   +8.00   63 |  DET
  40  Christian Braun           =  +2.05      600  |   +1.38   48 |   +0.67   83 |   +7.39   68 |  DEN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Ryan Dunn                 =  +2.03      286  |   +0.74   85 |   +1.28   38 |   +9.14   46 |  PHX
  42  Cameron Johnson           =  +2.02      437  |   +2.57    3 |   -0.55  223 |   +7.84   65 |  DEN
  43  Klay Thompson             =  +2.01      442  |   +2.30   11 |   -0.29  191 |   +6.72   78 |  MIA
  44  Cedric Coward             =  +2.01      576  |   +2.19   16 |   -0.17  183 |   +9.64   42 |  MEM
  45  Jayson Tatum              =  +2.01      621  |   +0.35  124 |   +1.66   23 |   +9.01   48 |  BOS
  46  Jonathan Kuminga          =  +1.99      627  |   +0.75   84 |   +1.24   42 |  +11.20   32 |  MIN
  47  Deni Avdija               =  +1.97      577  |   +2.05   20 |   -0.08  172 |   +8.83   50 |  POR
  48  Allen Graves              =  +1.93      343  |   +1.61   36 |   +0.32  121 |   +8.43   59 |  TOR
  49  Joel Embiid               =  +1.81      476  |   +0.30  130 |   +1.52   25 |   +7.13   75 |  PHI
  50  Anthony Edwards           =  +1.79      135  |   +0.67   92 |   +1.13   54 |  +21.05    3 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Jordan Goodwin            =  +1.79      310  |   +1.70   33 |   +0.09  153 |   +8.47   57 |  PHX
  52  Joan Beringer             =  +1.77      357  |   +1.94   25 |   -0.17  182 |  +10.59   36 |  MIN
  53  Patrick Williams          =  +1.72      245  |   +0.46  112 |   +1.26   41 |   +6.84   77 |  CHI
  54  Marcus Smart              =  +1.67      296  |   +0.25  137 |   +1.41   31 |  +13.14   13 |  HOU
  55  Collin Gillespie          =  +1.66      477  |   +0.49  107 |   +1.17   46 |   +4.79   97 |  PHX
  56  Josh Green                =  +1.65      394  |   +0.81   80 |   +0.84   74 |   -0.56  162 |  UTA
  57  Stephon Castle            =  +1.53      639  |   +1.01   70 |   +0.52   96 |  +12.74   19 |  SAS
  58  Taylor Hendricks          =  +1.51      272  |   +1.91   27 |   -0.39  208 |  +11.45   30 |  MEM
  59  Keldon Johnson            =  +1.43      506  |   +0.28  132 |   +1.15   50 |  +10.17   37 |  SAS
  60  Trey Lyles                =  +1.37      406  |   +1.27   61 |   +0.10  149 |   +9.80   39 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Toumani Camara            =  +1.37      603  |   +0.82   78 |   +0.54   93 |   +7.60   67 |  POR
  62  VJ Edgecombe              =  +1.33      682  |   +0.97   72 |   +0.36  115 |   +4.15   99 |  PHI
  63  Alijah Martin             =  +1.32      208  |   +0.00  164 |   +1.32   36 |   +8.04   62 |  TOR
  64  Jerami Grant              =  +1.31      332  |   +1.55   39 |   -0.24  189 |   +9.91   38 |  MEM
  65  Georges Niang             =  +1.29      363  |   -0.23  189 |   +1.53   24 |   +3.85  105 |  GSW
  66  Jaylen Wells              =  +1.28      553  |   -0.81  249 |   +2.08   16 |   +7.75   66 |  MEM
  67  Sam Merrill               =  +1.26      325  |   +0.61   99 |   +0.65   84 |   +3.91  104 |  CLE
  68  Trendon Watford           =  +1.25      149  |   -0.84  255 |   +2.09   15 |   +4.12  100 |  NOP
  69  Onyeka Okongwu            =  +1.23      585  |   +0.85   75 |   +0.37  112 |   +4.94   93 |  ATL
  70  Jaylen Clark              =  +1.21      163  |   +0.32  128 |   +0.89   69 |  +13.89   11 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Duncan Robinson           =  +1.20      367  |   +1.23   62 |   -0.04  168 |   +7.93   64 |  DET
  72  Herbert Jones             =  +1.19      535  |   -1.59  307 |   +2.77   10 |   -1.15  173 |  NOP
  73  Gary Payton II            =  +1.14      254  |   +0.02  161 |   +1.12   55 |   +5.20   90 |  GSW
  74  Andrew Nembhard           =  +1.13      527  |   +1.29   59 |   -0.16  178 |   -0.06  154 |  IND
  75  Franz Wagner              =  +1.10      688  |   +1.47   44 |   -0.37  204 |   +0.88  142 |  ORL
  76  Jaylon Tyson              =  +1.08      257  |   +1.29   58 |   -0.21  187 |   +3.78  107 |  CLE
  77  Tyrese Proctor            =  +1.07      383  |   +2.06   19 |   -0.99  260 |   +2.74  119 |  CLE
  78  Zion Williamson           =  +1.04      590  |   +2.05   21 |   -1.01  263 |   -1.74  183 |  NOP
  79  Zuby Ejiofor              =  +1.03      171  |   -0.16  185 |   +1.19   43 |  +11.67   27 |  ATL
  80  Devin Vassell             =  +1.01      581  |   -0.31  197 |   +1.32   37 |  +11.91   23 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Quentin Grimes            =  +1.00      516  |   -0.35  199 |   +1.34   34 |   +8.24   61 |  LAL
  82  Gradey Dick               =  +0.99      244  |   +0.17  148 |   +0.82   75 |   +3.02  116 |  LAC
  83  Brook Lopez               =  +0.98      464  |   -0.72  244 |   +1.70   22 |   -2.09  188 |  LAC
  84  Sandro Mamukelashvili     =  +0.94      435  |   +1.36   51 |   -0.42  210 |   +7.26   73 |  LAL
  85  Isaiah Joe                =  +0.91      191  |   +0.65   95 |   +0.25  126 |   +9.53   44 |  DET
  86  Noa Essengue              =  +0.90      221  |   +0.80   81 |   +0.10  151 |   +2.40  126 |  CHI
  87  Nic Claxton               =  +0.89      194  |   +0.01  163 |   +0.88   70 |   +6.10   82 |  CHI
  88  Emanuel Sharp             =  +0.89      333  |   +0.10  155 |   +0.79   77 |   -3.62  205 |  SAC
  89  Matisse Thybulle          =  +0.88      492  |   +0.42  118 |   +0.45  101 |   +8.79   53 |  LAL
  90  Reed Sheppard             =  +0.84      335  |   +1.08   69 |   -0.24  188 |   +9.43   45 |  HOU


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Aaron Wiggins             =  +0.83      484  |   -0.15  183 |   +0.99   59 |   +4.38   98 |  ATL
  92  Kris Murray               =  +0.82      259  |   -1.56  306 |   +2.38   11 |   +9.62   43 |  MEM
  93  Jalen Slawson             =  +0.80      264  |   +0.26  134 |   +0.54   94 |   +2.05  130 |  IND
  94  Thomas Bryant             =  +0.80      200  |   +0.82   79 |   -0.02  166 |   +4.97   92 |  CLE
  95  Aaron Gordon              =  +0.75      525  |   +0.56  103 |   +0.18  131 |   +5.35   88 |  DEN
  96  Bobby Portis Jr.          =  +0.73      366  |   +0.11  153 |   +0.61   86 |   +2.58  122 |  MIA
  97  Charles Bassey            =  +0.71      302  |   -0.35  200 |   +1.06   57 |   +0.44  150 |  GSW
  98  Jordan Hawkins            =  +0.70      136  |   +0.27  133 |   +0.43  104 |   +4.93   95 |  CHI
  99  Javonte Green             =  +0.69      374  |   -0.02  167 |   +0.71   81 |   +6.14   81 |  DET
 100  Robert Williams III       =  +0.68      265  |   +1.64   35 |   -0.96  255 |   +5.18   91 |  POR


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Jakob Poeltl              =  +0.67      425  |   +0.65   96 |   +0.02  162 |   +2.80  118 |  TOR
 102  Tyler Kolek               =  +0.67      223  |   +0.52  106 |   +0.15  136 |   +8.45   58 |  NYK
 103  Olivier-Maxence Prosper   =  +0.66      190  |   +0.56  104 |   +0.11  147 |   +8.76   54 |  MEM
 104  Nikola Jović              =  +0.66      129  |   +0.24  139 |   +0.42  106 |   +6.19   80 |  MIA
 105  Kobe Sanders              =  +0.65      355  |   +0.61   98 |   +0.03  161 |   -1.21  175 |  LAC
 106  Isaiah Hartenstein        =  +0.64      519  |   +1.20   63 |   -0.56  224 |   +2.03  131 |  OKC
 107  Brandin Podziemski        =  +0.64      587  |   +0.06  158 |   +0.58   90 |   -1.13  172 |  GSW
 108  LeBron James              =  +0.62      516  |   +0.44  116 |   +0.18  132 |   +3.09  115 |  PHI
 109  Gui Santos                =  +0.62      318  |   +2.55    5 |   -1.93  314 |   +0.21  153 |  GSW
 110  Nickeil Alexander-Walker  =  +0.61      596  |   +0.02  162 |   +0.60   89 |   +3.38  110 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Ja Morant                 =  +0.58      132  |   +1.15   65 |   -0.57  225 |  +11.84   24 |  POR
 112  Josh Dix                  =  +0.57      173  |   +0.26  135 |   +0.31  122 |   +3.73  109 |  OKC
 113  Tyrese Haliburton         =  +0.57      132  |   +0.23  141 |   +0.34  117 |   +5.55   85 |  IND
 114  Nikola Jokić              =  +0.56      665  |   +0.42  119 |   +0.14  139 |   +3.81  106 |  DEN
 115  Shai Gilgeous-Alexander   =  +0.55      646  |   +1.65   34 |   -1.10  275 |   +2.12  129 |  OKC
 116  Ty Jerome                 =  +0.55      472  |   +0.71   87 |   -0.16  179 |   +5.65   83 |  MEM
 117  Mo Bamba                  =  +0.53      327  |   +0.20  144 |   +0.33  118 |   -2.69  195 |  UTA
 118  Ryan Conwell              =  +0.50      317  |   +0.36  120 |   +0.14  141 |   +3.00  117 |  MIA
 119  Davion Mitchell           =  +0.44      680  |   +1.36   50 |   -0.92  252 |   +1.56  135 |  MIA
 120  Rudy Gobert               =  +0.44      591  |   -1.81  316 |   +2.25   13 |   +8.80   52 |  MIN


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Braden Smith              =  +0.40      198  |   -0.54  226 |   +0.94   64 |   -1.83  184 |  IND
 122  Kenrich Williams          =  +0.40      432  |   -0.71  243 |   +1.11   56 |   +2.17  128 |  OKC
 123  Luka Garza                =  +0.39      269  |   +0.48  109 |   -0.08  173 |   +5.58   84 |  BOS
 124  Aday Mara                 =  +0.39      359  |   +0.21  143 |   +0.18  133 |   +2.56  123 |  OKC
 125  Ronald Holland II         =  +0.39      258  |   -0.46  216 |   +0.85   72 |   +6.21   79 |  DET
 126  Julian Champagnie         =  +0.39      576  |   +1.27   60 |   -0.89  250 |   +9.09   47 |  SAS
 127  Bennett Stirtz            =  +0.35      386  |   -0.02  168 |   +0.37  114 |   +1.76  134 |  OKC
 128  Tari Eason                =  +0.32      483  |   -0.60  233 |   +0.92   65 |   +7.16   74 |  HOU
 129  Tristan da Silva          =  +0.28      503  |   +0.74   86 |   -0.46  212 |   -0.93  169 |  ORL
 130  Anthony Davis             =  +0.25      581  |   +0.84   76 |   -0.58  227 |   -2.98  197 |  WAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Donovan Mitchell          =  +0.24      633  |   +1.77   31 |   -1.53  302 |   -0.43  160 |  CLE
 132  Jaylen Brown              =  +0.24      532  |   -0.63  237 |   +0.86   71 |   +2.67  120 |  PHI
 133  Ryan Rollins              =  +0.22      468  |   -0.62  236 |   +0.84   73 |   -5.70  231 |  MIL
 134  Egor Dëmin                =  +0.21      304  |   +1.38   47 |   -1.18  281 |   -2.33  191 |  BKN
 135  Zaccharie Risacher        =  +0.20      460  |   -1.28  292 |   +1.48   27 |   +0.43  151 |  DAL
 136  Immanuel Quickley         =  +0.20      552  |   -0.10  173 |   +0.31  123 |   +0.42  152 |  TOR
 137  Pelle Larsson             =  +0.18      458  |   -1.00  275 |   +1.18   45 |   +1.89  132 |  MIA
 138  Bam Adebayo               =  +0.15      632  |   +1.34   54 |   -1.19  283 |   +1.14  138 |  MIA
 139  Craig Porter Jr.          =  +0.14      153  |   -0.37  201 |   +0.51   97 |   +0.63  148 |  CLE
 140  Collin Murray-Boyles      =  +0.14      406  |   +0.69   89 |   -0.55  222 |   -0.14  157 |  TOR


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Al Horford                =  +0.13      287  |   -3.67  330 |   +3.81    3 |   -1.87  185 |  GSW
 142  Brandon Williams          =  +0.10      202  |   +2.86    1 |   -2.76  326 |   -0.51  161 |  GSW
 143  Desmond Bane              =  +0.09      619  |   +0.42  117 |   -0.34  199 |   -0.58  163 |  ORL
 144  Josh Hart                 =  +0.08      498  |   -1.36  296 |   +1.44   30 |   +2.44  124 |  NYK
 145  GG Jackson                =  +0.08      180  |   +2.44    9 |   -2.36  321 |   +6.87   76 |  MEM
 146  Terrence Shannon Jr       =  +0.05      425  |   +0.68   91 |   -0.63  232 |   +5.27   89 |  MIN
 147  Jose Alvarado             =  +0.04      159  |   -0.56  229 |   +0.60   88 |   +1.36  137 |  NYK
 148  Scoot Henderson           =  +0.01      483  |   -1.27  290 |   +1.27   39 |   +3.99  102 |  POR
 149  OG Anunoby                =  +0.00      542  |   -0.12  175 |   +0.12  144 |   +3.38  111 |  NYK
 150  Miles McBride             =  -0.02      293  |   +0.15  151 |   -0.17  181 |   +3.34  112 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Cade Cunningham           =  -0.02      524  |   +0.64   97 |   -0.66  234 |   +2.42  125 |  DET
 152  Evan Mobley               =  -0.03      385  |   -0.26  194 |   +0.23  128 |   -1.60  181 |  CLE
 153  Christian Anderson        =  -0.04      265  |   -0.15  182 |   +0.11  148 |   -4.88  218 |  CHA
 154  Larry Nance Jr.           =  -0.05      234  |   -0.96  270 |   +0.90   67 |   -1.58  180 |  IND
 155  Anfernee Simons           =  -0.07      463  |   -0.08  170 |   +0.01  163 |   +0.91  141 |  PHI
 156  Josh Okogie               =  -0.09      361  |   -1.27  291 |   +1.19   44 |   -6.00  238 |  UTA
 157  Kyle Filipowski           =  -0.09      146  |   -0.23  188 |   +0.15  137 |   -3.83  209 |  UTA
 158  Jalen Brunson             =  -0.10      688  |   +0.24  138 |   -0.34  201 |   +2.60  121 |  NYK
 159  Ryan Kalkbrenner          =  -0.10      307  |   +1.34   55 |   -1.43  296 |   -4.77  217 |  CHA
 160  Keyonte George            =  -0.11      672  |   -0.49  219 |   +0.37  110 |   -6.53  243 |  UTA


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Caleb Martin              =  -0.12      330  |   +0.80   82 |   -0.92  251 |   +2.17  127 |  DAL
 162  Tre Jones                 =  -0.12      385  |   -1.26  289 |   +1.15   49 |   -3.01  198 |  CHI
 163  Anthony Black             =  -0.12      479  |   +0.23  140 |   -0.35  202 |   -1.03  170 |  ORL
 164  Baylor Scheierman         =  -0.14      372  |   -1.41  299 |   +1.27   40 |   +3.93  103 |  BOS
 165  AJ Dybantsa               =  -0.15      551  |   +0.04  159 |   -0.19  184 |   -5.61  228 |  WAS
 166  Obi Toppin                =  -0.16      347  |   +0.35  123 |   -0.51  216 |   -2.39  193 |  IND
 167  Kentavious Caldwell-Pope  =  -0.16      496  |   +1.32   56 |   -1.49  300 |   +0.72  147 |  PHI
 168  Scottie Barnes            =  -0.18      486  |   -0.24  190 |   +0.07  157 |   -0.40  159 |  TOR
 169  Kel'el Ware               =  -0.19      416  |   +0.31  129 |   -0.50  215 |   -7.13  253 |  MIL
 170  Meleek Thomas             =  -0.20      391  |   +1.61   37 |   -1.81  310 |   -0.81  167 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Ace Bailey                =  -0.22      635  |   -0.39  204 |   +0.17  134 |   -6.99  251 |  UTA
 172  Jake LaRavia              =  -0.22      500  |   -1.13  283 |   +0.91   66 |   +4.93   94 |  LAL
 173  Hugo González             =  -0.22      274  |   -1.36  297 |   +1.14   52 |   +4.12  101 |  BOS
 174  Pascal Siakam             =  -0.25      606  |   -0.64  239 |   +0.39  108 |   -3.18  199 |  IND
 175  Isaiah Collier            =  -0.25      249  |   -1.25  287 |   +1.00   58 |   -5.62  229 |  UTA
 176  Ousmane Dieng             =  -0.28      151  |   +0.02  160 |   -0.30  193 |   -7.08  252 |  MIL
 177  Jamison Battle            =  -0.29      357  |   +0.11  154 |   -0.40  209 |   -0.06  155 |  TOR
 178  Jarred Vanderbilt         =  -0.30      170  |   -0.83  252 |   +0.53   95 |   +1.03  139 |  LAL
 179  Day'Ron Sharpe            =  -0.31      463  |   +1.09   67 |   -1.40  295 |   -5.77  232 |  BKN
 180  Andre Drummond            =  -0.33      246  |   -0.48  218 |   +0.15  135 |   +0.99  140 |  NYK


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Micah Peavy               =  -0.34      260  |   -0.43  211 |   +0.09  152 |   -0.89  168 |  OKC
 182  Wendell Carter Jr.        =  -0.35      616  |   -0.76  247 |   +0.41  107 |   -2.09  189 |  ORL
 183  Jevon Carter              =  -0.36      223  |   -0.82  250 |   +0.45  102 |   -1.24  177 |  ORL
 184  Svi Mykhailiuk            =  -0.37      400  |   -0.50  222 |   +0.13  142 |   -5.15  221 |  UTA
 185  Peyton Watson             =  -0.37      442  |   -1.14  284 |   +0.77   79 |   -1.90  186 |  CLE
 186  Norman Powell             =  -0.38      384  |   -0.42  208 |   +0.04  160 |   -7.34  254 |  CHI
 187  Will Richard              =  -0.39      362  |   +0.07  157 |   -0.47  213 |   -3.55  204 |  GSW
 188  Yves Missi                =  -0.41      224  |   -0.83  254 |   +0.43  105 |   -6.19  239 |  NOP
 189  Jalen Smith               =  -0.41      409  |   +0.83   77 |   -1.24  284 |   -7.64  258 |  CHI
 190  James Harden              =  -0.42      643  |   -0.05  169 |   -0.37  205 |   -2.02  187 |  CLE


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Keon Ellis                =  -0.44      349  |   -0.52  224 |   +0.09  155 |   -5.52  225 |  BKN
 192  Buddy Hield               =  -0.44      336  |   +0.18  147 |   -0.62  230 |   -4.61  215 |  CHI
 193  Max Strus                 =  -0.45      312  |   -0.12  176 |   -0.33  198 |   -6.83  248 |  LAC
 194  Tidjane Salaün            =  -0.45      216  |   -0.10  172 |   -0.36  203 |   -7.54  257 |  CHA
 195  Dillon Brooks             =  -0.46      554  |   +0.29  131 |   -0.75  238 |   -5.92  237 |  PHX
 196  Kyle Kuzma                =  -0.46      533  |   -0.60  234 |   +0.14  138 |   -8.38  268 |  MIL
 197  Jabari Walker             =  -0.46      264  |   -0.45  214 |   -0.01  165 |   -1.24  176 |  PHI
 198  Ja'Kobe Walter            =  -0.47      599  |   +0.99   71 |   -1.47  299 |   -1.50  179 |  TOR
 199  Draymond Green            =  -0.48      439  |   -2.29  325 |   +1.80   21 |   -3.80  208 |  GSW
 200  Marcus Sasser             =  -0.48      179  |   -0.01  166 |   -0.48  214 |   -4.95  219 |  DAL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Karlo Matković            =  -0.49      310  |   -0.60  235 |   +0.11  146 |   -5.67  230 |  NOP
 202  Jay Huff                  =  -0.50      241  |   -0.83  253 |   +0.32  120 |   -3.73  207 |  IND
 203  Zach Collins              =  -0.52      145  |   -0.58  232 |   +0.06  158 |   -8.94  277 |  CHI
 204  Trevon Brazile            =  -0.53      296  |   -0.86  258 |   +0.33  119 |   -3.31  202 |  DEN
 205  Derrick Jones Jr.         =  -0.55      500  |   -1.26  288 |   +0.71   82 |   -8.22  265 |  LAC
 206  Alex Sarr                 =  -0.55      507  |   -0.50  220 |   -0.05  169 |   -5.31  224 |  WAS
 207  Max Christie              =  -0.57      277  |   -0.28  196 |   -0.29  192 |   -2.36  192 |  DAL
 208  Jarace Walker             =  -0.60      335  |   -1.03  279 |   +0.44  103 |   -3.28  200 |  IND
 209  Tyrese Maxey              =  -0.60      705  |   -0.00  165 |   -0.60  228 |   +0.79  145 |  PHI
 210  Dylan Cardwell            =  -0.61      171  |   -0.99  274 |   +0.38  109 |   -9.76  283 |  SAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Cameron Boozer            =  -0.61      492  |   +1.16   64 |   -1.77  309 |   +4.82   96 |  MEM
 212  Jalen Johnson             =  -0.64      543  |   -0.88  264 |   +0.23  127 |   +0.79  146 |  ATL
 213  Kyshawn George            =  -0.65      678  |   +0.46  111 |   -1.11  276 |   -5.17  222 |  WAS
 214  Bogdan Bogdanović         =  -0.65      242  |   +0.97   73 |   -1.62  307 |   +1.84  133 |  HOU
 215  De'Anthony Melton         =  -0.65      463  |   +0.15  152 |   -0.80  242 |   -3.62  206 |  GSW
 216  Amen Thompson             =  -0.67      613  |   +0.67   93 |   -1.33  290 |   +5.55   86 |  HOU
 217  Jordan McLaughlin         =  -0.68      147  |   -0.80  248 |   +0.13  143 |   -3.29  201 |  SAS
 218  Brandon Miller            =  -0.69      501  |   -0.08  171 |   -0.62  229 |   -6.87  249 |  CHA
 219  Coby White                =  -0.70      246  |   +0.34  126 |   -1.03  266 |   -8.54  271 |  CHA
 220  Harrison Barnes           =  -0.70      269  |   -1.00  276 |   +0.30  124 |   +3.27  113 |  SAS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Khaman Maluach            =  -0.72      355  |   +0.46  114 |   -1.17  279 |   -4.06  211 |  PHX
 222  CJ McCollum               =  -0.72      369  |   -0.40  207 |   -0.32  195 |   +1.39  136 |  ATL
 223  Bub Carrington            =  -0.74      293  |   +0.26  136 |   -1.00  261 |   -6.50  242 |  WAS
 224  Jarrett Allen             =  -0.76      469  |   +0.32  127 |   -1.08  271 |   -2.61  194 |  CLE
 225  Ziaire Williams           =  -0.76      385  |   +1.41   46 |   -2.17  317 |   +3.74  108 |  LAL
 226  Trey Murphy III           =  -0.76      428  |   +0.60  100 |   -1.36  291 |   -6.70  247 |  NOP
 227  Danny Wolf                =  -0.76      320  |   +0.36  121 |   -1.12  277 |   -7.98  261 |  BKN
 228  RJ Barrett                =  -0.77      477  |   -0.45  213 |   -0.32  197 |   -3.43  203 |  TOR
 229  Adem Bona                 =  -0.77      187  |   -0.91  267 |   +0.14  140 |   -6.35  240 |  PHI
 230  Miles Bridges             =  -0.78      556  |   -0.52  223 |   -0.26  190 |   -5.81  234 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Rui Hachimura             =  -0.78      515  |   +0.16  149 |   -0.95  254 |   -8.79  275 |  LAC
 232  Keaton Wagler             =  -0.79      403  |   -0.73  245 |   -0.06  171 |   -5.10  220 |  LAC
 233  Jalen Suggs               =  -0.81      323  |   -1.01  277 |   +0.20  130 |   -3.89  210 |  ORL
 234  Michael Porter Jr.        =  -0.82      592  |   +0.35  122 |   -1.18  280 |   -6.61  245 |  BKN
 235  P.J. Washington           =  -0.83      513  |   -0.24  193 |   -0.58  226 |   -1.66  182 |  DAL
 236  Quenton Jackson           =  -0.86      410  |   -1.24  285 |   +0.37  111 |   -4.29  213 |  IND
 237  Payton Pritchard          =  -0.87      560  |   -0.92  268 |   +0.05  159 |   +3.13  114 |  BOS
 238  Jamal Shead               =  -0.88      435  |   -0.42  210 |   -0.45  211 |   -2.19  190 |  TOR
 239  Oso Ighodaro              =  -0.89      408  |   -0.68  241 |   -0.20  185 |   -5.86  235 |  PHX
 240  Kingston Flemings         =  -0.89      340  |   -0.38  203 |   -0.51  217 |   -1.48  178 |  ATL


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Dean Wade                 =  -0.89      401  |   +0.69   88 |   -1.58  306 |   -1.17  174 |  PHI
 242  Noah Clowney              =  -0.95      415  |   +0.35  125 |   -1.29  288 |   -8.19  264 |  BKN
 243  Kevin Huerter             =  -1.00      514  |   -1.96  321 |   +0.96   63 |   +0.86  143 |  DET
 244  Sion James                =  -1.00      488  |   -1.61  309 |   +0.61   87 |   -7.41  256 |  CHA
 245  Luguentz Dort             =  -1.00      478  |   -0.12  178 |   -0.88  249 |   -0.76  166 |  ATL
 246  Bones Hyland              =  -1.04      325  |   +0.48  108 |   -1.51  301 |   +0.81  144 |  MIN
 247  Jaylin Williams           =  -1.05      154  |   -0.24  192 |   -0.81  244 |   -8.10  263 |  OKC
 248  Dennis Schröder           =  -1.09      270  |   -1.03  278 |   -0.06  170 |   -9.48  280 |  CHA
 249  Jordan Poole              =  -1.12      343  |   -0.11  174 |   -1.00  262 |   -8.42  270 |  NOP
 250  Isaiah Jackson            =  -1.16      301  |   +0.66   94 |   -1.82  311 |  -11.72  298 |  LAC


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jaime Jaquez Jr.          =  -1.21      555  |   -0.55  228 |   -0.66  235 |   -9.67  282 |  MIL
 252  Kris Dunn                 =  -1.23      477  |   -1.12  282 |   -0.11  174 |   -8.41  269 |  LAC
 253  Will Riley                =  -1.23      129  |   -0.39  205 |   -0.84  247 |  -16.36  325 |  WAS
 254  De'Andre Hunter           =  -1.24      577  |   -0.14  179 |   -1.09  273 |  -11.44  295 |  SAC
 255  Jordan Walsh              =  -1.25      257  |   -1.60  308 |   +0.35  116 |   +0.63  149 |  BOS
 256  Trae Young                =  -1.27      688  |   -0.89  266 |   -0.38  206 |   -6.63  246 |  WAS
 257  Kelly Oubre Jr.           =  -1.27      450  |   -0.12  177 |   -1.16  278 |   -5.56  227 |  IND
 258  Leaky Black               =  -1.29      266  |   -0.98  272 |   -0.31  194 |  -12.97  310 |  SAC
 259  LJ Cryer                  =  -1.29      160  |   +0.09  156 |   -1.38  293 |  -11.53  296 |  GSW
 260  Javon Small               =  -1.31      268  |   +1.35   53 |   -2.66  324 |   -0.75  165 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Tyler Herro               =  -1.33      600  |   +0.55  105 |   -1.88  313 |   -9.91  285 |  MIL
 262  Mikal Bridges             =  -1.34      549  |   -1.61  310 |   +0.27  125 |   -0.08  156 |  NYK
 263  Morez Johnson Jr.         =  -1.34      322  |   -1.84  318 |   +0.50   98 |   -5.79  233 |  DAL
 264  Deandre Ayton             =  -1.35      251  |   -0.50  221 |   -0.85  248 |  -11.08  292 |  WAS
 265  Marvin Bagley III         =  -1.36      209  |   -0.33  198 |   -1.04  268 |  -11.75  299 |  DEN
 266  Tim Hardaway Jr.          =  -1.37      180  |   -0.28  195 |   -1.09  272 |   -7.35  255 |  MIA
 267  Zach LaVine               =  -1.37      527  |   -0.69  242 |   -0.68  236 |  -12.81  309 |  SAC
 268  Ivica Zubac               =  -1.37      376  |   -0.55  227 |   -0.82  245 |   -7.84  259 |  IND
 269  AJ Green                  =  -1.38      291  |   -0.85  257 |   -0.53  219 |  -11.94  302 |  MIL
 270  Isaiah Stewart            =  -1.39      274  |   -0.84  256 |   -0.54  220 |   -0.28  158 |  MEM


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  John Collins              =  -1.43      485  |   -1.30  294 |   -0.13  176 |   -0.66  164 |  DET
 272  Devin Booker              =  -1.44      660  |   -0.15  180 |   -1.29  289 |   -6.57  244 |  PHX
 273  Chaney Johnson            =  -1.46      238  |   -2.35  327 |   +0.89   68 |  -13.32  313 |  BKN
 274  Malik Monk                =  -1.47      300  |   -0.94  269 |   -0.53  218 |  -13.80  315 |  SAC
 275  Jock Landale              =  -1.48      139  |   -0.86  261 |   -0.62  231 |  -12.03  303 |  ATL
 276  Naji Marshall             =  -1.51      393  |   -1.62  311 |   +0.11  145 |   -5.28  223 |  DAL
 277  Naz Reid                  =  -1.57      578  |   -1.56  305 |   -0.01  164 |   -8.64  274 |  CHA
 278  Julius Randle             =  -1.58      634  |   +0.45  115 |   -2.02  315 |   -8.26  266 |  BKN
 279  Bilal Coulibaly           =  -1.59      473  |   -1.68  314 |   +0.09  154 |   -7.99  262 |  WAS
 280  Derik Queen               =  -1.60      468  |   -0.82  251 |   -0.77  241 |   -8.62  273 |  NOP


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Domantas Sabonis          =  -1.62      600  |   -0.23  187 |   -1.40  294 |  -12.78  308 |  SAC
 282  Walter Clayton Jr.        =  -1.63      329  |   -0.56  230 |   -1.07  270 |   -4.56  214 |  DAL
 283  Isaac Okoro               =  -1.63      473  |   -0.98  271 |   -0.65  233 |   -9.61  281 |  CHI
 284  Brice Sensabaugh          =  -1.64      391  |   -0.67  240 |   -0.97  257 |   -9.95  286 |  UTA
 285  Jase Richardson           =  -1.66      249  |   -1.49  301 |   -0.16  180 |   -8.93  276 |  ORL
 286  Brayden Burries           =  -1.67      502  |   -0.86  260 |   -0.81  243 |  -11.65  297 |  MIL
 287  Nolan Traore              =  -1.67      312  |   +0.18  146 |   -1.85  312 |  -11.24  293 |  BKN
 288  Precious Achiuwa          =  -1.72      367  |   -1.40  298 |   -0.32  196 |  -14.65  318 |  SAC
 289  Moussa Diabaté            =  -1.73      458  |   -2.72  329 |   +0.99   60 |  -10.14  287 |  CHA
 290  Matas Buzelis             =  -1.74      542  |   +1.09   68 |   -2.83  327 |   -9.27  279 |  CHI


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Saddiq Bey                =  -1.76      638  |   +0.46  110 |   -2.22  319 |   -7.87  260 |  NOP
 292  Jared McCain              =  -1.81      562  |   -0.98  273 |   -0.83  246 |   -2.93  196 |  OKC
 293  Darius Acuff Jr.          =  -1.82      697  |   -0.38  202 |   -1.44  298 |  -12.17  306 |  SAC
 294  Nikola Vučević            =  -1.83      205  |   -0.86  262 |   -0.96  256 |  -10.43  289 |  ORL
 295  Caleb Wilson              =  -1.86      307  |   -0.42  209 |   -1.44  297 |  -13.45  314 |  CHI
 296  Dejounte Murray           =  -1.86      283  |   -0.15  181 |   -1.71  308 |  -11.02  291 |  NOP
 297  Moritz Wagner             =  -1.87      290  |   -0.89  265 |   -0.98  259 |  -13.06  311 |  BKN
 298  Darryn Peterson           =  -1.88      641  |   -0.86  263 |   -1.01  264 |  -10.28  288 |  UTA
 299  Aaron Nesmith             =  -1.90      469  |   -1.78  315 |   -0.12  175 |   -8.30  267 |  IND
 300  Royce O'Neale             =  -1.90      350  |   -1.56  304 |   -0.34  200 |  -11.85  301 |  CHA


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Carter Bryant             =  -1.94      242  |   -0.56  231 |   -1.38  292 |   -4.75  216 |  SAS
 302  Quinten Post              =  -1.95      159  |   +0.15  150 |   -2.11  316 |   -8.96  278 |  MEM
 303  Josh Giddey               =  -1.96      514  |   +0.76   83 |   -2.71  325 |  -10.50  290 |  CHI
 304  Nate Ament                =  -1.97      356  |   +0.46  113 |   -2.43  323 |  -13.81  316 |  MIL
 305  Khris Middleton           =  -2.04      191  |   -0.47  217 |   -1.57  304 |  -16.30  324 |  WAS
 306  Mario Hezonja             =  -2.04      367  |   -0.46  215 |   -1.58  305 |   -6.45  241 |  CLE
 307  Keegan Murray             =  -2.07      372  |   -1.04  280 |   -1.03  267 |  -14.25  317 |  SAC
 308  Bennedict Mathurin        =  -2.09      183  |   -1.54  303 |   -0.55  221 |  -15.40  320 |  NOP
 309  Sidy Cissoko              =  -2.19      512  |   -2.40  328 |   +0.21  129 |   -1.12  171 |  POR
 310  Mitchell Robinson         =  -2.26      245  |   -1.49  302 |   -0.77  240 |   -5.55  226 |  BOS


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Spencer Jones             =  -2.35      195  |   -1.09  281 |   -1.26  286 |  -19.23  327 |  DEN
 312  Tre Johnson               =  -2.38      354  |   -1.33  295 |   -1.05  269 |  -12.07  304 |  WAS
 313  Lauri Markkanen           =  -2.39      247  |   -1.29  293 |   -1.09  274 |  -18.19  326 |  UTA
 314  Myles Turner              =  -2.39      497  |   -2.01  322 |   -0.38  207 |  -13.08  312 |  MIL
 315  Collin Sexton             =  -2.42      353  |   -1.24  286 |   -1.18  282 |   -4.22  212 |  LAL
 316  Jaxson Hayes              =  -2.44      395  |   -2.30  326 |   -0.14  177 |  -15.23  319 |  UTA
 317  Grayson Allen             =  -2.56      379  |   -1.84  317 |   -0.73  237 |  -12.15  305 |  CHA
 318  Kasparas Jakučionis       =  -2.63      316  |   -1.65  313 |   -0.98  258 |  -15.53  321 |  MIL
 319  DeMar DeRozan             =  -2.71      375  |   -1.43  300 |   -1.28  287 |  -11.75  300 |  DEN
 320  Jalen Green               =  -2.72      517  |   -0.54  225 |   -2.19  318 |  -11.43  294 |  PHX


2026-27 NBA (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/48  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Andrew Wiggins            =  -2.75      490  |   +0.21  142 |   -2.97  328 |   -5.89  236 |  MIA
 322  Mikel Brown Jr.           =  -2.80      355  |   -1.86  320 |   -0.94  253 |  -15.56  322 |  BKN
 323  Jamal Cain                =  -2.88      234  |   -2.12  324 |   -0.76  239 |  -15.89  323 |  ORL
 324  Leonard Miller            =  -2.89      168  |   -1.64  312 |   -1.25  285 |  -23.57  329 |  CHI
 325  Luke Kornet               =  -2.98      313  |   -0.74  246 |   -2.24  320 |   -6.90  250 |  SAS
 326  Tyus Jones                =  -3.08      169  |   -2.05  323 |   -1.03  265 |  -26.11  330 |  DEN
 327  Jeremiah Fears            =  -3.24      650  |   -0.86  259 |   -2.38  322 |   -9.84  284 |  NOP
 328  Yaxel Lendeborg           =  -3.39      638  |   -0.24  191 |   -3.15  329 |   -8.62  272 |  GSW
 329  Nique Clifford            =  -3.40      210  |   -1.86  319 |   -1.54  303 |  -19.51  328 |  OKC
 330  Darius Garland            =  -3.58      625  |   -0.39  206 |   -3.19  330 |  -12.45  307 |  LAC
```
