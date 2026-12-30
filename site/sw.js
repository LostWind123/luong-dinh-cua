const V = '6af7f4a086';       // tools/build.py replaces this with a hash of the site
const SHELL = ['./', 'app.css', 'app.js', 'fonts/serif.woff2', 'fonts/title.woff2', 'data/meta.json'];
addEventListener('install', e => e.waitUntil(caches.open(V).then(c => c.addAll(SHELL.map(u => new Request(u, { cache: 'reload' })))).then(() => skipWaiting())));
addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => clients.claim())));
// everything already read stays available offline; a new version gets a new cache
addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(caches.open(V).then(async c => {
    const hit = await c.match(e.request, { ignoreSearch: true }); if (hit) return hit;
    const r = await fetch(e.request); if (r.status === 200) c.put(e.request, r.clone()); return r;
  }));
});
