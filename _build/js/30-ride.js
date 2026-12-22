/* Ferry ride: the film is one seamless loop that simply plays. Scroll only turns the boarding pass (five stops)
   and moves the little boat along the route, so nothing in the picture ever jumps. */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.rd');if(!root)return;
if(JV.reduce){root.classList.add('reduce');return}
const {clamp,ss}=JV,q=k=>root.querySelector(`[data-rd="${k}"]`);
const vid=q('video'),card=q('card'),line=q('line'),done=q('done'),boat=q('boat');
const stops=JSON.parse(q('data').textContent),N=stops.length,buoys=Array.from(root.querySelectorAll('.rd-buoy'));
const f={title:q('title'),no:q('no'),when:q('when'),desc:q('desc'),get:q('get')},pad=n=>String(n).padStart(2,'0');
/* the loop: the still picture stays underneath until frames are really moving */
const PQ=matchMedia(root.dataset.pq);let src='';
function load(){const s=PQ.matches?vid.dataset.p:innerWidth<=900?vid.dataset.s:vid.dataset.l;if(s===src)return;src=s;root.classList.remove('vid');vid.src=s;vid.load()}
const play=()=>{const p=vid.play();if(p)p.catch(()=>{})};
vid.muted=true;vid.addEventListener('playing',()=>root.classList.add('vid'));
PQ.addEventListener&&PQ.addEventListener('change',()=>{if(src){load();if(on)play()}});
/* scroll */
let shown=-1,lw=1,cur=-1,on=false,raf=0;const FADE=.14;
function show(i){shown=i;const s=stops[i];f.title.textContent=s.title;f.no.textContent=`${pad(i+1)} of ${pad(N)}`;f.when.textContent=s.note;f.desc.textContent=s.desc;f.get.textContent=s.get;
  buoys.forEach((b,k)=>{b.classList.toggle('on',k<=i);b.classList.toggle('cur',k===i)})}
function paint(h){const u=h*N,k=Math.min(N-1,Math.floor(u)),t=u-k;if(k!==shown)show(k);
  const a=k===0?1:ss(clamp(t/FADE,0,1)),b=k===N-1?1:ss(clamp((1-t)/FADE,0,1)),r=Math.min(a,b);
  card.style.opacity=r.toFixed(3);card.style.transform=`translate3d(0,${((1-a)*22-(1-b)*22).toFixed(1)}px,0)`;
  const m=clamp(.04+h*.92,0,1);done.style.clipPath=`inset(0 ${(100-100*m).toFixed(2)}% 0 0)`;boat.style.transform=`translate3d(${(m*lw).toFixed(1)}px,0,0)`}
function frame(){raf=on?requestAnimationFrame(frame):0;const b=root.getBoundingClientRect(),span=root.offsetHeight-innerHeight,h=span>0?clamp(-b.top/span,0,1):0;if(h!==cur){cur=h;paint(h)}}
const measure=()=>{lw=line.clientWidth||1;cur=-1};
addEventListener('resize',measure);measure();show(0);paint(0);
new IntersectionObserver(([e])=>{if(e.isIntersecting)load()},{rootMargin:'150% 0px'}).observe(root);
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on){load();play();measure();if(!raf)raf=requestAnimationFrame(frame)}else vid.pause()},{rootMargin:'80px 0px'}).observe(root);
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&on)play()});
});
