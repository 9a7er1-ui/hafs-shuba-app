/* إيقاف مؤقت: هذا الملف يلغي أي عامل خدمة سابق ويمسح ذاكرته حتى نتأكد من سبب الصفحة البيضاء. */
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{
  try{for(const k of await caches.keys())await caches.delete(k)}catch(x){}
  try{await self.registration.unregister()}catch(x){}
  try{const cs=await self.clients.matchAll({type:'window'});cs.forEach(c=>c.navigate(c.url))}catch(x){}
})()));
