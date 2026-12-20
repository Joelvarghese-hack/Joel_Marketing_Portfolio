/* Work archive: filter chips (gliding pill), search that unrolls from its icon, grid/list toggle that squashes */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.wa');if(!root)return;
const items=Array.from(root.querySelectorAll('.wa-item')),chips=root.querySelector('.wa-chips'),empty=root.querySelector('.wa-empty'),count=root.querySelector('[data-wa-count]');
let kind='all',term='';
function apply(){let n=0;items.forEach(it=>{const k=(it.dataset.kind||'').split(' '),txt=it.textContent.toLowerCase();const show=(kind==='all'||k.includes(kind))&&(!term||txt.includes(term));
    if(show)n++;if(show===!it.hidden)return;
    if(show){it.hidden=false;if(!JV.reduce)it.animate([{opacity:0,transform:'translateY(18px) scale(.98)'},{opacity:1,transform:'none'}],{duration:420,easing:'cubic-bezier(.2,.7,.2,1)'})}else it.hidden=true});
  if(empty)empty.hidden=n>0;if(count)count.textContent=String(n)}
// chips
if(chips){const gl=JV.glider(chips,'button','aria-pressed');chips.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;kind=b.dataset.kind;chips.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));gl&&gl.to(b);apply()})}
// search expand: the icon unrolls into a field and slides aside
const se=root.querySelector('.wa-search'),inp=se&&se.querySelector('input'),sbtn=se&&se.querySelector('button');
if(se){const open=()=>{se.classList.add('open');sbtn.setAttribute('aria-expanded','true');setTimeout(()=>inp.focus({preventScroll:true}),JV.reduce?0:220)};
  const close=()=>{if(inp.value)return;se.classList.remove('open');sbtn.setAttribute('aria-expanded','false')};
  sbtn.addEventListener('click',()=>{se.classList.contains('open')&&!inp.value?close():open()});
  inp.addEventListener('input',()=>{term=inp.value.trim().toLowerCase();apply()});
  inp.addEventListener('blur',()=>setTimeout(close,120));
  inp.addEventListener('keydown',e=>{if(e.key==='Escape'){inp.value='';term='';apply();close();sbtn.focus()}})}
// grid/list toggle: the knob stretches as it slides, then lands round
const tg=root.querySelector('.wa-toggle');
if(tg){const knob=tg.querySelector('i');tg.addEventListener('click',()=>{const list=tg.getAttribute('aria-checked')!=='true';tg.setAttribute('aria-checked',String(list));root.classList.toggle('as-list',list);
  if(!JV.reduce&&knob){knob.getAnimations().forEach(a=>a.cancel());const w=tg.clientWidth-knob.offsetWidth-8,from=list?0:w,to=list?w:0;
    knob.animate([{transform:`translateX(${from}px) scaleX(1)`},{transform:`translateX(${(from+to)/2}px) scaleX(1.55)`,offset:.45},{transform:`translateX(${to}px) scaleX(.92)`,offset:.8},{transform:`translateX(${to}px) scaleX(1)`}],{duration:520,easing:'cubic-bezier(.3,.7,.2,1)',fill:'forwards'})}
  else if(knob){knob.style.transform=list?`translateX(${tg.clientWidth-knob.offsetWidth-8}px)`:''}
  items.forEach((it,i)=>{if(!it.hidden&&!JV.reduce)it.animate([{opacity:.2,transform:'translateY(10px)'},{opacity:1,transform:'none'}],{duration:380,delay:i*30,easing:'cubic-bezier(.2,.7,.2,1)'})})})}
apply();
});
