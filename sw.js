/* 北海道 · 2026 冬 — v14 service worker (v7 UI restored; network-first)
   navigation & index.html: network-first (2.5s timeout) -> cache
   static assets: stale-while-revalidate
*/
const CACHE = 'trip-dec2026-v19';
const SHELL = [
  './', './index.html', './manifest.webmanifest',
  './assets/img/hero_app.jpg',
  './assets/img/d1_station.jpg', './assets/img/d2_otaru.jpg', './assets/img/d3_clock.jpg',
  './assets/img/d4_winter.jpg', './assets/img/d5_jal.jpg',
  './assets/icon-192.png', './assets/icon-512.png', './assets/apple-touch-icon.png'
];
self.addEventListener('install', function(event){
  event.waitUntil(
    caches.open(CACHE).then(function(c){ return c.addAll(SHELL); }).then(function(){ return self.skipWaiting(); })
  );
});
self.addEventListener('activate', function(event){
  event.waitUntil(
    caches.keys().then(function(keys){
      return Promise.all(keys.filter(function(k){ return k !== CACHE; }).map(function(k){ return caches.delete(k); }));
    }).then(function(){ return self.clients.claim(); })
  );
});
function isNavigation(req, url){
  return req.mode === 'navigate' || url.pathname.endsWith('/') || url.pathname.endsWith('/index.html');
}
function networkFirst(req){
  return new Promise(function(resolve){
    var settled = false;
    function finish(res){
      if(settled || !res) return false;
      settled = true;
      clearTimeout(timer);
      resolve(res);
      return true;
    }
    function fallback(){
      return caches.match(req, {ignoreSearch: true}).then(function(hit){
        return hit || caches.match('./index.html');
      }).then(function(res){ finish(res); });
    }
    var timer = setTimeout(fallback, 2500);
    fetch(new Request(req, {cache: 'no-store'})).then(function(res){
      if(res && res.status === 200){
        var copy = res.clone();
        caches.open(CACHE).then(function(c){ c.put(req, copy); });
      }
      finish(res);
    }).catch(function(){
      if(!settled) fallback();
    });
  });
}
function staleWhileRevalidate(req){
  return caches.match(req, {ignoreSearch: true}).then(function(cached){
    var network = fetch(req).then(function(res){
      if(res && res.status === 200 && res.type === 'basic'){
        var copy = res.clone();
        caches.open(CACHE).then(function(c){ c.put(req, copy); });
      }
      return res;
    }).catch(function(){ return null; });
    if(cached) return cached;
    return network.then(function(res){ return res || caches.match('./index.html'); });
  });
}
self.addEventListener('fetch', function(event){
  var req = event.request;
  if (req.method !== 'GET') return;
  var url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  if (isNavigation(req, url)) {
    event.respondWith(networkFirst(req));
  } else {
    event.respondWith(staleWhileRevalidate(req));
  }
});