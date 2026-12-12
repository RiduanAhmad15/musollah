"""Builds public/data/places.json and places.csv for the Musollah app.
Walk times and coordinates are estimates (coordinates = nearest MRT/LRT station).
Run: python3 tools/build_data.py
"""
import csv, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Approximate station coordinates (lat, lng) used for "Near me" sorting.
STATIONS = {
 # South / Central
 "Orchard": (1.3040, 103.8320, "S"), "Somerset": (1.3007, 103.8390, "S"), "Dhoby Ghaut": (1.2990, 103.8455, "S"),
 "City Hall": (1.2931, 103.8520, "S"), "Raffles Place": (1.2840, 103.8515, "S"), "Telok Ayer": (1.2822, 103.8486, "S"),
 "Tanjong Pagar": (1.2765, 103.8458, "S"), "Shenton Way": (1.2775, 103.8507, "S"), "Downtown": (1.2794, 103.8530, "S"),
 "Marina Bay": (1.2765, 103.8545, "S"), "Bayfront": (1.2820, 103.8590, "S"), "Esplanade": (1.2934, 103.8556, "S"),
 "Promenade": (1.2931, 103.8610, "S"), "Bugis": (1.3005, 103.8558, "S"), "Rochor": (1.3040, 103.8526, "S"),
 "Bencoolen": (1.2985, 103.8502, "S"), "Farrer Park": (1.3124, 103.8543, "S"), "Lavender": (1.3073, 103.8630, "S"),
 "Chinatown": (1.2844, 103.8440, "S"), "Clarke Quay": (1.2886, 103.8465, "S"), "Havelock": (1.2886, 103.8340, "S"),
 "Outram Park": (1.2803, 103.8395, "S"), "Newton": (1.3127, 103.8380, "S"), "Novena": (1.3204, 103.8438, "S"),
 "Stevens": (1.3200, 103.8260, "S"), "HarbourFront": (1.2653, 103.8220, "S"), "Telok Blangah": (1.2707, 103.8097, "S"),
 "Redhill": (1.2896, 103.8168, "S"), "Fort Canning": (1.2920, 103.8443, "S"), "Little India": (1.3066, 103.8494, "S"),
 "Resorts World (Sentosa Express)": (1.2560, 103.8200, "S"), "Beach (Sentosa Express)": (1.2509, 103.8270, "S"),
 # East
 "Kallang": (1.3115, 103.8714, "E"), "Stadium": (1.3029, 103.8753, "E"), "Paya Lebar": (1.3176, 103.8927, "E"),
 "Eunos": (1.3198, 103.9030, "E"), "Kembangan": (1.3210, 103.9130, "E"), "Bedok": (1.3240, 103.9300, "E"),
 "Bedok Reservoir": (1.3365, 103.9321, "E"), "Tampines": (1.3540, 103.9453, "E"), "Tampines East": (1.3562, 103.9554, "E"),
 "Pasir Ris": (1.3730, 103.9493, "E"), "Expo": (1.3350, 103.9614, "E"), "Upper Changi": (1.3417, 103.9613, "E"),
 "Mattar": (1.3268, 103.8830, "E"), "Simei": (1.3432, 103.9533, "E"), "Marine Terrace": (1.3065, 103.9150, "E"), "Changi Airport": (1.3573, 103.9886, "E"),
 # North
 "Woodlands": (1.4370, 103.7865, "N"), "Admiralty": (1.4406, 103.8009, "N"), "Sembawang": (1.4491, 103.8200, "N"),
 "Yishun": (1.4295, 103.8350, "N"), "Khatib": (1.4173, 103.8329, "N"), "Ang Mo Kio": (1.3700, 103.8495, "N"),
 "Bishan": (1.3510, 103.8485, "N"), "Braddell": (1.3404, 103.8470, "N"), "Toa Payoh": (1.3327, 103.8474, "N"),
 "Serangoon": (1.3498, 103.8737, "N"), "Kovan": (1.3603, 103.8851, "N"), "Hougang": (1.3712, 103.8924, "N"),
 "Sengkang": (1.3917, 103.8954, "N"), "Punggol": (1.4052, 103.9024, "N"), "Bartley": (1.3425, 103.8797, "N"),
 "Punggol Coast": (1.4152, 103.9107, "N"), "Napier": (1.3068, 103.8190, "S"), "one-north": (1.2995, 103.7874, "W"), "Simei": (1.3433, 103.9533, "E"), "Tanah Merah": (1.3272, 103.9465, "E"), "Marine Parade": (1.3026, 103.9054, "E"), "Kranji": (1.4251, 103.7620, "W"), "Yio Chu Kang": (1.3817, 103.8449, "N"),
 # West
 "Jurong East": (1.3332, 103.7422, "W"), "Chinese Garden": (1.3426, 103.7327, "W"), "Lakeside": (1.3443, 103.7210, "W"),
 "Boon Lay": (1.3386, 103.7058, "W"), "Clementi": (1.3151, 103.7652, "W"), "Dover": (1.3114, 103.7785, "W"),
 "Buona Vista": (1.3072, 103.7900, "W"), "Commonwealth": (1.3025, 103.7983, "W"), "Queenstown": (1.2945, 103.8060, "W"),
 "Kent Ridge": (1.2935, 103.7845, "W"), "Haw Par Villa": (1.2826, 103.7820, "W"), "Pasir Panjang": (1.2762, 103.7913, "W"),
 "Bukit Batok": (1.3490, 103.7496, "W"), "Bukit Gombak": (1.3587, 103.7518, "W"), "Choa Chu Kang": (1.3854, 103.7443, "W"),
 "Bukit Panjang": (1.3784, 103.7623, "W"), "Beauty World": (1.3412, 103.7758, "W"), "King Albert Park": (1.3356, 103.7833, "W"),
 "Sixth Avenue": (1.3311, 103.7971, "W"),
}

places = []

def add(name, zone, sub, badge, address, mrt, walk, where="", wudhu="unknown", wudhu_note="",
        separate="unknown", items="", hours="", notes="", access="", area="", inst="", tags=None):
    assert zone in "NSEW", name
    assert mrt in STATIONS, (name, mrt)
    lat, lng, _ = STATIONS[mrt]
    m = re.search(r"(\d{6})\s*$", address)
    places.append(dict(
        name=name, zone=zone, sub=sub, badge=badge, area=area, address=address,
        postal=m.group(1) if m else "", where=where, wudhu=wudhu, wudhuNote=wudhu_note,
        separate=separate, items=items, mrt=mrt, walk=walk, access=access, hours=hours,
        notes=notes, lat=lat, lng=lng, inst=inst, tags=tags or []))

