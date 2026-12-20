/* Five-skills deck: dealt hand -> fanned row -> flip-through (desktop stage) or stacked cards (phone) */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
document.querySelectorAll('.dk').forEach(root=>deck(root,JV));
function deck(root,JV){
  const {clamp:c,lerp:x,io:h,oc:m,ss:g,scrollToY}=JV;
  const stage=root.querySelector('.dk-stage'),slots=Array.from(root.querySelectorAll('.dk-slot')),cards=Array.from(root.querySelectorAll('.dk-card')),r=cards.length;
  if(!stage||!r||slots.length!==r||JV.reduce)return;
  const imgs=cards.map(e=>e.querySelector('.dk-art img')),dims=cards.map(e=>e.querySelector('.dk-dim')),bodies=cards.map(e=>e.querySelector('.dk-body')),
    glares=cards.map(e=>e.querySelector('.dk-glare')),tags=cards.map(e=>e.querySelector('.dk-tag')),backs=cards.map(e=>Array.from(e.querySelectorAll('.dk-bk > *')));
  const zk=cards.map((e,t)=>-t),zs=cards.map(()=>-1),order=cards.map((e,t)=>t);
  const shs=Array.from(root.querySelectorAll('.dk-sh')),night=root.querySelector('.dk-night'),glow=root.querySelector('.dk-glow'),intro=root.querySelector('.dk-intro-in'),
    hud=root.querySelector('.dk-hud'),bar=root.querySelector('.dk-bar i'),roll=root.querySelector('.dk-roll > span'),sr=root.querySelector('.dk-sr'),rail=Array.from(root.querySelectorAll('.dk-rail button')),railBox=root.querySelector('.dk-rail');
  const RAD=Math.PI/180,O=Math.max(0,r-1),P=(r-1)/2,I=2.05+.9*O+.45;
  let mode='',T=0,K=0,Hh=0,Y=0,z=0,X=0,D=.9,G=40,U=-1,J=-2,V=0,Q=NaN,t0=-1,Ws=0,Zw=false,inView=false,raf=0,need=true;
  const pt={x:0,y:0,tx:0,ty:0,g:0,tg:0};
  const lerpA=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
  const hand=(e,t,s)=>{const a=5*Math.sin(.9*t),i=.6*Math.sin(.6*t+.25*e);return[X-(1-s)*40,G+a-(1-s)*(1.1*K+60*e),(1-s)*200,56-(1-s)*30,0,-22+.9*e+i+(1-s)*(24-6*e),D,-10*e]};
  const fan=e=>{const t=e-P;return[t*Ws,34+t*t*9,40-40*e,8,-4*t,32/Math.max(1,r-1)*t,.8,0]};
  const flat=[0,0,0,0,0,0,1,0];
  const css=e=>`translate3d(${e[0].toFixed(1)}px,${e[1].toFixed(1)}px,${e[2].toFixed(1)}px) rotateY(${e[4].toFixed(2)}deg) rotateX(${e[3].toFixed(2)}deg) rotateZ(${e[5].toFixed(2)}deg) translateZ(${e[7].toFixed(1)}px) scale(${e[6].toFixed(4)})`;
  const next=e=>[.31*T+(e-1)*T*.052,14+(e-1)*10,-250-(e-1)*120,3,-32,3+(e-1)*1.6,.84,0];
  const prev=e=>[-(.31*T+(e-1)*T*.05),18+(e-1)*6,-270-(e-1)*110,3,212,-4-(e-1)*2.2,.84,0];
  const pose=e=>{const s=Math.abs(e);if(s>=1)return e>0?next(s):prev(s);const a=h(s),i=Math.sin(Math.PI*s);let t;
    if(e>=0){t=lerpA(flat,next(1),a);t[4]-=42*i;t[2]+=90*i;t[3]+=7*i;t[1]-=18*i}else{t=lerpA(flat,prev(1),a);t[2]-=30*i;t[1]-=34*i;t[5]-=4*i}return t};
  function measure(){
    K=innerHeight;T=Math.min(stage.clientWidth,1376);Hh=cards[0].offsetHeight;Y=.07*cards[0].offsetWidth;z=slots[0].offsetHeight;
    const s=.8*cards[0].offsetWidth;Zw=.31*T>.95*cards[0].offsetWidth;Ws=r>1?c((.82*T-s)/(r-1),.42*s,.62*s):0;X=.2*T;D=.9;G=40;
    if(mode!=='stage')return;
    const box=root.querySelector('.dk-intro')||stage,pad=parseFloat(getComputedStyle(box).paddingLeft)||0,sr0=stage.getBoundingClientRect(),br=box.getBoundingClientRect(),keep=cards.map(e=>e.style.transform);
    const bounds=()=>{let l=1/0,rr=-1/0,tp=1/0,bt=-1/0;cards.forEach((e,i)=>{e.style.transform=css(hand(i,0,1));const n=e.getBoundingClientRect();l=Math.min(l,n.left);rr=Math.max(rr,n.right);tp=Math.min(tp,n.top);bt=Math.max(bt,n.bottom)});return{l,r:rr,w:rr-l,h:bt-tp,cy:(tp+bt)/2}};
    let hx=br.left+pad;root.querySelectorAll('.dk-intro-in h2, .dk-intro-in p').forEach(e=>{const rg=document.createRange();rg.selectNodeContents(e);hx=Math.max(hx,rg.getBoundingClientRect().right)});
    const mr=br.right-pad,gap=c(.07*T,72,180),b0=bounds();
    if(Number.isFinite(b0.w)&&b0.w>0){const top=sr0.top+.13*K,bot=sr0.top+.95*K;D=.9*c(Math.min((mr-hx-gap)/b0.w,(bot-top)/b0.h),.85,1.5);const b1=bounds();X+=mr-b1.r;G+=(top+bot)/2-b1.cy}
    cards.forEach((e,i)=>e.style.transform=keep[i]);
  }
  function reset(){[...cards,...imgs,...dims,...bodies,...tags,...backs.flat(),...glares,...shs,night,glow,intro,hud,bar,roll].forEach(e=>{if(e){e.style.transform='';e.style.opacity=''}});
    cards.forEach(e=>e.classList.remove('is-front'));slots.forEach((e,t)=>{e.style.zIndex='';zs[t]=-1});hud&&hud.classList.remove('on');rail.forEach(e=>e.removeAttribute('aria-current'));
    if(stage.getAttribute('data-theme')!=='light')stage.setAttribute('data-theme','light');U=-1;J=-2;root.style.height=''}
  function setFront(e){if(e===J)return;J=e;cards.forEach((t,s)=>t.classList.toggle('is-front',s===e));rail.forEach((t,s)=>t.setAttribute('aria-current',s===e?'true':'false'));
    const t=Math.max(0,e);if(roll)roll.style.transform=`translate3d(0,${-t}em,0)`;if(sr)sr.textContent=`Skill ${t+1} of ${r}`;if(gl)gl.to(e>=0?rail[e]:null)}
  function stageFrame(now,dt){
    if(t0<0)t0=now;const b=(now-t0)/1000,R=root.getBoundingClientRect().top;
    if(Number.isNaN(Q)&&R<.6*K)Q=R<0?now-5000:now;
    const Te=Number.isNaN(Q)?0:(now-Q)/1000,Wt=c(-R/K,0,I);
    if(U<0)U=Wt;U+=(Wt-U)*(1-Math.pow(.87,dt/16.7));if(Math.abs(Wt-U)<4e-4)U=Wt;
    const Yp=c((U-.35)/.9,0,1),Zp=c((U-1.25)/.8,0,1),Xp=c((U-2.05)/.9,0,O),Df=Math.floor(Xp),Gp=Df>=O?O:Df+h(c((Xp-Df-.38)/.62,0,1));
    pt.x+=(pt.tx-pt.x)*.1;pt.y+=(pt.ty-pt.y)*.1;pt.g+=(pt.tg-pt.g)*.1;
    for(let e=0;e<r;e++){
      const te=m(c((Te-.15-(r-1-e)*.09)/.9,0,1)),s=g(c(1.35*Yp-.07*e,0,1)),a=h(c(1.3*Zp-.06*e,0,1)),p=e-Gp,y=Math.abs(p);
      const j=lerpA(lerpA(hand(e,b,te),fan(e),s),pose(p),a),E=a*Math.max(0,1-2.5*y);j[3]+=pt.y*E;j[4]+=pt.x*E;cards[e].style.transform=css(j);
      if(dims[e])dims[e].style.opacity=(a*Math.min(.74,.66*y)+.12*(e?1:0)*(1-s)).toFixed(3);
      if(bodies[e])bodies[e].style.opacity=x(e===0?1:0,g(c(1-3*y,0,1)),a).toFixed(3);
      if(tags[e])tags[e].style.opacity=x(e===0?1:0,c((Zw?1.6:1)-y*(Zw?.9:2.4),0,1),a).toFixed(3);
      const bo=(c((1.3-y)/.3,0,1)*a).toFixed(3);backs[e].forEach(t=>t.style.opacity=bo);
      zk[e]=x(-e,-y+.001*(p>0?1:0),a);
      const ry=(j[4]%360+540)%360-180,ix=-(16*(Math.abs(ry)<90?c(ry/45,-1.3,1.3):0))+pt.x*E*1.2,iy=9*c(-p,-2,2)*a+(1-a)*s*(e-P)*4-pt.y*E*1.2;
      if(imgs[e])imgs[e].style.transform=`translate3d(${ix.toFixed(1)}px,${iy.toFixed(1)}px,0)`;
      if(glares[e]){glares[e].style.opacity=(pt.g*E).toFixed(3);if(E>0)glares[e].style.transform=`translate3d(${(2.4*pt.x).toFixed(1)}%,${(-3*pt.y).toFixed(1)}%,0)`}
      const sh=shs[e];if(sh){const a2=1800/(1800-j[2]),sx=j[0]*a2,sy=(j[1]+Hh/2*j[6]*Math.abs(Math.cos(j[3]*RAD))+14)*a2,n=j[6]*a2*Math.max(.3,Math.abs(Math.cos(j[4]*RAD))),o=Math.max(0,j[2])/160,op=x(.85*(e===0?1:0),.6*Math.min(1,a2*a2),s)*(1-.35*o)*te;
        sh.style.opacity=op.toFixed(3);sh.style.transform=`translate3d(${sx.toFixed(1)}px,${sy.toFixed(1)}px,0) scale(${(n*(1+.25*o)*x(1.12,1,s)).toFixed(3)},${(x(2.6,1,s)*(1+.4*o)).toFixed(3)})`}
    }
    order.sort((a,b)=>zk[a]-zk[b]);order.forEach((e,t)=>{if(zs[e]!==t+1){zs[e]=t+1;slots[e].style.zIndex=String(t+1)}});
    const Vi=1-g(c((U-.05)/.4,0,1));if(intro){intro.style.opacity=Vi.toFixed(3);intro.style.transform=`translate3d(0,${(-90*(1-Vi)).toFixed(1)}px,0)`}
    const nt=g(c((U-.5)/1,0,1));if(night)night.style.opacity=nt.toFixed(3);
    const th=nt>.5?'dark':'light';if(stage.getAttribute('data-theme')!==th){stage.setAttribute('data-theme',th);window.__navTheme&&window.__navTheme()}
    if(glow)glow.style.opacity=(Zp*(.85+.15*Math.sin(1.4*b))).toFixed(3);
    const hu=g(c((U-1.55)/.5,0,1));if(hud){hud.style.opacity=hu.toFixed(3);hud.classList.toggle('on',hu>.5)}
    if(bar)bar.style.transform=`scaleX(${c((U-2.05+.45)/(.9*(O+.5)),0,1).toFixed(4)})`;
    setFront(Zp>.55?Math.round(Gp):-1);
    const moving=Math.abs(pt.tx-pt.x)+Math.abs(pt.ty-pt.y)+Math.abs(pt.tg-pt.g)>.01;
    return Number.isNaN(Q)||Te<2||Math.abs(Wt-U)>4e-4||U<1.25||moving;
  }
  function deckFrame(){
    const tops=slots.map(e=>e.getBoundingClientRect().top);
    for(let t=0;t<r;t++){const s=78+9*t,a=c((K-tops[t])/(K-s-.16*K),0,1),d=m(a),hh=t<r-1?c((K-tops[t+1])/(K-s-9),0,1):0,gg=t%2?1:-1;
      cards[t].style.transform=`translate3d(0,${(-14*hh).toFixed(1)}px,${(-150*(1-d)-70*hh).toFixed(1)}px) rotateY(${(gg*(1-d)*52).toFixed(2)}deg) rotateX(${((1-d)*14).toFixed(2)}deg) rotateZ(${(-gg*(1-d)*4).toFixed(2)}deg) scale(${(1-.06*hh).toFixed(4)})`;
      if(dims[t])dims[t].style.opacity=(.55*hh+(1-d)*.25).toFixed(3);
      const nb=t<r-1?tops[t+1]:1/0;if(bodies[t])bodies[t].style.opacity=c((nb-(tops[t]+z-Y))/40,0,1).toFixed(3);if(tags[t])tags[t].style.opacity=c((nb-(tops[t]+56))/40,0,1).toFixed(3);
      if(imgs[t])imgs[t].style.transform=`translate3d(${(gg*(1-d)*18).toFixed(1)}px,${(-(1-a)*26+14*hh).toFixed(1)}px,0)`}
    return false}
  let lastT=0;
  function loop(now){raf=0;if(!inView)return;const dt=Math.min(64,now-(lastT||now));lastT=now;need=mode==='stage'?stageFrame(now,dt):deckFrame();if(need)raf=requestAnimationFrame(loop)}
  function kick(){if(!raf&&inView){lastT=0;raf=requestAnimationFrame(loop)}}
  function setMode(){const nm=innerWidth>820?'stage':'deck';if(nm!==mode){reset();mode=nm;root.classList.toggle('is-stage',mode==='stage');root.classList.toggle('is-deck',mode==='deck');
      if(mode==='stage')root.style.height=((I+1)*100)+'vh'}
    measure();need=true;kick()}
  new IntersectionObserver(([e])=>{inView=e.isIntersecting;if(inView)kick()},{rootMargin:'200px 0px'}).observe(root);
  addEventListener('scroll',kick,{passive:true});
  let rt=0;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(setMode,120)});
  // pointer tilt + glare on the front card
  if(JV.fine)cards.forEach(card=>{card.addEventListener('pointermove',e=>{if(mode!=='stage'||!card.classList.contains('is-front'))return;const b=card.getBoundingClientRect(),a=c((e.clientX-b.left)/b.width*2-1,-1,1),i=c((e.clientY-b.top)/b.height*2-1,-1,1);pt.tx=11*a;pt.ty=-8*i;pt.tg=1;kick()});
    card.addEventListener('pointerleave',()=>{pt.tx=pt.ty=pt.tg=0;kick()})});
  // click the front card = open it; rail jumps to a card
  cards.forEach(card=>card.addEventListener('click',e=>{if(e.target.closest('a'))return;if(mode==='stage'&&!card.classList.contains('is-front'))return;const a=card.querySelector('.dk-go');if(a)a.click()}));
  rail.forEach((b,i)=>b.addEventListener('click',()=>{const top=root.getBoundingClientRect().top+scrollY;scrollToY(top+(2.05+.9*(i+.15))*innerHeight)}));
  const gl=railBox?JV.glider(railBox,'button','aria-current'):null;
  setMode();
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{measure();kick()});
}
});
