# Musollah 🕌

Prayer places across Singapore — mosques, musollahs and quiet prayer corners, grouped into **North, South, East and West**.

Live: https://musollah.listedin.org · No login required.

## What's inside

- **244 places (v1.2.0):** 72 mosques (MUIS directory, Masjid Temenggong Daeng Ibrahim, Islamic Centre Jamiyah), 16 hospitals, prayer rooms and 5 quiet corners
- **Shortcuts:** 🎓 Institutions (NUS, NTU, SUSS, SIT, SUTD, SP, TP, NYP, NP, RP + others), 🎡 Places of Interest and 🏥 Hospitals
- **Sub-groups per zone:** Mosques, Malls, Train stations, Airport, Attractions, Famous buildings, Hotels & convention, Institutions, Hospitals, Sports places, Quiet corners
- **Each card:** where to find it (level, landmark, direction), wudhu availability, separate men/women, items provided, nearest MRT and estimated walk, address, walking directions and a map/photos link
- **Trust labels:** 🟢 Official · 🟡 Known corner · 🔵 Quiet corner (unofficial)
- **Postal code search:** type a 6-digit Singapore postal code to list the 20 closest places. Uses a built-in postal sector table (first 2 digits → area), so no location access is needed and distances are approximate. An exact match on a listed place's postal code shows it first. A 📍 pin marks the searched area on the map.
- **Live map:** the 4 zones light up one by one every second, anti-clockwise (South → East → North → West)
- **Ka‘aba stats (top right):** great-circle distance from Singapore to the Ka‘aba in Mecca (~7,269 km) and the Qibla bearing (293°, WNW) with a compass needle
- **Add a spot / Report change:** opens a pre-filled email to the admin for checking

## Data

- `public/data/places.json` – used by the app
- `public/data/places.csv` – same data for spreadsheets
- `tools/build_data.py` – edit places here, then run `python3 tools/build_data.py`

Coordinates are approximate (nearest MRT/LRT station) and walk times are estimates. Prayer rooms can move or close, so confirm on site.

Sources: MUIS Mosque Directory; NUS Muslim Society; SIT TA Society musollah guide; NYP Muslim Students' Network; Changi Airport; community musollah directories (MusollahSG, Have Halal Will Travel, TheSmartLocal, HumbleHalal, SolatGoWhere, NUSMS), checked Dec 2026.

## Deploy

Static site on Cloudflare Workers (assets only). `wrangler.toml` points at `./public` and the custom domain `musollah.listedin.org`.

- Cloudflare dashboard → Workers & Pages → Create → Import a repository → `musollah` (auto-deploys on every push), or
- `npx wrangler deploy`

---
## Changelog

- **4.0.0** – Simpler, "near me first" layout: one search bar (place, MRT or postal code) with a Near me button; the 3 nearest places shown on the home screen with directions; one-line summary; 4 Browse categories (Mosques, Airport, Campuses, Malls & Places); zone moved into a Filters button in each list; Qibla panel behind a compass icon.
- **3.1.2** – Added NUS-ISS Level 3 (beside Apollo room), Heng Mui Keng Terrace.
- **3.1.1** – NUS prayer spaces checked against NUSMS: MD6 (by LT35) corrected with men/women floors; 7 added (E3, COM1 behind Dean's Office, COM3 Quiet Room, SRC B1, NUSC Quiet Room, MPSH1, HSSML Quiet Room).
- **3.1.0** – Place cards collapse to name and category tags; tap +/− to expand details. Smaller version / credit line.
- **3.0.0** – Simpler home: summary (total, mosques, dedicated spaces, quiet corners) and six compact categories that expand with +/− to show sub-categories; map moved into "Browse by zone"; prayer-mat frame and faint mihrab arch as the whole-screen background; SMU added. 246 places.
- **2.2.0** – Prayer-mat and mihrab design: emerald velvet base, dome-topped mihrab arch buttons and zone cards, map framed like a prayer mat. New top categories: Mosques and Airport (with zone filters); Malls & Restaurants combined. Compact buttons.
- **2.1.1** – Changi and Jewel quiet corners also tagged as Airport.
- **2.1.0** – 6 reported Changi quiet corners (T1 L2, T2 L3, T2 L1, T3 B3, T4 Arrival, Jewel–T1 walkway) with a public-space disclaimer; redesigned shortcut buttons (line icons, counts); new map with a real coastline, Sentosa, Pulau Ubin, Jurong Island, compass and scale bar. 245 places.
- **2.0.0** – Darker night theme with twinkling stars; Hospitals category replaced by Restaurants (15 halal eateries with a musollah); removed entries with no location info; added 12 places (ION, Clarke Quay Central, Eastpoint, Parkway Parade, National Gallery and more); details added to 15 entries. 243 places.
- **1.2.0** – Postal code search replaces Near me (no location access needed); zones on the map light up in turn, anti-clockwise; Ka‘aba distance and Qibla bearing in the header; new 🏥 Hospitals category – 4 moved from Institutions and 12 major hospitals added (prayer room locations not yet verified)
- **1.1.1** – 21 more places from a community list (hospitals, offices, Mandai WEST basement, German Centre, Science Centre, Jamiyah, Darul Arqam and more); extra details on 12 existing entries
- **1.1.0** – Institutions and Places of Interest shortcuts; 50 campus prayer spaces; Changi T1 Viewing Mall quiet corner; dhikr verse (Ar-Ra'd 13:28); disclaimer for informal places
- **1.0.0** – First release: 161 places by zone

> Informal places are not designated prayer places – they are simply quiet corners. As Muslims, we should respect public spaces and not obstruct or inconvenience others.

Musollah v4.0.0 · Developed by MohdRiduan