# ---------------------------------------------------------------- MOSQUES
# Address source: MUIS Mosque Directory. All MUIS mosques provide wudhu areas and
# separate female prayer areas. Walk times are estimates from the nearest station.
M = "mosque"
mosques = [
 ("Masjid Abdul Aleem Siddique", "E", "90 Lorong K Telok Kurau, Singapore 425723", "Kembangan", 15, "Telok Kurau"),
 ("Masjid Abdul Gafoor", "S", "41 Dunlop Street, Singapore 209369", "Rochor", 4, "Little India"),
 ("Masjid Abdul Hamid Kampung Pasiran", "S", "10 Gentle Road, Singapore 309194", "Newton", 12, "Newton"),
 ("Masjid Ahmad", "W", "2 Lorong Sarhad, Singapore 119173", "Pasir Panjang", 12, "Pasir Panjang"),
 ("Masjid Ahmad Ibrahim", "N", "15 Jalan Ulu Seletar, Singapore 769227", "Khatib", 25, "Seletar"),
 ("Masjid Al-Abdul Razak", "E", "30 Jalan Ismail, Singapore 419285", "Kembangan", 10, "Kembangan"),
 ("Masjid Al-Abrar", "S", "192 Telok Ayer Street, Singapore 068635", "Telok Ayer", 2, "Telok Ayer"),
 ("Masjid Al-Amin", "S", "50 Telok Blangah Way, Singapore 098801", "Telok Blangah", 10, "Telok Blangah"),
 ("Masjid Al-Ansar", "E", "155 Bedok North Avenue 1, Singapore 469751", "Bedok", 10, "Bedok North"),
 ("Masjid Al-Falah", "S", "22 Bideford Road #01-01, Singapore 229923", "Somerset", 4, "Orchard"),
 ("Masjid Al-Firdaus", "W", "11 Jalan Ibadat, Singapore 698955", "Choa Chu Kang", 15, "Choa Chu Kang"),
 ("Masjid Al-Huda", "W", "34 Jalan Haji Alias, Singapore 268534", "Sixth Avenue", 8, "Bukit Timah"),
 ("Masjid Al-Iman", "W", "10 Bukit Panjang Ring Road, Singapore 679943", "Bukit Panjang", 8, "Bukit Panjang"),
 ("Masjid Al-Islah", "N", "30 Punggol Field, Singapore 828812", "Punggol", 10, "Punggol"),
 ("Masjid Al-Istighfar", "E", "2 Pasir Ris Walk, Singapore 518239", "Pasir Ris", 10, "Pasir Ris"),
 ("Masjid Al-Istiqamah", "N", "2 Serangoon North Avenue 2, Singapore 555876", "Serangoon", 15, "Serangoon North"),
 ("Masjid Alkaff Kampung Melayu", "E", "200 Bedok Reservoir Road, Singapore 479221", "Bedok Reservoir", 8, "Bedok Reservoir"),
 ("Masjid Alkaff Upper Serangoon", "N", "66 Pheng Geck Avenue, Singapore 348261", "Bartley", 10, "Upper Serangoon"),
 ("Masjid Al-Khair", "W", "1 Teck Whye Crescent, Singapore 688847", "Choa Chu Kang", 12, "Teck Whye"),
 ("Masjid Al-Mawaddah", "N", "151 Compassvale Bow, Singapore 544997", "Sengkang", 8, "Sengkang"),
 ("Masjid Al-Mukminin", "W", "271 Jurong East Street 21, Singapore 609603", "Chinese Garden", 8, "Jurong East"),
 ("Masjid Al-Muttaqin", "N", "5140 Ang Mo Kio Avenue 6, Singapore 569844", "Ang Mo Kio", 10, "Ang Mo Kio"),
 ("Masjid Al-Taqua", "E", "11A Jalan Bilal, Singapore 468862", "Kembangan", 12, "Bedok"),
 ("Masjid Angullia", "S", "265 Serangoon Road, Singapore 218099", "Farrer Park", 3, "Little India"),
 ("Masjid An-Nahdhah", "N", "9A Bishan Street 14, Singapore 579786", "Bishan", 8, "Bishan"),
 ("Masjid An-Nur", "N", "6 Admiralty Road, Singapore 739983", "Woodlands", 12, "Woodlands"),
 ("Masjid Ar-Raudhah", "W", "30 Bukit Batok East Avenue 2, Singapore 659919", "Bukit Batok", 10, "Bukit Batok"),
 ("Masjid Assyafaah", "N", "1 Admiralty Lane, Singapore 757620", "Sembawang", 8, "Sembawang"),
 ("Masjid Assyakirin", "W", "550 Yung An Road, Singapore 618617", "Boon Lay", 12, "Jurong West"),
 ("Masjid Ba'alwie", "S", "2 Lewis Road, Singapore 258590", "Stevens", 10, "Bukit Timah"),
 ("Masjid Bencoolen", "S", "51 Bencoolen Street, Singapore 189630", "Bencoolen", 2, "Bras Basah"),
 ("Masjid Burhani", "S", "39 Hill Street, Singapore 179364", "Fort Canning", 6, "City Hall"),
 ("Masjid Darul Aman", "E", "1 Jalan Eunos, Singapore 419493", "Eunos", 5, "Eunos"),
 ("Masjid Darul Ghufran", "E", "503 Tampines Avenue 5, Singapore 529651", "Tampines", 10, "Tampines"),
 ("Masjid Darul Makmur", "N", "950 Yishun Avenue 2, Singapore 769099", "Yishun", 10, "Yishun"),
 ("Masjid Darussalam", "W", "3002 Commonwealth Avenue West, Singapore 129579", "Clementi", 8, "Clementi"),
 ("Masjid En-Naeem", "N", "120 Tampines Road, Singapore 535136", "Kovan", 8, "Kovan / Hougang"),
 ("Masjid Haji Mohd Salleh (Geylang)", "E", "245 Geylang Road, Singapore 389304", "Kallang", 8, "Geylang"),
 ("Masjid Haji Muhammad Salleh (Palmer Road)", "S", "37 Palmer Road, Singapore 079424", "Shenton Way", 6, "Tanjong Pagar"),
 ("Masjid Haji Yusoff", "N", "2 Hillside Drive, Singapore 548920", "Kovan", 12, "Upper Serangoon"),
 ("Masjid Hajjah Fatimah", "S", "4001 Beach Road, Singapore 199584", "Lavender", 8, "Kampong Glam"),
 ("Masjid Hajjah Rahimabi", "N", "76 Kim Keat Road, Singapore 328835", "Toa Payoh", 15, "Kim Keat / Balestier"),
 ("Masjid Hang Jebat", "W", "100 Jalan Hang Jebat, Singapore 139533", "Queenstown", 15, "Queenstown"),
 ("Masjid Hasanah", "W", "492 Teban Gardens, Singapore 608878", "Jurong East", 15, "Teban Gardens"),
 ("Masjid Hussain Sulaiman", "W", "394 Pasir Panjang Road, Singapore 118730", "Haw Par Villa", 5, "Pasir Panjang"),
 ("Masjid Jamae (Chulia)", "S", "218 South Bridge Road, Singapore 058767", "Chinatown", 4, "Chinatown"),
 ("Masjid Jamek Queenstown", "W", "946 Margaret Drive, Singapore 149309", "Queenstown", 6, "Queenstown"),
 ("Masjid Jamiyah Ar-Rabitah", "S", "601 Tiong Bahru Road, Singapore 158787", "Redhill", 8, "Bukit Merah"),
 ("Masjid Kampong Delta", "S", "10 Delta Avenue, Singapore 169831", "Havelock", 10, "Tiong Bahru"),
 ("Masjid Kampung Siglap", "E", "451 Marine Parade Road, Singapore 449283", "Marine Terrace", 8, "Siglap"),
 ("Masjid Kassim", "E", "450 Changi Road, Singapore 419877", "Kembangan", 6, "Kembangan"),
 ("Masjid Khadijah", "E", "583 Geylang Road, Singapore 389522", "Paya Lebar", 8, "Geylang"),
 ("Masjid Khalid", "E", "130 Joo Chiat Road, Singapore 427727", "Paya Lebar", 12, "Joo Chiat"),
 ("Masjid Maarof", "W", "20 Jurong West Street 26, Singapore 648125", "Lakeside", 12, "Jurong West"),
 ("Masjid Malabar", "S", "471 Victoria Street, Singapore 198370", "Lavender", 5, "Kampong Glam"),
 ("Masjid Moulana Mohamed Ali", "S", "80 Raffles Place #B1-01, UOB Plaza, Singapore 048624", "Raffles Place", 3, "Raffles Place"),
 ("Masjid Muhajirin", "N", "275 Braddell Road, Singapore 579704", "Braddell", 15, "Toa Payoh / Bishan"),
 ("Masjid Mujahidin", "W", "590 Stirling Road, Singapore 148952", "Queenstown", 6, "Queenstown"),
 ("Masjid Mydin", "E", "67 Jalan Lapang, Singapore 419007", "Kembangan", 10, "Kembangan"),
 ("Masjid Omar Kampong Melaka", "S", "10 Keng Cheow Street, Singapore 059607", "Clarke Quay", 5, "Clarke Quay"),
 ("Masjid Omar Salmah", "N", "411 Jalan Mashhor, Singapore 299173", "Toa Payoh", 15, "Toa Payoh"),
 ("Masjid Petempatan Melayu Sembawang", "N", "27-B Jalan Mempurong, Singapore 759055", "Sembawang", 20, "Sembawang"),
 ("Masjid Pulau Bukom", "S", "Pulau Bukom, Privy Box 921095, Singapore 929292", "HarbourFront", None, "Pulau Bukom"),
 ("Masjid Pusara Aman", "W", "11 Lim Chu Kang Road, Singapore 719452", "Choa Chu Kang", None, "Lim Chu Kang"),
 ("Masjid Sallim Mattar", "E", "1 Mattar Road, Singapore 387725", "Mattar", 3, "Aljunied / MacPherson"),
 ("Masjid Sultan", "S", "3 Muscat Street, Singapore 198833", "Bugis", 6, "Kampong Glam"),
 ("Masjid Tasek Utara", "S", "46 Bristol Road, Singapore 219852", "Farrer Park", 6, "Farrer Park"),
 ("Masjid Tentera Di Raja", "W", "81 Clementi Road, Singapore 129797", "Dover", 12, "Clementi Road"),
 ("Masjid Wak Tanjong", "E", "25 Paya Lebar Road, Singapore 409004", "Paya Lebar", 3, "Paya Lebar"),
 ("Masjid Yusof Ishak", "N", "10 Woodlands Drive 17, Singapore 737740", "Admiralty", 10, "Woodlands"),
 ("Masjid Temenggong Daeng Ibrahim", "S", "30 Telok Blangah Road, Singapore 098827", "Telok Blangah", 10, "Telok Blangah"),
]
for name, z, addr, mrt, walk, area in mosques:
    notes = "Friday prayers held. Female prayer area and garments provided."
    access = ""
    if "Bukom" in name:
        notes = "On Pulau Bukom (industrial island). Access restricted to island workers and permit holders."
        access = "Island – restricted access"
    if "Pusara Aman" in name:
        access = "Bus or car recommended"
        notes = "Beside the Muslim cemetery at Lim Chu Kang. " + notes
    if "Ahmad Ibrahim" in name:
        access = "Bus or car recommended"
    if "Temenggong" in name:
        notes = "Owned by the State of Johor; open to the public for daily and Friday prayers."
    if "Burhani" in name:
        notes = "Dawoodi Bohra community mosque."
    add(name, z, M, "official", addr, mrt, walk, where="Main prayer hall",
        wudhu="yes", wudhu_note="Dedicated wudhu areas (male and female)", separate="yes",
        items="Prayer garments for women", notes=notes, access=access, area=area)

