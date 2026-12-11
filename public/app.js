/* Musollah v1.2.0 – Developed by MohdRiduan */
(() => {
  "use strict";
  const ADMIN = "rid.learn@gmail.com";
  const ZONES = {
    N: { name: "North", color: "var(--zN)", hex: "#6F9F86", blurb: "Woodlands · Yishun · AMK · Bishan · Sengkang · Punggol · Mandai" },
    S: { name: "South", color: "var(--zS)", hex: "#5E8FA8", blurb: "Orchard · CBD · Bugis · Marina · HarbourFront · Sentosa" },
    E: { name: "East",  color: "var(--zE)", hex: "#C48A74", blurb: "Kallang · Geylang · Bedok · Tampines · Pasir Ris · Changi" },
    W: { name: "West",  color: "var(--zW)", hex: "#C29A55", blurb: "Jurong · Clementi · Bukit Batok · CCK · Queenstown · Kent Ridge" },
  };
  const SUBS = [
    ["all", "All", "✦"],
    ["mosque", "Mosques", "🕌"],
    ["mall", "Malls", "🛍️"],
    ["station", "Train stations", "🚇"],
    ["airport", "Airport", "✈️"],
    ["attraction", "Attractions", "🎡"],
    ["building", "Famous buildings", "🏢"],
    ["hotel", "Hotels & convention", "🏨"],
    ["institution", "Institutions", "🎓"],
    ["hospital", "Hospitals", "🏥"],
    ["sports", "Sports places", "⚽"],
    ["quiet", "Quiet corners", "📍"],
  ];
  const INSTS = [
    ["NUS", "National University of Singapore", "#2F5D8A"],
    ["NTU", "Nanyang Technological University", "#9A3E3E"],
    ["SUSS", "Singapore University of Social Sciences", "#6A4C93"],
    ["SIT", "Singapore Institute of Technology", "#B0562F"],
    ["SUTD", "Singapore University of Technology and Design", "#3D7A6A"],
    ["SP", "Singapore Polytechnic", "#B5463C"],
    ["TP", "Temasek Polytechnic", "#7A5C2E"],
    ["NYP", "Nanyang Polytechnic", "#2D6E8E"],
    ["NP", "Ngee Ann Polytechnic", "#2E6B4F"],
    ["RP", "Republic Polytechnic", "#5B4A8A"],
    ["OTHER", "Other institutions", "#6B7B76"],
  ];

  // Postal sector (first 2 digits of a Singapore postal code) -> approximate centre and area name.
  // Sector-level only (~1–3 km), so distances from a postal code are approximate.
  const POSTAL = {
    "01": [1.2810, 103.8580, "Marina Bay"], "02": [1.2800, 103.8540, "Marina / Raffles Quay"],
    "03": [1.2935, 103.8580, "Suntec · Marina Centre"], "04": [1.2845, 103.8510, "Raffles Place"],
    "05": [1.2850, 103.8440, "Chinatown · Clarke Quay"], "06": [1.2800, 103.8480, "Telok Ayer · Cecil"],
    "07": [1.2760, 103.8450, "Tanjong Pagar · Anson"], "08": [1.2770, 103.8400, "Tanjong Pagar · Everton"],
    "09": [1.2690, 103.8190, "HarbourFront · Sentosa"], "10": [1.2750, 103.8150, "Telok Blangah"],
    "11": [1.2900, 103.7800, "Pasir Panjang · Kent Ridge"], "12": [1.3050, 103.7650, "West Coast · Clementi West"],
    "13": [1.3040, 103.7850, "Dover · Ghim Moh"], "14": [1.2960, 103.8020, "Queenstown · Commonwealth"],
    "15": [1.2850, 103.8190, "Bukit Merah · Redhill"], "16": [1.2830, 103.8300, "Tiong Bahru · Outram"],
    "17": [1.2930, 103.8500, "City Hall · High Street"], "18": [1.2990, 103.8560, "Bugis · Beach Road"],
    "19": [1.3020, 103.8600, "Kampong Glam · Golden Mile"], "20": [1.3070, 103.8510, "Little India · Farrer Park"],
    "21": [1.3120, 103.8600, "Jalan Besar · Lavender"], "22": [1.3010, 103.8410, "Dhoby Ghaut · Orchard"],
    "23": [1.3020, 103.8350, "Orchard · River Valley"], "24": [1.3040, 103.8250, "Tanglin · Orchard Boulevard"],
    "25": [1.3070, 103.8150, "Napier · Tanglin"], "26": [1.3150, 103.8000, "Bukit Timah · Holland"],
    "27": [1.3100, 103.7900, "Holland Village · Buona Vista"], "28": [1.3300, 103.8100, "Bukit Timah · Watten"],
    "29": [1.3250, 103.8350, "Novena · Thomson · Dunearn"], "30": [1.3200, 103.8430, "Novena · Thomson Road"],
    "31": [1.3330, 103.8500, "Toa Payoh"], "32": [1.3230, 103.8550, "Balestier · Whampoa"],
    "33": [1.3160, 103.8620, "Bendemeer · Kallang Bahru"], "34": [1.3330, 103.8700, "Potong Pasir · Woodsville"],
    "35": [1.3350, 103.8800, "Bartley · Upper Serangoon"], "36": [1.3260, 103.8870, "MacPherson"],
    "37": [1.3300, 103.8900, "Aljunied · Mattar"], "38": [1.3140, 103.8830, "Geylang"],
    "39": [1.3120, 103.8780, "Geylang · Kallang"], "40": [1.3230, 103.8950, "Paya Lebar · Ubi"],
    "41": [1.3290, 103.9050, "Eunos · Kaki Bukit"], "42": [1.3110, 103.9000, "Joo Chiat · Katong"],
    "43": [1.3040, 103.9050, "Katong · Marine Parade"], "44": [1.3030, 103.9100, "Marine Parade · Amber"],
    "45": [1.3150, 103.9250, "Siglap · Frankel"], "46": [1.3270, 103.9300, "Bedok North · Chai Chee"],
    "47": [1.3200, 103.9450, "Bedok South · Upper East Coast"], "48": [1.3250, 103.9550, "Bayshore · Simei"],
    "49": [1.3500, 103.9750, "Changi · Upper Changi"], "50": [1.3650, 103.9700, "Loyang · Changi"],
    "51": [1.3730, 103.9500, "Pasir Ris"], "52": [1.3530, 103.9450, "Tampines"],
    "53": [1.3650, 103.8850, "Hougang · Kovan"], "54": [1.3900, 103.8950, "Sengkang"],
    "55": [1.3550, 103.8700, "Serangoon · Serangoon Gardens"], "56": [1.3700, 103.8480, "Ang Mo Kio"],
    "57": [1.3510, 103.8450, "Bishan"], "58": [1.3380, 103.7800, "Upper Bukit Timah · Sixth Avenue"],
    "59": [1.3300, 103.7750, "Clementi Park · Ulu Pandan"], "60": [1.3330, 103.7420, "Jurong East"],
    "61": [1.3100, 103.7150, "Jurong Port · Jurong Industrial"], "62": [1.3200, 103.6900, "Pioneer · Jurong Island"],
    "63": [1.3200, 103.6500, "Tuas"], "64": [1.3450, 103.7050, "Jurong West · Boon Lay"],
    "65": [1.3490, 103.7500, "Bukit Batok"], "66": [1.3600, 103.7650, "Bukit Batok West · Hillview"],
    "67": [1.3790, 103.7700, "Bukit Panjang · Dairy Farm"], "68": [1.3850, 103.7450, "Choa Chu Kang"],
    "69": [1.3800, 103.7200, "Tengah · Lim Chu Kang"], "70": [1.3650, 103.7300, "Tengah"],
    "71": [1.4100, 103.7200, "Lim Chu Kang · Kranji farms"], "72": [1.4300, 103.7600, "Kranji · Woodlands West"],
    "73": [1.4380, 103.7880, "Woodlands"], "75": [1.4480, 103.8200, "Sembawang"],
    "76": [1.4280, 103.8380, "Yishun"], "77": [1.3850, 103.8300, "Upper Thomson · Lentor"],
    "78": [1.3950, 103.8200, "Springleaf · Yio Chu Kang"], "79": [1.3900, 103.8750, "Seletar"],
    "80": [1.3780, 103.8730, "Seletar Hills"], "81": [1.3570, 103.9880, "Changi Airport"],
    "82": [1.4050, 103.9050, "Punggol"],
  };

  // Ka'aba, Mecca and the reference point for Singapore
  const KAABA = { lat: 21.422487, lng: 39.826206 };
  const SG = { lat: 1.3521, lng: 103.8198 };
  const POI_SUBS = ["airport", "attraction", "hotel", "sports", "building", "quiet"];
  const SUB_ICON = Object.fromEntries(SUBS.map(s => [s[0], s[2]]));
  const SUB_NAME = Object.fromEntries(SUBS.map(s => [s[0], s[1]]));
  const BADGE = { official: "🟢 Official", known: "🟡 Known corner", quiet: "🔵 Quiet corner" };
  const WUDHU = { yes: "Wudhu area on site", nearby: "Wudhu at nearby toilet/tap", no: "No wudhu area – take wudhu before", unknown: "Wudhu: not confirmed" };

  const $ = s => document.querySelector(s);
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  let DATA = [], STATIONS = {};
  const state = { mode: "home", zone: null, sub: "all", q: "", near: null, inst: null };
  const instOf = p => (p.inst && INSTS.some(i => i[0] === p.inst)) ? p.inst : "OTHER";

  // projection for the stylised map (viewBox 400x240)
  const px = lng => (lng - 103.60) / 0.45 * 400;
  const py = lat => (1.48 - lat) / 0.28 * 240;

  const OUTLINE = "M14,135 L30,112 L60,92 L100,70 L135,48 L165,30 L195,20 L225,35 L250,50 L270,55 L300,70 L320,78 L350,70 L372,85 L378,108 L360,128 L330,140 L300,152 L265,160 L240,168 L222,175 L205,182 L185,180 L160,170 L130,165 L105,160 L80,158 L50,155 L25,150 Z";
  const ZPOLY = {
    W: "0,0 150,0 150,100 186,100 186,240 0,240",
    N: "150,0 282,0 282,131 186,131 186,100 150,100",
    E: "282,0 400,0 400,240 238,240 238,131 282,131",
    S: "186,131 238,131 238,240 186,240",
  };
  const ZLABEL = { W: [80, 135], N: [222, 70], E: [335, 120], S: [212, 223] };

  function drawMap() {
    const counts = countBy(DATA, p => p.zone);
    let s = `<defs><clipPath id="sg"><path d="${OUTLINE}"/><ellipse cx="203" cy="199" rx="16" ry="6"/></clipPath></defs>`;
    s += `<g clip-path="url(#sg)">`;
    for (const z of Object.keys(ZPOLY)) {
      s += `<polygon class="zone" data-z="${z}" tabindex="0" role="button" aria-label="${ZONES[z].name} zone" points="${ZPOLY[z]}" fill="${ZONES[z].hex}"/>`;
    }
    s += `</g><path class="outline" d="${OUTLINE}"/><ellipse class="outline" cx="203" cy="199" rx="16" ry="6"/>`;
    // dots (one per station cluster)
    const seen = new Set();
    for (const p of DATA) {
      const k = p.mrt; if (seen.has(k)) continue; seen.add(k);
      const st = STATIONS[k]; if (!st) continue;
      s += `<circle class="dot" cx="${px(st.lng).toFixed(1)}" cy="${py(st.lat).toFixed(1)}" r="2" fill="#0E3B36" opacity=".55"/>`;
    }
    for (const z of Object.keys(ZLABEL)) {
      const [x, y] = ZLABEL[z];
      s += `<text class="zlabel" x="${x}" y="${y}" text-anchor="middle">${ZONES[z].name}</text>`;
      s += `<text class="zcount" x="${x}" y="${y + 11}" text-anchor="middle">${counts[z] || 0} places</text>`;
    }
    s += `<text class="zcount" x="246" y="202" text-anchor="middle">Sentosa</text>`;
    if (state.pin) {
      const x = px(state.pin.lng).toFixed(1), y = py(state.pin.lat).toFixed(1);
      s += `<g class="pin" transform="translate(${x},${y})"><path d="M0 0C-5-7-7.5-10-7.5-13.5a7.5 7.5 0 0 1 15 0C7.5-10 5-7 0 0z"/><circle cy="-13.5" r="2.8"/>` +
           `<text class="pinTxt" y="-24" text-anchor="middle">${esc(state.pin.code)}</text></g>`;
    }
    const svg = $("#map");
    svg.innerHTML = s;
    svg.querySelectorAll(".zone").forEach(el => {
      const go = () => openZone(el.dataset.z);
      el.addEventListener("click", go);
      el.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
    });
  }

  // The 4 zones light up one at a time, every 1 s, going anti-clockwise round the map:
  // North (top) → West (left) → South (bottom) → East (right) → North …
  const BLINK = ["N", "W", "S", "E"];
  let blinkI = 0, blinkTmr = null;
  function startBlink() {
    if (blinkTmr || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const step = () => {
      if (document.hidden || $("#home").hidden) return;
      const z = BLINK[blinkI++ % BLINK.length];
      document.querySelectorAll("#map .zone").forEach(el => el.classList.toggle("lit", el.dataset.z === z));
    };
    step();
    blinkTmr = setInterval(step, 1000);
  }

  function countBy(arr, f) { return arr.reduce((a, x) => (a[f(x)] = (a[f(x)] || 0) + 1, a), {}); }

  function drawHome() {
    const c = countBy(DATA, p => p.sub);
    const total = DATA.length;
    const mus = DATA.filter(p => p.sub !== "mosque" && p.badge !== "quiet").length;
    const wudhu = DATA.filter(p => p.wudhu === "yes").length;
    $("#stats").innerHTML = [
      [total, "places"], [c.mosque || 0, "mosques"], [mus, "prayer rooms"], [wudhu, "with wudhu on site"],
    ].map(([n, l]) => `<span class="stat"><b>${n}</b> ${l}</span>`).join("");
    const zc = countBy(DATA, p => p.zone);
    $("#zoneCards").innerHTML = ["N", "S", "E", "W"].map(z =>
      `<button class="zcard" style="--zc:${ZONES[z].color}" data-z="${z}"><h3>${ZONES[z].name}</h3><p><b>${zc[z] || 0}</b> places</p><p>${ZONES[z].blurb}</p></button>`).join("");
    document.querySelectorAll(".zcard").forEach(b => b.onclick = () => openZone(b.dataset.z));
  }

  function show(viewOn) {
    $("#home").hidden = viewOn; $("#view").hidden = !viewOn;
    window.scrollTo({ top: 0, behavior: "instant" in window ? "instant" : "auto" });
  }

  function openZone(z) {
    state.mode = "zone"; state.zone = z; state.sub = "all"; state.q = ""; state.near = null;
    $("#search").value = "";
    history.replaceState(null, "", "#" + ZONES[z].name.toLowerCase());
    show(true); render();
  }

  function goHome() {
    state.mode = "home"; state.zone = null; state.near = null; state.q = ""; state.inst = null;
    $("#search").value = "";
    history.replaceState(null, "", location.pathname);
    show(false);
  }

  function openInst(code) {
    state.mode = "inst"; state.zone = null; state.near = null; state.q = ""; state.sub = "all"; state.inst = code || null;
    $("#search").value = "";
    history.replaceState(null, "", "#institutions");
    show(true); render();
  }
  function openPoi() {
    state.mode = "poi"; state.zone = null; state.near = null; state.q = ""; state.sub = "all";
    $("#search").value = "";
    history.replaceState(null, "", "#places-of-interest");
    show(true); render();
  }
  function openHosp() {
    state.mode = "hosp"; state.zone = null; state.near = null; state.q = ""; state.sub = "all";
    $("#search").value = "";
    history.replaceState(null, "", "#hospitals");
    show(true); render();
  }

  // ---- postal code search
  function lookupPostal(code) {
    const exact = DATA.filter(p => p.postal === code);
    if (exact.length) {
      const p = exact[0];
      return { lat: p.lat, lng: p.lng, code, label: `${p.area || p.name}`, zone: p.zone, exact: true };
    }
    const sec = POSTAL[code.slice(0, 2)];
    if (!sec) return null;
    const [lat, lng, label] = sec;
    // zone = zone of the nearest station to the sector centre
    let best = null, bd = 1e9;
    for (const [, st] of Object.entries(STATIONS)) { const d = dist({ lat, lng }, st); if (d < bd) { bd = d; best = st; } }
    return { lat, lng, code, label, zone: best ? best.zone : null, exact: false };
  }

  function postalSearch(e) {
    if (e) e.preventDefault();
    const code = $("#postal").value.replace(/\D/g, "");
    const msg = $("#postalMsg");
    if (code.length !== 6) { msg.textContent = "Please enter a 6-digit Singapore postal code, e.g. 560608."; return; }
    const loc = lookupPostal(code);
    if (!loc) { msg.textContent = `“${code}” doesn't look like a Singapore postal code (first 2 digits should be 01–82).`; return; }
    msg.textContent = "";
    state.near = loc; state.pin = loc;
    state.mode = "near"; state.zone = null; state.sub = "all"; state.q = ""; state.inst = null; $("#search").value = "";
    drawMap();
    history.replaceState(null, "", "#postal-" + code);
    show(true); render();
  }

  function baseSet() {
    let set = DATA;
    if (state.zone) set = set.filter(p => p.zone === state.zone);
    if (state.mode === "inst") set = set.filter(p => p.sub === "institution");
    if (state.mode === "poi") set = set.filter(p => POI_SUBS.includes(p.sub));
    if (state.mode === "hosp") set = set.filter(p => p.sub === "hospital");
    if (state.q) {
      const q = state.q.toLowerCase();
      set = set.filter(p => [p.name, p.area, p.mrt, p.address, p.where, SUB_NAME[p.sub]].join(" ").toLowerCase().includes(q));
    }
    if ($("#fWudhu").checked) set = set.filter(p => p.wudhu === "yes");
    if ($("#fSep").checked) set = set.filter(p => p.separate === "yes");
    const b = $("#fBadge").value; if (b) set = set.filter(p => p.badge === b);
    return set;
  }

  function render() {
    const z = state.zone;
    let title, sub;
    if (state.mode === "inst") return renderInst();
    if (state.mode === "poi") { title = "Places of Interest"; sub = "Airport, attractions, hotels & convention centres, sports places, famous buildings and quiet corners across Singapore."; }
    else if (state.mode === "hosp") { title = "Hospitals"; sub = "Prayer rooms in public and private hospitals. Many locations are not yet verified – ask the information counter, and please keep the space quiet for patients and families."; }
    else if (state.near) {
      const n = state.near;
      title = `Near ${esc(n.code)}`;
      sub = `📮 ${esc(n.label)}${n.zone ? ` · ${ZONES[n.zone].name} zone` : ""}. ` +
        (n.exact ? "Listed place at this postal code shown first; others sorted by distance." :
          "Sorted by straight-line distance from the postal sector – distances and walk times are approximate.");
    }
    else if (z) { title = ZONES[z].name; sub = ZONES[z].blurb; }
    else { title = "Search results"; sub = `“${esc(state.q)}” across Singapore`; }
    $("#viewTitle").textContent = title; $("#viewSub").innerHTML = sub;

    const set = baseSet();
    const cnt = countBy(set, p => p.sub);
    const stationsInSet = new Set(set.map(p => p.mrt)).size;
    $("#subChips").innerHTML = (state.near || state.mode === "hosp") ? "" : SUBS.map(([k, label, ic]) => {
      if (state.mode === "poi" && k === "station") return "";
      const n = k === "all" ? set.length : k === "station" ? stationsInSet : (cnt[k] || 0);
      if (k !== "all" && !n) return "";
      return `<button class="chip" role="tab" aria-selected="${state.sub === k}" data-k="${k}">${ic} ${label}<small>${n}</small></button>`;
    }).join("");
    document.querySelectorAll(".chip").forEach(b => b.onclick = () => { state.sub = b.dataset.k; render(); });

    const list = $("#list");
    if (state.sub === "station" && !state.near) { list.innerHTML = renderStations(set); bindJumps(); return; }

    let items = state.sub === "all" ? set : set.filter(p => p.sub === state.sub);
    if (state.near) {
      const c = state.near.code;
      items = set.map(p => ({ p, d: p.postal === c ? 0 : dist(state.near, p) })).sort((a, b) => a.d - b.d).slice(0, 20)
        .map(({ p, d }) => Object.assign({}, p, { _d: d, _same: p.postal === c }));
    } else if (state.mode === "hosp") {
      const zo = { S: 0, E: 1, N: 2, W: 3 };
      items = [...items].sort((a, b) => (zo[a.zone] - zo[b.zone]) || a.name.localeCompare(b.name));
    } else {
      const order = { mosque: 0, mall: 1, airport: 2, attraction: 3, building: 4, hotel: 5, institution: 6, hospital: 7, sports: 8, quiet: 9 };
      items = [...items].sort((a, b) => (order[a.sub] - order[b.sub]) || a.name.localeCompare(b.name));
    }
    list.innerHTML = items.length ? items.map(card).join("") : `<p class="empty">No places match these filters yet. Know one? Tap “＋ Add a spot”.</p>`;
  }

  function renderInst() {
    $("#viewTitle").textContent = "Institutions";
    $("#viewSub").innerHTML = "Tap a campus to see its prayer spaces. Many campus spaces are student-maintained – bring your own mat and telekung, and respect the space.";
    $("#subChips").innerHTML = "";
    const set = baseSet();
    const by = {}; set.forEach(p => (by[instOf(p)] = by[instOf(p)] || []).push(p));
    const grid = `<div class="schools">${INSTS.filter(i => by[i[0]]).map(([c, n, col]) =>
      `<button class="school" aria-expanded="${state.inst === c}" data-c="${c}" title="${esc(n)}"><span class="mono" style="--mc:${col}">${c === "OTHER" ? "✚" : c}</span><small>${esc(c === "OTHER" ? "Others" : n.replace("Singapore ", "S'pore "))}</small><span class="n">${by[c].length}</span></button>`).join("")}</div>`;
    let body = "";
    if (state.inst && by[state.inst]) {
      const [c, n, col] = INSTS.find(i => i[0] === state.inst);
      const items = by[c].sort((a, b) => (a.badge === "official" ? 0 : 1) - (b.badge === "official" ? 0 : 1) || a.name.localeCompare(b.name));
      body = `<div class="instHead" id="instHead"><span class="mono" style="--mc:${col}">${c === "OTHER" ? "✚" : c}</span><div><h3>${esc(n)}</h3><p class="muted">${items.length} prayer space${items.length > 1 ? "s" : ""}</p></div></div><div class="list">${items.map(card).join("")}</div>`;
    } else body = `<p class="empty">Choose a campus above.</p>`;
    $("#list").innerHTML = grid + body;
    document.querySelectorAll(".school").forEach(b => b.onclick = () => {
      state.inst = state.inst === b.dataset.c ? null : b.dataset.c; renderInst();
      const h = document.getElementById("instHead"); if (h) h.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  }

  function renderStations(set) {
    const by = {};
    set.forEach(p => (by[p.mrt] = by[p.mrt] || []).push(p));
    const names = Object.keys(by).sort();
    if (!names.length) return `<p class="empty">No stations for these filters.</p>`;
    return names.map(st => {
      const ps = by[st].sort((a, b) => (a.walk ?? 99) - (b.walk ?? 99)).slice(0, 5);
      const zc = ZONES[(STATIONS[st] || {}).zone || ps[0].zone].color;
      return `<div class="station" style="--zc:${zc}"><h4>🚇 ${esc(st)}</h4><ol>${ps.map(p =>
        `<li><a data-id="${p.id}">${SUB_ICON[p.sub]} ${esc(p.name)}</a> — ${p.walk != null ? `~${p.walk} min walk` : esc(p.access || "bus/car")}${p.wudhu === "yes" ? " · wudhu ✓" : ""}</li>`).join("")}</ol></div>`;
    }).join("");
  }

  function bindJumps() {
    document.querySelectorAll(".station a[data-id]").forEach(a => a.onclick = () => {
      const p = DATA.find(x => x.id === a.dataset.id);
      state.sub = p.sub; render();
      const el = document.getElementById(p.id);
      if (el) { el.scrollIntoView({ behavior: "smooth", block: "center" }); el.classList.add("hl"); }
    });
  }

  function card(p) {
    const q = encodeURIComponent(`${p.name}, ${p.address}`);
    const maps = `https://www.google.com/maps/search/?api=1&query=${q}`;
    const walkDir = `https://www.google.com/maps/dir/?api=1&destination=${q}&travelmode=walking`;
    const rep = mailto(`Musollah update: ${p.name}`, `Place: ${p.name} (${p.id})\nWhat changed (moved / closed / new details):\n\n`);
    const walk = p._same ? `At this postal code`
      : p._d != null
      ? (p._d < 1 ? `Under 1 km from ${esc(state.near.code)} (approx.)`
        : `~${p._d.toFixed(1)} km from ${esc(state.near.code)}${p._d <= 3 ? ` · ~${Math.round(p._d * 1300 / 80)} min walk (est.)` : ""}`)
      : p.walk != null ? `~${p.walk} min walk from ${esc(p.mrt)} (est.)` : `Nearest: ${esc(p.mrt)}`;
    return `<article class="card" id="${p.id}" style="--zc:${ZONES[p.zone].color}">
      <h4>${SUB_ICON[p.sub]} ${esc(p.name)}</h4>
      <div class="meta"><span class="pill ${p.badge}">${BADGE[p.badge]}</span><span class="pill">${SUB_NAME[p.sub]}</span>${p.area ? `<span class="pill">${esc(p.area)}</span>` : ""}${state.zone ? "" : `<span class="pill">${ZONES[p.zone].name}</span>`}</div>
      ${p.where ? `<div class="row"><span class="ic">📸</span><span><b>Where to find it:</b> ${esc(p.where)}</span></div>` : ""}
      <div class="row"><span class="ic">💧</span><span>${WUDHU[p.wudhu]}${p.wudhuNote ? ` — ${esc(p.wudhuNote)}` : ""}</span></div>
      ${p.separate !== "unknown" ? `<div class="row"><span class="ic">🚻</span><span>${p.separate === "yes" ? "Separate areas for men and women" : "Shared space"}</span></div>` : ""}
      ${p.items ? `<div class="row"><span class="ic">🧺</span><span>${esc(p.items)}</span></div>` : ""}
      <div class="row"><span class="ic">🚶</span><span>${walk}${p.access ? ` · ${esc(p.access)}` : ""}</span></div>
      ${p.hours ? `<div class="row"><span class="ic">🕰️</span><span>${esc(p.hours)}</span></div>` : ""}
      <div class="row addr"><span class="ic">📍</span><span>${esc(p.address)}</span></div>
      ${p.notes ? `<div class="note ${p.badge === "quiet" ? "quiet" : ""}">${esc(p.notes)}</div>` : ""}
      ${p.badge !== "official" && p.sub !== "hospital" && !/obstruct|walkways/i.test(p.notes || "") ? `<div class="note quiet">Not a designated prayer place – please respect the space and don't obstruct others.</div>` : ""}
      <div class="actions"><a class="go" href="${walkDir}" target="_blank" rel="noopener">Walk there</a><a href="${maps}" target="_blank" rel="noopener">Map & photos</a><a href="${rep}">Report change</a></div>
    </article>`;
  }

  function dist(a, p) { // km, haversine
    const R = 6371, t = Math.PI / 180;
    const dLat = (p.lat - a.lat) * t, dLng = (p.lng - a.lng) * t;
    const h = Math.sin(dLat / 2) ** 2 + Math.cos(a.lat * t) * Math.cos(p.lat * t) * Math.sin(dLng / 2) ** 2;
    return 2 * R * Math.asin(Math.sqrt(h));
  }
  const fmtKm = d => d < 1 ? `${Math.round(d * 1000)} m` : `${d.toFixed(1)} km`;
  const mailto = (subject, body) => `mailto:${ADMIN}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;

  // ---- Ka'aba distance and Qibla bearing (great circle) from central Singapore
  function bearing(a, b) {
    const t = Math.PI / 180, dL = (b.lng - a.lng) * t;
    const y = Math.sin(dL) * Math.cos(b.lat * t);
    const x = Math.cos(a.lat * t) * Math.sin(b.lat * t) - Math.sin(a.lat * t) * Math.cos(b.lat * t) * Math.cos(dL);
    return (Math.atan2(y, x) / t + 360) % 360;
  }
  const COMPASS = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"];
  const COMPASS_LONG = { N: "north", E: "east", S: "south", W: "west" };
  const longDir = c => c.split("").map(ch => COMPASS_LONG[ch]).join("-");
  function drawKaaba() {
    const km = dist(SG, KAABA), deg = bearing(SG, KAABA);
    const c = COMPASS[Math.round(deg / 22.5) % 16];
    $("#kKm").textContent = `${Math.round(km).toLocaleString("en-SG")} km`;
    $("#kDir").textContent = `Qibla ${Math.round(deg)}° ${c}`;
    $("#qNeedle").setAttribute("transform", `rotate(${deg.toFixed(1)} 20 20)`);
    $("#kaaba").setAttribute("aria-label", `Ka'aba in Mecca is about ${Math.round(km)} kilometres away. Qibla direction ${Math.round(deg)} degrees, ${longDir(c)}.`);
    $("#qiblaFoot").innerHTML = `<strong>Qibla from Singapore:</strong> about ${Math.round(deg)}° (${longDir(c)}) · Ka‘aba is ~${Math.round(km).toLocaleString("en-SG")} km away (great-circle distance).`;
  }

  function bind() {
    $("#homeBtn").onclick = goHome;
    $("#homeBtn").onkeydown = e => { if (e.key === "Enter") goHome(); };
    $("#backBtn").onclick = goHome;
    $("#postalForm").addEventListener("submit", postalSearch);
    $("#postal").addEventListener("input", e => { e.target.value = e.target.value.replace(/\D/g, "").slice(0, 6); $("#postalMsg").textContent = ""; });
    $("#instBtn").onclick = () => openInst();
    $("#poiBtn").onclick = openPoi;
    $("#hospBtn").onclick = openHosp;
    ["fWudhu", "fSep", "fBadge"].forEach(id => $("#" + id).onchange = render);
    let tmr;
    $("#search").oninput = e => {
      clearTimeout(tmr);
      tmr = setTimeout(() => {
        state.q = e.target.value.trim(); state.near = null; state.zone = null; state.mode = "search";
        if (!state.q) { show(false); return; }
        state.sub = "all"; show(true); render();
        $("#search").focus();
      }, 180);
    };
    // the search box lives on the home view; mirror it into the list view
    const dlg = $("#suggest");
    $("#suggestBtn").onclick = () => dlg.showModal ? dlg.showModal() : alert(`Email ${ADMIN} with the place details.`);
    $("#suggestForm").addEventListener("submit", e => {
      if (e.submitter && e.submitter.value === "send") {
        const f = new FormData(e.target);
        const body = `Place: ${f.get("name")}\nZone: ${f.get("zone")}\nType: ${f.get("type")}\nWhere (level/landmark/direction): ${f.get("where")}\nWudhu: ${f.get("wudhu")}\n\n(Attach a photo if you have one.)`;
        location.href = mailto(`Musollah – new spot: ${f.get("name")}`, body);
      }
    });
  }

  function routeFromHash() {
    const h = location.hash.slice(1).toLowerCase();
    if (h === "institutions") return openInst();
    if (h === "places-of-interest") return openPoi();
    if (h === "hospitals") return openHosp();
    const m = h.match(/^postal-(\d{6})$/);
    if (m) { $("#postal").value = m[1]; return postalSearch(); }
    const z = Object.keys(ZONES).find(k => ZONES[k].name.toLowerCase() === h);
    if (z) openZone(z);
  }

  fetch("data/places.json").then(r => r.json()).then(d => {
    DATA = d.places; STATIONS = d.stations;
    drawMap(); drawHome(); bind(); routeFromHash(); startBlink();
    addEventListener("hashchange", routeFromHash);
  }).catch(() => { $("#stats").innerHTML = `<span class="stat">Couldn't load the list. Please refresh.</span>`; });
  drawKaaba();
})();
