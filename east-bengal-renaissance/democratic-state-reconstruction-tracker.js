(function runDashboard(){
'use strict';
const bn=document.documentElement.lang==='bn', L=(b,e)=>bn?b:e, $=id=>document.getElementById(id), form=$('tracker-filters');
if(!form)return;
const loc=bn?'bn-BD':'en-US', fmt=n=>Number(n).toLocaleString(loc,{maximumFractionDigits:2}), digits=s=>bn?String(s).replace(/\d/g,n=>'০১২৩৪৫৬৭৮৯'[+n]):String(s), norm=s=>String(s??'').normalize('NFKC').replace(/[০-৯]/g,n=>'০১২৩৪৫৬৭৮৯'.indexOf(n)).toLocaleLowerCase();
const create=(tag,cls,text)=>{const el=document.createElement(tag);if(cls)el.className=cls;if(text!==undefined)el.textContent=text;return el;};
const setText=(id,v)=>{$(id).textContent=v;};
const labels=[L('ক্ষেত্র','Domain'),L('সময়','Period'),L('সূচক / ঘটনা','Indicator / event'),L('মান','Value'),L('উৎস','Evidence')];
const displayValue=r=>r.value===null?L('নথিভুক্ত ঘটনা','Documented event'):fmt(r.value)+(r.unit==='percent'?'%':({posts:L(' পদ',' posts'),days:L(' দিন',' days'),members:L(' সদস্য',' members'),meetings:L(' বৈঠক',' meetings')}[r.unit]||''));
const title=r=>r[bn?'indicator_bn':'indicator_en'], note=r=>r[bn?'note_bn':'note_en'];
const domainNotes={
 military:L('বিশেষ ক্ষমতার ঘোষিত মেয়াদগুলো আলাদা ঘটনা। সময়সীমা যোগ করে মোট ক্ষমতার মেয়াদ নির্ণয় করা যাবে না।','Each announced duration is a separate event; do not sum overlapping orders.'),
 oligarchy:L('পেশাগত পরিচয় নিজে অলিগার্কি বা স্বার্থের সংঘাতের প্রমাণ নয়।','Occupational background does not establish oligarchy or conflicts of interest.'),
 bureaucracy:L('সেবাগ্রহীতার অভিজ্ঞতা, ঐতিহাসিক তহবিল ব্যয় ও জনবল ভিন্ন পরিমাপ; এগুলো কর্মকর্তার ব্যক্তিগত আয় নয়।','Service-recipient experience, historical fund spending and staffing are distinct measures, not private income.'),
 constitution:L('নথিভুক্ত আলোচনা ও প্রক্রিয়া আইন কার্যকর হওয়ার প্রমাণ নয়।','Documented discussions and processes do not establish enactment.'),
 institutions:L('সরাসরি ও মোট সংসদীয় প্রতিনিধিত্বের হর পৃথক।','Direct and overall parliamentary representation have different denominators.'),
 local:L('বিদ্যমান ব্যয়ের তথ্য একটি নির্দিষ্ট বছর ও শহুরে স্থানীয় প্রতিষ্ঠানের জন্য।','The spending figure concerns urban subnational institutions in a specific fiscal year.'),
 all:L('রেকর্ড সংখ্যা কেবল তথ্যের পরিধি দেখায়; দুর্নীতি বা গণতন্ত্রের স্কোর নয়।','Record counts indicate evidence coverage, not corruption or democracy scores.')
};
const groups=[
 {id:'coverage',domain:'all',title:L('ক্ষেত্রভিত্তিক তথ্যের পরিধি','Evidence coverage by domain'),desc:L('নির্বাচিত ফিল্টারে প্রতিটি ক্ষেত্রের রেকর্ড সংখ্যা।','Number of records matching filters in each domain.'),kind:'coverage'},
 {id:'lr',domain:'bureaucracy',title:L('এলআর তহবিলের ব্যয়ের অংশ','LR fund expenditure shares'),desc:L('টিআইবি ২০১৪–২০১৬ গবেষণা; পর্যবেক্ষিত ব্যয়ের অংশ (%), বর্তমান নিরীক্ষা নয়।','TIB, 2014–2016 study; share of observed expenditure (%), not a current audit.'),kind:'bar',ids:['lr-spending-protocol-2016','lr-spending-observances-2016'],short:[L('প্রটোকল, ব্যক্তিগত ও রাজনৈতিক ব্যয়','Protocol, personal & political expenses'),L('জাতীয় ও আন্তর্জাতিক দিবস','National & international observances')]},
 {id:'nhs',domain:'bureaucracy',title:L('সেবা খাতে দুর্নীতির অভিজ্ঞতা','Corruption experienced in services'),desc:L('টিআইবি খানা জরিপ ২০২৫; একই জরিপের পৃথক সূচক (%), যোগযোগ্য নয়।','TIB household survey 2025; distinct indicators (%), not additive.'),kind:'bar',ids:['nhs-corruption-households-2025','nhs-bribery-households-2025'],short:[L('দুর্নীতি','Corruption'),L('ঘুষ','Bribery')]},
 {id:'vacancy',domain:'bureaucracy',title:L('সরকারি পদের শূন্যতার হার','Public post vacancy rate'),desc:L('শূন্য পদ ÷ মোট পদ (%); ভিন্ন উৎসের পরিধি তুলনার আগে যাচাই প্রয়োজন।','Vacant posts / total posts (%); verify coverage across sources before interpreting change.'),kind:'bar',match:r=>r.id.startsWith('vacancy-rate-'),shortPeriod:true},
 {id:'staffing',domain:'bureaucracy',title:L('সরকারি জনবল ও শূন্য পদ','Public staffing and vacant posts'),desc:L('পদসংখ্যা; শূন্য ও পূরণকৃত পদের পরিধি তুলনার আগে যাচাই প্রয়োজন।','Counts of posts; verify scope before comparing observations.'),kind:'bar',match:r=>r.domain==='bureaucracy'&&r.unit==='posts',shortPeriod:true},
 {id:'posting',domain:'bureaucracy',title:L('এলআর তহবিল ও বদলির পরিপত্র','LR fund and posting circulars'),desc:L('পরিপত্রের জারি ও নির্দেশনা, বাস্তবায়নের পরিমাপ নয়।','Issued instructions, not measurements of implementation.'),kind:'timeline',ids:['lr-cabinet-circular-2016','land-posting-lobby-circular-2026']},
 {id:'business',domain:'oligarchy',title:L('প্রার্থী ও এমপির ব্যবসায়িক পটভূমি','Business background among candidates and MPs'),desc:L('নির্বাচনভিত্তিক অনুপাত (%); পেশা একা অনৈতিক প্রভাবের প্রমাণ নয়।','Election-specific percentages; occupation is not evidence of undue influence.'),kind:'paired',match:r=>r.domain==='oligarchy'&&r.unit==='percent'},
 {id:'military',domain:'military',title:L('বিশেষ ম্যাজিস্ট্রেসি ক্ষমতার নথিভুক্ত মেয়াদ','Documented durations of special magistracy powers'),desc:L('ঘোষিত মেয়াদ (দিন); নির্বাচিত, সম্ভাব্য ওভারল্যাপ করা আদেশ। যোগ করা যাবে না।','Announced duration (days); selected, possibly overlapping orders. Do not sum.'),kind:'bar',match:r=>r.domain==='military'&&r.unit==='days',shortPeriod:true},
 {id:'constitutional',domain:'constitution',title:L('সংস্কারের নথিভুক্ত অগ্রগতি','Documented reform process'),desc:L('প্রক্রিয়ার পৃথক ঘটনা, কার্যকর আইন নয়।','Separate procedural events, not enacted legislation.'),kind:'timeline',match:r=>r.domain==='constitution'},
 {id:'representation',domain:'institutions',title:L('নারীর সংসদীয় প্রতিনিধিত্ব','Women’s parliamentary representation'),desc:L('প্রত্যক্ষ নির্বাচিত ও মোট সংসদ সদস্যের মধ্যে অনুপাত (%); হর পৃথক।','Shares of directly elected and all MPs (%); denominators differ.'),kind:'bar',ids:['women-direct-share-2026','women-total-share-2026'],short:[L('প্রত্যক্ষ নির্বাচিত এমপি','Directly elected MPs'),L('সাধারণ ও সংরক্ষিত আসন','General & reserved seats')]},
 {id:'local',domain:'local',title:L('স্থানীয় সরকারের ব্যয়ের অংশ','Local government expenditure share'),desc:L('২০১৯–২০ অর্থবছর; শুধু শহুরে স্থানীয় সরকার, বর্তমান জাতীয় হিসাব নয়।','FY 2019–20; urban subnational governments only, not a current national total.'),kind:'bar',match:r=>r.domain==='local'&&r.unit==='percent'}
];
const state={domain:'all',page:1};let all=[],domains={},visible=[],currentGroups=[];
const groupMatches=(g,r)=>g.ids?g.ids.includes(r.id):g.match?g.match(r):true;
const name=k=>k==='all'?L('সকল ক্ষেত্র','All domains'):(domains[k]?.[bn?0:1]||k);
const numDate=r=>{let m=String(r.period).match(/\d{4}(?:-\d{2})?(?:-\d{2})?/);return m?Number(m[0].replace(/-/g,'').padEnd(8,'0')):0;};
function source(r){let d=create('details','source-details'),s=create('summary','',L('উৎস ও সীমা','Source & limits')),body=create('div','source-body'),link=create('a','',r.source);if(/^https?:\/\//.test(r.source_url))link.href=r.source_url;body.append(link,create('small','',note(r)),create('small','source-reviewed',L('পর্যালোচনা: ','Reviewed: ')+digits(r.reviewed)));d.append(s,body);return d}
function recordRow(r){let tr=create('tr','');tr.dataset.domain=r.domain;tr.dataset.type=r.type;tr.dataset.recordId=r.id;[name(r.domain),digits(r.period),title(r),displayValue(r),source(r)].forEach((v,i)=>{let cell=create('td','');cell.dataset.label=labels[i];if(i===4)cell.append(v);else cell.textContent=v;tr.append(cell)});return tr}
function setDomain(key){
 if(!Object.hasOwn(domains,key)&&key!=='all')return;state.domain=key;state.page=1;
 [...$('domain-tiles').querySelectorAll('button')].forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.domain===key)));
 currentGroups=key==='all'?groups:groups.filter(g=>g.domain===key);
 $('chart-choice').replaceChildren(...currentGroups.map(g=>{let o=create('option','',g.title);o.value=g.id;return o}));
 render();
}
function tiles(){
 const keys=['all',...Object.keys(domains)];$('domain-tiles').replaceChildren(...keys.map(k=>{let count=k==='all'?all.length:all.filter(r=>r.domain===k).length;let b=create('button','domain-tile');b.type='button';b.dataset.domain=k;b.setAttribute('aria-pressed',String(k===state.domain));b.append(create('span','domain-name',name(k)),create('strong','domain-n',fmt(count)));b.addEventListener('click',()=>setDomain(k));return b}));
}
function filters(){
 let q=norm($('query').value).trim(),type=$('type').value,p=$('period').value;
 return all.filter(r=>(state.domain==='all'||r.domain===state.domain)&&(!type||r.type===type)&&(!p||r.period===p)&&(!q||norm([r.id,r.indicator_en,r.indicator_bn,r.period,r.source,r.note_bn,r.note_en,name(r.domain)].join(' ')).includes(q))).sort((a,b)=>$('sort').value==='domain'?name(a.domain).localeCompare(name(b.domain),loc)||numDate(b)-numDate(a):$('sort').value==='old'?numDate(a)-numDate(b):numDate(b)-numDate(a));
}
function bar(label,num,max,print,secondary=false){let row=create('div','visual-bar');let top=create('div','visual-bar-label');top.append(create('span','',label),create('strong','',print));let track=create('div','visual-track'),fill=create('div','visual-fill'+(secondary?' secondary':''));track.setAttribute('aria-hidden','true');fill.style.width=`${Math.max(0,Math.min(100,100*num/max))}%`;track.append(fill);row.append(top,track);return row}
function coverage(out){const counts=Object.keys(domains).map(k=>[k,visible.filter(r=>r.domain===k).length]);let max=Math.max(1,...counts.map(x=>x[1]));counts.forEach(([k,n])=>{let b=create('button','coverage-button');b.type='button';b.append(bar(name(k),n,max,fmt(n)));b.addEventListener('click',()=>setDomain(k));out.append(b)});}
function chart(){
 let g=groups.find(g=>g.id===$('chart-choice').value)||currentGroups[0]||groups[0];setText('chart-heading',g.title);setText('chart-description',g.desc);let out=$('chart-area');out.replaceChildren();let e=$('chart-evidence'),list=$('chart-source-list');e.open=false;list.replaceChildren();e.hidden=true;
 if(g.kind==='coverage'){coverage(out);return}
 let rs=visible.filter(r=>groupMatches(g,r)).sort((a,b)=>numDate(a)-numDate(b));if(!rs.length){out.append(create('p','chart-empty',L('এই সূচকে নির্বাচিত ফিল্টারে কোনো তথ্য নেই। অন্য সূচক বা ফিল্টার বেছে নিন।','No matching data for this indicator. Choose another indicator or change filters.')));return}
 if(g.kind==='timeline'){let list=create('ol','event-timeline');rs.forEach(r=>{let li=create('li','');li.append(create('time','',digits(r.period)),create('strong','',title(r)),create('span','',displayValue(r)));list.append(li)});out.append(list)}
 else if(g.kind==='paired'){let legend=create('div','chart-legend');legend.append(create('span','key-a',L('প্রার্থী','Candidates')),create('span','key-b',L('এমপি','MPs')));out.append(legend);let years=[...new Set(rs.map(r=>r.period))];years.forEach(y=>{let item=create('div','paired-year');item.append(create('strong','period-tag',digits(y)));rs.filter(r=>r.period===y).forEach(r=>{let mp=r.id.startsWith('mp-');item.append(bar(mp?L('এমপি','MPs'):L('প্রার্থী','Candidates'),r.value,100,displayValue(r),mp))});out.append(item)});}
 else{let valid=rs.filter(r=>Number.isFinite(r.value));let max=valid.every(r=>r.unit==='percent')?100:Math.max(1,...valid.map(r=>r.value));valid.forEach((r,i)=>{let ix=g.ids?g.ids.indexOf(r.id):g.short?rs.indexOf(r):-1;let s=g.short?.[ix]||(g.shortPeriod?`${digits(r.period)} · ${title(r)}`:title(r));out.append(bar(s,r.value,max,displayValue(r),i%2===1))});}
 e.hidden=false;rs.forEach(r=>{let item=create('div','chart-source-item');item.append(create('strong','',digits(r.period)+' · '+title(r)),source(r).querySelector('.source-body'));list.append(item)})
}
function table(){
 let pageSize=$('page-size').value==='all'?Math.max(1,visible.length):Number($('page-size').value),pages=Math.max(1,Math.ceil(visible.length/pageSize));state.page=Math.min(state.page,pages);let first=(state.page-1)*pageSize,show=visible.slice(first,first+pageSize);$('tracker-records').tBodies[0].replaceChildren(...show.map(recordRow));
 $('empty-results').hidden=visible.length>0;$('tracker-records').hidden=!visible.length;$('tracker-pagination').hidden=!visible.length;setText('result-count',visible.length?L(`${fmt(first+1)}–${fmt(first+show.length)} / ${fmt(visible.length)} রেকর্ড`,`${fmt(first+1)}–${fmt(first+show.length)} of ${fmt(visible.length)} records`):L('০ রেকর্ড','0 records'));setText('page-status',L(`পৃষ্ঠা ${fmt(state.page)} / ${fmt(pages)}`,`Page ${fmt(state.page)} of ${fmt(pages)}`));$('page-prev').disabled=state.page<=1;$('page-next').disabled=state.page>=pages;$('toggle-sources').hidden=!show.length;setText('toggle-sources',L('উৎস খুলুন','Expand sources'));
}
function render(){
 visible=filters();chart();table();setText('selection-domain',name(state.domain));setText('selection-records',fmt(visible.length));setText('selection-measurements',fmt(visible.filter(r=>r.type==='measurement').length)+' '+L('পরিমাপ','measurements'));setText('selection-events',fmt(visible.filter(r=>r.type==='event').length)+' '+L('ঘটনা','events'));setText('selection-note',domainNotes[state.domain]||domainNotes.all);$('selection-link').href='democratic-state-reconstruction-observatory'+(bn?'':'-en')+'.html'+(state.domain==='bureaucracy'?'#bureaucratic-rents':state.domain==='all'?'':'#'+state.domain);
}
const sourceToggle=$('toggle-sources');sourceToggle.addEventListener('click',()=>{let ds=[...$('tracker-records').querySelectorAll('details')],open=!ds.every(d=>d.open);ds.forEach(d=>d.open=open);setText('toggle-sources',open?L('উৎস বন্ধ করুন','Collapse sources'):L('উৎস খুলুন','Expand sources'))});
form.addEventListener('submit',e=>e.preventDefault());form.addEventListener('input',()=>{state.page=1;render()});form.addEventListener('change',()=>{state.page=1;render()});form.addEventListener('reset',()=>setTimeout(()=>{state.page=1;setDomain('all')},0));$('chart-choice').addEventListener('change',chart);$('page-prev').addEventListener('click',()=>{state.page--;table()});$('page-next').addEventListener('click',()=>{state.page++;table()});$('page-size').addEventListener('change',()=>{state.page=1;table()});
const method=document.querySelector('#method');function openMethod(){if(location.hash==='#method')method.open=true}window.addEventListener('hashchange',openMethod);openMethod();
async function init(){try{
 let response=await fetch('democratic-state-reconstruction-tracker-data.json',{cache:'no-cache'});if(!response.ok)throw Error('HTTP '+response.status);let dataset=await response.json();if(!Array.isArray(dataset.records)||!dataset.domains||!dataset.records.every(r=>r.id&&dataset.domains[r.domain]&&['event','measurement'].includes(r.type)&&r.period&&r.source&&r.source_url&&r.indicator_bn&&r.indicator_en))throw Error('Invalid dataset');
 all=dataset.records;domains=dataset.domains;
 setText('metric-domains',fmt(Object.keys(domains).length));setText('metric-records',fmt(all.length));setText('metric-measurements',fmt(all.filter(r=>r.type==='measurement').length));setText('metric-events',fmt(all.filter(r=>r.type==='event').length));const v=$('data-version');v.hidden=false;v.textContent=L('ডেটা সংস্করণ ','Dataset v')+digits(dataset.version)+' · '+L('প্রকাশ ','Release ')+digits(dataset.release)+' · '+L('সম্পাদকীয় যাচাইয়ের মাধ্যমে হালনাগাদ','Updated through editorial review');const original=$('data-version').previousElementSibling;if(original)original.hidden=true;
 let periods=[...new Set([...all].sort((a,b)=>numDate(b)-numDate(a)).map(r=>r.period))];$('period').append(...periods.map(p=>{let o=create('option','',digits(p));o.value=p;return o}));tiles();setDomain('all');$('tracker-interactive').hidden=false;form.hidden=false;$('snapshot-chart').hidden=true;
}catch(err){console.warn('Tracker data unavailable',err);$('tracker-error').hidden=false;}}
init();
})();
