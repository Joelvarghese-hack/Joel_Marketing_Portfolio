/* The clay kit: everything the skill scenes are made of. Loaded only on the skill pages. */
import * as T from 'https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js';
const {sin,cos,PI,min,max,abs,floor}=Math,TAU=PI*2;
const clamp=(v,a=0,b=1)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t,ss=t=>t*t*(3-2*t);
const ramp=(t,a,b)=>ss(clamp((t-a)/(b-a)));                                                  /* smooth 0 to 1 between two moments */
const spring=(t,a,b)=>{const x=clamp((t-a)/(b-a));return x===0?0:x===1?1:1-Math.pow(2,-8*x)*cos(x*9)};   /* lands with a small bounce */
const SCENES={};
/* fingerprints and dents, drawn once and used as a bump map on every piece */
function prints(){const n=256,c=document.createElement('canvas');c.width=c.height=n;const x=c.getContext('2d'),d=x.createImageData(n,n);let s=7;const R=()=>(s=(s*16807)%2147483647)/2147483647;
  const g=[8,16,40].map(k=>({k,v:Array.from({length:k*k},R)}));
  const at=(o,u,v)=>{const a=u*o.k,b=v*o.k,i=floor(a),j=floor(b),f=ss(a-i),h=ss(b-j),q=(p,r)=>o.v[(p%o.k)+(r%o.k)*o.k];return lerp(lerp(q(i,j),q(i+1,j),f),lerp(q(i,j+1),q(i+1,j+1),f),h)};
  const w=Array.from({length:7},()=>[R(),R(),.07+R()*.07,R()*6]);
  for(let j=0;j<n;j++)for(let i=0;i<n;i++){const u=i/n,v=j/n;let h=at(g[0],u,v)*.62+at(g[1],u,v)*.26+at(g[2],u,v)*.12;
    for(const [a,b,r,p] of w){let e=abs(u-a),f=abs(v-b);e=min(e,1-e);f=min(f,1-f);const q=Math.hypot(e,f*1.35);if(q<r)h+=.075*sin(q*330+sin(p+e*40)*1.4)*(1-q/r)}
    const k=(j*n+i)*4;d.data[k]=d.data[k+1]=d.data[k+2]=clamp(h)*255;d.data[k+3]=255}
  x.putImageData(d,0,0);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4;return t}
const BUMP=prints(),mats={};
const clay=(color,o={})=>{const k=color+JSON.stringify(o);return mats[k]||(mats[k]=new T.MeshStandardMaterial({color,roughness:.66,metalness:0,bumpMap:BUMP,bumpScale:2.2,...o}))};
const glow=(color,i=1)=>new T.MeshStandardMaterial({color,emissive:color,emissiveIntensity:i,roughness:.5});
/* box-projected texture coordinates, and a slightly uneven surface so nothing looks machine-made */
function hand(g,amp=.012,uv=.3){const p=g.attributes.position,n=g.attributes.normal,u=new Float32Array(p.count*2);
  for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),a=abs(n.getX(i)),b=abs(n.getY(i)),c=abs(n.getZ(i));
    if(a>b&&a>c){u[i*2]=z*uv;u[i*2+1]=y*uv}else if(b>c){u[i*2]=x*uv;u[i*2+1]=z*uv}else{u[i*2]=x*uv;u[i*2+1]=y*uv}
    if(amp){p.setXYZ(i,x+amp*sin(y*2.7+z*1.9+.6)*1.1,y+amp*sin(x*2.3+z*2.9+1.7),z+amp*.7*sin(x*1.9+y*2.5))}}
  g.setAttribute('uv',new T.BufferAttribute(u,2));return g}
