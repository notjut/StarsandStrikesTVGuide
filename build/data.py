import json, base64, os
HERE = os.path.dirname(os.path.abspath(__file__))

WEEK = {
    "label": "Week of Nov 30–Dec 7, 2026",
    "sub": "NFL Week 13 · Conference Championship Weekend Dec 4–5 (SEC title game in Atlanta) · NBA Cup quarterfinals · SEC/ACC Challenge hoops · NHL",
    "updated": "Mon Nov 30, 2026",
    "start": "2026-11-30", "end": "2026-12-07",
}

# ---------------- Teams: abbr, primary, secondary (text color auto) ----------------
T = {}
def t(key, name, abbr, c1, c2, league):
    T[key] = {"name": name, "abbr": abbr, "c1": c1, "c2": c2, "lg": league}

# NFL
t("ATL","Atlanta Falcons","ATL","#A71930","#000000","NFL")
t("NO","New Orleans Saints","NO","#D3BC8D","#101820","NFL")
t("TB","Tampa Bay Buccaneers","TB","#D50A0A","#34302B","NFL")
t("DAL","Dallas Cowboys","DAL","#041E42","#869397","NFL")
t("PHI","Philadelphia Eagles","PHI","#004C54","#A5ACAF","NFL")
t("JAX","Jacksonville Jaguars","JAX","#006778","#D7A22A","NFL")
t("CIN","Cincinnati Bengals","CIN","#FB4F14","#000000","NFL")
t("MIA","Miami Dolphins","MIA","#008E97","#FC4C02","NFL")
t("CHI","Chicago Bears","CHI","#0B162A","#C83803","NFL")
t("GB","Green Bay Packers","GB","#203731","#FFB612","NFL")
t("CLE","Cleveland Browns","CLE","#311D00","#FF3C00","NFL")
t("NYJ","New York Jets","NYJ","#125740","#FFFFFF","NFL")
t("HOU","Houston Texans","HOU","#03202F","#A71930","NFL")
t("TEN","Tennessee Titans","TEN","#0C2340","#4B92DB","NFL")
t("IND","Indianapolis Colts","IND","#002C5F","#A2AAAD","NFL")
t("PIT","Pittsburgh Steelers","PIT","#101820","#FFB612","NFL")
t("LV","Las Vegas Raiders","LV","#000000","#A5ACAF","NFL")
t("NE","New England Patriots","NE","#002244","#C60C30","NFL")
t("MIN","Minnesota Vikings","MIN","#4F2683","#FFC62F","NFL")
t("NYG","New York Giants","NYG","#0B2265","#A71930","NFL")
t("WAS","Washington Commanders","WAS","#5A1414","#FFB612","NFL")
t("DEN","Denver Broncos","DEN","#FB4F14","#002244","NFL")
t("LAC","Los Angeles Chargers","LAC","#0080C6","#FFC20E","NFL")
t("DET","Detroit Lions","DET","#0076B6","#B0B7BC","NFL")
t("ARI","Arizona Cardinals","ARI","#97233F","#FFB612","NFL")
t("SF","San Francisco 49ers","SF","#AA0000","#B3995D","NFL")
t("SEA","Seattle Seahawks","SEA","#002244","#69BE28","NFL")
t("BAL","Baltimore Ravens","BAL","#241773","#9E7C0C","NFL")
t("BUF","Buffalo Bills","BUF","#00338D","#C60C30","NFL")
t("LAR","Los Angeles Rams","LAR","#003594","#FFA300","NFL")
t("CAR","Carolina Panthers","CAR","#0085CA","#101820","NFL")
t("KC","Kansas City Chiefs","KC","#E31837","#FFB81C","NFL")
# MLB
t("CWS","Chicago White Sox","CWS","#27251F","#C4CED4","MLB"); T["CWS"]["short"]="White Sox"
t("CLEG","Cleveland Guardians","CLE","#00385D","#E31937","MLB")
t("NYY","New York Yankees","NYY","#0C2340","#C4CED3","MLB")
t("TBR","Tampa Bay Rays","TB","#092C5C","#8FBCE6","MLB"); T["NYJ"]["short"]="Jets"; T["NYG"]["short"]="Giants"
t("LAD","Los Angeles Dodgers","LAD","#005A9C","#EF3E42","MLB")
t("ATLB","Atlanta Braves","ATL","#CE1141","#13274F","MLB")
t("MIL","Milwaukee Brewers","MIL","#12284B","#FFC52F","MLB")
t("SD","San Diego Padres","SD","#2F241D","#FFC425","MLB")
t("TBD","To be determined","TBD","#6B7280","#9CA3AF","MLB")
# NBA
t("ATLH","Atlanta Hawks","ATL","#C8102E","#FDB927","NBA"); T["ATLH"]["short"]="Hawks"
t("CHA","Charlotte Hornets","CHA","#1D1160","#00788C","NBA"); T["CHA"]["short"]="Hornets"
t("MEMG","Memphis Grizzlies","MEM","#5D76A9","#12173F","NBA"); T["MEMG"]["short"]="Grizzlies"
t("BOS","Boston Celtics","BOS","#007A33","#BA9653","NBA")
t("NYK","New York Knicks","NYK","#006BB6","#F58426","NBA"); T["NYK"]["short"]="Knicks"
t("BKN","Brooklyn Nets","BKN","#000000","#FFFFFF","NBA")
t("PHI76","Philadelphia 76ers","PHI","#006BB6","#ED174C","NBA")
t("TOR","Toronto Raptors","TOR","#CE1141","#000000","NBA")
t("MIAH","Miami Heat","MIA","#98002E","#F9A01B","NBA")
t("ORL","Orlando Magic","ORL","#0077C0","#C4CED4","NBA")
t("WASW","Washington Wizards","WAS","#002B5C","#E31837","NBA")
t("CHIB","Chicago Bulls","CHI","#CE1141","#000000","NBA")
t("CLEC","Cleveland Cavaliers","CLE","#860038","#FDBB30","NBA")
t("DETP","Detroit Pistons","DET","#C8102E","#1D42BA","NBA")
t("INDP","Indiana Pacers","IND","#002D62","#FDBB30","NBA")
t("MILB","Milwaukee Bucks","MIL","#00471B","#EEE1C6","NBA")
t("DALM","Dallas Mavericks","DAL","#00538C","#002B5E","NBA")
t("HOUR","Houston Rockets","HOU","#CE1141","#000000","NBA")
t("NOP","New Orleans Pelicans","NOP","#0C2340","#C8102E","NBA")
t("SAS","San Antonio Spurs","SAS","#C4CED4","#000000","NBA")
t("DENN","Denver Nuggets","DEN","#0E2240","#FEC524","NBA")
t("MINT","Minnesota Timberwolves","MIN","#0C2340","#236192","NBA")
t("OKC","Oklahoma City Thunder","OKC","#007AC1","#EF6F1D","NBA")
t("POR","Portland Trail Blazers","POR","#E03A3E","#000000","NBA")
t("UTAJ","Utah Jazz","UTA","#002B5C","#F9A01B","NBA")
t("GSW","Golden State Warriors","GSW","#1D428A","#FFC72C","NBA")
t("LAC2","LA Clippers","LAC","#C8102E","#1D428A","NBA")
t("LAL","Los Angeles Lakers","LAL","#552583","#FDB927","NBA")
t("PHX","Phoenix Suns","PHX","#1D1160","#E56020","NBA")
t("SAC2","Sacramento Kings","SAC","#5A2D81","#63727A","NBA")
# NHL
t("CARH","Carolina Hurricanes","CAR","#CC0000","#000000","NHL"); T["CARH"]["short"]="Hurricanes"
t("NSH","Nashville Predators","NSH","#FFB81C","#041E42","NHL"); T["NSH"]["short"]="Predators"
t("TBL","Tampa Bay Lightning","TBL","#002868","#FFFFFF","NHL"); T["TBL"]["short"]="Lightning"
t("FLAP","Florida Panthers","FLA","#C8102E","#041E42","NHL")
t("BOSB","Boston Bruins","BOS","#FFB81C","#000000","NHL")
t("TORM","Toronto Maple Leafs","TOR","#00205B","#FFFFFF","NHL")
t("MTL","Montreal Canadiens","MTL","#AF1E2D","#192168","NHL")
t("OTT","Ottawa Senators","OTT","#000000","#C8102E","NHL")
t("BUFS","Buffalo Sabres","BUF","#002654","#FCB514","NHL")
t("DETR","Detroit Red Wings","DET","#CE1126","#FFFFFF","NHL")
t("NYR","New York Rangers","NYR","#0038A8","#CE1126","NHL")
t("NYI","New York Islanders","NYI","#00539B","#F47D30","NHL")
t("NJD","New Jersey Devils","NJD","#CE1126","#000000","NHL")
t("PHIF","Philadelphia Flyers","PHI","#F74902","#000000","NHL")
t("PITP","Pittsburgh Penguins","PIT","#000000","#FCB514","NHL")
t("WSH","Washington Capitals","WSH","#041E42","#C8102E","NHL")
t("CBJ","Columbus Blue Jackets","CBJ","#002654","#CE1126","NHL")
t("CHIH","Chicago Blackhawks","CHI","#CF0A2C","#000000","NHL")
t("STL","St. Louis Blues","STL","#002F87","#FCB514","NHL")
t("MINW","Minnesota Wild","MIN","#154734","#A6192E","NHL")
t("WPG","Winnipeg Jets","WPG","#041E42","#004C97","NHL")
t("COL","Colorado Avalanche","COL","#6F263D","#236192","NHL")
t("DALS","Dallas Stars","DAL","#006847","#8F8F8C","NHL")
t("UTAM","Utah Mammoth","UTA","#6CACE4","#010101","NHL")
t("VGK","Vegas Golden Knights","VGK","#B4975A","#333F42","NHL")
t("EDM","Edmonton Oilers","EDM","#041E42","#FF4C00","NHL")
t("CGY","Calgary Flames","CGY","#C8102E","#F1BE48","NHL")
t("VAN2","Vancouver Canucks","VAN","#00205B","#00843D","NHL")
t("SEAK","Seattle Kraken","SEA","#001628","#99D9D9","NHL")
t("SJS","San Jose Sharks","SJS","#006D75","#EA7200","NHL")
t("LAK","Los Angeles Kings","LAK","#111111","#A2AAAD","NHL")
t("ANA","Anaheim Ducks","ANA","#F47A38","#B9975B","NHL")
# College basketball opponents (Nov 2026)
t("PENN","Penn Quakers","PENN","#011F5B","#990000","CFB")
t("PRES","Presbyterian Blue Hose","PRES","#0A2240","#A6192E","CFB")
t("AMER","American Eagles","AU","#C41130","#00447C","CFB")
t("WOF","Wofford Terriers","WOF","#886E4C","#000000","CFB")
t("ETSU","East Tennessee State Buccaneers","ETSU","#041E42","#FFC72C","CFB")
t("APSU","Austin Peay Governors","APSU","#C8102E","#000000","CFB")
t("NICH","Nicholls Colonels","NICH","#C8102E","#8A8D8F","CFB")
t("VCU","VCU Rams","VCU","#000000","#F8B800","CFB")
t("RAD","Radford Highlanders","RAD","#CC0000","#002B5C","CFB")
t("FGCU","Florida Gulf Coast Eagles","FGCU","#00885A","#002D62","CFB")
t("UND","North Dakota Fighting Hawks","UND","#009A44","#000000","CFB")
t("USCU","USC Upstate Spartans","UPST","#006747","#000000","CFB")
t("OAK","Oakland Golden Grizzlies","OAK","#000000","#B59A57","CFB")
t("SHU","Seton Hall Pirates","SHU","#004488","#FFFFFF","CFB")
t("SEMO","Southeast Missouri State Redhawks","SEMO","#C8102E","#000000","CFB")
# CFB
t("UGA","Georgia Bulldogs","UGA","#BA0C2F","#000000","CFB")
t("ALA","Alabama Crimson Tide","ALA","#9E1B32","#FFFFFF","CFB")
t("GT","Georgia Tech Yellow Jackets","GT","#B3A369","#003057","CFB"); T["GT"]["short"]="Georgia Tech"
t("DUKE","Duke Blue Devils","DUKE","#003087","#FFFFFF","CFB")
t("UNC","North Carolina Tar Heels","UNC","#7BAFD4","#13294B","CFB")
t("PITT","Pittsburgh Panthers","PITT","#003594","#FFB81C","CFB")
t("WAKE","Wake Forest Demon Deacons","WF","#9E7E38","#000000","CFB")
t("NCST","NC State Wolfpack","NCSU","#CC0000","#FFFFFF","CFB")
t("SCAR","South Carolina Gamecocks","SC","#73000A","#000000","CFB")
t("FLA","Florida Gators","UF","#0021A5","#FA4616","CFB")
t("TENN","Tennessee Volunteers","TENN","#FF8200","#FFFFFF","CFB")
t("ARK","Arkansas Razorbacks","ARK","#9D2235","#FFFFFF","CFB")
t("LSU","LSU Tigers","LSU","#461D7C","#FDD023","CFB")
t("UK","Kentucky Wildcats","UK","#0033A0","#FFFFFF","CFB")
t("MISS","Ole Miss Rebels","MISS","#CE1126","#14213D","CFB")
t("VAN","Vanderbilt Commodores","VAN","#866D4B","#000000","CFB")
t("TAMU","Texas A&M Aggies","A&M","#500000","#FFFFFF","CFB")
t("MIZ","Missouri Tigers","MIZ","#F1B82D","#000000","CFB")
t("TEX","Texas Longhorns","TEX","#BF5700","#FFFFFF","CFB")
t("OU","Oklahoma Sooners","OU","#841617","#FDF9D8","CFB")
t("OSU","Ohio State Buckeyes","OSU","#BB0000","#666666","CFB")
t("MD","Maryland Terrapins","MD","#E03A3E","#FFD520","CFB")
t("IU","Indiana Hoosiers","IU","#990000","#EEEDEB","CFB")
t("NEB","Nebraska Cornhuskers","NEB","#E41C38","#FDF2D9","CFB")
t("USC","USC Trojans","USC","#990000","#FFC72C","CFB")
t("PSU","Penn State Nittany Lions","PSU","#041E42","#FFFFFF","CFB")
t("UCLA","UCLA Bruins","UCLA","#2D68C4","#F2A900","CFB")
t("ORE","Oregon Ducks","ORE","#154733","#FEE123","CFB")
t("ND","Notre Dame Fighting Irish","ND","#0C2340","#C99700","CFB")
t("STAN","Stanford Cardinal","STAN","#8C1515","#FFFFFF","CFB")
t("VT","Virginia Tech Hokies","VT","#630031","#CF4420","CFB")
t("CAL","California Golden Bears","CAL","#003262","#FDB515","CFB")
t("SYR","Syracuse Orange","SYR","#F76900","#000E54","CFB")
t("UVA","Virginia Cavaliers","UVA","#232D4B","#F84C1E","CFB")
t("FSU","Florida State Seminoles","FSU","#782F40","#CEB888","CFB")
t("LOU","Louisville Cardinals","LOU","#AD0000","#000000","CFB")
t("HOUC","Houston Cougars","HOU","#C8102E","#FFFFFF","CFB")
t("KSU","Kansas State Wildcats","KSU","#512888","#D1D1D1","CFB")
t("UCF","UCF Knights","UCF","#000000","#BA9B37","CFB")
t("OKST","Oklahoma State Cowboys","OKST","#FF7300","#000000","CFB")
t("ARIZ","Arizona Wildcats","ARIZ","#CC0033","#003366","CFB")
t("WVU","West Virginia Mountaineers","WVU","#002855","#EAAA00","CFB")
t("KU","Kansas Jayhawks","KU","#0051BA","#E8000D","CFB")
t("UTAH","Utah Utes","UTAH","#CC0000","#FFFFFF","CFB")
t("ILL","Illinois Fighting Illini","ILL","#13294B","#E84A27","CFB")
t("MSU","Michigan State Spartans","MSU","#18453B","#FFFFFF","CFB")
t("MINN","Minnesota Golden Gophers","MINN","#7A0019","#FFCC33","CFB")
t("PUR","Purdue Boilermakers","PUR","#CEB888","#000000","CFB")
t("IOWA","Iowa Hawkeyes","IOWA","#000000","#FFCD00","CFB")
t("WASH","Washington Huskies","WASH","#4B2E83","#B7A57A","CFB")
t("ISU","Iowa State Cyclones","ISU","#C8102E","#F1BE48","CFB")
t("BYU","BYU Cougars","BYU","#002E5D","#FFFFFF","CFB")
t("BSU","Boise State Broncos","BSU","#0033A0","#D64309","CFB")
t("FRES","Fresno State Bulldogs","FRES","#DB0032","#002E6D","CFB")
t("CCU","Coastal Carolina Chanticleers","CCU","#006F71","#A27752","CFB")
t("MRSH","Marshall Thundering Herd","MRSH","#00B140","#000000","CFB")
t("CLT","Charlotte 49ers","CLT","#046A38","#B9975B","CFB")
t("UNT","North Texas Mean Green","UNT","#00853E","#000000","CFB")
t("UAB","UAB Blazers","UAB","#1E6B52","#F4C300","CFB")
t("MEM","Memphis Tigers","MEM","#003087","#898D8D","CFB")
t("GASO","Georgia Southern Eagles","GASO","#041E42","#A28D5B","CFB")
t("JMU","James Madison Dukes","JMU","#450084","#CBB677","CFB")
t("ODU","Old Dominion Monarchs","ODU","#003057","#7C878E","CFB")
t("APP","Appalachian State Mountaineers","APP","#222222","#FFCC00","CFB")
t("RICE","Rice Owls","RICE","#00205B","#C1C6C8","CFB")
t("ECU","East Carolina Pirates","ECU","#592A8A","#FDC82F","CFB")
t("KENN","Kennesaw State Owls","KSU","#231F20","#FDBB30","CFB")
t("JVST","Jacksonville State Gamecocks","JSU","#CC0000","#000000","CFB")
t("USM","Southern Miss Golden Eagles","USM","#FFAB00","#000000","CFB")
t("TROY","Troy Trojans","TROY","#8A2432","#B4B5B7","CFB")
t("USF","South Florida Bulls","USF","#006747","#CFC493","CFB")
t("UTSA","UTSA Roadrunners","UTSA","#0C2340","#F15A22","CFB")
t("USA","South Alabama Jaguars","USA","#00205B","#BF0D3E","CFB")
t("ARST","Arkansas State Red Wolves","ARST","#CC092F","#000000","CFB")
t("TUL","Tulane Green Wave","TUL","#006747","#418FDE","CFB")
t("ARMY","Army Black Knights","ARMY","#000000","#D4BF91","CFB")
t("TLSA","Tulsa Golden Hurricane","TLSA","#002D72","#C5B358","CFB")
t("NAVY","Navy Midshipmen","NAVY","#00205B","#C5B783","CFB")
t("WKU","Western Kentucky Hilltoppers","WKU","#C8102E","#000000","CFB")
t("MOST","Missouri State Bears","MOST","#5E0009","#000000","CFB")
t("SHSU","Sam Houston Bearkats","SHSU","#F56423","#002E5D","CFB")
t("LIB","Liberty Flames","LIB","#0A254E","#A61C2B","CFB")
t("NMSU","New Mexico State Aggies","NMSU","#8C0B42","#000000","CFB")
t("FIU","FIU Panthers","FIU","#081E3F","#B6862C","CFB")
t("SDSU","San Diego State Aztecs","SDSU","#A6192E","#000000","CFB")
t("ORST","Oregon State Beavers","ORST","#DC4405","#000000","CFB")
t("UNLV","UNLV Rebels","UNLV","#CF0A2C","#000000","CFB")
t("NDSU","North Dakota State Bison","NDSU","#0A5640","#FFC82E","CFB")
t("NEV","Nevada Wolf Pack","NEV","#003366","#807F84","CFB")
t("UTEP","UTEP Miners","UTEP","#FF8200","#041E42","CFB")
t("AF","Air Force Falcons","AF","#0033A0","#A7A8AA","CFB")
t("NIU","Northern Illinois Huskies","NIU","#C8102E","#000000","CFB")
t("HAW","Hawaii Rainbow Warriors","HAW","#024731","#C8C8C8","CFB")
t("ASU","Arizona State Sun Devils","ASU","#8C1D40","#FFC627","CFB")
t("ULL","Louisiana Ragin' Cajuns","ULL","#CE181E","#0A0203","CFB")
t("LT","Louisiana Tech Bulldogs","LT","#002F8B","#E31B23","CFB")
t("WYO","Wyoming Cowboys","WYO","#492F24","#FFC425","CFB")
t("SJSU","San Jose State Spartans","SJSU","#0055A2","#E5A823","CFB")
t("WSU","Washington State Cougars","WSU","#981E32","#5E6A71","CFB")
t("USU","Utah State Aggies","USU","#0F2439","#8A8D8F","CFB")
t("BALL","Ball State Cardinals","BALL","#BA0C2F","#000000","CFB")
t("NW","Northwestern Wildcats","NW","#4E2A84","#FFFFFF","CFB")
t("SAC","Sacramento State Hornets","SAC","#043927","#C4B581","CFB")
t("BGSU","Bowling Green Falcons","BGSU","#4F2C1D","#FF7300","CFB")
t("M-OH","Miami (OH) RedHawks","M-OH","#B61E2E","#000000","CFB")
t("UMASS","UMass Minutemen","UMASS","#881C1C","#000000","CFB")
t("EMU","Eastern Michigan Eagles","EMU","#006633","#FFFFFF","CFB")
t("AKR","Akron Zips","AKR","#041E42","#A89968","CFB")
t("CMU","Central Michigan Chippewas","CMU","#6A0032","#FFC82E","CFB")
t("OHIO","Ohio Bobcats","OHIO","#00694E","#CDA077","CFB")
t("BUFF","Buffalo Bulls","BUFF","#005BBB","#FFFFFF","CFB")
t("TOL","Toledo Rockets","TOL","#15397F","#FFD200","CFB")
t("KENT","Kent State Golden Flashes","KENT","#002664","#EAAB00","CFB")
t("WMU","Western Michigan Broncos","WMU","#6C4023","#B5A167","CFB")
t("CONN","UConn Huskies","CONN","#000E2F","#FFFFFF","CFB")
t("TEM","Temple Owls","TEM","#9D2235","#FFFFFF","CFB")

