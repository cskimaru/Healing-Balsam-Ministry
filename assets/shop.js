(()=>{
const S=window.SHOP||{items:{}},KEY='hbm-cart';
let cart={};try{cart=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
for(const id in cart)if(!S.items[id])delete cart[id];
const $=q=>document.querySelector(q),fab=$('.cart-fab'),panel=$('.cart'),bd=$('.cart-backdrop');
const kes=n=>'KES '+n.toLocaleString('en-KE');
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(cart))}catch(e){}};
function render(){
  const ids=Object.keys(cart),count=ids.reduce((a,i)=>a+cart[i],0);
  $('.cart-count').textContent=count;fab.hidden=!count;
  $('.cart-items').innerHTML=ids.length?ids.map(i=>{const p=S.items[i];return `<div class="citem"><div><b>${p.name}</b><br><small>${p.unit} · ${p.price==null?'Price on request':kes(p.price)}</small></div>
   <div class="qty"><button type="button" data-d="-1" data-i="${i}" aria-label="Less">−</button><span>${cart[i]}</span><button type="button" data-d="1" data-i="${i}" aria-label="More">+</button></div></div>`}).join(''):'<p class="cart-empty">Your order is empty.</p>';
  let t=0,unk=false;ids.forEach(i=>{const p=S.items[i].price;p==null?unk=true:t+=p*cart[i]});
  $('.cart-total').textContent=ids.length?(t?'Subtotal: '+kes(t)+(unk?' + items priced on request':''):'Prices will be confirmed on WhatsApp'):'';
  $('.cart-form').style.display=ids.length?'':'none';
}
let cat='all';const srch=$('.shop-search');
function filter(){const q=(srch&&srch.value||'').trim().toLowerCase();let n=0;
  document.querySelectorAll('.product').forEach(p=>{const ok=(cat==='all'||p.dataset.cat===cat)&&(!q||p.textContent.toLowerCase().includes(q));p.hidden=!ok;if(ok)n++});
  const nr=$('.no-results');if(nr)nr.hidden=n>0}
if(srch)srch.addEventListener('input',filter);
function open(o){panel.classList.toggle('open',o);panel.setAttribute('aria-hidden',!o);bd.hidden=!o}
document.addEventListener('click',e=>{
  const a=e.target.closest('.add');if(a){const id=a.dataset.id;cart[id]=(cart[id]||0)+1;save();render();a.textContent='Added ✓';setTimeout(()=>a.textContent='Add to order',1400);return}
  const q=e.target.closest('.qty button');if(q){const i=q.dataset.i;cart[i]+=+q.dataset.d;if(cart[i]<=0)delete cart[i];save();render();return}
  if(e.target.closest('.cart-fab'))open(true);
  if(e.target.closest('.cart-close')||e.target===bd)open(false);
  const c=e.target.closest('.chip');if(c){document.querySelectorAll('.chip').forEach(x=>x.classList.toggle('on',x===c));cat=c.dataset.f;filter()}
});
document.addEventListener('keydown',e=>{if(e.key==='Escape')open(false)});
$('.cart-form').addEventListener('submit',e=>{
  e.preventDefault();const d=new FormData(e.target);let t=0,unk=false;
  let m='*New shop order* (Healing Balsam website)\n\n';
  Object.keys(cart).forEach(i=>{const p=S.items[i];m+=`• ${cart[i]} × ${p.name} (${p.unit})`+(p.price!=null?` = ${kes(p.price*cart[i])}`:'')+'\n';p.price==null?unk=true:t+=p.price*cart[i]});
  if(t)m+=`\nSubtotal: ${kes(t)}${unk?' + items priced on request':''}\n`;
  m+=`\nName: ${d.get('name')}\nPhone: ${d.get('phone')}\nDelivery: ${d.get('delivery')}`+(d.get('location')?`\nLocation: ${d.get('location')}`:'')+`\n\nPlease confirm the total. I will pay via M-Pesa Till ${S.till}.`;
  window.open('https://wa.me/'+S.wa+'?text='+encodeURIComponent(m),'_blank','noopener');
  cart={};save();render();open(false);
});
render();
})();
