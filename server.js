// Static server for the Arunachal shot bible: basic auth, range requests (iPhone video), gzip for text, long cache for media.
const http = require("http"), fs = require("fs"), path = require("path"), zlib = require("zlib");
const ROOT = path.join(__dirname, "public");
const USER = process.env.SITE_USER || "trip";
const PASS = process.env.SITE_PASS || "";
const TYPES = { ".html":"text/html; charset=utf-8", ".mp4":"video/mp4", ".jpg":"image/jpeg", ".png":"image/png", ".css":"text/css", ".js":"text/javascript; charset=utf-8", ".json":"application/json", ".webmanifest":"application/manifest+json" };
const expected = "Basic " + Buffer.from(USER + ":" + PASS).toString("base64");

http.createServer((req, res) => {
  if (PASS && req.headers.authorization !== expected) {
    res.writeHead(401, { "WWW-Authenticate": 'Basic realm="Arunachal Shot Bible"' });
    return res.end("Login needed");
  }
  let p = decodeURIComponent(req.url.split("?")[0]);
  if (p === "/" ) p = "/index.html";
  const file = path.normalize(path.join(ROOT, p));
  if (!file.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
  fs.stat(file, (err, st) => {
    if (err || !st.isFile()) { res.writeHead(404); return res.end("Not found"); }
    const ext = path.extname(file), type = TYPES[ext] || "application/octet-stream";
    const cache = (ext === ".html" || ext === ".json" || ext === ".webmanifest" || p === "/sw.js") ? "no-cache" : "public, max-age=604800, immutable";
    const range = req.headers.range;
    if (range && ext === ".mp4") {
      const [s, e] = range.replace(/bytes=/, "").split("-");
      const start = parseInt(s, 10) || 0, end = e ? Math.min(parseInt(e, 10), st.size - 1) : Math.min(start + 2_000_000, st.size - 1);
      res.writeHead(206, { "Content-Range": `bytes ${start}-${end}/${st.size}`, "Accept-Ranges": "bytes", "Content-Length": end - start + 1, "Content-Type": type, "Cache-Control": cache });
      return fs.createReadStream(file, { start, end }).pipe(res);
    }
    if ((ext === ".html" || ext === ".js") && /gzip/.test(req.headers["accept-encoding"] || "")) {
      res.writeHead(200, { "Content-Type": type, "Content-Encoding": "gzip", "Cache-Control": cache, "Vary": "Accept-Encoding" });
      return fs.createReadStream(file).pipe(zlib.createGzip()).pipe(res);
    }
    res.writeHead(200, { "Content-Type": type, "Content-Length": st.size, "Accept-Ranges": "bytes", "Cache-Control": cache });
    fs.createReadStream(file).pipe(res);
  });
}).listen(process.env.PORT || 8080, () => console.log("up on", process.env.PORT || 8080));
