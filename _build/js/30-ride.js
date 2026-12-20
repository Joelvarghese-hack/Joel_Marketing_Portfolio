/* Ferry ride: the ferry crosses a parallax Kingston harbour, docks at five stops, then heads for Wolfe Island at golden hour.
   Everything moves with transform and opacity only; progress is a pure function of scroll, so scrubbing back is exact. */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.rd');if(!root)return;
const {clamp:d,io,oc,ss,ramp,Smooth}=JV;const c=t=>io(d(t,0,1));
if(JV.reduce){root.classList.add('reduce');return}
const q=k=>root.querySelector(`[data-rd="${k}"]`);
const stage=q('stage'),card=q('card'),mk=q('mk'),fill=q('fill'),hint=q('hint'),world=q('world'),shore=q('shore'),clouds=q('clouds'),
  rip1=q('rip1'),rip2=q('rip2'),ferry=q('ferry'),pitch=q('pitch'),wake=q('wake'),trail=q('trail'),bow=q('bow'),warm=q('warm'),
  end=q('end'),endbg=q('endbg'),stern=q('stern'),vw=q('vw');
const stops=JSON.parse(q('data').textContent),N=stops.length,LAST=N-1;
const dots=Array.from(root.querySelectorAll('.rd-dot'));
const pier0=root.querySelector('.rd-pier'),track=root.querySelector('.rd-track');
const f={bul:q('bul'),title:q('title'),note:q('note'),desc:q('desc'),get:q('get'),art:q('art')};

/* timeline (fractions of the pinned scroll) */
const A0=.06,DW=.07,TR=.10,LEG=DW+TR;
const DEP0=A0+LAST*LEG+DW,DEP1=DEP0+.07;      // .81 -> .88: ferry leaves the last stop and the frame
const X0=DEP0+.05,X1=X0+.03;                  // .86 -> .89: cut to the stern view over the lake
const PCMAX=LAST+.2;

/* measured layout */
let W=1,H=1,G=1,anchor=0,fw=0,shoreRun=0,trackW=0;
function measure(){W=stage.clientWidth||innerWidth;H=stage.clientHeight||innerHeight;const u=pier0.offsetHeight||H*.4;G=3.4*u;
  anchor=W*(W<=760?.5:.6);fw=ferry.offsetWidth;shoreRun=Math.max(0,shore.offsetWidth-W);trackW=track.clientWidth;last.clear()}

/* where the ferry (pf) and camera (pc) are, in stop units; s = speed 0..1, a = pitch drive -1..1 */
const S={pf:0,pc:0,s:0,a:0};
function state(h){
  if(h<A0){const t=h/A0;S.pf=-.62*(1-oc(t));S.pc=0;S.s=(1-t)*(1-t);S.a=-.6*Math.sin(Math.PI*t);return S}
  if(h<DEP0){const k=Math.min(LAST-1,Math.floor((h-A0)/LEG)),l=h-A0-k*LEG;
    if(l<DW||k>=LAST){S.pf=S.pc=Math.min(k,LAST);S.s=0;S.a=0;return S}
    const t=d((l-DW)/TR,0,1);S.pf=k+io(t);S.pc=S.pf-.045*W*Math.sin(2*Math.PI*t)/G;S.s=t<.5?4*t*t:4*(1-t)*(1-t);S.a=Math.sin(2*Math.PI*t);return S}
  const t=d((h-DEP0)/(DEP1-DEP0),0,1);S.pf=LAST+1.25*t*t;S.pc=LAST+.2*ss(t);S.s=Math.min(1,1.6*t);S.a=.8*Math.sin(Math.PI*t/2);return S}

/* write a style only when it changed */
const last=new Map();
function set(el,p,v){const k=el;let m=last.get(k);if(!m){m={};last.set(k,m)}if(m[p]!==v){m[p]=v;el.style[p]=v}}
const px=n=>n.toFixed(1)+'px',fx=(n,k=3)=>n.toFixed(k);
const mod=(a,n)=>((a%n)+n)%n;