# ---------------------------------------------------------------- MUSOLLAHS
# badge: official = signed / managed prayer room; known = commonly used, unsigned or unofficial.
# ---- SOUTH (Central, CBD, Orchard, Bugis, Marina, HarbourFront, Sentosa)
add("Lucky Plaza", "S", "mall", "official", "304 Orchard Road, Singapore 238863", "Orchard", 3,
    where="Open-air musollah, Level 8 carpark, behind lots 433–435. Take the cargo lift near #01-52/#01-60.",
    wudhu="nearby", wudhu_note="Toilet along the route", separate="no", items="Prayer mats, telekung", area="Orchard")
add("Wisma Atria", "S", "mall", "official", "435 Orchard Road, Singapore 238877", "Orchard", 1,
    where="Carpark Level 7, behind lot 123 (via Staircase 2 door). Take the yellow lift between Salon Vim and Longines on L2.",
    wudhu="nearby", wudhu_note="Tap outside the musollah, or mall toilets", separate="no", items="Telekung", area="Orchard")
add("Plaza Singapura", "S", "mall", "official", "68 Orchard Road, Singapore 238839", "Dhoby Ghaut", 1,
    where="Level 5, next to Hooga (#05-04/05).", separate="yes", area="Dhoby Ghaut")
add("*SCAPE", "S", "attraction", "official", "2 Orchard Link, Singapore 237978", "Somerset", 3,
    where="Level 3.", wudhu="yes", wudhu_note="Wudhu area available", area="Orchard")
add("United Square", "S", "mall", "known", "101 Thomson Road, Singapore 307591", "Novena", 5,
    where="Carpark Level 5A, near lots 77/78.", wudhu="nearby", wudhu_note="Mall toilets", items="Prayer mats, telekung, Quran, attar", area="Novena")
add("Royal Plaza on Scotts", "S", "hotel", "official", "25 Scotts Road, Singapore 228220", "Orchard", 5,
    where="Level 2 – take the lift from the hotel lobby, then turn right.", wudhu="yes",
    wudhu_note="Inside each prayer room", separate="yes", items="Prayer mats, telekung", area="Orchard")
add("Orchard Hotel", "S", "hotel", "official", "442 Orchard Road, Singapore 238879", "Orchard", 6,
    where="Carpark Basement 3 – lift from lobby to B2, turn right and follow the ramp down.", wudhu="yes",
    wudhu_note="Area right outside the room", separate="yes", items="Telekung", notes="Male/female divided by a curtain.", area="Orchard")
add("Grand Hyatt Singapore", "S", "hotel", "official", "10 Scotts Road, Singapore 228211", "Orchard", 5,
    where="Gender-segregated prayer rooms (reported at Level 1 carpark). Ask the concierge.", wudhu="yes",
    wudhu_note="Dedicated ablution areas", separate="yes", items="Prayer mats, shoe racks, chairs", area="Orchard")
add("Raffles City / Swissôtel The Stamford", "S", "mall", "official", "252 North Bridge Road, Singapore 179103", "City Hall", 2,
    where="Two rooms on Level 2, near MANGO and the Swissôtel entrance (escalator from mall or hotel lobby).",
    wudhu="nearby", wudhu_note="Nearest toilet", separate="yes", items="Prayer mats, telekung", area="City Hall")
add("Fairmont Singapore", "S", "hotel", "official", "80 Bras Basah Road, Singapore 189560", "City Hall", 2,
    where="Level 2 corridor, outside Asian Market Café.", separate="yes",
    items="Prayer mats, prayer timetable on request", area="City Hall")
add("Suntec City Tower 3", "S", "hotel", "official", "3 Temasek Boulevard, Singapore 038983", "Promenade", 5,
    where="Level 3, between SingPost and Teo Heng KTV, toward Lobby Q. Spacious.", wudhu="nearby",
    wudhu_note="Nearest toilet by the Arcade", separate="yes", items="Prayer items", notes="Suntec Convention Centre visitors use this musollah.", area="Marina Centre")
add("The Adelphi", "S", "building", "known", "1 Coleman Street, Singapore 179803", "City Hall", 5,
    where="Level 3 stairwell – find Robo Robo, enter Staircase 2, through another door. Carpeted, with a standing fan.", wudhu="nearby",
    wudhu_note="Nearest toilet, same floor", separate="no", items="Prayer mats, telekung, slippers", area="City Hall")
add("Peninsula Excelsior Shopping Centre", "S", "mall", "known", "3 Coleman Street, Singapore 179804", "City Hall", 4,
    where="Stairwell near Staircase 1 (from B1 connector to Excelsior). Men ground landing, women one flight up.",
    wudhu="nearby", wudhu_note="Toilets on B1", separate="yes", items="Prayer mats, telekung, slippers", area="City Hall")
add("Centennial Tower", "S", "building", "official", "3 Temasek Avenue, Singapore 039190", "Promenade", 5,
    where="Basement 1 carpark, far end. Men on carpeted area outside, women in the room.", wudhu="yes",
    wudhu_note="Wash area beside the musollah", separate="yes", items="Prayer mats, telekung", area="Marina Centre")
add("Marina Square", "S", "mall", "official", "6 Raffles Boulevard, Singapore 039594", "Esplanade", 5,
    where="Basement 1 carpark, Green Zone behind lot 67 (escalator near 4 Fingers).", hours="Listed as 24 hours", wudhu="yes",
    wudhu_note="Ablution spot beside the musollah", separate="yes", items="Prayer mats, telekung, slippers, tasbih", area="Marina Centre")
add("Millenia Walk", "S", "mall", "official", "9 Raffles Boulevard, Singapore 039596", "Promenade", 3,
    where="B1 carpark, Yellow Zone, via Lift Lobby C.", wudhu="yes", separate="yes", area="Marina Centre")
add("Sands Expo & Convention Centre (Marina Bay Sands)", "S", "hotel", "official", "10 Bayfront Avenue, Singapore 018956", "Bayfront", 3,
    where="Level 3 of the Sands Expo & Convention Centre.", wudhu="nearby", wudhu_note="Nearest toilet", area="Marina Bay")
add("Clifford Centre", "S", "building", "official", "24 Raffles Place, Singapore 048621", "Raffles Place", 2,
    where="Level 6 carpark – lift behind FujiFilm on L1 (a Level 4 room via the lift near the main lobby is also reported). Air-conditioned.", wudhu="yes",
    wudhu_note="Right outside the room", separate="yes", area="Raffles Place")
add("20 Collyer Quay", "S", "building", "known", "20 Collyer Quay, Singapore 049319", "Raffles Place", 3,
    where="Basement 1 carpark, by lift.", wudhu="nearby", wudhu_note="Toilets by the staircase or main building",
    items="Telekung, slippers, prayer mats", area="Raffles Place")
add("Republic Plaza", "S", "building", "official", "9 Raffles Place, Singapore 048619", "Raffles Place", 2,
    where="Carpark via Level 2 of Tower 2 – room beside the reserved parking space. Qibla sticker inside.",
    wudhu="nearby", wudhu_note="Bicycle-park tap or building toilets", separate="yes", items="Telekung, prayer mats", area="Raffles Place")
add("Hong Leong Building", "S", "building", "known", "16 Raffles Quay, Singapore 048581", "Telok Ayer", 4,
    where="Two carpark musollahs: Level 5 (separate M/F) and Level 7 (shared).", wudhu="nearby",
    wudhu_note="No tap in carpark – use building toilets", separate="yes", items="Prayer mats, telekung (L5), slippers", area="Raffles Place")
add("Asia Square Tower 1", "S", "building", "known", "8 Marina View, Singapore 018960", "Downtown", 3,
    where="Carpark Level 4/5, Yellow Zone.", wudhu="nearby", wudhu_note="Nearest toilet", separate="no", items="Prayer mats", notes="Office tower – check access hours.", area="Marina Bay")
add("Marina One East Tower", "S", "building", "official", "7 Straits View, Singapore 018936", "Marina Bay", 3,
    where="Basement 2, near Nail Bliss.", wudhu="yes", separate="yes", area="Marina Bay")
add("AXA Tower", "S", "building", "known", "8 Shenton Way, Singapore 068811", "Tanjong Pagar", 5,
    where="Basement carpark, under Staircase 5 along the VIP section.", wudhu="nearby", wudhu_note="Nearest toilet",
    separate="yes", area="Tanjong Pagar")
add("International Plaza", "S", "building", "known", "10 Anson Road, Singapore 079903", "Tanjong Pagar", 2,
    where="Carpark Level 7 corner, near lifts 19 and 20. Mats and telekung in side cabinets.", wudhu="nearby",
    wudhu_note="Toilets on carpark L6/L8", separate="no", items="Prayer mats, telekung", area="Tanjong Pagar")
