"""Fill the itinerary gaps in the shot bible, add each day's outfit, keep everything in itinerary order.
Run once: python3 add_gaps.py  (edits public/index.html in place; refuses to run twice)."""
import json, re, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public", "index.html")
s = open(P).read()
assert "GAPS_V1" not in s, "already applied"
k = s.find("DATA", 13280); j = s.find("=", k) + 1
while s[j] == " ": j += 1
data, end = json.JSONDecoder().raw_decode(s, j)
shots = data["shots"]

D0, D1, D2, D3, D4, D5, D6, D7, D8 = [f"Day {i} · {d}" for i, d in enumerate(
    ["Fri 11 Dec", "Sat 12 Dec", "Sun 13 Dec", "Mon 14 Dec", "Tue 15 Dec", "Wed 16 Dec", "Thu 17 Dec", "Fri 18 Dec", "Sat 19 Dec"])]

def shot(day, spot, time, reels, what, angle, lens, mode, ratio, rig, demo, alts, cam, h, move, n, grig, text):
    return {"day": day, "spot": spot, "time": time, "reels": reels, "shot": what, "angle": angle, "lens": lens, "mode": mode,
            "ratio": ratio, "rig": rig, "demo": demo, "alts": alts,
            "g": {"cam": cam, "h": h, "move": move, "n": n, "lens": lens.split()[0], "rig": grig, "text": text}}

