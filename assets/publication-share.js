(()=>{'use strict';
function init(){
if(document.querySelector('.publication-share'))return;
const root=document.querySelector('main')||document.querySelector('article');
if(!root)return;
const article=root.matches('article')?root:root.querySelector('article:not(.story-card)')||root;
const heading=article.querySelector('h1,h2')||root.querySelector('h1,h2');
const bn=(document.documentElement.lang||'').toLowerCase().startsWith('bn'),t=(b,e)=>bn?b:e;
let url=new URL(location.href);url.hash='';const lang=url.searchParams.get('lang');url.search='';if(lang&&/^(en|bn)$/.test(lang))url.searchParams.set('lang',lang);
const canonical=document.querySelector('link[rel="canonical"]')?.href;
if(canonical&&!lang){try{const c=new URL(canonical,location.href);if(c.origin===location.origin&&c.pathname===url.pathname){c.hash='';c.search='';url=c;}}catch{}}
const title=heading?.textContent.trim()||document.querySelector('meta[property="og:title"]')?.content||document.title;
const summary=(document.querySelector('meta[property="og:description"]')?.content||document.querySelector('meta[name="description"]')?.content||article.querySelector('.dek,.lead-text')?.textContent||'').trim();
const link=url.href, enc=encodeURIComponent, u=enc(link), h=enc(title), text=title+'\n'+link, shareText=[title,summary,link].filter(Boolean).join('\n\n');
const services=[['Facebook','https://www.facebook.com/sharer/sharer.php?u='+u],['WhatsApp','https://wa.me/?text='+enc(text)],['Telegram','https://t.me/share/url?url='+u+'&text='+h],['X','https://twitter.com/intent/tweet?url='+u+'&text='+h],['LinkedIn','https://www.linkedin.com/sharing/share-offsite/?url='+u],['Threads','https://www.threads.net/intent/post?text='+enc(text)],['Bluesky','https://bsky.app/intent/compose?text='+enc(text)],['Reddit','https://www.reddit.com/submit?url='+u+'&title='+h],['Tumblr','https://www.tumblr.com/widgets/share/tool?canonicalUrl='+u+'&title='+h],['Email','mailto:?subject='+h+'&body='+enc(shareText)],['SMS','sms:?body='+enc(text)]];
function el(tag,cls,txt){const e=document.createElement(tag);if(cls)e.className=cls;if(txt)e.textContent=txt;return e;}
function panel(placement){
const box=el('div','publication-share');box.setAttribute('role','group');box.setAttribute('aria-label',t('লেখাটি শেয়ার করুন','Share this article'));
const titleLine=el('div','publication-share-heading',t('লেখাটি শেয়ার করুন','Share this article'));box.append(titleLine);
const row=el('div','publication-share-row'),status=el('div','publication-share-status');status.setAttribute('role','status');status.setAttribute('aria-live','polite');
const field=el('input','publication-share-url');field.type='url';field.readOnly=true;field.value=link;field.setAttribute('aria-label',t('নিবন্ধের URL','Article URL'));field.addEventListener('focus',()=>field.select());
function button(label,fn){const b=el('button','publication-share-button',label);b.type='button';b.addEventListener('click',fn);return b;}
async function copy(value){try{if(!navigator.clipboard?.writeText)throw Error();await navigator.clipboard.writeText(value);status.textContent=t('কপি হয়েছে।','Copied.');}catch{const ta=el('textarea','publication-share-fallback');ta.value=value;ta.readOnly=true;box.append(ta);ta.focus();ta.select();let ok=false;try{ok=document.execCommand('copy')}catch{}if(ok){ta.remove();status.textContent=t('কপি হয়েছে।','Copied.');}else{status.textContent=t('নির্বাচিত লেখাটি নিজে কপি করুন।','Copy the selected text manually.');}}}
row.append(button(t('লিংক কপি','Copy link'),()=>copy(link)),button(t('শিরোনাম ও সারাংশ কপি','Copy title & summary'),()=>copy(shareText)));
if(typeof navigator.share==='function')row.append(button(t('আরও অ্যাপে শেয়ার','Share to apps'),async()=>{try{await navigator.share({title,text:summary||title,url:link});}catch(e){if(e.name!=='AbortError')status.textContent=t('লিংক কপি করে পছন্দের অ্যাপে শেয়ার করুন।','Copy the link to share in your preferred app.');}}));
box.append(field,row);
const direct=el('div','publication-share-row');
for(const [name,href] of services.slice(0,5)){const a=el('a','publication-share-button',name);a.href=href;a.target='_blank';a.rel='noopener noreferrer';direct.append(a);}
box.append(direct);
const publishing=el('div','publication-share-publishing');
publishing.append(el('div','publication-share-heading',t('আন্তর্জাতিক লেখালেখি ও প্রকাশনা প্ল্যাটফর্ম','Writing & publishing platforms')));
const pubrow=el('div','publication-share-row');
const platforms=[['Medium','https://medium.com/new-story'],['Quora','https://www.quora.com/'],['Substack Notes','https://substack.com/notes'],['WordPress','https://wordpress.com/posts'],['Blogger','https://www.blogger.com/']];
for(const [name,href] of platforms){
 const a=el('a','publication-share-button',name+' ↗');a.href=href;a.target='_blank';a.rel='noopener noreferrer';
 a.setAttribute('aria-label',t(name+' খুলুন — লেখা ও লিংক কপি করে পেস্ট করুন','Open '+name+' — paste the copied article details'));
 pubrow.append(a);
}
publishing.append(button(t('প্রকাশনার জন্য শিরোনাম, সারাংশ ও লিংক কপি','Copy title, summary & link for publishing'),()=>copy(shareText)),pubrow,el('p','publication-share-note',t('প্রথমে কপি করুন, তারপর প্ল্যাটফর্ম খুলে নিজের পোস্ট, নোট বা উত্তরে পেস্ট করুন। প্রয়োজন হলে সাইন ইন করুন। পূর্ণ লেখা পুনঃপ্রকাশের আগে অনুমতি নিশ্চিত করুন।','Copy first, then open a platform and paste into your own post, note or answer. Sign in if required. Obtain permission before republishing the full article.')));
box.append(publishing);
const more=el('details','publication-share-more');more.append(el('summary','',t('আরও মাধ্যম ও লেখালেখি','More platforms & writing')));
const extra=el('div','publication-share-row');for(const [name,href] of services.slice(5)){const a=el('a','publication-share-button',name);a.href=href;if(/^https:/.test(href)){a.target='_blank';a.rel='noopener noreferrer';}extra.append(a);}
extra.append(button(t('উদ্ধৃতির লিংক কপি','Copy citation link'),()=>copy(title+' — '+(location.pathname.startsWith('/making-sense/')?'Biggan Jiggasha':'East Bengal Renaissance')+'. '+link)));
more.append(extra,el('p','publication-share-note',t('Instagram, Messenger, Signal, Mastodon ও অন্যান্য মাধ্যমে পাঠাতে ফোনের Share মেনু ব্যবহার করুন, অথবা লিংক/সারাংশ কপি করে পেস্ট করুন।','For Instagram, Messenger, Signal, Mastodon and other apps, use your device’s share menu or paste the copied link/summary.')));box.append(more,status);return box;
}
for(const old of root.querySelectorAll('.share-tools')){old.hidden=true;old.setAttribute('aria-hidden','true');}
const top=panel('top'),bottom=panel('bottom');
if(heading){let anchor=heading;const next=heading.nextElementSibling;if(next?.matches('.dek,.byline,.credit,.micro,.meta'))anchor=next;anchor.after(top);}else article.prepend(top);
article.append(bottom);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
(()=>{if(!window.__publicationApp&&!document.querySelector('script[src="/assets/publication-app.js"]')){const s=document.createElement('script');s.src='/assets/publication-app.js';s.defer=true;document.head.append(s);}})();