let shown=-1;
function show(i){const s=stops[i];if(!s)return;f.bul.textContent=String(i+1).padStart(2,'0');f.title.textContent=s.title;
  f.note.textContent=s.note||'';f.note.hidden=!s.note;f.desc.textContent=s.desc;f.get.lastElementChild.textContent=s.get;f.art.innerHTML=s.art||''}

function paint(h){
  const {pf,pc,s,a}=state(h),cx=pc*G;
  set(world,'transform',`translate3d(${px(anchor-cx)},0,0)`);
  set(clouds,'transform',`translate3d(${px(-cx*.025)},0,0)`);
  set(shore,'transform',`translate3d(${px(-d(pc/PCMAX,0,1)*shoreRun)},-77.5%,0)`);
  set(rip1,'transform',`translate3d(${px(-mod(cx*.55,640))},0,0)`);
  set(rip2,'transform',`translate3d(${px(-mod(cx*1.35,900))},0,0)`);
  const fx0=anchor+(pf-pc)*G-fw/2,ft=`translate3d(${px(fx0)},0,0)`;
  set(ferry,'transform',ft);set(wake,'transform',ft);
  set(pitch,'transform',`rotate(${fx(-1.1*a,3)}deg)`);
  set(trail,'opacity',fx(s));set(trail,'transform',`scaleX(${fx(.3+.7*s)})`);set(bow,'opacity',fx(.9*s));
  // station card: content swaps while it is invisible between stops
  const k=d(Math.round(pf),0,LAST),r=1-c(Math.abs(pf-k)/.22);
  if(k!==shown){shown=k;show(k)}
  set(card,'opacity',fx(r));set(card,'transform',`translate3d(0,${px((1-r)*40)},0)`);set(card,'pointerEvents',r>.5?'':'none');
  const m=d(pf/LAST,0,1);set(fill,'transform',`scaleX(${fx(m,4)})`);set(mk,'transform',`translate3d(${px(m*trackW)},0,0)`);
  dots.forEach((e,i)=>{const on=i<=pf+.05;if(e.classList.contains('on')!==on)e.classList.toggle('on',on)});
  set(hint,'opacity',fx(1-c(h/.03)));
  set(warm,'opacity',fx(ss(ramp(h,.72,.88))));
  // golden-hour ending: cut to the stern view, then the ferry shrinks toward Wolfe Island
  const e1=io(ramp(h,X0,X1));set(end,'opacity',fx(e1));set(end,'visibility',e1>0?'visible':'hidden');
  if(e1>0){set(endbg,'transform',`scale(${fx(1.07-.07*oc(ramp(h,X0,1)),4)})`);
    const sc=1/(1+9*ss(ramp(h,DEP1,1))),hz=.502*H,yb=hz+(1.04*H-hz)*sc+(1-oc(ramp(h,X0,X1+.02)))*.2*H;
    set(stern,'transform',`translate3d(-50%,${px(yb-H)},0) scale(${fx(sc,4)})`);
    const vis=d((H-yb)/(.12*H),0,1);set(vw,'opacity',fx(.9*vis));
    if(vis>0)set(vw,'transform',`translate3d(0,${px(yb)},0) scaleY(${fx((H-yb)/H,4)})`)}}

const sm=new Smooth(9);
let raf=0,on=false,t0=0,K=-1,cur=-1;
function frame(t){raf=on?requestAnimationFrame(frame):0;const dt=Math.min(.1,Math.max(0,(t-(t0||t))/1000));t0=t;
  const b=root.getBoundingClientRect(),inn=Math.round(1000*c(1-b.top/(.9*innerHeight)))/1000;
  if(inn!==K){K=inn;stage.style.setProperty('--in',String(inn));stage.classList.toggle('full',inn>=1)}
  const span=root.offsetHeight-innerHeight,h=span>0?d(-b.top/span,0,1):0,v=sm.step(h,dt);
  if(v!==cur){cur=v;paint(v)}}
function kick(){if(on&&!raf){t0=0;raf=requestAnimationFrame(frame)}}
measure();
if('ResizeObserver' in window)new ResizeObserver(()=>{measure();cur=-1;kick()}).observe(stage);else addEventListener('resize',()=>{measure();cur=-1});
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on){cur=-1;kick()}},{rootMargin:'400px 0px'}).observe(root);
paint(0);
});
