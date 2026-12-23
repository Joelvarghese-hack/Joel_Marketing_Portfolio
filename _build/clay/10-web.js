/* UX & web: a real page (Aura Films) laid out in clay, given its words, then its pictures, then rolled into the finished website */
SCENES['ux-web']=K=>{const {root,tall}=K;
  const B=tall?{w:416,h:900,W:3.7,src:'media/cases/aura/site-phone.webp',bg:'#212d46',o:[
      ['t',30,30,68,34],['b',346,22,50,50],['h',18,127,284,40],['h',18,166,334,40],['h',18,204,206,46],['p',18,278,352,25],['p',18,309,346,25],['p',18,339,356,25],['p',18,370,350,25],['b',18,432,184,57],['c',214,432,168,57],['i',24,532,376,284]]}
    :{w:1440,h:900,W:9,src:'media/clay/aura-seasonal.webp',bg:'#44311a',o:[
      ['t',44,24,82,40],['t',792,33,56,22],['t',874,33,62,22],['c',951,25,98,39],['t',1064,33,56,22],['t',1146,33,94,22],['b',1273,21,130,46],['t',516,123,406,18],['h',322,166,798,98],['h',258,262,918,110],['p',352,396,736,32],['p',340,431,760,32],['p',586,467,268,32],['c',437,535,137,64],['c',584,535,260,64],['c',854,535,149,64],
      ['i',59,743,386,157,-2.6],['i',474,662,492,238,0],['i',994,743,386,157,2.6]]};
  const u=B.W/B.w,HH=B.h*u,X=x=>x*u-B.W/2,Y=y=>HH/2-y*u,map=tex(B.src),st=G(root),board=G(st),base='#efe2cb',kindC={t:'#8fb7cf',h:'#145788',p:'#d3bd97',b:'#e1531e',c:'#f0a35c',i:'#2f86bd'};
  const bm=new T.MeshStandardMaterial({color:base,roughness:.7,bumpMap:BUMP,bumpScale:2.2});M(slabG(B.W+.34,HH+.34,.42,.34,.1),bm,board,0,0,-.21);
  const rnd=i=>{const v=sin(i*91.7+4.1)*43758.5;return v-floor(v)};
  const bits=B.o.map(([k,x,y,w,h,rot],i)=>{const img=k==='i',d=img?.34:k==='b'?.3:k==='h'?.26:.17,W=w*u,H=h*u,cx=X(x+w/2),cy=Y(y+h/2),g=G(board),b=M(slabG(W,H,d,k==='p'||k==='t'?H/2:img?.16:.12),kindC[k],g,0,0,d/2);
    const z=rot?-rot*PI/180:0,t=decal(W+(img?0:.06),H+(img?0:.06),img?.13:.02,map,{fade:!img,em:.5},[x-(img?0:.03/u),y-(img?0:.03/u),w+(img?0:.06/u),h+(img?0:.06/u),B.w,B.h]);
    if(img){t.rotation.z=0;const p=G(board);M(slabG(W+.1,H+.1,.12,.16),'#fbf3e4',p,0,0,-.065);p.add(t);return{k,g,b,d,cx,cy,W,H,p,y:y/B.h,i}}
    g.add(t);t.position.z=.02;t.renderOrder=2;const a=rnd(i)*TAU,q=.5+rnd(i+9);return{k,g,b,d,cx,cy,W,H,t,y:y/B.h,i,a,q}});
  const far=bits.map((o,i)=>{const a=i*2.39996,r=(tall?1.2:2.2)+rnd(i)*(tall?1:2.4);return[o.cx*1.06+cos(a)*r*.12,o.cy*1.1+sin(a)*r*.12,.9+(o.k==='i'?1.7:o.k==='h'?1.15:.3)+rnd(i+3)*1.1,(rnd(i+5)-.5)*.34,(rnd(i+7)-.5)*.5,(rnd(i+8)-.5)*.3]});
  /* the finished page, revealed from the top as the rolling pin comes down */
  const cut=new T.Plane(),live=decal(B.W+.02,HH+.02,.2,map,{live:true,m:{clippingPlanes:[cut]}});live.position.z=.4;board.add(live);
  const back=M(slabG(B.W+.04,HH+.04,.1,.2,.03,0),new T.MeshStandardMaterial({color:B.bg,roughness:.8,clippingPlanes:[cut]}),board,0,0,.345);back.castShadow=false;
  const pin=G(board),roll=G(pin);{const L_=B.W+.7,c=M(hand(new T.CylinderGeometry(.34,.34,L_,40,1),0,.5),'#e1531e',roll);c.rotation.z=PI/2;for(const s of[-1,1]){const e=M(lathe([[0,0],[.12,0],[.13,.1],[.1,.25],[.15,.5],[.12,.62],[0,.66]],20),'#efe2cb',roll,s*L_/2,0,0);e.rotation.z=-s*PI/2}}
  const phone=(src,w,x)=>{const g=G(st,x,0,2),h=w*844/390;M(slabG(w+.2,h+.2,.24,.3,.09),'#15202b',g);const s=decal(w,h,.22,tex(src),{live:true});s.position.z=.126;g.add(s);return g};
  const ph=tall?[phone('media/cases/bitlane/site-phone.webp',2.5,2.6)]:[phone('media/cases/aura/site-phone.webp',1.75,3.7),phone('media/cases/bitlane/site-phone.webp',1.6,-3.9)];
  const cA=col(base),cB=col(B.bg);bm.emissive.set(B.bg);bm.emissiveIntensity=0;const cl=new T.Vector3();
  return{shadow:tall?6.5:7.5,near:2.4,cams:[[-24,16,.1,0,.6,11.6,8.2],[-15,24,0,0,.2,10.6,7.4],[13,13,0,0,.1,10.2,7],[-11,15,0,0,.3,10.8,7.6],[7,5,.1,-.1,.3,11.8,7.9]],
    tallCams:[[-22,10,0,0,.4,5.2,9.4],[-20,16,0,0,.2,4.7,8.9],[16,9,0,0,.1,4.5,8.7],[-14,12,0,0,.3,4.7,8.9],[8,4,.42,-.4,.2,6.5,9.8]],
    update(t,now){const bk=ramp(t,1.05,1.75);tint(bm,cA,cB,bk);bm.emissiveIntensity=.52*bk;st.rotation.z=sin(now*.5)*.008;
      for(const o of bits){const i=o.i,n=bits.length,k=spring(t,.08+i/n*.5,.52+i/n*.48),f=far[i],bob=(1-k)*sin(now*1.1+i*1.7)*.12;
        place(o.g,[f[0],f[1]+bob,f[2],f[3]+bob*.6,f[4],f[5]],[o.cx,o.cy,0,0,0,0],k);
        if(o.t){const a=.98+o.y*.5,w=ramp(t,a+.1,a+.42);o.b.scale.z=max(.03,1-w);o.b.position.z=o.d/2*o.b.scale.z;o.b.visible=w<.97;o.t.material.opacity=ramp(t,a+.18,a+.46);o.t.visible=w>.02;o.t.position.z=lerp(o.d+.03,.022,w)}
        else{const a=2.08+o.i%3*.1,q=spring(t,a,a+.68),r=(o.k==='i'?B.o[o.i][5]||0:0)*-PI/180;o.g.rotation.z=lerp(f[5],r,k);o.b.scale.z=lerp(1,.35,ramp(t,a+.1,a+.5));o.b.position.z=o.d/2*o.b.scale.z;o.p.visible=t>a;place(o.p,[o.cx+(o.i%2?3:-3),o.cy+4.5,6,-.9,o.i%2?1.2:-1.2,.6],[o.cx,o.cy,.26,0,0,r],q)}}
      const w=clamp((t-3.02)/.72),y=lerp(HH/2+.75,-HH/2-.75,w<.5?2*w*w:1-Math.pow(-2*w+2,2)/2);live.visible=back.visible=w>0;cut.set(cl.set(0,1,0),-y);board.updateMatrixWorld(true);cut.applyMatrix4(board.matrixWorld);
      pin.visible=t>2.75;pin.position.set(0,y+lerp(3,0,ramp(t,2.78,3.02))-3*ramp(t,3.74,3.95),.74+1.6*(1-ramp(t,2.78,3.02))+2*ramp(t,3.74,3.95));roll.rotation.x=(HH/2-y)/.34;pin.visible=pin.visible&&t<3.94;
      ph.forEach((p,i)=>{const k=spring(t,3.42+i*.12,3.98+i*.02),x=tall?2.15:i?-4.15:4.25,yy=tall?-1.7:i?-.95:-1.15;p.visible=t>3.4;place(p,[x*1.5,-9,3.2,.5,i?.9:-.9,0],[x,yy+sin(now*.9+i)*.04,tall?1.05:1.15,0,tall?-.34:i?.3:-.32,0],k)})}}};
