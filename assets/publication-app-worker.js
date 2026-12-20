'use strict';
const scope=new URL(self.registration.scope),prefix='publication-'+scope.pathname.split('/')[1],core=prefix+'-core-v4',saved=prefix+'-saved-v1';
const own=p=>new URL(p,scope).href;
const coreUrls=['','index.html','app-library.html','offline.html','manifest.webmanifest','app-icon-192.png','app-icon-512.png','feed.xml','article-index.json','/assets/publication-app.js','/assets/publication-app.css','/assets/publication-share.js','/assets/publication-share.css','/assets/three-sites.css','/assets/legacy-layout.css','/assets/design/network.css',scope.pathname.startsWith('/bijnan-parishad/')?'magazine.css':'editorial.css'].map(own);
const inScope=u=>u.origin===scope.origin&&u.pathname.startsWith(scope.pathname)&&!u.pathname.includes('/admin/');
const normalize=u=>{const v=new URL(u);v.hash='';const lang=v.searchParams.get('lang');v.search='';if(lang==='en'||lang==='bn')v.searchParams.set('lang',lang);return v.href};
self.addEventListener('install',e=>e.waitUntil((async()=>{const c=await caches.open(core);await c.addAll(coreUrls);await self.skipWaiting()})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith(prefix+'-core-')&&k!==core)await caches.delete(k);await self.clients.claim()})()));
self.addEventListener('fetch',e=>{
 const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==scope.origin)return;
 if(r.mode==='navigate'){if(!inScope(u))return;e.respondWith((async()=>{const key=normalize(u),s=await caches.open(saved),c=await caches.open(core);try{const response=await fetch(r);if(response.ok&&response.type==='basic'){if(await s.match(key))await s.put(key,response.clone());else if(coreUrls.includes(key))await c.put(key,response.clone());}return response;}catch{return await s.match(key)||await c.match(key)||await c.match(own('offline.html'))||Response.error();}})());return;}
 if(!inScope(u)&&!u.pathname.startsWith('/assets/'))return;
 e.respondWith((async()=>{const c=await caches.open(core),s=await caches.open(saved);try{const response=await fetch(r);if(response.ok&&response.type==='basic'&&coreUrls.includes(u.origin+u.pathname))await c.put(u.origin+u.pathname,response.clone());return response;}catch{return await s.match(r)||await c.match(r,{ignoreSearch:true})||Response.error();}})());
});
self.addEventListener('message',e=>{const port=e.ports[0];if(!port)return;const d=e.data||{};e.waitUntil((async()=>{try{const u=new URL(d.url,scope);if(!inScope(u)||!u.pathname.endsWith('.html')||/\/(?:index|offline|app-library)\.html$/.test(u.pathname))throw Error('Invalid article');const key=normalize(u),c=await caches.open(saved);
 if(d.type==='has'){port.postMessage({ok:true,saved:!!(await c.match(key))});return;}
 if(d.type==='remove'){await c.delete(key);port.postMessage({ok:true});return;}
 if(d.type!=='save')throw Error('Unknown action');
 const r=await fetch(key,{cache:'reload'});if(!r.ok||!r.headers.get('content-type')?.includes('text/html'))throw Error('Article unavailable');await c.put(key,r);
 let missing=0;for(const a of (Array.isArray(d.assets)?d.assets:[]).slice(0,45)){try{const v=new URL(a,scope);if(v.origin!==scope.origin||(!inScope(v)&&!v.pathname.startsWith('/assets/'))||v.pathname.includes('/admin/'))continue;const res=await fetch(v.href);if(!res.ok||res.type!=='basic')throw Error();const bytes=await res.clone().arrayBuffer();if(bytes.byteLength>3*1024*1024){missing++;continue;}await c.put(v.href,res);}catch{missing++;}}
 port.postMessage({ok:true,missing});
 }catch(err){port.postMessage({ok:false,error:String(err.message||err)})}})());});