/* One scroll, one stop. A scene registers the page positions where it rests; a wheel or trackpad gesture then moves to the next one
   and no further, however hard it is pushed. Phones get the same from the browser's own snapping. Scrollbar, keyboard and tabs still work. */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const W=window,D=document,H=D.documentElement,{clamp}=JV,S=[];
  let endT=0,last=-1e4,prev=0,raf=0;
  const soft=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
  function go(y,ms){const now=performance.now();endT=now+ms;H.classList.remove('snap');const L=JV.lenis;
    if(L){L.scrollTo(y,{duration:ms/1000,easing:soft,lock:true,force:true});return}
    const a=W.scrollY;cancelAnimationFrame(raf);const f=t=>{const p=clamp((t-now)/ms,0,1);W.scrollTo({top:a+(y-a)*soft(p),behavior:'instant'});if(p<1)raf=requestAnimationFrame(f)};raf=requestAnimationFrame(f)}
  function next(dir,push,fresh){       /* returns true when the scene takes the gesture */
    const y=W.scrollY,L=JV.lenis,tgt=L?L.targetScroll:y;
    for(const s of S){const v=s.stops();if(!v.length)continue;const a=v[0],b=v[v.length-1];
      if(y>=a-2&&y<=b+2){let i=-1;if(dir>0)i=v.findIndex(q=>q>y+6);else for(let k=v.length-1;k>=0;k--)if(v[k]<y-6){i=k;break}
        if(i<0)return !fresh;if(fresh)go(v[i],s.ms(i,dir));return true}
      if((dir>0&&y<a&&Math.max(tgt,y)+push>=a-2)||(dir<0&&y>b&&Math.min(tgt,y)+push<=b+2)){const q=dir>0?a:b;go(q,clamp(Math.abs(q-y)*1.3,300,900));return true}}
    return false}
  const busy=()=>D.body.classList.contains('menu-open')||H.classList.contains('md-open')||H.classList.contains('ld-on');
  W.addEventListener('wheel',e=>{if(!S.length||e.ctrlKey||busy()||!e.deltaY||Math.abs(e.deltaX)>Math.abs(e.deltaY))return;
    const dy=e.deltaY*(e.deltaMode===1?32:e.deltaMode===2?innerHeight:1),n=performance.now(),abs=Math.abs(dy);
    /* a fresh push, not the tail of the last one: after a pause, or clearly stronger, or a real wheel click */
    const fresh=n-last>160||abs>prev*1.3+3||(abs>=50&&n>endT+90);last=n;prev=Math.max(abs,prev*.85);H.classList.remove('snap');
    if(n<endT||next(Math.sign(dy),dy,fresh)){e.preventDefault();e.stopImmediatePropagation()}},{passive:false,capture:true});
  D.addEventListener('keydown',e=>{if(!S.length||busy()||e.altKey||e.ctrlKey||e.metaKey)return;const t=e.target,tag=t&&t.tagName;
    if(/^(INPUT|TEXTAREA|SELECT)$/.test(tag||'')||(e.key===' '&&/^(BUTTON|A|SUMMARY)$/.test(tag||'')))return;
    const d=e.key==='ArrowDown'||e.key==='PageDown'||(e.key===' '&&!e.shiftKey)?1:e.key==='ArrowUp'||e.key==='PageUp'||(e.key===' '&&e.shiftKey)?-1:0;if(!d)return;
    if(performance.now()<endT||next(d,d*(e.key.startsWith('Arrow')?60:innerHeight*.9),true))e.preventDefault()});
  /* touch: invisible markers the browser may not scroll past in one swipe */
  const mark=s=>{const top=s.el.getBoundingClientRect().top+W.scrollY,v=s.stops();while(s.m.length<v.length){const i=D.createElement('i');i.className='snap-at';i.setAttribute('aria-hidden','true');s.el.appendChild(i);s.m.push(i)}
    s.m.forEach((m,k)=>{m.style.display=k<v.length?'':'none';if(k<v.length)m.style.top=(v[k]-top).toFixed(1)+'px'})};
  /* a slow swipe can end between two stops, out of reach of the snapping: once the page is still it glides on to the next stop
     in the direction of the swipe, or back if the finger barely moved. A new touch always wins over the glide */
  let down=false,armed=false,idle=0,from=0;
  W.addEventListener('touchstart',()=>{if(!S.length)return;down=true;clearTimeout(idle);
    if(performance.now()<endT){endT=0;cancelAnimationFrame(raf);const L=JV.lenis;L&&L.scrollTo(W.scrollY,{immediate:true,force:true})}
    if(!armed)from=W.scrollY;S.forEach(mark);H.classList.add('snap')},{passive:true});
  const wait=()=>{clearTimeout(idle);if(armed&&!down)idle=setTimeout(settle,130)};
  const lift=e=>{if(e.touches&&e.touches.length)return;down=false;armed=true;wait()};
  W.addEventListener('touchend',lift,{passive:true});W.addEventListener('touchcancel',lift,{passive:true});W.addEventListener('scroll',wait,{passive:true});
  function settle(){armed=false;if(down||busy()||performance.now()<endT)return;
    const y=W.scrollY,d=y-from,h=innerHeight;if(Math.abs(d)<2)return;
    for(const s of S){const v=s.stops();if(!v.length)continue;const a=v[0],b=v[v.length-1];let q=null;
      if(y>a&&y<b){const near=v.reduce((m,k)=>Math.abs(k-y)<Math.abs(m-y)?k:m,a);
        q=Math.abs(near-y)<h*.1||Math.abs(d)<h*.06?near:d>0?v.find(k=>k>y):v[v.findIndex(k=>k>y)-1]}
      else if(d>0&&y<a&&a-y<h*.3)q=a;else if(d<0&&y>b&&y-b<h*.3)q=b;
      if(q===null)continue;if(Math.abs(q-y)>2)go(q,clamp(Math.abs(q-y)*1.25,240,640));return}}
  /* stops(): page positions in order. ms(i,dir): how long the move to stop i takes */
  JV.steps=s=>{s.m=[];S.push(s);return{go:(i,ms)=>{const v=s.stops();go(v[clamp(i,0,v.length-1)],ms||s.ms(i,1))},mark:()=>mark(s)}};
});