# added Nov 2026
t("SMU","SMU Mustangs","SMU","#0033A0","#C8102E","CFB")
t("BC","Boston College Eagles","BC","#98002E","#BC9B6A","CFB")
t("RUT","Rutgers Scarlet Knights","RUT","#CC0033","#5F6A72","CFB")
t("CINC","Cincinnati Bearcats","CIN","#E00122","#000000","CFB")
t("BAY","Baylor Bears","BAY","#154734","#FFB81C","CFB")
t("TXST","Texas State Bobcats","TXST","#501214","#8F8A81","CFB")
t("ULM","UL Monroe Warhawks","ULM","#800029","#CFB53B","CFB")
t("MERR","Merrimack Warriors","MERR","#002F6C","#F9A01B","CFB")
t("UNM","New Mexico Lobos","UNM","#BA0C2F","#A7A8AA","CFB")
t("FAU","Florida Atlantic Owls","FAU","#003366","#CC0000","CFB")
t("COLO","Colorado Buffaloes","COLO","#CFB87C","#000000","CFB")
t("TCU","TCU Horned Frogs","TCU","#4D1979","#A3A9AC","CFB")
t("DEL","Delaware Blue Hens","DEL","#00539F","#FFD200","CFB")
t("GAST","Georgia State Panthers","GSU","#0039A6","#C60C30","CFB")
t("TTU","Texas Tech Red Raiders","TTU","#CC0000","#000000","CFB")
t("MSST","Mississippi State Bulldogs","MSST","#660000","#FFFFFF","CFB")
t("MIAMI","Miami Hurricanes","MIA","#F47321","#005030","CFB")

