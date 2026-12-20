/* Ferry ride: the video sails between stops while one card swaps its content at each stop */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.rd');if(!root)return;
const {clamp:d,io}=JV;const c=t=>io(d(t,0,1));
if(JV.reduce){root.classList.add('reduce');return}
const q=k=>root.querySelector(`[data-rd="${k}"]`);
const stage=q('stage'),vid=q('video'),card=q('card'),mk=q('mk'),fill=q('fill'),hint=q('hint');
const stops=JSON.parse(q('data').textContent),v=stops.length,times=stops.map(s=>s.t);
const dots=Array.from(root.querySelectorAll('.rd-dot'));
const f={bul:q('bul'),title:q('title'),note:q('note'),desc:q('desc'),get:q('get'),art:q('art')};
vid.muted=true;
let dur=0;const C=e=>times.length===v?times[e]:dur*e/(v-1);
const md=()=>{dur=vid.duration||0};vid.addEventListener('loadedmetadata',md);if(vid.readyState>=1)md();
let pend=-1,playing=false,block=0,lastF=-1;
const seek=t=>{if(vid.seeking){pend=t;return}pend=-1;if(Math.abs(vid.currentTime-t)>.004)vid.currentTime=t};
vid.addEventListener('seeked',()=>{if(pend>=0)seek(pend)});
const pause=()=>{if(!vid.paused)vid.pause();playing=false};vid.addEventListener('ended',()=>{playing=false});
// time between stops: hold for the first and last 20% of each leg
const Z=e=>{const t=e*(v-1),a=Math.min(v-2,Math.floor(t)),r=d((t-a-.2)/.6,0,1);return C(a)+(C(a+1)-C(a))*r};
const U=e=>{let t=0;while(t<v-2&&e>=C(t+1))t++;const a=C(t),r=C(t+1);return t+c(r>a?(e-a)/(r-a):0)};
let shown=-1;
function show(i){const s=stops[i];if(!s)return;card.classList.toggle('r',!!s.right);f.bul.textContent=String(i+1).padStart(2,'0');f.title.textContent=s.title;
  f.note.textContent=s.note||'';f.note.hidden=!s.note;f.desc.textContent=s.desc;f.get.lastElementChild.textContent=s.get;f.art.innerHTML=s.art||'';
  dots.forEach((e,k)=>e.classList.toggle('on',k<=i))}
function paint(h,t){const a=Math.round(t),r=1-c(Math.abs(t-a)/.22);if(a!==shown){shown=a;show(a)}
  card.style.opacity=r.toFixed(3);card.style.transform=`translate3d(0,${((1-r)*40).toFixed(1)}px,0)`;card.style.pointerEvents=r>.5?'':'none';
  const s=t/(v-1);mk.style.left=(s*100).toFixed(2)+'%';fill.style.transform=`scaleX(${s.toFixed(4)})`;hint.style.opacity=String(1-c(h/.03))}
let raf=0,on=false,last=0,D=-1,lastH=-1,K=-1;
function frame(t){raf=on?requestAnimationFrame(frame):0;const o=Math.min(.1,Math.max(0,(t-(last||t))/1000));last=t;
  const r=root.getBoundingClientRect(),inn=Math.round(1000*c(1-r.top/(.9*innerHeight)))/1000;
  if(inn!==K){K=inn;stage.style.setProperty('--in',String(inn));stage.classList.toggle('full',inn>=1)}
  const span=root.offsetHeight-innerHeight,h=span>0?d(-r.top/span,0,1):0;
  if(!dur){if(h!==lastH){lastH=h;const e=h*(v-1),k=Math.min(v-2,Math.floor(e));paint(h,k+c((e-k-.2)/.6))}return}
  const u=Z(h),m=u-D;let b=0;
  if(D<0||Math.abs(m)>9||Math.abs(m)<.5/48)D=u;else{const e=d(m*(1-Math.exp(-5*o)),-2.4*o,2.4*o);D+=e;b=o>0?e/o:0}
  const s=D-vid.currentTime;
  if(performance.now()>=block&&!vid.seeking&&s>.03125&&s<1.2){const rt=d(Math.max(b,0)+3*s,.25,4);if(Math.abs(vid.playbackRate-rt)>.04)vid.playbackRate=rt;lastF=-1;
    if(vid.paused&&!playing){playing=true;vid.play().catch(()=>{playing=false;block=performance.now()+4000})}}
  else if(Math.abs(s)<=.03125){if(playing||!vid.paused)pause()}
  else{pause();const fr=Math.max(0,Math.floor(48*D));if(fr!==lastF){lastF=fr;seek(Math.min(dur-.03,(fr+.5)/48))}}
  if(h!==lastH||D!==u||playing){lastH=h;paint(h,U(D))}}
let loaded=false;
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!loaded){loaded=true;JV.loadVideo(vid)}
  if(on&&!raf){lastH=-1;last=0;D=-1;raf=requestAnimationFrame(frame)}if(!on)pause()},{rootMargin:'600px 0px'}).observe(root);
show(0);
});
