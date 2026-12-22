/* Kip's gestures: swipe sideways and he spins all the way round, tap and he smiles and hops,
   double tap and he tips over, sees stars, then gets back up. His screen lights a dot face only when he reacts. */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const {clamp,$,$$,calm:reduce}=JV,W=window,D=document;
  const bots=$$('.kip');if(!bots.length)return;
  const FACES={
    smile:['.............','.............','..#.......#..','.#.#.....#.#.','.............','.............','.............','..#.......#..','...#.....#...','....#####....','.............'],
    dizzy:['.............','.#...#.#...#.','..#.#...#.#..','...#.....#...','..#.#...#.#..','.#...#.#...#.','.............','.....###.....','....#...#....','.....###.....','.............']};
  const SRC='media/robot/kip-spin.webp';let sheet=0; /* 0 not asked, 1 loading, 2 ready */
  function loadSheet(){if(sheet)return;sheet=1;const im=new Image();im.decoding='async';
    im.onload=()=>{sheet=2;bots.forEach(b=>b.classList.add('ready-spin'))};im.onerror=()=>{sheet=0};im.src=SRC}
  /* warm the sprite once a Kip is close to the screen */
  const io=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){JV.whenMedia(loadSheet);io.disconnect()}},{rootMargin:'300px 0px'});
  bots.forEach(b=>io.observe(b));
  const ei=t=>t*t*t,eo=t=>1-Math.pow(1-t,3),bk=t=>{const c=1.9;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};

  bots.forEach(b=>{
    const bod=$('.kip-bod',b),spin=$('.kip-spin',b),scrA=$('.kip-scr[data-pose=a]',b);
    let st=null,tapT=0,tapTimer=0,ang=0,anim=0,faceT=0;
    const busy=on=>b.classList.toggle('busy',on),isBusy=()=>b.classList.contains('busy');
    function frame(a){a=((a%360)+360)%360;const k=Math.round(a/7.5)%48;spin.style.backgroundPosition=`${((k%8)*100/7).toFixed(3)}% ${(Math.floor(k/8)*100/5).toFixed(3)}%`}
    function led(){let s=$('.kip-led',b);if(s||!scrA)return s;s=D.createElementNS('http://www.w3.org/2000/svg','svg');
      s.setAttribute('viewBox','0 0 130 110');s.setAttribute('class','kip-led');s.setAttribute('aria-hidden','true');scrA.appendChild(s);return s}
    function face(name,ms){const s=led();clearTimeout(faceT);
      if(s&&name&&s.__f!==name){s.__f=name;const F=FACES[name];let g='',h='';
        for(let r=0;r<11;r++)for(let c=0;c<13;c++){const x=c*10+5,y=r*10+5;
          if(F[r][c]==='#'){g+=`<circle class="gw" cx="${x}" cy="${y}" r="6.6"/>`;h+=`<circle class="on" cx="${x}" cy="${y}" r="3.7"/>`}else h+=`<circle cx="${x}" cy="${y}" r="3.2"/>`}
        s.innerHTML=g+h}
      if(name){b.classList.remove('led');void b.offsetWidth;b.classList.add('led')}else b.classList.remove('led');
      if(name&&ms)faceT=setTimeout(()=>face(null),ms)}
    function glow(){b.classList.remove('glow');void b.offsetWidth;b.classList.add('glow');clearTimeout(b.__gt);b.__gt=setTimeout(()=>b.classList.remove('glow'),650)}
    function hop(){if(reduce)return;b.classList.remove('boing');void b.offsetWidth;b.classList.add('boing');clearTimeout(b.__bt);b.__bt=setTimeout(()=>b.classList.remove('boing'),800)}
    function calm(){clearTimeout(b._wt);b.classList.remove('wave','happy')}

    function smile(){calm();glow();face('smile',1700);hop()}

    function release(vel){const rate=vel*360/(b.clientWidth*2.4)*1000,proj=ang+rate*.22;
      const target=Math.abs(proj)<70?0:Math.sign(proj)*360*Math.max(1,Math.round(Math.abs(proj)/360));
      const a0=ang,dur=clamp(Math.abs(target-a0)*2.4,360,1150),t0=performance.now();let swapped=false;
      const step=n=>{const u=clamp((n-t0)/dur,0,1);ang=a0+(target-a0)*eo(u);frame(ang);
        /* swap back to the still pose while he is still turning, so the change hides in the motion */
        if(!swapped&&(u>.8||Math.abs(target-ang)<16)){swapped=true;b.classList.remove('spinning')}
        if(u<1)anim=requestAnimationFrame(step);else{ang=0;busy(false);if(Math.abs(target)>=360){glow();face('smile',1100)}hop()}};
      anim=requestAnimationFrame(step)}

    function fall(){if(isBusy())return;busy(true);calm();glow();
      if(reduce){face('dizzy');setTimeout(()=>{face('smile',900);busy(false)},1400);return}
      let stars=$('.kip-stars',b);if(!stars){stars=D.createElement('span');stars.className='kip-stars';stars.innerHTML='<i></i><i></i><i></i>';bod.appendChild(stars)}
      const S=$$('i',stars),T={fall:420,bounce:870,up0:2300,up1:3000},t0=performance.now();face('dizzy');
      const step=n=>{const t=n-t0;let a;
        if(t<T.fall)a=-82*ei(t/T.fall);
        else if(t<T.bounce){const v=(t-T.fall)/(T.bounce-T.fall);a=-82+7*Math.sin(Math.PI*v)*(1-v*.4)}
        else if(t<T.up0)a=-82;
        else if(t<T.up1)a=-82*(1-bk((t-T.up0)/(T.up1-T.up0)));
        else a=0;
        bod.style.transform=a?`rotate(${a.toFixed(2)}deg)`:'';
        b.classList.toggle('dizzy',t>T.fall-60&&t<T.up0+80);
        S.forEach((s,j)=>{const q=t/1000*5.2+j*2.094;s.style.left=(50+40*Math.cos(q)).toFixed(1)+'%';s.style.top=(50+30*Math.sin(q)).toFixed(1)+'%';s.style.transform=`scale(${(.75+.25*Math.sin(q)).toFixed(2)})`});
        if(t<T.up1)anim=requestAnimationFrame(step);else{bod.style.transform='';busy(false);face('smile',900)}};
      anim=requestAnimationFrame(step)}

    b.addEventListener('pointerenter',loadSheet);
    b.addEventListener('pointerdown',e=>{if(isBusy()||e.button>0)return;loadSheet();
      st={id:e.pointerId,x0:e.clientX,y0:e.clientY,lx:e.clientX,lt:performance.now(),v:0,spin:false,w:b.clientWidth}});
    b.addEventListener('pointermove',e=>{if(!st||e.pointerId!==st.id)return;const dx=e.clientX-st.x0,dy=e.clientY-st.y0;
      if(!st.spin){if(reduce||sheet!==2||Math.abs(dx)<10||Math.abs(dx)<Math.abs(dy)*1.2)return;
        st.spin=true;try{b.setPointerCapture(st.id)}catch(_){}cancelAnimationFrame(anim);calm();face(null);busy(true);b.classList.add('spinning')}
      const n=performance.now(),dt=Math.max(1,n-st.lt);st.v=.65*st.v+.35*(-(e.clientX-st.lx)/dt);st.lx=e.clientX;st.lt=n;
      ang=-dx*360/(st.w*2.4);frame(ang)});
    const up=e=>{if(!st||e.pointerId!==st.id)return;const s=st;st=null;
      if(s.spin){release(s.v);return}
      if(e.type!=='pointerup'||isBusy())return;
      const n=performance.now();
      if(n-tapT<330){clearTimeout(tapTimer);tapT=0;fall();return}
      tapT=n;tapTimer=setTimeout(()=>{tapT=0;smile()},250)};
    b.addEventListener('pointerup',up);b.addEventListener('pointercancel',up);
    b.addEventListener('dragstart',e=>e.preventDefault());
  });
});