t("CLEM","Clemson Tigers","CLEM","#F56600","#522D80","CFB")
t("AUB","Auburn Tigers","AUB","#0C2340","#E87722","CFB")
t("WIS","Wisconsin Badgers","WIS","#C5050C","#FFFFFF","CFB")
t("CSU","Colorado State Rams","CSU","#1E4D2B","#C8C372","CFB")
t("MICH","Michigan Wolverines","MICH","#00274C","#FFCB05","CFB")
t("MTSU","Middle Tennessee Blue Raiders","MTSU","#0066CC","#000000","CFB")
# College basketball opponents (added Nov 9, 2026)
t("FAMU","Florida A&M Rattlers","FAMU","#F47937","#00843D","CFB")
t("EKU","Eastern Kentucky Colonels","EKU","#861F41","#FFFFFF","CFB")
t("CHSO","Charleston Southern Buccaneers","CSU","#002855","#B9975B","CFB")
t("WIN","Winthrop Eagles","WIN","#872434","#D5A021","CFB")
t("MER","Mercer Bears","MER","#F76800","#000000","CFB")
t("EVAN","Evansville Purple Aces","EVAN","#4B2E83","#F58025","CFB")
t("SPU","Saint Peter's Peacocks","SPU","#003DA5","#FFFFFF","CFB")
t("VUL","Virginia-Lynchburg Dragons","VUL","#8B1A1A","#FFC72C","CFB")
t("LAGR","LaGrange Panthers","LAGR","#E51937","#000000","CFB")
t("GTWN","Georgetown Hoyas","GTWN","#041E42","#8D817B","CFB")
t("TNST","Tennessee State Tigers","TNST","#00539F","#FFFFFF","CFB")
t("NAU","Northern Arizona Lumberjacks","NAU","#003466","#FFC72C","CFB")
t("PVAM","Prairie View A&M Panthers","PVAM","#4F2D7F","#FFB81C","CFB")
t("SIUE","SIU Edwardsville Cougars","SIUE","#CC0000","#000000","CFB")
t("GWEB","Gardner-Webb Runnin' Bulldogs","GWU","#BB0000","#000000","CFB")
t("UNCA","UNC Asheville Bulldogs","UNCA","#003DA5","#FFFFFF","CFB")
t("SUU","Southern Utah Thunderbirds","SUU","#CC0000","#FFFFFF","CFB")
t("NORF","Norfolk State Spartans","NSU","#007A33","#F3D03E","CFB")
t("CIT","The Citadel Bulldogs","CIT","#3975B7","#FFFFFF","CFB")
t("JVU","Jacksonville Dolphins","JU","#00674A","#FFFFFF","CFB")
t("GRAM","Grambling State Tigers","GRAM","#000000","#ECAA00","CFB")
t("MARQ","Marquette Golden Eagles","MARQ","#003366","#FFCC00","CFB")
t("GONZ","Gonzaga Bulldogs","GONZ","#041E42","#C8102E","CFB")
t("SJU","St. John's Red Storm","SJU","#BA0C2F","#FFFFFF","CFB")
# added Nov 16, 2026
t("CHAT","Chattanooga Mocs","UTC","#00386B","#E0AA0F","CFB")
t("SAM","Samford Bulldogs","SAM","#002649","#CC0000","CFB")
t("TNTC","Tennessee Tech Golden Eagles","TNTC","#4F2984","#FFD100","CFB")
t("MONM","Monmouth Hawks","MONM","#041E42","#FFFFFF","CFB")
t("DAV","Davidson Wildcats","DAV","#000000","#AC1A2F","CFB")
t("EIU","Eastern Illinois Panthers","EIU","#004B83","#9C9A9A","CFB")
t("ELON","Elon Phoenix","ELON","#73000A","#B59A57","CFB")
t("MURR","Murray State Racers","MURR","#002144","#FFCB05","CFB")
t("HCU","Houston Christian Huskies","HCU","#00287A","#F58025","CFB")
t("GWASH","George Washington Revolutionaries","GW","#033C5A","#AA9868","CFB")
t("SELA","Southeastern Louisiana Lions","SELA","#006341","#FFC72C","CFB")
t("WCU","Western Carolina Catamounts","WCU","#592C88","#C5A900","CFB")
t("URI","Rhode Island Rams","URI","#75B2DD","#002147","CFB")
t("NKU","Northern Kentucky Norse","NKU","#000000","#FFC72C","CFB")
t("VILL","Villanova Wildcats","VILL","#003366","#FFFFFF","CFB")
# College basketball opponents (added Nov 23, 2026 — Feast Week)
t("UNI","Northern Iowa Panthers","UNI","#4B116F","#FFCC00","CFB")
t("SBU","St. Bonaventure Bonnies","SBU","#70261D","#FFFFFF","CFB")
t("PROV","Providence Friars","PROV","#000000","#C0C0C0","CFB")
t("CREI","Creighton Bluejays","CREI","#005CA9","#FFFFFF","CFB")
t("CAMP","Campbell Fighting Camels","CAMP","#F58025","#000000","CFB")
t("BELL","Bellarmine Knights","BELL","#8A1538","#A2AAAD","CFB")
t("LIP","Lipscomb Bisons","LIP","#331E54","#F5B820","CFB")
t("XAV","Xavier Musketeers","XAV","#0C2340","#9EA2A2","CFB")
t("SMC","Saint Mary's Gaels","SMC","#06315B","#D80024","CFB")
t("SOU","Southern Jaguars","SOU","#4A90C9","#FDB927","CFB")
t("AUM","Auburn Montgomery Warhawks","AUM","#F26522","#0A2240","CFB")
t("WICH","Wichita State Shockers","WSU","#FFC217","#000000","CFB")
t("ALCN","Alcorn State Braves","ALCN","#46166B","#FFB81C","CFB")
t("WIU","Western Illinois Leathernecks","WIU","#663399","#FFD200","CFB")
t("TFC","Toccoa Falls Screaming Eagles","TFC","#0A2240","#F2A900","CFB")
t("DAY","Dayton Flyers","DAY","#CE1141","#004B8D","CFB")
t("SLU","Saint Louis Billikens","SLU","#003DA5","#FFFFFF","CFB")
# College basketball / FCS opponents (added Nov 30, 2026 — Championship Week)
t("AAMU","Alabama A&M Bulldogs","AAMU","#660000","#FFFFFF","CFB")
t("SDAK","South Dakota Coyotes","SDAK","#CD1241","#FFFFFF","CFB")
t("QUNC","Queens Royals","QUNC","#002F6C","#B6985A","CFB")
t("COFC","Charleston Cougars","COFC","#7D2434","#FFFFFF","CFB")
t("JKST","Jackson State Tigers","JKST","#002147","#FFFFFF","CFB")
t("HARV","Harvard Crimson","HARV","#A51C30","#000000","CFB")
t("JCSU","Johnson C. Smith Golden Bulls","JCSU","#FFB81C","#002D62","CFB")
t("BELM","Belmont Bruins","BELM","#0D2240","#CE1126","CFB")
t("UTM","UT Martin Skyhawks","UTM","#0A2240","#FF8200","CFB")
t("LEM","Le Moyne Dolphins","LEM","#00563F","#FFC72C","CFB")
t("UNA","North Alabama Lions","UNA","#46166B","#FFC72C","CFB")
t("BUT","Butler Bulldogs","BUT","#13294B","#FFFFFF","CFB")
# AP Top 25 football — poll released Sun Nov 29, 2026 (final regular-season poll; Georgia 58 first-place votes)
AP = {"UGA":1,"UTAH":2,"ND":3,"MIAMI":4,"TEX":5,"TENN":6,"WAKE":7,"TTU":8,"BYU":9,"IU":10,"IOWA":11,"USC":12,"ALA":13,"ARIZ":14,"UCLA":15,"HOUC":16,"OU":17,"FLA":18,"WASH":19,"OSU":20,"ORE":21,"LIB":22,"BSU":23,"MISS":24,"AUB":25}

