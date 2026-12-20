/* Home hero: limestone window -> fly over the harbour -> billboard logo -> project wheel */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.hx');if(!root)return;
const {clamp,lerp:P,ramp:V,io:C,Smooth,Scrub,whenMedia,loadVideo,scrollToY,glider}=JV;
const RM=JV.reduce, D=document;
const q=k=>root.querySelector(`[data-hx="${k}"]`);
const stage=q('stage'),ext=q('ext'),live=q('live'),flyv=q('flyv'),win=q('win'),shade=q('shade'),grain=q('grain'),flat=q('flat'),fly=q('fly'),
  copy=q('copy'),cue=q('cue'),skip=q('skip'),center=q('center'),hub=q('hub'),mini=q('mini'),wl=q('wl'),wr=q('wr'),head=q('head'),
  panel=q('panel'),ctrl=q('ctrl'),dots=q('dots'),inds=q('inds'),pnum=q('pnum'),pname=q('pname'),pind=q('pind'),pres=q('pres'),pview=q('pview');
const beats=[0,1,2].map(i=>q('b'+i));
const cards=Array.from(root.querySelectorAll('[data-hx-card]'));
const dotEls=Array.from(dots.children);
const data=JSON.parse(q('data').textContent);
const N=cards.length, STEP=360/N;           // 6 petals -> 6 cards, 60deg apart
const ROT=120, SPIN=120;                    // rotor turn while still a logo, spin while it becomes the wheel
// window art: 1876x1055, glass opening centred at (938.5,474.5), 1239x789
const WIN_W=1876,WIN_H=1055,HOLE_X=938.5,HOLE_Y=474.5,HOLE_W=1239,HOLE_H=789;
// billboard logo inside the fly video's last frame (fractions of the frame)
const LX=.50344,LY=.44556,LW=.181875;
// billboard panel edges in the fly video every 0.25 s (fractions of the frame width), so narrow screens can keep it in view
const BB=[[.756,.907],[.755,.907],[.752,.905],[.745,.901],[.736,.897],[.725,.89],[.71,.883],[.693,.873],[.672,.861],[.648,.848],[.62,.832],[.588,.815],[.553,.796],[.515,.775],[.476,.754],[.438,.734],[.403,.715],[.374,.699],[.352,.687],[.339,.679],[.333,.676],[.333,.676],[.333,.676],[.333,.676],[.333,.676]];
const WARP=[0,.859,1.235,1.521,1.778,1.993,2.197,2.383,2.551,2.711,2.86,3.013,3.168,3.318,3.47,3.628,3.79,3.961,4.167,4.444,5.958];
const TY='-50.4%';
if(RM)root.classList.add('reduce');

/* cached style writes */
function set(el,k,v){if(!el)return;const c=el.__s||(el.__s={});if(c[k]===v)return;c[k]=v;if(k[0]==='-')el.style.setProperty(k,v);else el.style[k]=v}

/* ---------- measure ---------- */
let W=0,H=0,e8,e9,e6,tl,tt,ta,ti,tr,e7,te,eY,eZ,eU,eX,eQ,eK,eJ,e0,e1,e4,e2,e5,mu;let PW=0;const tn=new Float32Array(129);
function to(u){const m=P(1,tr,Math.pow(u,2.1)),x0=P(ti[0],W/2,C(u)),x1=P(ti[1],H/2,C(u));
  return Math.max(P(Math.max(1.12*tt/e7,1.12*ta/te),1,C(u)),Math.min(Math.max(tt*m*1.02/e7,ta*m*1.02/te),Math.max(2*Math.max(x0,W-x0)/e7,2*Math.max(x1,H-x1)/te)))}
