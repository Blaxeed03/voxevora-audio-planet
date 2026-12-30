
if(Date.now()>=Date.parse('2027-01-01T00:00:00+01:00')){document.querySelectorAll('.promo').forEach(x=>x.textContent=x.dataset.full);document.querySelectorAll('.promo-note').forEach(x=>x.remove())}
document.querySelectorAll('[data-zoom]').forEach(b=>b.onclick=()=>{const d=document.getElementById('lb'),i=d.querySelector('img');i.src=b.querySelector('img').src;i.alt=b.querySelector('img').alt;d.showModal()});
const lb=document.getElementById('lb');if(lb)lb.onclick=()=>lb.close();
document.querySelectorAll('.filters button').forEach(b=>b.onclick=()=>{document.querySelectorAll('.filters button').forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelectorAll('.card[data-cat]').forEach(c=>c.hidden=b.dataset.f!=='tutti'&&c.dataset.cat!==b.dataset.f)});
const R=document.getElementById('route');
if(R){const D=JSON.parse(R.dataset.d);let s=0,t=2;const out=R.querySelector('.result div');
const paint=()=>{R.querySelectorAll('[data-s]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.s===s));R.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.t===t));
const a=D[s],z=D[t];out.innerHTML=s===t?'<b>Scegli due formati diversi</b><small>Origine e destinazione coincidono.</small>':'<b>'+a[0]+' → '+z[0]+'</b><small>Legge '+a[1]+' · crea '+z[2]+(z[3]?' · '+z[3]:'')+(a[3+1]?' · '+a[4]:'')+'</small>'};
R.addEventListener('click',e=>{const b=e.target.closest('[data-s],[data-t]');if(!b)return;if(b.dataset.s!==undefined)s=+b.dataset.s;else t=+b.dataset.t;paint()});paint()}
const P=document.getElementById('player');
if(P){const slug=P.dataset.slug,mk=k=>{const a=new Audio();a.preload='metadata';a.loop=true;a.src='../demos/'+slug+'-'+k+'.mp3';return a},on=mk('on'),off=mk('off');
let n=0,cur=on;const sw=P.querySelectorAll('.switch button'),play=P.querySelector('.play'),seek=P.querySelector('input'),msg=P.querySelector('.msg');
const ready=()=>{if(++n<2)return;sw.forEach(b=>b.disabled=false);P.querySelector('.playbar').hidden=false;msg.textContent='Stesso brano, stesso punto: passa da ON a OFF mentre suona.'};
on.onloadedmetadata=ready;off.onloadedmetadata=ready;
sw.forEach(b=>b.onclick=()=>{const nx=b.dataset.k==='on'?on:off;if(nx!==cur){const playing=!cur.paused;nx.currentTime=cur.currentTime;cur.pause();cur=nx;if(playing)cur.play()}sw.forEach(x=>x.setAttribute('aria-pressed',x===b))});
play.onclick=()=>{cur.paused?cur.play():cur.pause();play.textContent=cur.paused?'Ascolta':'Pausa'};
[on,off].forEach(a=>a.ontimeupdate=()=>{if(a===cur)seek.value=a.currentTime/a.duration*100||0});seek.oninput=()=>cur.currentTime=seek.value/100*cur.duration}

document.addEventListener('click',e=>{document.querySelectorAll('details.shop[open]').forEach(d=>{if(!d.contains(e.target)||e.target.closest('.shopmenu a'))d.open=false})});
document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('details.shop[open]').forEach(d=>{d.open=false;d.querySelector('summary').focus()})});

document.querySelectorAll('.suono audio').forEach(a=>a.addEventListener('play',()=>document.querySelectorAll('.suono audio').forEach(b=>{if(b!==a)b.pause()})));
