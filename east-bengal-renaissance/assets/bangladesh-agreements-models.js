(()=>{"use strict";
const fmt=(x,d=1)=>new Intl.NumberFormat("bn-BD",{maximumFractionDigits:d}).format(x);
const read=(form,name)=>Number(form.elements.namedItem(name).value);
const bind=(id,output,calc)=>{
 const form=document.getElementById(id), result=document.getElementById(output);
 if(!form||!result)return;
 function refresh(){for(const label of form.querySelectorAll("label")){const i=label.querySelector("input"),o=label.querySelector("output");if(i&&o)o.value=fmt(Number(i.value),2);}result.textContent=calc(form);}
 form.addEventListener("input",refresh);form.addEventListener("reset",()=>setTimeout(refresh,0));form.addEventListener("submit",e=>e.preventDefault());refresh();
};
bind("transit-form","transit-result",f=>{
 const net=read(f,"revenue")+read(f,"benefit")-read(f,"cost")-read(f,"environment")-read(f,"risk"), r=read(f,"discount")/100,n=read(f,"years"), initial=read(f,"capital");
 const npv=net*(r===0?n:(1-Math.pow(1+r,-n))/r)-initial;
 return "নিট বার্ষিক "+fmt(net)+" কোটি; NPV "+fmt(npv)+" কোটি টাকা।";
});
bind("debt-form","debt-result",f=>{
 const P=read(f,"principal"),r=read(f,"interest")/100,n=read(f,"term"),fx=read(f,"fx");
 const annual=r===0?P/n:P*r/(1-Math.pow(1+r,-n));
 return "বার্ষিক কিস্তি "+fmt(annual)+" মিলিয়ন USD; "+fmt(annual*fx/10)+" কোটি টাকা।";
});
})();