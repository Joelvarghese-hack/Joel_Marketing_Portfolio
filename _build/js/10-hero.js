/* Home opening, one sticky stage driven by scroll (time below is in scroll units, not seconds):
   0 to push1   the view pushes through the cabin window into the departures board on the pier
   push1 to dw1 the board goes dark and its four tiles close up into the wordmark
   wind, rel    the compass winds one full turn, then lets go of its four points
   mor          each point unfolds into a small browser card
   flip         the cards turn over and show projects
   wh           the cards join the wheel: Projects, on rotation. */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const {clamp,lerp,ramp,io,oc,$,$$,reduce}=JV,W=window,D=document;
  const sec=$('.hx');if(!sec)return;
  const q=n=>$(`[data-hx="${n}"]`,sec);
  const stage=q('stage'),scene=q('scene'),board=q('board'),dark=q('dark'),face=q('face'),haze=q('haze'),win=q('win'),copy=q('copy'),
    beat=q('beat'),big=q('big'),morph=q('morph'),cardsEl=q('cards'),ui=q('ui'),panel=q('panel'),chipsEl=q('chips'),skip=q('skip');
  const live=$('.hx-live',sec),fh=$('.hx-fh',face),tiles=$$('.hx-t',face),cards=$$('.hx-cd',cardsEl),polys=$$('polygon',morph);
  const elNum=q('num'),elName=q('name'),elRes=q('res'),elView=q('view'),dots=$$('i',q('dots'));
  const DATA=JSON.parse(q('data').textContent),N=DATA.length,CMP=q('cmp').innerHTML;
  const T={push1:2.8,dw1:3.7,wind0:3.9,wind1:4.7,rel0:4.75,rel1:5.45,mor0:5.45,mor1:6.3,flip0:6.35,wh0:7.7,wh1:8.9,end:10.4};
  const FORMED=T.wh1+.2;
  if(reduce)sec.classList.add('rm');

  /* write a style only when it changes */
  const put=(el,k,v)=>{const c=el.__s||(el.__s={});if(c[k]!==v){c[k]=v;if(k.charCodeAt(0)===45)el.style.setProperty(k,v);else el.style[k]=v}};
  const f2=x=>x.toFixed(2),f4=x=>x.toFixed(4);

  /* ---- geometry ---- */
  /* the art sits in a cover box; the board is drawn in its own 480 x 680 units and placed in that box.
     Phones and portrait tablets get the portrait painting (900 x 1600 units) with the board higher up. */
  const ART={w:{W:1920,H:1080,x:1000,y:230,s:1},p:{W:900,H:1600,x:382,y:252,s:.8}};
  const mqArt=W.matchMedia('(max-aspect-ratio: 4/5)'),mqTall=W.matchMedia('(max-aspect-ratio: 1/1)');
  let Wd=0,Ht=0,fcx=0,fcy=0,fW=1,fH=1,S=5,tall=false,TX=[0,0,0,0],cbox=null,FR={l:0,t:0,r:0,b:0},CK={x:0,y:0,rd:0,rr:0},LPS=[];
  let WY=300,CWb=300,CHb=188,slot=[],wc=300,ws=200,cw=230,R=900,stepPx=260,stepDeg=17;
  function measure(){
    Wd=stage.clientWidth;Ht=stage.clientHeight;tall=mqTall.matches;
    const A=mqArt.matches?ART.p:ART.w,ar=A.W/A.H,bw=Math.max(Wd,Ht*ar),bh=Math.max(Ht,Wd/ar),bx=(Wd-bw)/2,by=(Ht-bh)/2,u=bw/A.W,k=u*A.s;
    /* the face sits at (66, 70) in board units and is 371 x 200; its centre is (251.5, 170) */
    const fw=371*k,fhh=200*k;fW=fw;fH=fhh;fcx=bx+A.x*u+251.5*k;fcy=by+A.y*u+170*k;
    /* the board's frame and hood around the face centre, so the nav can turn light-on-dark once the frame sits behind the logo */
    FR={l:(48-251.5)*k,t:(36-170)*k,r:(465-251.5)*k,b:(296-170)*k};
    CK={x:(54-251.5)*k,y:(58-170)*k,rd:43*k,rr:51*k};
    const lg=$('.nav .brand');if(lg){const r=lg.getBoundingClientRect(),y=r.top+r.height/2;LPS=[[r.left+6,y],[r.left+r.width/2,y],[r.right-6,y]]}
    S=Math.min(Math.max(Wd/fw,Ht/fhh)*1.02,(.72*Ht)/(.66*fhh));
    /* where each tile has to slide so the four glyphs sit like the wordmark (the compass tile grows 1.22x) */
    const th=tiles[0].offsetHeight,F=th*.7;
    let ms=$('.hx-ms',face);
    if(!ms){ms=D.createElement('span');ms.className='wm hx-ms';ms.innerHTML='<span>j</span><span class="wm-o">'+CMP+'</span><span>e</span><span>l</span>';face.appendChild(ms)}
    ms.style.fontSize=F+'px';
    const kk=Array.from(ms.children),mw=ms.offsetWidth,fl=face.clientWidth,ow=kk[1].offsetWidth+.075*F,spread=.11*ow;
    TX=kk.map((c,i)=>{const tgt=fl/2-mw/2+c.offsetLeft+c.offsetWidth/2+(i===0?-spread:i===1?0:spread);
      const cur=tiles[i].offsetLeft+tiles[i].offsetWidth/2+(i===1?.0075*F:0);return tgt-cur});
    /* on narrow screens the push stops once the closed-up wordmark fills the width */
    S=Math.min(S,.84*Wd/(mw+2*spread+.22*ow));
    /* cards */
    if(!tall){wc=Math.min(.25*Wd,.42*Ht/.625);ws=wc*.68;cw=wc*.76;R=Ht*1.05;stepDeg=17;
      slot=[[.5,.25],[.765,.52],[.5,.79],[.235,.52]];stepPx=R*Math.sin(stepDeg*Math.PI/180)}
    else{wc=Math.min(.74*Wd,.36*Ht/.625);ws=wc*.86;cw=Math.min(.4*Wd,.2*Ht/.625);R=0;
      slot=[[.29,.33],[.71,.33],[.71,.55],[.29,.55]];stepPx=Wd*.8}
    /* free space: from under the filter chips to the bottom (desktop) or to the project text (phones) */
    {const hd=$('.hx-head',ui),top=hd.offsetTop+hd.offsetHeight+(tall?18:34);
      const bot=tall?panel.offsetTop-18:panel.offsetTop-18,ctl=tall?64:0,room=Math.max(120,bot-top-ctl);
      if(tall)wc=Math.min(.86*Wd,room/.625);else{const drop=R*(1-Math.cos(2*stepDeg*Math.PI/180));wc=Math.min(.31*Wd,Math.max(.2*Wd,(room-drop*.62)/.625))}
      ws=wc*(tall?.86:.68);if(!tall)cw=Math.min(cw,wc*.76);
      WY=top+(tall?Math.max(wc*.625,Math.min(room,wc*.625))/2+Math.max(0,(room-wc*.625)/2):wc*.3125+10);put(ui,'--wy',f2(WY)+'px')}
    /* the outer cards must stop above the project text: same spread, flatter arc when the screen is short */
    if(!tall){const S=R*Math.sin(2*stepDeg*Math.PI/180),bot=panel.offsetTop-22;for(let k=0;k<4;k++){const th=2*stepDeg*.55*Math.PI/180,hh=ws*.3125*Math.cos(th)+ws*.5*Math.sin(th),d=clamp(bot-WY-hh,Ht*.02,R*(1-Math.cos(2*stepDeg*Math.PI/180)));stepDeg=Math.atan(d/S)*180/Math.PI;R=S/Math.sin(2*stepDeg*Math.PI/180)}
      stepPx=R*Math.sin(stepDeg*Math.PI/180)}
    CWb=wc;CHb=wc*.625;put(ui,'--chh',f2(CHb/2)+'px');
    put(cardsEl,'--cw',f2(CWb)+'px');put(cardsEl,'--ch',f2(CHb)+'px');put(cardsEl,'--cr',f2(Math.max(8,CWb*.035))+'px');
    morph.setAttribute('viewBox',`0 0 ${Wd} ${Ht}`);
    cbox=null}

  /* ---- split-flap tiles ---- */
  const CH='ABCDEFGHJKLMNPRSTUVWXYZ0123456789',FIN=['j','*','e','l'],STEP=.072;
  tiles.forEach((tl,i)=>{const h=n=>$('.'+n,tl);tl.__gw=$('.gw .gl',tl);tl.__g={ht:$('.gl',h('ht')),hb:$('.gl',h('hb')),lt:$('.gl',h('lt')),lb:$('.gl',h('lb'))};tl.__lt=h('lt');tl.__lb=h('lb');
    const s=[' '];for(let k=0;k<8+i*3;k++)s.push(CH[(k*7+i*13+5)%CH.length]);s.push(FIN[i]);tl.__seq=s});
  const setG=(gl,c)=>{if(gl.__c===c)return;gl.__c=c;if(c==='*')gl.innerHTML='<span class="wm-o">'+CMP+'</span>';else gl.textContent=c===' '?'':c};
  tiles.forEach((tl,i)=>setG(tl.__gw,FIN[i]));
  let flapT0=-1,flaps=false,hdIn=0;
  function finishFlaps(){tiles.forEach((tl,i)=>{const g=tl.__g;setG(g.ht,FIN[i]);setG(g.hb,FIN[i]);put(tl.__lt,'visibility','hidden');put(tl.__lb,'visibility','hidden')});flaps=false;hdIn=1}
  function startFlaps(){if(flapT0>=0)return;if(reduce||tCur>1){flapT0=0;finishFlaps();kick();return}flapT0=performance.now()+150;flaps=true;kick()}
  function flapsTick(now){
    if(!flaps)return false;let busy=false;
    tiles.forEach((tl,i)=>{const g=tl.__g,sq=tl.__seq,u=(now-flapT0-i*85)/1000/STEP;
      if(u<0){busy=true;return}
      const k=Math.floor(u),f=u-k;
      if(k>=sq.length-1){const c=sq[sq.length-1];setG(g.ht,c);setG(g.hb,c);put(tl.__lt,'visibility','hidden');put(tl.__lb,'visibility','hidden');return}
      busy=true;const a=sq[k],b=sq[k+1];setG(g.ht,b);setG(g.hb,a);setG(g.lt,a);setG(g.lb,b);
      if(f<.5){const e=f*2;put(tl.__lt,'visibility','visible');put(tl.__lb,'visibility','hidden');
        put(tl.__lt,'transform',`rotateX(${f2(-90*e*e)}deg)`);put(tl.__lt,'--sh',f2(e*.45))}
      else{const e=(f-.5)*2,o=1-(1-e)*(1-e);put(tl.__lt,'visibility','hidden');put(tl.__lb,'visibility','visible');
        put(tl.__lb,'transform',`rotateX(${f2(90*(1-o))}deg)`);put(tl.__lb,'--sh',f2((1-o)*.35))}});
    const el=(now-flapT0)/1000;hdIn=ramp(el,1.25,1.6);
    if(!busy&&hdIn>=1)flaps=false;else busy=true;
    return busy}

  /* ---- station clock: Kingston time ---- */
  const hh=$('.hx-hh',board),mh=$('.hx-mh',board),sh=$('.hx-sh',board);
  let fmt=null;try{fmt=new Intl.DateTimeFormat('en-CA',{timeZone:'America/Toronto',hour:'numeric',minute:'numeric',second:'numeric',hourCycle:'h23'})}catch(e){}
  function clock(){let h,m,s;const d=new Date();
    if(fmt){const p=fmt.formatToParts(d),g=k=>+((p.find(x=>x.type===k)||{}).value||0);h=g('hour');m=g('minute');s=g('second')}else{h=d.getHours();m=d.getMinutes();s=d.getSeconds()}
    hh.setAttribute('transform',`rotate(${(h%12)*30+m*.5})`);mh.setAttribute('transform',`rotate(${m*6+s*.1})`);sh.setAttribute('transform',`rotate(${s*6})`)}

  /* ---- the four compass points, in compass units (see mark() in b_core.py) ---- */
  const L=32.2,PTS=[{d:0,len:49.4,hw:9.5,c1:[225,83,30],c2:[169,58,20]},{d:90,len:L*.7,hw:7,c1:[201,194,180],c2:[244,240,231]},
    {d:180,len:L,hw:9.5,c1:[201,194,180],c2:[244,240,231]},{d:270,len:L*.7,hw:7,c1:[201,194,180],c2:[244,240,231]}];
  const CARD=[38,44,49],SLOT_OF=[0,1,2,-1,-1,3];  /* N Aura, E Bitlane, S Kingston, W Kasador; the other two join on the wheel */
  const bigSvg=$('svg',big),bigCn=$('.cn',bigSvg),bigPts=['n','e','s','w'].map(n=>$('.cn-'+n,bigSvg)),bigFade=$$('.rg,.hb,.cd,.hi',bigSvg);
  function measureCompass(){const sv=$('svg',tiles[1].__gw);if(!sv)return false;
    const r=sv.getBoundingClientRect(),sr=stage.getBoundingClientRect();if(!r.width)return false;
    cbox={x:r.left-sr.left,y:r.top-sr.top,w:r.width,cx:r.left-sr.left+r.width/2,cy:r.top-sr.top+r.width/2};
    big.style.left=f2(cbox.x)+'px';big.style.top=f2(cbox.y)+'px';big.style.width=big.style.height=f2(cbox.w)+'px';return true}

  /* ---- wheel ---- */
  let pos=0,posT=0,posV=0,dragging=false,ai=-1,cur=null,imgs=false;
  const wrap=d=>{d=((d%N)+N)%N;return d>=N/2?d-N:d};
  const match=i=>!cur||DATA[i].ind===cur;
  function wheelAt(i,p){const off=wrap(i-p),a=Math.abs(off);
    if(!tall){const r=off*stepDeg*Math.PI/180;
      return {x:Wd/2+Math.sin(r)*R,y:WY+R-Math.cos(r)*R,w:lerp(wc,ws,Math.min(1,a)),rot:off*stepDeg*.55,op:a<=2?1:clamp(3-a,0,1),z:100-Math.round(a*10)}}
    return {x:Wd/2+off*Wd*.92,y:WY,w:lerp(wc,ws,Math.min(1,a)),rot:off*2.5,op:a<=1?1:clamp(2-a,0,1),z:100-Math.round(a*10)}}
  function slotAt(s){return {x:slot[s][0]*Wd,y:slot[s][1]*Ht,w:cw,rot:0,op:1,z:60}}
  function setActive(i){if(i===ai)return;ai=i;const d=DATA[i];
    elNum.textContent=`${String(i+1).padStart(2,'0')} / ${String(N).padStart(2,'0')} · ${d.ind}`;elName.textContent=d.title;elRes.textContent=d.res;elView.href=d.href;
    panel.classList.remove('swap');void panel.offsetWidth;panel.classList.add('swap');
    dots.forEach((x,k)=>x.classList.toggle('on',k===i));cards.forEach((c,k)=>c.classList.toggle('on',k===i))}
  function wheelTick(dt){if(dragging)return false;const d=posT-pos;posV+=(d*150-posV*24)*dt;pos+=posV*dt;
    if(Math.abs(d)<.0008&&Math.abs(posV)<.002){pos=posT;posV=0;return false}return true}
  const base=()=>Math.round(posT),idx=p=>((Math.round(p)%N)+N)%N;
  function step(dir){const b=base(),i0=idx(b);for(let k=1;k<=N;k++){if(match(((i0+dir*k)%N+N)%N)){posT=b+dir*k;break}}kick()}
  function nearestMatch(){const b=base(),i0=idx(b);if(match(i0))return;for(let k=1;k<=N/2;k++){
    if(match((i0+k)%N)){posT=b+k;return}if(match(((i0-k)%N+N)%N)){posT=b-k;return}}}

  /* ---- render ---- */
  const BEATS=[[T.push1+.05,T.wind0+.3,'01 · Listen','Good marketing starts with one honest <em>question.</em>'],
    [T.wind0+.3,T.rel0+.3,'02 · Make','Then I build the page and the posts that <em>answer</em> it.'],
    [T.rel0+.3,T.mor0+.35,'03 · Measure','Every number teaches the next round. Nothing is <em>guesswork.</em>']];
  let tCur=0,wasDark=null;
  const lerpC=(a,b,m)=>`rgb(${Math.round(lerp(a[0],b[0],m))},${Math.round(lerp(a[1],b[1],m))},${Math.round(lerp(a[2],b[2],m))})`;
  function render(t){
    /* push */
    const p=ramp(t,0,T.push1),e=reduce?0:io(p),s=Math.pow(S,e),dx=(Wd/2-fcx)*e,dy=(Ht/2-fcy)*e;
    const tr=`translate3d(${f2(dx)}px,${f2(dy)}px,0) scale(${f4(s)})`,sceneOn=t<T.push1+.05;
    put(scene,'visibility',sceneOn?'visible':'hidden');put(board,'visibility',sceneOn?'visible':'hidden');
    if(sceneOn){put(scene,'transform',tr);put(board,'transform',tr)}
    put(face,'transform',tr);
    const pw=reduce?0:oc(ramp(p,0,.72)),wo=reduce?(t>0?0:1):1-ramp(p,.32,.62);
    put(win,'transform',`translate3d(${f2(dx*.9)}px,${f2(dy*.9)}px,0) scale(${f4(Math.pow(4.2,pw))})`);
    put(win,'opacity',f2(wo));put(win,'visibility',wo>0?'visible':'hidden');
    const cp=reduce?(t>0?1:0):ramp(p,0,.2),co=1-cp;
    put(copy,'opacity',f2(co));put(copy,'--cx',f2(-cp*40)+'px');put(copy,'visibility',co>0?'visible':'hidden');put(haze,'opacity',f2(co));
    /* dark */
    const dk=reduce?(t>0?1:0):ramp(t,T.push1-.25,T.push1);
    put(dark,'opacity',f2(dk));put(dark,'--g',f2(reduce?1:ramp(t,T.rel0+.4,T.rel0+1.1)));
    const cx0=fcx+dx,cy0=fcy+dy;let dkN=0;
    for(const [x,y] of LPS){const d=Math.hypot(x-(cx0+CK.x*s),y-(cy0+CK.y*s));
      if(Math.abs(x-cx0)<=fW/2*s&&Math.abs(y-cy0)<=fH/2*s){dkN++;continue}
      if(d<CK.rd*s)continue;if(d<CK.rr*s||(x>=cx0+FR.l*s&&x<=cx0+FR.r*s&&y>=cy0+FR.t*s&&y<=cy0+FR.b*s))dkN++}
    const isDark=dk>.5||dkN*2>LPS.length;if(isDark!==wasDark){wasDark=isDark;sec.setAttribute('data-theme',isDark?'dark':'light');W.__navTheme&&W.__navTheme()}
    live.classList.toggle('still',dk>=1||!vis);
    /* the board's tiles become the wordmark */
    if(t>1&&flaps)finishFlaps();
    put(face,'--tb',f2(1-ramp(t,T.push1-.1,T.push1+.5)));face.classList.toggle('whole',t>=T.push1-.1);
    put(fh,'opacity',f2(hdIn*(1-ramp(t,T.push1-.4,T.push1))));
    const tight=reduce?0:io(ramp(t,T.push1,T.dw1)),fadeL=1-ramp(t,T.rel0,T.rel0+.35);
    tiles.forEach((tl,j)=>{put(tl,'transform',`translate3d(${f2(TX[j]*tight)}px,0,0) scale(${f4(j===1?1+.22*tight:1)})`);if(j!==1)put(tl,'opacity',f2(fadeL))});
    put(face,'visibility',(reduce?t>0:t>=T.rel0+.4)?'hidden':'visible');
    /* the compass leaves its tile, winds, and lets go of its points */
    const hand=!reduce&&t>=T.dw1+.05&&t<T.mor0+.02;
    if(hand&&!cbox)measureCompass();
    put(tiles[1],'opacity',(hand&&cbox)||t>=T.mor0?'0':'1');
    if(hand&&cbox){put(big,'visibility','visible');
      const wind=io(ramp(t,T.wind0,T.wind1))*360,rel=io(ramp(t,T.rel0,T.rel1)),off=rel*30;
      put(big,'transform',`translate3d(${f2((Wd/2-cbox.cx)*rel)}px,${f2((Ht*.52-cbox.cy)*rel)}px,0)`);
      put(bigCn,'transform',`rotate(${f2(wind)}deg)`);
      put(bigPts[0],'transform',`translate(0px,${f2(-off)}px)`);put(bigPts[1],'transform',`translate(${f2(off)}px,0px)`);
      put(bigPts[2],'transform',`translate(0px,${f2(off)}px)`);put(bigPts[3],'transform',`translate(${f2(-off)}px,0px)`);
      bigFade.forEach(x=>put(x,'opacity',f2(1-rel)))}
    else put(big,'visibility','hidden');
    /* beats */
    let bo=0,bh='';for(const b of BEATS){if(t>=b[0]&&t<b[1]){bo=reduce?0:Math.min(ramp(t,b[0],b[0]+.3),1-ramp(t,b[1]-.3,b[1]));bh='<small>'+b[2]+'</small>'+b[3]}}
    if(beat.__h!==bh){beat.__h=bh;beat.innerHTML=bh}
    put(beat,'opacity',f2(bo));put(beat,'transform',`translate3d(0,${f2((1-bo)*14)}px,0)`);
    /* points unfold into cards */
    const mOn=!reduce&&cbox&&t>=T.mor0&&t<T.mor1+.02;
    put(morph,'visibility',mOn?'visible':'hidden');
    if(mOn){const m=io(ramp(t,T.mor0,T.mor1)),cm=io(ramp(m,.15,.85)),k=cbox.w/100,C=[Wd/2,Ht*.52],off=30;
      PTS.forEach((P,i)=>{const a=P.d*Math.PI/180,u=[Math.sin(a),-Math.cos(a)],lv=[-Math.cos(a),-Math.sin(a)];
        const pt=(x,y)=>[C[0]+(x*u[0]+y*lv[0])*k,C[1]+(x*u[1]+y*lv[1])*k];
        const tip=pt(P.len+off,0),o=pt(off,0),l=pt(off,P.hw),r=pt(off,-P.hw);
        const sl=slotAt(i),cwh=sl.w/2,chh=sl.w*.3125;
        const Eu=Math.abs(u[0])*cwh+Math.abs(u[1])*chh,Ev=Math.abs(lv[0])*cwh+Math.abs(lv[1])*chh;
        const cc=(x,y)=>[sl.x+x*Eu*u[0]+y*Ev*lv[0],sl.y+x*Eu*u[1]+y*Ev*lv[1]];
        const TL=cc(1,1),TC=cc(1,0),TR=cc(1,-1),BL=cc(-1,1),BC=cc(-1,0),BR=cc(-1,-1);
        const pts=q=>q.map(([s0,d0])=>f2(lerp(s0[0],d0[0],m))+','+f2(lerp(s0[1],d0[1],m))).join(' ');
        polys[2*i].setAttribute('points',pts([[tip,TL],[tip,TC],[o,BC],[l,BL]]));polys[2*i].setAttribute('fill',lerpC(P.c1,CARD,cm));
        polys[2*i+1].setAttribute('points',pts([[tip,TC],[tip,TR],[r,BR],[o,BC]]));polys[2*i+1].setAttribute('fill',lerpC(P.c2,CARD,cm))})}
    /* cards */
    if(!imgs&&t>=1.4){imgs=true;cards.forEach(c=>{const im=$('img',c);if(im&&im.dataset.src)im.src=im.dataset.src})}
    const wh=reduce?(t>0?1:0):io(ramp(t,T.wh0,T.wh1)),cardsOn=reduce?t>0:t>=T.mor1;
    put(cardsEl,'--bar',f2(ramp(t,T.mor1,T.mor1+.35)));
    cards.forEach((c,i)=>{if(!cardsOn){put(c,'visibility','hidden');return}
      const sidx=SLOT_OF[i],to=wheelAt(i,pos);let fr,flip;
      if(sidx>=0&&!reduce){fr=slotAt(sidx);const f0=T.flip0+sidx*.24;flip=io(ramp(t,f0,f0+.5))}
      else{const o=wrap(i-pos);fr=wheelAt(i,pos+(o<0?1:-1));fr.op=0;flip=1}
      const x=lerp(fr.x,to.x,wh),y=lerp(fr.y,to.y,wh),w=lerp(fr.w,to.w,wh),rot=lerp(fr.rot,to.rot,wh),op=lerp(fr.op,to.op,wh)*(wh>=1&&!match(i)?.55:1);
      put(c,'visibility',op>0.01?'visible':'hidden');put(c,'opacity',f2(op));put(c,'zIndex',String(wh>.5?to.z:fr.z));
      put(c,'transform',`translate3d(${f2(x-CWb/2)}px,${f2(y-CHb/2)}px,0) rotate(${f2(rot)}deg) scale(${f4(w/CWb)})`);
      put($('.hx-fp',c),'transform',`rotateY(${f2(flip*180)}deg)`)});
    /* wheel interface */
    const who=reduce?(t>0?1:0):ramp(t,T.wh0+.35,T.wh1),on=who>.95;
    put(ui,'opacity',f2(who));put(ui,'visibility',who>0?'visible':'hidden');ui.classList.toggle('live',on);cardsEl.classList.toggle('live',on);
    if(who>0)setActive(idx(pos));
    const so=1-ramp(t,T.wh0-.4,T.wh0);put(skip,'opacity',f2(so));put(skip,'visibility',so>0?'visible':'hidden')}

  /* ---- loop ---- */
  const sm=new JV.Smooth(13);let raf=0,last=0,vis=true;
  function prog(){const r=sec.getBoundingClientRect(),span=r.height-Ht;return span>0?clamp(-r.top/span,0,1):0}
  function frame(now){raf=0;const dt=clamp((now-last)/1000,.001,.05);last=now;
    const target=prog(),p=reduce?target:sm.step(target,dt);
    tCur=reduce?(target<.5?0:FORMED):p*T.end;
    const formed=tCur>=T.wh1-.05,wb=formed?wheelTick(dt):false;
    render(tCur);const fb=flapsTick(now);
    if(vis&&(fb||wb||dragging||Math.abs(p-target)>1e-5))raf=requestAnimationFrame(frame)}
  function kick(){if(!raf){last=performance.now();raf=requestAnimationFrame(frame)}}
  function goTo(t){const r=sec.getBoundingClientRect(),y=W.scrollY+r.top+(reduce?.75:t/T.end)*(r.height-Ht);JV.scrollToY(y,true)}

  /* ---- interaction ---- */
  const gl=JV.glider(chipsEl,'button','aria-pressed');
  $$('button',chipsEl).forEach(b=>b.addEventListener('click',()=>{
    $$('button',chipsEl).forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));gl&&gl.to(b);
    cur=b.dataset.ind||null;cards.forEach((c,i)=>c.classList.toggle('dim',!match(i)));nearestMatch();kick()}));
  q('prev').addEventListener('click',()=>step(-1));q('next').addEventListener('click',()=>step(1));
  ui.addEventListener('keydown',e=>{if(e.target.closest('.hx-chips'))return;if(e.key==='ArrowLeft'){e.preventDefault();step(-1)}else if(e.key==='ArrowRight'){e.preventDefault();step(1)}});
  ui.addEventListener('focusin',()=>{if(tCur<T.wh1)goTo(FORMED)});
  let dr=null;
  cardsEl.addEventListener('pointerdown',e=>{if(!cardsEl.classList.contains('live')||e.button>0)return;
    dr={id:e.pointerId,x0:e.clientX,p0:pos,moved:false,lx:e.clientX,lt:performance.now(),v:0,card:e.target.closest('.hx-cd')};posV=0});
  W.addEventListener('pointermove',e=>{if(!dr||e.pointerId!==dr.id)return;const dx=e.clientX-dr.x0;
    if(!dr.moved&&Math.abs(dx)>6){dr.moved=true;dragging=true;try{cardsEl.setPointerCapture(dr.id)}catch(_){}cardsEl.classList.add('drag')}
    if(dr.moved){pos=posT=dr.p0-dx/stepPx;const n=performance.now(),d=(n-dr.lt)/1000;if(d>0)dr.v=lerp(dr.v,-(e.clientX-dr.lx)/stepPx/d,.35);dr.lx=e.clientX;dr.lt=n;kick()}},{passive:true});
  const up=e=>{if(!dr||(e&&e.pointerId!==dr.id))return;const d=dr;dr=null;dragging=false;cardsEl.classList.remove('drag');
    if(d.moved){posT=Math.round(pos+clamp(d.v*.18,-2,2));nearestMatch()}
    else if(d.card){const i=+d.card.dataset.i,o=wrap(i-pos);if(Math.abs(o)<.5&&e.type==='pointerup')W.location.href=DATA[i].href;else posT=Math.round(pos)+Math.round(o)}
    kick()};
  W.addEventListener('pointerup',up);W.addEventListener('pointercancel',up);
  skip.addEventListener('click',e=>{const t=D.getElementById('skills');if(!t)return;e.preventDefault();JV.scrollToY(W.scrollY+t.getBoundingClientRect().top)});

  /* ---- start ---- */
  new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis){clock();kick()}else live.classList.add('still')}).observe(sec);
  setInterval(()=>{if(vis)clock()},1000);clock();
  W.addEventListener('scroll',kick,{passive:true});
  W.addEventListener('resize',()=>{measure();kick()});
  const go=()=>{measure();kick()};
  if(D.fonts&&D.fonts.ready)D.fonts.ready.then(go);
  measure();render(0);JV.onReady(startFlaps);kick()});