function rr(w,h,r){r=min(r,w/2,h/2);const s=new T.Shape(),x=w/2,y=h/2;s.moveTo(-x+r,-y);s.lineTo(x-r,-y);s.absarc(x-r,-y+r,r,-PI/2,0);s.lineTo(x,y-r);s.absarc(x-r,y-r,r,0,PI/2);s.lineTo(-x+r,y);s.absarc(-x+r,y-r,r,PI/2,PI);s.lineTo(-x,-y+r);s.absarc(-x+r,-y+r,r,PI,PI*1.5);return s}
const slabG=(w,h,d,r=.12,b=min(.07,d*.36,w*.2,h*.2),amp=.01)=>{const g=new T.ExtrudeGeometry(rr(w-2*b,h-2*b,max(.012,r-b)),{depth:d-2*b,bevelThickness:b,bevelSize:b,bevelSegments:4,curveSegments:7});g.translate(0,0,-(d-2*b)/2);return hand(g,amp)};
const lathe=(pts,seg=36,amp=.01)=>{const g=new T.LatheGeometry(pts.map(p=>new T.Vector2(p[0],p[1])),seg);return hand(g,amp)};
/* a puck: round, soft-edged, standing on y=0 */
const puckG=(r,h,b=min(h*.42,r*.3),seg=48)=>{const p=[[0,0],[r-b,0]];for(let i=1;i<=5;i++){const a=i/5*PI/2;p.push([r-b+b*sin(a),b-b*cos(a)])}for(let i=0;i<=5;i++){const a=i/5*PI/2;p.push([r-b+b*cos(a),h-b+b*sin(a)])}p.push([0,h]);return lathe(p,seg)};
const ballG=(r,amp=.012)=>hand(new T.IcosahedronGeometry(r,5),amp*r*2);
const G=(parent,x=0,y=0,z=0)=>{const g=new T.Group();g.position.set(x,y,z);parent&&parent.add(g);return g};
const M=(geo,mat,parent,x=0,y=0,z=0)=>{const m=new T.Mesh(geo,typeof mat==='string'?clay(mat):mat);m.castShadow=m.receiveShadow=true;m.position.set(x,y,z);parent&&parent.add(m);return m};
const rod=(a,b,r,mat,parent)=>{const A=new T.Vector3(...a),B=new T.Vector3(...b),L=A.distanceTo(B),m=M(hand(new T.CylinderGeometry(r,r,L,14,1),0),mat,parent);m.position.copy(A).lerp(B,.5);m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),B.clone().sub(A).normalize());return m};
/* pictures: real work, printed on a slab */
const load=new T.TextureLoader(),texs={};let GPU=null;
const tex=src=>{if(texs[src])return texs[src];const t=load.load(src,q=>GPU&&GPU.initTexture(q));t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return texs[src]=t};
/* rect = part of the picture, in its own pixels [x, y, w, h, picture width, picture height] */
function decal(w,h,r,map,o={},rect){const g=new T.ShapeGeometry(rr(w,h,r),8),p=g.attributes.position,u=g.attributes.uv,q=rect?[rect[0]/rect[4],1-(rect[1]+rect[3])/rect[5],rect[2]/rect[4],rect[3]/rect[5]]:[0,0,1,1];
  for(let i=0;i<p.count;i++)u.setXY(i,q[0]+(p.getX(i)/w+.5)*q[2],q[1]+(p.getY(i)/h+.5)*q[3]);
  const m=new T.Mesh(g,o.live?new T.MeshBasicMaterial({map,toneMapped:false,transparent:!!o.fade,...(o.m||{})}):new T.MeshStandardMaterial({map,roughness:.8,transparent:!!o.fade,emissive:0xffffff,emissiveMap:map,emissiveIntensity:o.em===undefined?.22:o.em,...(o.m||{})}));m.receiveShadow=!o.live;return m}
