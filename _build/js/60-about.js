/* About: the vector Kingston scene draws itself frame by frame as you scroll, then the billboard lights up with Joel's poster */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.ab-hero');if(!root)return;
const cv=root.querySelector('canvas'),ctx=cv.getContext('2d'),dim=root.querySelector('.ab-dim'),board=root.querySelector('.ab-board'),copy=root.querySelector('.ab-copy');
const N=+root.dataset.frames||91,base=root.dataset.base,frames=new Array(N);let loaded=0,shown=-1,W=0,H=0,dpr=1;
const src=i=>`${base}f${String(i+1).padStart(3,'0')}.webp`;
function load(i){if(frames[i])return frames[i];const im=new Image();im.decoding='async';im.onload=()=>{loaded++;if(shown<0||Math.abs(i-want)<Math.abs(shown-want))draw(true)};im.src=src(i);frames[i]=im;return im}
function size(){dpr=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);shown=-1;draw(true)}
let want=0;
function best(i){for(let k=0;k<N;k++){for(const j of[i-k,i+k]){if(j>=0&&j<N&&frames[j]&&frames[j].complete&&frames[j].naturalWidth)return j}}return -1}
function draw(force){const j=best(want);if(j<0||(!force&&j===shown))return;shown=j;const im=frames[j],s=Math.max(W/im.naturalWidth,H/im.naturalHeight),w=im.naturalWidth*s,h=im.naturalHeight*s;
  ctx.setTransform(dpr,0,0,dpr,0,0);ctx.drawImage(im,(W-w)/2,(H-h)/2,w,h)}
const {clamp,ss}=JV;
function frame(){const r=root.getBoundingClientRect(),span=root.offsetHeight-innerHeight,p=span>0?clamp(-r.top/span,0,1):0;
  const z=clamp(p/.62,0,1);want=JV.reduce?N-1:Math.round(z*(N-1));draw(false);
  if(dim)dim.style.opacity=clamp((p-.5)/.14,0,1).toFixed(3);
  if(board){const b=ss(clamp((p-.6)/.16,0,1));board.style.opacity=b.toFixed(3);board.style.transform=`translate3d(0,${((1-b)*40).toFixed(1)}px,0)`;board.style.pointerEvents=b>.5?'auto':'none'}
  if(copy){const t=ss(clamp(p/.08,0,1));copy.style.opacity=(1-t).toFixed(3);copy.style.transform=`translate3d(0,${(-50*t).toFixed(1)}px,0)`}}
// load the first frame now, the rest progressively
load(0);load(N-1);let next=1;(function more(){let k=0;while(next<N-1&&k<6){load(next++);k++}if(next<N-1)setTimeout(more,60)})();
let raf=0,on=false;const loop=()=>{raf=on?requestAnimationFrame(loop):0;frame()};
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf)raf=requestAnimationFrame(loop)}).observe(root);
addEventListener('resize',size);size();frame();
});
/* About: "Where I've been". The route line fills with scroll, each stop lights as the line reaches it,
   and the big city name swaps from Mumbai to Kingston when the route crosses over. */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const sec=document.querySelector('.rt');if(!sec)return;
const line=sec.querySelector('.rt-line'),stops=[...sec.querySelectorAll('.rt-stop')],kgn=sec.querySelector('.rt-city[data-city="1"]');
const {clamp}=JV;let raf=0,on=false,last=-1;
function frame(){const mark=innerHeight*.62,r=line.getBoundingClientRect();
  const p=clamp((mark-r.top)/Math.max(1,r.height-30),0,1);if(Math.abs(p-last)>.0004){line.style.setProperty('--p',p.toFixed(4));last=p}
  for(const s of stops)s.classList.toggle('on',s.getBoundingClientRect().top+30<mark);
  if(kgn)sec.classList.toggle('kgn',kgn.getBoundingClientRect().top<mark)}
const loop=()=>{raf=on?requestAnimationFrame(loop):0;frame()};
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf)raf=requestAnimationFrame(loop)},{rootMargin:'120px 0px'}).observe(sec);
frame();
});