# ---- short display names (team name without the mascot) for "Local:" chips and off-week notes
_MULTI = ["Crimson Tide","Blue Devils","Yellow Jackets","Fighting Irish","Demon Deacons","Wolf Pack","Red Raiders","Fighting Illini",
 "Golden Eagles","Golden Grizzlies","Golden Flashes","Golden Bears","Golden Gophers","Golden Hurricane","Golden Knights","Blue Raiders",
 "Red Wolves","Ragin' Cajuns","Sun Devils","Nittany Lions","Rainbow Warriors","Tar Heels","Mean Green","Scarlet Knights","Horned Frogs",
 "Blue Hens","Blue Hose","Fighting Hawks","Thundering Herd","Black Knights","Green Wave","White Sox","Blue Jays","Red Sox","Maple Leafs",
 "Red Wings","Blue Jackets","Trail Blazers","Purple Aces","Red Storm","Runnin' Bulldogs","Fighting Camels","Blue Demons","Screaming Eagles"]
for _k,_t in T.items():
    if _t.get("short"): continue
    n=_t["name"]
    m=next((x for x in _MULTI if n.endswith(" "+x)), None)
    base = n[:-len(m)-1] if m else n.rsplit(" ",1)[0]
    if _t["lg"] in ("NFL","NBA","NHL","MLB"):
        _t["short"] = (m or n.rsplit(" ",1)[1])          # pro: mascot ("Falcons", "White Sox")
    else:
        _t["short"] = base                                # college: school ("Alabama", "Georgia Tech")

