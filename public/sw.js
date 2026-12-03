// Offline support for the shot bible.
// - The page and its scripts: network first, cached copy when offline.
// - Reference reels and posters: cache first. Videos answer Range requests from the cache, which iPhone needs to play them.
// - "Download for offline" (a message from the page) fetches every file in offline.json into the cache, reporting progress.
const CACHE = "bible-v1";
const SHELL = ["./", "index.html", "vendor/three.min.js", "manifest.webmanifest", "icon-180.png", "icon-512.png", "offline.json"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

async function rangeFrom(cached, range) {
  const buf = await cached.arrayBuffer(), size = buf.byteLength;
  const m = /bytes=(\d*)-(\d*)/.exec(range) || [];
  let start = m[1] ? +m[1] : 0, end = m[2] ? +m[2] : size - 1;
  if (!m[1] && m[2]) { start = size - +m[2]; end = size - 1; }
  end = Math.min(end, size - 1);
  return new Response(buf.slice(start, end + 1), { status: 206, headers: {
    "Content-Type": cached.headers.get("Content-Type") || "video/mp4",
    "Content-Range": `bytes ${start}-${end}/${size}`, "Content-Length": String(end - start + 1), "Accept-Ranges": "bytes" } });
}

self.addEventListener("fetch", e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== "GET") return;
  // Google Fonts: cache first
  if (/fonts\.(googleapis|gstatic)\.com$/.test(url.hostname)) {
    e.respondWith(caches.open(CACHE).then(async c => (await c.match(req)) || fetch(req).then(r => { c.put(req, r.clone()); return r; }).catch(() => new Response("", { status: 504 }))));
    return;
  }
  if (url.origin !== location.origin) return;
  const isMedia = /\.(mp4|jpg|png)$/.test(url.pathname);
  if (isMedia) {
    e.respondWith((async () => {
      const c = await caches.open(CACHE);
      const hit = await c.match(url.pathname.replace(/^\//, ""), { ignoreSearch: true }) || await c.match(req, { ignoreSearch: true });
      const range = req.headers.get("range");
      if (hit) return range ? rangeFrom(hit, range) : hit;
      return fetch(req);
    })());
    return;
  }
  // page, scripts, json: network first, fall back to cache
  e.respondWith((async () => {
    const c = await caches.open(CACHE);
    try {
      const r = await fetch(req);
      if (r.ok) c.put(req, r.clone());
      return r;
    } catch (err) {
      return (await c.match(req, { ignoreSearch: true })) || (await c.match("index.html")) || new Response("Offline", { status: 503 });
    }
  })());
});

let running = false;
async function post(msg) { (await self.clients.matchAll({ includeUncontrolled: true })).forEach(cl => cl.postMessage(msg)); }
async function downloadAll() {
  if (running) return; running = true;
  try {
    const c = await caches.open(CACHE);
    const list = await (await fetch("offline.json", { cache: "no-store" })).json();
    const total = list.files.reduce((a, f) => a + f.size, 0);
    let done = 0, i = 0, failed = 0;
    // skip what is already cached
    const todo = [];
    for (const f of list.files) { if (await c.match(f.path)) done += f.size; else todo.push(f); }
    await post({ type: "progress", done, total });
    async function worker() {
      while (i < todo.length) {
        const f = todo[i++];
        for (let attempt = 0; attempt < 3; attempt++) {
          try {
            const r = await fetch(f.path, { cache: "no-store" });
            if (!r.ok) throw new Error(r.status);
            await c.put(f.path, r);
            done += f.size; await post({ type: "progress", done, total });
            break;
          } catch (err) { if (attempt === 2) failed++; }
        }
      }
    }
    await Promise.all([worker(), worker(), worker()]);
    await post({ type: "finished", done, total, failed });
  } catch (err) {
    await post({ type: "error", message: String(err) });
  }
  running = false;
}
self.addEventListener("message", e => { if (e.data === "download") downloadAll(); if (e.data === "status") statusCheck(); });
async function statusCheck() {
  const c = await caches.open(CACHE);
  try {
    const list = await (await c.match("offline.json") || await fetch("offline.json")).json();
    let have = 0; for (const f of list.files) if (await c.match(f.path)) have += f.size;
    const total = list.files.reduce((a, f) => a + f.size, 0);
    await post({ type: "status", done: have, total });
  } catch (err) { await post({ type: "status", done: 0, total: 1 }); }
}
