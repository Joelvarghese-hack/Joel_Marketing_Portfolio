/* Social & content: one idea in the middle of a big wheel, a whole campaign hanging from its spokes. The posts then land on the month's calendar */
SCENES['social-content']=K=>{const {root,tall}=K,S='media/cases/sandy-pines/post-',list=[[1,1],[7,1.25],[2,1],[5,1.25],[3,1],[8,1.25],[4,1],[9,1]],n=list.length,R0=3.05;
  const st=G(root),fr=G(st,0,3.9,0),wh=G(fr);M(puckG(tall?4.9:6.4,.36,.14,72),'#cfe3ee',root,0,-1.06,0);const foot=M(slabG(5.2,.5,2.6,.2),'#145788',st,0,-.46,0);
  for(const z of[-.72,.72]){for(const s of[-1,1])rod([s*2.05,-.3,z*1.25],[0,3.9,z*.86],.13,'#f3e7d2',st)}
  rod([0,3.9,-.9],[0,3.9,.9],.16,'#c4461a',st);
  const spokes=list.map((_,i)=>{const a=i/n*TAU,g=[];for(const z of[-.42,.42]){g.push(rod([0,0,z],[cos(a)*R0,sin(a)*R0,z],.055,'#f3e7d2',wh))}rod([cos(a)*R0,sin(a)*R0,-.5],[cos(a)*R0,sin(a)*R0,.5],.06,'#c4461a',wh);const L=M(ballG(.13),glow('#ffb347',.9),wh,cos(a)*R0*.5,sin(a)*R0*.5,.5);L.castShadow=false;return{g,L,a}});
  for(const z of[-.42,.42]){const r=M(hand(new T.TorusGeometry(R0,.09,12,80),.004),'#e1531e',wh,0,0,z)}
  const hub=M(ballG(.62),'#e1531e',wh),bulb=G(wh,0,0,.62);M(ballG(.4),glow('#ffcf7a',1.1),bulb);
  const cap=decal(.62,.62,.3,paint(200,200,(x,w)=>{x.strokeStyle='#15202b';x.lineWidth=15;x.lineCap=x.lineJoin='round';x.beginPath();x.arc(100,82,42,PI*.75,PI*2.25);x.lineTo(122,142);x.lineTo(78,142);x.closePath();x.stroke();x.beginPath();x.moveTo(84,166);x.lineTo(116,166);x.stroke()}),{live:true,fade:true});cap.position.z=.41;bulb.add(cap);
  const wk=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],cw=1.12,ch=1.26,cal=G(st,0,2.5,2.1),day=(c,r)=>[(c-3)*cw,(1.3-r)*ch-.18];
  M(slabG(8.5,6.1,.4,.3,.1),'#f7eedd',cal,0,0,-.2);M(slabG(8.5,.86,.5,.26,.1),'#145788',cal,0,2.66,-.14);
  const hd=decal(8,.62,.1,paint(1600,124,(x)=>{x.fillStyle='#fff';x.font=sans(64,700);x.textAlign='center';wk.forEach((d,i)=>x.fillText(d,1600*(.5+(i-3)*cw/8),84))}),{live:true,fade:true});hd.position.set(0,2.66,.125);cal.add(hd);
  const nm=paint(1024,1024,(x)=>{x.fillStyle='#8a9aa5';x.font=sans(46,700);for(let i=0;i<28;i++){x.fillText(i+1,14+(i%7)*146,52+floor(i/7)*146)}});
  for(let i=0;i<28;i++){const [x,y]=day(i%7,floor(i/7)),c=M(slabG(cw-.12,ch-.12,.1,.12,.03),'#ecdfc6',cal,x,y,.02);c.castShadow=false;const N_=decal(.4,.4,.02,nm,{live:true,fade:true},[(i%7)*146,floor(i/7)*146,110,80,1024,1024]);N_.scale.y=.73;N_.position.set(x-.28,y+.4,.08);cal.add(N_)}
  const slot=[[0,0],[2,0],[4,0],[6,1],[1,1],[3,2],[5,2],[6,3]];
  const posts=list.map(([p,r],i)=>{const w=1.42/Math.sqrt(r)*1.02,g=print(w,w*r,S+p+'.webp',{d:.14,em:.3,r:.1,b:.12});root.add(g);g.w=w;return g});
  const says=[['Is it too late to donate?',6,-.35,.92],['Mr. Owl!',1,.35,-.86],['Shared it with my class',4,.95,-.88]].map(([s,at,dx,dy],i)=>{const g=G(root),W=.5+s.length*.142,m=paint(800,150,(x)=>{x.fillStyle='#15202b';x.font=sans(68,700);x.textAlign='center';x.fillText(s,400,98)});M(slabG(W,.62,.18,.28,.07),i===1?'#ffd9b8':'#ffffff',g);const t=M(ballG(.13),i===1?'#ffd9b8':'#ffffff',g,-W/2+.32,-.33,0);t.scale.set(1,1.1,.6);const d=decal(3.2,.6,.1,m,{live:true,fade:true});d.position.z=.1;g.add(d);return{g,at,dx,dy}});
  const heartG=(()=>{const s=new T.Shape();s.moveTo(0,-.3);s.bezierCurveTo(-.5,.02,-.34,.36,-.14,.32);s.bezierCurveTo(-.04,.3,0,.2,0,.16);s.bezierCurveTo(0,.2,.04,.3,.14,.32);s.bezierCurveTo(.34,.36,.5,.02,0,-.3);const g=new T.ExtrudeGeometry(s,{depth:.08,bevelThickness:.05,bevelSize:.05,bevelSegments:4});g.translate(0,0,-.04);return hand(g,.004)})();
  const hearts=[1,3,4,6,7].map(i=>({m:M(heartG,'#e1531e',root),at:i}));
  const p=new T.Vector3(),q=new T.Vector3();
  return{shadow:8.5,near:3,cams:[[-22,3,0,3,0,9.6,9.4],[-9,2,.1,3.55,.3,8,7],[9,9,0,2.5,1.4,10,7.3],[-6,5,0,2.6,1.9,9.6,7.1]],tallCams:[[-22,4,0,3,0,8.8,9.2],[-9,3,0,3.05,.2,7.4,8.4],[8,10,0,2.5,1.4,9.4,8.2],[-5,5,0,2.6,1.9,9.2,8]],
    update(t,now){const turn=now*.13+t*.9;wh.rotation.z=turn;bulb.rotation.z=-turn;const b1=ramp(t,.55,1);bulb.scale.setScalar(1+.28*b1*(1-ramp(t,1.2,1.7))+sin(now*2.4)*.02);
      spokes.forEach((s,i)=>{const k=ramp(t,.3+i*.06,.6+i*.06)*(1-ramp(t,1.25,1.7)),r=((now*.35+i*.37)%1);s.L.position.set(cos(s.a)*R0*(.22+.72*r),sin(s.a)*R0*(.22+.72*r),.5);s.L.scale.setScalar(max(.001,(.25+.75*k)*sin(r*PI)))});
      const dn=ramp(t,1.1,1.8);st.position.z=0;const back=dn;fr.position.z=-2.6*back;fr.position.y=3.9;const up=spring(t,1.12,1.86);cal.position.set(0,lerp(-6.4,2.5,ramp(t,1.1,1.7)),2.1);cal.rotation.x=lerp(-.9,-.07,up);cal.visible=t>1.08;st.children.forEach(o=>{if(o!==cal&&o!==fr){o.position.z=(o.z0===undefined?(o.z0=o.position.z):o.z0)-2.6*back}});
      root.updateMatrixWorld(true);
      posts.forEach((g,i)=>{const a=i/n*TAU+turn,h=.72;p.set(cos(a)*R0,3.9+sin(a)*R0-h,fr.position.z);const [cx,cy]=day(...slot[i]);q.set(cx+.02,cy-.1,.17);cal.localToWorld(q);const k=ramp(t,1.36+i*.045,1.72+i*.035),f=sin(k*PI);
        g.position.lerpVectors(p,q,k);g.position.y+=f*1.3;g.position.z+=f*1.5;g.rotation.set(cal.rotation.x*k,(1-k)*sin(now*.8+i)*.12+f*.5,(1-k)*sin(now*1.1+i*1.3)*.05);g.scale.setScalar(lerp(1,.66,k))});
      says.forEach((s,i)=>{const k=spring(t,2.3+i*.16,2.75+i*.12),g=posts[s.at];s.g.visible=t>2.28;s.g.scale.setScalar(max(.001,k));s.g.position.set(g.position.x+s.dx,g.position.y+s.dy+sin(now*1.2+i*2)*.05,g.position.z+.85)});
      hearts.forEach((h,i)=>{const k=spring(t,2.42+i*.08,2.9+i*.02),g=posts[h.at];h.m.visible=t>2.4;h.m.scale.setScalar(max(.001,k*.85));h.m.position.set(g.position.x+.42,g.position.y-.38,g.position.z+.32+sin(now*2+i)*.03);h.m.rotation.y=sin(now*1.6+i)*.35})}}};