# AP men's basketball poll — released Mon Nov 23, 2026 (Nov 30 poll posts ~noon ET, after this build; Memphis and Alabama likely to drop, Duke/Louisville to rise)
APBB = {"HOUC":1,"UVA":2,"FLA":3,"ILL":4,"TTU":5,"UCLA":6,"TEX":7,"ARIZ":8,"TENN":9,"CONN":10,"MSU":11,"KU":12,"SJU":13,"VAN":14,"ALA":15,"DUKE":16,"MIAMI":17,"USC":18,"BYU":19,"LSU":20,"NEB":21,"GONZ":22,"IU":23,"MEM":24,"LOU":25}

# ---------------- Games ----------------
# fields: date, time (ET, "H:MM AM/PM"), sport, away, home, net, tier ('champ'|'marquee'|''), note, label
G = []
def g(date, time, sport, away, home, net, tier="", note="", label="", neutral=False):
    G.append({"date": date, "time": time, "sport": sport, "away": away, "home": home, "net": net,
              "tier": tier, "note": note, "label": label, "neutral": neutral})

# ======== Monday Nov 30 ========
g("2026-11-30","8:15 PM","NFL","CAR","TB","ESPN","marquee","Monday Night Football · Panthers at Buccaneers · NFC South · Raymond James Stadium · NFL Week 12 · ESPN2 Field Pass alt-cast · ABC only in Charlotte (WSOC 9) and Tampa","MNF")
g("2026-11-30","7:00 PM","NBA","WASW","CHA","HORNETS","","Spectrum Center · WAXN 64 / DAZN")
g("2026-11-30","7:30 PM","NBA","LAL","HOUR","PEACOCK","marquee","Peacock NBA Monday · Toyota Center")
g("2026-11-30","1:00 PM","NHL","OTT","NSH","SPOT-NSH","","Bridgestone Arena · Monday matinee (noon CT) · NHL Network simulcast")
g("2026-11-30","7:00 PM","NHL","CARH","NYR","HHN","","Madison Square Garden · Hurricanes Hockey Network")
g("2026-11-30","7:00 PM","NCAAB","FAMU","KENN","ESPN+","","VyStar Arena, Kennesaw")

# ======== Tuesday Dec 1 — SEC/ACC Challenge night 1 ========
g("2026-12-01","5:00 PM","NCAAB","BC","UGA","ESPN2","","SEC/ACC Challenge · Stegeman Coliseum, Athens · early tip")
g("2026-12-01","7:00 PM","NCAAB","AUB","CLEM","ESPNU","","SEC/ACC Challenge · Littlejohn Coliseum")
g("2026-12-01","7:00 PM","NCAAB","FSU","TENN","ESPN2","","SEC/ACC Challenge · Food City Center, Knoxville")
g("2026-12-01","7:00 PM","NCAAB","SCAR","NCST","ACCN","","SEC/ACC Challenge · South Carolina at NC State · Lenovo Center, Raleigh")
g("2026-12-01","7:00 PM","NCAAB","PITT","MIZ","SECN","","SEC/ACC Challenge")
g("2026-12-01","7:00 PM","NCAAB","MER","GAST","ESPN+","","GSU Convocation Center, Atlanta · TV per ESPN listing — verify")
g("2026-12-01","7:30 PM","NCAAB","ARK","UNC","ESPN","marquee","SEC/ACC Challenge · Arkansas at North Carolina · Dean Smith Center")
g("2026-12-01","7:30 PM","NCAAB","TNTC","MTSU","ESPN+","","Murphy Center, Murfreesboro (6:30 CT)")
g("2026-12-01","9:00 PM","NCAAB","TEX","LOU","ESPN2","","SEC/ACC Challenge · ranked vs ranked · KFC Yum! Center")
g("2026-12-01","9:00 PM","NCAAB","SYR","OU","ESPNU","","SEC/ACC Challenge")
g("2026-12-01","9:00 PM","NCAAB","MISS","VT","ACCN","","SEC/ACC Challenge")
g("2026-12-01","9:00 PM","NCAAB","WAKE","LSU","SECN","","SEC/ACC Challenge · Wake Forest at LSU · Pete Maravich Assembly Center")
g("2026-12-01","9:30 PM","NCAAB","DUKE","FLA","ESPN","marquee","SEC/ACC Challenge headliner · Duke at Florida · O'Connell Center, Gainesville · ranked vs ranked","DUKE–FLORIDA")
g("2026-12-01","7:00 PM","NBA","MEMG","PHI76","DAZN","","Xfinity Mobile Arena · Grizzlies at 76ers")
g("2026-12-01","7:30 PM","NBA","ATLH","MIAH","HAWKS","","Kaseya Center · Hawks at Heat · WANF 46 / Peachtree Sports Network")
g("2026-12-01","8:00 PM","NBA","NYK","CHIB","NBC","marquee","NBC Coast 2 Coast Tuesday · United Center · Peacock simulcast")
g("2026-12-01","11:00 PM","NBA","MINT","POR","NBC","marquee","NBC Coast 2 Coast Tuesday · Moda Center · Peacock simulcast · replaced Jazz–Warriors in this slot")
g("2026-12-01","7:30 PM","NHL","SJS","NJD","HULU","","ESPN+ / Hulu exclusive (streaming only) · Prudential Center")
g("2026-12-01","8:00 PM","NHL","COL","BOSB","TNT","marquee","NHL on TNT · Avalanche at Bruins · TD Garden · truTV/HBO Max simulcast")

# ======== Wednesday Dec 2 — SEC/ACC Challenge night 2 ========
g("2026-12-02","12:00 PM","NCAAB","JKST","MEM","ESPN+","","FedExForum · weekday matinee (11 AM CT)")
g("2026-12-02","7:00 PM","NCAAB","CCU","QUNC","ESPN+","","Curry Arena, Charlotte")
g("2026-12-02","7:00 PM","NCAAB","GASO","USCU","ESPN+","","Spartanburg SC · TV per ESPN listing — verify")
g("2026-12-02","7:15 PM","NCAAB","UK","UVA","ESPN","marquee","SEC/ACC Challenge · Kentucky at Virginia · John Paul Jones Arena")
g("2026-12-02","7:15 PM","NCAAB","VAN","ND","ACCN","","SEC/ACC Challenge · Vanderbilt at Notre Dame · Purcell Pavilion")
g("2026-12-02","7:30 PM","NCAAB","SAM","UAB","ESPN+","","Bartow Arena, Birmingham (6:30 CT)")
g("2026-12-02","8:00 PM","NCAAB","COFC","CLT","ESPN+","","Halton Arena, Charlotte · time/TV per ESPN — verify")
g("2026-12-02","9:15 PM","NCAAB","ALA","MIAMI","ESPN","marquee","SEC/ACC Challenge · Alabama at Miami · Watsco Center · ranked vs ranked")
g("2026-12-02","9:15 PM","NCAAB","GT","MSST","SECN","","SEC/ACC Challenge · Georgia Tech at Mississippi State · Humphrey Coliseum")
g("2026-12-02","9:15 PM","NCAAB","STAN","TAMU","ESPNU","","SEC/ACC Challenge")
g("2026-12-02","7:00 PM","NBA","MEMG","DETP","DAZN","","Little Caesars Arena · Grizzlies at Pistons")
g("2026-12-02","7:00 PM","NBA","DENN","PHI76","NBATV","","NBA TV")
g("2026-12-02","7:30 PM","NBA","CHA","BOS","HORNETS","","TD Garden · Hornets at Celtics · WAXN 64 / DAZN")
g("2026-12-02","8:00 PM","NBA","INDP","ATLH","HAWKS","","State Farm Arena · Pacers at Hawks · moved up from Dec 3 · WANF 46 / Peachtree Sports Network")
g("2026-12-02","10:30 PM","NBA","MINT","LAC2","NBATV","","NBA TV · Intuit Dome")
g("2026-12-02","7:30 PM","NHL","TBL","MTL","TNT","marquee","NHL on TNT national exclusive · Lightning at Canadiens · Bell Centre · truTV/HBO Max simulcast · not on The Spot")

