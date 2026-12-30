/* Scroll-driven hero controller: scroll position -> smoothed progress p (0..1) -> CSS variables + particle canvas. No timers, no playback. */
(function(){
  var S=document.getElementById('story'), track=document.getElementById('sx-track'), hero=document.getElementById('top');
  if(!S||!track||!hero) return;
  var nav=document.querySelector('.nav'), docsEl=document.getElementById('sx-docs'), cv=document.getElementById('sx-cv'), ctx=cv.getContext&&cv.getContext('2d');
  var lap=document.getElementById('sx-laptop'), mods=document.getElementById('sx-mods'), lines=document.getElementById('sx-lines'), rig=S.querySelector('.sx-rig');
  var counters=[].slice.call(S.querySelectorAll('[data-to]'));
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;

  function clamp01(v){return v<0?0:v>1?1:v;}
  function seg(p,a,b){return clamp01((p-a)/(b-a));}
  function ease(u){return u*u*(3-2*u);}

  var IC={
    user:'M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8M19 8v6M22 11h-6',
    check:'M9 11l3 3L22 4M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11',
    rupee:'M6 4h12M6 9h12M6 4c6 0 8 2 8 5s-3 5-8 5l7 6',
    file:'M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M8 13h8M8 17h8',
    msg:'M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z',
    cal:'M3 6h18v15H3zM3 10h18M8 2v4M16 2v4',
    chart:'M3 3v18h18M7 15l4-4 3 3 5-6',
    users:'M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8',
    folder:'M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z'
  };
  /* k type, h title, ln lines, st stamp, lb chip label, ic icon; desktop l/t/r, mobile ml/mt/mr */
  var DOCS=[
    {k:'form',h:'Admission Form',ln:['Name: Aarav Patel','Class: VII-B','Parent: R. Patel'],st:'',lb:'Admissions',ic:'user',l:4,t:24,r:-9,ml:4,mt:18,mr:-8},
    {k:'tc',h:'Transfer Cert.',ln:['Name: Kabir Singh','Class: VIII','Sign: ______'],st:'',lb:'Reports',ic:'chart',l:12,t:11,r:6,ml:38,mt:22,mr:5},
    {k:'book',h:'Attendance Reg.',ln:['7-B   Nov 2026','Aarav / / x / /','Diya  / / / x /'],st:'',lb:'Attendance',ic:'check',l:19,t:50,r:5,ml:72,mt:17,mr:7},
    {k:'receipt',h:'Fee Receipt 4182',ln:['Diya Sharma','Rs. 8,500 /-','Tuition Q3'],st:'PAID',lb:'Fees',ic:'rupee',l:4,t:58,r:-4,ml:8,mt:42,mr:4},
    {k:'folder',h:'Student File',ln:['Roll 14 / VII-B','Aarav Patel','Docs: 6 pages'],st:'',lb:'Records',ic:'folder',l:36,t:64,r:-5,ml:40,mt:46,mr:-6},
    {k:'tt',h:'Exam Timetable',ln:['Mon  Maths','Tue  Science','Wed  Hindi'],st:'',lb:'Timetable',ic:'cal',l:52,t:68,r:4,ml:70,mt:40,mr:-5},
    {k:'card',h:'Report Card',ln:['Maths 78  Sci 82','Eng 71  Hindi 80','Total 311 / 400'],st:'',lb:'Results',ic:'file',l:76,t:22,r:8,ml:3,mt:66,mr:-4},
    {k:'letter',h:'Leave Letter',ln:['Respected Sir,','My son is unwell.','Date: 18/11'],st:'',lb:'Parents',ic:'msg',l:83,t:52,r:-7,ml:36,mt:70,mr:7},
    {k:'roster',h:'Staff Roster',ln:['Mrs. Joshi  Sci','Mr. Nair  Maths','Ms. Iyer  Eng'],st:'',lb:'Teachers',ic:'users',l:63,t:36,r:-3,ml:70,mt:64,mr:-7}
  ];
  docsEl.innerHTML=DOCS.map(function(d,i){
    return '<div class="sx-doc sx-t-'+d.k+'" style="--x0:'+d.l+'%;--y0:'+d.t+'%;--rn:'+d.r+';--mx0:'+d.ml+'%;--my0:'+d.mt+'%;--mrn:'+d.mr+';--i:'+i+';--fd:'+(6+i%4)+'s;--fdl:-'+(i*0.7).toFixed(1)+'s">'+
      '<div class="sx-doc-in"><div class="sx-pf"><h4>'+d.h+'</h4>'+d.ln.map(function(x){return '<div>'+x+'</div>';}).join('')+(d.st?'<span class="sx-stamp">'+d.st+'</span>':'')+'</div>'+
      '<div class="sx-df"><svg viewBox="0 0 24 24"><path d="'+IC[d.ic]+'"/></svg><span>'+d.lb+'</span></div></div></div>';
  }).join('');
  var docs=[].slice.call(docsEl.children);

  /* ---- fixed random seeds so scrubbing forward and back always draws the same particles ---- */
  var seeds=[], bursts=[], tx=0, ty=0, dpr=1, W=0, H=0, narrow=false;
  DOCS.forEach(function(d,i){for(var k=0;k<9;k++){seeds.push({i:i,k:k,a:Math.random()-.5,b:Math.random()-.5,c:Math.random()-.5,d:Math.random()-.5,e:Math.random()-.5,f:Math.random()-.5,
    s:i*.05+Math.random()*.15,du:.25+Math.random()*.2,sz:10+Math.random()*14,col:Math.floor(Math.random()*3),P:null});}});
  for(var q=0;q<36;q++) bursts.push({ang:Math.random()*6.283,dist:80+Math.random()*240,d:Math.random()*.25,sz:8+Math.random()*10,col:Math.floor(Math.random()*3)});
  var COL=[[240,84,68],[255,160,145],[255,238,222]], SPR=COL.map(function(c){
    var k=document.createElement('canvas'); k.width=k.height=32; var g=k.getContext('2d'), gr=g.createRadialGradient(16,16,0,16,16,16);
    gr.addColorStop(0,'rgba('+c+',1)'); gr.addColorStop(.35,'rgba('+c+',.4)'); gr.addColorStop(1,'rgba('+c+',0)');
    g.fillStyle=gr; g.fillRect(0,0,32,32); return k;
  });

  /* ---- layout: centre target, per-document offsets, canvas size, connector lines ---- */
  var lastKey='';
  function layout(){
    if(nav) track.style.setProperty('--nav-h',nav.offsetHeight+'px');
    W=S.clientWidth; H=S.clientHeight; narrow=W<=640;
    tx=rig.offsetLeft+lap.offsetLeft+lap.offsetWidth/2; ty=rig.offsetTop+lap.offsetTop+lap.offsetHeight/2;
    docs.forEach(function(el){
      el.style.setProperty('--dx',(tx-(el.offsetLeft+el.offsetWidth/2))+'px');
      el.style.setProperty('--dy',(ty-(el.offsetTop+el.offsetHeight/2))+'px');
    });
    seeds.forEach(function(s){
      var el=docs[s.i], x0=el.offsetLeft+el.offsetWidth/2, y0=el.offsetTop+el.offsetHeight/2;
      var sx=x0+s.a*el.offsetWidth*.8, sy=y0+s.b*el.offsetHeight*.8, ex=tx+s.c*30, ey=ty+s.d*20;
      s.P={sx:sx,sy:sy,ex:ex,ey:ey,mx:(sx+ex)/2+s.e*160,my:(sy+ey)/2+s.f*160-40};
    });
    dpr=Math.min(window.devicePixelRatio||1,2); cv.width=Math.round(W*dpr); cv.height=Math.round(H*dpr);
    lastKey=''; buildLines();
  }
  function buildLines(){
    lines.setAttribute('viewBox','0 0 '+rig.clientWidth+' '+rig.clientHeight);
    if(narrow){lines.innerHTML='';return;}
    var L=lap.offsetLeft,T=lap.offsetTop,LW=lap.offsetWidth,LH=lap.offsetHeight,out='';
    [].forEach.call(mods.children,function(c,i){
      var side=c.getAttribute('data-side'), cx=c.offsetLeft+c.offsetWidth/2, cy=c.offsetTop+c.offsetHeight/2, x1,y1,x2,y2,d;
      if(side==='b'){x1=cx;y1=c.offsetTop;x2=cx;y2=T+LH*.98;d='M'+x1+' '+y1+' L'+x2+' '+y2;}
      else{
        y1=cy; y2=Math.max(T+LH*.2,Math.min(T+LH*.7,cy));
        if(side==='l'){x1=c.offsetLeft+c.offsetWidth;x2=L;}else{x1=c.offsetLeft;x2=L+LW;}
        var xm=(x1+x2)/2; d='M'+x1+' '+y1+' C'+xm+' '+y1+' '+xm+' '+y2+' '+x2+' '+y2;
      }
      out+='<path pathLength="1" d="'+d+'" style="--mi:'+i+'"/>';
      if(!reduce) out+='<circle r="3"><animateMotion dur="2.8s" begin="'+(i*.35).toFixed(2)+'s" repeatCount="indefinite" path="'+d+'"/></circle>';
    });
    lines.innerHTML=out;
  }

  /* ---- particle canvas: a pure function of scroll progress ---- */
  function drawFX(ga,b){
    if(!ctx) return;
    var key=ga.toFixed(4)+'|'+b.toFixed(4);
    if(key===lastKey) return; lastKey=key;
    ctx.setTransform(1,0,0,1,0,0); ctx.clearRect(0,0,cv.width,cv.height);
    if(ga<=0&&b<=0) return;
    ctx.setTransform(dpr,0,0,dpr,0,0); ctx.globalCompositeOperation='lighter';
    if(ga>0&&ga<1){
      seeds.forEach(function(s){
        if(narrow&&s.k%2) return;
        var u=(ga-s.s)/s.du; if(u<=0||u>=1||!s.P) return;
        var e=u<.5?2*u*u:1-Math.pow(-2*u+2,2)/2, P=s.P;
        for(var j=0;j<4;j++){
          var v=Math.max(0,e-j*.035), iv=1-v, x=iv*iv*P.sx+2*iv*v*P.mx+v*v*P.ex, y=iv*iv*P.sy+2*iv*v*P.my+v*v*P.ey, sz=s.sz*(1-j*.18);
          ctx.globalAlpha=(1-j/4)*(u>.85?(1-u)/.15:1)*.9;
          ctx.drawImage(SPR[s.col],x-sz/2,y-sz/2,sz,sz);
        }
      });
    }
    if(b>0&&b<1){
      ctx.globalAlpha=(1-b)*.8; ctx.strokeStyle='rgba(240,84,68,1)'; ctx.lineWidth=2;
      ctx.beginPath(); ctx.arc(tx,ty,ease(b)*Math.min(W,H)*.6,0,6.283); ctx.stroke();
      bursts.forEach(function(p,n){
        if(narrow&&n%2) return;
        var u=clamp01((b-p.d)/(1-p.d)); if(u<=0||u>=1) return;
        var r=ease(u)*p.dist; ctx.globalAlpha=(1-u)*.9;
        ctx.drawImage(SPR[p.col],tx+Math.cos(p.ang)*r-p.sz/2,ty+Math.sin(p.ang)*r-p.sz/2,p.sz,p.sz);
      });
    }
    ctx.globalAlpha=1;
  }

  /* ---- counters ---- */
  function fmt(v,dec){return Number(v).toLocaleString('en-IN',{minimumFractionDigits:dec,maximumFractionDigits:dec});}
  function setCounts(p){counters.forEach(function(el){
    var dec=+(el.dataset.dec||0), t=(el.dataset.pre||'')+fmt(+el.dataset.to*p,dec)+(el.dataset.suf||'');
    if(el._t!==t){el._t=t;el.textContent=t;}
  });}

  /* ---- render one frame for progress p and intro value iv ---- */
  function render(p,iv){
    var inn=ease(iv);
    var ga=seg(p,.04,.38), bgc=ease(seg(p,.2,.38)), gridv=ease(seg(p,.28,.46)), b=seg(p,.34,.5), glw=ease(seg(p,.46,.62)),
        lp=ease(seg(p,.42,.58)), cnt=ease(seg(p,.5,.68)), bp=seg(p,.52,.7), lnp=seg(p,.54,.72), mc=seg(p,.5,.72),
        pb=ease(seg(p,.74,.9)), fin=ease(seg(p,.78,.9));
    var c1=(1-seg(p,.16,.24))*inn, c2=seg(p,.26,.32)*(1-seg(p,.5,.56)), c3=seg(p,.56,.62)*(1-seg(p,.72,.78));
    var hint=ease(clamp01((iv-.6)/.4))*(1-seg(p,0,.05));
    var st=S.style, set=function(n,v){st.setProperty(n,(+v).toFixed(4));};
    set('--in',inn); set('--p',p); set('--bgc',bgc); set('--gridv',gridv); set('--glw',glw); set('--lp',lp); set('--bp',bp); set('--lnp',lnp);
    set('--mc',mc); set('--pb',pb); set('--fin',fin); set('--c1',c1); set('--c2',c2); set('--c3',c3); set('--hint',hint);
    for(var i=0;i<docs.length;i++){docs[i].style.setProperty('--l',ease(clamp01((ga-i*.05)/.6)).toFixed(4));}
    S.classList.toggle('sx-finon',fin>.01);
    S.classList.toggle('sx-nodrift',ga>=.98);
    setCounts(cnt);
    drawFX(ga,b);
  }

  /* ---- scroll -> progress, eased with a short follow so every wheel notch glides ---- */
  function readP(){
    var r=track.getBoundingClientRect(), stick=parseFloat(getComputedStyle(hero).top)||0, travel=r.height-hero.offsetHeight;
    return travel<=0?1:clamp01((stick-r.top)/travel);
  }
  var target=0, cur=0, raf=0, last=0, introStart=performance.now(), iv=0;
  function tick(t){
    raf=0; var dt=Math.min(.05,(t-last)/1000)||.016; last=t;
    iv=Math.min(1,(t-introStart)/1500);
    cur+=(target-cur)*(1-Math.exp(-dt*9)); if(Math.abs(target-cur)<.0005) cur=target;
    render(cur,iv);
    if(cur!==target||iv<1) raf=requestAnimationFrame(tick);
  }
  function kick(){if(!raf){last=performance.now();raf=requestAnimationFrame(tick);}}

  layout();
  if(reduce){render(1,1);return;}
  track.classList.add('sx-js'); layout();
  target=readP(); cur=target; render(cur,0); kick();
  window.addEventListener('scroll',function(){target=readP();kick();},{passive:true});
  window.addEventListener('load',function(){layout();target=readP();kick();});
  var rt; window.addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(function(){layout();target=readP();kick();},150);});
  if('IntersectionObserver' in window){
    new IntersectionObserver(function(es){es.forEach(function(e){
      if(lines.pauseAnimations){e.isIntersecting?lines.unpauseAnimations():lines.pauseAnimations();}
    });},{threshold:0}).observe(S);
  }
})();
