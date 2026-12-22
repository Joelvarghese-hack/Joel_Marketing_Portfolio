/* Skills: five tall cards in a row. Scrolling opens the next card; a tap on a strip glides the page to that card.
   Phones get an accordion that a tap opens and closes, one card at a time. */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const {clamp,io,$,$$,reduce}=JV,W=window;
  const sec=$('.kd');if(!sec)return;
  const row=$('.kd-row',sec),P=$$('.kd-p',sec),N=P.length;if(!N)return;
  const tabs=P.map(p=>$('.kd-tab',p)),cts=P.map(p=>$('.kd-ct',p)),segs=$$('.kd-seg i',sec),num=$('.kd-num',sec);
  const mqPh=W.matchMedia('(max-width: 760px)');
  /* scroll map: a short lead-in, then each card holds open before the next one starts to open */
  const LEAD=.05,SPAN=.88,HOLD=.27;
  const sm=new JV.Smooth(11);
  let ph=null,c=60,E=600,cur=-1,raf=0,last=0,vis=false;
  const put=(el,k,v)=>{const s=el.__s||(el.__s={});if(s[k]!==v){s[k]=v;if(k.charCodeAt(0)===45)el.style.setProperty(k,v);else el.style[k]=v}};

  function setCur(i){if(i===cur)return;cur=i;
    P.forEach((p,k)=>{const on=k===i;p.classList.toggle('open',on);tabs[k].setAttribute('aria-expanded',on?'true':'false');cts[k].inert=!on});
    if(i>=0)num.innerHTML=`<b>Card ${i+1}</b> of ${N}`}
  function measure(){const m=mqPh.matches;
    if(m!==ph){ph=m;sec.classList.toggle('acc',ph);
      P.forEach(p=>{p.style.removeProperty('width');p.style.removeProperty('--o');p.__s={}});
      if(ph){const k=cur<0?0:cur;cur=-2;setCur(k);return}cur=-2}
    if(ph)return;
    const Wr=row.clientWidth,gap=parseFloat(getComputedStyle(row).columnGap)||10;
    c=Math.max(56,Wr*.07);E=Wr-(N-1)*(c+gap);put(row,'--E',E.toFixed(1)+'px')}
  function prog(){const r=sec.getBoundingClientRect(),span=r.height-W.innerHeight;return span>0?clamp(-r.top/span,0,1):0}
  function posAt(p){const u=clamp((p-LEAD)/SPAN,0,1)*(N-1),k=Math.min(N-2,Math.floor(u)),f=u-k;
    return k+(reduce?(f<.5?0:1):io(clamp((f-HOLD)/(1-2*HOLD),0,1)))}
  const pOf=i=>LEAD+SPAN*i/(N-1);
  function render(pos){
    P.forEach((p,i)=>{const o=clamp(1-Math.abs(pos-i),0,1);put(p,'width',(c+o*(E-c)).toFixed(2)+'px');put(p,'--o',o.toFixed(4))});
    segs.forEach((s,k)=>put(s,'transform',`scaleX(${clamp(pos-k+1,0,1).toFixed(4)})`));
    setCur(Math.round(pos))}
  function frame(now){raf=0;if(ph)return;const dt=clamp((now-last)/1000,.001,.05);last=now;
    const t=prog(),p=reduce?t:sm.step(t,dt);render(posAt(p));
    if(vis&&Math.abs(p-t)>1e-5)raf=requestAnimationFrame(frame)}
  function kick(){if(!raf&&!ph){last=performance.now();raf=requestAnimationFrame(frame)}}
  function goCard(i){const r=sec.getBoundingClientRect(),y=W.scrollY+r.top+pOf(i)*(r.height-W.innerHeight);JV.scrollToY(y)}

  tabs.forEach((t,i)=>t.addEventListener('click',()=>{
    if(ph){setCur(cur===i?-1:i);if(cur<0)tabs[i].setAttribute('aria-expanded','false');return}
    goCard(i)}));
  /* keyboard: moving focus onto a strip brings its card open, so focus never sits on a hidden card */
  row.addEventListener('focusin',e=>{if(ph)return;const t=e.target.closest('.kd-tab');if(!t)return;const i=tabs.indexOf(t);if(i>=0&&i!==cur&&e.target.matches(':focus-visible'))goCard(i)});

  new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis)kick()},{rootMargin:'20% 0px'}).observe(sec);
  W.addEventListener('scroll',kick,{passive:true});
  W.addEventListener('resize',()=>{measure();kick()});
  if(mqPh.addEventListener)mqPh.addEventListener('change',()=>{measure();kick()});
  measure();if(!ph){sm.x=prog();render(posAt(sm.x))}kick()});
