
const q=document.getElementById('q'),cards=[...document.querySelectorAll('.card')],
chips=[...document.querySelectorAll('.chip')],count=document.getElementById('count'),
empty=document.getElementById('empty');let group='All';
function apply(){const term=q.value.trim().toLowerCase();let shown=0;
for(const c of cards){const ok=(group==='All'||c.dataset.group===group)&&
(!term||c.dataset.search.includes(term));c.style.display=ok?'':'none';if(ok)shown++}
count.textContent=shown+' of '+cards.length+' skills';empty.style.display=shown?'none':'block'}
q.addEventListener('input',apply);
for(const chip of chips)chip.addEventListener('click',()=>{group=chip.dataset.group;
chips.forEach(c=>c.setAttribute('aria-pressed',c===chip?'true':'false'));apply()});
document.addEventListener('click',async e=>{const b=e.target.closest('button.copy');if(!b)return;
try{await navigator.clipboard.writeText(b.dataset.copy);const old=b.textContent;
b.textContent='Copied';setTimeout(()=>b.textContent=old,1600)}catch(_){b.textContent='Copy failed'}});
apply();
