"use strict";
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
const bn=n=>Number(n).toLocaleString("bn-BD",{maximumFractionDigits:2});
const cards=$$(".concept"), byId=new Map(cards.map(c=>[c.dataset.id,c]));
const name=id=>byId.get(id).querySelector("h3").textContent;
const def=id=>byId.get(id).querySelector(".definition").textContent;
const rel=id=>byId.get(id).dataset.links.split(" ");
function chip(id){const a=document.createElement("a");a.href="#c-"+id;a.className="chip";a.textContent=name(id);return a}
function graph(id, focus=false){
 const graph=$("#graph"), info=$("#graphinfo"); if(!byId.has(id)) return;
 $("#graphpick").value=id;graph.replaceChildren();
 const others=rel(id), positions=[[50,14],[80,75],[20,75]];
 const svg=document.createElementNS("http://www.w3.org/2000/svg","svg");svg.setAttribute("viewBox","0 0 100 100");svg.setAttribute("preserveAspectRatio","none");svg.setAttribute("aria-hidden","true");
 others.forEach((x,i)=>{const [px,py]=positions[i];const line=document.createElementNS("http://www.w3.org/2000/svg","line");for(const [a,b] of Object.entries({x1:50,y1:49,x2:px,y2:py,stroke:"#7d9f8e","stroke-width":".65"}))line.setAttribute(a,b);svg.append(line)});graph.append(svg);
 function button(x,px,py,center){const b=document.createElement("button");b.type="button";b.className="node"+(center?" center":"");b.style.left=px+"%";b.style.top=py+"%";b.textContent=name(x);if(center){b.setAttribute("aria-label",name(x)+" — বর্তমান ধারণা; বিস্তারিত পড়ুন");b.onclick=()=>{location.hash="c-"+x}}else{b.setAttribute("aria-label",name(x)+" — কেন্দ্রে আনুন");b.onclick=()=>graphSelect(x)};graph.append(b);return b}
 const active=button(id,50,49,true);others.forEach((x,i)=>button(x,...positions[i],false));if(focus)active.focus();
 info.replaceChildren();const h=document.createElement("h3"), p=document.createElement("p"), c=document.createElement("div"), a=document.createElement("a");h.textContent=name(id);p.textContent=def(id);c.className="chips";others.forEach(x=>c.append(chip(x)));a.href="#c-"+id;a.textContent="ধারণাটি পড়ুন";info.append(h,p,c,a);
}
function graphSelect(id){graph(id,true)}
$("#graphpick").addEventListener("change",e=>graph(e.target.value));graph("state");
function filter(){const term=$("#find").value.trim().toLocaleLowerCase(), group=$("#group").value;let n=0;cards.forEach(c=>{c.hidden=!(c.textContent.toLocaleLowerCase().includes(term)&&(group==="all"||group===c.dataset.group));if(!c.hidden)n++});$("#count").textContent=bn(n)+"টি ধারণা"+(n===0?" — অন্য শব্দ দিয়ে চেষ্টা করুন":"")}
$("#find").addEventListener("input",filter);$("#group").addEventListener("change",filter);
$("#level").addEventListener("change",()=>{const l=Number($("#level").value);cards.forEach(c=>{c.querySelector(".example").open=l>=2;c.querySelector(".deep").open=l>=3})});
function revealHash(){const h=location.hash.slice(1);if(!h.startsWith("c-"))return;const card=byId.get(h.slice(2));if(card&&card.hidden){$("#find").value="";$("#group").value="all";filter()}if(card)requestAnimationFrame(()=>card.scrollIntoView({block:"start"}))}
window.addEventListener("hashchange",revealHash);document.addEventListener("click",e=>{const a=e.target.closest('a[href^="#c-"]');if(a&&a.hash===location.hash)revealHash()});revealHash();
const simCalc={
 wage:({sales,wages,other})=>{const profit=sales-wages-other, total=Math.max(sales,wages+other);return {title:(profit>=0?"অবশিষ্ট আয় ":"লোকসান ")+"৳"+bn(Math.abs(profit)),desc:"মজুরি ৳"+bn(wages)+" · অন্য ব্যয় ৳"+bn(other)+" · বিক্রয় ৳"+bn(sales),parts:[wages/total*100,other/total*100,Math.max(0,profit)/total*100]}},
 basket:({income,base,rise})=>{const now=base*(1+rise/100),difference=income-now;return {title:(difference>=0?"অবশিষ্ট ":"ঘাটতি ")+"৳"+bn(Math.abs(difference)),desc:"আগের খরচ ৳"+bn(base)+" → বর্তমান ৳"+bn(now)+"। বাড়তি খরচ ৳"+bn(now-base),parts:[Math.min(100,now/income*100),Math.max(0,100-now/income*100)]}},
 vote:({vote})=>({title:"দল ক: "+bn(vote)+" আসন · দল খ: "+bn(100-vote)+" আসন",desc:"আনুপাতিক কাল্পনিক ১০০ আসন।",parts:[vote,100-vote]}),
 trade:({total,share})=>({title:"এক উৎস: "+bn(total*share/100)+" একক",desc:"অন্য উৎস: "+bn(total*(100-share)/100)+" একক।",parts:[share,100-share]}),
 sample:({a,b,mix})=>{const real=(a+b)/2,observed=a*mix/100+b*(100-mix)/100;return {title:"নমুনার ফল "+bn(observed)+"% · প্রকৃত মোট "+bn(real)+"%",desc:"পার্থক্য "+bn(observed-real)+" শতাংশ পয়েন্ট।",parts:[observed,100-observed]}}
};
function renderSim(el){const v={};el.querySelectorAll('input[type="range"]').forEach(i=>{v[i.name]=Number(i.value);el.querySelector("output[for='"+i.id+"']").textContent=bn(i.value)});const res=simCalc[el.dataset.sim](v), out=el.querySelector(".result");out.replaceChildren();const h=document.createElement("strong"), p=document.createElement("div"), bar=document.createElement("div");h.textContent=res.title;p.textContent=res.desc;bar.className="bar";bar.setAttribute("aria-hidden","true");res.parts.forEach(x=>{const s=document.createElement("span");s.style.width=Math.max(0,Math.min(x,100))+"%";bar.append(s)});out.append(h,bar,p)}
$$(".sim").forEach(el=>{el.addEventListener("input",()=>renderSim(el));el.querySelector("form").addEventListener("reset",()=>requestAnimationFrame(()=>renderSim(el)));el.querySelector("form").addEventListener("submit",e=>e.preventDefault());renderSim(el)});
