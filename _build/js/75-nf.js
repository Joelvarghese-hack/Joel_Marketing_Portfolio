/* 404: Kip walks in with his bindle, stops, shakes his head, sighs and heads off fast.
   The compass in the 0 hunts while he searches, then swings to point at "Take me home" (and at "See my portfolio" while you hover it).
   Kip comes back for another lap every so often; the compass only hunts the first time. */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const {clamp,$,calm:reduce}=JV;const st=$('.nf');if(!st)return;
  const sc=$('.nf-scene',st),kip=$('.nf-kip',st),sh=$('.nf-sh',st),bub=$('.nf-bub',st),zero=$('.nf-zero',st),cn=$('.nf-zero .cn',st),
        hw=$('.nf-hw',st),home=$('.nf-home',st),port=$('.nf-port',st);
  const T={in0:.45,stop:2.9,shake0:3.15,shake1:4.35,go0:4.75,go1:7.15,find:6.2,ping:7.2,end:7.4},C=T.end+4.2,STOPX=.17,LEFT=-.14,RIGHT=1.16;
  const rp=(t,a,b)=>clamp((t-a)/(b-a),0,1),eo=t=>1-Math.pow(1-t,3);
  let W=0,KW=0,KH=0,BW=0,aims={home:0,port:0},want='home';
  function measure(){W=sc.clientWidth;KW=kip.offsetWidth;KH=kip.offsetHeight;BW=bub.offsetWidth;
    const z=zero.getBoundingClientRect(),zx=z.left+z.width/2,zy=z.top+z.height/2;
    const ang=el=>{const r=el.getBoundingClientRect();return Math.atan2(r.left+r.width/2-zx,-(r.top+r.height/2-zy))*57.2958};
    aims.home=ang(home);aims.port=ang(port)}
  /* Kip's centre as a fraction of the dock width */
  function kx(t){if(t<T.in0)return LEFT;
    if(t<T.stop){const u=rp(t,T.in0,T.stop);return LEFT+(STOPX-LEFT)*(u<.85?u/.85*.92:.92+.08*eo((u-.85)/.15))}
    if(t<T.go0)return STOPX;
    const u=rp(t,T.go0,T.go1),a=.18,f=u<a?u*u/(2*a):u-a/2;return STOPX+(RIGHT-STOPX)*f/(1-a/2)}
  function walk(t){if(t>=T.in0&&t<T.stop)return t>T.stop-.25?rp(T.stop-t,0,.25):1;if(t>=T.go0&&t<T.go1)return rp(t,T.go0,T.go0+.22);return 0}
  function drawKip(t){const x=kx(t),w=walk(t),ph=t*Math.PI*(t>T.go0?3.5:2.9);
    let bob=-Math.abs(Math.sin(ph))*.032*w,tilt=Math.sin(ph)*3.6*w,sq=1-.025*w*Math.abs(Math.cos(ph));
    if(t>=T.stop&&t<T.go0)sq*=1+.006*Math.sin(t*4.2);                         /* breathing while he stands */
    let shake=0;if(t>=T.shake0&&t<T.shake1){const u=rp(t,T.shake0,T.shake1);shake=Math.sin(u*Math.PI*6)*5*(1-u)}
    const sigh=Math.sin(Math.PI*rp(t,T.shake1-.05,T.go0));sq*=1-.05*sigh;
    const px=x*W-KW*.45;
    kip.style.transform=`translate3d(${px.toFixed(1)}px,${(bob*KH).toFixed(1)}px,0) rotate(${(tilt+shake-2.5*sigh).toFixed(2)}deg) scaleY(${sq.toFixed(3)})`;
    sh.style.transform=`translate3d(${(x*W-KH*.28).toFixed(1)}px,0,0) scaleX(${(1+bob*3).toFixed(3)})`;sh.style.opacity=(1+bob*6).toFixed(2);
    const bo=Math.min(rp(t,T.shake0+.1,T.shake0+.35),1-rp(t,T.go0-.15,T.go0+.1));
    bub.style.opacity=bo.toFixed(2);
    bub.style.transform=`translate3d(${clamp(x*W+KW*.06,8,W-BW-8).toFixed(1)}px,${((1-bo)*8).toFixed(1)}px,0) scale(${(.85+.15*bo).toFixed(3)})`}

  /* compass needle: a spring that hunts at random, then settles on the button it is told to point at */
  let ang=0,vel=0,tgt=0,nxt=0,kk=0,found=false;
  const setNeedle=(a,j)=>{cn.style.transform=`rotate(${(a+(j||0)).toFixed(2)}deg)`};
  function needle(t,dt){if(!found&&t>=T.find)found=true;
    if(!found){if(t>=nxt){kk++;tgt=(Math.random()*2-1)*150+(kk%3?40:-60)+kk*25;nxt=t+.18+Math.random()*.3}}
    else{const g=aims[want];tgt=g+Math.round((ang-g)/360)*360}
    const k=found?260:520,d=found?9:13;let n=Math.max(1,Math.ceil(dt/(1/240)));const h=dt/n;
    while(n--){vel+=(k*(tgt-ang)-d*vel)*h;ang+=vel*h}
    setNeedle(ang,found?0:Math.sin(t*70)*1.6);return found&&Math.abs(tgt-ang)<.05&&Math.abs(vel)<.05}

  if(reduce){const still=()=>{measure();drawKip(T.stop);bub.style.opacity=0;setNeedle(aims[want])};
    for(const [el,w] of [[home,'home'],[port,'port']]){el.addEventListener('pointerenter',()=>{want=w;still()});el.addEventListener('focus',()=>{want=w;still()});
      el.addEventListener('pointerleave',()=>{want='home';still()});el.addEventListener('blur',()=>{want='home';still()})}
    addEventListener('resize',still);document.fonts.ready.then(still);still();return}

  let raf=0,last=0,t0=0,pinged=false;
  function frame(now){raf=0;const dt=Math.min(.05,(now-last)/1000||0);last=now;
    const t=(now-t0)/1000;
    drawKip(t<C?t:(t-C)%C);                       /* every lap: he walks on, gives up, walks off, then a pause off screen */
    if(!pinged&&t>=T.ping){pinged=true;hw.classList.add('ping');setTimeout(()=>hw.classList.remove('ping'),3200)}
    needle(t,dt);
    raf=requestAnimationFrame(frame)}
  const point=w=>{want=w;found=true};             /* any hover or focus ends the hunt at once */
  for(const [el,w] of [[home,'home'],[port,'port']]){el.addEventListener('pointerenter',()=>point(w));el.addEventListener('focus',()=>point(w));
    el.addEventListener('pointerleave',()=>point('home'));el.addEventListener('blur',()=>point('home'))}
  addEventListener('resize',measure,{passive:true});
  measure();document.fonts.ready.then(measure);     /* the buttons move a little once the fonts arrive, so aim again then */
  JV.onReady(()=>{t0=last=performance.now();if(!raf)raf=requestAnimationFrame(frame)});
  document.addEventListener('visibilitychange',()=>{if(document.hidden){cancelAnimationFrame(raf);raf=0;st.__hid=performance.now()}
    else if(!raf){if(st.__hid){t0+=performance.now()-st.__hid;st.__hid=0}last=performance.now();raf=requestAnimationFrame(frame)}});
});
