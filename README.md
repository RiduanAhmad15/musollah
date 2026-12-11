# Musollah 🕌

Prayer places across Singapore — mosques, musollahs and quiet prayer corners, grouped into **North, South, East and West**.

Live: https://musollah.listedin.org · No login required.

## What's inside

- **161 places (v1.0.0):** 71 mosques (MUIS directory + Masjid Temenggong Daeng Ibrahim), 87 prayer rooms and 3 quiet corners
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

Sources: MUIS Mosque Directory; Changi Airport; community musollah directories (MusollahSG, Have Halal Will Travel, TheSmartLocal, HumbleHalal, SolatGoWhere, NUSMS), checked Dec 2026.

## Deploy

Static site on Cloudflare Workers (assets only). `wrangler.toml` points at `./public` and the custom domain `musollah.listedin.org`.

- Cloudflare dashboard → Workers & Pages → Create → Import a repository → `musollah` (auto-deploys on every push), or
- `npx wrangler deploy`

---
Musollah v1.0.0 · Developed by MohdRiduan
