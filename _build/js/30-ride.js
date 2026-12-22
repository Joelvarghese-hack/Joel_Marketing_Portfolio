/* Ferry ride: one scroll-scrubbed film. The camera rides just ahead of the bow, the ferry docks at five stops
   (left, right, left, right), then passes the camera and its stern pulls into the limestone terminal at sunset.
   Scroll maps to a frame and every stop is a hold in that mapping, so scrubbing back is exact. */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.rd');if(!root)return;
if(JV.reduce){root.classList.add('reduce');return}
const {clamp:d,io,ss,Scrub}=JV;
const q=k=>root.querySelector(`[data-rd="${k}"]`);
const stage=q('stage'),film=root.querySelector('.rd-film'),vid=q('video'),card=q('card'),line=q('line'),done=q('done'),boat=q('boat'),hint=q('hint');
const D=JSON.parse(q('data').textContent),T=D.t,stops=D.stops,N=stops.length;
const buoys=Array.from(root.querySelectorAll('.rd-buoy'));
const f={title:q('title'),no:q('no'),when:q('when'),desc:q('desc'),get:q('get')};
const pad=n=>String(n).padStart(2,'0');

/* phones and portrait tablets get the tall film, which has its own frame numbers */
const PQ=root.dataset.pq||'',isP=()=>!!PQ&&matchMedia(PQ).matches;
let P=isP(),cut=P&&D.p?D.p:D.l;
const srcs=Array.from(vid.querySelectorAll('source[data-src]')).map(s=>[s.dataset.src,s.media]);
const scrub=new Scrub(vid,{fps:30,lo:.05,hi:1.2,rate:a=>d(6*a,.5,6)});
const ready=()=>root.classList.add('vid');
['loadeddata','seeked','playing'].forEach(e=>vid.addEventListener(e,ready));

/* timeline in scroll units: a short lead-in, then a leg and a hold for each stop */
const U=T.lead+N*T.leg+(N-1)*T.hold+T.end;
const ease=t=>t+(ss(t)-t)*.35;            // keep most of the film's own pace, soften the ends
const pan=k=>k<0?.5:stops[k].side==='r'?0:1;   // the pass sits opposite the dock
const S={fr:0,k:0,r:0,m:0,x:.5};
function state(h){let u=h*U;const A=cut.at;
  if(u<T.lead){S.fr=A[0];S.k=0;S.r=0;S.m=0;S.x=pan(-1);return S}u-=T.lead;
  for(let k=0;k<N;k++){
    if(u<T.leg){const t=u/T.leg,e=ease(t);S.fr=A[k]+(A[k+1]-A[k])*e;S.m=(k+e)/N;S.x=pan(k-1)+(pan(k)-pan(k-1))*ss(t);
      if(k>0&&t<T.fade){S.k=k-1;S.r=1-ss(t/T.fade)}                 // pulling away from the last stop
      else{S.k=k;S.r=t>1-T.fade?ss((t-1+T.fade)/T.fade):0}            // coming in to the next one
      return S}
    u-=T.leg;const hl=k<N-1?T.hold:T.end;
    if(u<hl||k===N-1){S.fr=A[k+1];S.k=k;S.r=1;S.m=(k+1)/N;S.x=pan(k);return S}
    u-=hl}
  return S}

/* write a style only when it changed */
const memo=new Map();
function set(el,p,v){let m=memo.get(el);if(!m){m={};memo.set(el,m)}if(m[p]!==v){m[p]=v;el.style[p]=v}}

let shown=-1,lw=1,target=0,dy=30,px='';
function show(i){const s=stops[i];f.title.textContent=s.title;f.no.textContent=`${pad(i+1)} of ${pad(N)}`;f.when.textContent=s.note;
  f.desc.textContent=s.desc;f.get.textContent=s.get;card.classList.toggle('l',s.side==='l')}
function paint(h){
  const s=state(h);target=(s.fr+.5)/30;
  if(s.k!==shown){shown=s.k;show(s.k)}
  const r=s.r,tilt=(1-r)*(stops[shown].side==='l'?-2.2:2.2);
  set(card,'opacity',r.toFixed(3));set(card,'visibility',r>0?'visible':'hidden');set(card,'pointerEvents',r>.5?'':'none');
  set(card,'transform',`translate3d(0,${((1-r)*dy).toFixed(1)}px,0) rotate(${tilt.toFixed(2)}deg)`);
  const x=P?(100*s.x).toFixed(1)+'%':'50%';if(x!==px){px=x;film.style.setProperty('--px',x)}
  set(done,'clipPath',`inset(0 ${(100-100*s.m).toFixed(2)}% 0 0)`);
  set(boat,'transform',`translate3d(${(s.m*lw).toFixed(1)}px,0,0)`);
  buoys.forEach((b,i)=>{const on=s.m>=(i+1)/N-.002,c=r>.5&&i===s.k;
    if(b.classList.contains('on')!==on)b.classList.toggle('on',on);if(b.classList.contains('cur')!==c)b.classList.toggle('cur',c)});
  set(hint,'opacity',(1-ss(d(h*U/T.lead,0,1))).toFixed(3))}

let asked=false;
function measure(){lw=line.clientWidth||1;const p=isP();
  if(p!==P){P=p;cut=P&&D.p?D.p:D.l;
    if(asked){const u=(srcs.find(([,m])=>!m||matchMedia(m).matches)||[])[0];if(u){root.classList.remove('vid');scrub.pause();vid.src=u;vid.load()}}}}

let raf=0,on=false,cur=-1,K=-1;
function frame(){raf=on?requestAnimationFrame(frame):0;
  const b=root.getBoundingClientRect(),vh=innerHeight,inn=Math.round(1000*io(d(1-b.top/(.9*vh),0,1)))/1000;
  if(inn!==K){K=inn;stage.style.setProperty('--in',String(inn));stage.classList.toggle('full',inn>=1)}
  const span=root.offsetHeight-vh,h=span>0?d(-b.top/span,0,1):0;
  if(h!==cur){cur=h;paint(h)}
  scrub.set(target)}
function kick(){if(on&&!raf)raf=requestAnimationFrame(frame)}
measure();
if('ResizeObserver' in window)new ResizeObserver(()=>{measure();cur=-1;kick()}).observe(stage);else addEventListener('resize',()=>{measure();cur=-1});
/* start fetching the film two screens ahead; it arrives as a blob so seeking is instant */
new IntersectionObserver(([e])=>{if(e.isIntersecting&&!asked){asked=true;JV.whenMedia(()=>JV.loadVideo(vid))}},{rootMargin:'200% 0px'}).observe(root);
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on){cur=-1;kick()}else scrub.pause()},{rootMargin:'120px 0px'}).observe(root);
paint(0);
});