# ======== Thursday Dec 3 ========
g("2026-12-03","8:15 PM","NFL","KC","LAR","PRIME","marquee","Thursday Night Football · Chiefs at Rams · SoFi Stadium · Prime Video exclusive (streaming only) · NFL Week 13","TNF")
g("2026-12-03","8:00 PM","NBA","CLEC","CHIB","NBATV","","NBA TV · United Center")
g("2026-12-03","7:00 PM","NHL","CBJ","CARH","HHN","","Lenovo Center · Hurricanes Hockey Network")
g("2026-12-03","8:00 PM","NHL","CHIH","NSH","SPOT-NSH","","Bridgestone Arena (7 CT)")
g("2026-12-03","7:30 PM","NHL","NYI","PHIF","HULU","","ESPN+ / Hulu exclusive (streaming only)")
g("2026-12-03","10:00 PM","NHL","DALS","SEAK","HULU","","ESPN+ / Hulu exclusive (streaming only)")

# ======== Friday Dec 4 — Conference Championship Friday + NBA Cup quarterfinals ========
g("2026-12-04","6:00 PM","CFB","JVST","LIB","CBSSN","champ","Conference USA Championship · Jacksonville State at #22 Liberty · Williams Stadium, Lynchburg · Liberty site/ESPN say 6:00 PM, fbschedules says 7:00 — verify kickoff","CUSA TITLE")
g("2026-12-04","7:00 PM","CFB","LT","GASO","ESPN","champ","Sun Belt Championship · Louisiana Tech at Georgia Southern · Paulson Stadium, Statesboro · first title game for both · rematch of Nov 28 (GaSo won 41-3)","SUN BELT TITLE")
g("2026-12-04","8:00 PM","CFB","TTU","UTAH","ABC","champ","Big 12 Championship · #8 Texas Tech vs #2 Utah · AT&T Stadium, Arlington · Utah 12-0 · winner takes CFP auto-bid","BIG 12 TITLE", neutral=True)
g("2026-12-04","8:00 PM","CFB","SDSU","BSU","CBS","champ","Pac-12 Championship · San Diego State at #23 Boise State · Albertsons Stadium · Paramount+ simulcast","PAC-12 TITLE")
g("2026-12-04","9:00 PM","CFB","NDSU","UNM","FOX","champ","Mountain West Championship · North Dakota State at New Mexico · University Stadium, Albuquerque (7 MT)","MW TITLE")
g("2026-12-04","7:00 PM","NBA","PHI76","ATLH","PRIME","champ","Emirates NBA Cup quarterfinal · 76ers at Hawks · State Farm Arena · knockout round · Prime Video exclusive (streaming only)","NBA CUP QF")
g("2026-12-04","9:30 PM","NBA","SAS","DALM","PRIME","champ","Emirates NBA Cup quarterfinal · Spurs at Mavericks · American Airlines Center · Prime Video exclusive (streaming only)","NBA CUP QF")
g("2026-12-04","8:00 PM","NHL","CHIH","STL","NHLN","","NHL Network · Enterprise Center")
g("2026-12-04","7:00 PM","NCAAB","HARV","DUKE","ESPN2","","Cameron Indoor Stadium")
g("2026-12-04","7:00 PM","NCAAB","CONN","ILL","FOX","","UConn vs Illinois · United Center, Chicago · ranked vs ranked", neutral=True)
g("2026-12-04","7:00 PM","NCAAB","KSU","SHU","TNT","","Big 12 vs Big East · truTV · Prudential Center")

# ======== Saturday Dec 5 — Championship Saturday ========
g("2026-12-05","12:00 PM","CFB","WAKE","MIAMI","ABC","champ","ACC Championship · #7 Wake Forest vs #4 Miami · Bank of America Stadium, Charlotte · first noon kickoff for the game · Wake Forest's highest-ever ranking · CFP auto-bid","ACC TITLE", neutral=True)
g("2026-12-05","12:00 PM","CFB","TOL","BUFF","ESPN","champ","MAC Championship · Toledo vs Buffalo · Ford Field, Detroit","MAC TITLE", neutral=True)
g("2026-12-05","2:00 PM","CFB","AAMU","PVAM","ESPN2","champ","SWAC Championship (FCS) · Alabama A&M at Prairie View A&M · Panther Stadium","SWAC TITLE")
g("2026-12-05","4:00 PM","CFB","TEX","UGA","ABC","champ","SEC Championship · #5 Texas vs #1 Georgia · Mercedes-Benz Stadium, Atlanta · the final SEC Championship Game · rematch of 2024 (UGA 22-19 OT) · CFP auto-bid","SEC TITLE", neutral=True)
g("2026-12-05","8:00 PM","CFB","UNT","UTSA","ABC","champ","American Conference Championship · North Texas at UTSA · Alamodome, San Antonio (7 CT) · I-35 rivalry","AMERICAN TITLE")
g("2026-12-05","8:00 PM","CFB","UCLA","IU","FOX","champ","Big Ten Championship · #15 UCLA vs #10 Indiana · Lucas Oil Stadium, Indianapolis · Indiana is the reigning national champ · CFP auto-bid","BIG TEN TITLE", neutral=True)
g("2026-12-05","10:00 PM","CFB","NAU","SDAK","ESPN","champ","FCS Playoffs second round · #10 Northern Arizona at #7 South Dakota · DakotaDome","FCS PLAYOFFS")
g("2026-12-05","7:30 PM","NBA","BOS","DETP","PRIME","champ","Emirates NBA Cup quarterfinal · Celtics at Pistons · Little Caesars Arena · Prime Video exclusive (streaming only)","NBA CUP QF")
g("2026-12-05","10:00 PM","NBA","MEMG","POR","PRIME","champ","Emirates NBA Cup quarterfinal · Grizzlies at Trail Blazers · Moda Center · knockout round · Prime Video exclusive (streaming only)","NBA CUP QF")
g("2026-12-05","2:00 PM","NHL","CBJ","NSH","SPOT-NSH","","Bridgestone Arena · Saturday matinee (1 PM CT)")
g("2026-12-05","7:00 PM","NHL","TORM","CARH","HHN","","Lenovo Center · Maple Leafs at Hurricanes · WRAL 5 OTA simulcast in Raleigh · Hurricanes Hockey Network")
g("2026-12-05","7:00 PM","NHL","TBL","OTT","SPOT-TB","","Canadian Tire Centre, Ottawa")
g("2026-12-05","7:00 PM","NHL","WPG","VGK","NHLN","","NHL Network · T-Mobile Arena")
g("2026-12-05","12:00 PM","NCAAB","MEM","BAY","ESPN2","","Foster Pavilion, Waco (11 AM CT)")
g("2026-12-05","12:00 PM","NCAAB","ARIZ","SJU","FOX","","Arizona vs St. John's · Madison Square Garden · ranked vs ranked", neutral=True)
g("2026-12-05","12:00 PM","NCAAB","LOU","MICH","PEACOCK","","Louisville vs Michigan · Little Caesars Arena, Detroit · Peacock", neutral=True)
g("2026-12-05","1:00 PM","NCAAB","APP","UK","SECN+","","Rupp Arena · SEC Network+ stream only")
g("2026-12-05","1:00 PM","NCAAB","JCSU","GASO","ESPN+","","Hill Convocation Center, Statesboro · non-D1 opponent")
g("2026-12-05","2:00 PM","NCAAB","GAST","ULM","ESPN+","","Fant-Ewing Coliseum, Monroe LA (1 PM CT)")
g("2026-12-05","3:00 PM","NCAAB","WIN","CCU","ESPN+","","HTC Center, Conway")
g("2026-12-05","5:15 PM","NCAAB","UAB","TROY","ESPN+","","Trojan Arena, Troy AL (4:15 CT) · TV listed TBD by UAB — likely ESPN+, verify")
g("2026-12-05","5:30 PM","NCAAB","KENN","APSU","ESPN+","","F&M Bank Arena, Clarksville TN")
g("2026-12-05","5:30 PM","NCAAB","TXST","HOUC","ESPN2","","Fertitta Center · Houston ranked #1 (Nov 23 poll)")
g("2026-12-05","8:00 PM","NCAAB","MTSU","BELM","ESPN+","","Curb Event Center, Nashville (7 CT)")
g("2026-12-05","8:00 PM","NCAAB","PUR","ISU","ESPN","","Hilton Coliseum, Ames")
g("2026-12-05","8:00 PM","NCAAB","XAV","CINC","ESPN2","","Crosstown Shootout · Fifth Third Arena")
g("2026-12-05","11:30 PM","NCAAB","GONZ","UCLA","FOX","","Gonzaga vs UCLA · Honda Center, Anaheim · ranked vs ranked · late tip", neutral=True)