const print=(w,h,src,o={})=>{const d=o.d||.16,g=G();M(slabG(w+(o.b===undefined?.14:o.b),h+(o.b===undefined?.14:o.b),d,o.r||.12),o.c||'#fbf3e4',g);const f=decal(w,h,max(.02,(o.r||.12)-.05),typeof src==='string'?tex(src):src,o,o.rect);f.position.z=d/2+.006;g.add(f);g.face=f;return g};
/* words drawn on a small canvas; redrawn once the web fonts are in */
function paint(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;const go=()=>{const x=c.getContext('2d');x.clearRect(0,0,w,h);draw(x,w,h);t.needsUpdate=true;GPU&&GPU.initTexture(t)};go();document.fonts&&document.fonts.load('700 20px "Schibsted Grotesk"').then(()=>document.fonts.ready).then(go);return t}
const sans=(px,wt=700)=>`${wt} ${px}px "Schibsted Grotesk",system-ui,sans-serif`;
/* a small clay person: body, head, two eyes, hair or a hat */
function person(o={}){const g=G(),b=o.c||'#e1531e',s=o.skin||'#e8b98f';
  M(lathe([[0,0],[.3,0],[.4,.05],[.43,.16],[.38,.48],[.26,.78],[.13,.9],[0,.92]],26),b,g);const h=G(g,0,1.12,0);g.head=h;M(ballG(.31),s,h);
  for(const x of[-.105,.105]){const e=M(new T.SphereGeometry(.036,10,8),clay('#15202b',{roughness:.35}),h,x,.03,.287);e.scale.y=1.35}
  const H=o.hair||'#3a261b';if(o.hat==='chef'){M(puckG(.27,.16),'#fffaf0',h,0,.17,0);for(let i=0;i<5;i++){const a=i/5*TAU;M(ballG(.15),'#fffaf0',h,cos(a)*.15,.4,sin(a)*.15)}}
  else if(o.hat==='cap'){const c=M(new T.SphereGeometry(.325,24,14,0,TAU,0,PI/2),b==='#e1531e'?'#145788':'#e1531e',h,0,.05,0);c.rotation.x=-.12;const v=M(puckG(.2,.05),b==='#e1531e'?'#145788':'#e1531e',h,0,.1,.3);v.scale.z=.8}
  else if(o.hat==='beret'){const c=M(ballG(.33),'#15202b',h,.06,.24,0);c.scale.set(1.05,.36,1);c.rotation.z=-.22;M(ballG(.04),'#15202b',h,.1,.37,0)}
  else if(o.hat==='bun'){const c=M(new T.SphereGeometry(.33,24,14,0,TAU,0,PI*.55),H,h,0,.02,-.03);c.rotation.x=-.35;M(ballG(.15),H,h,0,.38,-.08)}
  else if(o.hat==='curls'){for(let i=0;i<13;i++){const a=i/13*TAU*2,q=.12+.2*(i%2);M(ballG(.11),H,h,cos(a)*q,.25-(i%2)*.07,sin(a)*q-.05)}}
  else{const c=M(new T.SphereGeometry(.33,24,14,0,TAU,0,PI*.52),H,h,0,.03,-.02);c.rotation.x=-.42}
  if(o.phones){const r=M(new T.TorusGeometry(.33,.035,10,24,PI),'#15202b',h,0,.02,0);r.castShadow=false;for(const x of[-.33,.33]){const e=M(puckG(.12,.1),'#e1531e',h,x,0,0);e.rotation.z=PI/2;e.position.x=x+(x>0?.08:.02)}}
  if(o.glasses)for(const x of[-.11,.11]){M(new T.TorusGeometry(.085,.016,8,20),'#15202b',h,x,.03,.3)}
  return g}
/* Kip in clay: TV head, amber eyes, antenna, orange belly */
function kip3(){const g=G(),b=G(g,0,.42,0),cream='#efe4d0',or='#e1531e';for(const x of[-.2,.2]){M(hand(new T.CylinderGeometry(.09,.09,.3,14),0),cream,g,x,.3,0);const f=M(ballG(.17),cream,g,x,.12,.05);f.scale.set(1,.75,1.25)}
  const t=M(ballG(.42),or,b,0,.38,0);t.scale.set(1,1.05,.88);M(ballG(.1),glow('#ffb347',1.4),b,-.04,.45,.34);
  const h=G(b,0,1.16,0);g.head=h;M(slabG(1.18,.96,.8,.26,.16),cream,h);M(slabG(.9,.68,.12,.17,.05),clay('#10161c',{roughness:.22,bumpScale:0}),h,0,0,.39);
  g.eyes=[-.19,.19].map(x=>{const e=M(slabG(.16,.26,.05,.08,.02,0),glow('#ffb347',1.6),h,x,0,.455);e.castShadow=false;return e});
  rod([0,.46,0],[.05,.74,0],.025,cream,h);M(ballG(.085),glow('#ffcf7a',1.8),h,.055,.8,0);
  const arm=s=>{const a=G(b,s*.38,.55,0);M(hand(new T.CylinderGeometry(.075,.085,.34,14),0),cream,a,0,-.17,0);M(ballG(.12),or,a,0,-.4,0);return a};g.armL=arm(-1);g.armR=arm(1);g.armL.rotation.z=-.35;g.armR.rotation.z=.35;return g}