const mctx=D.createElement('canvas').getContext('2d');
function measure(){
  W=stage.clientWidth||innerWidth;H=stage.clientHeight||innerHeight;const portrait=W/H<.8;PW=Math.min(1,Math.max(0,(1.05-W/H)/.25));
  e8=Math.max(W,WIN_W*H/WIN_H);e9=WIN_H*e8/WIN_W;e6=e8/WIN_W;win.style.width=e8+'px';win.style.height=e9+'px';
  const ts=[(W-e8)/2,(H-e9)/2];tl=[HOLE_X*e6,HOLE_Y*e6];tt=HOLE_W*e6;ta=HOLE_H*e6;ti=[ts[0]+tl[0],ts[1]+tl[1]];
  if(portrait)stage.style.setProperty('--cyc',Math.min(64,Math.max(40,ti[1]/H*100))+'%');
  else{const e=copy.offsetHeight/2,t=Math.min(H-e-24,Math.max(e+88,ti[1]-.12*ta));stage.style.setProperty('--cyc',(t/H*100).toFixed(2)+'%')}
  tr=1.5*Math.max(W/tt,H/ta);e7=Math.max(W,16*H/9);te=9*e7/16;ext.style.width=e7+'px';ext.style.height=te+'px';
  for(let i=0,t=0;i<=128;i++){t=Math.max(t,to(i/128));tn[i]=t}
  shade.style.setProperty('--bw',copy.offsetWidth+'px');shade.style.setProperty('--bh',copy.offsetHeight+'px');
  eY=Math.min(.095*W,.2*H);eU=Math.min(.36*W,500);eX=Math.min(.15*H,140);eQ=Math.min(230,.28*W);eJ=.54;
  if(W<700){eY=Math.min(eY,.1*W);eU=.34*W;eX=.09*H;eQ=.3*W;eJ=.46}
  eZ=1.05*eY/88;eK=.66*eQ;mu=.86*eY/100;
  stage.style.setProperty('--cy',100*eJ+'%');center.style.setProperty('--wsz',eY+'px');
  e0=wl.offsetWidth;e1=wr.offsetWidth;
  const sT=center.style.transform,lT=wl.style.transform,rT=wr.style.transform;
  center.style.transform='none';wl.style.transform=wr.style.transform=`translate(0px,${TY})`;
  const sr=stage.getBoundingClientRect(),n=wl.getBoundingClientRect(),o=wr.getBoundingClientRect();
  center.style.transform=sT;wl.style.transform=lT;wr.style.transform=rT;
  // ink extents of "j" and "el", so the page wordmark lands exactly on the billboard logo
  const ff=getComputedStyle(wl).fontFamily;mctx.font=`800 ${eY}px ${ff}`;const mj=mctx.measureText('j'),me=mctx.measureText('el');
  const fa=mj.fontBoundingBoxAscent||.88*eY,fd=mj.fontBoundingBoxDescent||.21*eY,base=n.top+(n.height-(fa+fd))/2+fa;
  const d=(e0-e1)/2,c=n.left-(mj.actualBoundingBoxLeft||0),u=o.left+(me.actualBoundingBoxRight||o.width),m=base-(mj.actualBoundingBoxAscent||.73*eY),p=base+(mj.actualBoundingBoxDescent||.2*eY);
  e4=Math.max(1,u-c);e2=(c+u)/2-sr.left-W/2+d;e5=(m+p)/2-sr.top-eJ*H;
}

/* ---------- state ---------- */
let filt=null,th=0,tu=0,tm=0,tp=-1,tx=0,tb=0,last=-1,dirty=true,prog=0,inView=false,raf=0,flyT=0,flyDur=0,mediaOn=false;
let extR={x:0,y:0,w:0,h:0},winR={x:0,y:0,w:0,h:0},tiltV=0,tilt=0,dragVX=0;
const smooth=new Smooth(10);
const snap=e=>STEP+STEP*Math.round((e-STEP)/STEP);
const CUT=.3257; // share of the (now taller) section spent on the fly; the rest is the logo -> wheel
const remap=p=>p<CUT?p/CUT*.385:.385+(p-CUT)/(1-CUT)*.615;
function rawProg(){const r=root.getBoundingClientRect(),a=root.offsetHeight-H;const p=a>0?clamp(-r.top/a,0,1):0;return RM?(p<.5?0:1):p}
function mid(){const r=root.getBoundingClientRect();return r.top<.5*H&&r.bottom>.5*H}
function setPanel(i){const a=data[i];if(!a)return;
  pnum.textContent=String(i+1).padStart(2,'0')+' / '+String(N).padStart(2,'0');pname.textContent=a.title;pind.textContent=a.ind;
  pres.textContent=a.res||'';pres.hidden=!a.res;pview.hidden=!a.href;if(a.href){pview.href=a.href;pview.setAttribute('aria-label','Open the case study: '+a.title)}
  dotEls.forEach((t,k)=>t.classList.toggle('on',k===i))}