# (insert after this spot on this day; None = end of the day)
NEW = [
 (D0, "Guwahati arrivals", [
  shot(D0, "Kamakhya, outer complex", "13:00–14:00", ["R1", "R5"], "Red-and-gold temple spires with the crowd and flags, then you walking the steps",
       "Low from the steps looking up at the spire", "0.5x", "4K 30", "9:16", "Handheld",
       "Outer complex only, never inside the sanctum. Low wide of the spire, then a friend films you climbing 5 steps away from the lens.",
       "Version: city view over the Brahmaputra from Nilachal Hill, 3x, no people.", "behind", "low", "walkaway", 1, "hand", "day 0. guwahati."),
 ]),
 (D0, "Brahmaputra riverfront", [
  shot(D0, "Assamese thali dinner", "20:00", ["R9", "R3"], "Thali top-down, then 3 hands reaching in at once",
       "Straight down over the plate", "1x", "4K 30", "9:16", "Handheld over the table",
       "Phone flat above the thali for 3 s, then everyone grabs a different katori on the count of 3. Keep the reactions.",
       "Version: 'rating Assamese food with zero context' faces, one by one.", "top", "high", "food", 3, "hand", "first night in the northeast"),
 ]),
 (D1, "Bhalukpong border gate", [
  shot(D1, "Kameng river gorge", "13:00–14:00", ["R5", "R9"], "Car window: the Kameng river far below the road, then a chai stop by the river",
       "From the back seat through the open window", "0.5x", "4K 60", "9:16", "Handheld",
       "Window down, lens just outside the frame of the window, film 10 s of the gorge. At the chai stop: kulhad in hand, river behind, 3x.",
       "Version: road time-lapse on the dash through the first hairpins.", "window", "eye", "window", 1, "hand", "plains are over."),
  shot(D1, "Bomdila, passing through", "16:00", ["R5", "R8"], "First prayer flags across the road, first jacket goes on",
       "Front of the vehicle, flags above the road", "0.5x", "4K 30", "9:16", "Dash / mini tripod",
       "Mini tripod on the dash as the car passes under flags. At the stop: put the coat on in one move, facing the lens (the R8 layering start).",
       "Version: Bomdila monastery roofs at dusk from the road, 3x.", "dash", "eye", "layers", 1, "mini", "first prayer flags."),
 ]),
 (D2, "Mandala Top", [
  shot(D2, "Dirang Dzong village", "15:30–16:30", ["R5", "R6"], "Stone houses and wooden balconies of the old fort village, you walking the lane",
       "Down the lane, low, the dzong walls framing you", "1x", "4K 24", "9:16 + 16:9", "5.7 ft tripod",
       "Ask before filming any house or person. Tripod at the end of the lane, walk away slowly, look up at a balcony.",
       "Version: hot springs steam close-up, if they're open.", "behind", "low", "walkaway", 1, "tall", "a 500-year-old village"),
  shot(D2, "Dirang, Hotel Tara evening", "19:00", ["R9", "R3"], "All 5 under blankets, phones on 1% charging from one power bank",
       "High, looking down at the bed", "0.5x", "4K 30", "9:16", "Mini tripod on a shelf",
       "Set it high on a shelf, everyone fights for the one power bank cable. That's the R3 'phone dies first' scene.",
       "Version: the outfit plan for Sela laid out on the bed, top-down.", "top", "high", "sit", 5, "mini", "one power bank. 5 phones."),
 ]),
 (D3, "Nuranang (Jang) falls", [
  shot(D3, "Tawang arrival, town lights", "18:00–18:30", ["R5", "R1"], "First view of Tawang lit up on the hillside, the coordinates payoff",
       "From the roadside railing above the town", "3x", "4K 24 (Night mode for stills)", "9:16", "5.7 ft tripod",
       "Tripod on the railing side, 10 s of the town lights, then you step into the frame and stand still. On-screen text pays off the recap teaser.",
       "Version: the same frame as a 3 s still for the 'remember these coordinates?' reel.", "behind", "eye", "walkinstop", 1, "tall", "27.58°N · 91.86°E. found it."),
 ]),
 (D5, "Tawang Monastery", [
  shot(D5, "Urgelling Monastery", "11:00", ["R10"], "Small quiet monastery: prayer wheel row, one slow walk",
       "Side-on along the prayer wheels", "1x", "4K 24", "9:16", "Handheld",
       "Walk the row turning each wheel, phone at hip height, slow steps. No people's faces without asking.",
       "Version: close-up of your hand spinning one wheel, 1080p 120 slow-mo.", "side", "eye", "wheel", 1, "hand", "birthplace of the 6th dalai lama"),
 ]),
 (D5, "Giant Buddha", [
  shot(D5, "Tawang War Memorial", "16:30", ["R5"], "Respectful wide: the memorial stupa with the mountains behind, no people",
       "Wide from the steps", "0.5x", "4K 24", "9:16 + 16:9", "Handheld",
       "Slow pan left to right, no posing here. Keep it quiet; use it as a 2 s respectful beat in the montage.",
       "Version: names on the wall, 3x, slow tilt.", "front", "eye", "pan", 0, "hand", "1962. never forget."),
 ]),
 (D5, None, [
  shot(D5, "Backup: snow you missed", "flexible", ["R2", "R11"], "Only if Sela or Bum La was cloudy or closed: redo the first-snow reaction and the group throw",
       "Same as the Day 3/4 cards", "0.5x", "4K 60", "9:16", "A friend films",
       "Day 5 is the only flexible day. If the snow shots failed, ask the driver for the nearest snow on the Sela road and redo R2 and R11 here.",
       "Version: if everything worked, use the time for Mago valley (only if the road and permit are confirmed).", "front", "eye", "throw", 5, "friend", "take 2."),
 ]),
 (D6, "Sela, second chance", [
  shot(D6, "Dirang and Bomdila descent", "14:30–16:00 golden", ["R5", "R8"], "Golden-hour hero on the descent, then the Bomdila monastery viewpoint",
       "Behind you at the roadside, valley below", "3x", "4K 24", "9:16 + 16:9", "5.7 ft tripod",
       "Best light of the trip. One walk-in-and-stop at a roadside viewpoint, then the monastery roofs and valley from Bomdila at sunset.",
       "Version: take off one layer here for R8 (−10°C → back down).", "behind", "low", "walkinstop", 1, "tall", "last golden hour in the mountains"),
 ]),
 (D7, "Descent → plains", [
  shot(D7, "Bhalukpong dhaba chai", "12:00–13:00", ["R9", "R8"], "Chai at the dhaba, layers coming off one by one, hoodie to tee",
       "Front, waist height, vehicle behind", "1x", "4K 30", "9:16", "Mini tripod on the bonnet",
       "Mini tripod on the bonnet, each of you takes off one layer and throws it in the boot. End in tees with chai.",
       "Version: all 5 asleep in the car after the stop, 0.5x from the front seat.", "front", "eye", "layers", 5, "mini", "−10°C to 28°C in one day"),
  shot(D7, "Tea gardens, back in Assam", "15:00", ["R5", "R1"], "Window shot as the tea gardens come back, the mountains gone",
       "Lens flat on the window", "0.5x", "4K 60", "9:16", "Handheld",
       "Lens on the glass, 8 s of tea bushes rushing past. It mirrors the Day 1 window shot for the before/after.",
       "Version: the rear window with the hills shrinking behind, 3x.", "window", "eye", "window", 1, "hand", "and just like that."),
 ]),
 (D8, None, [
  shot(D8, "Pobitora rhino safari or Umananda ferry", "07:00–10:00", ["R5", "R9"], "Rhino through the jeep frame, or the ferry to Umananda island",
       "From the jeep, over the driver's shoulder", "3x", "4K 30", "9:16", "Handheld",
       "Pobitora: 3x through the jeep frame, keep the jeep edge in shot for scale. Ferry: you at the rail, river and island behind.",
       "Version: Deepor Beel birds at 3x if you skip the safari.", "front", "eye", "standsmall", 1, "hand", "last stop: a rhino."),
  shot(D8, "Brahmaputra riverfront, final sunset", "16:15–16:40", ["R1"], "The 5 of you walking away along the river, matching Day 0",
       "Low from behind, the same framing as Day 0", "0.5x", "4K 30", "9:16", "Mini tripod on the ground",
       "Match the Day 0 airport walk exactly: mini tripod low, all 5 walk away in step. This is the '5 came back' ending frame.",
       "Version: group hug turn to the camera at the end.", "behind", "low", "walkaway", 5, "mini", "5 came back."),
 ]),
]