/* a logo pushed out of clay from its real outline */
let MARKS=null;
function logo(key,width,depth,o={}){const m=MARKS[key],[x0,y0,x1,y1]=m.b,k=width/(x1-x0),g=G(),V=c=>{const a=[];for(let i=0;i<c.length;i+=2)a.push(new T.Vector2((c[i]-(x0+x1)/2)*k,-(c[i+1]-(y0+y1)/2)*k));return a};
  for(const [col,ss_] of m.p){const sh=ss_.map(([c,...hs])=>{const s=new T.Shape(V(c));s.holes=hs.map(h=>new T.Path(V(h)));return s}),b=o.b||.02;
    const e=new T.ExtrudeGeometry(sh,{depth:depth-2*b,bevelThickness:b,bevelSize:b*.55,bevelOffset:-b*.1,bevelSegments:3,curveSegments:2});e.translate(0,0,-depth/2+b);M(hand(e,0,.4),clay((o.c&&o.c[col])||col),g)}
  g.h=(y1-y0)*k;return g}
/* a wire that grows from one end to the other */
function wire(pts,r,mat,parent,seg=64){const c=new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(...p)),false,'catmullrom',.5),g=new T.TubeGeometry(c,seg,r,10),n=g.index.count,m=M(hand(g,0),mat,parent);m.curve=c;m.grow=p=>{const q=floor(clamp(p)*seg)*60;m.visible=q>0;g.setDrawRange(0,min(n,q))};return m}
const place=(o,a,b,t)=>{o.position.set(lerp(a[0],b[0],t),lerp(a[1],b[1],t),lerp(a[2],b[2],t));if(a.length>3)o.rotation.set(lerp(a[3],b[3],t),lerp(a[4],b[4],t),lerp(a[5],b[5],t));if(a.length>6)o.scale.setScalar(max(.0001,lerp(a[6],b[6],t)))};
const tint=(m,a,b,t)=>m.color.copy(a).lerp(b,t),col=h=>new T.Color(h);

