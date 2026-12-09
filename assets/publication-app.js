(()=>{'use strict';
if(window.__publicationApp)return;window.__publicationApp=true;
const path=location.pathname,site=path.startsWith('/east-bengal-renaissance/')?'east-bengal-renaissance':path.startsWith('/bijnan-parishad/')?'bijnan-parishad':'';
if(!site||path.includes('/admin/'))return;
const base='/'+site+'/',bn=(document.documentElement.lang||'').startsWith('bn'),t=(b,e)=>bn?b:e,storage='publication-reading-list:'+site;
const isHome=path===base||path===base+'index.html',isLibrary=path===base+'app-library.html',isOffline=path===base+'offline.html';
function headLink(rel,href,type){if(document.querySelector('link[rel="'+rel+'"][href="'+href+'"]'))return;const a=document.createElement('link');a.rel=rel;a.href=href;if(type)a.type=type;document.head.append(a);}
if(!document.querySelector('link[rel="manifest"]'))headLink('manifest',base+'manifest.webmanifest');headLink('apple-touch-icon',base+'app-icon-192.png');headLink('alternate',base+'feed.xml','application/rss+xml');headLink('stylesheet','/assets/publication-app.css');
let promptEvent=null,regPromise=null;
window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();promptEvent=e;});
window.addEventListener('appinstalled',()=>{promptEvent=null;document.querySelectorAll('.pub-install').forEach(x=>x.hidden=true)});
function registration(){if(!('serviceWorker'in navigator))return Promise.reject(Error('Service worker unsupported'));return regPromise||(regPromise=navigator.serviceWorker.register(base+'sw.js',{scope:base}));}
function workerMessage(type,url,assets=[]){return registration().then(()=>navigator.serviceWorker.ready).then(reg=>new Promise((resolve,reject)=>{const w=reg.active;if(!w||!reg.scope.endsWith(base)){reject(Error('App unavailable'));return;}const ch=new MessageChannel();const timeout=setTimeout(()=>reject(Error('Request timed out')),45000);ch.port1.onmessage=e=>{clearTimeout(timeout);e.data.ok?resolve(e.data):reject(Error(e.data.error||'Unavailable'))};w.postMessage({type,url,assets},[ch.port2]);}));}
function read(){try{const a=JSON.parse(localStorage.getItem(storage)||'[]');return Array.isArray(a)?a:[]}catch{return []}}
function write(a){try{localStorage.setItem(storage,JSON.stringify(a));return true}catch{return false}}
function normalize(value){const u=new URL(value,location.href);u.hash='';const lang=u.searchParams.get('lang');u.search='';if(lang==='en'||lang==='bn')u.searchParams.set('lang',lang);return u.href}
function valid(value){try{const u=new URL(value,location.origin);return u.origin===location.origin&&u.pathname.startsWith(base)&&u.pathname.endsWith('.html')&&!u.pathname.includes('/admin/')}catch{return false}}
function el(tag,cls,txt){const a=document.createElement(tag);if(cls)a.className=cls;if(txt)a.textContent=txt;return a}
function btn(label,fn){const a=el('button','pub-app-button',label);a.type='button';a.addEventListener('click',fn);return a}
function link(label,href){const a=el('a','pub-app-button',label);a.href=href;return a}
function installed(){return matchMedia('(display-mode: standalone)').matches||navigator.standalone===true}
async function install(){if(promptEvent){const e=promptEvent;promptEvent=null;try{await e.prompt();await e.userChoice;return}catch{}}location.href=base+'app-library.html#install'}
function toolbar(){
 const bar=el('nav','pub-app-toolbar');bar.setAttribute('aria-label',t('পাঠের সরঞ্জাম','Reading tools'));
 const i=btn(t('অ্যাপ ইনস্টল','Install app'),install);i.classList.add('pub-install');i.hidden=installed();
 bar.append(i,link(t('লেখা খুঁজুন','Search articles'),base+'app-library.html#search'),link(t('পাঠতালিকা','Reading list'),base+'app-library.html#saved'),link('RSS',base+'feed.xml'));
 return bar;
}
function getAssets(){const a=new Set();for(const n of document.querySelectorAll('link[rel="stylesheet"][href],script[src],img[src]')){const v=n.href||n.currentSrc||n.src;if(v)try{const u=new URL(v,location.href);if(u.origin===location.origin)a.add(u.href)}catch{}}return [...a]}
function articleControls(root){
 const title=root.querySelector('h1,h2')?.textContent.trim()||document.title,url=normalize(location.href);
 if(!valid(url))return;
 const controls=el('div','pub-app-toolbar'),status=el('p','pub-app-status');status.setAttribute('role','status');
 const bookmark=btn('',()=>{const list=read(),existing=list.find(x=>x.url===url);if(existing){if(existing.offline){status.textContent=t('অফলাইন কপি সরাতে পাঠতালিকা খুলুন।','Open your reading list to remove the offline copy.');return;}if(!write(list.filter(x=>x.url!==url))){status.textContent=t('সংরক্ষণ সম্ভব হয়নি।','Storage unavailable.');return;}}else if(!write([{url,title,offline:false},...list])){status.textContent=t('সংরক্ষণ সম্ভব হয়নি।','Storage unavailable.');return;}refresh();});
 const offline=btn(t('অফলাইনে রাখুন','Save offline'),async()=>{offline.disabled=true;status.textContent=t('সংরক্ষণ হচ্ছে…','Saving…');try{const result=await workerMessage('save',url,getAssets());if(!write([{url,title,offline:true},...read().filter(x=>x.url!==url)]))throw Error('Local storage unavailable');status.textContent=result.missing?t('লেখা সংরক্ষিত; কিছু মিডিয়া পাওয়া যায়নি।','Article saved; some media was unavailable.'):t('অফলাইনে পড়ার জন্য সংরক্ষিত।','Saved for offline reading.');}catch{status.textContent=t('সংরক্ষণ হয়নি। সংযোগ ও ব্রাউজারের স্টোরেজ পরীক্ষা করুন।','Could not save. Check your connection and browser storage.');}finally{offline.disabled=false;refresh();}});
 function refresh(){const item=read().find(x=>x.url===url);bookmark.textContent=item?t('পাঠতালিকায় আছে','In reading list'):t('পরে পড়ব','Read later');bookmark.setAttribute('aria-pressed',String(!!item));offline.textContent=item?.offline?t('অফলাইন কপি হালনাগাদ','Refresh offline copy'):t('অফলাইনে রাখুন','Save offline');}
 controls.append(bookmark,offline,link(t('পাঠতালিকা','Reading list'),base+'app-library.html#saved'));controls.append(status);refresh();const h=root.querySelector('h1,h2');if(h)h.after(controls);else root.prepend(controls);
}
async function library(){
 const results=document.getElementById('pub-search-results'),query=document.getElementById('pub-search'),list=document.getElementById('pub-saved'),status=document.getElementById('pub-library-status');if(!results||!query||!list)return;
 let articles=[];
 function entry(x){const li=el('li','');const a=el('a','',x.title);a.href=x.url;li.append(a);return li}
 function renderSaved(){list.replaceChildren();const items=read().filter(x=>valid(x.url));if(!items.length){list.append(el('li','',t('এখনো কোনো লেখা সংরক্ষিত নেই।','No saved articles yet.')));return;}for(const x of items){const li=entry(x);if(x.offline)li.append(el('span','pub-app-label',t(' · অফলাইন',' · Offline')));li.append(btn(t('সরান','Remove'),async()=>{try{if(x.offline)await workerMessage('remove',x.url);if(!write(read().filter(y=>y.url!==x.url)))throw Error();renderSaved();}catch{status.textContent=t('সরানো যায়নি। আবার চেষ্টা করুন।','Could not remove. Try again.')}}));list.append(li);}}
 function render(){const q=query.value.normalize('NFKC').toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);const matches=articles.filter(a=>q.every(w=>(a.title+' '+a.url+' '+(a.description||'')).normalize('NFKC').toLocaleLowerCase().includes(w)));results.replaceChildren(...matches.map(entry));status.textContent=matches.length+' '+t('টি লেখা','articles');}
 renderSaved();query.addEventListener('input',render);window.addEventListener('storage',renderSaved);
 try{const data=await fetch(base+'article-index.json');if(!data.ok)throw Error();articles=(await data.json()).filter(x=>valid(x.url));}catch{}
 try{const res=await fetch(base);if(res.ok){const doc=new DOMParser().parseFromString(await res.text(),'text/html');for(const a of doc.querySelectorAll('main a[href]')){const url=new URL(a.getAttribute('href'),location.origin+base).href,title=a.textContent.trim();if(valid(url)&&title.length>8&&!/^(read in english|english edition|প্রবন্ধ পড়ুন|লেখাটি পড়ুন)/i.test(title)&&!articles.some(x=>normalize(x.url)===normalize(url)))articles.push({url,title});}}}catch{}
 render();
}
function init(){
 registration().catch(()=>{});
 const main=document.querySelector('main')||document.querySelector('article');if(!main)return;
 if(isHome||isLibrary||isOffline){main.prepend(toolbar());if(isLibrary)library();return;}
 const article=main.matches('article')?main:main.querySelector('article:not(.story-card)')||main;
 articleControls(article);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();