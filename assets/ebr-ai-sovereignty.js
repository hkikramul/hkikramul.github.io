(() => {
  "use strict";
  const $ = id => document.getElementById(id);
  const fmt = (n, options={maximumFractionDigits:0}) => new Intl.NumberFormat("bn-BD", options).format(n);
  const costForm=$("ai-cost-form");
  if(costForm){
    const fields=["gpu","cap","op","use","years"];
    const update=()=>{
      const [g,k,o,u,y]=fields.map(name=>Number($("ai-"+name).value));
      fields.forEach((name,i)=>{$("ai-"+name+"-val").textContent=fmt([g,k,o,u,y][i]);});
      const total=k+o*y, hours=g*8760*y*u/100;
      $("ai-total").textContent=fmt(total)+" কোটি টাকা";
      $("ai-hour-cost").textContent=fmt(total*1e7/hours)+" টাকা";
      $("ai-cap-bar").style.width=(k/total*100)+"%";
      $("ai-cost-bar").setAttribute("aria-label","মূলধনী ব্যয় "+fmt(k/total*100)+"%, পরিচালন ব্যয় "+fmt(o*y/total*100)+"%");
    };
    costForm.addEventListener("input",update);
    costForm.addEventListener("submit",e=>e.preventDefault());
    costForm.addEventListener("reset",()=>setTimeout(update,0));update();
  }
  const indexForm=$("ai-index-form");
  if(indexForm){
    const angles=Array.from({length:7},(_,i)=>-Math.PI/2+i*2*Math.PI/7);
    const point=(i,v)=>[170+90*v/100*Math.cos(angles[i]),125+90*v/100*Math.sin(angles[i])];
    const pts=vals=>vals.map((v,i)=>point(i,v).map(x=>x.toFixed(2)).join(",")).join(" ");
    const svg=(tag,attrs)=>{const e=document.createElementNS("http://www.w3.org/2000/svg",tag);Object.entries(attrs).forEach(([k,v])=>e.setAttribute(k,v));return e;};
    const grid=$("ai-radar-grid");
    grid.replaceChildren();
    for(let p=20;p<=100;p+=20)grid.append(svg("polygon",{points:pts(Array(7).fill(p)),stroke:"currentColor","stroke-opacity":".22",fill:"none"}));
    angles.forEach((_,i)=>{const [x,y]=point(i,100),[lx,ly]=point(i,120);grid.append(svg("line",{x1:170,y1:125,x2:x,y2:y,stroke:"currentColor","stroke-opacity":".22"}));const t=svg("text",{x:lx,y:ly+4,"text-anchor":"middle","font-size":13,fill:"currentColor"});t.textContent=fmt(i+1);grid.append(t);});
    const update=()=>{
      const vals=angles.map((_,i)=>Number($("ai-dim-"+i).value));
      vals.forEach((v,i)=>{$("ai-dim-val-"+i).textContent=fmt(v);});
      $("ai-radar-shape").setAttribute("points",pts(vals));
      const dots=$("ai-radar-dots"); dots.replaceChildren();
      vals.forEach((v,i)=>{const [cx,cy]=point(i,v);dots.append(svg("circle",{cx,cy,r:3,fill:"#37786e"}));});
      $("ai-index-score").textContent=fmt(vals.reduce((s,v)=>s+v,0)/7,{minimumFractionDigits:1,maximumFractionDigits:1})+" / ১০০";
    };
    indexForm.addEventListener("input",update);
    indexForm.addEventListener("submit",e=>e.preventDefault());
    indexForm.addEventListener("reset",()=>setTimeout(update,0));update();
  }
})();