export async function start(o){
  MARKS=o.kind==='design-brand'?await fetch('media/clay/marks.json').then(r=>r.json()):null;
  const R=new T.WebGLRenderer({canvas:o.canvas,alpha:true,antialias:true,powerPreference:'high-performance'}),scene=new T.Scene(),cam=new T.PerspectiveCamera(28,1,.5,120);
  R.toneMapping=T.NeutralToneMapping;R.toneMappingExposure=1.06;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.shadowMap.autoUpdate=false;R.localClippingEnabled=true;R.setClearColor(0,0);GPU=R;
  const L={sky:new T.HemisphereLight('#eaf4ff','#d8b793',1.75),sun:new T.DirectionalLight('#fff1dd',2.25),fill:new T.DirectionalLight('#9fc7ff',.5),hand:new T.PointLight('#ffb27a',0,0,1.6)};
  L.sun.position.set(-5,9,8);L.fill.position.set(7,3,5);L.sun.castShadow=true;L.sun.shadow.bias=-.0006;L.sun.shadow.normalBias=.03;L.sun.shadow.radius=6;L.sun.shadow.intensity=.72;scene.add(L.sky,L.sun,L.sun.target,L.fill,L.hand);
  const K={T,scene,cam,L,R,calm:o.calm,tall:false};
  let S=null,kind=null,vw=1,vh=1,dpr=1,slow=0,seen=0,boil=0,tick=0,hot=null;
  const shade=(s,n)=>{const c=L.sun.shadow.camera;c.left=c.bottom=-s;c.right=c.top=s;c.near=.5;c.far=40;c.updateProjectionMatrix();L.sun.shadow.mapSize.set(n,n);L.sun.shadow.map&&(L.sun.shadow.map.dispose(),L.sun.shadow.map=null)};
  function build(tall){if(S){scene.remove(S.root)}K.tall=tall;K.root=G(scene);S=SCENES[o.kind](K);S.root=K.root;shade(S.shadow||8,tall?1024:1280)}
  function size(w,h,tall,foot){vw=w;vh=h;K.foot=foot||.57;K.head=Math.min(.14,70/h);if(!S||K.tall!==tall)build(tall);dpr=min(devicePixelRatio||1,tall?2:1.5);R.setPixelRatio(dpr);R.setSize(w,h,false);cam.aspect=w/h;K.w=w;K.h=h}
  /* everything that turns up later is drawn once, very small, while the scene is still fading in: no hitch when it first appears */
  function warm(){const h=[];scene.traverse(m=>{if(!m.visible){h.push(m);m.visible=true}m.isMesh&&(m.fc=m.frustumCulled,m.frustumCulled=false)});const w=new T.WebGLRenderTarget(8,8);R.shadowMap.needsUpdate=true;R.setRenderTarget(w);R.render(scene,cam);R.setRenderTarget(null);R.compile(scene,cam);w.dispose();h.forEach(m=>m.visible=false);scene.traverse(m=>{if(m.isMesh)m.frustumCulled=m.fc})}
  const v=new T.Vector3(),q=new T.Vector3(),d=new T.Vector3();
  function frame(t,now,dt,mx,my){const C=(K.tall&&S.tallCams)||S.cams,i=min(C.length-2,floor(t)),f=ss(clamp(t-i)),a=C[i],b=C[i+1],p=a.map((x,n)=>lerp(x,b[n],f));
    /* camera: angle around, angle up, what it looks at, and how wide and high the subject is; the words keep their side free */
    const az=(p[0]+mx*4.5)*PI/180,el=(p[1]-my*3)*PI/180,A=K.tall?{x:.5,y:(K.head+K.foot)/2+.005,w:.96,h:K.foot-K.head+.015}:{x:.695,y:.5,w:.58,h:.74},tn=Math.tan(cam.fov*PI/360),dist=max(p[6]/2/(tn*A.h),p[5]/2/(tn*cam.aspect*A.w));
    cam.position.set(p[2]+dist*sin(az)*cos(el),p[3]+dist*sin(el),p[4]+dist*cos(az)*cos(el));cam.lookAt(p[2],p[3],p[4]);cam.setViewOffset(vw,vh,(.5-A.x)*vw,(.5-A.y)*vh,vw,vh);cam.updateMatrixWorld();
    /* the light in your hand: on a sheet of air between the scene and the camera */
    v.set(mx,my,.5).unproject(cam).sub(cam.position).normalize();cam.getWorldDirection(d);q.set(p[2],p[3],p[4]);const near=S.near||2.6,s=(q.sub(cam.position).dot(d)-near)/v.dot(d);L.hand.position.copy(cam.position).addScaledVector(v,s);K.ray=v;K.hand=L.hand.position;
    if(!o.calm&&now>boil){boil=now+.17;BUMP.offset.set(Math.random()*.018,Math.random()*.018)}
    S.update(t,o.calm?0:now,dt,mx,my);if(S!==hot){hot=S;warm();S.update(t,o.calm?0:now,dt,mx,my)}
    /* slower machines get fewer pixels, never fewer objects. This happens before the drawing, because resizing wipes the canvas */
    if(++seen>20){slow=lerp(slow,dt,.06);if(slow>.023&&dpr>.9&&seen>60){dpr=max(.85,dpr*.82);R.setPixelRatio(dpr);R.setSize(vw,vh,false);slow=.016;seen=21}}
    /* shadows are redrawn on every second frame: nobody can tell, and it frees a third of the work */
    if(o.calm||o.reduce||seen<4||(tick^=1))R.shadowMap.needsUpdate=true;R.render(scene,cam);}
  return{size,frame,K}}