add("Furama City Centre", "S", "hotel", "official", "60 Eu Tong Sen Street, Singapore 059804", "Chinatown", 4,
    where="Beside Tiffany Café, same floor as toilets. Collect key at restaurant reception; non-guests welcome.",
    wudhu="yes", wudhu_note="Inside the room", separate="yes", items="Prayer garments", area="Chinatown")
add("Furama RiverFront", "S", "hotel", "official", "405 Havelock Road, Singapore 169633", "Havelock", 6,
    where="Level 3 corridor, near Kintamani restaurant.", wudhu="yes", separate="no", area="Havelock")
add("Holiday Inn Singapore Atrium", "S", "hotel", "official", "317 Outram Road, Singapore 169075", "Havelock", 5,
    where="Level 4 – for hotel guests and restaurant diners.", area="Outram")
add("Duo Galleria", "S", "mall", "official", "7 Fraser Street, Singapore 189356", "Bugis", 2,
    where="Level 1 – from Bugis MRT Exit E, follow prayer signs past Salad Stop. Air-conditioned.", wudhu="yes",
    wudhu_note="Inside each room", separate="yes", items="Prayer mats, telekung", area="Bugis")
add("GR.iD", "S", "mall", "known", "1 Selegie Road, Singapore 188306", "Rochor", 5,
    where="Level 3, between male and female toilets. Fits about 2 people; curtain at door.", wudhu="nearby",
    wudhu_note="Toilets next to the room", items="Prayer mats, telekung, fan, stool", area="Selegie")
add("LASALLE College of the Arts", "S", "institution", "official", "1 McNally Street, Singapore 187940", "Rochor", 5,
    where="Basement carpark (via Block E lift), near motorcycle lots. Two rooms facing each other.", wudhu="nearby",
    wudhu_note="Men's wash point; women use B1 toilet", separate="yes", items="Prayer mats, telekung", area="Bras Basah", inst="LASALLE")
add("City Square Mall", "S", "mall", "official", "180 Kitchener Road, Singapore 208539", "Farrer Park", 2,
    where="Level 4.", items="Prayer mats", area="Farrer Park")
add("739 North Bridge Road (Noah Travel)", "S", "building", "known", "739 North Bridge Road, Singapore 198707", "Bugis", 7,
    where="Run by Noah Travel & Tours, near Masjid Sultan.", wudhu="yes", separate="no", area="Kampong Glam")
add("VivoCity", "S", "mall", "official", "1 HarbourFront Walk, Singapore 098585", "HarbourFront", 3,
    where="Level 2, Lobby Q, next to Everbest. Men's room outside the door, women's through it.", wudhu="yes",
    wudhu_note="Separate wudhu areas for men and women", separate="yes", items="Garments, prayer mats",
    hours="12pm–10pm daily", area="HarbourFront")
add("HarbourFront Centre", "S", "mall", "official", "1 Maritime Square, Singapore 099253", "HarbourFront", 2,
    where="Level 2. Qibla marked.", wudhu="nearby", area="HarbourFront")
add("IKEA Alexandra", "S", "mall", "official", "317 Alexandra Road, Singapore 159965", "Redhill", 12,
    where="Basement 1, separate rooms.", wudhu="yes", wudhu_note="In each room", separate="yes", area="Alexandra")
add("Universal Studios Singapore", "S", "attraction", "official", "8 Sentosa Gateway, Singapore 098269", "Resorts World (Sentosa Express)", 5,
    where="Inside the park, next to Battlestar Galactica (ticket required).", wudhu="yes",
    wudhu_note="In each room", separate="yes", area="Sentosa")
add("Resorts World Sentosa – The Forum", "S", "attraction", "official", "8 Sentosa Gateway, Singapore 098269", "Resorts World (Sentosa Express)", 3,
    where="The Forum, past Malaysian Food Street/Streats area.", wudhu="yes", separate="yes", area="Sentosa")
add("Resorts World Sentosa Hotels", "S", "hotel", "official", "8 Sentosa Gateway, Singapore 098269", "Resorts World (Sentosa Express)", 4,
    where="Hotel area near the casino lifts, beside the toilets.", wudhu="yes", separate="yes", area="Sentosa")
add("Beach Station (Sentosa)", "S", "attraction", "official", "50 Beach View, Singapore 098604", "Beach (Sentosa Express)", 2,
    where="Basement 1 carpark, near Lot 198.", wudhu="yes", wudhu_note="Small area outside the rooms",
    separate="yes", area="Sentosa")
add("Singapore Flyer", "S", "attraction", "known", "30 Raffles Avenue, Singapore 039803", "Promenade", 8,
    where="Small prayer nook within the complex – ask the information counter.", items="Prayer mats, telekung", area="Marina Bay")

# ---- EAST (Kallang, Geylang, Paya Lebar, Bedok, Tampines, Pasir Ris, Changi)
add("Kallang Wave Mall (Sports Hub)", "E", "sports", "known", "1 Stadium Place, Singapore 397628", "Stadium", 3,
    where="Next to FairPrice Xtra and the ATM kiosks; follow corridor to 'Internal Exit Passageway 01'.",
    wudhu="nearby", wudhu_note="Toilet to the left of that door", separate="no", area="Kallang")
add("PLQ Mall (Paya Lebar Quarter)", "E", "mall", "official", "10 Paya Lebar Road, Singapore 409057", "Paya Lebar", 3,
    where="B1 carpark – from Exit F, take the travelator beside Toast Box / near Atlas Exchange.",
    wudhu="yes", wudhu_note="Reported available", separate="yes", area="Paya Lebar")
add("Bedok Mall (unofficial)", "E", "mall", "known", "311 New Upper Changi Road, Singapore 467360", "Bedok", 2,
    where="Level B1 between Xiaomi and Break FixNow (near M1, #B1-50), through the door by the toilets. From Exit C, Lobby A lift to B1, turn right.", items="Bring your own mat and telekung",
    wudhu="nearby", wudhu_note="Toilets beside", area="Bedok")
add("Century Square", "E", "mall", "official", "2 Tampines Central 5, Singapore 529509", "Tampines", 3,
    where="Men: B1 corridor between Go Pizza and Japan Home. Women: Level 2 between Kenny Rogers and Ichiban Boshi.",
    wudhu="yes", separate="yes", hours="10am–10pm", area="Tampines")
add("Tampines Mall", "E", "mall", "official", "4 Tampines Central 5, Singapore 529510", "Tampines", 2,
    where="Level 3, near H&M (Level 4 also reported).", wudhu="yes", separate="yes", area="Tampines")
add("IKEA Tampines", "E", "mall", "official", "60 Tampines North Drive 2, Singapore 528764", "Tampines", 20,
    where="Dedicated room near the toilets.", wudhu="yes", separate="yes", access="Bus or IKEA shuttle", area="Tampines North")
add("Downtown East", "E", "attraction", "official", "1 Pasir Ris Close, Singapore 519599", "Pasir Ris", 12,
    where="Ground floor – corridor between McDonald's and the escalator.", wudhu="yes", separate="yes", area="Pasir Ris")
add("Elias Mall", "E", "mall", "known", "625 Elias Road, Singapore 510625", "Pasir Ris", 15,
    where="Block 624A carpark Level 1, up a small staircase near lot L6.", wudhu="no", separate="yes", area="Pasir Ris")
add("Singapore EXPO", "E", "hotel", "official", "1 Expo Drive, Singapore 486150", "Expo", 3,
    where="Level 2, at the end of Hall 6.", wudhu="nearby", wudhu_note="Nearest toilet", separate="yes", area="Changi South")
add("SUTD – Block 2", "E", "institution", "official", "8 Somapah Road, Singapore 487372", "Upper Changi", 5,
    where="Block 2, Basement 1.", wudhu="nearby", area="Upper Changi", inst="SUTD")
CH = "Airport Boulevard, Singapore 819642"
for t, where in [
    ("Terminal 1", "Transit area, Level 3, Departure Transit Hall West (near the Cactus Garden)."),
    ("Terminal 2", "Transit area, Level 3, Departure Transit Hall Central (opposite Lift Lobby 21)."),
    ("Terminal 3", "Transit area, Level 2, Departure Transit Hall South (near the Baby Care Room)."),
    ("Terminal 4", "Transit area, Level 2M, Departure Transit Hall (near the smoking room)."),
]:
    add(f"Changi Airport {t} – Prayer Room", "E", "airport", "official", CH, "Changi Airport", None, where=where,
        wudhu="yes", wudhu_note="Wudhu facilities (reported)", separate="yes", hours="24 hours",
        access="Airside only – after immigration (passengers)",
        notes="Changi's prayer rooms are in transit areas only; Jewel has no official prayer room.", area="Changi Airport")
QUIET = "Not an official prayer area. Keep walkways clear, bring your own mat, and move if staff ask."
# ---- NORTH (Woodlands, Sembawang, Yishun, Mandai, AMK, Bishan, Toa Payoh, Serangoon, Hougang, Sengkang, Punggol)
add("Causeway Point", "N", "mall", "official", "1 Woodlands Square, Singapore 738099", "Woodlands", 2,
    where="Level 5, near the service lifts – via the corridor next to Dian Xiao Er.", wudhu="no", wudhu_note="Take wudhu before coming up", separate="yes", area="Woodlands")
