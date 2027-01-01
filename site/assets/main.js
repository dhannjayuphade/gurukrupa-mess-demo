(()=>{
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const root=document.documentElement; root.classList.replace('no-js','js');
const btn=$('.menu-btn'), nav=$('#nav'), head=$('header');
const close=()=>{nav.classList.remove('open');btn.setAttribute('aria-expanded','false')};
btn.addEventListener('click',()=>{const o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
nav.addEventListener('click',e=>{if(e.target.closest('a'))close()});
addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){close();btn.focus()}});
addEventListener('scroll',()=>head.classList.toggle('scrolled',scrollY>10),{passive:true});
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -40px'});$$('.reveal').forEach(x=>io.observe(x))}
else $$('.reveal').forEach(x=>x.classList.add('in'));
/* आत्ता उघडे आहे का (भारतीय वेळ) */
const C=window.SITE, t=new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Kolkata',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).format(new Date());
$$('.status').forEach(s=>s.textContent=(t>=C.open&&t<C.close)?'● आत्ता उघडे आहे':'○ आत्ता बंद · सकाळी ८:३० ला उघडेल');
const dlg=$('dialog');
$$('.gal button').forEach(b=>b.addEventListener('click',()=>{const i=$('img',b),d=$('img',dlg);d.src=i.src;d.alt=i.alt;dlg.showModal()}));
dlg&&dlg.addEventListener('click',e=>{if(e.target===dlg||e.target.closest('button'))dlg.close()});
/* चौकशी फॉर्म */
const f=$('#enquiry'); if(!f) return;
const note=$('.note',f), send=$('[type=submit]',f);
const rules={name:v=>v.length>=2?'':'तुमचे नाव लिहा.',phone:v=>/^(\+?91)?[6-9]\d{9}$/.test(v.replace(/[\s-]/g,''))?'':'१० अंकी मोबाईल नंबर लिहा.',area:v=>v.length>=2?'':'परिसर लिहा.'};
const check=n=>{const el=f.elements[n],m=rules[n](el.value.trim());el.setAttribute('aria-invalid',!!m);$('#e-'+n).textContent=m;return !m};
Object.keys(rules).forEach(n=>f.elements[n].addEventListener('blur',()=>f.elements[n].value&&check(n)));
const say=(c,h)=>{note.className='note '+c;note.textContent=h};
f.addEventListener('submit',async e=>{e.preventDefault();
 const bad=Object.keys(rules).filter(n=>!check(n)); if(bad.length){say('bad','कृपया खुणा केलेली माहिती दुरुस्त करा.');f.elements[bad[0]].focus();return}
 const d=Object.fromEntries(new FormData(f));
 const msg=`नमस्कार, मला चौकशी करायची आहे.\nनाव: ${d.name}\nफोन: ${d.phone}\nपरिसर: ${d.area}\nकाय हवे: ${d.plan}\nसंदेश: ${d.message||'-'}`;
 send.disabled=true;send.textContent='पाठवत आहे…';
 try{
  if(C.endpoint){const r=await fetch(C.endpoint,{method:'POST',headers:{Accept:'application/json'},body:new FormData(f)});if(!r.ok)throw 0;say('ok','चौकशी पोहोचली. धन्यवाद!');f.reset()}
  else if(C.wa){const u=`https://wa.me/${C.wa}?text=${encodeURIComponent(msg)}`;window.open(u,'_blank','noopener');say('ok','WhatsApp मध्ये Send दाबल्यावरच चौकशी पोहोचेल. ');const a=document.createElement('a');a.href=u;a.target='_blank';a.rel='noopener';a.textContent='WhatsApp उघडले नाही? इथे दाबा';note.append(a)}
  else throw 0;
 }catch{say('bad','चौकशी पाठवता आली नाही. कृपया '+C.phone+' वर फोन करा.')}
 send.disabled=false;send.textContent='चौकशी पाठवा';
});
})();
