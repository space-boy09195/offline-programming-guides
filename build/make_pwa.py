"""Writes the PWA files (icons, manifest, service worker) into the output folder."""
import glob, hashlib, json, os
from PIL import Image, ImageDraw, ImageFont

def icon(path, size, maskable=False):
    img = Image.new("RGB", (size, size), (11, 16, 32))
    d = ImageDraw.Draw(img)
    pad = int(size * (0.18 if maskable else 0.08))
    # gradient-ish rounded card
    for i in range(size - 2 * pad):
        t = i / max(1, size - 2 * pad)
        col = (int(14 + 40 * t), int(116 - 30 * t), int(194 + 30 * t))
        d.line([(pad, pad + i), (size - pad, pad + i)], fill=col)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle([pad, pad, size - pad, size - pad], radius=int(size * 0.16), fill=255)
    bg = Image.new("RGB", (size, size), (11, 16, 32))
    img = Image.composite(img, bg, mask)
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype("/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf", int(size * 0.34))
    text = "</>"
    w = d.textlength(text, font=font)
    d.text(((size - w) / 2, size * 0.30), text, font=font, fill=(240, 250, 255))
    img.save(path)

def build(out):
    icon(os.path.join(out, "icon-192.png"), 192)
    icon(os.path.join(out, "icon-512.png"), 512)
    icon(os.path.join(out, "icon-maskable-512.png"), 512, maskable=True)
    manifest = {
        "name": "Offline Programming Guides",
        "short_name": "Code Guides",
        "description": "Offline guides for HTML, CSS, Python, SQL, JavaScript, PHP, Java, C#, C, C++, Linux, Git and diagrams.",
        "start_url": "./index.html",
        "scope": "./",
        "display": "standalone",
        "background_color": "#0b1020",
        "theme_color": "#0b1020",
        "icons": [
            {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
            {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
    }
    json.dump(manifest, open(os.path.join(out, "manifest.webmanifest"), "w"), indent=2)
    files = sorted(os.path.basename(f) for f in glob.glob(os.path.join(out, "*.html")))
    assets = files + ["manifest.webmanifest", "icon-192.png", "icon-512.png", "icon-maskable-512.png"]
    h = hashlib.sha1()
    for f in assets:
        h.update(open(os.path.join(out, f), "rb").read())
    version = h.hexdigest()[:10]
    sw = f"""// Service worker: caches every guide so the site works offline after the first visit.
const CACHE = 'guides-{version}';
const ASSETS = {json.dumps(['./'] + assets)};
self.addEventListener('install', e => {{
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
}});
self.addEventListener('activate', e => {{
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
}});
self.addEventListener('fetch', e => {{
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(caches.match(e.request, {{ ignoreSearch: true }}).then(hit => {{
    const net = fetch(e.request).then(res => {{
      if (res.ok) {{ const copy = res.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); }}
      return res;
    }}).catch(() => hit);
    return hit || net;
  }}));
}});
self.addEventListener('message', e => {{ if (e.data === 'version') e.source.postMessage({{ version: CACHE, count: ASSETS.length }}); }});
"""
    open(os.path.join(out, "sw.js"), "w").write(sw)
    return version

if __name__ == "__main__":
    import sys
    print(build(sys.argv[1] if len(sys.argv) > 1 else ".."))
