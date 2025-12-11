// Definimos un nombre de caché.
const CACHE_NAME = 'pwa-docker-practica-7-v1';

// Lista de recursos (App Shell) a cachear proactivamente.
const urlsToCache = [
  '/',
  'index.html',
  'style.css',
  'app.js',
  'manifest.json',
  'imagenes/icon-192.png',
    'imagenes/icon-512.png'
];

self.addEventListener('install', event => {
  console.log('SW: Evento install');
  event.waitUntil(
    caches.open(CACHE_NAME) // Abre (o crea) el caché
      .then(cache => {
        console.log('SW: Cache abierto. Cacheando el App Shell...');
        return cache.addAll(urlsToCache);
      })
      .then(() => {
        self.skipWaiting(); 
      })
  );
});

self.addEventListener('activate', event => {
  console.log('SW: Evento activate. Limpiando cachés antiguos...');
  
  const cacheWhitelist = [CACHE_NAME]; 
  
  event.waitUntil(
    caches.keys().then(cacheNames => {
      return Promise.all(
        cacheNames.map(cacheName => {
          if (cacheWhitelist.indexOf(cacheName) === -1) {
            console.log('SW: Borrando caché antiguo:', cacheName);
            return caches.delete(cacheName);
          }
        })
      );
    })
  );
});

self.addEventListener('fetch', event => {
  console.log('SW: Interceptando fetch para:', event.request.url);
  
  event.respondWith(
    caches.match(event.request)
      .then(response => {
        
        if (response) {
          console.log('SW: Sirviendo desde caché:', event.request.url);
          return response;
        }
        
        console.log('SW: Recurso no encontrado en caché. Solicitando a la red:', event.request.url);
        return fetch(event.request);
      })
  );
});

