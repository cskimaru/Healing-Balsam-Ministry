document.addEventListener('DOMContentLoaded',()=>{
  const b=document.querySelector('.burger'),m=document.querySelector('.menu');
  if(b)b.addEventListener('click',()=>{const o=m.classList.toggle('open');b.setAttribute('aria-expanded',o)});
  const io='IntersectionObserver' in window?new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12}):null;
  document.querySelectorAll('.reveal').forEach(el=>io?io.observe(el):el.classList.add('in'));
  document.querySelectorAll('.give-amounts:not(.pay)').forEach(g=>g.addEventListener('click',e=>{
    if(!e.target.classList.contains('amt'))return;
    g.querySelectorAll('.amt').forEach(a=>a.classList.remove('on'));e.target.classList.add('on');
    const f=document.getElementById('amount');if(f)f.value=e.target.dataset.v||'';
  }));
  // Forms open WhatsApp with the message filled in (no server needed, nothing stored on the site).
  document.querySelectorAll('form[data-wa]').forEach(f=>f.addEventListener('submit',e=>{
    e.preventDefault();
    const d=new FormData(f);let msg='*'+(f.dataset.subject||'Website message')+'* (from the Healing Balsam website)\n';
    d.forEach((v,k)=>{if(v)msg+=k+': '+v+'\n'});
    window.open('https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(msg),'_blank','noopener');
    const n=f.querySelector('.notice');if(n)n.style.display='block';
  }));
  document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',()=>{
    const done=()=>{b.textContent='Copied ✓';setTimeout(()=>b.textContent='Copy',1800)};
    if(navigator.clipboard)navigator.clipboard.writeText(b.dataset.copy).then(done,()=>{});else done();
  }));
  const y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
});
// Event status badges: <span class="live" data-start="2026-11-29" data-end="2026-12-05">
document.addEventListener('DOMContentLoaded',()=>{
  const today=new Date();today.setHours(0,0,0,0);
  document.querySelectorAll('[data-start][data-end]').forEach(el=>{
    const s=new Date(el.dataset.start+'T00:00:00'),e=new Date(el.dataset.end+'T23:59:59');
    if(today>e){el.textContent='Recently held';el.className='live past'}
    else if(today<s){el.textContent='Upcoming';el.className='live upcoming'}
    else{el.textContent='Happening now';el.className='live'}
  });
});