function step(dir){tu=snap(tu-STEP*dir);tm=performance.now();dirty=true}
const flyS=new Scrub(flyv,{fps:60,lo:1.5/60,hi:.75,rate:a=>clamp(8*a,.5,6)});
flyv.addEventListener('loadedmetadata',()=>{flyDur=flyv.duration||0;dirty=true});
flyv.addEventListener('seeked',()=>{dirty=true});
flyv.addEventListener('canplay',()=>{mediaOn=true;dirty=true},{once:true});

/* ---------- frame ---------- */
function frame(t){
  const n=t??prog;last=n;dirty=false;
  const d=V(n,0,.05);
  set(copy,'opacity',String(1-d));set(copy,'transform',`translate(-50%,calc(-50% - ${30*d}px))`);set(copy,'pointerEvents',d>.5?'none':'');set(copy,'visibility',d>=1?'hidden':'');
  set(cue,'opacity',String(1-V(n,0,.04)));
  const c=1-V(n,.74,.78);set(skip,'opacity',String(c));set(skip,'visibility',c<=0?'hidden':'');
  set(shade,'opacity',String(1-d));if(shade.classList.contains('gone')!==(d>=1))shade.classList.toggle('gone',d>=1);
  // the window flies towards you
  const u=V(n,.02,.17),m=P(1,tr,Math.pow(u,2.1)),x=[P(ti[0],W/2,C(u)),P(ti[1],H/2,C(u))];
  winR={x:x[0]-tl[0]*m,y:x[1]-tl[1]*m,w:e8*m,h:e9*m};
  set(win,'transform',`translate(${winR.x}px,${winR.y}px) scale(${m})`);set(win,'opacity',String(1-V(n,.15,.175)));set(win,'visibility',n>.18?'hidden':'visible');
  // the street behind it scales so the glass is always covered
  const a=128*u,i=Math.min(127,Math.floor(a));
  let b=Math.max(P(tn[i],tn[i+1],a-i),Math.min(tn[128],to(u))),g=x[0]-e7*b/2,G=x[1]-te*b/2;const T=C(V(n,.34,.38));
  // narrow screens: steer towards the billboard so it stays in view for the whole flight
  if(PW>0){const fe=20*V(n,.12,.34),fk=Math.min(19,Math.floor(fe)),ft=flyDur&&mediaOn&&!RM?P(WARP[fk],WARP[fk+1],fe-fk):0,f=Math.min(BB.length-1.001,ft*4),j=Math.floor(f),q=f-j,bl=g+P(BB[j][0],BB[j+1][0],q)*e7*b,br=g+P(BB[j][1],BB[j+1][1],q)*e7*b,mg=.07*W,dx=br-bl>W-2*mg?W/2-(bl+br)/2:bl<mg?mg-bl:br>W-mg?W-mg-br:0;g=Math.min(0,Math.max(W-e7*b,g+dx*PW*C(V(n,.03,.14))))}
  if(T>0){const e=LW*e7*b,cx=g+LX*e7*b,cy=G+LY*te*b,r=Math.exp(P(Math.log(e),Math.log(e4),T)),sx=P(cx,W/2+e2,T),sy=P(cy,eJ*H+e5,T);b=r/(LW*e7);g=sx-LX*e7*b;G=sy-LY*te*b}
  extR={x:g,y:G,w:e7*b,h:te*b};
  set(ext,'transform',`translate(${g}px,${G}px) scale(${b})`);
  const fw=V(n,.096,.12);set(flyv,'opacity',String(fw));
  if(flyDur&&!RM&&mediaOn){const e=20*V(n,.12,.34),k=Math.min(19,Math.floor(e));flyT=Math.min(flyDur-.03,P(WARP[k],WARP[k+1],e-k));flyS.set(flyT)}
  // the live harbour (ferry, glints, sun) settles out of the way once the window starts to move
  const lo=1-V(n,.004,.05);set(live,'opacity',String(lo));set(live,'visibility',lo<=0?'hidden':'');if(live.classList.contains('still')!==(lo<=0))live.classList.toggle('still',lo<=0);
  // the flat ink layer closes in around the billboard logo
  const R={x:g+LX*e7*b,y:G+LY*te*b,w:LW*e7*b};
  const qf=C(V(n,.338,.356)),B=V(n,.352,.362),hc=1-tx*(1-B),O=qf>0&&hc<.999;
  if(flat.classList.contains('hole')!==O)flat.classList.toggle('hole',O);
  if(O){set(flat,'--hx',R.x.toFixed(1)+'px');set(flat,'--hy',R.y.toFixed(1)+'px');set(flat,'--hrx',(.9*R.w).toFixed(1)+'px');set(flat,'--hry',(.55*R.w).toFixed(1)+'px');set(flat,'--hc',hc.toFixed(3))}
  set(flat,'opacity',String(qf));
  const z=1-V(n,.09,.15);set(grain,'opacity',String(z));set(grain,'visibility',z<=0?'hidden':'');set(grain,'animationPlayState',z<=0?'paused':'');
  set(ext,'visibility',qf>=1&&hc>=.999?'hidden':'visible');set(fly,'opacity',String(B));fly.classList.toggle('live',n>.385);
  const theme=qf>.5||(u>=1&&G>52)?'dark':'light';if(root.getAttribute('data-theme')!==theme){root.setAttribute('data-theme',theme);window.__navTheme&&window.__navTheme()}
  // logo -> wheel
  const X=V(n,.385,1),K=ROT*C(clamp(X/.14,0,1)),ea=C(clamp((X-.14)/.38,0,1)),er=C(clamp((X-.52)/.4,0,1)),el=1-clamp((X-.06)/.1,0,1),ei=(e0-e1)/2*(1-C(clamp((X-.04)/.14,0,1)));
  const tf=n<.38?R:null,en=tf?tf.w/e4:1,eo=tf?tf.x-W/2-en*e2:0,ed=tf?tf.y-eJ*H-en*e5:0;
  set(center,'transform',`translate(${eo}px,${ed}px) scale(${en}) translateX(${ei}px)`);
  set(wl,'opacity',String(el));set(wr,'opacity',String(el));
  set(wl,'transform',`translate(${-(40*(1-el))}px,${TY})`);set(wr,'transform',`translate(${(1-el)*40}px,${TY})`);
  const wins=[[.02,.06,.12,.18],[.2,.26,.38,.44],[.46,.52,.6,.66]];
  beats.forEach((e,k)=>{if(!e)return;const w=wins[k],o=Math.min(clamp((X-w[0])/(w[1]-w[0]),0,1),1-clamp((X-w[2])/(w[3]-w[2]),0,1));set(e,'opacity',String(o));set(e,'transform',`translateY(${(1-o)*14}px)`)});
  const em=clamp((X-.66)/.08,0,1);set(head,'opacity',String(em));set(head,'transform',`translateY(${(1-em)*14}px)`);set(head,'pointerEvents',em>.5?'auto':'none');set(head,'visibility',em>0?'':'hidden');
  const ep=SPIN*er+th;
  const hk=1-.4*ea,hs=22.4*mu*hk;set(hub,'width',hs+'px');set(hub,'height',hs+'px');set(hub,'borderWidth',(5.6*mu*hk)+'px');set(hub,'opacity',String(1-ea));
  const ms=P(.2,1,ea)*Math.min(W,H)*.075;set(mini,'width',ms+'px');set(mini,'height',ms+'px');set(mini,'opacity',String(clamp((ea-.6)/.4,0,1)));set(mini,'transform',`translate(-50%,-50%) rotate(${-.5*ep}deg)`);
  let best=-2,front=0;const tl2=tilt*clamp((ea-.9)/.1,0,1);
  for(let e=0;e<N;e++){
    const ang=STEP*e,rad=(ang+K)*Math.PI/180,dist=31*mu,pw=18*mu,ph=34*mu,pr=9*mu;
    const px=Math.sin(rad)*dist,py=-Math.cos(rad)*dist,o=ang+K,dd=(ang+ep)*Math.PI/180,cc=(1-Math.cos(dd))/2,sc=.62+.5*cc+.5*Math.pow(cc,24);
    const ux=Math.sin(dd)*eU,uy=-Math.cos(dd)*eX,w=P(pw,eQ,ea),h=P(ph,eK,ea),xx=P(px,ux,ea),yy=P(py,uy,ea),rr=P(o,360*Math.round(o/360),ea)+tl2*(.35+.65*cc),s=P(1,sc,ea),v=cards[e];
    set(v,'width',w+'px');set(v,'height',h+'px');set(v,'borderRadius',P(pr,12,ea)+'px');
    set(v,'transform',`translate(${xx-w/2}px,${yy-h/2}px) rotate(${rr}deg) scale(${s})`);
    set(v,'zIndex',String(Math.round(P(10,40*cc,ea))));set(v,'opacity',String(P(1,.4+.6*cc,ea)));set(v,'background',e===2&&ea<.5?'#e85526':'#f6f3ec');
    const f=String(clamp((ea-.45)/.4,0,1));set(v.firstElementChild,'opacity',f);set(v.lastElementChild,'opacity',f);
    v.classList.toggle('dim',ea>.98&&!!filt&&data[e].ind!==filt);
    if(cc>best){best=cc;front=e}}
  const lit=ea>.98;cards.forEach((v,k)=>{const on=lit&&k===front&&(!filt||data[k].ind===filt);v.classList.toggle('front',on);v.setAttribute('aria-current',on?'true':'false')});
  const ej=clamp((X-.7)/.12,0,1);for(const e of[panel,ctrl]){set(e,'opacity',String(ej));set(e,'pointerEvents',ej>.5?'auto':'none');set(e,'visibility',ej>0?'':'hidden')}
  if(front!==tp){tp=front;setPanel(front)}
}