add("Northpoint City", "N", "mall", "official", "930 Yishun Avenue 2, Singapore 769098", "Yishun", 2,
    where="North Wing B1 – corridor between Spectacle Hut and Beauty Language (lift lobby on left), escalator down, turn right.",
    wudhu="nearby", area="Yishun")
add("Sembawang Shopping Centre", "N", "mall", "known", "604 Sembawang Road, Singapore 758459", "Sembawang", 15,
    where="Level 1 corridor beside Master Prata (#01-24/25).", wudhu="nearby", wudhu_note="Nearest toilet",
    separate="no", items="Prayer mats", access="Bus from Sembawang MRT", area="Sembawang")
add("Waterway Point (unofficial)", "N", "mall", "known", "83 Punggol Central, Singapore 828761", "Punggol", 3,
    where="B2 carpark entrance, opposite FairPrice Finest (#B2-32), toward the lift lobby near Four Leaves.",
    wudhu="nearby", wudhu_note="Nearest toilet", separate="no", items="Prayer mats, telekung", area="Punggol")
add("Northshore Plaza (unofficial)", "N", "mall", "known", "407 Northshore Drive, Singapore 820407", "Punggol", 15,
    where="Plaza I: Staircase 1 between Levels 2 and 3 (shared, mats and telekung). Plaza II: outdoor staircase, Level 3 (bring your own prayer items).", area="Punggol")
add("Compass One (unofficial)", "N", "mall", "known", "1 Sengkang Square, Singapore 545078", "Sengkang", 1,
    where="Level 4, staircase ST09, near the public library.", notes="A restaurant musollah is also available for patrons.", area="Sengkang")
add("Hougang Mall (unofficial)", "N", "mall", "known", "90 Hougang Avenue 10, Singapore 538766", "Hougang", 3,
    where="Staircase 3, Level 3, near the toilets and Popular.", wudhu="nearby", area="Hougang")
add("NEX (unofficial)", "N", "mall", "known", "23 Serangoon Central, Singapore 556083", "Serangoon", 2,
    where="Carpark staircase, Level 3.", area="Serangoon")
add("Bishan Stadium", "N", "sports", "known", "7 Bishan Street 14, Singapore 579783", "Bishan", 5,
    where="Ground-level equipment room near the starting point.", wudhu="nearby", wudhu_note="Nearest toilet",
    separate="no", area="Bishan")
add("SAFRA Toa Payoh", "N", "sports", "known", "293 Lorong 6 Toa Payoh, Singapore 319387", "Braddell", 8,
    where="Level 1 (previously Level 4).", area="Toa Payoh")
add("Bird Paradise / Mandai Wildlife WEST – main entrance", "N", "attraction", "official", "20 Mandai Lake Road, Singapore 729825", "Khatib", None,
    where="Near the main entrance: walk ahead, at the toilet sign look for the praying-hands symbol, turn left, pass the toilets, turn left.",
    wudhu="yes", wudhu_note="Ablution area in each room", separate="yes", items="Qibla sticker, mirror, chair; fits ~2",
    hours="9am–6pm", access="Mandai Khatib Shuttle from Khatib MRT", area="Mandai")
add("Singapore Zoo / Night Safari (Mandai)", "N", "attraction", "known", "80 Mandai Lake Road, Singapore 729826", "Khatib", None,
    where="First Aid station at the zoo entrance – request access at the rental counter.", wudhu="nearby",
    wudhu_note="Toilet near KFC", separate="no", access="Mandai Khatib Shuttle from Khatib MRT", area="Mandai")

# ---- WEST (Jurong, Clementi, Bukit Batok, CCK, Bukit Timah, Queenstown, Kent Ridge)
add("Jurong Point", "W", "mall", "official", "1 Jurong West Central 2, Singapore 648886", "Boon Lay", 1,
    where="B2 carpark – near Eu Yang Sang / Japan Home, down the travelator, left, left again at the purple fire-hose area.",
    wudhu="yes", separate="yes", items="Telekung, prayer mat, sarong", hours="10am–10pm", area="Boon Lay")
add("IMM", "W", "mall", "official", "2 Jurong East Street 21, Singapore 609601", "Jurong East", 8,
    where="Level 4, Lift Lobby A (carpark area, near staff cafeteria). A key may be needed.", wudhu="yes",
    separate="yes", area="Jurong East")
add("Westgate", "W", "mall", "known", "3 Gateway Drive, Singapore 608532", "Jurong East", 3,
    where="Level 4, staircase ST09 (unofficial).", area="Jurong East")
add("JTC Summit (Jurong Town Hall)", "W", "building", "official", "8 Jurong Town Hall Road, Singapore 609434", "Jurong East", 6,
    where="Level 4.", wudhu="yes", separate="yes", area="Jurong East")
add("The Grandstand (Turf City)", "W", "mall", "official", "200 Turf Club Road, Singapore 287994", "Sixth Avenue", 20,
    where="Near the carpark.", wudhu="yes", separate="yes", access="Shuttle or bus recommended", area="Bukit Timah")
add("Bukit Batok Driving Centre", "W", "institution", "official", "815 Bukit Batok West Avenue 5, Singapore 659085", "Bukit Gombak", 12,
    where="Level 3, staircase landing next to the fire hose reel.", wudhu="yes", separate="no", area="Bukit Batok")
add("Haw Par Technocentre", "W", "building", "known", "401 Commonwealth Drive, Singapore 149598", "Commonwealth", 8,
    where="Level 2, Staircase 4.", wudhu="yes", separate="no", area="Commonwealth")
add("Cintech I @ Science Park", "W", "building", "official", "73 Science Park Drive, Singapore 118254", "Kent Ridge", 10,
    where="Level 2.", wudhu="yes", wudhu_note="Ablution area, slippers provided", separate="no", area="Science Park")
add("Queensway Shopping Centre", "W", "mall", "known", "1 Queensway, Singapore 149053", "Queenstown", 15,
    where="Level 2, via Staircase D.", wudhu="yes", wudhu_note="Women may prefer nearby toilet", separate="no", area="Queensway")
add("NUS Bukit Timah Campus", "S", "institution", "official", "469 Bukit Timah Road, Singapore 259756", "Stevens", 10,
    where="Block B, Level 2, next to the Centre for Banking & Finance Law.", items="Bring your own prayer items", notes="Source: NUS Muslim Society (nusms.org.sg/prayer-spaces), checked Dec 2026.", area="Bukit Timah", inst="NUS")
add("SUSS – Clementi Campus (Blk A)", "W", "institution", "known", "463 Clementi Road, Singapore 599494", "King Albert Park", 12,
    where="Block A, Level 1, Staircase 24 (other rooms also reported).", wudhu="nearby", wudhu_note="Nearby toilet", separate="yes", items="Slippers, telekung, prayer mats; partition", area="Clementi Road", inst="SUSS")
add("ITE College West", "W", "institution", "official", "1 Choa Chu Kang Grove, Singapore 688236", "Choa Chu Kang", 12,
    where="Blocks 1 & 2, Level 1.", wudhu="yes", wudhu_note="Men: hose; women: toilets", separate="yes", area="Choa Chu Kang", inst="ITE")
add("Al-Azhar Restaurant", "W", "restaurant", "known", "11 Cheong Chin Nam Road, Singapore 599736", "Beauty World", 3,
    where="Upstairs – ask the staff.", wudhu="yes", separate="no", notes="Restaurant musollah – courtesy to patrons.", area="Beauty World")
add("Ghim Moh void-deck musollah", "W", "quiet", "known", "Block 2 Ghim Moh Road, Singapore 270002", "Buona Vista", 10,
    where="Block 2 void deck – community surau since 1978.", wudhu="yes", wudhu_note="Wudhu hose", items="Prayer mats, telekung", area="Ghim Moh")

# ---- CHANGI T1 quiet corner (user-shared, v1.1.0)
# ---------------------------------------------------------------- CAMPUSES (v1.1.0)
# Community sources (student Muslim societies, MusollahSG, musollah.com, prayertime.sg, SIT TA Society guide).
# Many are student-maintained staircase landings; some need a campus access card.
CAMPUS = "Community-reported campus prayer space – confirm on site. Campus spaces may need a student/staff access card."
def campus(inst, name, zone, address, mrt, walk, where, badge="known", wudhu="nearby", wudhu_note="Use the nearest toilet",
           separate="unknown", items="", notes=CAMPUS, access="", area=""):
    add(name, zone, "institution", badge, address, mrt, walk, where=where, wudhu=wudhu, wudhu_note=wudhu_note,
        separate=separate, items=items, notes=notes, access=access, area=area, inst=inst)

