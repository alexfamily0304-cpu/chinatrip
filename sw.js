// 인터넷이 되면 늘 새 내용을 받고, 끊기면 마지막에 본 내용을 연다
const C = 'trip-1';
self.addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(['./', 'icon-192.png'])).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x.startsWith('trip-') && x != C).map(x => caches.delete(x)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method != 'GET' || u.origin != location.origin) return;
  const key = /\/(index\.html)?$/.test(u.pathname) ? './' : e.request, pic = /\/img\//.test(u.pathname);
  const net = () => fetch(e.request).then(r => {
    if (r.ok) { const k = r.clone(); e.waitUntil(caches.open(C).then(c => c.put(key, k))); }
    return r;
  });
  const old = () => caches.open(C).then(c => c.match(key));
  e.respondWith(pic ? old().then(r => r || net()) : net().catch(async x => (await old()) || Promise.reject(x)));
});