def day_idx(day): return [i for i, x in enumerate(shots) if x["day"] == day]
for day, after, items in NEW:
    idx = day_idx(day)
    if after is None:
        pos = idx[-1] + 1
    else:
        same = [i for i in idx if shots[i]["spot"] == after]
        assert same, (day, after)
        pos = same[-1] + 1
    for k2, it in enumerate(items): shots.insert(pos + k2, it)
# airport card on Day 8 should stay last
for x in [x for x in shots if x["day"] == D8 and x["spot"].startswith("Airport")]:
    shots.remove(x); last = max(i for i, y in enumerate(shots) if y["day"] == D8); shots.insert(last + 1, x)
# re-link the "Part 1 here" reminder cards to their saved card's new index
for x in shots:
    if x.get("kind") == "remind":
        x["main"] = next(i for i, y in enumerate(shots) if y.get("kind") == "saved" and y.get("code") == x["code"])

data["outfits"] = {
    D0: "White crew-neck tee · black cargos · white sneakers · olive bomber open, collar up · black sunglasses (bomber off for the sunset)",
    D1: "Plaid shacket open over a white tee · blue jeans · Quechua shoes · navy coat in the evening",
    D2: "Brown half-zip · navy coat open · black cargos · mustard beanie · Quechua",
    D3: "Thermals · maroon polo, collar out · slate fleece · navy coat open · cargos · beanie, gloves, buff, sunglasses",
    D4: "All layers: thermals, slate fleece, brown half-zip, coat zipped · black track pants · rented gumboots · beanie (your only colour on the snow)",
    D5: "Thermal · black turtleneck · brown corduroy shacket open · navy coat · blue jeans. Stand against white walls or gold, not maroon",
    D6: "Thermals · burnt-orange fleece · navy coat open · cargos · beanie, gloves, buff: the hero-shot colours",
    D7: "Black tee · brown shacket open · navy track pants · Quechua",
    D8: "White shirt, sleeves rolled · cream trousers · white sneakers · silver watch · olive bomber at the airport (grey jeans for the dusty safari)",
}
new_json = json.dumps(data, ensure_ascii=False)
s = s[:j] + new_json + s[end:]

# backdrops for the new places (checked before the generic rules)
s = s.replace("SPOTENV = [[/Pune airport",
    "SPOTENV = [[/Kamakhya|thali|War Memorial/i, 'market'], [/Kameng|Umananda|final sunset|Pobitora/i, 'riverdusk'], [/Tawang arrival/i, 'ridge'], [/Hotel Tara|Urgelling|Bomdila/i, 'monastery'], [/dhaba|Tea gardens/i, 'road'], [/Backup: snow/i, 'snowpass'], [/Pune airport", 1)
# outfit line under each day header
old = 'html+=`<h2 class="dayh" id="day${days.length-1}">${esc(s.day)}</h2>`;'
assert old in s
s = s.replace(old, old + ' if(DATA.outfits&&DATA.outfits[s.day]) html+=`<p class="outfit"><b>Wear:</b> ${esc(DATA.outfits[s.day])}</p>`;', 1)
s = s.replace("</style>", ".outfit{margin:-4px 0 14px;padding:10px 12px;border-radius:10px;background:rgba(226,160,60,.12);border:1px solid rgba(226,160,60,.35);font-size:13px;line-height:1.45}.outfit b{color:#e2a03c}\n/* GAPS_V1 */</style>", 1)
open(P, "w").write(s)
print("shots now", len(shots))
