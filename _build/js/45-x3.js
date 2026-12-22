/* 3D work scene on every skill page: real pieces of work as solid objects. Python (b_x3.py) writes the choreography as keyframes,
   this file plays them with the scroll. One frame = [time, x, y, z, rx, ry, rz, scale, opacity], in units of the stage. */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.x3');if(!root)return;
if(JV.reduce){root.classList.add('reduce');return}
root.classList.add('live');
const {clamp,ss}=JV,q=s=>root.querySelector(s),all=s=>Array.from(root.querySelectorAll(s));
const stage=q('.x3-stage'),eye=q('.x3-eye'),cam=q('.x3-cam'),side=q('.x3-side'),caps=all('.x3-cap'),segs=all('.x3-segs i'),D=JSON.parse(q('[data-x3]').textContent),AT=D.at.concat(1);
const L=Object.keys(D.k).map((k,i)=>{const v=D.k[k],e=q(`[data-k="${k}"]`);return{e,f:v.f,lin:v.l,a:v.a||0,c:v.c,ph:i*1.7,h:null,cl:null,top:e.parentNode===cam,zi:v.zi,nk:v.nk,z:null}});
let PRE='',kx=1,u=1,H=1,W=1,on=false,raf=0,last=0,beat=-1,mx=0,my=0,ex=0,ey=0,loaded=false;
/* the pieces live in a square area next to the words (wide screens) or above them (phones and upright tablets) */
function measure(){W=stage.clientWidth;H=stage.clientHeight;root.style.height=Math.round((D.len+1)*H)+'px';
  const nv=getComputedStyle(document.documentElement).getPropertyValue('--navh'),nav=(parseFloat(nv)||4.5)*(nv.includes('rem')?16:1),tall=innerWidth<=760||innerWidth/innerHeight<=.8,l=side.offsetLeft,r=l+side.offsetWidth,t=side.offsetTop;
  let cx,cy,w,h;if(tall){cx=W/2;w=W;cy=(nav+t)/2;h=t-nav}else if(D.side==='b'){cx=W/2;w=W*.8;cy=(nav+t)/2;h=H*.92}else{const right=D.side==='r',a=right?0:r,b=right?l:W;cx=(a+b)/2;w=b-a-20;cy=(H+nav*.5)/2;h=H-nav}
  u=Math.min(w/(tall?960:1000),h/(tall?900:880));kx=tall?(D.side==='b'?.68:.9):1;stage.style.setProperty('--u',u.toFixed(4));cam.style.left=cx.toFixed(0)+'px';cam.style.top=cy.toFixed(0)+'px'}
function put(p,t,now){const f=p.f;let j=0;while(j<f.length-2&&t>f[j+1][0])j++;const a=f[j],b=f[j+1]||a,g=b[0]-a[0];let k=g>0?clamp((t-a[0])/g,0,1):0;if(!p.lin)k=ss(k);
  const v=i=>a[i]+(b[i]-a[i])*k,o=v(8),hid=o<.012;if(hid!==p.h){p.h=hid;p.e.style.visibility=hid?'hidden':''}if(hid)return;
  const s=JV.calm?0:p.a,w=now/1000,fy=s*Math.sin(w*.9+p.ph),fr=s*.09*Math.sin(w*.7+p.ph*2);
  if(p.top){const z=p.zi!==undefined?p.zi:Math.round(v(3)/4);if(z!==p.z)p.e.style.zIndex=p.z=z}
  p.e.style.transform=(p.top?PRE:'')+`translate3d(${(v(1)*u*(p.top&&!p.nk?kx:1)).toFixed(2)}px,${((v(2)+fy)*u).toFixed(2)}px,${(v(3)*u).toFixed(2)}px) rotateX(${v(4).toFixed(2)}deg) rotateY(${(v(5)+fr).toFixed(2)}deg) rotateZ(${v(6).toFixed(2)}deg) scale(${v(7).toFixed(4)})`;
  p.e.style.opacity=o>.99?'':o.toFixed(3);
  if(p.c){const c=p.c;let i=0;while(i<c.length-2&&t>c[i+1][0])i++;const n=c[i],m=c[i+1],z=n[1]+(m[1]-n[1])*clamp((t-n[0])/(m[0]-n[0]),0,1);if(z!==p.cl){p.cl=z;p.e.style.clipPath=z>.999?'':`inset(0 ${(100-100*z).toFixed(2)}% 0 0)`}}}
function paint(t,now){if(!JV.calm){ex+=(mx-ex)*.06;ey+=(my-ey)*.06}PRE=`perspective(${(1500*u).toFixed(0)}px) rotateX(${(-ey*3.5).toFixed(2)}deg) rotateY(${(ex*6).toFixed(2)}deg) `;
  for(const p of L)put(p,t,now);stage.style.setProperty('--t',t.toFixed(4));
  let b=0;while(b<AT.length-2&&t>=AT[b+1])b++;if(b!==beat){beat=b;root.dataset.beat=b;caps.forEach((c,i)=>{c.classList.toggle('on',i===b);c.classList.toggle('past',i<b)})}
  segs.forEach((s,i)=>{s.style.transform=`scaleX(${clamp((t-AT[i])/(AT[i+1]-AT[i]),0,1).toFixed(3)})`});}
const prog=()=>clamp(-root.getBoundingClientRect().top/(root.offsetHeight-H||1),0,1),sm=new JV.Smooth(13);
function load(){if(loaded)return;loaded=true;all('img[data-src]').forEach(i=>{i.src=i.dataset.src});all('video[data-src]').forEach(v=>{v.muted=true;v.src=v.dataset.src;v.load()})}
const vids=all('video');function play(y){vids.forEach(v=>{if(y){const p=v.play();if(p)p.catch(()=>{})}else v.pause()})}
function loop(now){raf=on?requestAnimationFrame(loop):0;const dt=clamp((now-last)/1000,.001,.05);last=now;paint(sm.step(prog(),dt),now)}
new IntersectionObserver(([e])=>{if(e.isIntersecting)load()},{rootMargin:'180% 0px'}).observe(root);
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on){load();measure();play(true);if(!raf){last=performance.now();raf=requestAnimationFrame(loop)}}else play(false)},{rootMargin:'120px 0px'}).observe(root);
if(JV.fine)root.addEventListener('pointermove',e=>{mx=e.clientX/innerWidth*2-1;my=e.clientY/innerHeight*2-1},{passive:true});
let rw=innerWidth;addEventListener('resize',()=>{if(innerWidth===rw&&innerWidth<900)return;rw=innerWidth;measure()});
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(measure);
measure();sm.x=prog();paint(sm.x,0);
});
