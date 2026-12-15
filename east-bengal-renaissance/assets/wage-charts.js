/* Adds controls and motion to the wage charts. Everything shown here is also in the static SVG, tables and captions. */
(function(){
  var bn=(document.documentElement.lang||'').indexOf('bn')===0;
  var D='০১২৩৪৫৬৭৮৯';
  function digits(s){return bn?String(s).replace(/[0-9]/g,function(d){return D[d]}):String(s)}
  function n(v){return digits(Math.round(v).toString().replace(/\B(?=(\d{3})+(?!\d))/g,','))}
  function f2(v){return digits(v.toFixed(2))}
  var T=bn?{both:'দুটোই',nom:'শুধু টাকার অঙ্ক',real:'শুধু কেনার ক্ষমতা',play:'▶ ৪০ বছর চালান',stop:'■ থামান',year:'বছর বাছুন',view:'রেখা দেখান'}
         :{both:'Both',nom:'Taka only',real:'Buying power only',play:'▶ Play 40 years',stop:'■ Stop',year:'Pick a year',view:'Show lines'};
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function onView(el,cb){
    if(!('IntersectionObserver' in window)){cb();return}
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){cb();io.disconnect()}})},{threshold:.35});
    io.observe(el);
  }
  function el(tag,attrs,text){var e=document.createElement(tag);for(var k in attrs)e.setAttribute(k,attrs[k]);if(text!=null)e.textContent=text;return e}

  function realChart(fig){
    var data=JSON.parse(fig.querySelector('.wc-data').textContent);
    var svg=fig.querySelector('svg'),rows=data.rows,base=rows[rows.length-1];
    var first=rows[0];
    function X(y){return data.L+(y-data.x0)/(data.x1-data.x0)*(data.R-data.L)}
    function Y(v){return data.B-v/data.ymax*(data.B-data.T)}
    var uid=fig.id||'wc';
    // view toggle
    var ctr=el('div',{'class':'wc-controls',role:'group','aria-label':T.view});
    var modes=[['both',T.both],['nom',T.nom],['real',T.real]],btns=[];
    modes.forEach(function(m){
      var b=el('button',{type:'button','aria-pressed':m[0]==='both'?'true':'false'},m[1]);
      b.addEventListener('click',function(){
        btns.forEach(function(x){x.setAttribute('aria-pressed','false')});b.setAttribute('aria-pressed','true');
        fig.classList.toggle('wc-hide-nom',m[0]==='real');fig.classList.toggle('wc-hide-real',m[0]==='nom');
      });btns.push(b);ctr.appendChild(b);
    });
    var play=el('button',{type:'button','aria-pressed':'false'},T.play);ctr.appendChild(play);
    // year scrubber
    var scrub=el('div',{'class':'wc-scrub'});
    var lab=el('label',{'for':uid+'-range'},T.year);
    var range=el('input',{type:'range',id:uid+'-range','class':'wc-range',min:first.y,max:base.y,step:1,value:first.y});
    scrub.appendChild(lab);scrub.appendChild(range);
    var out=el('p',{'class':'wc-readout','aria-live':'polite'});
    var stage=fig.querySelector('.wc-stage');
    stage.parentNode.insertBefore(ctr,stage);
    stage.parentNode.insertBefore(scrub,stage.nextSibling);
    scrub.parentNode.insertBefore(out,scrub.nextSibling);
    var cur=svg.querySelector('.wc-cursor'),guide=cur.querySelector('.wc-guide'),cr=cur.querySelector('.wc-cur-real'),cn=cur.querySelector('.wc-cur-nom');
    function show(y,quiet){
      var r=rows.filter(function(x){return x.y===+y})[0];if(!r)return;
      var x=X(r.y);svg.classList.add('wc-active');
      guide.setAttribute('x1',x);guide.setAttribute('x2',x);
      cr.setAttribute('cx',x);cr.setAttribute('cy',Y(r.r));cn.setAttribute('cx',x);cn.setAttribute('cy',Y(r.w));
      range.value=r.y;range.setAttribute('aria-valuetext',digits(r.y));
      var vs86=r.r-first.r, vsNew=17000-r.r;
      var html;
      if(bn){
        html='<strong>'+digits(r.y)+'</strong> ('+r.g+'): সর্বনিম্ন মজুরি <strong>'+n(r.w)+' টাকা</strong>। আজকের দামে এর কেনার ক্ষমতা <strong>'+n(r.r)+' টাকা</strong>। '+
          (r.y===first.y?'এটাই শুরুর মাপকাঠি।':(vs86<0?'১৯৮৬ সালের চেয়ে <span class="wc-bad">'+n(-vs86)+' টাকা কম</span>।':'১৯৮৬ সালের চেয়ে <span class="wc-good">'+n(vs86)+' টাকা বেশি</span>।'))+
          ' নতুন ১৭,০০০ টাকা এর চেয়ে '+n(Math.abs(vsNew))+' টাকা '+(vsNew>=0?'বেশি':'কম')+'।';
      }else{
        html='<strong>'+r.y+'</strong> ('+r.g+'): minimum wage <strong>Tk '+n(r.w)+'</strong>. At today’s prices it buys what <strong>Tk '+n(r.r)+'</strong> buys now. '+
          (r.y===first.y?'This is the starting benchmark.':(vs86<0?'That is <span class="wc-bad">Tk '+n(-vs86)+' less</span> than in 1986.':'That is <span class="wc-good">Tk '+n(vs86)+' more</span> than in 1986.'))+
          ' The new Tk 17,000 is Tk '+n(Math.abs(vsNew))+(vsNew>=0?' more.':' less.');
      }
      if(!quiet||out.innerHTML)out.innerHTML=html;
    }
    range.addEventListener('input',function(){stopPlay();show(range.value)});
    function fromPointer(ev){
      var pt=svg.createSVGPoint();pt.x=ev.clientX;pt.y=ev.clientY;
      var m=svg.getScreenCTM();if(!m)return;var p=pt.matrixTransform(m.inverse());
      var y=Math.round(data.x0+(p.x-data.L)/(data.R-data.L)*(data.x1-data.x0));
      y=Math.max(first.y,Math.min(base.y,y));stopPlay();show(y);
    }
    svg.addEventListener('pointermove',fromPointer);svg.addEventListener('pointerdown',fromPointer);
    var timer=null;
    function stopPlay(){if(timer){clearInterval(timer);timer=null;play.textContent=T.play;play.setAttribute('aria-pressed','false')}}
    play.addEventListener('click',function(){
      if(timer){stopPlay();return}
      var y=first.y;play.textContent=T.stop;play.setAttribute('aria-pressed','true');show(y);
      timer=setInterval(function(){y++;if(y>base.y){stopPlay();return}show(y)},reduce?900:380);
    });
    // draw-in
    var line=svg.querySelector('.wc-real');
    if(!reduce&&line.getTotalLength){
      var len=Math.ceil(line.getTotalLength());fig.style.setProperty('--len',len);fig.classList.add('wc-anim');
      onView(fig,function(){requestAnimationFrame(function(){fig.classList.add('wc-in')})});
    }
  }

  function monthlyChart(fig){
    var out=fig.querySelector('.wc-readout'),rows=[].slice.call(fig.querySelectorAll('.wc-row'));
    function pick(g){
      rows.forEach(function(r){r.classList.toggle('wc-on',r===g)});
      var p=+g.dataset.p,w=+g.dataset.w,m=g.dataset.m;
      out.innerHTML=bn?('<strong>'+m+' ২০২৬:</strong> দাম বেড়েছে <span class="wc-bad">'+f2(p)+'%</span>, মজুরি বেড়েছে '+f2(w)+'%। ১০,০০০ টাকার সংসারে মানে মাসে প্রায় <span class="wc-bad">'+n((p-w)*100)+' টাকার</span> কেনাকাটা কমে যাওয়া।')
                     :('<strong>'+m+' 2026:</strong> prices rose <span class="wc-bad">'+f2(p)+'%</span>, wages '+f2(w)+'%. For a household spending Tk 10,000 a month, that is roughly <span class="wc-bad">Tk '+n((p-w)*100)+'</span> of shopping lost each month.');
    }
    rows.forEach(function(g){g.addEventListener('click',function(){pick(g)});g.addEventListener('mouseenter',function(){pick(g)});g.addEventListener('focus',function(){pick(g)})});
    if(!reduce){
      rows.forEach(function(g){var p=g.querySelector('.wc-dot-p'),w=g.querySelector('.wc-dot-w');p.style.setProperty('--shift',(w.cx.baseVal.value-p.cx.baseVal.value)+'px')});
      fig.classList.add('wc-anim');onView(fig,function(){requestAnimationFrame(function(){fig.classList.add('wc-in')})});
    }
  }

  function poloChart(fig){
    var out=fig.querySelector('.wc-readout'),segs=[].slice.call(fig.querySelectorAll('.wc-seg')),svg=fig.querySelector('svg');
    function pick(s){segs.forEach(function(x){x.classList.toggle('wc-on',x===s)});svg.classList.add('wc-dim');out.innerHTML='<strong>'+s.dataset.name+':</strong> '+s.dataset.amt}
    segs.forEach(function(s){s.addEventListener('click',function(){pick(s)});s.addEventListener('mouseenter',function(){pick(s)});s.addEventListener('focus',function(){pick(s)})});
    svg.addEventListener('mouseleave',function(){svg.classList.remove('wc-dim');segs.forEach(function(x){x.classList.remove('wc-on')})});
    if(!reduce){fig.classList.add('wc-anim');onView(fig,function(){requestAnimationFrame(function(){fig.classList.add('wc-in')})})}
  }

  function init(){
    [].forEach.call(document.querySelectorAll('.wc-fig'),function(fig){
      try{var k=fig.getAttribute('data-wc');if(k==='real')realChart(fig);else if(k==='monthly')monthlyChart(fig);else if(k==='polo')poloChart(fig)}catch(e){/* static chart remains */}
    });
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
