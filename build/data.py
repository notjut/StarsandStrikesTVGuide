import json, base64, os
HERE = os.path.dirname(os.path.abspath(__file__))

WEEK = {
    "label": "Week of Dec 7–14, 2026",
    "sub": "NFL Week 14 · Army–Navy Sat Dec 12 (CBS) · NBA Cup semifinals Tue (Celtics at Hawks, Spurs at Grizzlies) & Cup Final Fri · Jimmy V Classic Tue (Georgia–Duke) · Celebration Bowl in Atlanta · FCS quarterfinals · Heisman Sat 7 PM ABC",
    "updated": "Mon Dec 7, 2026",
    "start": "2026-12-07", "end": "2026-12-14",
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
# FCS playoff / college basketball opponents (added Dec 7, 2026)
t("SCST","South Carolina State Bulldogs","SCSU","#8C2232","#002D62","CFB")
t("MTST","Montana State Bobcats","MTST","#003F87","#B9975B","CFB")
t("YSU","Youngstown State Penguins","YSU","#C8102E","#FFFFFF","CFB")
t("SDST","South Dakota State Jackrabbits","SDST","#0032A0","#FFD100","CFB")
t("SFA","Stephen F. Austin Lumberjacks","SFA","#582C83","#FFFFFF","CFB")
t("TARL","Tarleton State Texans","TARL","#4F2D7F","#FFFFFF","CFB")
t("HAMP","Hampton Pirates","HAMP","#0067AC","#FFFFFF","CFB")
t("BRY","Bryant Bulldogs","BRY","#000000","#B59A57","CFB")
t("UNCG","UNC Greensboro Spartans","UNCG","#0F2044","#FFB71B","CFB")
t("GCU","Grand Canyon Antelopes","GCU","#522398","#000000","CFB")
t("UWG","West Georgia Wolves","UWG","#0039A6","#C8102E","CFB")
t("TXSO","Texas Southern Tigers","TXSO","#7A0019","#999999","CFB")
t("UNCW","UNC Wilmington Seahawks","UNCW","#006666","#F6BE00","CFB")
t("CARU","Carolina University Bruins","CARU","#00205B","#A2AAAD","CFB")
t("ALST","Alabama State Hornets","ALST","#000000","#C99700","CFB")
# AP Top 25 football — final regular-season poll released Sun Dec 6, 2026 (Georgia 57 first-place votes, Utah 9)
AP = {"UGA":1,"UTAH":2,"ND":3,"WAKE":4,"TEX":5,"MIAMI":6,"TENN":7,"IU":8,"TTU":9,"BYU":10,"IOWA":11,"USC":12,"ALA":13,"ARIZ":14,"UCLA":15,"HOUC":16,"OU":17,"FLA":18,"WASH":19,"ORE":20,"BSU":21,"OSU":22,"AUB":23,"MISS":24,"UNM":25}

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

# AP men's basketball poll — released Mon Nov 30, 2026 (the Dec 7 poll posts ~noon ET, after this build; Virginia and Tennessee lost over the weekend, Kentucky/Duke/NC State likely to rise)
APBB = {"HOUC":1,"UVA":2,"FLA":3,"ILL":4,"TEX":5,"ARIZ":6,"LOU":7,"MSU":8,"TTU":9,"KU":10,"TENN":11,"VAN":12,"DUKE":13,"UCLA":14,"SJU":15,"CONN":16,"LSU":17,"NEB":18,"IU":19,"MIAMI":20,"BYU":21,"USC":22,"MISS":23,"ALA":24,"PITT":25}

# ---------------- Games ----------------
# fields: date, time (ET, "H:MM AM/PM"), sport, away, home, net, tier ('champ'|'marquee'|''), note, label
G = []
def g(date, time, sport, away, home, net, tier="", note="", label="", neutral=False):
    G.append({"date": date, "time": time, "sport": sport, "away": away, "home": home, "net": net,
              "tier": tier, "note": note, "label": label, "neutral": neutral})

# ======== Monday Dec 7 ========
g("2026-12-07","8:15 PM","NFL","DAL","SEA","ESPN","marquee","Monday Night Football · Cowboys at Seahawks · Lumen Field · NFL Week 13 · ABC simulcast (WSB 2 in Atlanta, WSOC 9 in Charlotte) · Seattle is the defending Super Bowl champ · both in the NFC wild-card hunt","MNF")
g("2026-12-07","7:00 PM","NBA","MIAH","INDP","PEACOCK","marquee","Peacock NBA Monday · Heat at Pacers · Gainbridge Fieldhouse · NBCSN simulcast")
g("2026-12-07","7:30 PM","NBA","CHA","TOR","HORNETS","","Scotiabank Arena · Hornets at Raptors · WAXN 64 / DAZN")
g("2026-12-07","1:00 PM","NHL","COL","NYI","NHLN","","NHL Network · UBS Arena · Monday matinee (European prime-time game)")
g("2026-12-07","7:00 PM","NHL","NJD","NYR","NHLN","","NHL Network simulcast · Madison Square Garden")
g("2026-12-07","7:00 PM","NHL","CBJ","TBL","SPOT-TB","","Benchmark International Arena, Tampa · The Spot Tampa Bay 66")
g("2026-12-07","7:00 PM","NCAAB","IU","IOWA","FS1","","#19 Indiana at Iowa · Carver-Hawkeye Arena")
g("2026-12-07","7:00 PM","NCAAB","AAMU","MSST","SECN","","Alabama A&M (Huntsville) at Mississippi State · Humphrey Coliseum (6 CT)")

# ======== Tuesday Dec 8 — NBA Cup semifinals + Jimmy V Classic ========
g("2026-12-08","7:00 PM","NBA","BOS","ATLH","PRIME","champ","Emirates NBA Cup SEMIFINAL · Celtics at Hawks · State Farm Arena · Hawks beat the 76ers 107-98 in the quarterfinal · winner plays Friday's Cup Final in Indianapolis · Prime Video exclusive (streaming only, no local TV)","NBA CUP SEMI")
g("2026-12-08","9:30 PM","NBA","SAS","MEMG","PRIME","champ","Emirates NBA Cup SEMIFINAL · Spurs at Grizzlies · FedExForum (8:30 CT) · Grizzlies won 102-88 at Portland in the quarterfinal · Prime Video exclusive (streaming only, no local TV)","NBA CUP SEMI")
g("2026-12-08","6:30 PM","NCAAB","HOUC","ALA","ESPN","","Jimmy V Classic · #1 Houston vs #24 Alabama · Madison Square Garden · ranked vs ranked","JIMMY V", neutral=True)
g("2026-12-08","9:00 PM","NCAAB","UGA","DUKE","ESPN","marquee","Jimmy V Classic · Georgia vs #13 Duke · Madison Square Garden · Duke just beat Florida on the road","JIMMY V", neutral=True)
g("2026-12-08","7:00 PM","NCAAB","HAMP","WAKE","ACCNX","","LJVM Coliseum · ACC Network Extra stream")
g("2026-12-08","7:00 PM","NCAAB","BELM","UAB","ESPNU","","Bartow Arena, Birmingham (6 CT)")
g("2026-12-08","7:00 PM","NCAAB","ILL","MINN","NBCSN","","#4 Illinois at Minnesota · Williams Arena · NBCSN / Peacock")
g("2026-12-08","7:30 PM","NCAAB","BRY","UK","ESPN2","","Rupp Arena · Kentucky coming off the upset of #2 Virginia")
g("2026-12-08","7:00 PM","NHL","NYR","CARH","HHN","","Lenovo Center · Rangers at Hurricanes · Hurricanes Hockey Network")
g("2026-12-08","7:30 PM","NHL","CHIH","PITP","TNT","marquee","NHL on TNT · Blackhawks at Penguins · PPG Paints Arena · HBO Max simulcast · NHL.com's weekly guide lists Oilers at Wild 8:00 as the TNT game instead — verify day-of")
g("2026-12-08","8:00 PM","NHL","NSH","CGY","SPOT-NSH","","Scotiabank Saddledome · Predators at Flames (7 CT) · The Spot Nashville 28")
g("2026-12-08","8:00 PM","NHL","COL","STL","HULU","","ESPN+ / Hulu exclusive (streaming only) · Enterprise Center")

# ======== Wednesday Dec 9 — no NBA games tonight ========
g("2026-12-09","6:00 PM","NCAAB","WVU","PITT","ESPN2","","West Virginia at #25 Pittsburgh · Backyard Brawl · Petersen Events Center")
g("2026-12-09","6:00 PM","NCAAB","GASO","WOF","ESPN+","","Jerry Richardson Indoor Stadium, Spartanburg")
g("2026-12-09","7:00 PM","NCAAB","CIT","GT","ACCN","","The Citadel at Georgia Tech · McCamish Pavilion · ACC Network")
g("2026-12-09","7:00 PM","NCAAB","CCU","ECU","ESPNU","","Coastal Carolina at East Carolina · Minges Coliseum, Greenville NC")
g("2026-12-09","7:00 PM","NCAAB","KENN","GAST","ESPN+","","Kennesaw State at Georgia State · GSU Convocation Center, Atlanta · I-75 matchup")
g("2026-12-09","8:30 PM","NCAAB","MSU","MD","BTN","","#8 Michigan State at Maryland · Xfinity Center")
g("2026-12-09","10:00 PM","NCAAB","USU","BYU","FS1","","Utah State at #21 BYU · Marriott Center")
g("2026-12-09","7:00 PM","NHL","DETR","NJD","TNT","marquee","NHL on TNT Wednesday doubleheader · Red Wings at Devils · Prudential Center · truTV/HBO Max simulcast")
g("2026-12-09","9:30 PM","NHL","SJS","LAK","TNT","marquee","NHL on TNT Wednesday doubleheader · Sharks at Kings · Crypto.com Arena · truTV/HBO Max simulcast")

# ======== Thursday Dec 10 ========
g("2026-12-10","8:15 PM","NFL","MIN","NE","PRIME","marquee","Thursday Night Football · Vikings at Patriots · Gillette Stadium · Prime Video exclusive (streaming only) · NFL Week 14 · both teams in the playoff race","TNF")
g("2026-12-10","7:00 PM","NBA","NYK","CHA","HORNETS","","Spectrum Center · Knicks at Hornets · WAXN 64 / DAZN")
g("2026-12-10","7:00 PM","NHL","PITP","FLAP","ESPN","marquee","NHL on ESPN · Penguins at Panthers · Amerant Bank Arena")
g("2026-12-10","7:00 PM","NHL","BOSB","TBL","SPOT-TB","","Benchmark International Arena, Tampa · Bruins at Lightning · The Spot Tampa Bay 66")
g("2026-12-10","9:00 PM","NHL","NSH","VAN2","SPOT-NSH","","Rogers Arena · Predators at Canucks (8 CT) · The Spot Nashville 28")
g("2026-12-10","9:30 PM","NHL","WSH","SEAK","ESPN","marquee","NHL on ESPN · Capitals at Kraken · Climate Pledge Arena")
g("2026-12-10","7:00 PM","NCAAB","ISU","IOWA","FS1","","Cy-Hawk rivalry · Iowa State at Iowa · Carver-Hawkeye Arena")

# ======== Friday Dec 11 — NBA Cup Final + FCS quarterfinal ========
g("2026-12-11","8:00 PM","NBA","TBD","TBD","PRIME","champ","Emirates NBA Cup CHAMPIONSHIP · Hinkle Fieldhouse, Indianapolis · Tuesday's semifinal winners (Hawks if they beat Boston, Grizzlies if they beat San Antonio) · Prime Video exclusive (streaming only) · does not count in the standings","NBA CUP FINAL", neutral=True)
g("2026-12-11","9:00 PM","CFB","MER","MTST","ESPN","champ","FCS Playoffs quarterfinal · #8 Mercer at #1 Montana State · Bobcat Stadium, Bozeman (7 MT) · Mercer (Macon, GA) is the last Southeast team standing · beat North Dakota 55-14 last week","FCS PLAYOFFS")
g("2026-12-11","7:00 PM","NCAAB","UNCG","NCST","ACCN","","UNC Greensboro at NC State · Lenovo Center · ACC Network")
g("2026-12-11","8:00 PM","NCAAB","TENN","PUR","FOX","","#11 Tennessee at Purdue · Mackey Arena · Vols on FOX")
g("2026-12-11","8:00 PM","NCAAB","GCU","MEM","ESPN+","","Grand Canyon at Memphis · FedExForum (7 CT)")
g("2026-12-11","7:00 PM","NHL","NYI","CARH","HHN","","Lenovo Center · Islanders at Hurricanes · Hurricanes Hockey Network")
g("2026-12-11","7:00 PM","NHL","NYR","DETR","NHLN","","NHL Network simulcast · Little Caesars Arena")

# ======== Saturday Dec 12 — Army–Navy, Celebration Bowl in Atlanta, FCS quarterfinals, Heisman (7 PM ABC) ========
g("2026-12-12","12:00 PM","CFB","PVAM","SCST","ABC","champ","Cricket Celebration Bowl · Prairie View A&M vs South Carolina State · Mercedes-Benz Stadium, Atlanta · HBCU national championship (SWAC champ vs MEAC champ) · first bowl of the season · PVAMU beat Alabama A&M 59-57 in 3OT for the SWAC title","CELEBRATION BOWL", neutral=True)
g("2026-12-12","12:00 PM","CFB","YSU","SDST","ESPN","champ","FCS Playoffs quarterfinal · #6 Youngstown State at #3 South Dakota State · Dana J. Dykhouse Stadium, Brookings","FCS PLAYOFFS")
g("2026-12-12","3:00 PM","CFB","ARMY","NAVY","CBS","marquee","127th Army–Navy Game · America's Game · MetLife Stadium, East Rutherford NJ (Army is the designated home team) · the only FBS game of the day · CBS pregame 2:30 · the service-academy rivalry · Heisman ceremony follows at 7 PM on ABC","ARMY–NAVY", neutral=True); G[-1]["pop"]=6
g("2026-12-12","3:00 PM","CFB","APSU","SFA","ESPN+","champ","FCS Playoffs quarterfinal · Austin Peay (Clarksville, TN) at #5 Stephen F. Austin · Homer Bryce Stadium, Nacogdoches (2 CT) · Austin Peay upset #4 Lamar last week · ESPN+ stream only","FCS PLAYOFFS")
g("2026-12-12","7:45 PM","CFB","SDAK","TARL","ESPN","champ","FCS Playoffs quarterfinal · #7 South Dakota at #2 Tarleton State · Memorial Stadium, Stephenville TX (6:45 CT) · winner to the Dec 19 semifinals","FCS PLAYOFFS")
g("2026-12-12","5:00 PM","NBA","MILB","MEMG","NBATV","marquee","NBA TV · Bucks at Grizzlies · FedExForum (4 CT) · WATN ABC24 / DAZN in Memphis")
g("2026-12-12","7:00 PM","NBA","CHA","WASW","HORNETS","","Capital One Arena · Hornets at Wizards · WSOC 9 / WAXN 64 station not yet posted — verify")
g("2026-12-12","8:30 PM","NBA","NYK","MIAH","ABC","marquee","NBA Saturday Primetime on ABC · Knicks at Heat · Kaseya Center")
g("2026-12-12","10:00 PM","NBA","ATLH","POR","HAWKS","","Moda Center · Hawks at Trail Blazers · WANF 46 / Peachtree Sports Network · second night of a back-to-back if the Hawks reach the Cup Final")
g("2026-12-12","12:00 PM","NCAAB","GT","FLA","ESPNU","","Hall of Fame Series Orlando · Georgia Tech vs #3 Florida · Kia Center · Florida listed time/TV as TBA, listings show noon ESPNU — verify","", neutral=True)
g("2026-12-12","12:00 PM","NCAAB","UNC","GTWN","NBCSN","","North Carolina at Georgetown · Capital One Arena · NBCSN / Peacock")
g("2026-12-12","12:00 PM","NCAAB","WIS","VILL","FOX","","Philly Hoops Showdown · Wisconsin vs Villanova · Xfinity Mobile Arena", neutral=True)
g("2026-12-12","2:00 PM","NCAAB","UWG","VAN","SECN","","West Georgia at #12 Vanderbilt · Memorial Gym (1 CT)")
g("2026-12-12","3:00 PM","NCAAB","TXSO","GAST","ESPN+","","GSU Convocation Center, Atlanta · time per TV listings — verify")
g("2026-12-12","3:30 PM","NCAAB","SJU","ALA","ESPN","","C.M. Newton Classic · #15 St. John's vs #24 Alabama · Legacy Arena, Birmingham (2:30 CT) · ranked vs ranked","", neutral=True)
g("2026-12-12","4:00 PM","NCAAB","LOU","UK","ABC","","#7 Louisville at Kentucky · Battle of the Bluegrass · Rupp Arena · on ABC")
g("2026-12-12","4:00 PM","NCAAB","YSU","SCAR","SECN+","","Colonial Life Arena · SEC Network+ stream only")
g("2026-12-12","4:30 PM","NCAAB","CLEM","TCU","ESPN2","","Clemson at TCU · Schollmaier Arena, Fort Worth")
g("2026-12-12","5:00 PM","NCAAB","UNCW","GASO","ESPN+","","Hill Convocation Center, Statesboro")
g("2026-12-12","5:00 PM","NCAAB","UAB","WKU","ESPN+","","E.A. Diddle Arena, Bowling Green · UAB lists 4 PM CT with TV TBD; ESPN lists 7 PM ET on ESPN+ — verify tip time")
g("2026-12-12","5:30 PM","NCAAB","MIAMI","TEX","ESPN","","Houston Hoopfest · #20 Miami vs #5 Texas · Toyota Center · ranked vs ranked","", neutral=True)
g("2026-12-12","6:30 PM","NCAAB","MSST","MARQ","FS1","","Mississippi State at Marquette · Fiserv Forum")
g("2026-12-12","8:00 PM","NCAAB","KU","CONN","FOX","","#10 Kansas at #16 UConn · Gampel Pavilion · ranked vs ranked")
g("2026-12-12","10:00 PM","NCAAB","GONZ","CREI","FOX","","Gonzaga at Creighton · CHI Health Center Omaha")
g("2026-12-12","1:00 PM","NHL","NJD","BOSB","NHLN","","NHL Network simulcast · TD Garden · Saturday matinee")
g("2026-12-12","3:30 PM","NHL","PITP","TBL","SPOT-TB","","Benchmark International Arena, Tampa · Penguins at Lightning · afternoon game · The Spot Tampa Bay 66")
g("2026-12-12","7:00 PM","NHL","EDM","OTT","NHLN","","NHL Network simulcast · Canadian Tire Centre")
g("2026-12-12","10:00 PM","NHL","NSH","SEAK","SPOT-NSH","","Climate Pledge Arena · Predators at Kraken (9 CT) · The Spot Nashville 28")

# ======== Sunday Dec 13 — NFL Week 14 (FOX has the doubleheader; CBS is single-header, no CBS late game in most markets) ========
g("2026-12-13","1:00 PM","NFL","NO","CAR","CBS","","NFC South rivalry · Saints at Panthers · Bank of America Stadium · Panthers lead the NFC South · Carolina markets on CBS (WBTV 3 Charlotte, WLTX 19 Columbia, WNCN 17 Raleigh) · Paramount+ simulcast"); G[-1]["pop"]=1
g("2026-12-13","1:00 PM","NFL","ATL","CLE","CBS","","Falcons at Browns · Huntington Bank Field · Atlanta market on WANF 46 · Paramount+ simulcast")
g("2026-12-13","1:00 PM","NFL","CHI","MIA","CBS","","Bears at Dolphins · Hard Rock Stadium · Bears are the NFC 2 seed · Paramount+ simulcast")
g("2026-12-13","1:00 PM","NFL","DEN","NYJ","CBS","","Broncos at Jets · MetLife Stadium · Paramount+ simulcast")
g("2026-12-13","1:00 PM","NFL","HOU","WAS","CBS","","Texans at Commanders · Northwest Stadium · Paramount+ simulcast")
g("2026-12-13","1:00 PM","NFL","KC","CIN","FOX","","Chiefs at Bengals · Paycor Stadium · AFC West and AFC North leaders · expected to be FOX's widest early game (Atlanta and Carolina FOX pick — coverage maps post Wed/Thu, verify)"); G[-1]["pop"]=2
g("2026-12-13","1:00 PM","NFL","TEN","DET","FOX","","Titans at Lions · Ford Field · Nashville market on WZTV 17")
g("2026-12-13","1:00 PM","NFL","TB","BAL","FOX","","Buccaneers at Ravens · M&T Bank Stadium")
g("2026-12-13","1:00 PM","NFL","IND","PHI","FOX","","Colts at Eagles · Lincoln Financial Field")
g("2026-12-13","4:05 PM","NFL","LAC","LV","CBS","","Chargers at Raiders · Allegiant Stadium · CBS single late game, shown mostly in western markets — likely not on CBS in Atlanta or the Carolinas · Paramount+ simulcast")
g("2026-12-13","4:25 PM","NFL","NYG","SEA","FOX","","Giants at Seahawks · Lumen Field · FOX regional late game · Giants lead the NFC East"); G[-1]["pop"]=1
g("2026-12-13","4:25 PM","NFL","LAR","SF","FOX","","NFC West rivalry · Rams at 49ers · Levi's Stadium · 49ers are the NFC 1 seed · expected FOX national late game (most of the country) — verify on coverage maps"); G[-1]["pop"]=2
g("2026-12-13","8:20 PM","NFL","BUF","GB","NBC","marquee","Sunday Night Football · Bills at Packers · Lambeau Field · Bills are the AFC 1 seed · Peacock simulcast","SNF")
g("2026-12-13","1:00 PM","NHL","BOSB","CARH","HHN","","Lenovo Center · Bruins at Hurricanes · Sunday matinee · Hurricanes Hockey Network · NHL Network simulcast outside the Carolinas")
g("2026-12-13","8:00 PM","NHL","TBL","STL","SPOT-TB","","Enterprise Center · Lightning at Blues · The Spot Tampa Bay 66")
g("2026-12-13","12:00 PM","NCAAB","WCU","UVA","CW","","Western Carolina at #2 Virginia · John Paul Jones Arena · The CW")
g("2026-12-13","2:00 PM","NCAAB","AAMU","UGA","SECN+","","Stegeman Coliseum, Athens · SEC Network+ stream only")
g("2026-12-13","2:00 PM","NCAAB","USC","TTU","ESPN2","","#22 USC vs #9 Texas Tech · Dickies Arena, Fort Worth · ranked vs ranked","", neutral=True)
g("2026-12-13","3:00 PM","NCAAB","JCSU","CLT","ESPN+","","Halton Arena, Charlotte · non-D1 opponent")
g("2026-12-13","3:00 PM","NCAAB","CARU","CCU","ESPN+","","HTC Center, Conway · non-D1 opponent")
g("2026-12-13","3:30 PM","NCAAB","LSU","HOUC","ESPN","","Houston Hoopfest · #17 LSU vs #1 Houston · Toyota Center · ranked vs ranked","", neutral=True)
g("2026-12-13","4:00 PM","NCAAB","ALST","AUB","SECN+","","Neville Arena (3 CT) · SEC Network+ stream only")

# ======== Monday Dec 14 ========
g("2026-12-14","8:15 PM","NFL","PIT","JAX","ESPN","marquee","Monday Night Football · Steelers at Jaguars · EverBank Stadium · NFL Week 14 · ESPN only (no ABC simulcast this week) · both teams lead or share the lead in their divisions","MNF")
g("2026-12-14","7:00 PM","NBA","TOR","CHA","HORNETS","","Spectrum Center · Raptors at Hornets · start of a five-game homestand · WSOC 9 / WAXN 64 station not yet posted — verify")
g("2026-12-14","7:00 PM","NBA","PHI76","ORL","PEACOCK","marquee","Peacock NBA Monday · 76ers at Magic · Kia Center · NBCSN simulcast")
g("2026-12-14","8:00 PM","NBA","GSW","MEMG","DAZN","","FedExForum (7 CT) · Warriors at Grizzlies · DAZN (Grizzlies local) · DirecTV for Business ch. 649 in bars")
g("2026-12-14","9:00 PM","NBA","ATLH","PHX","HAWKS","","Mortgage Matchup Center · Hawks at Suns · WANF 46 / Peachtree Sports Network")
g("2026-12-14","2:00 PM","NHL","BUFS","OTT","NHLN","","NHL Network simulcast · Canadian Tire Centre · Monday matinee (European prime-time game) · NHL.com's Dec 14 weekly guide not yet posted — verify")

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
 "NBCSN": {"label":"NBC Sports Network (cable) · Peacock (app)","ch":"NBCSN","inGuide":False},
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