# ======== Sunday Dec 6 — NFL Week 13 ========
g("2026-12-06","1:00 PM","NFL","CIN","CLE","CBS","","Battle of Ohio · Bengals at Browns · Huntington Bank Field · widest CBS early game · Paramount+ simulcast"); G[-1]["pop"]=1
g("2026-12-06","1:00 PM","NFL","DET","ATL","CBS","","Lions at Falcons · Mercedes-Benz Stadium · Atlanta market on WANF 46 · Paramount+ simulcast")
g("2026-12-06","1:00 PM","NFL","LAC","TB","CBS","","Chargers at Buccaneers · Raymond James Stadium · Paramount+ simulcast")
g("2026-12-06","1:00 PM","NFL","WAS","TEN","CBS","","Commanders at Titans · Nissan Stadium, Nashville (noon CT) · Paramount+ simulcast")
g("2026-12-06","1:00 PM","NFL","JAX","CHI","FOX","","Jaguars at Bears · Soldier Field · Atlanta market's FOX early game per coverage maps"); G[-1]["pop"]=1
g("2026-12-06","1:00 PM","NFL","GB","NO","FOX","","Packers at Saints · Caesars Superdome")
g("2026-12-06","1:00 PM","NFL","SF","NYG","FOX","","49ers at Giants · MetLife Stadium · widest FOX early game"); G[-1]["pop"]=2
g("2026-12-06","4:05 PM","NFL","MIA","DEN","FOX","","Dolphins at Broncos · Empower Field · FOX late regional")
g("2026-12-06","4:05 PM","NFL","PHI","ARI","FOX","","Eagles at Cardinals · State Farm Stadium · FOX late regional"); G[-1]["pop"]=1
g("2026-12-06","4:25 PM","NFL","BUF","NE","CBS","","AFC East · Bills at Patriots · Gillette Stadium · CBS national doubleheader game (~77% of the country) · Paramount+ simulcast"); G[-1]["pop"]=2
g("2026-12-06","4:25 PM","NFL","CAR","MIN","CBS","","Panthers at Vikings · U.S. Bank Stadium · Carolina markets on CBS · Atlanta also expected to get this on WANF 46 — verify · Paramount+ simulcast")
g("2026-12-06","8:20 PM","NFL","HOU","PIT","NBC","marquee","Sunday Night Football · Texans at Steelers · Acrisure Stadium · Peacock simulcast","SNF")
g("2026-12-06","5:00 PM","NHL","NSH","STL","SPOT-NSH","","Enterprise Center (4 PM CT)")
g("2026-12-06","3:00 PM","NHL","SJS","PITP","NHLN","","NHL Network · PPG Paints Arena")
g("2026-12-06","8:00 PM","NHL","BUFS","SEAK","NHLN","","NHL Network · Climate Pledge Arena")
g("2026-12-06","12:00 PM","NCAAB","UTM","SCAR","SECN+","","Colonial Life Arena · SEC Network+ stream only")
g("2026-12-06","1:00 PM","NCAAB","WAKE","UMASS","ESPNU","","Basketball Hall of Fame Classic · MassMutual Center, Springfield MA", neutral=True)
g("2026-12-06","1:00 PM","NCAAB","LEM","CLEM","ACCNX","","Littlejohn Coliseum · ACC Network Extra stream")
g("2026-12-06","2:00 PM","NCAAB","UNA","CLT","ESPN+","","Halton Arena, Charlotte · time per ESPN — verify")
g("2026-12-06","3:00 PM","NCAAB","BUT","UNC","ESPN2","","Butler at North Carolina · Dean Smith Center")
g("2026-12-06","4:00 PM","NCAAB","GT","MURR","ESPNU","","Bad Boy Mowers Series · Georgia Tech vs Murray State · Bridgestone Arena, Nashville", neutral=True)
g("2026-12-06","4:00 PM","NCAAB","EKU","AUB","SECN+","","Neville Arena (3 PM CT) · SEC Network+ stream only")
g("2026-12-06","5:00 PM","NCAAB","KU","MIZ","ESPN","","Border Showdown · Kansas vs Missouri · T-Mobile Center, Kansas City", neutral=True)
g("2026-12-06","7:00 PM","NCAAB","NCST","TENN","ESPN","marquee","Bad Boy Mowers Series · NC State vs Tennessee · Bridgestone Arena, Nashville","STATE–VOLS", neutral=True)
g("2026-12-06","8:00 PM","NCAAB","VAN","CAL","ACCN","","Vanderbilt at California · Haas Pavilion, Berkeley (5 PT)")

# ======== Monday Dec 7 ========
g("2026-12-07","8:15 PM","NFL","DAL","SEA","ESPN","marquee","Monday Night Football · Cowboys at Seahawks · Lumen Field · NFL Week 13 · ABC simulcast (WSB 2 in Atlanta)","MNF")
g("2026-12-07","7:30 PM","NBA","CHA","TOR","HORNETS","","Scotiabank Arena · Hornets at Raptors · added game after NBA Cup group play · WAXN 64 per Hornets, verify")
g("2026-12-07","TBD","NBA","TBD","TBD","PEACOCK","","Peacock NBA Monday · matchup and time not yet announced by NBC (candidates: Heat at Pacers 7:00, Nets at Bulls 8:00, Warriors at Pelicans 8:00) — verify")
g("2026-12-07","1:00 PM","NHL","COL","NYI","NHLN","","NHL Network · UBS Arena · Monday matinee (European prime time game)")
g("2026-12-07","7:00 PM","NHL","CBJ","TBL","SPOT-TB","","Benchmark International Arena, Tampa · local carrier not yet posted — verify")

for i,x in enumerate(G): x["id"] = i

