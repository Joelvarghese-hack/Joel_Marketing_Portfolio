/* The three steps on a skill page: Kip does the rounds on a clay cargo bike. One scroll rides to the next stop, the box fills up on the way,
   and after the third stop the road simply starts again. The road is one picture that repeats (blender/road.py), the bike is 20 frames of one
   turn of the pedals (blender/bike.py). All lengths are in the units of those scenes; --u is one unit in pixels, set in CSS. */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const {clamp,$,$$,reduce}=JV,W=window,root=$('.rn');if(!root)return;
  const st=$('.rn-stage',root),road=$('.rn-road',root),signs=$('.rn-signs',root),bike=$('.rn-bike',root),film=$('.rn-film',bike),shade=$('.rn-sh',root),items=$$('.rn-in',bike),cards=$$('.rn-cards li',root),back=$('.rn-back',root),bar=$('.rn-bar i',root);
  const GAP=6.6,P=GAP*3,REAR=-1.24,FRONT=2.12,ROLL=2*Math.PI*.615,STEP=.62,N=4;
  const h=x=>-.62*Math.pow(Math.abs(Math.sin(Math.PI*x/GAP)),5);
  const near=()=>root.classList.add('near');
  if(reduce){near();return}
  root.classList.add('live');
  let u=60,vw=1,vh=1,slim=false,t=0,on=false,raf=0,last=0,cur=-1,shown=-1;
  function measure(){vw=st.clientWidth;vh=st.clientHeight;slim=vw<820;root.classList.toggle('slim',slim);
    if(slim)root.style.setProperty('--card',Math.max(back.offsetHeight,...cards.map(c=>c.offsetHeight))+'px');
    root.style.height=((N-1)*STEP+1.12)*vh+'px';u=road.offsetHeight/5.35;shown=-1}
  const where=()=>{const r=root.getBoundingClientRect();return r.top>0?-clamp(r.top/vh,0,1)*.9:clamp(-r.top/vh/STEP,0,N-1)};
  function draw(){
    const x=(t-1)*GAP;                                   /* where the bike is on the road; 0 is stop two */
    const cam=slim?x+.5:0,mid=vw/2;                      /* phones follow the bike, wide screens watch it pass and come round again */
    let sx=(x-cam)*u;if(!slim){const half=mid/u+3.4,lap=half*2;let v=x;if(t>2){const go=half-GAP,all=go+half-GAP;const d=(t-2)*all;v=d<go?GAP+d:-half+(d-go)}sx=v*u}
    const wx=slim?x:(sx/u),zr=h(wx+REAR),zf=h(wx+FRONT),a=Math.atan2(zf-zr,FRONT-REAR),z=zr-REAR*Math.sin(a);
    const run=slim||t<=2?x:GAP+(t-2)*(mid/u*2+6.8-GAP*2);
    const f=((Math.floor(run/ROLL*20)%20)+20)%20;
    road.style.backgroundPositionX=signs.style.backgroundPositionX=(mid-cam*u-P*u/2).toFixed(1)+'px';
    bike.style.transform=`translate3d(${(mid+sx).toFixed(1)}px,${(-z*u).toFixed(1)}px,0) rotate(${(-a).toFixed(4)}rad)`;
    shade.style.transform=`translate3d(${(mid+sx).toFixed(1)}px,${(-(zr+zf)/2*u).toFixed(1)}px,0) rotate(${(-a).toFixed(4)}rad)`;
    if(f!==shown){shown=f;film.style.backgroundPosition=`${f%5*25}% ${Math.floor(f/5)*100/3}%`}
    const k=clamp(Math.round(t),0,N-1);bar.style.transform=`scaleX(${clamp(t/(N-1),0,1).toFixed(4)})`;
    const box=[t>-.12&&t<9,t>.88&&t<2.5,t>1.88&&t<2.5];items.forEach((e,i)=>e.classList.toggle('in',box[i]));
    if(k!==cur){cur=k;cards.forEach((c,i)=>{c.classList.toggle('on',i<k);c.classList.toggle('here',i===k)});root.classList.toggle('round',k===3)}}
  function loop(now){raf=on?requestAnimationFrame(loop):0;const dt=clamp((now-last)/1000,.001,.05);last=now;
    const d=where()-t,v=(1.05+Math.max(0,Math.abs(d)-1)*1.1)*dt;const n=Math.abs(d)<.0012?t+d:t+clamp(d*(1-Math.exp(-dt*6)),-v,v);
    if(n!==t||cur<0){t=n;draw()}}
  const ctl=JV.steps({el:root,stops:()=>{const y=root.getBoundingClientRect().top+scrollY;return[0,1,2,3].map(k=>y+k*STEP*vh)},ms:()=>1000});
  root.addEventListener('focusin',e=>{const i=cards.findIndex(c=>c.contains(e.target));if(i>=0)ctl.go(i,500)});
  new IntersectionObserver(([e])=>{if(e.isIntersecting)near()},{rootMargin:'1600px 0px'}).observe(root);
  new IntersectionObserver(([e])=>document.documentElement.classList.toggle('rn-on',e.intersectionRatio>.55),{threshold:[.5,.6]}).observe(st);   /* phones: the round button steps aside */
  new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf){last=performance.now();raf=requestAnimationFrame(loop)}},{rootMargin:'60px 0px'}).observe(root);
  let rw=0;const fit=()=>{measure();t=where();cur=-1;draw()};
  W.addEventListener('resize',()=>{if(W.innerWidth===rw&&matchMedia('(pointer:coarse)').matches)return;rw=W.innerWidth;fit()});
  rw=W.innerWidth;fit();document.fonts&&document.fonts.ready.then(fit);
});
