
{const st=document.querySelector('.stage'),t=st&&st.querySelector('.talk')
if(t){const tags=[...st.querySelectorAll('.tag')],p=t.querySelector('p'),a=t.querySelector('a')
const shut=()=>{t.hidden=true;tags.forEach(x=>x.setAttribute('aria-expanded',false))}
tags.forEach(b=>b.addEventListener('click',()=>{const was=b.getAttribute('aria-expanded')==='true';shut();if(was)return
b.setAttribute('aria-expanded',true);t.dataset.who=b.dataset.tag;t.style.setProperty('--y',b.style.top||'38%');p.textContent=b.dataset.say;a.href=b.dataset.href;a.textContent='رزومه‌ی '+b.textContent.trim();t.hidden=false;st.dispatchEvent(new CustomEvent('talk',{detail:+b.dataset.tag}))}))
document.addEventListener('keydown',e=>{if(e.key==='Escape')shut()})}}
{const kit=document.querySelector('.kit')
if(kit){const say=JSON.parse(document.getElementById('say').textContent),b=kit.querySelector('.bubble'),h=b.querySelector('h3'),p=b.querySelector('p'),a=b.querySelector('a')
const pick=(s,mark)=>{const k=s.dataset.k;for(const o of kit.querySelectorAll('.slot'))o.setAttribute('aria-pressed',o===s)
h.textContent=s.textContent.trim();h.dir=s.dir;p.textContent=say[k]
const hits=[...document.querySelectorAll('[data-for]')].filter(e=>e.dataset.for.split(' ').includes(k))
document.querySelectorAll('.hit').forEach(e=>e.classList.remove('hit'));if(mark)hits.forEach(e=>e.classList.add('hit'))
a.hidden=!hits.length;if(hits.length)a.href='#'+hits[0].id}
kit.addEventListener('click',e=>{const s=e.target.closest('.slot');if(s)pick(s,true)});pick(kit.querySelector('.slot'),false)
a.addEventListener('click',()=>pick(kit.querySelector('[aria-pressed=true]'),true))
const links=[...document.querySelectorAll('.sub a')],io=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting)links.forEach(l=>l.classList.toggle('on',l.hash==='#'+e.target.id))},{rootMargin:'-30% 0px -60% 0px'})
document.querySelectorAll('.cv .sec').forEach(s=>io.observe(s))}}