# NUS – Kent Ridge (NUS Muslim Society list; bring your own prayer items)
NUS = "21 Lower Kent Ridge Road, Singapore 119077"
nus_items = "Bring your own prayer mat and telekung"
for nm, wh in [
    ("NUS FASS – AS3", "AS3 Level 6, Staircase 3 beside lift AS3-1. From AS2 go down to the garden, past the toilets, lift opposite to L6, staircase on your right."),
    ("NUS FASS – AS4", "AS4 Level 7 staircase landing: lift AS4-P1 to L6, turn right, up Staircase 2 one level."),
    ("NUS FASS – AS6", "AS6 Level 5 staircase landing near the lift: enter via glass door on L2, lift AS6-1 to L5, Staircase 1."),
    ("NUS Central Library – Central Forum", "From CLB bus stop, up the big flight of stairs, then the brick stairs near the lift, then the narrow flight up."),
    ("NUS Science – S5 (near Medicine+Science Library)", "Lift at S5 to Level 6, turn left, through the door up the staircase."),
    ("NUS Medicine – MD3", "MD3 Level 1 staircase landing, enter through Stair 1."),
    ("NUS Medicine+Science Library", "Lift 1 to Level 3, then Stair 2 up to the Level 4 landing."),
    ("NUS Science – S1A", "S1A ground floor: from U Hall bus stop cross the road, up the stairs, left, right at the corner mirror, 'Stair 3' door."),
    ("NUS Computing – COM1", "Staircase on the right side facing COM2, near the Security Post – Level 1 and Level 4 landings."),
    ("NUS Engineering – EA", "Lift Lobby 2 to Level 7, turn right, Staircase 1, up one floor."),
    ("NUS Engineering – E5", "E5 Level 4, Staircase 1 landing – take the lift near the seating area up to Level 4."),
    ("NUS Engineering – E3", "Level 6 staircase landing, near the male toilet: walk past Cheers along the classroom corridor and take the first staircase on the left (Staircase 1) up to Level 6."),
    ("NUS Computing – COM1 (behind Dean's Office)", "Level 3.5, just before the rooftop entrance: use the staircase outside Seminar Room 1 (between the Makerspace and the toilet) – you pass the Dean's Office back door on the way up."),
    ("NUS UTown – Stephen Riady Centre", "Basement 1: take Staircase 3, next to Bismillah Briyani, down to B1 – the musollah is on your right."),
    ("NUS College (NUSC) Quiet Room", "Take the stairs down from Tomoro Coffee, turn left, walk through the corridor, then turn left again."),
    ("NUS MPSH1", "Past the toilets – continue down the corridor to the staircase landing near the lockers."),
    ("NUS HSSML – Quiet Room HSS 1-1", "From the main entrance (opposite the HSSML bus stop) go up the stairs to 'Quiet Study Area 1-4', enter and turn left – first of three doors on the left, labelled 'Quiet Room HSS 1-1'."),
    ("NUS Design & Engineering – SDE3", "Lift to Level 4, past LT423, corridor between LT423 and LT424, right, right again, Staircase 4 up one floor."),
    ("NUS UTown – ERC", "From UTown bus stop follow the sheltered walkway to the stairs, then the Staircase 3 door and go up."),
    ("NUS Business – BIZ2", "From COM2 bus stop through the canteen; before the entrance turn right, Stair 1 (opposite a toilet) up to the Level 6 landing."),
    ("NUS Business – HSSML", "From 'Opp HSSML' bus stop, lift HSS-P2 to Level 4, turn right, Stair 1 up to the roof-access landing."),
    ("NUS University Hall – Lee Kong Chian Wing", "Level 1, beside the security office, near the toilets."),
    ("NUS Yusof Ishak House – Quiet Room", "From YIH bus stop follow the walkway, up 4 steps, straight to the end, turn right – room on the left."),
]:
    campus("NUS", nm, "W", NUS, "Kent Ridge", 12, wh, items=nus_items, access="NUS internal shuttle", area="NUS Kent Ridge",
           notes="Source: NUS Muslim Society (nusms.org.sg/prayer-spaces), checked Dec 2026. " + CAMPUS)
campus("NUS", "NUS Medicine – MD6 (by LT35)", "W", NUS, "Kent Ridge", 12,
       "Go to LT35 on the first floor and enter Staircase 4 beside it – men on the 1st-floor landing (below the stairs), women on the 2nd floor.",
       separate="yes", items=nus_items, access="NUS internal shuttle", area="NUS Kent Ridge",
       notes="Source: NUS Muslim Society (nusms.org.sg/prayer-spaces), checked Dec 2026. " + CAMPUS)
campus("NUS", "NUS-ISS – Level 3 (beside Apollo room)", "W", "25 Heng Mui Keng Terrace, Singapore 119615", "Kent Ridge", 10,
       "Level 3, beside the Apollo room.", items=nus_items, area="NUS-ISS, Heng Mui Keng Terrace",
       notes="Reported by Ridz, Dec 2026. " + CAMPUS)
campus("NUS", "NUS Computing – COM3 Quiet Room (3-02-68)", "W", NUS, "Kent Ridge", 12,
       "Room COM3 3-02-68 – see the NUSMS map for directions.", items=nus_items, access="NUS internal shuttle", area="NUS Kent Ridge",
       notes="Only for Computing PhD students and staff.")

# NTU – Jurong West
campus("NTU", "NTU North Spine – Block N2", "W", "11 Faculty Avenue, Singapore 639977", "Boon Lay", None,
       "Block N2, Level 2 near lift NS2-2: turn right out of the lift, then left into the sheltered alley – on the right.",
       badge="official", wudhu="yes", wudhu_note="Ablution inside for ladies, outside for men", separate="yes",
       items="Prayer mats, telekung, Quran", access="Bus 179/199 or campus shuttle from Boon Lay", area="NTU")
campus("NTU", "NTU South Spine (EEE)", "W", "50 Nanyang Avenue, Singapore 639798", "Boon Lay", None,
       "Muslimah: EEE Level B3, past Luminous Lab, fireman's lift down to B5, turn right – room on the left. "
       "Muslimin: Level 2 (rooftop) via the passenger lift from AHU Room S3.",
       badge="official", wudhu="yes", wudhu_note="Ablution point inside", separate="yes",
       items="Prayer mats, telekung, Quran", access="Bus 179/199 or campus shuttle from Boon Lay", area="NTU")
campus("NTU", "NTU SPMS – beside LT1", "W", "21 Nanyang Link, Singapore 637371", "Boon Lay", None,
       "School of Physical & Mathematical Sciences: find SPMS-LT1 – prayer room just to its right.",
       badge="official", wudhu="nearby", wudhu_note="Toilet at the entrance; slippers provided", separate="no",
       items="Prayer mats, telekung, songkok", access="Bus 179/199 or campus shuttle from Boon Lay", area="NTU")
# Singapore Polytechnic – Dover
SP = "500 Dover Road, Singapore 139651"
for nm, wh in [("SP – Block T21", "Basement 1, within view of the basement study corner."),
               ("SP – Block T11B", "Level 6."),
               ("SP – Blocks T14 & T15", "Level 8."),
               ("SP – Block T18", "Level 8 staircase landing at the far end of the building. Qibla marked.")]:
    campus("SP", nm, "W", SP, "Dover", 5, wh, items="Prayer mat, telekung, sarong", area="Singapore Polytechnic")
campus("SP", "SP – Malay Language Society room (FC5)", "W", SP, "Dover", 8,
       "Building FC5, SPMLS room – open for Muslims to pray. Amenities provided.", area="Singapore Polytechnic")

# Temasek Polytechnic – Tampines
TPA = "21 Tampines Avenue 1, Singapore 529757"
for nm, wh, extra in [
    ("TP – Applied Science Blk 1", "Walk to concourse Lobby A, lift to Level 6.", {}),
    ("TP – Applied Science Blk 7", "Levels 7 and 8 (Muslimah).", {}),
    ("TP – Engineering Blk 19", "Lift to Level 8, Engineering School Block 19.", {}),
    ("TP – Engineering Blk 22", "Concourse Lobby 4, lift to Level 6, enter Block 22 and walk straight to the EXIT sign – musollah behind that door.",
        {"items": "Prayer mats, telekung, slippers, Quran"}),
    ("TP – IIT Blk 3", "Levels 6 and 8.", {}),
    ("TP – Design Blk 28A", "Inside the staircase area (Level 5; also reported Level 8). Prayer mats, qibla direction and prayer times.", {}),
    ("TP – Admin Wings (Lobby C / Lobby D)", "East Wing Lobby C, Level 1.5 and West Wing Lobby D, Level 1.5 (Muslimin).", {}),
]:
    campus("TP", nm, "E", TPA, "Tampines East", 15, wh, area="Temasek Polytechnic", **extra)

# Nanyang Polytechnic – Ang Mo Kio (maintained by NYP Malay/Muslim Students' Network)
NYP = "180 Ang Mo Kio Avenue 8, Singapore 569830"
nyp_items = "Prayer mat, telekung, sarong, Quran, slippers"
for nm, wh, sep in [
    ("NYP – Block A", "Level 1 staircase in front of the security guards' room (ask them for help). Open to all.", "unknown"),
    ("NYP – Block C", "Staircase nearest the carpark lift, Level 5.", "unknown"),
    ("NYP – Block E", "Near the Mind Sports Club room, Level 4 (also a Level 5 staircase – not the one by Student Development Office).", "unknown"),
    ("NYP – Block L", "Level 5, Staircase L.5 – take the staircase from Level 4.", "unknown"),
    ("NYP – Block N (Muslimah)", "Level 7, Staircase P.1 – female only.", "no"),
    ("NYP – Block S (Muslimah)", "Level 5, Staircase S – female only.", "no"),
    ("NYP – Block P", "Level 8 staircases (both) – no lift to L8, take the stairs from Level 7.", "unknown"),
]:
    campus("NYP", nm, "N", NYP, "Yio Chu Kang", 8, wh, items=nyp_items, separate=sep, area="Nanyang Polytechnic")

