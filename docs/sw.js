/* akademik-ayna Service Worker v6.0
 * Precache listesi kullanilmaz; yalnizca ziyaret edilen ayni-origin GET kaynaklari onbelleklenir.
 */
"use strict";

const CACHE_NAME = "akademik-ayna-v6";
const OFFLINE_URL = "./offline.html";

self.addEventListener("install", (event) => {
  event.waitUntil(self.skipWaiting());
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      try {
        const keys = await caches.keys();
        await Promise.all(
          keys
            .filter((key) => key !== CACHE_NAME)
            .map((key) => caches.delete(key))
        );
      } catch (_err) {
        // Onbellek temizligi basarisiz olursa sessizce devam et.
      }
      await self.clients.claim();
    })()
  );
});

function isCacheableResponse(response) {
  return Boolean(response && response.ok && response.type === "basic");
}

function buildInlineOfflineFallback() {
  const html =
    '<!DOCTYPE html><html lang="tr"><head><meta charset="UTF-8">' +
    '<meta name="viewport" content="width=device-width,initial-scale=1">' +
    '<title>Çevrimdışı — akademik-ayna</title></head>' +
    '<body style="font-family:system-ui,sans-serif;background:#0F172A;color:#F8FAFC;margin:0;padding:40px 20px;text-align:center">' +
    '<h1 style="margin:0 0 12px">Şu anda çevrimdışısınız</h1>' +
    '<p style="color:#CBD5E1;max-width:46ch;margin:0 auto 20px">Bağlantı kurulduğunda bu sayfayı yenileyebilir veya önbelleğe alınmış portal sayfalarına dönebilirsiniz.</p>' +
    '<a href="./index.html" style="color:#5EEAD4;font-weight:700">Ana Sayfaya Dön</a>' +
    "</body></html>";
  return new Response(html, {
    status: 503,
    headers: { "Content-Type": "text/html; charset=utf-8" }
  });
}

async function handleNavigationRequest(request) {
  const cache = await caches.open(CACHE_NAME);
  try {
    const networkResponse = await fetch(request);
    if (isCacheableResponse(networkResponse)) {
      cache.put(request, networkResponse.clone()).catch(() => undefined);
    }
    return networkResponse;
  } catch (_err) {
    const cachedPage = await cache.match(request);
    if (cachedPage) return cachedPage;

    const offlinePage = await cache.match(OFFLINE_URL);
    if (offlinePage) return offlinePage;

    return buildInlineOfflineFallback();
  }
}

async function handleStaticAssetRequest(request) {
  const cache = await caches.open(CACHE_NAME);
  const cachedResponse = await cache.match(request);

  const fetchPromise = fetch(request)
    .then((networkResponse) => {
      if (isCacheableResponse(networkResponse)) {
        cache.put(request, networkResponse.clone()).catch(() => undefined);
      }
      return networkResponse;
    })
    .catch(() => undefined);

  if (cachedResponse) {
    return cachedResponse;
  }

  const networkResponse = await fetchPromise;
  if (networkResponse) {
    return networkResponse;
  }

  return new Response("Çevrimdışı: kaynak önbellekte bulunamadı.", {
    status: 503,
    headers: { "Content-Type": "text/plain; charset=utf-8" }
  });
}

self.addEventListener("fetch", (event) => {
  const request = event.request;
  if (request.method !== "GET") return;

  let url;
  try {
    url = new URL(request.url);
  } catch (_err) {
    return;
  }

  // Yalnizca ayni origin HTTP(S) isteklerini isle
  if (url.origin !== self.location.origin) return;
  if (url.protocol !== "https:" && url.protocol !== "http:") return;

  if (request.mode === "navigate") {
    event.respondWith(handleNavigationRequest(request));
    return;
  }

  event.respondWith(handleStaticAssetRequest(request));
});
