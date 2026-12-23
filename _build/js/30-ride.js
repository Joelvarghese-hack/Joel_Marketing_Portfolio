/* Ferry ride: one continuous clay film of the whole trip past five docks. One scroll sails to the next dock and stops there
   (the water keeps moving and Kip waves). The last leg ends behind the boat as it reaches Wolfe Island. */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.rd');if(!root)return;
if(JV.reduce){root.classList.add('reduce');return}
const {clamp,lerp,ss}=JV,q=k=>root.querySelector(`[data-rd="${k}"]`);
const cv=q('film'),cx=cv.getContext('2d'),card=q('card'),line=q('line'),done=q('done'),boat=q('boat'),stage=q('stage');
const stops=JSON.parse(q('data').textContent),N=stops.length,buoys=Array.from(root.querySelectorAll('.rd-buoy')),META=JSON.parse(root.dataset.film||'{}');
const f={title:q('title'),no:q('no'),when:q('when'),desc:q('desc'),get:q('get')};
/* the timetable, in screen heights: a hold at each dock, then the crossing. AT is the film frame of each dock */
const AT=[0,48,96,144,228],HOLD=[.16,.2,.2,.2,.3],LEG=[.85,.85,.85,1.35],LAST=AT[N-1],IDLE=11,FPS=12;
const T0=[];let tot=0;for(let i=0;i<N;i++){T0.push(tot);tot+=HOLD[i]+(LEG[i]||0)}
/* the film: frames arrive in parts, so the ride works after the first small one and gets smoother as the rest lands */
const PQ=matchMedia(root.dataset.pq),lite=navigator.connection&&navigator.connection.saveData;let film=null,base='';
function load(){const v=PQ.matches&&META.p?'p':META.d?'d':'p',m=META[v];if(!m||base===v)return;base=v;cv.width=m.w;cv.height=m.h;
  const parts=(lite?'a':v==='p'?m.parts.replace('c',''):m.parts);film=JV.film(`media/ride/${v}`,LAST+1+N*IDLE,()=>{at=-1;root.classList.add('vid')},parts)}
PQ.addEventListener&&PQ.addEventListener('change',()=>{if(base)load()});
let at=-1,soft=0;      /* soft: time until which the step from the idle loop back to the film is blended */
function put(im,a){cx.globalAlpha=a;cx.drawImage(im,0,0,cv.width,cv.height)}
function draw(x,idle,A){if(!film)return;const g=film.img;
  if(idle>0&&g(LAST+idle)){put(g(LAST+idle),A);return}
  let a=Math.floor(x),b=a+1;while(a>=0&&!g(a))a--;while(b<=LAST&&!g(b))b++;const p=g(a),n=b<=LAST?g(b):null;if(!p&&!n)return;
  const t=(x-a)/(b-a);if(!p){put(n,A);return}put(n&&t>.5?n:p,A)}
/* scroll */
const PAN=[60,50,60,50,90];let pan=-1;
let shown=-1,lw=1,vh=1,on=false,raf=0,last=0,still=-1,since=0;const sm=new JV.Smooth(15),spot=i=>.04+(i+.5)*.92/N;
function show(i){shown=i;const s=stops[i];f.title.textContent=s.title;f.no.textContent=`Stop ${i+1} of ${N}`;f.when.textContent=s.note;f.desc.textContent=s.desc;f.get.textContent=s.get;
  root.dataset.side=i%2?'r':'l';buoys.forEach((b,k)=>{b.classList.toggle('on',k<=i);b.classList.toggle('cur',k===i)})}
function paint(s,now){
  let i=0;while(i<N-1&&s>=T0[i+1])i++;const u=s-T0[i],leg=i<N-1&&u>HOLD[i],t=leg?clamp((u-HOLD[i])/LEG[i],0,1):0;
  /* picture */
  const x=leg?lerp(AT[i],AT[i+1],t):AT[i];let idle=0;
  if(!leg&&!JV.calm){if(still!==i){still=i;since=now}const j=Math.floor((now-since)/1000*FPS)%(IDLE+1);idle=j?i*IDLE+j:0}else if(still>=0){still=-1;soft=now+110}
  /* narrow phones crop the sides of the film, so the picture leans towards the dock it is at */
  if(base==='p'){const o=leg?lerp(PAN[i],PAN[i+1],ss(t)):PAN[i];if(o!==pan){pan=o;cv.style.objectPosition=o.toFixed(1)+'% 50%'}}else if(pan>=0){pan=-1;cv.style.objectPosition=''}
  const key=idle?1e4+idle:x;if(key!==at||soft){const mix=soft&&now<soft;draw(x,idle,mix?.45:1);at=key;if(!mix)soft=0}
  /* boarding pass: it leaves with the boat and the next one is handed over as the dock comes up */
  const w=leg&&t>.5?i+1:i,r=!leg?1:t>.5?ss(clamp((t-.84)/.15,0,1)):1-ss(clamp(t/.1,0,1));if(w!==shown)show(w);
  card.style.opacity=r.toFixed(3);card.style.visibility=r<.01?'hidden':'visible';card.style.transform=`translate3d(${((1-r)*(w%2?46:-46)).toFixed(1)}px,${((1-r)*14).toFixed(1)}px,0)`;
  /* the small boat on the route */
  const m=s<0?lerp(.04,spot(0),clamp(1+s,0,1)):leg?lerp(spot(i),spot(i+1),t):i===N-1?lerp(spot(i),.96,clamp(u/HOLD[i],0,1)):spot(i);
  done.style.clipPath=`inset(0 ${(100-100*m).toFixed(2)}% 0 0)`;boat.style.transform=`translate3d(${(m*lw).toFixed(1)}px,0,0)`}
const where=()=>clamp(-root.getBoundingClientRect().top/vh,-1,tot);
/* the boat never goes faster than a boat: a hard scroll still sails, it doesn't jump */
let at0=where();
function frame(now){raf=on?requestAnimationFrame(frame):0;const dt=clamp((now-last)/1000,.001,.05);last=now;const s=sm.step((where()+1)/20,dt)*20-1,d=s-at0,v=.66*Math.max(1,Math.abs(d)*1.1)*dt;at0+=clamp(d,-v,v);if(at0<0&&s<0)at0=s;paint(at0,now)}
function measure(){vh=stage.clientHeight||innerHeight;root.style.height=Math.round((tot+1)*vh)+'px';lw=line.clientWidth||1;at=-1}
let rw=innerWidth;addEventListener('resize',()=>{if(innerWidth===rw&&innerWidth<900)return;rw=innerWidth;measure()});
measure();show(0);sm.x=(where()+1)/20;at0=where();paint(at0,0);
JV.steps({el:root,stops:()=>{const y=root.getBoundingClientRect().top+scrollY;return T0.map((t,i)=>y+(t+HOLD[i]/2)*vh)},ms:(i,d)=>i===N-1&&d>0||i===N-2&&d<0?2100:1450});
new IntersectionObserver(([e])=>{if(e.isIntersecting)load()},{rootMargin:'220% 0px'}).observe(root);
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on){load();measure();if(!raf){last=performance.now();raf=requestAnimationFrame(frame)}}},{rootMargin:'80px 0px'}).observe(root);
});