# Ngee Ann Polytechnic – Clementi Road
NPA = "535 Clementi Road, Singapore 599489"
for nm, wh, badge in [
    ("NP – Convention Centre (main musollah)", "Basement 1. Toilet: enter the door in front of the lift lobby and turn left.", "official"),
    ("NP – Block 58", "Level 4.", "known"),
    ("NP – Block 51", "Level 6.", "known"),
    ("NP – Block 27", "Level 6 staircase landing.", "known"),
    ("NP – Block 50", "Level 2. Prayer mats and attire in a white box.", "known"),
    ("NP – Block 71 (MSS Clubhouse)", "Level 1 'Mambo' room – ask the security guard. Bring your own telekung.", "known"),
]:
    campus("NP", nm, "W", NPA, "King Albert Park", 12, wh, badge=badge, area="Ngee Ann Polytechnic")

# Republic Polytechnic – Woodlands
RPA = "9 Woodlands Avenue 9, Singapore 738964"
campus("RP", "RP – Block W6 musollah", "N", RPA, "Woodlands", 12,
       "Lift in W6 to Level 7, then the stairs near the toilets: men Level 9, women Level 10.",
       separate="yes", notes=CAMPUS + " Students have petitioned for this musollah to be officially recognised.", area="Republic Polytechnic")
campus("RP", "RP – E5 Level 2 corner", "N", RPA, "Woodlands", 12,
       "Open area outside LT E5, Level 2 – corner beside the toilet where students pray. For qibla, face the sports complex.",
       badge="quiet", notes=QUIET, area="Republic Polytechnic")

# SIT – Punggol campus and Dover
campus("SIT", "SIT Punggol / Punggol Coast Mall – Tower 88", "N", "1 Punggol Coast Road, Singapore 828608", "Punggol Coast", 3,
       "Tower 88, Lobby F: men's prayer room Level 6, women's Level 7. Air-conditioned.", badge="official",
       wudhu="yes", wudhu_note="Wudhu area attached to each room", separate="yes",
       notes="Serves SIT Punggol campus and the Punggol Digital District.", area="Punggol Digital District")
campus("SIT", "SIT@Dover", "W", "10 Dover Drive, Singapore 138683", "Dover", 5,
       "Level B1, staircase below the PlayLab grass patch (B2 if using the cargo lift). Unisex.",
       items="Bring your own prayer mat and telekung", area="Dover")


# ---------------------------------------------------------------- ADDITIONS from user's list (v1.1.1)
add("Fave on Orchard @ Concorde Hotel", "S", "hotel", "official", "100 Orchard Road, Singapore 238840", "Somerset", 6,
    where="Dedicated musollah inside the retail podium.", wudhu="yes", wudhu_note="Inside", items="Prayer mats, telekung", area="Orchard")
add("Anson House", "S", "building", "known", "72 Anson Road, Singapore 079911", "Tanjong Pagar", 4,
    where="Level 4 carpark musollah.", notes="CBD office building.", area="Tanjong Pagar")
add("Islamic Centre Jamiyah", "E", "mosque", "official", "31 Lorong 12 Geylang, Singapore 399006", "Kallang", 8,
    where="Prayer hall (mosque) on Level 2 of the Jamiyah headquarters.", wudhu="yes", wudhu_note="Wudhu amenities",
    separate="yes", notes="Independent of MUIS. Air-conditioned, segregated.", area="Geylang")
add("Darul Arqam (Muslim Converts' Association)", "E", "building", "official", "32 Onan Road, The Galaxy, Singapore 424484", "Paya Lebar", 15,
    where="Level 2 musollah – amenities provided.", wudhu="yes", separate="yes", notes="Community organisation – check public access.", area="Joo Chiat")
add("ESR BizPark @ Chai Chee", "E", "building", "known", "750 Chai Chee Road, Singapore 469000", "Bedok", 15,
    where="Level 8 musollah.", notes="Office building.", area="Chai Chee")
add("Jewel Changi Airport – reported prayer spaces", "E", "airport", "known", "78 Airport Boulevard, Jewel Changi Airport, Singapore 819666", "Changi Airport", 3,
    where="Reported at Level 3 near the Canopy Park entrance, Level 4 and Basement 5 (mats provided).", wudhu="nearby", wudhu_note="Use nearest toilet",
    notes="Reported by a community directory, but Jewel's official FAQ says it has no prayer room – please confirm on site.", area="Jewel")
add("Mr Teh Tarik Eating House (AMK 608)", "N", "restaurant", "known", "608 Ang Mo Kio Avenue 5, Singapore 560608", "Ang Mo Kio", 10,
    where="Eatery prayer space – confirm with staff.", notes="Halal eatery – courtesy to patrons.", area="Ang Mo Kio")
add("Mandai Wildlife WEST – basement by taxi stand", "N", "attraction", "official", "20 Mandai Lake Road, Singapore 729825", "Khatib", None,
    where="Basement public area, by the taxi stand – second prayer space at the hub (no park ticket needed).",
    wudhu="yes", wudhu_note="Inside", access="Mandai Khatib Shuttle from Khatib MRT", area="Mandai")
add("Civil Service College", "W", "institution", "official", "31 North Buona Vista Road, Singapore 275983", "Buona Vista", 8,
    where="Basement 1 carpark musollah.", area="Buona Vista")
add("Mapletree Business City (20 Pasir Panjang Road)", "W", "building", "known", "20 Pasir Panjang Road, Singapore 117439", "Pasir Panjang", 6,
    where="Basement carpark musollah.", notes="Reported as 'Mapletree @ 20 East' – confirm the tower on site.", area="Pasir Panjang")
add("German Centre", "W", "building", "official", "25 International Business Park, Singapore 609916", "Jurong East", 15,
    where="Level 2, East Wing.", wudhu="yes", separate="yes", items="Prayer mats", area="International Business Park")
add("National Junior College", "W", "institution", "known", "37 Hillcrest Road, Singapore 288913", "Sixth Avenue", 12,
    where="Shared CCA storeroom under the canteen: from the side gate go up the stairs toward the canteen, turn right before it and walk up – of 3 rooms and a door, the musollah is the room on the right.",
    wudhu="nearby", wudhu_note="Toilets one floor below, next to the gym", items="Slippers, prayer mats",
    notes="School campus – access may be restricted.", area="Bukit Timah")


# ---------------------------------------------------------------- v2.0.0 additions (GenScan list)
add("Clarke Quay Central", "S", "mall", "known", "6 Eu Tong Sen Street, Singapore 059817", "Clarke Quay", 2,
    where="Level 3, near the cinema – use the lifts near the main entrance.", area="Clarke Quay")
add("ION Orchard", "S", "mall", "known", "2 Orchard Turn, Singapore 238801", "Orchard", 2,
    where="Basement 4 prayer room, near Orchard MRT.", area="Orchard")
add("Liat Towers", "S", "mall", "known", "541 Orchard Road, Singapore 238880", "Orchard", 5,
    where="Staircase landing in the carpark.", area="Orchard")
add("National Gallery Singapore", "S", "attraction", "official", "1 St Andrew's Road, Singapore 178957", "City Hall", 5,
    where="Prayer room via the Guest Services Lounge, Level 1 – ask Guest Services.", area="City Hall")
add("Fusionopolis – Connexis North Tower", "W", "building", "known", "1 Fusionopolis Way, Singapore 138632", "one-north", 3,
    where="Level 3 musollah, Connexis North Tower.", area="one-north")
add("East Village Mall", "E", "mall", "known", "430 Upper Changi Road, Singapore 487048", "Tanah Merah", 12,
    where="Level 1, near the lift lobby.", area="Simpang Bedok")
add("Eastpoint Mall", "E", "mall", "known", "3 Simei Street 6, Singapore 528833", "Simei", 2,
    where="Level 4, near the cinema.", area="Simei")
add("Parkway Parade (unofficial)", "E", "mall", "known", "80 Marine Parade Road, Singapore 449269", "Marine Parade", 2,
    where="Two unofficial areas: Level 3 Staircase F and Level 1 Staircase D.", area="Marine Parade")
add("City Plaza", "E", "mall", "known", "810 Geylang Road, Singapore 409286", "Paya Lebar", 8,
    where="Level 4, beside Iris Wedding.", notes="Patrons only.", area="Geylang")
add("National Stadium – Gates 18/19 corner", "E", "sports", "quiet", "1 Stadium Drive, Singapore 397629", "Stadium", 5,
    where="Discreet corner between Gates 18 and 19.", items="Bring your own mat and telekung", notes=QUIET, area="Kallang")
