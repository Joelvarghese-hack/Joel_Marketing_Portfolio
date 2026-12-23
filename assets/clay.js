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
    tallCams:[[0,30,0,.2,0,11.6,9],[-7,13,0,1.12,2.6,5.7,6.3],[8,13,0,1.12,2.6,5.9,6.3],[-7,13,0,1.12,2.6,5.9,6.3]],
    update(t,now){const i=min(2,floor(t)),idle=(1-ramp(t,0,.75));tint(rim,T0[i],T0[i+1],ramp(t,i+.2,i+.85));
      /* 0 to 1 stays on the first brand; after that every stop is a third of a turn */
      tb.rotation.y=-max(0,lerp(0,1,0)+(t<1?0:(t<2?ss(clamp((t-1.04)/.86)):1+ss(clamp((t-2.04)/.86)))))*TAU/3+idle*(.5+sin(now*.35)*.55);
      const rs=lerp(.78,.36,ramp(t,.15,.8));gs.forEach((g,n)=>{const a=ramp(t,n+.42,n+1),b=n<2?ramp(t,n+1.06,n+1.4):0,on=a*(1-b),up=spring(t,n+.45,n+1)*(1-b);
        g.L.rotation.y=(1-on)*sin(now*.5+n*2)*.16+on*sin(now*.7)*.05;g.L.position.z=on*.1;
        g.c.forEach((c,q)=>{const k=clamp(up*1.25-q*.08);c.position.y=max(0,sin(k*PI)*.9);c.position.z=lerp(.95,1.72-abs(q-1.5)*.16,k);c.rotation.y=k*2});
        const W=tall?1.38:1.62,Y=tall?2.42:2.36,Z=-1,S=tall?.92:1.06;place(g.t,[-.9,.45,-.75,-.12,0,0,rs],[-W,Y+.3,Z,-.05,.2,.035,S],up);place(g.k,[.9,.45,-.85,-.12,0,0,rs],[W+.02,Y+.3,Z-.05,-.05,-.2,-.035,S],up)})}}};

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
  return{shadow:8.5,near:3,cams:[[-22,3,0,3,0,9.6,9.4],[-9,2,.1,3.55,.3,8,7],[9,9,0,2.5,1.4,10,7.3],[-6,5,0,2.6,1.9,9.6,7.1]],tallCams:[[-22,4,0,3,0,8.8,9.2],[-9,3,0,2.85,.2,7.4,9],[8,10,0,2.5,1.4,9.4,8.2],[-5,5,0,2.6,1.9,9.2,8]],
    update(t,now){const turn=now*.13+t*.9;wh.rotation.z=turn;bulb.rotation.z=-turn;const b1=ramp(t,.55,1);bulb.scale.setScalar(1+.28*b1*(1-ramp(t,1.2,1.7))+sin(now*2.4)*.02);
      spokes.forEach((s,i)=>{const k=ramp(t,.3+i*.06,.6+i*.06)*(1-ramp(t,1.25,1.7)),r=((now*.35+i*.37)%1);s.L.position.set(cos(s.a)*R0*(.22+.72*r),sin(s.a)*R0*(.22+.72*r),.5);s.L.scale.setScalar(max(.001,(.25+.75*k)*sin(r*PI)))});
      const dn=ramp(t,1.1,1.8);st.position.z=0;const back=dn;fr.position.z=-2.6*back;fr.position.y=3.9;const up=spring(t,1.12,1.86);cal.position.set(0,lerp(-6.4,2.5,ramp(t,1.1,1.7)),2.1);cal.rotation.x=lerp(-.9,-.07,up);cal.visible=t>1.08;st.children.forEach(o=>{if(o!==cal&&o!==fr){o.position.z=(o.z0===undefined?(o.z0=o.position.z):o.z0)-2.6*back}});
      root.updateMatrixWorld(true);
      posts.forEach((g,i)=>{const a=i/n*TAU+turn,h=.72;p.set(cos(a)*R0,3.9+sin(a)*R0-h,fr.position.z);const [cx,cy]=day(...slot[i]);q.set(cx+.02,cy-.1,.17);cal.localToWorld(q);const k=ramp(t,1.36+i*.045,1.72+i*.035),f=sin(k*PI);
        g.position.lerpVectors(p,q,k);g.position.y+=f*1.3;g.position.z+=f*1.5;g.rotation.set(cal.rotation.x*k,(1-k)*sin(now*.8+i)*.12+f*.5,(1-k)*sin(now*1.1+i*1.3)*.05);g.scale.setScalar(lerp(1,.66,k))});
      says.forEach((s,i)=>{const k=spring(t,2.3+i*.16,2.75+i*.12),g=posts[s.at];s.g.visible=t>2.28;s.g.scale.setScalar(max(.001,k));s.g.position.set(g.position.x+s.dx,g.position.y+s.dy+sin(now*1.2+i*2)*.05,g.position.z+.85)});
      hearts.forEach((h,i)=>{const k=spring(t,2.42+i*.08,2.9+i*.02),g=posts[h.at];h.m.visible=t>2.4;h.m.scale.setScalar(max(.001,k*.85));h.m.position.set(g.position.x+.42,g.position.y-.38,g.position.z+.32+sin(now*2+i)*.03);h.m.rotation.y=sin(now*1.6+i)*.35})}}};

