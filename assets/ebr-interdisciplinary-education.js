(() => {
  "use strict";
  const root=document.getElementById("knowledge-simulator"); if(!root)return;
  const el=id=>root.querySelector("#ks-"+id);
  const D=(t,n)=>100*(1-Math.exp(-t/n/300)), B=n=>100*(1-Math.exp(-n/4));
  function update(){
    const t=+el("hours").value,n=+el("breadth").value,s=+el("synergy").value;
    [["hours",t],["breadth",n],["synergy",s.toFixed(2)]].forEach(([k,v])=>el(k+"-value").textContent=v);
    const d=D(t,n),b=B(n),c=n===1?0:s*Math.sqrt(d*b),q=.55*d+.25*b+.2*c;
    [["depth",d],["coverage",b],["integration",c],["score",q]].forEach(([k,v])=>{el(k).textContent=v.toFixed(1);el(k+"-bar").style.width=v+"%";});
    el("depth-curve").setAttribute("points",Array.from({length:12},(_,i)=>[36+i*25.5,159-D(t,i+1)*1.35].join(",")).join(" "));
    for(const a of ["x1","x2"])el("marker").setAttribute(a,String(36+(n-1)*25.5));
  }
  ["hours","breadth","synergy"].forEach(k=>el(k).addEventListener("input",update));
  el("reset").addEventListener("click",()=>{el("hours").value=1000;el("breadth").value=4;el("synergy").value=.6;update();});
  update();
})();