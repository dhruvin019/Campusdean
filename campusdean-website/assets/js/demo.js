(function(){
  /* ---------- tabs ---------- */
  var tabs=document.querySelectorAll('.tab');
  tabs.forEach(function(t){t.addEventListener('click',function(){
    tabs.forEach(function(x){
      var on=x===t; x.setAttribute('aria-selected',on);
      document.getElementById(x.getAttribute('aria-controls')).hidden=!on;
    });
    CDcount(document.getElementById(t.getAttribute('aria-controls')));
  });});

  /* ---------- principal bars ---------- */
  var classes=[['6-A',96],['6-B',93],['7-A',95],['7-B',92],['8-A',97],['8-B',88],['9-A',94],['10-A',98]];
  document.getElementById('classbars').innerHTML=classes.map(function(c){
    return '<div class="rowbar"><span>'+c[0]+'</span><div class="track" data-track><i data-bar class="'+(c[1]<90?'lo':'')+'" style="width:'+c[1]+'%"></i></div><b data-count>'+c[1]+'%</b></div>';
  }).join('');

  /* ---------- attendance ---------- */
  var names=['Aarav Patel','Ananya Iyer','Arjun Joshi','Diya Sharma','Ishita Desai','Kabir Singh','Myra Khan','Reyansh Nair','Saanvi Reddy','Vihaan Mehta'];
  var present=names.map(function(n){return n!=='Arjun Joshi'&&n!=='Kabir Singh';});
  var roll=document.getElementById('roll'), msg=document.getElementById('attmsg');
  function drawRoll(){
    roll.innerHTML=names.map(function(n,i){
      return '<div class="stu"><span><small>'+String(i+1).padStart(2,'0')+'</small>'+n+'</span><div class="seg">'+
        '<button class="p" type="button" data-i="'+i+'" data-v="1" aria-pressed="'+present[i]+'">P</button>'+
        '<button class="a" type="button" data-i="'+i+'" data-v="0" aria-pressed="'+!present[i]+'">A</button></div></div>';
    }).join('');
    var c=present.filter(Boolean).length;
    document.getElementById('attcount').innerHTML='Present <span data-count>'+c+'</span> of <span data-count>'+names.length+'</span>';
  }
  roll.addEventListener('click',function(e){
    var b=e.target.closest('button'); if(!b)return;
    present[+b.dataset.i]=b.dataset.v==='1'; msg.textContent=''; drawRoll();
  });
  document.getElementById('allp').addEventListener('click',function(){present=present.map(function(){return true;});msg.textContent='';drawRoll();});
  document.getElementById('attsave').addEventListener('click',function(){
    var a=present.filter(function(p){return !p;}).length;
    msg.textContent=a?'Saved. Parents of '+a+' absent '+(a>1?'students':'student')+' would be alerted (demo, nothing sent).':'Saved. Everyone is present today (demo, nothing sent).';
  });
  drawRoll();

  /* ---------- fees ---------- */
  var fees=[
    ['Diya Sharma','7-B',8500,'30 Nov','Paid'],['Vihaan Mehta','7-B',8500,'30 Nov','Due'],
    ['Kabir Singh','8-A',9200,'15 Nov','Overdue'],['Saanvi Reddy','6-A',7800,'30 Nov','Paid'],
    ['Reyansh Nair','9-B',10400,'10 Nov','Overdue'],['Myra Khan','7-A',8500,'30 Nov','Due'],
    ['Ishita Desai','10-A',11200,'30 Nov','Paid'],['Arjun Joshi','8-B',9200,'30 Nov','Due']];
  var reminded={}, filter='All';
  function inr(n){return '₹'+n.toLocaleString('en-IN');}
  function drawFees(){
    var paid=0,tot=0; fees.forEach(function(f){tot+=f[2]; if(f[4]==='Paid')paid+=f[2];});
    document.getElementById('feesum').innerHTML='Collected <span data-count>'+inr(paid)+'</span> of <span data-count>'+inr(tot)+'</span>';
    document.getElementById('feebody').innerHTML=fees.map(function(f,i){
      if(filter!=='All'&&f[4]!==filter)return '';
      var act=f[4]==='Paid'?'<button class="small-btn" type="button" disabled>Receipt ready</button>':
        '<button class="small-btn" type="button" data-r="'+i+'"'+(reminded[i]?' disabled':'')+'>'+(reminded[i]?'Reminder sent':'Send reminder')+'</button>';
      return '<tr><td>'+f[0]+'</td><td>'+f[1]+'</td><td class="n" data-count>'+inr(f[2])+'</td><td>'+f[3]+'</td><td><span class="pill '+f[4]+'">'+f[4]+'</span></td><td>'+act+'</td></tr>';
    }).join('');
  }
  document.getElementById('feechips').addEventListener('click',function(e){
    var b=e.target.closest('.chip'); if(!b)return; filter=b.dataset.f;
    document.querySelectorAll('#feechips .chip').forEach(function(c){c.setAttribute('aria-pressed',c===b);}); drawFees(); CDcount(document.getElementById('p-fee'));
  });
  document.getElementById('feebody').addEventListener('click',function(e){
    var b=e.target.closest('button[data-r]'); if(!b)return; reminded[b.dataset.r]=true; drawFees();
  });
  drawFees();

  /* ---------- parent ---------- */
  var pay=document.getElementById('paybtn'), pm=document.getElementById('paymsg');
  pay.addEventListener('click',function(){
    pay.disabled=true; pay.textContent='Paid'; pm.textContent='Payment received. Receipt CD-4182 saved to your app (demo).';
  });

})();