add("Changi Cargo Megaplex 1", "E", "building", "known", "1 Cargo Avenue, Singapore 819454", "Changi Airport", None,
    where="Level 5 musollah.", access="Bus to Changi Airfreight Centre", notes="Cargo complex – mainly for staff and visitors on business.", area="Changi Airfreight Centre")
add("Bukit Panjang Plaza", "W", "mall", "known", "1 Jelebu Road, Singapore 677743", "Bukit Panjang", 2,
    where="Level 2, near NTUC FairPrice – take the lift from the main atrium.", area="Bukit Panjang")

# ---------------------------------------------------------------- RESTAURANTS (v2.0.0)
EAT = "For restaurant patrons – please buy something or ask the staff before using the musollah."
def eatery(name, zone, address, mrt, walk, where, separate="unknown", items="", notes=EAT, access="", area="", wudhu="unknown", wudhu_note=""):
    add(name, zone, "restaurant", "known", address, mrt, walk, where=where, separate=separate, items=items,
        notes=notes, access=access, area=area, wudhu=wudhu, wudhu_note=wudhu_note)

eatery("Deen Dunya @ Haji Lane", "S", "64 Haji Lane, Singapore 189241", "Bugis", 5,
       "Level 2 musollah.", items="Prayer mats, telekung", area="Kampong Glam")
eatery("Pu3 Restaurant", "S", "111 Somerset Road, Singapore", "Somerset", 5,
       "Shared musollah behind the white curtains, on the left of the counter.",
       notes="Open to the public – no purchase required.", area="Somerset")
eatery("Dhia.sg", "S", "11 Bussorah Street, Singapore", "Bugis", 7, "Shared musollah.", area="Kampong Glam")
eatery("Royz et Vous (Sultan Gate)", "S", "37 Sultan Gate, Singapore", "Bugis", 8, "In-house musollah at the Sultan Gate outlet.", area="Kampong Glam")
eatery("Yi Zun Noodle @ Joo Chiat", "E", "57 Joo Chiat Road, Singapore", "Paya Lebar", 10, "Shared musollah.", area="Joo Chiat")
eatery("Briyani Bagus @ Changi Village", "E", "Block 5 Changi Village Road, Singapore 509926", "Pasir Ris", None,
       "Musollah at the restaurant.", access="Bus 2, 29 or 59 to Changi Village", area="Changi Village")
eatery("Tang Tea House @ Changi Village", "E", "51 Changi Village Road, Singapore 499172", "Pasir Ris", None,
       "Musollah for patrons – nearest option to Changi Point Ferry Terminal.", access="Bus 2, 29 or 59 to Changi Village", area="Changi Village")
eatery("Cafeela Roti Prata & Seafood", "N", "256A Jalan Kayu, Singapore 799481", "Sengkang", None,
       "Level 2 shared room with mats.", items="Prayer mats", access="Bus from Sengkang", area="Jalan Kayu")
eatery("Tang Tea House @ Jalan Kayu", "N", "246 Jalan Kayu, Singapore", "Sengkang", None,
       "Level 1 musollah.", wudhu="nearby", wudhu_note="Ablution area down the corridor", access="Bus from Sengkang", area="Jalan Kayu")
eatery("Habib Family Restaurant (Bukit Batok)", "W", "21 Bukit Batok Crescent, Singapore", "Bukit Batok", 15,
       "Level 2 shared musollah above the restaurant – fits about 10 people.", area="Bukit Batok")
eatery("Dad's Corner @ Civil Service Club Bukit Batok", "W", "91 Bukit Batok West Avenue 2, Singapore 659206", "Bukit Batok", 10,
       "Shared musollah.", area="Bukit Batok")
eatery("De Restro / De Riya / De Hall", "W", "2 Bukit Batok West Avenue 7, Singapore", "Bukit Batok", 15,
       "Separate musollahs for men and women – for restaurant and ballroom patrons.", separate="yes", area="Bukit Batok")
eatery("555 Halal Thai (Gallop Kranji)", "W", "10 Neo Tiew Lane 2, Singapore 718813", "Kranji", None,
       "Separate musollahs for male and female patrons.", separate="yes", access="Car or bus recommended",
       notes=EAT + " The operating company's registration was struck off in Nov 2025 – the restaurant may have closed. Check before going.", area="Kranji")


# ---------------------------------------------------------------- CHANGI quiet corners (v2.1.0, reported by Ridz)
CHANGI_Q = ("Reported quiet corner – not a designated prayer place. Please respect other users as this is a public space: "
            "do not obstruct or inconvenience others, and find an alternate quiet space if the area is busy.")
def changi(name, address, where, wudhu_note="Toilet nearby", area="Changi Airport"):
    add(name, "E", "quiet", "quiet", address, "Changi Airport", 5, where=where, wudhu="nearby", wudhu_note=wudhu_note,
        items="Bring your own prayer mat", notes=CHANGI_Q, access="Public (landside) – no boarding pass needed", area=area, tags=["airport"])

changi("Changi T1 – Level 2 viewing area (past Andes)", "80 Airport Boulevard, Terminal 1, Singapore 819642",
       "Take the escalator or lift to Level 2 (dining floor). Walk towards the viewing space after you pass Andes restaurant – there are a few quiet corners there.",
       wudhu_note="Use the nearest toilet on Level 2", area="Terminal 1")
changi("Changi T2 – Level 3 behind JW Grill / PappaRich", "60 Airport Boulevard, Terminal 2, Singapore 819643",
       "Take the escalator or lift to Level 3 (dining floor). Walk towards the viewing space past JW Grill / PappaRich – quiet corner at the back of the restaurants.",
       area="Terminal 2")
changi("Changi T2 – Level 1 behind McDonald's", "60 Airport Boulevard, Terminal 2, Singapore 819643",
       "Take the escalator or lift to Level 1. The quiet corner is in between, at the back of McDonald's and Crave / Heavenly Wang.",
       area="Terminal 2")
changi("Changi T3 – Basement 3 open space", "65 Airport Boulevard, Terminal 3, Singapore 819663",
       "Take the escalator or lift to B3 at either end of the terminal – a large open space where young people sometimes practise dance. "
       "Or go down from the food court (Eighteen Chefs) travelator towards B3. A few quiet corners there.",
       area="Terminal 3")
changi("Changi T4 – Arrival level, towards Jurassic Mile", "10 Airport Boulevard, Terminal 4, Singapore 819665",
       "Take the escalator or lift to the Arrival level (same as road level). Go to the right-side end of the terminal, towards Jurassic Mile – some quiet corners there.",
       area="Terminal 4")
changi("Jewel – walkway to T1, near the two glass lifts", "78 Airport Boulevard, Jewel Changi Airport, Singapore 819666",
       "On the in-between walkway from Jewel to Terminal 1, heading towards the bus station access. Before you reach it there is a quiet space near the two sets of transparent lifts.",
       wudhu_note="Use the nearest toilet in Jewel or T1", area="Jewel")


# ---------------------------------------------------------------- SMU (v3.0.0)
campus("SMU", "SMU Musollah (Student Wellness Centre)", "S", "81 Victoria Street, Singapore 188065", "Bencoolen", 4,
       "Walk towards the Mrs Wong Kwok Leong Student Wellness Centre, go straight ahead, turn left – the musollah entrance is on your left. "
       "(Older directions: lift beside the 7-Eleven at Concourse B1, down to the Lower Basement, turn right.)",
       badge="official", notes="Access needs a matriculated SMU student or staff card.", area="SMU, Bras Basah")

# ---------------------------------------------------------------- write
zone_order = {"S": 0, "E": 1, "N": 2, "W": 3}
places.sort(key=lambda p: (zone_order[p["zone"]], p["sub"], p["name"]))
for i, p in enumerate(places, 1):
    p["id"] = f"{p['zone']}{i:03d}"
    p["source"] = "MUIS Mosque Directory" if p["sub"] == "mosque" else (
        "User-submitted (Ridz)" if p["badge"] == "quiet" else "Community musollah directories, checked Dec 2026")

out = os.path.join(ROOT, "public", "data")
stations = {k: {"lat": v[0], "lng": v[1], "zone": v[2]} for k, v in STATIONS.items()}
with open(os.path.join(out, "places.json"), "w", encoding="utf-8") as f:
    json.dump({"version": "3.1.2", "updated": "2026-12-12", "places": places, "stations": stations},
              f, ensure_ascii=False, indent=1)
fields = ["id", "name", "zone", "sub", "badge", "area", "address", "postal", "where", "wudhu", "wudhuNote",
          "separate", "items", "mrt", "walk", "access", "hours", "notes", "lat", "lng", "inst", "tags", "source"]
with open(os.path.join(out, "places.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for p in places:
        w.writerow({k: (";".join(p[k]) if k == "tags" else p.get(k, "")) for k in fields})

from collections import Counter
print("total", len(places))
print("by zone", Counter(p["zone"] for p in places))
print("by sub", Counter(p["sub"] for p in places))
print("by badge", Counter(p["badge"] for p in places))
print("wudhu", Counter(p["wudhu"] for p in places))