/* ---------- loop ---------- */
function loop(t){
  raf=0;if(!inView)return;
  const a=rawProg(),dt=tb?Math.min(.1,(t-tb)/1000):1/60;tb=t;
  const s=remap(RM?a:smooth.step(a,dt));prog=s;
  if(a>0)goMedia();
  if(!RM&&s>=.999&&!filt&&t-tm>4200&&mid()&&!drag){tu-=STEP;tm=t}
  if(flyDur&&mediaOn&&s>.1&&s<.37)flyS.set(flyT);
  const endT=flyDur?Math.min(flyDur-.03,WARP[20]):-1,nn=flyDur>0&&!flyv.seeking&&Math.abs(flyv.currentTime-endT)<2/60?1:0;
  if(tx!==nn){tx+=(nn-tx)*(1-Math.exp(-dt/.06));if(Math.abs(nn-tx)<.01)tx=nn;if(s>.338&&s<.362)dirty=true}
  // velocity tilt: cards swing with how fast you drag, then settle
  const tgt=drag?clamp(-dragVX*.011,-16,16):0;tiltV+=(tgt-tilt)*.2;tiltV*=.72;tilt+=tiltV;if(Math.abs(tilt)<.01&&!drag)tilt=0;
  const dd=tu-th,mv=Math.abs(dd)>.001;th=mv?th+dd*(RM?1:.09):tu;
  if(dirty||mv||s!==last||Math.abs(tilt)>.01)frame(s);
  raf=requestAnimationFrame(loop)}
