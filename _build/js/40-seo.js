/* Skill film: scrolling moves the camera through the clay scene to a screen, the words type themselves, then the screen fills the page */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.sc');if(!root)return;
const {clamp:o,ramp:c,ss:d}=JV;
const q=k=>root.querySelector(`[data-sc="${k}"]`);
const fly=q('fly'),plate=q('plate'),cam=q('cam'),vid=q('video'),screen=q('screen'),ui=q('screen-ui'),typed=q('typed'),hit=q('hit'),copy=q('copy'),shade=q('shade'),hint=q('hint'),alt=q('alt'),cap=q('cap');
const alts=Array.from(root.querySelectorAll('[data-sc-alt]'));
const SD=JSON.parse(root.dataset.screen),SP=root.dataset.screenP?JSON.parse(root.dataset.screenP):SD,PQ=root.dataset.pq||'',QUERY=root.dataset.query||'',DD=parseFloat(root.dataset.door)||5.9,DP=parseFloat(root.dataset.doorP)||DD,PIN=parseFloat(root.dataset.pin)||.5,CONT='cont' in root.dataset;
// phones (PQ) get the tall 9:16 flight with its own laptop screen rect; the CSS swaps the plate ratio and poster with the same query
const isP=()=>!!PQ&&matchMedia(PQ).matches;let P=isP(),S=P?SP:SD,DOOR=P?DP:DD;
const srcs=Array.from(vid.querySelectorAll('source[data-src]')).map(s=>[s.dataset.src,s.media]);let vP=P;
if(JV.reduce){root.classList.add('reduce');typed.textContent=QUERY;return}
root.classList.add('live');vid.muted=true;
let dur=0;const md=()=>{dur=vid.duration||0};vid.addEventListener('loadedmetadata',md);if(vid.readyState>=1)md();
let pend=-1,lastF=-1,target=-1,playing=false,block=0;
const seek=t=>{if(vid.seeking){pend=t;return}pend=-1;if(Math.abs(vid.currentTime-t)>.004)vid.currentTime=t};
vid.addEventListener('seeked',()=>{if(pend>=0)seek(pend);root.classList.add('vid')});
vid.addEventListener('playing',()=>root.classList.add('vid'));
const pause=()=>{if(!vid.paused)vid.pause();playing=false};vid.addEventListener('ended',()=>{playing=false});
function setTime(e){target=e;if(!dur)return;const a=e-vid.currentTime;
  if(performance.now()>=block&&!vid.seeking&&a>.0625&&a<1.2){const r=o(6*a,.5,6);if(Math.abs(vid.playbackRate-r)>.04)vid.playbackRate=r;lastF=-1;if(vid.paused&&!playing){playing=true;vid.play().catch(()=>{playing=false;block=performance.now()+4000})}return}
  if(Math.abs(a)<=.0625){if(playing||!vid.paused)pause();return}
  pause();const t=Math.max(0,Math.floor(24*e));if(t!==lastF){lastF=t;seek(Math.min(dur-.03,(t+.5)/24))}}
let pw=0,ph=0,sw=0,sh=0;const measure=()=>{const p=isP();if(p!==P){P=p;S=P?SP:SD;DOOR=P?DP:DD;
    if(asked&&vP!==P){vP=P;const u=(srcs.find(([,m])=>!m||matchMedia(m).matches)||[])[0];if(u){root.classList.remove('vid');pause();dur=0;lastF=-1;pend=-1;vid.src=u;vid.load()}}}
  pw=plate.offsetWidth;ph=plate.offsetHeight;sw=root.clientWidth;sh=fly.querySelector('.sc-stage').clientHeight};
function paint(e){
  const t=d(c(e,.02,.1));copy.style.opacity=(1-t).toFixed(3);copy.style.transform=`translate3d(0,${(-60*t).toFixed(1)}px,0)`;copy.style.visibility=t>=1?'hidden':'';
  shade.style.opacity=(1-d(c(e,.03,.14))).toFixed(3);hint.style.opacity=(1-d(c(e,0,.03))).toFixed(3);
  setTime(!dur?0:CONT?(dur-.05)*d(c(e,.03,.72)):e<=.42?DOOR*d(c(e,.04,.42)):e<=.5?DOOR:DOOR+(dur-.05-DOOR)*d(c(e,.5,.74)));
  const pin=(PIN*100+(50-PIN*100)*d(c(e,.04,.24)))/100,x=o(sw/2-pin*pw,sw-pw,0);plate.style.transform=`translate3d(${x.toFixed(1)}px,-50%,0)`;
  const scW=S.width/100*pw,scH=S.height/100*ph;ui.style.paddingInline=`calc(8cqw + ${Math.max(0,(scW-.92*sw)/2).toFixed(0)}px)`;
  const A=c(e,.74,.8);screen.style.opacity=d(o(A/.4,0,1)).toFixed(3);
  const n=Math.round(QUERY.length*c(A,.2,.8));if(typed.textContent.length!==n)typed.textContent=QUERY.slice(0,n);hit.classList.toggle('on',A>=.85);
  const k=c(e,.84,1);
  if(k>0){const cx=x+(S.left+S.width/2)/100*pw,cy=sh/2-ph/2+(S.top+S.height/2)/100*ph,a=k*k*(3-2*k),sc=1+(1.04*Math.max(sw/scW,sh/scH)-1)*Math.pow(a,1.6);
    cam.style.transformOrigin=`${cx}px ${cy}px`;cam.style.transform=`translate3d(${((sw/2-cx)*a).toFixed(1)}px,${((sh/2-cy)*a).toFixed(1)}px,0) scale(${sc.toFixed(4)})`;ui.style.opacity=(1-d(c(k,.15,.5))).toFixed(3)}
  else{cam.style.transform='';ui.style.opacity=''}
  const L=e<.16?0:e<.4?1:e<.58?2:3;alts.forEach((a,i)=>a.classList.toggle('on',i<=L));
  if(alt)alt.style.opacity=(1-d(c(e,.8,.86))).toFixed(3);if(cap)cap.style.opacity=(1-d(c(e,.9,.96))).toFixed(3)}
const prog=()=>{const r=fly.getBoundingClientRect(),t=r.height-sh;return t>0?o(-r.top/t,0,1):0};
let raf=0,on=false,last=-1,asked=false;
function loop(){raf=on?requestAnimationFrame(loop):0;const e=prog();if(playing&&target>=0)setTime(target);if(e!==last){last=e;paint(e)}}
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!asked){asked=true;vP=isP();JV.loadVideo(vid)}if(on&&!raf){measure();last=-1;raf=requestAnimationFrame(loop)}if(!on)pause()},{rootMargin:'300px 0px'}).observe(fly);
addEventListener('resize',()=>{measure();last=-1});
measure();paint(prog());
});