/* Influencer marketing: a dark theatre full of creators. Your cursor holds the spotlight; three of them turn out to be the right ones */
SCENES['influencer']=K=>{const {root,tall}=K;K.L.sky.intensity=.42;K.L.sun.intensity=.72;K.L.fill.intensity=.35;
  const st=G(root),kit=[{c:'#1b6aa5',hat:'cap'},{c:'#efe2cb',skin:'#8d5a3c',hat:'curls'},{c:'#2fa36b',skin:'#c98d62',phones:1},{c:'#ffa52e',skin:'#f1cda8',hat:'bun',hair:'#7a3f1d'},{c:'#7addda',skin:'#a86c47'},
    {c:'#e1531e',skin:'#c98d62',hat:'chef'},{c:'#56b3e0',skin:'#e8b98f',glasses:1,hair:'#15202b'},{c:'#ffc857',skin:'#8d5a3c',phones:1,hair:'#1d1512'},{c:'#c94b7b',skin:'#f1cda8',hat:'beret'},{c:'#efe2cb',skin:'#e8b98f',hat:'bun'},
    {c:'#1b6aa5',skin:'#a86c47',hat:'curls',hair:'#15202b'},{c:'#ffa52e',skin:'#e8b98f',hat:'cap'},{c:'#2fa36b',skin:'#8d5a3c',hat:'bun',hair:'#15202b'}];
  const rows=tall?[[3,0,0],[4,.75,-1.35],[3,1.5,-2.7],[3,2.25,-4.05]]:[[4,0,0],[5,.75,-1.35],[4,1.5,-2.7]],gap=1.32,wd=tall?6.6:8.6;
  rows.forEach(([c,y,z],r)=>M(slabG(wd,.75,1.45,.14),['#1b4a70','#17405f','#133652','#102f47'][r],st,0,y-.375,z));M(slabG(wd+3,.4,8,.2),'#0f2d45',st,0,-.95,1.4);
  let i=0;const ps=[];rows.forEach(([c,y,z],r)=>{for(let k=0;k<c;k++){const g=person(kit[i%kit.length]);g.position.set((k-(c-1)/2)*gap+(r%2?0:.08),y,z);st.add(g);ps.push({g,x:g.position.x,y,z,i,ph:i*1.9});i++}});
  const pick=tall?[2,5,8]:[5,7,8],ch=pick.map(n=>ps[n]),SX=tall?[-1.95,0,1.95]:[-2.75,0,2.75],Z1=tall?2.7:2.9;
  const spots=ch.map((p,n)=>{const l=new T.SpotLight('#ffe2b8',0,0,.088,.5,0);l.position.set(SX[n]*.3,9,7);st.add(l,l.target);
    const c=new T.Mesh(new T.ConeGeometry(1.1,9.4,40,1,true),new T.MeshBasicMaterial({color:'#ffe2b8',transparent:true,opacity:0,side:T.DoubleSide,depthWrite:false,blending:T.AdditiveBlending,alphaMap:paint(8,128,(x)=>{const g=x.createLinearGradient(0,0,0,128);g.addColorStop(0,'#555');g.addColorStop(.6,'#1c1c1c');g.addColorStop(1,'#000');x.fillStyle=g;x.fillRect(0,0,8,128)})}));c.geometry.translate(0,-4.7,0);st.add(c);return{l,c}});
  const seek=new T.SpotLight('#ffe9c9',0,0,.115,.55,0);seek.position.set(0,9,11);st.add(seek,seek.target);
  const pods=ch.map((p,n)=>M(puckG(.86,.3,.1),'#e1531e',st,SX[n],-.75,Z1));
  const line=(x,y,w,c='#c9b48c',h=22)=>{};const sheet=['Goal','Message','Must-haves','Dates'];
  const briefs=ch.map((p,n)=>{const t=paint(420,540,(x)=>{x.fillStyle='#145788';x.font=sans(58,800);x.fillText('The brief',34,84);sheet.forEach((s,i)=>{x.fillStyle='#15202b';x.font=sans(38,700);x.fillText(s,34,176+i*94);x.fillStyle='#d9c7a3';x.beginPath();x.roundRect(34,192+i*94,[330,280,350,220][i],18,9);x.fill()})}),g=print(1.12,1.44,t,{c:'#fffaf0',fade:true,em:.45,r:.1});st.add(g);return g});
  const phones=ch.map((p,n)=>{const g=G(st);rod([0,-.95,0],[0,.02,0],.035,'#efe2cb',g);for(let k=0;k<3;k++){const a=k/3*TAU+.5;rod([0,-.75,0],[cos(a)*.26,-1.2,sin(a)*.26],.028,'#efe2cb',g)}const b=G(g,0,.5,0);M(slabG(.74,1.3,.12,.14),'#15202b',b);const sc=decal(.62,1.18,.1,paint(300,570,(x)=>{x.fillStyle=kit[pick[n]].c;x.fillRect(0,0,300,570);x.fillStyle='#ffffff';x.beginPath();x.arc(150,270,74,0,TAU);x.fill();x.fillStyle='#15202b';x.beginPath();x.moveTo(126,226);x.lineTo(196,270);x.lineTo(126,314);x.closePath();x.fill();x.fillStyle='#ffffffcc';x.beginPath();x.roundRect(28,470,190,20,10);x.fill();x.beginPath();x.roundRect(28,508,130,20,10);x.fill()}),{live:true});sc.position.z=.066;b.add(sc);
    const f=decal(.6,.3,.14,paint(240,120,(x)=>{x.fillStyle='#e1531e';x.beginPath();x.roundRect(6,10,228,100,50);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(58,60,15,0,TAU);x.fill();x.font=sans(56,800);x.fillText('Live',86,80)}),{live:true,fade:true});f.position.set(0,1.42,.05);g.add(f);g.lab=f;return g});
  const v=new T.Vector3(),pl=new T.Plane(new T.Vector3(0,0,1),0),ray=new T.Ray(),aim=new T.Vector3(0,1,0);
  return{shadow:tall?6:7.5,near:2,cams:[[-10,9,0,1.35,-.6,9.4,6.6],[8,9,0,1.5,-.6,8.4,6.2],[-8,9,.55,.95,1.4,9.6,5.9],[7,7,.55,.9,1.6,9.6,5.7]],tallCams:[[-8,10,0,1.7,-1.4,6.6,7.4],[8,10,0,1.8,-1.4,6.4,7.2],[-7,9,0,1.2,1,6.6,6.6],[6,8,0,1.1,1,6.6,6.4]],
    update(t,now){const m=ramp(t,.3,.95),out=ramp(t,1.05,1.75);ray.set(K.cam.position,K.ray);pl.constant=.6;if(ray.intersectPlane(pl,v))aim.lerp(v,.16);seek.target.position.copy(aim);seek.intensity=9.5*(1-m);K.L.hand.intensity=0;const dim=ramp(t,.3,.9);K.L.sun.intensity=lerp(.72,.34,dim);K.L.sky.intensity=lerp(.42,.34,dim);
      for(const p of ps){const n=ch.indexOf(p),look=clamp((aim.x-p.x)*.16,-.5,.5);if(n<0){p.g.position.y=p.y+abs(sin(now*1.6+p.ph))*.02;p.g.head.rotation.y=lerp(look,(SX[1]-p.x)*.05,m);p.g.rotation.z=sin(now*.9+p.ph)*.012;continue}
        const k=ramp(t,1.04+n*.1,1.5+n*.1),hop=abs(sin(k*PI*2))*1*(k<1?1:0);p.g.position.set(lerp(p.x,SX[n],k),lerp(p.y,-.45,k)+hop+spring(t,.5+n*.1,.95)*(1-ramp(t,.95,1.05))*0+sin(clamp((t-.45-n*.1)/.4)*PI)*.35,lerp(p.z,Z1,k));p.g.scale.setScalar(lerp(1,1.24,k));p.g.head.rotation.y=lerp(look,tall?0:.12*(1-n),max(m,k))+sin(now+n)*.05;p.g.rotation.z=sin(now*1.3+n)*.02;
        const s=spots[n],y=p.g.position.y+.75;s.l.target.position.set(p.g.position.x,y,p.g.position.z);s.l.intensity=7*spring(t,.34+n*.12,.62+n*.12);s.c.position.copy(s.l.position);v.set(p.g.position.x,y-.9,p.g.position.z).sub(s.l.position);s.c.scale.y=v.length()/9.4;s.c.quaternion.setFromUnitVectors(new T.Vector3(0,-1,0),v.normalize());s.c.material.opacity=.42*ramp(t,.34+n*.12,.62+n*.12)}
      pods.forEach((p,n)=>{p.position.y=lerp(-1.3,-.76,spring(t,1+n*.08,1.4+n*.08));p.visible=t>.98});
      briefs.forEach((b,n)=>{const k=spring(t,1.42+n*.1,1.9+n*.03),q=ramp(t,2.06,2.4);b.visible=t>1.4&&q<1;place(b,[0,6.5,5,.6,1,.7,.5],[SX[n]+(tall?.0:1.12),tall?2.35:1.5,Z1+(tall?-.2:.25),0,tall?0:-.22,.03,tall?.92:1],k);b.position.y+=sin(now*1.2+n)*.04-q*.2;b.scale.multiplyScalar(max(.001,1-q))});
      phones.forEach((g,n)=>{const k=spring(t,2.16+n*.12,2.62+n*.12);g.visible=t>2.14;g.position.set(SX[n]+(tall?.86:1.18),lerp(-3,.45,k),Z1+(tall?.3:.55));g.rotation.y=-.16;g.lab.material.opacity=ramp(t,2.6+n*.1,2.8+n*.08);g.lab.scale.setScalar(1+.05*sin(now*4+n))})}}};