function kick(){if(!raf&&inView){tb=0;raf=requestAnimationFrame(loop)}}
new IntersectionObserver(([e])=>{inView=e.isIntersecting;dirty=true;root.classList.toggle('off',!inView);if(inView)kick();else{flyS.pause();smooth.x=-1}},{rootMargin:'120px 0px'}).observe(root);

/* ---------- media ---------- */
let mediaAsked=false;
function goMedia(){if(mediaAsked||RM)return;mediaAsked=true;
  const big=innerWidth>1100&&!(navigator.connection&&navigator.connection.saveData);
  const fs=flyv.querySelector('source');if(fs&&fs.dataset[big?'src':'small']){fs.dataset.src=fs.dataset[big?'src':'small']}
  flyv.addEventListener('canplay',()=>{mediaOn=true;dirty=true;kick()},{once:true});loadVideo(flyv)}
whenMedia(goMedia);

/* ---------- controls ---------- */
skip.addEventListener('click',e=>{e.preventDefault();let a=root;while(a&&!a.nextElementSibling)a=a.parentElement;const nx=a?a.nextElementSibling:null;
  scrollToY(root.getBoundingClientRect().bottom+scrollY,true);if(nx){if(!nx.hasAttribute('tabindex'))nx.setAttribute('tabindex','-1');nx.focus({preventScroll:true})}});
