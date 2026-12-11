# Musollah 🕌

Prayer places across Singapore — mosques, musollahs and quiet prayer corners, grouped into **North, South, East and West**.

Live: https://musollah.listedin.org · No login required.

## What's inside

- **232 places (v1.1.1):** 72 mosques (MUIS directory, Masjid Temenggong Daeng Ibrahim, Islamic Centre Jamiyah), 155 prayer rooms and 5 quiet corners
- **Shortcuts:** 🎓 Institutions (NUS, NTU, SUSS, SIT, SUTD, SP, TP, NYP, NP, RP + others) and 🎡 Places of Interest
- **Sub-groups per zone:** Mosques, Malls, Train stations, Airport, Attractions, Famous buildings, Hotels & convention, Institutions, Sports places, Quiet corners
- **Each card:** where to find it (level, landmark, direction), wudhu availability, separate men/women, items provided, nearest MRT and estimated walk, address, walking directions and a map/photos link
- **Trust labels:** 🟢 Official · 🟡 Known corner · 🔵 Quiet corner (unofficial)
- **Near me:** sorts by distance using your location (stays on your device)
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

- **1.1.1** – 21 more places from a community list (hospitals, offices, Mandai WEST basement, German Centre, Science Centre, Jamiyah, Darul Arqam and more); extra details on 12 existing entries
- **1.1.0** – Institutions and Places of Interest shortcuts; 50 campus prayer spaces; Changi T1 Viewing Mall quiet corner; dhikr verse (Ar-Ra'd 13:28); disclaimer for informal places
- **1.0.0** – First release: 161 places by zone

> Informal places are not designated prayer places – they are simply quiet corners. As Muslims, we should respect public spaces and not obstruct or inconvenience others.

Musollah v1.1.1 · Developed by MohdRiduan
