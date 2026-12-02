// Service worker: caches every guide so the site works offline after the first visit.
const CACHE = 'guides-cc48a5de40';
const ASSETS = ["./", "c.en.html", "c.html", "cpp.en.html", "cpp.html", "csharp.en.html", "csharp.html", "css.en.html", "css.html", "diagrams.en.html", "diagrams.html", "git.en.html", "git.html", "html.en.html", "html.html", "index.en.html", "index.html", "java.en.html", "java.html", "javascript.en.html", "javascript.html", "linux.en.html", "linux.html", "php.en.html", "php.html", "python.en.html", "python.html", "sql.en.html", "sql.html", "typescript.en.html", "typescript.html", "manifest.webmanifest", "icon-192.png", "icon-512.png", "icon-maskable-512.png"];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(hit => {
    const net = fetch(e.request).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); }
      return res;
    }).catch(() => hit);
    return hit || net;
  }));
});
self.addEventListener('message', e => { if (e.data === 'version') e.source.postMessage({ version: CACHE, count: ASSETS.length }); });