/* Partnerships: a coffee roaster on one island, a band on the other. Same audience on both shores, so I build the bridge */
SCENES['brand-partnerships']=K=>{const {root,tall}=K,PW=tall?11:14.2,sea=M(slabG(PW,tall?10:9.2,.5,4.2,.16),new T.MeshStandardMaterial({color:'#2f86bd',roughness:.35,bumpMap:BUMP,bumpScale:3}),root,0,-.87,.2);sea.rotation.x=-PI/2;sea.castShadow=false;
  const isle=(c)=>{const g=G(root);const a=M(puckG(2.55,.62,.24,56),'#cdb98f',g,0,-.72,0),b=M(puckG(2.3,.34,.14,56),c,g,0,-.24,0);a.scale.z=b.scale.z=.86;return g};
  const L_=isle('#8fbf7a'),R_=isle('#f0a35c');
  /* the roaster: a mug you could sit in, a bag of beans, a small shop */
  const cup=G(L_,-.75,.1,-.35);M(lathe([[0,0],[.62,0],[.72,.08],[.78,.5],[.8,1.18],[.74,1.22],[.68,1.18],[.66,.9],[0,.9]],44),'#fbf3e4',cup);M(puckG(.67,.04,.01),'#5a3420',cup,0,.98,0);const hd=M(hand(new T.TorusGeometry(.32,.1,14,30),.005),'#fbf3e4',cup,-.88,.62,0);hd.scale.y=1.12;
  const cs=M(puckG(1.08,.12,.05),'#e1531e',cup,0,-.06,0);const puff=[0,1,2].map(i=>{const m=M(ballG(.2),new T.MeshStandardMaterial({color:'#fff',roughness:1,transparent:true,opacity:.8}),cup,0,1.4,0);m.castShadow=false;return m});
  const bag=G(L_,.95,.1,-.85);M(slabG(.92,1.25,.55,.14,.12),'#145788',bag,0,.62,0);M(slabG(.96,.2,.6,.09),'#efe2cb',bag,0,1.26,0);const bean=M(ballG(.2),'#5a3420',bag,0,.62,.3);bean.scale.set(.8,1.1,.4);
  /* the band: a stage, two amps, a guitar, a microphone */
  M(slabG(3.1,.26,2.1,.12),'#15202b',R_,.15,.2,-.55);const amp=(x,y,z,s=1)=>{const g=G(R_,x,y,z);g.scale.setScalar(s);M(slabG(1.05,1,.6,.1),'#3a261b',g,0,.5,0);const f=M(slabG(.88,.64,.06,.06,.02),'#d9c7a3',g,0,.4,.31);for(let i=0;i<4;i++)M(ballG(.045),'#ffb347',g,-.3+i*.2,.85,.32);return g};amp(-.75,.33,-1.1);amp(-.75,1.33,-1.1,.8);amp(1.15,.33,-1.05,1.05);
  const gt=G(R_,.3,.42,-.55);{const s=new T.Shape();s.moveTo(0,-.62);s.bezierCurveTo(.62,-.62,.6,-.08,.34,.02);s.bezierCurveTo(.24,.12,.44,.34,.22,.46);s.bezierCurveTo(.1,.52,-.1,.52,-.22,.46);s.bezierCurveTo(-.44,.34,-.24,.12,-.34,.02);s.bezierCurveTo(-.6,-.08,-.62,-.62,0,-.62);const e=new T.ExtrudeGeometry(s,{depth:.14,bevelThickness:.05,bevelSize:.05,bevelSegments:4});M(hand(e,.004),'#e1531e',gt,0,.65,-.07);M(puckG(.15,.03,.01),'#15202b',gt,0,.6,.12).rotation.x=PI/2;M(slabG(.13,1.25,.09,.04,.02),'#5a3420',gt,0,1.6,.09);M(slabG(.24,.34,.1,.06,.03),'#5a3420',gt,0,2.35,.09);for(const x of[-.03,0,.03])rod([x,.5,.16],[x,2.3,.16],.008,'#fbf3e4',gt)}gt.rotation.set(-.12,0,-.14);
  const mic=G(R_,1.05,.33,.35);rod([0,0,0],[0,1.35,0],.035,'#efe2cb',mic);M(puckG(.26,.07,.03),'#15202b',mic);M(ballG(.14),'#9fb9cb',mic,0,1.45,.03);
  /* the same people on both shores */
  const pc=[{c:'#1b6aa5',hat:'bun'},{c:'#ffa52e',skin:'#8d5a3c',hat:'curls'},{c:'#c94b7b',skin:'#c98d62',glasses:1}],pl=(p,x,z,s)=>{const g=person(pc[p]);g.scale.setScalar(.56);p=G(root);p.add(g);p.b=[x,z,s];return p};
  const folk=[0,1,2].flatMap(p=>[pl(p,-1.15+p*.82,1.1+(p%2)*.32,-1),pl(p,-.75+p*.78,1.05+((p+1)%2)*.34,1)]),kp=kip3();kp.scale.setScalar(.72);const kb=G(root);kb.add(kp);
  /* the pitch: two real decks, one on each shore */
  const deck=[['media/cases/alchemist/anoushka-map.webp',2.35,1.137],['media/cases/alchemist/dtf-cover.webp',2.2,1.2375]].map(([s,w,h])=>{const g=G(root);rod([-w*.32,-.1,-.06],[-w*.32,1.2,-.06],.05,'#5a3420',g);rod([w*.32,-.1,-.06],[w*.32,1.2,-.06],.05,'#5a3420',g);const p=print(w,h,s,{c:'#fbf3e4',em:.4,r:.12});p.position.y=1.55;g.add(p);return g});
  const NP=tall?8:9,GAP=tall?1.35:1.75,br=Array.from({length:NP},(_,i)=>{const g=G(root);M(slabG(.36,.13,1.25,.05,.04),i%2?'#c98d62':'#d9a273',g);for(const z of[-.56,.56])if(i%2===0)rod([0,0,z],[0,.62,z],.045,'#5a3420',g);return g});
  const bulbs=Array.from({length:22},(_,i)=>{const m=M(ballG(.085),new T.MeshStandardMaterial({color:'#fff1cf',emissive:'#ffb347',emissiveIntensity:0,roughness:.5}),root);m.castShadow=false;return m}),warm=new T.PointLight('#ffb36b',0,0,1.4);root.add(warm);
  const arch=x=>.02+.5*(1-(x/GAP)*(x/GAP)),D0=tall?3.15:3.75,D1=GAP+2.05;
  return{shadow:10,near:3,cams:[[-14,17,0,.6,0,14.2,7.6],[10,18,0,.6,.2,13.6,7.2],[-8,14,0,1.1,0,13.4,7],[12,14,0,.8,0,13,6.8]],tallCams:[[-14,24,0,.6,0,11.6,9.4],[10,24,0,.6,.2,11.6,9],[-8,18,0,1,0,11,8.6],[12,18,0,.7,0,10.4,8.2]],
    update(t,now){const c=ramp(t,1.6,2.3),x=lerp(D0+.35,D1,c),b=sin(now*.8)*.035,e=ramp(t,2.35,3);L_.position.set(-x,b,0);R_.position.set(x,-b,0);L_.rotation.y=.12;R_.rotation.y=-.12;sea.material.color.set('#2f86bd').lerp(col('#16507c'),e*.8);K.L.sky.intensity=lerp(1.35,.75,e);K.L.sun.intensity=lerp(2.5,1.25,e);
      puff.forEach((p,i)=>{const r=(now*.28+i/3)%1;p.position.set(sin(r*5+i)*.12,1.25+r*1.2,0);p.scale.setScalar(.5+r*1);p.material.opacity=.75*(1-r)*min(1,r*5)});
      folk.forEach((f,i)=>{const [fx,fz,s]=f.b,p=i>>1,k=spring(t,.16+i*.09,.46+i*.09),go=ramp(t,2.42+p*.07,3-p*.02),X=s*x+fx*(s<0?1:-1)*1;f.scale.setScalar(max(.001,k));const tx=s*(.3+p*.44),X1=lerp(X,tx,go),on=clamp(1-(abs(X1)-GAP)/.3),z=lerp(fz,(p%2?.28:-.24),go);f.position.set(X1,lerp(.1+(s<0?b:-b),arch(clamp(X1,-GAP,GAP))+.09,on)+abs(sin(now*2+i))*.015+abs(sin(go*PI*5))*.12*(go<1?1:0),z);f.rotation.y=lerp(s<0?.25:-.25,s<0?PI/2.4:-PI/2.4,go)});
      deck.forEach((d,n)=>{const s=n?1:-1,k=spring(t,1.08+n*.16,1.6+n*.12);d.visible=t>1.06;d.position.set(s*(x-(tall?.4:.55)),lerp(-3.2,.12,k),tall?-1.7:-1.75);d.rotation.set(0,-s*.16,0);d.position.y+=(n?1.2:tall?.6:.5)*k});
      br.forEach((g,i)=>{const u=(i/(NP-1)-.5)*2,X=u*(GAP-.1),o=i%2?i:NP-1-i,k=spring(t,2.02+o*.035,2.4+o*.03);g.visible=t>2.04+o*.035;place(g,[X,5.5,1.5,1.2,.6,u*2],[X,arch(X),0,0,0,-u*.36],k)});
      kb.visible=t>2.3;const kk=ramp(t,2.5,2.95);kb.position.set(0,arch(0)+.1+(1-spring(t,2.45,2.9))*4,.06);kp.armR.rotation.z=2.6+sin(now*7)*.35*(kk>0?1:0);kp.rotation.y=.12;
      bulbs.forEach((m,i)=>{const s=i<11?-1:1,j=i%11,u=j/10,X=lerp(-x+.9,x-.9,u),k=ramp(t,2.3+j*.03,2.6+j*.03);m.visible=k>0;m.position.set(X,2.75-1.05*(1-Math.pow(2*u-1,2))+sin(now*1.3+j)*.02,s*.72);m.scale.setScalar(k);m.material.emissiveIntensity=1.5*e*(.85+.15*sin(now*3+i))});warm.position.set(0,1.9,1.2);warm.intensity=9*e}}};

