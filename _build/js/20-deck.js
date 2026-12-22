/* Skills: six clay plates in real 3D. They drop onto a pile one by one, slide to the middle, fan out, then each one comes forward,
   turns over to show the work on its back, and lands on a second pile. All of it is tied to the scroll, so nothing has to be tapped. */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const {clamp,lerp,ramp,io,ss,$,$$,reduce}=JV,W=window;
  const sec=$('.pl');if(!sec||reduce)return;
  const track=$('.pl-track',sec),stage=$('.pl-stage',sec),world=$('.pl-world',sec),P=$$('.pl-p',sec),N=P.length;if(!N)return;
  const title=$('.pl-title',sec),night=$('.pl-night',sec),hud=$('.pl-hud',sec),bar=$('.pl-bar i',sec),num=$('.pl-num b',sec),nm=$('.pl-num span',sec),tabs=$$('.pl-tabs button',sec),sh=$('.pl-sh',sec),glow=$('.pl-glow',sec);
  const F=P.map(p=>$('.pl-front',p)),B=P.map(p=>$('.pl-back',p)),DF=P.map(p=>$('.pl-front .pl-dim',p)),DB=P.map(p=>$('.pl-back .pl-dim',p));
  sec.classList.add('on');
  /* the scroll map, in screen heights: 0 is the moment the stage pins */
  const FALL=-.86,GAP=.15,DROP=.34,LIFT=.42,FAN=1.02,OUT=1.28,FIRST=1.62,U=1.06,H1=.2,FL=.5,H2=.8;
  const TOTAL=FIRST+N*U-.14;
  let vw=0,vh=0,pw=0,ph=0,T=0,cy=0,PRE='',phn=false,raf=0,last=0,vis=false,cur=-9,face=-9;
  const sm=new JV.Smooth(13);
  const put=(el,k,v)=>{const s=el.__s||(el.__s={});if(s[k]!==v){s[k]=v;el.style[k]=v}};
  const jit=i=>[3.2,-4.5,2,-2.6,5,-1.5][i%6],jx=i=>[.012,-.02,.016,-.008,.02,-.014][i%6];

  /* the rim: short strips set on edge all the way round, corners included, so a plate has thickness from every side */
  const K=4,rims=P.map(p=>Array.from({length:4+4*K},()=>{const e=document.createElement('i');e.className='pl-e';p.appendChild(e);return e}));
  function rim(es){const R=pw*.09,w=pw/2,h=ph/2;let n=0;
    const lay=(x,y,a,l)=>{es[n++].style.cssText=`width:${(l+1).toFixed(1)}px;height:${T}px;margin:${-T/2}px 0 0 ${(-(l+1)/2).toFixed(1)}px;transform:translate3d(${x.toFixed(2)}px,${y.toFixed(2)}px,0) rotateZ(${a.toFixed(2)}deg) rotateX(90deg);--l:${(.5-.5*Math.cos((a-55)*Math.PI/180)).toFixed(2)}`};
    lay(0,-h,0,pw-2*R);lay(w,0,90,ph-2*R);lay(0,h,180,pw-2*R);lay(-w,0,270,ph-2*R);
    [[w-R,-h+R,0],[w-R,h-R,90],[-w+R,h-R,180],[-w+R,-h+R,270]].forEach(([cx,ky,a0])=>{for(let k=0;k<K;k++){const st=90/K,a=a0+(k+.5)*st,t=(a-90)*Math.PI/180,r=R*Math.cos(st/2*Math.PI/180);lay(cx+r*Math.cos(t),ky+r*Math.sin(t),a,2*R*Math.sin(st/2*Math.PI/180))}})}
  function measure(){vw=stage.clientWidth;vh=stage.clientHeight;phn=vw<760;const nav=phn?64:84,hd=phn?74:92,room=vh-nav-hd;
    if(phn){pw=Math.min(vw*.86,room*.64,400);ph=Math.min(room,pw*1.62)}else{ph=Math.min(room,680);pw=Math.min(ph*.76,vw*.6)}
    T=Math.round(pw*(phn?.062:.056));cy=(nav-hd)/2;
    world.style.cssText=`--pw:${pw.toFixed(1)}px;--ph:${ph.toFixed(1)}px;--t:${T}px;--u:${(ph/(phn?560:640)).toFixed(4)}`;
    /* every plate carries its own copy of the same camera, so plates are layered by z-index and never cut into each other */
    const oy=(vh*.08).toFixed(1);PRE=`translate3d(0,-${oy}px,0) perspective(${Math.round(Math.max(vw,vh)*(phn?2.1:1.35))}px) translate3d(0,${oy}px,0) `;track.style.height=((TOTAL+1)*vh).toFixed(0)+'px';rims.forEach(rim)}

  const RX=57,sn=Math.sin(RX*Math.PI/180),cs=Math.cos(RX*Math.PI/180);
  const pile=(x,y,sc,lvl,rz,up)=>{const h=lvl*(T+1.5)*sc+up;return{x,y:y-sn*h,z:cs*h,rx:RX,ry:0,rz,s:sc}};
  const PX=()=>phn?0:vw*.23,PY=()=>phn?vh*.24:vh*.17,PS=()=>phn?.57:.66;
  function stackPose(i,s){const k=N-1-i,a=FALL+k*GAP,t=clamp((s-a)/DROP,0,1),land=a+DROP,b=ramp(s,land,land+.16),q=1-t*t,
      hop=b>0&&b<1?Math.sin(b*Math.PI)*(1-b)*.05*vh:0,o=pile(PX()+jx(i)*pw,PY(),PS(),k,-31+jit(i),q*vh*1.5+hop);
    o.rx-=q*(16+k*3);o.ry+=q*(k%2?-20:22);o.rz+=q*(k%2?46:-38);o.off=t<=0;return o}
  function fanPose(i){const mx=phn?17:20,a=(i-(N-1)/2)/((N-1)/2)*mx,sc=phn?.5:.7,span=(Math.min(vw*(phn?.86:.82),1200)-pw*sc)/2,R=span/Math.sin(mx*Math.PI/180);
    return{x:R*Math.sin(a*Math.PI/180),y:cy+R*(1-Math.cos(a*Math.PI/180))-(phn?0:vh*.02),z:(N-i)*(T+2)*sc,rx:6,ry:-9,rz:a,s:sc}}
  function waitPose(k){return phn?{x:vw*(1.02+k*.05),y:cy,z:-140-k*60,rx:0,ry:-46,rz:3,s:.9}:{x:vw*.3+k*pw*.17+pw*.12,y:cy+ph*.03*k,z:-pw*(.62+k*.3),rx:2,ry:-42,rz:2.5,s:.92}}
  function donePose(i){if(phn)return{x:-vw*1.15,y:cy,z:-120,rx:0,ry:232,rz:-6,s:.9};
    const o=pile(-vw*.355,cy+ph*.4,.44,i,0,0);o.rx=-RX;o.ry=180;o.rz=-24-jit(i)*1.6;return o}
  const mix=(a,b,t)=>({x:lerp(a.x,b.x,t),y:lerp(a.y,b.y,t),z:lerp(a.z,b.z,t),rx:lerp(a.rx,b.rx,t),ry:lerp(a.ry,b.ry,t),rz:lerp(a.rz,b.rz,t),s:lerp(a.s,b.s,t)});
  /* one plate in the middle: hold, turn over, hold */
  function show(f){const a=ramp(f,H1,FL),up=Math.sin(a*Math.PI),sway=f<H1?lerp(9,-5,ramp(f,-.1,H1)):f>FL?lerp(188,172,ramp(f,FL,H2+.1)):lerp(-5,188,io(a));
    return{x:0,y:cy-up*ph*.03,z:up*pw*.42,rx:up*-9,ry:sway,rz:up*3,s:1}}

  function pose(i,s){
    if(s<LIFT)return stackPose(i,s);
    if(s<FAN){const t=ss(clamp((s-LIFT)/(FAN-LIFT)*1.15-(N-1-i)*.03,0,1)),o=mix(stackPose(i,s),fanPose(i),t);o.y-=Math.sin(t*Math.PI)*vh*.05;return o}
    const c=(s-FIRST)/U,k=Math.min(N-1,Math.floor(c)),f=c-k;         /* k: the plate in the middle, f: how far through its turn it is */
    if(c<0)return mix(fanPose(i),i===0?show(-.1):waitPose(i-1),io(ramp(s,OUT,FIRST-.04)));
    const go=k<N-1?ramp(f,H2,1):0,ge=io(go);
    if(i<k)return donePose(i);
    if(i===k){if(go<=0)return show(f);const o=mix(show(H2),donePose(i),ge),up=Math.sin(ge*Math.PI);o.y-=up*vh*(phn?.02:.1);o.z+=up*pw*.25;return o}
    const w=i-k-1;if(w===0)return go<=0?waitPose(0):mix(waitPose(0),show(-.1),io(ramp(f,H2+.03,1)));
    return mix(waitPose(w),waitPose(w-1),ge)}

  function setCur(i,back){if(i!==cur){cur=i;const j=Math.max(0,i);num.textContent=j+1;nm.textContent=P[j].dataset.name;tabs.forEach((t,k)=>t.setAttribute('aria-current',k===j?'true':'false'))}
    const key=i*2+(back?1:0);if(key!==face){face=key;P.forEach((p,k)=>{F[k].inert=!(k===i&&!back);B[k].inert=!(k===i&&back);p.classList.toggle('is-cur',k===i)})}}
  function render(s){
    const c=(s-FIRST)/U,k=clamp(Math.floor(c),-1,N-1),f=c-k,bg=ss(ramp(s,LIFT+.08,FAN+.02));
    put(night,'opacity',bg.toFixed(3));const th=bg>.5?'dark':'light';if(sec.dataset.theme!==th){sec.dataset.theme=th;W.__navTheme&&W.__navTheme()}
    const tt=ss(ramp(s,LIFT-.02,LIFT+.3));put(title,'opacity',(1-tt).toFixed(3));put(title,'transform',`translate3d(0,${(-tt*vh*.07).toFixed(1)}px,0)`);put(title,'visibility',tt>=1?'hidden':'visible');
    const hu=ramp(s,FIRST-.24,FIRST-.02);put(hud,'opacity',hu.toFixed(3));put(hud,'visibility',hu>0?'visible':'hidden');put(bar,'transform',`scaleX(${clamp((c+.0001)/(N-.2),0,1).toFixed(4)})`);
    P.forEach((p,i)=>{const o=pose(i,s);put(p,'visibility',o.off?'hidden':'visible');if(o.off)return;
      put(p,'transform',PRE+`translate3d(${o.x.toFixed(2)}px,${o.y.toFixed(2)}px,${o.z.toFixed(2)}px) rotateX(${o.rx.toFixed(3)}deg) rotateY(${o.ry.toFixed(3)}deg) rotateZ(${o.rz.toFixed(3)}deg) scale3d(${o.s.toFixed(4)},${o.s.toFixed(4)},${o.s.toFixed(4)})`);
      const gone=ramp(f,H2,1)>.5;put(p,'zIndex',String(c<0?20-i:i<k?30+i:i===k?(gone&&k<N-1?30+i:70):i===k+1&&gone?69:60-i));
      /* light: a face goes darker as it turns away, while it waits its turn, and when the next plate is about to land on it */
      const turned=1-Math.abs(Math.cos(o.ry*Math.PI/180)),wait=i>Math.max(k,0)?ramp(s,OUT,FIRST)*(i===k+1?1-io(ramp(f,H2+.03,1)):1):0,done=i<k?1:(i===k&&k<N-1?ramp(f,H2,1):0),
        above=s<LIFT+.05&&i>0?ramp(s,FALL+(N-i)*GAP+DROP*.55,FALL+(N-i)*GAP+DROP)*.42:0;
      put(DF[i],'opacity',clamp(turned*.5+(phn?0:wait*.4)+above,0,.8).toFixed(3));put(DB[i],'opacity',clamp(turned*.42+done*.3,0,.8).toFixed(3))});
    put(sh,'opacity',(ramp(s,FALL+DROP*.6,FALL+DROP)*(1-ramp(s,LIFT,LIFT+.3))*.9).toFixed(3));
    put(sh,'transform',PRE+`translate3d(${(PX()+pw*.05).toFixed(1)}px,${(PY()+T*.9).toFixed(1)}px,${(-T*.6).toFixed(1)}px) rotateX(${RX}deg) rotateZ(-31deg) scale(${(PS()*1.04).toFixed(3)})`);
    put(glow,'opacity',(ramp(s,FAN,FIRST)*.85).toFixed(3));
    setCur(c<-.05?-1:clamp(k+(f>.92&&k<N-1?1:0),0,N-1),f>(H1+FL)/2&&(f<=.92||k===N-1))}

  const prog=()=>-track.getBoundingClientRect().top/vh;
  function frame(now){raf=0;const dt=clamp((now-last)/1000,.001,.05);last=now;const t=clamp(prog(),-1.1,TOTAL+.2),s=sm.step((t+2)/20,dt)*20-2;render(s);if(vis&&Math.abs(s-t)>1e-4)raf=requestAnimationFrame(frame)}
  const kick=()=>{if(!raf&&vis){last=performance.now();raf=requestAnimationFrame(frame)}};
  const goCard=(i,back)=>JV.scrollToY(W.scrollY+track.getBoundingClientRect().top+(FIRST+(i+(back?(FL+H2)/2:.04))*U)*vh);
  tabs.forEach((t,i)=>t.addEventListener('click',()=>goCard(i)));
  $$('.pl-turn',sec).forEach((b,i)=>b.addEventListener('click',()=>goCard(i,true)));
  new IntersectionObserver(es=>{vis=es[0].isIntersecting;sec.classList.toggle('far',!vis);if(vis)kick()},{rootMargin:'60% 0px'}).observe(sec);
  W.addEventListener('scroll',kick,{passive:true});let rw=W.innerWidth;
  /* phone address bars change the height all the time, so only a real change of size re-measures there */
  W.addEventListener('resize',()=>{if(phn&&W.innerWidth===rw&&Math.abs(stage.clientHeight-vh)<2)return;rw=W.innerWidth;measure();render(clamp(prog(),-1.1,TOTAL+.2));kick()});
  measure();render(clamp(prog(),-1.1,TOTAL+.2))});
