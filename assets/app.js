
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
if(P){const mk=()=>{const a=new Audio();a.preload='metadata';a.loop=true;return a},on=mk(),off=mk();
let n=0,cur=on,go=false;const sw=P.querySelectorAll('.switch button'),play=P.querySelector('.play'),seek=P.querySelector('input'),msg=P.querySelector('.msg'),bar=P.querySelector('.playbar');
const pick=k=>{cur=k==='on'?on:off;sw.forEach(x=>x.setAttribute('aria-pressed',x.dataset.k===k))};
const load=(slug,o)=>{on.pause();off.pause();n=0;sw.forEach(b=>b.disabled=true);bar.hidden=true;msg.textContent='Carico la demo...';pick('on');seek.value=0;play.textContent='Ascolta';on.src='../demos/'+slug+'-on.mp3';off.src='../demos/'+(o||slug)+'-off.mp3'};
const ready=()=>{if(++n<2)return;sw.forEach(b=>b.disabled=false);bar.hidden=false;msg.textContent='Stesso brano, stesso punto: passa da ON a OFF mentre suona.';if(go){go=false;cur.play();play.textContent='Pausa'}};
on.onloadedmetadata=ready;off.onloadedmetadata=ready;[on,off].forEach(a=>a.onerror=()=>{msg.textContent='La demo non si carica. Ricarica la pagina.'});
sw.forEach(b=>b.onclick=()=>{const old=cur,playing=!old.paused;pick(b.dataset.k);if(old!==cur){cur.currentTime=old.currentTime;old.pause();if(playing)cur.play()}});
play.onclick=()=>{cur.paused?cur.play():cur.pause();play.textContent=cur.paused?'Ascolta':'Pausa'};
[on,off].forEach(a=>a.ontimeupdate=()=>{if(a===cur)seek.value=a.currentTime/a.duration*100||0});seek.oninput=()=>cur.currentTime=seek.value/100*cur.duration;
const D=document.querySelectorAll('[data-demo]');D.forEach(b=>b.onclick=()=>{D.forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelector('.nota-demo').textContent=b.dataset.nota;go=true;load(b.dataset.demo,b.dataset.off)});
load(P.dataset.slug,P.dataset.off)}

document.addEventListener('click',e=>{document.querySelectorAll('details.shop[open]').forEach(d=>{if(!d.contains(e.target)||e.target.closest('.shopmenu a'))d.open=false})});
document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('details.shop[open]').forEach(d=>{d.open=false;d.querySelector('summary').focus()})});

document.querySelectorAll('.suono audio').forEach(a=>a.addEventListener('play',()=>document.querySelectorAll('.suono audio').forEach(b=>{if(b!==a)b.pause()})));
