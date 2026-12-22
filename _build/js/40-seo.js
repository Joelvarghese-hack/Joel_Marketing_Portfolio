/* Skill film: scrolling moves the camera through the clay scene, four steps explain the work on the way, then the screen fills the page */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.sc');if(!root)return;
const {clamp:o,ramp:c,ss:d}=JV;
const q=k=>root.querySelector(`[data-sc="${k}"]`);
const fly=q('fly'),plate=q('plate'),cam=q('cam'),cv=q('film'),cx=cv.getContext('2d'),screen=q('screen'),ui=q('screen-ui'),typed=q('typed'),hit=q('hit'),copy=q('copy'),shade=q('shade'),hint=q('hint'),box=q('steps');
const poster=root.querySelector('.sc-poster'),still=root.querySelector('.sc-still'),steps=Array.from(root.querySelectorAll('.sc-step')),segs=Array.from(root.querySelectorAll('.sc-segs i'));
const T=root.dataset,RGB=(T.rgb||'244,240,231').split(',').map(Number),SD=JSON.parse(T.screen),SP=JSON.parse(T.screenP),QUERY=T.query||'',PIN=parseFloat(T.pin)||.5,mq=matchMedia(T.pq);
if(JV.reduce){root.classList.add('reduce');typed.textContent=QUERY;return}
root.classList.add('live');
let P=null,S=SD,film=null,fkey='',pw=0,ph=0,sw=0,sh=0,cur=-1;
/* phones and upright tablets get the tall film with its own screen position */
function measure(){const p=mq.matches;if(p!==P){P=p;S=P?SP:SD;pick()}pw=plate.offsetWidth;ph=plate.offsetHeight;sw=root.clientWidth;sh=fly.querySelector('.sc-stage').clientHeight}
function pick(){const k=P?T.filmP:T.film;root.classList.remove('vid');film=null;fkey=k||'';if(!k)return;
  cv.width=P?720:1280;cv.height=P?1280:720;const f=JV.film(k,parseInt(P?T.nP:T.n),()=>{if(fkey!==k)return;film=f;root.classList.add('vid');dirty=true})}
/* the old harbour film pauses at the shop door on its way in */
const at=e=>{if(!T.door)return d(c(e,.03,.72));const D=parseFloat(P?T.doorP:T.door)||.5;return e<=.42?D*d(c(e,.04,.42)):e<=.5?D:D+(1-D)*d(c(e,.5,.74))};
const W=[.12,.29,.45,.61,.77];
function paint(e){const f=at(e);
  const t=d(c(e,.02,.1));copy.style.opacity=(1-t).toFixed(3);copy.style.transform=`translate3d(0,${(-60*t).toFixed(1)}px,0)`;copy.style.visibility=t>=1?'hidden':'';
  shade.style.opacity=(1-d(c(e,.03,.14))).toFixed(3);hint.style.opacity=(1-d(c(e,0,.03))).toFixed(3);
  if(film)film.draw(cx,f*(film.n-1));
  else{poster.style.transform=`scale(${(1+.6*f).toFixed(4)})`;still.style.opacity=d(c(f,.5,.9)).toFixed(3);still.style.transform=`scale(${(.82+.18*c(f,.5,1)).toFixed(4)})`}
  const pin=PIN+(.5-PIN)*d(c(e,.3,.7)),x=o(sw/2-pin*pw,sw-pw,0);plate.style.transform=`translate3d(${x.toFixed(1)}px,-50%,0)`;
  /* the four steps */
  const vis=Math.min(d(c(e,.1,.14)),1-d(c(e,.765,.8)));box.style.opacity=vis.toFixed(3);box.style.visibility=vis<=0?'hidden':'visible';
  let k=0;while(k<3&&e>=W[k+1])k++;if(k!==cur){cur=k;steps.forEach((s,i)=>{s.classList.toggle('on',i===k);s.classList.toggle('past',i<k)})}
  segs.forEach((s,i)=>{s.style.transform=`scaleX(${c(e,W[i],W[i+1]).toFixed(3)})`});
  const scW=S.width/100*pw,scH=S.height/100*ph;ui.style.paddingInline=`calc(8cqw + ${Math.max(0,(scW-.92*sw)/2).toFixed(0)}px)`;
  const A=c(e,.76,.83);screen.style.opacity=d(o(A/.4,0,1)).toFixed(3);
  const n=Math.round(QUERY.length*c(A,.2,.8));if(typed.textContent.length!==n)typed.textContent=QUERY.slice(0,n);hit.classList.toggle('on',A>=.85);
  const z=c(e,.88,1);if(!T.door){const g=c(z,.35,.95);screen.style.backgroundColor=`rgba(${RGB.map((v,i)=>Math.round(v+([244,240,231][i]-v)*g))},${d(c(z,.02,.4)).toFixed(3)})`}
  if(z>0){const X=x+(S.left+S.width/2)/100*pw,Y=sh/2-ph/2+(S.top+S.height/2)/100*ph,a=z*z*(3-2*z),sc=1+(1.04*Math.max(sw/scW,sh/scH)-1)*Math.pow(a,1.6);
    cam.style.transformOrigin=`${X}px ${Y}px`;cam.style.transform=`translate3d(${((sw/2-X)*a).toFixed(1)}px,${((sh/2-Y)*a).toFixed(1)}px,0) scale(${sc.toFixed(4)})`;ui.style.opacity=(1-d(c(z,.15,.5))).toFixed(3)}
  else{cam.style.transform='';ui.style.opacity=''}}
const prog=()=>{const r=fly.getBoundingClientRect(),t=r.height-sh;return t>0?o(-r.top/t,0,1):0};
const sm=new JV.Smooth(16);let raf=0,on=false,last=-1,dirty=true,t0=0;
function loop(now){raf=on?requestAnimationFrame(loop):0;const dt=o((now-t0)/1000,.001,.05);t0=now;const e=sm.step(prog(),dt);if(e!==last||dirty){last=e;dirty=false;paint(e)}}
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf){measure();dirty=true;t0=performance.now();raf=requestAnimationFrame(loop)}},{rootMargin:'300px 0px'}).observe(fly);
addEventListener('resize',()=>{measure();dirty=true});
measure();sm.x=prog();paint(sm.x);
});
