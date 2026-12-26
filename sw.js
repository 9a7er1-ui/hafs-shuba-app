/* رِواء — العمل بدون إنترنت
   • قبل الضغط على «تحميل التطبيق» لا يحفظ شيئًا ولا يغيّر أي سلوك: كل الطلبات تمرّ للشبكة كما هي.
   • بعد التحميل (ملفات في الذاكرة riwaa-offline-v1) تُقدَّم الملفات من الجهاز، وتتحدّث في الخلفية إن وُجد إنترنت.
   • الصفحة نفسها (index/new.html): الشبكة أولًا (لتصلك آخر تعديلاتنا فورًا) ثم الجهاز عند انقطاع الإنترنت. */
const OFF='riwaa-offline-v1',RT='riwaa-fonts-v1';
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
const ok=r=>r&&(r.ok||r.type==='opaque');
async function fromOff(req){const c=await caches.open(OFF);return c.match(req,{ignoreSearch:true})}
async function pageFirst(req){
  const u=new URL(req.url);
  let key=req;
  if(u.pathname.endsWith('/'))key=new Request(new URL('index.html',u).href);
  try{
    const r=await Promise.race([fetch(req),new Promise((_,j)=>setTimeout(()=>j('t'),4000))]);
    if(ok(r)){const c=await caches.open(OFF);if(await c.match(key,{ignoreSearch:true}))c.put(key,r.clone())}
    return r;
  }catch(e){
    const m=await fromOff(key)||await fromOff(new Request(new URL('index.html',u).href));
    if(m)return m;
    return fetch(req);
  }
}
async function revalidate(req){
  const m=await fromOff(req);
  if(m && new URL(req.url).pathname.endsWith('/diffs.json') && new URL(req.url).searchParams.has('v')){
    const c=await caches.open(OFF),exact=await c.match(req);
    if(exact)return exact;
    try{const fresh=await fetch(req);if(fresh.ok){await c.put(req,fresh.clone());return fresh}}catch(e){}
    return m;
  }
  if(!m)return fetch(req);
  fetch(req).then(async r=>{if(r&&r.ok){const c=await caches.open(OFF);c.put(req,r.clone())}}).catch(()=>{});
  return m;
}
async function runtimeFonts(req){
  const c=await caches.open(RT),m=await c.match(req);
  const net=fetch(req).then(r=>{if(ok(r))c.put(req,r.clone());return r}).catch(()=>m);
  return m||net;
}
self.addEventListener('fetch',e=>{
  const req=e.request;if(req.method!=='GET')return;
  const u=new URL(req.url);
  if(u.origin===location.origin){
    const page=req.mode==='navigate'||/\.html?$/.test(u.pathname)||u.pathname.endsWith('/');
    e.respondWith(page?pageFirst(req):revalidate(req));
  }else if(/(^|\.)(fonts\.googleapis\.com|fonts\.gstatic\.com)$/.test(u.hostname)){
    e.respondWith(runtimeFonts(req));
  }
});
