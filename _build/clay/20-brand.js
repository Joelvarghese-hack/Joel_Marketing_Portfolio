/* Design & brand: one turntable, three brands. Each turn brings one round: its logo, its colours, its type and a piece of real work */
SCENES['design-brand']=K=>{const {root,tall}=K,tb=G(root),rim=new T.MeshStandardMaterial({color:'#efe2cb',roughness:.7,bumpMap:BUMP,bumpScale:2.2});
  M(puckG(5.3,.5,.16,72),rim,tb,0,-.5,0);M(puckG(5.75,.34,.14,72),'#d9c7a3',root,0,-.86,0);M(puckG(2.2,.9,.2,48),'#c4af88',root,0,-1.7,0);
  const A='media/clay/aura-seasonal.webp',D='media/cases/design/';
  const set=[{k:'aura',w:3.3,plinth:'#5b4224',cols:['#44311a','#f6f0e9','#ecb27a','#212d46'],type:[A,2.5,.94,[244,158,946,218,1440,900],'#44311a'],work:['media/cases/aura/site-gallery.webp',2.5,1.5625]},
    {k:'bitlane',w:4.4,plinth:'#3a3231',cols:['#fe4436','#231f20','#ffffff','#d62d1e'],type:[D+'bitlane-5.webp',2.6,1.462,null,'#231f20'],work:[D+'bitlane-6.webp',2.6,1.462]},
    {k:'joel',w:4.3,plinth:'#f7fbfb',cols:['#ffa52e','#0e0e0e','#7addda','#f5fefd'],type:[D+'kit-6.webp',2.5,1.4,null,'#ffa52e'],work:[D+'kit-card-1.webp',2.4,1.463]}];
  const gs=set.map((s,n)=>{const h=G(tb),g=G(h,0,0,2.75);h.rotation.y=n*TAU/3;const P=M(slabG(s.w+.7,.34,1.15,.16),s.plinth,g,0,.17,0);P.castShadow=true;
    const L=logo(s.k,s.w,.34);L.position.set(0,.36+L.h/2,0);g.add(L);
    const c=s.cols.map((c,i)=>M(puckG(.46,.2),c,g,(i-1.5)*1.08,0,1.5-abs(i-1.5)*.14));
    const [src,w,hh,rect,bc]=s.type,t=print(w,hh,src,{c:'#fbf3e4',rect,em:.35,r:.14});g.add(t);const k=print(s.work[1],s.work[2],s.work[0],{c:'#fbf3e4',em:.35,r:.14});g.add(k);return{h,g,L,c,t,k,s,hh}});
  const T0=['#efe2cb','#6b4d2a','#fe4436','#ffa52e'].map(col);
  return{shadow:8.5,near:3.2,cams:[[0,27,0,.2,0,12.6,8.2],[-7,12,0,1.5,2.4,7.6,5.6],[8,12,0,1.5,2.4,7.8,5.6],[-7,12,0,1.5,2.4,7.8,5.6]],
    tallCams:[[0,30,0,.2,0,11.6,9],[-7,13,0,1.45,2.6,5.7,5.4],[8,13,0,1.45,2.6,5.9,5.4],[-7,13,0,1.45,2.6,5.9,5.4]],
    update(t,now){const i=min(2,floor(t)),idle=(1-ramp(t,0,.75));tint(rim,T0[i],T0[i+1],ramp(t,i+.2,i+.85));
      /* 0 to 1 stays on the first brand; after that every stop is a third of a turn */
      tb.rotation.y=-max(0,lerp(0,1,0)+(t<1?0:(t<2?ss(clamp((t-1.04)/.86)):1+ss(clamp((t-2.04)/.86)))))*TAU/3+idle*(.5+sin(now*.35)*.55);
      const rs=lerp(.78,.36,ramp(t,.15,.8));gs.forEach((g,n)=>{const a=ramp(t,n+.42,n+1),b=n<2?ramp(t,n+1.06,n+1.4):0,on=a*(1-b),up=spring(t,n+.45,n+1)*(1-b);
        g.L.rotation.y=(1-on)*sin(now*.5+n*2)*.16+on*sin(now*.7)*.05;g.L.position.z=on*.1;
        g.c.forEach((c,q)=>{const k=clamp(up*1.25-q*.08);c.position.y=max(0,sin(k*PI)*.9);c.position.z=lerp(.95,1.72-abs(q-1.5)*.16,k);c.rotation.y=k*2});
        const W=tall?1.38:1.62,Y=tall?2.42:2.36,Z=-1,S=tall?.92:1.06;place(g.t,[-.9,.45,-.75,-.12,0,0,rs],[-W,Y+.3,Z,-.05,.2,.035,S],up);place(g.k,[.9,.45,-.85,-.12,0,0,rs],[W+.02,Y+.3,Z-.05,-.05,-.2,-.035,S],up)})}}};
