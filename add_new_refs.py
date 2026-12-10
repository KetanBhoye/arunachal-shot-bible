"""10 Dec: add 5 new reference reels (from the group chat) into the day-by-day timeline, with Part 1 reminders,
plus a 'how to read this' box, a per-day 'at a glance' list and a heading for every place.
Run once: python3 add_new_refs.py  (edits public/index.html and offline.json in place; refuses to run twice)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "public", "index.html")
s = open(P).read()
assert "NEWREFS_V1" not in s, "already applied"
k = s.find("DATA", 13280); j = s.find("=", k) + 1
while s[j] == " ": j += 1
data, end = json.JSONDecoder().raw_decode(s, j)
S = data["shots"]

D = [f"Day {i} · {d}" for i, d in enumerate(
    ["Fri 11 Dec", "Sat 12 Dec", "Sun 13 Dec", "Mon 14 Dec", "Tue 15 Dec", "Wed 16 Dec", "Thu 17 Dec", "Fri 18 Dec", "Sat 19 Dec"])]


def saved(day, spot, code, user, title, what, where, who, how, text, g):
    return {"code": code, "grp": "new", "title": title, "what": what, "where": where, "who": who, "how": how,
            "text": text, "g": g, "spot": spot, "kind": "saved", "day": day, "user": user, "reels": []}


def remind(day, spot, code, title, text):
    return {"kind": "remind", "day": day, "spot": spot, "code": code, "title": title, "text": text, "main": None}


NEW_SAVED = [
    saved(D[0], "Pune airport", "DZ6n8ZsMaXc", "charming_g_j", "“I'm going for a morning walk” / “The walk:”",
          "Your feet walking down the aerobridge, then the glass opens up on the plane at the gate.",
          "Day 0 Pune airport, boarding 6E-623", "Solo",
          "Phone pointing straight down at your shoes, 1x, 4K 30, walk at normal pace for 6 s. Keep walking and slowly tilt up to the aerobridge glass and the plane. "
          "If it's bus boarding, film the walk across the tarmac to the plane steps instead (only where staff allow phones out).",
          "“I'm going for a morning walk” · The walk:",
          {"cam": "pov", "h": "low", "move": "povwalk", "n": 1, "lens": "1x", "rig": "hand", "env": "airport",
           "steps": [[0, "Phone pointing down at your shoes"], [0.2, "Walk at normal pace, 6 s"], [0.6, "Tilt up slowly: glass, then the plane"]],
           "text": "the walk:"}),
    saved(D[3], "Sela Pass gate", "Dgut1uqSHpd", "fizaalaiq", "“The only transition I need”: city road → snow road",
          "Car window on a city road with a bus ahead, then hard cut to the same window on the snowy road climbing to Sela, then the hairpins below.",
          "Part 1 Day 0 cab to Pune airport → Part 2 Day 3 the climb to Sela", "Solo, from the car",
          "Part 2: back seat, window down, phone just inside the window line at 1x, 4K 30. Film 4 s of snow walls and peaks as the car climbs, "
          "then lean out (only when the car is stopped) for the hairpins below. Cut on a bump or a sharp turn so the jump feels natural.",
          "the only transition I need",
          {"cam": "front", "h": "eye", "move": "matchcut", "n": 1, "lens": "1x", "rig": "hand", "envA": "road", "envB": "snowpass",
           "steps": [[0, "Pune cab: window, city traffic, bus ahead"], [0.45, "CUT on a bump"], [0.5, "Sela climb: same window, snow walls"], [0.8, "Car stopped: the hairpins below"]],
           "text": "the only transition I need"}),
    saved(D[4], "PT Tso Lake", "DgkdqLWoVzQ", "aj_eet07", "Village road handshake → frozen lake",
          "Two friends meet on a plain dusty road and shake hands; the cut lands them in jackets on the frozen lake, then walking and arms out.",
          "Part 1 Day 1 roadside in Assam → Part 2 Day 4 PT Tso", "You + 1 friend",
          "Friend or tripod at 1x, chest height, both of you side-on to the lens. Part 1: walk in from both sides, handshake, freeze. "
          "Part 2: same framing, same handshake by the frozen lake, then both turn and walk off with backpacks; end with one wide 0.5x, arms out.",
          "no text",
          {"cam": "front", "h": "eye", "move": "matchcut", "n": 2, "lens": "1x", "rig": "tall", "envA": "road", "envB": "frozenlake",
           "steps": [[0, "Assam roadside: walk in from both sides"], [0.3, "Handshake, freeze"], [0.48, "CUT on the handshake"], [0.52, "PT Tso: same handshake, same spots"], [0.75, "Turn and walk off; arms-out wide"]]}),
    saved(D[4], "Y-Junction snowfields", "DUaYoBbgccN", "shina.z__", "Busy terminal selfie walk → backs to the snow",
          "Front-camera walk waving through a crowd, then 3 friends from behind in different coloured jackets facing the snow, then one person tiny on a ridge in the clouds.",
          "Part 1 Day 0 Pune airport → Part 2 Day 4 Y-Junction / Bum La road", "3 boys (or all 5)",
          "Part 2: tripod at eye height behind you at 1x. Stand in a row with your backs to it, each in a different colour jacket. Hold 3 s. "
          "Then one person walks 30 m out onto a high spot; film at 0.5x so they're tiny against the clouds. Cloudy is fine; it suits this one.",
          "no text",
          {"cam": "behind", "h": "eye", "move": "matchcut", "n": 3, "lens": "1x", "rig": "tall", "envA": "airport", "envB": "snowfield",
           "steps": [[0, "Pune airport: front-camera walk, everyone waves"], [0.45, "CUT"], [0.5, "Snow: 3 backs to the lens, different colours"], [0.8, "One of you tiny on a ridge, 0.5x"]]}),
    saved(D[5], "Giant Buddha", "DguuazdCIrq", "rishabhh_soniii", "“Ruko, ye transition dekh ke jao”",
          "Two of you indoors in vests/tees, dancing toward the lens; swipe cut to the same two in jackets at a railing with snow peaks, handshake, then turn to the view.",
          "Part 1 at home or the Guwahati room → Part 2 Day 5 Giant Buddha railing (or Mandala Top on Day 2)", "You + 1",
          "Part 2: phone at chest height, 0.5x, both of you facing the lens with the peaks behind. Start with a hand swipe across the lens (the cut point), "
          "then shake hands and both turn to face the mountains. Sunny morning is best: blue sky + snow peaks.",
          "Ruko · Ye transition dekh ke jao",
          {"cam": "front", "h": "eye", "move": "matchcut", "n": 2, "lens": "0.5x", "rig": "tall", "envA": "room", "envB": "buddha",
           "steps": [[0, "Room: vests, groove toward the lens"], [0.42, "Hand swipe across the lens = CUT"], [0.5, "Railing: jackets, peaks behind"], [0.7, "Handshake, then both turn to the view"]],
           "text": "ruko, ye transition dekh ke jao"}),
]

NEW_REMIND = [
    remind(D[0], "Home + cab to Pune airport (today)", "DguuazdCIrq", "“Ruko, ye transition dekh ke jao”",
           "you + the friend who'll be in Part 2, indoors in vests/tees, grooving toward the lens, end with a hand swipe over the lens. "
           "Payal said do it at home now; if your partner isn't with you, do it in the Guwahati room tonight."),
    remind(D[0], "Home + cab to Pune airport (today)", "Dgut1uqSHpd", "“The only transition I need”: city road → snow road",
           "in the cab to the airport: phone at the window, 1x, 4 s of city traffic with a bus or rickshaw ahead."),
    remind(D[0], "Pune airport", "DUaYoBbgccN", "Busy terminal selfie walk → backs to the snow",
           "front camera, walking through the terminal crowd, all 3 waving at the lens, 4 s."),
    remind(D[1], "Car, plains → hills", "DgkdqLWoVzQ", "Village road handshake → frozen lake",
           "at a quiet roadside stop in Assam: you + 1 walk in from both sides and shake hands, side-on to the lens."),
]


def last_index(day, spot):
    idx = [i for i, x in enumerate(S) if x["day"] == day and x["spot"] == spot]
    assert idx, (day, spot)
    return idx[-1]


def first_index(day, spot):
    idx = [i for i, x in enumerate(S) if x["day"] == day and x["spot"] == spot]
    return idx[0] if idx else None


for n in NEW_SAVED:
    S.insert(last_index(n["day"], n["spot"]) + 1, n)

for r in NEW_REMIND:
    f = first_index(r["day"], r["spot"])
    if f is None:  # new place: very top of that day
        f = next(i for i, x in enumerate(S) if x["day"] == r["day"])
        # keep same-spot reminders together, in list order
        while S[f]["spot"] == r["spot"]: f += 1
    S.insert(f, r)

# re-point every reminder at its main card (indexes moved)
pos = {x["code"]: i for i, x in enumerate(S) if x.get("kind") == "saved"}
for x in S:
    if x.get("kind") == "remind": x["main"] = pos[x["code"]]

s = s[:j] + json.dumps(data, ensure_ascii=False) + s[end:]

# ---------- reading guide + per-day "at a glance" + place headings ----------
CSS = """
/* NEWREFS_V1 */
.howto{background:var(--chip);border-radius:12px;padding:10px 14px;margin:10px 0 4px;font-size:13.5px}
.howto summary{font-weight:700;color:var(--navy);cursor:pointer}
.howto ol{margin:8px 0 2px;padding-left:20px}.howto li{margin:4px 0}
.key{display:inline-block;padding:0 6px;border-radius:5px;font-size:12px;font-weight:700}
.key.k1{background:#fff;border:1px solid var(--line)}.key.k2{background:color-mix(in srgb,var(--mustard) 35%,#fff)}.key.k3{border:1px dashed var(--muted)}
.glance{border:1px solid var(--line);border-radius:12px;padding:8px 12px;margin:6px 0 12px;font-size:13px;background:var(--paper)}
.glance b.gt{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin-bottom:4px}
.glance ol{margin:0;padding-left:18px}.glance li{margin:3px 0}.glance a{color:var(--ink);text-decoration:none}
.glance a b{color:var(--navy)}.glance .p1{color:var(--rust);font-weight:600}
.spoth{font-size:15px;color:var(--rust);margin:18px 2px 8px;scroll-margin-top:120px;letter-spacing:.01em}
</style>"""
s = s.replace("</style>\n\n</head>", CSS + "\n\n</head>", 1)
assert "NEWREFS_V1" in s

HOWTO = """<details class="howto" open><summary>How to read this (30 seconds)</summary><ol>
<li><b>Tap today's day</b> in the chips above. Each day starts with what to <b>wear</b> and a numbered <b>today at a glance</b>: every place in driving order and what you shoot there.</li>
<li>Scroll the day top to bottom. A <b>📍 place heading</b> marks each stop. Everything under it is shot <b>at that place</b>.</li>
<li>Under each place, in this order: <span class="key k3">dashed grey</span> = <b>Part 1 of a transition</b> to shoot here (the second half is later; tap to see it). <span class="key k1">white card</span> = a planned shot: what to shoot, the 3D setup, <b>Do this</b>, then <i>Watch the reference reel</i>. <span class="key k2">yellow card</span> = one of <b>your saved reels</b>: the reel plays inside the card, with <b>Where / Who</b> and <b>How</b> to copy it.</li>
<li>Tick <b>Shot it</b> as you go. On a weak network, tap <b>Download for offline</b> on hotel Wi-Fi first.</li></ol></details>"""
old_sub = '<div class="stats" id="stats"></div>'
assert old_sub in s
s = s.replace(old_sub, old_sub + "\n  " + HOWTO, 1)

old_loop_head = """  if(s.day!==cur){ cur=s.day; days.push(s.day); html+=`<h2 class="dayh" id="day${days.length-1}">${esc(s.day)}</h2>`; if(DATA.outfits&&DATA.outfits[s.day]) html+=`<p class="outfit"><b>Wear:</b> ${esc(DATA.outfits[s.day])}</p>`; idx=0; }"""
new_loop_head = """  if(s.day!==cur){ cur=s.day; curSpot=null; days.push(s.day); html+=`<h2 class="dayh" id="day${days.length-1}">${esc(s.day)}</h2>`; if(DATA.outfits&&DATA.outfits[s.day]) html+=`<p class="outfit"><b>Wear:</b> ${esc(DATA.outfits[s.day])}</p>`; idx=0; html+=glance(s.day,days.length-1); }
  if(s.spot!==curSpot){ curSpot=s.spot; html+=`<h3 class="spoth" id="${spotId(s.day,s.spot)}">📍 ${esc(s.spot)}${s.time&&!s.kind?` · ${esc(s.time)}`:""}</h3>`; }"""
assert old_loop_head in s
s = s.replace(old_loop_head, new_loop_head, 1)

old_decl = 'let days=[], html="", cur=null, idx=0;'
new_decl = '''let days=[], html="", cur=null, idx=0, curSpot=null;
function spotId(d,sp){ return "sp-"+(d+"-"+sp).replace(/[^a-z0-9]+/gi,"-").toLowerCase(); }
function glance(day,di){ const spots=[]; S.forEach(x=>{ if(x.day!==day) return; let e=spots.find(o=>o.spot===x.spot); if(!e){ e={spot:x.spot,time:"",items:[],p1:[]}; spots.push(e); }
    if(!e.time&&x.time&&!x.kind) e.time=x.time;
    if(x.kind==="remind") e.p1.push(x.title); else e.items.push(x.kind==="saved"?"★ "+x.title:x.shot); });
  return `<div class="glance"><b class="gt">Today at a glance · ${spots.length} places</b><ol>${spots.map(o=>`<li><a href="#${spotId(day,o.spot)}"><b>${esc(o.spot)}</b>${o.time?` <span class="time">${esc(o.time)}</span>`:""}: ${esc(o.items.map(t=>t.split(/[;,.(]/)[0].trim()).join(" · "))}${o.p1.length?` <span class="p1">+ Part 1: ${esc(o.p1.join(" · "))}</span>`:""}</a></li>`).join("")}</ol></div>`; }'''
assert old_decl in s
s = s.replace(old_decl, new_decl, 1)

old_route = 'if(h.startsWith("day")||h.startsWith("shot")){'
assert old_route in s
s = s.replace(old_route, 'if(h.startsWith("day")||h.startsWith("shot")||h.startsWith("sp-")){', 1)

open(P, "w").write(s)

# ---------- offline list + cache version ----------
OJ = os.path.join(HERE, "public", "offline.json")
o = json.load(open(OJ)); have = {f["path"] for f in o["files"]}
for n in NEW_SAVED:
    for ext in ("jpg", "mp4"):
        pth = f"refs/{n['code']}.{ext}"
        if pth not in have:
            o["files"].append({"path": pth, "size": os.path.getsize(os.path.join(HERE, "public", pth))})
json.dump(o, open(OJ, "w"))
print("ok", len(S), "entries")
