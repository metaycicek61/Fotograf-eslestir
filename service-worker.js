/* 17Ara-s215: KALDIRMA SÜRÜMÜ. Bu service-worker artık kullanılmıyor (hiçbir sayfa kaydetmiyor).
   Telefonda eski kaydı kalan tarayıcı güncelleme kontrolünde bu dosyayı alır: eski önbellekleri siler ve kendini kaldırır.
   İstekleri ÖNBELLEKTEN VERMEZ (fetch işleyicisi yok → her şey sunucudan). */
self.addEventListener("install",()=>self.skipWaiting());
self.addEventListener("activate",event=>{
  event.waitUntil((async()=>{
    const names=await caches.keys();
    await Promise.all(names.filter(n=>n.startsWith("fotograf-eslestir-")).map(n=>caches.delete(n)));
    await self.registration.unregister();
  })());
});
