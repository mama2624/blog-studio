/* 비서실 서비스 워커 — 홈 화면에 앱으로 붙이기 위한 최소 구성.
   캐시하지 않고 그대로 통과시킨다: 매일 갱신되는 화면이라 옛 화면이 남으면 안 된다. */
self.addEventListener("install", function () {
  self.skipWaiting();
});

self.addEventListener("activate", function (event) {
  event.waitUntil(self.clients.claim());
});

self.addEventListener("fetch", function (event) {
  if (event.request.method !== "GET") return;
  event.respondWith(fetch(event.request));
});
