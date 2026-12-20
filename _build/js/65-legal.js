/* legal pages: the tab pill glides to the page you picked before it opens, and the contents list follows your reading position */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const lg=document.querySelector('.lg');if(!lg)return;
const tabs=lg.querySelector('.lg-tabs');
if(tabs){const gl=JV.glider(tabs,'a','data-on');
  tabs.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;
    if(a.getAttribute('data-on')==='true'){e.preventDefault();return}
    if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button)return;
    e.preventDefault();tabs.querySelectorAll('a').forEach(x=>x.setAttribute('data-on',String(x===a)));if(gl)gl.to(a);
    setTimeout(()=>{location.href=a.href},JV.reduce?0:320)})}
const links=[...lg.querySelectorAll('.lg-toc a')];if(!links.length)return;
const secs=links.map(a=>document.getElementById(a.hash.slice(1)));
links.forEach((a,i)=>a.addEventListener('click',e=>{const t=secs[i];if(!t)return;e.preventDefault();
  JV.scrollToY(t.getBoundingClientRect().top+scrollY-110);try{history.replaceState(null,'',a.hash)}catch(err){}}));
let cur=-1,raf=0;
function frame(){raf=0;const mark=160;let k=0;
  secs.forEach((s,i)=>{if(s&&s.getBoundingClientRect().top<mark)k=i});
  if(k!==cur){cur=k;links.forEach((a,i)=>{a.classList.toggle('on',i===k);if(i===k)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})}}
addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(frame)},{passive:true});
addEventListener('resize',()=>{if(!raf)raf=requestAnimationFrame(frame)});
frame();
});
