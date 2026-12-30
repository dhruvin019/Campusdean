/* Shared by every page: menus, count-from-zero numbers, growing bars, demo request forms, client filter. */
(function(){
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var DUR=1500, tokens=new WeakMap();

  /* Any element with data-count animates from 0 to the number it contains: 1,200+  ₹12,48,500  94.2%  6 min */
  function parts(el){
    var full=el.dataset.final||(el.dataset.final=el.textContent), m=full.match(/^([^\d]*)([\d,]+(?:\.\d+)?)([\s\S]*)$/);
    if(!m) return null;
    return {full:full,pre:m[1],suf:m[3],to:parseFloat(m[2].replace(/,/g,'')),dec:(m[2].split('.')[1]||'').length};
  }
  function text(p,v){return p.pre+v.toLocaleString('en-IN',{minimumFractionDigits:p.dec,maximumFractionDigits:p.dec})+p.suf;}
  function count(el){
    var p=parts(el); if(!p) return;
    if(reduce){el.textContent=p.full;return;}
    var id={}, t0=performance.now(); tokens.set(el,id); el.textContent=text(p,0);
    (function step(){
      if(tokens.get(el)!==id) return;
      var u=Math.min(1,(performance.now()-t0)/DUR);
      if(u>=1){el.textContent=p.full;return;}
      el.textContent=text(p,p.to*(1-Math.pow(1-u,3))); requestAnimationFrame(step);
    })();
    setTimeout(function(){if(tokens.get(el)===id) el.textContent=p.full;},DUR+300);
  }
  function grow(el){if(!reduce&&el.animate) el.animate([{width:0},{width:el.style.width}],{duration:DUR,easing:'cubic-bezier(.2,.7,.2,1)'});}
  function run(el){el.hasAttribute('data-count')?count(el):grow(el);}
  var SEL='[data-count],[data-bar]';
  window.CDcount=function(root){[].forEach.call(root.querySelectorAll(SEL),run);};
  if(!reduce&&'IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.unobserve(e.target);if(!tokens.has(e.target)) run(e.target.firstElementChild&&e.target.hasAttribute('data-track')?e.target.firstElementChild:e.target);}});},{threshold:.4});
    document.querySelectorAll('[data-count]').forEach(function(el){var p=parts(el); if(p){el.textContent=text(p,0);io.observe(el);}});
    document.querySelectorAll('[data-track]').forEach(function(el){io.observe(el);});
    addEventListener('beforeprint',function(){document.querySelectorAll('[data-final]').forEach(function(el){tokens.delete(el);el.textContent=el.dataset.final;});});
  }

  /* menus */
  var nav=document.querySelector('.nav'), mb=nav.querySelector('.menu-btn');
  function closeDrops(except){nav.querySelectorAll('.has').forEach(function(h){if(h!==except){h.classList.remove('open');h.querySelector('.chev').setAttribute('aria-expanded','false');}});}
  function closeMenu(){nav.classList.remove('open');mb.setAttribute('aria-expanded','false');closeDrops();}
  mb.addEventListener('click',function(){mb.setAttribute('aria-expanded',nav.classList.toggle('open'));});
  nav.addEventListener('click',function(e){
    var c=e.target.closest('.chev');
    if(c){var h=c.closest('.has');closeDrops(h);c.setAttribute('aria-expanded',h.classList.toggle('open'));}
    else if(e.target.closest('ul a')) closeMenu();
  });
  document.addEventListener('click',function(e){if(!nav.contains(e.target)) closeMenu();});
  document.addEventListener('keydown',function(e){if(e.key==='Escape') closeMenu();});

  /* demo request: opens the visitor's email app, nothing is sent from the page */
  document.querySelectorAll('form[data-demo]').forEach(function(f){
    var out=f.querySelector('.msg');
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var miss=[].filter.call(f.elements,function(x){return x.required&&!x.value.trim();})[0];
      if(miss){out.style.color='var(--bad)';out.textContent='Please fill in: '+miss.dataset.label+'.';miss.focus();return;}
      var body=[].filter.call(f.elements,function(x){return x.dataset.label&&x.value.trim();}).map(function(x){return x.dataset.label+': '+x.value.trim();}).join('\n');
      out.style.color='var(--good)';out.textContent='Thanks. Send the email that opens to finish your request, or call +91 92 28 28 28 56.';
      location.href='mailto:info@campusdean.com?subject='+encodeURIComponent('CAMPUSDEAN demo request')+'&body='+encodeURIComponent(body);
    });
  });

  /* clients page */
  var q=document.getElementById('cq'), chips=document.getElementById('cchips');
  if(q&&chips){
    var region='All', items=[].slice.call(document.querySelectorAll('#clist li')), none=document.getElementById('cnone');
    var apply=function(){var t=q.value.trim().toLowerCase(),n=0;items.forEach(function(li){var ok=(region==='All'||li.dataset.r===region)&&li.textContent.toLowerCase().indexOf(t)>-1;li.hidden=!ok;if(ok)n++;});none.hidden=n>0;};
    q.addEventListener('input',apply);
    chips.addEventListener('click',function(e){var b=e.target.closest('.chip');if(!b)return;region=b.dataset.r;chips.querySelectorAll('.chip').forEach(function(c){c.setAttribute('aria-pressed',c===b);});apply();});
  }
})();
