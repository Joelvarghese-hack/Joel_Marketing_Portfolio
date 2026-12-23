/* Skill pages: one clay scene per skill, in real 3D. This file runs the scroll (one scroll, one stop), the words, the colours and the light that
   follows the cursor; assets/clay.js (built from _build/clay) builds and draws the objects. Without WebGL a still picture takes its place. */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const {clamp,ss,$,$$,reduce,calm,fine}=JV,W=window,root=$('.clay');if(!root)return;
  const stage=$('.clay-stage',root),cv=$('.clay-cv',root),box=$('.clay-w',root),caps=$$('.clay-cap',root),tabs=$$('.clay-tabs button',root),N=caps.length,STEP=.62;
  const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),BG=root.dataset.bg.split(' ').map(hex),TH=root.dataset.th.split(' ');
  root.classList.add('live');
  let vw=1,vh=1,tall=false,view=null,t=0,on=false,raf=0,last=0,cur=-1,foot=0,px=0,py=0,mx=0,my=0,hot=0;
  const where=()=>clamp(-root.getBoundingClientRect().top/vh/STEP,0,N-1);
  function measure(){vw=stage.clientWidth;vh=stage.clientHeight;tall=vw<820||vw/vh<1;root.classList.toggle('tall',tall);
    /* phones: the words take the room they need at the bottom, and the scene fits whatever is left above them */
    if(tall){root.style.setProperty('--cap',Math.max(...caps.map(c=>c.offsetHeight))+4+'px');foot=box.offsetTop;root.style.setProperty('--foot',foot+'px')}
    root.style.height=((N-1)*STEP+1.12)*vh+'px';view&&view.size(vw,vh,tall,foot/vh)}
  function words(){const k=Math.round(t),i=Math.min(N-2,Math.floor(t)),f=ss(clamp(t-i,0,1));
    stage.style.backgroundColor=`rgb(${BG[i].map((a,n)=>Math.round(a+(BG[i+1][n]-a)*f))})`;
    caps.forEach((c,n)=>{const d=t-n,o=1-clamp((Math.abs(d)-.16)/.24,0,1);if(c._o===o&&o===0)return;c._o=o;c.style.opacity=o.toFixed(3);c.style.transform=`translate3d(0,${(-d*(tall?26:54)).toFixed(1)}px,0)`;c.style.pointerEvents=o>.6?'auto':'none'});
    if(k!==cur){cur=k;if(root.dataset.theme!==TH[k]){root.dataset.theme=TH[k];W.__navTheme&&W.__navTheme()}tabs.forEach((b,n)=>b.setAttribute('aria-current',n===k?'true':'false'))}}
  function loop(now){raf=on?requestAnimationFrame(loop):0;const dt=clamp((now-last)/1000,.001,.05);last=now;
    /* the scene follows the scroll at its own steady pace, so a hard flick never skips the good part */
    const g=where(),d=g-t,v=reduce?99:(.95+Math.max(0,Math.abs(d)-1)*.9)*dt;t=reduce||Math.abs(d)<.0015?g:t+clamp(d*(1-Math.exp(-dt*7)),-v,v);
    if(!fine&&!calm){px=Math.sin(now/2600)*.7;py=Math.sin(now/1900+1)*.5}
    if(!reduce){mx+=(px-mx)*(1-Math.exp(-dt*5));my+=(py-my)*(1-Math.exp(-dt*5))}
    words();view&&view.frame(t,now/1000,dt,mx,my)}
  const ctl=JV.steps({el:root,stops:()=>{const y=root.getBoundingClientRect().top+scrollY;return caps.map((_,k)=>y+k*STEP*vh)},ms:()=>1000});
  tabs.forEach((b,i)=>b.addEventListener('click',()=>ctl.go(i,800)));
  root.addEventListener('focusin',e=>{const i=caps.findIndex(c=>c.contains(e.target));if(i>=0&&i!==Math.round(where()))ctl.go(i,500)});
  root.addEventListener('pointermove',e=>{if(e.pointerType==='mouse'||!calm){px=e.clientX/vw*2-1;py=1-e.clientY/vh*2}},{passive:true});
  new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf){last=performance.now();raf=requestAnimationFrame(loop)}},{rootMargin:'80px 0px'}).observe(root);
  let rw=0;W.addEventListener('resize',()=>{if(W.innerWidth===rw&&!fine)return;rw=W.innerWidth;measure()});
  rw=W.innerWidth;measure();t=where();words();document.fonts&&document.fonts.ready.then(measure);
  const fail=()=>root.classList.add('nogl');
  let ok=false;try{const c=document.createElement('canvas');ok=!!(c.getContext('webgl2'))}catch(e){}
  if(!ok)fail();else import(new URL('assets/clay.js',document.baseURI).href).then(m=>m.start({kind:root.dataset.sk,canvas:cv,calm,reduce})).then(v=>{view=v;W.__clay=v;measure();cv.classList.add('in')}).catch(e=>{console.warn('clay scene:',e);fail()});
});
