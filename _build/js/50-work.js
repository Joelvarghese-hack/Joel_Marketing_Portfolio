/* Work archive: folder tabs, search that unrolls from its icon, grid or list view */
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
if(chips){chips.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;kind=b.dataset.kind;chips.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));b.scrollIntoView({block:'nearest',inline:'center',behavior:JV.reduce?'auto':'smooth'});apply()})}
// search expand: the icon unrolls into a field and slides aside
const se=root.querySelector('.wa-search'),inp=se&&se.querySelector('input'),sbtn=se&&se.querySelector('button');
if(se){const open=()=>{se.classList.add('open');sbtn.setAttribute('aria-expanded','true');setTimeout(()=>inp.focus({preventScroll:true}),JV.reduce?0:220)};
  const close=()=>{if(inp.value)return;se.classList.remove('open');sbtn.setAttribute('aria-expanded','false')};
  sbtn.addEventListener('click',()=>{se.classList.contains('open')&&!inp.value?close():open()});
  inp.addEventListener('input',()=>{term=inp.value.trim().toLowerCase();apply()});
  inp.addEventListener('blur',()=>setTimeout(close,120));
  inp.addEventListener('keydown',e=>{if(e.key==='Escape'){inp.value='';term='';apply();close();sbtn.focus()}})}
// grid or list, the same two buttons on every screen size
const vw=Array.from(root.querySelectorAll('.wa-view button'));
vw.forEach(b=>b.addEventListener('click',()=>{const list=b.dataset.view==='list';if(root.classList.contains('as-list')===list)return;
  root.classList.toggle('as-list',list);vw.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
  items.forEach(it=>{it.classList.add('in');if(!it.hidden&&!JV.reduce)it.animate([{opacity:0},{opacity:1}],{duration:260,easing:'ease-out'})})}));
apply();
});