/* AI & automation: a board that wires itself. The light follows your cursor; nothing goes out until a person (or Kip) says yes */
SCENES['ai-automation']=K=>{const {root,tall}=K;K.L.sky.intensity=.62;K.L.sun.intensity=1.15;K.L.fill.intensity=.5;
  const I={mail:x=>{x.strokeRect(8,20,84,60);x.beginPath();x.moveTo(8,24);x.lineTo(50,56);x.lineTo(92,24);x.stroke()},sort:x=>{for(const [y,w] of[[24,84],[50,56],[76,30]]){x.beginPath();x.moveTo(8,y);x.lineTo(8+w,y);x.stroke()}},pen:x=>{x.beginPath();x.moveTo(12,88);x.lineTo(18,64);x.lineTo(70,12);x.lineTo(88,30);x.lineTo(36,82);x.closePath();x.stroke()},ok:x=>{x.beginPath();x.moveTo(10,54);x.lineTo(38,82);x.lineTo(90,20);x.stroke()},send:x=>{x.beginPath();x.moveTo(8,48);x.lineTo(92,10);x.lineTo(60,92);x.lineTo(44,58);x.closePath();x.stroke()},list:x=>{x.strokeRect(12,10,76,80);for(const y of[34,52,70]){x.beginPath();x.moveTo(28,y);x.lineTo(72,y);x.stroke()}},chart:x=>{for(const [a,h] of[[18,30],[50,56],[82,78]]){x.beginPath();x.moveTo(a,90);x.lineTo(a,90-h);x.stroke()}}};
  const P=tall?[[-1.78,3.05],[1.78,3.05],[1.78,1.1],[-1.78,1.1],[-1.78,-.85],[1.78,-.85],[1.78,-2.8]]:[[-4.1,2.3],[-.7,2.75],[2.9,2.15],[3.2,-.35],[.1,-.5],[-3.6,-.6],[-2.4,-2.9]];
  const N=[['New message','mail','#1b6aa5'],['Sort it','sort','#145788'],['Draft a reply','pen','#1b6aa5'],['You say yes','ok','#e1531e'],['Send it','send','#145788'],['Log it','list','#1b6aa5'],['Weekly report','chart','#f0a35c']];
  const st=G(root),bd=G(st);const bs=tall?[7.9,8.5]:[12.4,8.2];M(slabG(bs[0],bs[1],.4,.5,.12),'#113350',bd,0,0,-.5);
  for(let i=0;i<(tall?7:11);i++)for(let j=0;j<(tall?7:7);j++){const m=M(puckG(.055,.04,.015,12),'#1b4a70',bd,(i-(tall?3:5))*1.08,(j-3)*(tall?1.14:1.08),-.3);m.rotation.x=PI/2;m.castShadow=false}
  const W=2.55,H=1.02,nd=N.map(([s,ic,c],i)=>{const g=G(bd),w=i===3?2.75:W,h=i===3?1.2:H;M(slabG(w,h,.42,.3,.1),c,g,0,0,.21);M(slabG(.72,.72,.14,.2,.05),'#fbf3e4',g,-w/2+.55,0,.45);
      const d=decal(w,h,.2,paint(660,264*(h/w)/(H/W),(x,cw,ch)=>{x.save();x.translate(94,ch/2-46);x.scale(.92,.92);x.strokeStyle=c==='#f0a35c'?'#b8400f':c;x.lineWidth=13;x.lineCap=x.lineJoin='round';I[ic](x);x.restore();x.fillStyle=c==='#f0a35c'?'#15202b':'#fff';let f=62;x.font=sans(f,700);while(x.measureText(s).width>cw-270)x.font=sans(--f,700);x.textBaseline='middle';x.fillText(s,250,ch/2+3)}),{live:true,fade:true});d.position.z=.53;g.add(d);
      for(const x of[-1,1]){const p=M(ballG(.11),'#fbf3e4',g,x*w/2,0,.2);g['p'+x]=p}return{g,w,h,i}});
  const E=[[0,1],[1,2],[2,3],[3,4],[4,5],[5,6]],on=glow('#ff8a57',.75),off=clay('#0a1f30');
  const ends=(a,b)=>{const [ax,ay]=P[a],[bx,by]=P[b],s=(n,d)=>[P[n][0]+d*nd[n].w/2,P[n][1],.2];let da,db;if(tall&&ax===bx){da=ax>0?1:-1;db=da}else if(abs(ax-bx)<1.7&&!tall){da=bx<ax?-1:1;db=da}else{da=bx>ax?1:-1;db=-da}
    if(!tall&&a===2){da=1;db=1}if(!tall&&a===5){da=-1;db=-1}const A=s(a,da),B=s(b,db);if(da!==db){const g=abs(B[0]-A[0]);if(!tall||g>.4&&da*(B[0]-A[0])>0){const q=g*.36;return[A,[A[0]+da*q,A[1],.24],[B[0]+db*q,B[1],.24],B]}}const q=tall?.62:.85;return[A,[A[0]+da*q,A[1],.24],[(A[0]+B[0])/2+(da+db)*.55,(A[1]+B[1])/2,.3],[B[0]+db*q,B[1],.24],B]};
  const ws=E.map(([a,b],i)=>{const p=ends(a,b),g=wire(p,.05,off,bd),w=wire(p,.075,on,bd);g.castShadow=false;return{g,w,dots:[0,1].map(()=>{const m=M(ballG(.13),glow('#ffe2b8',1.6),bd);m.castShadow=false;return m})}});
  const kp=kip3();kp.scale.setScalar(tall?.74:.92);const kb=G(bd,tall?0:5.05,tall?.2:-2.35,.6);kb.add(kp);const tick=M(puckG(.42,.2,.07),'#2fa36b',bd);tick.rotation.x=PI/2;const tk=decal(.6,.6,.3,paint(100,100,x=>{x.strokeStyle='#fff';x.lineWidth=15;x.lineCap=x.lineJoin='round';x.scale(.7,.7);x.translate(21,21);I.ok(x)}),{live:true,fade:true});bd.add(tk);
  /* Friday: the report */
  const rep=print(2.5,3.2,paint(700,896,(x)=>{x.fillStyle='#145788';x.font=sans(76,800);x.fillText('Weekly report',48,112);x.fillStyle='#566676';x.font=sans(40,600);x.fillText('Example',48,172);[['Messages in',.9],['Answered',.82],['Waiting for you',.16]].forEach(([s,v],i)=>{x.fillStyle='#15202b';x.font=sans(46,700);x.fillText(s,48,290+i*150);x.fillStyle='#ecdfc6';x.beginPath();x.roundRect(48,318+i*150,604,44,22);x.fill();x.fillStyle=i===2?'#e1531e':'#1b6aa5';x.beginPath();x.roundRect(48,318+i*150,604*v,44,22);x.fill()});x.fillStyle='#15202b';x.font=sans(42,600);x.fillText('One thing needs a person.',48,800)}),{c:'#fffaf0',fade:true,em:.5,r:.16});bd.add(rep);
  /* the assistant */
  const as=G(st),AW=tall?5.6:6.4,AH=tall?7.2:7;M(slabG(AW,AH,.4,.5,.12),'#dceaf3',as,0,0,-.3);M(slabG(AW,1.05,.5,.4,.12),'#1b6aa5',as,0,AH/2-.52,-.24);const hd=decal(AW-.5,.8,.1,paint(1200,160,(x)=>{x.fillStyle='#fff';x.font=sans(76,800);x.fillText('Café assistant',40,104);x.font=sans(54,600);x.fillStyle='#cfe3ee';x.fillText('Example',610,102)}),{live:true,fade:true});hd.position.set(0,AH/2-.52,.03);as.add(hd);
  const chat=[[['Are you open on Sunday?'],1],[['Yes, 9 to 3. The kitchen','closes at 2.'],0],[['Can you do a table for 14?'],1],[['That’s a big one. I’ll ask','Maya and get back to you.'],0]];let y=AH/2-1.65;
  const bub=chat.map(([ls,me],i)=>{const w=me?(tall?3.9:4.25):(tall?4.35:4.75),h=ls.length>1?1.34:.88,g=G(as),X=(me?1:-1)*(AW/2-w/2-.32);y-=h/2;g.at=[X,y,.12];y-=h/2+.3;M(slabG(w,h,.26,.34,.09),me?'#e1531e':'#ffffff',g);const d=decal(w,h,.3,paint(960,960*h/w,(x,cw,chh)=>{x.fillStyle=me?'#fff':'#15202b';let f=72;x.font=sans(f,600);while(max(...ls.map(l=>x.measureText(l).width))>cw-120)x.font=sans(--f,600);x.textBaseline='middle';ls.forEach((l,k)=>x.fillText(l,60,chh/2+(k-(ls.length-1)/2)*86+3))}),{live:true,fade:true});d.position.z=.14;g.add(d);return g});
  const AX=tall?0:0,rn=i=>{const v=sin(i*53.3+2)*9999;return v-floor(v)};
  return{shadow:tall?7.5:9,near:1.9,cams:[[-17,-7,0,0,.4,11.2,8],[12,-7,0,0,.3,11.6,8],[-15,-5,.15,-.1,.4,12,7.9],[9,-6,.1,-.4,.5,12.2,8.2],[-9,-3,0,0,.2,8.6,7.6]],tallCams:[[-14,-6,0,-.1,.3,8.2,9.6],[12,-6,0,-.1,.3,8.2,9.5],[-10,-5,0,.05,.4,7.9,9.3],[9,-5,0,-.2,.4,8.1,9.5],[-8,-3,0,-.1,.2,6.3,8.7]],
    update(t,now){K.L.hand.intensity=25;const z=ramp(t,3.12,3.86);bd.position.set(lerp(0,tall?-9:-15,z),0,lerp(0,-3,z));bd.rotation.y=.5*z;bd.visible=z<1;as.visible=t>3.1;place(as,[tall?9:15,0,-3,0,-.6,0],[AX,0,0,0,0,0],z);
      nd.forEach((n,i)=>{const k=spring(t,.04+i*.05,.42+i*.05),[x,y]=P[i],f=1-k;n.g.position.set(x*(1+f*.12)+f*(rn(i)-.5)*1.6,y*(1+f*.1)+f*(rn(i+20)-.5)*1.4+f*sin(now*.9+i*1.7)*.16,f*(.7+rn(i+9)*1.6));n.g.rotation.set(f*(rn(i+3)-.5)*.9,f*(rn(i+5)-.5)*1.1,f*(rn(i+7)-.5)*.7);if(i===6){n.g.position.z+=.3*ramp(t,2.3,2.7)}});
      /* the first wires go in, stop at the person, and carry on after a yes */
      ws.forEach((w,i)=>{const a=i<3?.3+i*.2:2.12+(i-3)*.17,p=ramp(t,a,a+.24);w.g.grow(ramp(t,.18+i*.05,.5+i*.05));w.w.grow(p);w.dots.forEach((d,k)=>{const r=((now*.42+k*.5+i*.21)%1);d.visible=p>.98;if(d.visible){w.w.curve.getPointAt(r,d.position);d.scale.setScalar(.45+.55*sin(r*PI))}})});
      const y3=spring(t,1.98,2.24),[tx,ty]=P[3];tick.visible=tk.visible=t>1.96;tick.scale.setScalar(max(.001,y3));tk.scale.setScalar(max(.001,y3));{const q=tall?-1.2:1.2;tick.position.set(tx+q,ty+.62,.42);tk.position.set(tx+q,ty+.62,.64)}
      const kk=spring(t,1.3,1.8);kb.visible=t>1.28;kb.scale.setScalar(max(.001,kk));kp.rotation.y=tall?-.1:-.45;kp.head.rotation.y=sin(now*.7)*.12-.1;const yes=ramp(t,1.72,1.98);kp.armL.rotation.z=lerp(-.35,-2.5,yes);kp.armR.rotation.z=.35;kp.position.y=abs(sin(clamp((t-1.98)/.3)*PI))*.35;
      const r=spring(t,2.66,3);rep.visible=t>2.64&&z<1;place(rep,[P[6][0],P[6][1],.4,-.6,0,.3,.05],[tall?-1.45:1.15,tall?-2.95:-2.75,1.5,.02,.1,-.04,tall?.84:.95],r);
      bub.forEach((b,i)=>{const k=spring(t,3.66+i*.08,3.84+i*.055);b.visible=t>3.6;b.position.set(b.at[0],b.at[1]-(1-k)*.5,b.at[2]);b.scale.setScalar(max(.001,k))})}}};