q('prev').addEventListener('click',()=>step(-1));q('next').addEventListener('click',()=>step(1));
addEventListener('keydown',e=>{if((e.key!=='ArrowRight'&&e.key!=='ArrowLeft')||remap(rawProg())<.85||!mid())return;const t=e.target;if(t&&t.closest&&t.closest('input,textarea,select,[contenteditable],[role=tab],[role=slider]'))return;step(e.key==='ArrowRight'?1:-1)});
let drag=null,moved=0;
stage.addEventListener('pointerdown',e=>{if(remap(rawProg())<.85||e.target.closest('a,button'))return;drag={x:e.clientX,y:e.clientY,o:tu,px:e.clientX,pt:performance.now(),on:e.pointerType==='mouse',id:e.pointerId,type:e.pointerType};moved=0;dragVX=0;if(drag.on)stage.setPointerCapture(e.pointerId)});
stage.addEventListener('pointermove',e=>{if(!drag||e.pointerId!==drag.id)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
  if(!drag.on){if(Math.abs(dx)>10&&Math.abs(dx)>Math.abs(dy)*1.2){drag.on=true;try{stage.setPointerCapture(e.pointerId)}catch(_){}}else return}
  moved=Math.max(moved,Math.abs(dx));const now=performance.now(),dtp=Math.max(8,now-drag.pt);dragVX=P(dragVX,(e.clientX-drag.px)/dtp*1000,.35);drag.px=e.clientX;drag.pt=now;
  tu=drag.o+dx*.35;tm=now;dirty=true});
const endDrag=e=>{if(!drag||(e&&e.pointerId!==drag.id))return;if(drag.on)tu=snap(tu);drag=null;dragVX=0};
stage.addEventListener('pointerup',endDrag);stage.addEventListener('pointercancel',endDrag);
cards.forEach((v,k)=>v.addEventListener('click',()=>{if(moved>6||remap(rawProg())<.85)return;if(v.classList.contains('front')){const h=data[k].href;if(h)location.href=h;return}
  let t=STEP-STEP*k;while(t-tu>180)t-=360;while(tu-t>180)t+=360;tu=t;tm=performance.now()+3000;dirty=true}));
// industry filter with the gliding pill
const gl=glider(inds,'button','aria-pressed');
inds.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;let ind=b.getAttribute('data-ind')||null;if(ind&&ind===filt)ind=null;filt=ind;
  inds.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String((x.getAttribute('data-ind')||null)===filt)));
  gl&&gl.to(inds.querySelector('button[aria-pressed=true]'));
  if(filt){const k=data.findIndex(p=>p.ind===filt);if(k>=0){let t=STEP-STEP*k;while(t-tu>180)t-=360;while(tu-t>180)t+=360;tu=t}}
  tm=performance.now()+6000;tp=-1;dirty=true});

/* ---------- boot ---------- */
addEventListener('resize',()=>{measure();dirty=true;frame()});
measure();prog=remap(rawProg());setPanel(0);frame();
if(D.fonts&&D.fonts.ready)D.fonts.ready.then(()=>{measure();dirty=true;frame()});
});