# ---------------- Markets / channel lineups (from Justin's guide) ----------------
# Values: broadcast affiliates per market; cable numbers are DirecTV.
MARKETS = {
 "GA":   {"name":"Georgia (Atlanta DMA)", "ABC":"WSB 2",  "CBS":"WANF 46","NBC":"WXIA 11","FOX":"WAGA 5"},
 "MYR":  {"name":"Myrtle Beach",          "ABC":"WPDE 15","CBS":"WBTW 13","NBC":"WMBF 32","FOX":"WFXB 43"},
 "IRMO": {"name":"Columbia (Irmo)",       "ABC":"WOLO 25","CBS":"WLTX 19","NBC":"WIS 10", "FOX":"WACH 57"},
 "CLT":  {"name":"Charlotte",             "ABC":"WSOC 9", "CBS":"WBTV 3", "NBC":"WCNC 36","FOX":"WJZY 46"},
 "CHS":  {"name":"Charleston (Summerville)","ABC":"WCIV 36","CBS":"WCSC 5","NBC":"WCBD 2","FOX":"WTAT 24"},
 "RAL":  {"name":"Raleigh",               "ABC":"WTVD 11","CBS":"WNCN 17","NBC":"WRAL 5", "FOX":"WRAZ 50"},
 "HSV":  {"name":"Huntsville",            "ABC":"WAAY 31","CBS":"WHNT 19","NBC":"WAFF 48","FOX":"WZDX 54"},
 "NSH":  {"name":"Nashville (Smyrna)",    "ABC":"WKRN 2", "CBS":"WTVF 5", "NBC":"WSMV 4", "FOX":"WZTV 17"},
}
# Cable / streaming — inGuide = listed in Justin's channel lookup
NETS = {
 "ABC":  {"label":"ABC","kind":"local"},
 "CBS":  {"label":"CBS","kind":"local"},
 "NBC":  {"label":"NBC","kind":"local"},
 "FOX":  {"label":"FOX","kind":"local"},
 "ESPN": {"label":"ESPN","ch":"206","inGuide":True},
 "ESPN2":{"label":"ESPN2","ch":"206","inGuide":True},
 "ESPNU":{"label":"ESPNU","ch":"206","inGuide":True},
 "FS1":  {"label":"FS1","ch":"219","inGuide":True},
 "CBSSN":{"label":"CBS Sports Net","ch":"221","inGuide":True},
 "SECN": {"label":"SEC Network","ch":"611","inGuide":True},
 "ACCN": {"label":"ACC Network","ch":"612","inGuide":True},
 "BTN":  {"label":"Big Ten Network","ch":"610","inGuide":True},
 "TBS":  {"label":"TBS","ch":"247","inGuide":False},
 "TNT":  {"label":"TNT / truTV","ch":"245","inGuide":False},
 "USA":  {"label":"USA Network","ch":"242","inGuide":False},
 "CW":   {"label":"The CW","ch":"varies","inGuide":False},
 "ESPN+":{"label":"ESPN+ (app)","ch":"stream","inGuide":False},
 "PRIME":{"label":"Prime Video","ch":"stream","inGuide":False},
 "NFLN": {"label":"NFL Network","ch":"212","inGuide":False},
 "HAWKS": {"label":"WANF 46 / Peachtree Sports Net · Prime Video in-market","ch":"46","inGuide":False},
 "HORNETS":{"label":"WSOC 9 / WAXN 64 · DAZN","ch":"9","inGuide":False},
 "DAZN": {"label":"DAZN (app)","ch":"stream","inGuide":False},
 "NBATV":{"label":"NBA TV","ch":"216","inGuide":False},
 "NHLN": {"label":"NHL Network","ch":"215","inGuide":False},
 "SPOT-NSH":{"label":"The Spot Nashville 28 (OTA) · NHL Network simulcast","ch":"28","inGuide":False},
 "HHN":  {"label":"Hurricanes Hockey Network (Prime Video / Spectrum / DirecTV)","ch":"HHN","inGuide":False},
 "SECN+":{"label":"SEC Network+ (app)","ch":"stream","inGuide":False},
 "ACCNX":{"label":"ACC Network Extra (app)","ch":"stream","inGuide":False},
 "HULU": {"label":"ESPN+ / Hulu (app)","ch":"stream","inGuide":False},
 "FDSN-SUN":{"label":"FanDuel Sports Sun (Tampa market) · out of market: ESPN+ (app)","ch":"stream","inGuide":False},
 "PEACOCK":{"label":"Peacock (app)","ch":"stream","inGuide":False},
 "SPOT-TB":{"label":"The Spot Tampa Bay 66 (OTA) · out of market: ESPN+ (app)","ch":"66","inGuide":False},
 "NETFLIX":{"label":"Netflix (app)","ch":"stream","inGuide":False},
 "FLO":  {"label":"FloHoops (app)","ch":"stream","inGuide":False},
 "MW+":  {"label":"Mountain West Network (stream)","ch":"stream","inGuide":False},
}

# ---------------- 17 Locations ----------------
# local: team key -> weight (how much that team matters at this location)
L = []
def loc(id, name, state, market, tz, local, note=""):
    L.append({"id":id,"name":name,"state":state,"market":market,"tz":tz,"local":local,"note":note})

GA_CORE = {"UGA":10,"GT":8,"ATL":10,"ATLB":10,"ATLH":7,"GASO":3,"KENN":3,"GAST":3}
loc("augusta","Augusta","GA","GA","ET", {**GA_CORE,"SCAR":6,"CLT":0}, "Augusta is its own TV market (WJBF 6 ABC · WRDW 12 CBS · WAGT 26 NBC · WFXG 54 FOX). Your guide lists Atlanta affiliates for all Georgia stores — verify locals on the box before game time.")
loc("buford","Buford","GA","GA","ET", GA_CORE)
loc("columbus","Columbus","GA","GA","ET", {**GA_CORE,"AUB":7,"ALA":5}, "Columbus is its own TV market (WTVM 9 ABC · WRBL 3 CBS · WLTZ 38 NBC · WXTX 54 FOX). Your guide lists Atlanta affiliates — verify locals on the box.")
loc("cumming","Cumming","GA","GA","ET", GA_CORE)
loc("dacula","Dacula","GA","GA","ET", GA_CORE)
loc("dallas","Dallas","GA","GA","ET", GA_CORE)
loc("loganville","Loganville","GA","GA","ET", GA_CORE)
loc("stone-mountain","Stone Mountain","GA","GA","ET", GA_CORE)
loc("woodstock","Woodstock","GA","GA","ET", GA_CORE)
loc("myrtle-beach","Myrtle Beach","SC","MYR","ET", {"SCAR":9,"CLEM":9,"CCU":9,"CAR":8,"CHA":5,"CARH":4,"ATLB":6,"UNC":4,"NCST":4})
loc("irmo","Irmo","SC","IRMO","ET", {"SCAR":10,"CLEM":8,"CAR":7,"CHA":5,"CARH":4,"ATLB":6,"UGA":3})
loc("rock-hill","Rock Hill","SC","CLT","ET", {"SCAR":9,"CLEM":9,"CAR":9,"CHA":7,"CARH":5,"CLT":5,"UNC":5,"NCST":5,"ATLB":6})
loc("summerville","Summerville","SC","CHS","ET", {"SCAR":9,"CLEM":9,"CAR":7,"CHA":5,"CARH":4,"ATLB":6,"CCU":3})
loc("concord","Concord","NC","CLT","ET", {"CAR":10,"CHA":8,"CARH":7,"UNC":8,"NCST":8,"CLT":6,"DUKE":6,"WAKE":5,"APP":4,"ATLB":5})
loc("raleigh","Raleigh","NC","RAL","ET", {"NCST":10,"UNC":9,"DUKE":8,"CAR":9,"CARH":9,"CHA":5,"WAKE":6,"ECU":5,"ATLB":5})
loc("huntsville","Huntsville","AL","HSV","CT", {"ALA":10,"AUB":9,"TEN":7,"ATL":6,"ATLB":7,"ATLH":4,"MEMG":4,"NSH":4,"UAB":4,"JVST":4,"USA":2}, "Times shown in Central.")
loc("smyrna","Smyrna","TN","NSH","CT", {"TENN":10,"VAN":8,"TEN":10,"NSH":9,"MEMG":6,"ATLH":3,"ATLB":6,"MTSU":5,"MEM":3}, "Times shown in Central.")

logo = base64.b64encode(open(os.path.join(HERE,"logo.webp"),"rb").read()).decode()

DATA = {"week":WEEK,"teams":T,"ap":AP,"apbb":APBB,"games":G,"markets":MARKETS,"nets":NETS,"locations":L}
json.dump(DATA, open(os.path.join(HERE,"data.json"),"w"))
open(os.path.join(HERE,"logo.b64"),"w").write(logo)
# sanity: every team referenced exists
missing = {k for x in G for k in (x["away"],x["home"]) if k not in T}
print("missing teams:", missing, "| games:", len(G), "| locations:", len(L))
