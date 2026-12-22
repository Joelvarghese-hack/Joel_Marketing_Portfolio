/* About: the vector Kingston scene draws itself frame by frame as you scroll, then the billboard lights up with Joel's poster */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.ab-hero');if(!root)return;
const cv=root.querySelector('canvas'),ctx=cv.getContext('2d'),dim=root.querySelector('.ab-dim'),board=root.querySelector('.ab-board'),copy=root.querySelector('.ab-copy');
const N=+root.dataset.frames||91,base=root.dataset.base,frames=new Array(N);let loaded=0,shown=-1,W=0,H=0,dpr=1;
const src=i=>`${base}f${String(i+1).padStart(3,'0')}.webp`;
function load(i){if(frames[i])return frames[i];const im=new Image();im.decoding='async';im.onload=()=>{loaded++;if(shown<0||Math.abs(i-want)<Math.abs(shown-want))draw(true)};im.src=src(i);frames[i]=im;return im}
/* the greeting is painted on the billboard: the corners of its dark panel in every fourth frame, in picture pixels */
const QS=[[289,164,740,197,733,420,289,432],[288,163,737,197,734,420,288,432],[287,163,738,196,736,421,287,433],[285,161,740,196,738,422,285,435],[282,159,742,194,742,423,282,436],[278,157,746,193,746,426,278,439],[273,153,755,192,749,429,273,443],[267,150,758,189,756,432,267,447],[258,144,766,186,765,437,258,454],[248,140,776,183,773,441,248,460],[237,133,785,180,785,447,237,468],[220,124,801,174,799,456,220,480],[204,115,815,169,812,464,202,492],[183,103,837,164,830,474,183,506],[154,86,856,154,856,487,151,526],[123,69,881,146,879,500,120,548],[89,49,907,135,907,517,87,570],[52,29,934,127,933,527,52,595]];
const panel=i=>{const k=Math.min(QS.length-1.001,i/4),a=Math.floor(k),t=k-a,A=QS[a],B=QS[a+1];return[0,2,4,6].map(j=>[A[j]+(B[j]-A[j])*t,A[j+1]+(B[j+1]-A[j+1])*t])};let uv=null,edge=1;
const quad=q=>{const [[a0,b0],[a1,b1],[a2,b2],[a3,b3]]=q,sx=a0-a1+a2-a3,sy=b0-b1+b2-b3,x1=a1-a2,x2=a3-a2,y1=b1-b2,y2=b3-b2,D=x1*y2-x2*y1,g=(sx*y2-x2*sy)/D,h=(x1*sy-sx*y1)/D;
  return {a:a1-a0+g*a1,b:a3-a0+h*a3,c:a0,d:b1-b0+g*b1,e:b3-b0+h*b3,f:b0,g,h}};
const at=(m,u,v)=>{const w=m.g*u+m.h*v+1;return [(m.a*u+m.b*v+m.c)/w,(m.d*u+m.e*v+m.f)/w]};
function sign(im,i){if(!copy||JV.reduce||i>QS.length*4)return;const s=Math.max(W/im.naturalWidth,H/im.naturalHeight),ox=(W-im.naturalWidth*s)/2,oy=(H-im.naturalHeight*s)/2;
  const m=quad(panel(i).map(([x,y])=>[x*s+ox,y*s+oy]));
  if(!uv){if(i)return sign(im,0);const find=x=>{let a=0,b=1;for(let k=0;k<22;k++){const c=(a+b)/2;at(m,c,.5)[0]<x?a=c:b=c}return a},L=at(m,0,.5)[0],R=at(m,1,.5)[0],pad=Math.max(16,(R-L)*.06),u0=find(Math.max(18,L+pad)),u1=find(Math.min(W-18,R-pad));
    const q=[at(m,u0,.09),at(m,u1,.09),at(m,u1,.91),at(m,u0,.91)];uv={u0,u1,w:q[1][0]-q[0][0],h:(q[3][1]-q[0][1]+q[2][1]-q[1][1])/2};copy.style.width=uv.w+'px';copy.style.height=uv.h+'px';copy.style.setProperty('--w',uv.w+'px')}
  const {u0,u1,w,h}=uv,q=[at(m,u0,.09),at(m,u1,.09),at(m,u1,.91),at(m,u0,.91)],t=quad(q);edge=JV.clamp((Math.min(q[0][0],q[3][0],W-q[1][0],W-q[2][0])+6)/14,0,1);
  copy.style.transform=`matrix3d(${[t.a/w,t.d/w,0,t.g/w,t.b/h,t.e/h,0,t.h/h,0,0,1,0,t.c,t.f,0,1].map(n=>n.toFixed(8)).join()})`;root.classList.add('painted')}
function size(){dpr=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;uv=null;cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);shown=-1;draw(true)}
let want=0;
function best(i){for(let k=0;k<N;k++){for(const j of[i-k,i+k]){if(j>=0&&j<N&&frames[j]&&frames[j].complete&&frames[j].naturalWidth)return j}}return -1}
function draw(force){const j=best(want);if(j<0||(!force&&j===shown))return;shown=j;const im=frames[j],s=Math.max(W/im.naturalWidth,H/im.naturalHeight),w=im.naturalWidth*s,h=im.naturalHeight*s;
  sign(im,j);ctx.setTransform(dpr,0,0,dpr,0,0);ctx.drawImage(im,(W-w)/2,(H-h)/2,w,h)}
const {clamp,ss}=JV;
function frame(){const r=root.getBoundingClientRect(),span=root.offsetHeight-innerHeight,p=span>0?clamp(-r.top/span*.79,0,1):0;
  root.classList.toggle('go',p>.05);const z=clamp(p/.62,0,1);want=JV.reduce?N-1:Math.round(z*(N-1));draw(false);
  const k=clamp((p-.42)/.13,0,1),th=k>.5?'dark':'light';if(dim)dim.style.opacity=k.toFixed(3);if(root.dataset.theme!==th){root.dataset.theme=th;window.__navTheme&&window.__navTheme()}
  if(board){const b=ss(clamp((p-.5)/.15,0,1));board.style.opacity=b.toFixed(3);board.style.transform=`translate3d(0,${((1-b)*40).toFixed(1)}px,0)`;board.style.pointerEvents=b>.5?'auto':'none'}
  if(copy){const t=Math.max(ss(clamp((p-.36)/.08,0,1)),1-edge);copy.style.opacity=(1-t).toFixed(3);copy.style.visibility=t>.99?'hidden':'visible'}}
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
