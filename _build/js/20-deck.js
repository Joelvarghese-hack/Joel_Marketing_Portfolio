/* Skills: a stack of six clay plates. One scroll brings one plate forward and it opens like a book: the picture on the left, what Joel can do
   and where on the right. The next scroll closes it, lays it on the finished stack and opens the next. Phones and tablets get a plain stack of
   cards that slide over each other (native scrolling, one card per swipe). */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const {clamp,lerp,ramp,io,ss,$,$$,reduce}=JV,W=window;
  const sec=$('.pl');if(!sec||reduce)return;
  const track=$('.pl-track',sec),stage=$('.pl-stage',sec),world=$('.pl-world',sec),P=$$('.pl-p',sec),N=P.length;if(!N)return;
  const title=$('.pl-title',sec),night=$('.pl-night',sec),hud=$('.pl-hud',sec),bar=$('.pl-bar i',sec),num=$('.pl-num b',sec),nm=$('.pl-num span',sec),tabs=$$('.pl-tabs button',sec),sh=$('.pl-sh',sec);
  const B=P.map(p=>$('.pl-back',p)),DF=P.map(p=>$('.pl-front .pl-dim',p)),DB=P.map(p=>$('.pl-back .pl-dim',p));
  const wideQ=W.matchMedia('(min-width:960px) and (min-height:560px) and (hover:hover) and (pointer:fine)');
  let mode='',vw=0,vh=0,pw=0,ph=0,T=0,G=0,cy=0,PRE='',raf=0,vis=false,cur=-9,c=0,tw=null;
  const put=(el,k,v)=>{const s=el.__s||(el.__s={});if(s[k]!==v){s[k]=v;el.style[k]=v}};
  const wipe=el=>{el.__s={};el.removeAttribute('style')};
  const pageTop=el=>el.getBoundingClientRect().top+W.scrollY;
  const jit=i=>[3.2,-4.5,2,-2.6,5,-1.5][i%6],jx=i=>[.012,-.02,.016,-.008,.02,-.014][i%6];

  /* ---------------- wide screens: the pinned 3D stack ---------------- */
  const STEP=.5,TAIL=.08,MS=1150;                     /* screens of track per plate, and how long one plate takes */
  /* the rim: short strips on edge all the way round, corners included, so a plate has thickness from every side */
  const strips=(el,n)=>Array.from({length:n},()=>{const e=document.createElement('i');e.className='pl-e';el.appendChild(e);return e});
  let rims=null,rimb=null;
  function rim(es,K,w0,h0,z){const R=pw*.075,w=w0/2,h=h0/2;let n=0;
    const lay=(x,y,a,l)=>{es[n++].style.cssText=`width:${(l+1).toFixed(1)}px;height:${T}px;margin:${-T/2}px 0 0 ${(-(l+1)/2).toFixed(1)}px;transform:translate3d(${x.toFixed(2)}px,${y.toFixed(2)}px,${z}px) rotateZ(${a.toFixed(2)}deg) rotateX(90deg);--l:${(.5-.5*Math.cos((a-55)*Math.PI/180)).toFixed(2)}`};
    lay(0,-h,0,w0-2*R);lay(w,0,90,h0-2*R);lay(0,h,180,w0-2*R);lay(-w,0,270,h0-2*R);
    [[w-R,-h+R,0],[w-R,h-R,90],[-w+R,h-R,180],[-w+R,-h+R,270]].forEach(([cx,ky,a0])=>{for(let k=0;k<K;k++){const st=90/K,a=a0+(k+.5)*st,t=(a-90)*Math.PI/180,r=R*Math.cos(st/2*Math.PI/180);lay(cx+r*Math.cos(t),ky+r*Math.sin(t),a,2*R*Math.sin(st/2*Math.PI/180))}})}
  const RX=57,sn=Math.sin(RX*Math.PI/180),cs=Math.cos(RX*Math.PI/180);
  const pile=(x,y,sc,lvl,rz)=>{const h=lvl*(T+1.5)*sc;return{x,y:y-sn*h,z:cs*h,rx:RX,ry:0,rz,s:sc,o:0}};
  /* the waiting stack: large beside the title, then smaller and out to the right */
  const wait=(i,q)=>pile(lerp(vw*.23,vw*.425,q)+jx(i)*pw*lerp(1,.5,q),lerp(vh*.17,vh*.3,q),lerp(.7,.34,q),N-1-i,-31+jit(i));
  const done=i=>pile(-vw*.425+jx(i)*pw*.5,vh*.3,.34,i,27-jit(i));
  const mix=(a,b,t)=>({x:lerp(a.x,b.x,t),y:lerp(a.y,b.y,t),z:lerp(a.z,b.z,t),rx:lerp(a.rx,b.rx,t),ry:lerp(a.ry,b.ry,t),rz:lerp(a.rz,b.rz,t),s:lerp(a.s,b.s,t),o:lerp(a.o,b.o,t)});
  const mid={x:0,y:0,z:0,rx:0,ry:0,rz:0,s:1,o:0};
  function pose(i,fall){const t=c-(i+1),q=ss(clamp(c,0,1));mid.y=cy;let o,u=0;
    if(t<=-1){o=wait(i,q);if(fall<1){const k=N-1-i,f=clamp((fall*1.9-k*.18)/.8,0,1),d=1-f*f;o.y-=d*vh*1.4;o.rx-=d*(16+k*3);o.ry+=d*(k%2?-20:22);o.rz+=d*(k%2?46:-38);o.off=f<=0}}
    else if(t<0){const e=io(ramp(t,-1,-.26));u=ss(ramp(t,-.5,0));o=mix(wait(i,q),mid,e);const up=Math.sin(e*Math.PI);o.y-=up*vh*.1;o.z+=up*pw*.3}
    else{const e=io(ramp(t,.2,.96));u=1-ss(ramp(t,0,.44));o=mix(mid,done(i),e);const up=Math.sin(e*Math.PI);o.y-=up*vh*.08;o.z+=up*pw*.18}
    o.o=u;o.x-=u*(pw+G)/2;return o}
  function render(fall){
    const bg=ss(ramp(c,.05,.6));put(night,'opacity',bg.toFixed(3));const th=bg>.5?'dark':'light';if(sec.dataset.theme!==th){sec.dataset.theme=th;W.__navTheme&&W.__navTheme()}
    const tt=ss(ramp(c,0,.4));put(title,'opacity',(1-tt).toFixed(3));put(title,'transform',`translate3d(0,${(-tt*vh*.07).toFixed(1)}px,0)`);put(title,'visibility',tt>=1?'hidden':'visible');
    const hu=ramp(c,.55,.95);put(hud,'opacity',hu.toFixed(3));put(hud,'visibility',hu>0?'visible':'hidden');put(bar,'transform',`scaleX(${clamp(c/N,0,1).toFixed(4)})`);
    P.forEach((p,i)=>{const o=pose(i,fall),t=c-(i+1);put(p,'visibility',o.off?'hidden':'visible');if(o.off)return;
      put(p,'transform',PRE+`translate3d(${o.x.toFixed(2)}px,${o.y.toFixed(2)}px,${o.z.toFixed(2)}px) rotateX(${o.rx.toFixed(3)}deg) rotateY(${o.ry.toFixed(3)}deg) rotateZ(${o.rz.toFixed(3)}deg) scale3d(${o.s.toFixed(4)},${o.s.toFixed(4)},${o.s.toFixed(4)})`);
      put(p,'zIndex',String(t<=-1?20-i:t<0?70:t<.55?60:30+i));
      const b=B[i],th=180*(1-o.o);put(b,'visibility',o.o>.002&&!o.off?'inherit':'hidden');put(b,'transform',`translateZ(${T/2}px) rotateY(${th.toFixed(2)}deg)`);
      put(DF[i],'opacity',(t<=-1?.34*bg:t>=1?.34:t<0?.34*bg*(1-ramp(t,-1,-.4)):.34*ramp(t,.4,1)).toFixed(3));
      put(DB[i],'opacity',clamp(.62*Math.abs(Math.sin(th*Math.PI/180)),0,.7).toFixed(3))});
    const q=ss(clamp(c,0,1));put(sh,'opacity',(ramp(fall,.5,1)*(1-q)*.9).toFixed(3));
    put(sh,'transform',PRE+`translate3d(${(vw*.23+pw*.05).toFixed(1)}px,${(vh*.17+T*.9).toFixed(1)}px,${(-T*.6).toFixed(1)}px) rotateX(${RX}deg) rotateZ(-31deg) scale(.73)`);
    const k=clamp(Math.round(c)-1,-1,N-1);if(k!==cur){cur=k;const j=Math.max(0,k);num.textContent=j+1;nm.textContent=P[j].dataset.name;tabs.forEach((t,n)=>t.setAttribute('aria-current',n===j?'true':'false'));P.forEach((p,n)=>{p.inert=n!==k;p.classList.toggle('is-cur',n===k)})}}
  const stops=()=>{if(mode==='pin'){const y=pageTop(track);return Array.from({length:N+1},(_,k)=>y+k*STEP*vh)}
    if(mode==='stk'){const y=pageTop(world);return P.map((p,i)=>y+tops[i]-stick[i])}return[]};
  function pinFrame(now){const s=-track.getBoundingClientRect().top/vh,goal=clamp(Math.round(s/STEP),0,N),fall=clamp(1+s/.86,0,1);
    /* the plates move on their own clock towards the plate the scroll is at, so a fast scroll can't rush them */
    if(!tw||tw.to!==goal){if(goal!==c)tw={a:c,to:goal,t0:now,ms:MS*Math.pow(Math.max(.4,Math.abs(goal-c)),.62)};else tw=null}
    if(tw){const p=clamp((now-tw.t0)/tw.ms,0,1);c=lerp(tw.a,tw.to,p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2);if(p>=1){c=tw.to;tw=null}}
    render(fall);return !!tw}

  /* ---------------- phones and tablets: cards that slide over each other ---------------- */
  let tops=[],stick=[],hs=0;
  function layStack(){vh=W.innerHeight;P.forEach(p=>{p.style.height='';p.style.transform='none'});hs=Math.max(...P.map(p=>p.offsetHeight));const gap=18,nav=70;
    stick=P.map((p,i)=>Math.min(nav+i*9,vh-hs-14+i*3));tops=P.map((p,i)=>i*(hs+gap));
    P.forEach((p,i)=>{p.style.height=hs+'px';p.style.top=stick[i]+'px';p.style.marginBottom=(i<N-1?gap:0)+'px';p.style.zIndex=i+1})}
  function stkFrame(){const y=-world.getBoundingClientRect().top;P.forEach((p,i)=>{let d=0;for(let k=i+1;k<N;k++)d+=ramp(y,tops[k]-stick[k]-hs*.8,tops[k]-stick[k]);
      put(p,'transform',d>0?`scale(${(1-Math.min(d,4)*.028).toFixed(4)})`:'none');const q=(Math.min(d,1)*.4).toFixed(3);if(p.__d!==q){p.__d=q;p.style.setProperty('--d',q)}});
    document.documentElement.classList.toggle('pl-in-view',y>-vh*.6&&y<world.offsetHeight-vh*.3);return false}

  function setMode(){const m=wideQ.matches?'pin':'stk';if(m!==mode){mode=m;sec.classList.toggle('on',m==='pin');sec.classList.toggle('stk',m==='stk');[track,stage,world,title,night,hud,bar,sh,...P,...B,...DF,...DB].forEach(wipe);
      P.forEach((p,i)=>{p.style.setProperty('--c',p.dataset.c);p.__d='';p.inert=false;p.classList.remove('is-cur')});document.documentElement.classList.remove('pl-in-view');sec.dataset.theme='light';cur=-9;tw=null}
    if(m==='pin'){if(!rims){rims=P.map(p=>strips(p,4+4*4));rimb=B.map(b=>strips(b,4+4*3))}
      vw=stage.clientWidth;vh=stage.clientHeight;const nav=84,hd=88,room=vh-nav-hd;ph=Math.min(room,640);G=12;pw=Math.min(ph*.76,(vw*.76-G)/2,480);T=Math.round(pw*.056);cy=(nav-hd)/2;
      world.style.cssText=`--pw:${pw.toFixed(1)}px;--ph:${ph.toFixed(1)}px;--t:${T}px;--g:${G}px;--u:${Math.min(ph/620,pw/440).toFixed(4)}`;
      /* every plate carries its own copy of the same camera, so plates are layered by z-index and never cut into each other */
      const oy=(vh*.08).toFixed(1);PRE=`translate3d(0,-${oy}px,0) perspective(${Math.round(Math.max(vw,vh)*1.35)}px) translate3d(0,${oy}px,0) `;
      track.style.height=((N*STEP+TAIL+1)*vh).toFixed(0)+'px';rims.forEach(r=>rim(r,4,pw,ph,0));rimb.forEach(r=>rim(r,3,pw,ph,-T/2));
      c=clamp(Math.round(-track.getBoundingClientRect().top/vh/STEP),0,N);tw=null}
    else layStack()}
  function frame(now){raf=0;const more=mode==='pin'?pinFrame(now):stkFrame();if(more&&vis)kick()}
  const kick=()=>{if(!raf&&vis)raf=requestAnimationFrame(frame)};
  const ctl=JV.steps({el:sec,stops,ms:()=>mode==='pin'?980:620});
  tabs.forEach((t,i)=>t.addEventListener('click',()=>ctl.go(i+1,700)));
  new IntersectionObserver(es=>{vis=es[0].isIntersecting;sec.classList.toggle('far',!vis);if(vis)kick()},{rootMargin:'60% 0px'}).observe(sec);
  W.addEventListener('scroll',kick,{passive:true});let rw=0;
  /* phone address bars change the height all the time, so only a real change of size re-measures there */
  const size=f=>{if(!f&&mode==='stk'&&W.innerWidth===rw&&!wideQ.matches)return;rw=W.innerWidth;setMode();frame(performance.now())};
  W.addEventListener('resize',()=>size());W.addEventListener('load',()=>size(true));document.fonts&&document.fonts.ready.then(()=>size(true));size(true)});
