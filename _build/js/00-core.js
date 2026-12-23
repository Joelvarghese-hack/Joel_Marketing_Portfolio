/* Joel Varghese portfolio: shared motion + interaction core (vanilla, no framework) */
(function(){
'use strict';
const W=window, D=document, H=D.documentElement;
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const lerp=(a,b,t)=>a+(b-a)*t;
const ramp=(x,a,b)=>clamp((x-a)/(b-a),0,1);
const io=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;      // cubic in-out
const oc=t=>1-Math.pow(1-t,3);                          // cubic out
const ss=t=>t*t*(3-2*t);                                // smoothstep
/* the visitor's scrolling always drives the scenes; a device set to less motion only loses the things that move by themselves */
const osCalm=W.matchMedia('(prefers-reduced-motion: reduce)').matches;let mPref=null;try{mPref=localStorage.getItem('jv-motion')}catch(e){}
const reduce=mPref==='off',calm=reduce||osCalm;
const fine=W.matchMedia('(hover:hover) and (pointer:fine)').matches;
if(reduce) H.classList.add('no-motion');if(calm) H.classList.add('calm');
const $=(s,r=D)=>r.querySelector(s), $$=(s,r=D)=>Array.from(r.querySelectorAll(s));
const store={get(k){try{return sessionStorage.getItem(k)}catch(e){return null}},set(k,v){try{sessionStorage.setItem(k,v)}catch(e){}}};

/* critically damped spring follower (used by scroll scenes) */
class Smooth{constructor(w=12){this.w=w;this.x=-1;this.v=0}
  step(e,t){if(this.x<0||Math.abs(e-this.x)>.25){this.x=e;this.v=0;return this.x}
    const a=this.w,r=Math.exp(-a*t),s=this.x-e,l=e+(s+(this.v+a*s)*t)*r;
    this.v=(this.v-a*(this.v+a*s)*t)*r;this.x=(Math.abs(l-e)<1e-5&&Math.abs(this.v)<1e-4)?e:l;return this.x}}

/* video scrubber: plays forward at a matched rate for small gaps, seeks frame-quantised otherwise */
class Scrub{
  constructor(v,o){this.v=v;this.fps=o.fps;this.lo=o.lo;this.hi=o.hi;this.rate=o.rate;this.dur=0;this.pend=-1;this.last=-1;this.playing=false;this.block=0;
    v.muted=true;v.playsInline=true;
    const md=()=>{this.dur=v.duration||0};v.addEventListener('loadedmetadata',md);if(v.readyState>=1)md();
    v.addEventListener('seeked',()=>{if(this.pend>=0){const p=this.pend;this.pend=-1;this.seek(p)}});
    v.addEventListener('ended',()=>{this.playing=false})}
  seek(t){const v=this.v;if(v.seeking){this.pend=t;return}this.pend=-1;if(Math.abs(v.currentTime-t)>.004)v.currentTime=t}
  pause(){const v=this.v;if(!v.paused)v.pause();this.playing=false}
  set(t,vel=0){const v=this.v;if(!this.dur)return;t=clamp(t,0,this.dur-.03);const a=t-v.currentTime,now=performance.now();
    if(now>=this.block&&!v.seeking&&a>this.lo&&a<this.hi){const r=this.rate(a,vel);if(Math.abs(v.playbackRate-r)>.04)v.playbackRate=r;this.last=-1;
      if(v.paused&&!this.playing){this.playing=true;v.play().catch(()=>{this.playing=false;this.block=now+4000})}return}
    if(Math.abs(a)<=this.lo){if(this.playing||!v.paused)this.pause();return}
    this.pause();const f=Math.max(0,Math.floor(this.fps*t));if(f!==this.last){this.last=f;this.seek(Math.min(this.dur-.03,(f+.5)/this.fps))}}
}

/* lazy media: load after first interaction or when idle */
const mediaQ=[];let mediaGo=false;
function whenMedia(fn){if(mediaGo)fn();else mediaQ.push(fn)}
function goMedia(){if(mediaGo)return;mediaGo=true;mediaQ.splice(0).forEach(f=>{try{f()}catch(e){}})}
['wheel','touchstart','keydown','pointerdown','scroll'].forEach(e=>W.addEventListener(e,goMedia,{once:true,passive:true}));
(W.requestIdleCallback||((f)=>setTimeout(f,1200)))(()=>setTimeout(goMedia,600),{timeout:1800});
/* scroll-scrubbed videos load as blobs, so seeking works even on hosts that ignore range requests */
const blobs=new Map();
function blobOf(u){let p=blobs.get(u);if(!p){p=fetch(u).then(r=>{if(!r.ok)throw Error(r.status);return r.blob()}).then(b=>URL.createObjectURL(b));blobs.set(u,p)}return p}
function pickSrc(v){for(const s of $$('source[data-src]',v)){if(s.media&&!W.matchMedia(s.media).matches)continue;if(s.type&&!v.canPlayType(s.type))continue;return s.dataset.src}return null}
function plainLoad(v){$$('source[data-src]',v).forEach(s=>{s.src=s.dataset.src;s.removeAttribute('data-src')});v.load()}
function loadVideo(v){if(!v)return;if(v.preload!=='auto')v.preload='auto';
  if(v.dataset.ld||!(v.readyState===0&&v.networkState!==v.NETWORK_LOADING))return;v.dataset.ld='1';
  const u=v.matches('[data-hx],[data-rd],[data-sc]')&&W.fetch&&W.URL&&URL.createObjectURL?pickSrc(v):null;
  if(!u){plainLoad(v);return}
  blobOf(u).then(b=>{$$('source',v).forEach(s=>s.remove());v.src=b}).catch(()=>plainLoad(v))}

/* scroll films: the frames are packed in two small script files (every fourth frame first, then the rest) and drawn on a canvas.
   Nothing streams or seeks, so a film can't freeze on a slow host, a phone in low-power mode or a page that blocks video. */
const films={};W.JVF=(k,idx,arr)=>{const f=films[k];if(f)f.put(idx,arr)};
function film(base,n,ready,parts='ab'){if(films[base]){films[base].cb.push(ready);if(films[base].got)setTimeout(ready,0);return films[base]}
  const fr=new Array(n),f=films[base]={n,got:0,cb:[ready],put(idx,arr){idx.forEach((i,j)=>{const im=new Image();im.onload=()=>{fr[i]=im;f.got++;if(f.got===1||f.got%6===0||f.got===n)f.cb.forEach(c=>c())};im.src='data:image/webp;base64,'+arr[j]})},
    draw(cx,x){let a=Math.floor(x),b=a+1;while(a>=0&&!fr[a])a--;while(b<n&&!fr[b])b++;const A=fr[a],B=fr[b],w=cx.canvas.width,h=cx.canvas.height;if(!A&&!B)return;
      cx.globalAlpha=1;cx.drawImage(A||B,0,0,w,h);if(A&&B){const t=(x-a)/(b-a);if(b-a===1){if(t>.5)cx.drawImage(B,0,0,w,h)}else if(t>.02){cx.globalAlpha=t;cx.drawImage(B,0,0,w,h);cx.globalAlpha=1}}}};
  const add=k=>{if(k>=parts.length)return;const e=D.createElement('script');e.src=base+'.'+parts[k]+'.js';e.async=true;e.onload=e.onerror=()=>add(k+1);D.head.appendChild(e)};
  f.img=i=>fr[i];add(0);return f}

/* smooth scroll */
let lenis=null;
function initLenis(){if(calm||!W.Lenis)return;lenis=new W.Lenis({lerp:.1,smoothWheel:true,wheelMultiplier:1});W.__lenis=lenis;
  const raf=t=>{lenis.raf(t);requestAnimationFrame(raf)};requestAnimationFrame(raf)}
function scrollToY(y,immediate){if(lenis)lenis.scrollTo(y,immediate?{immediate:true,force:true}:{duration:.9,easing:e=>1-Math.pow(1-e,3)});else W.scrollTo({top:y,behavior:immediate||reduce?'auto':'smooth'})}

/* reveals + split words */
function splitWords(el){if(el.dataset.done)return;el.dataset.done='1';let i=0;
  const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=D.createDocumentFragment();(c.textContent||'').split(/(\s+)/).forEach(p=>{if(/^\s+$/.test(p))f.appendChild(D.createTextNode(' '));else if(p){const w=D.createElement('span');w.className='w-wrap';const s=D.createElement('span');s.className='w-word';s.style.setProperty('--wi',i++);s.textContent=p;w.appendChild(s);f.appendChild(w)}});n.replaceChild(f,c)}else if(c.nodeType===1&&!c.classList.contains('w-wrap')){if(c.tagName==='EM'||c.tagName==='B'){const w=D.createElement('span');w.className='w-wrap';const s=D.createElement('span');s.className='w-word';s.style.setProperty('--wi',i++);c.parentNode.replaceChild(w,c);s.appendChild(c);w.appendChild(s)}else walk(c)}})};
  walk(el)}
function initReveal(){
  $$('[data-split]').forEach(splitWords);
  if(reduce||!('IntersectionObserver' in W)){$$('[data-rv],.wk-c,.nt-t').forEach(e=>e.classList.add('in'));$$('[data-split]').forEach(e=>e.classList.add('split-in'));return}
  const ob=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const t=e.target;t.classList.add(t.hasAttribute('data-split')?'split-in':'in');ob.unobserve(t)}}),{rootMargin:'0px 0px -12% 0px'});
  $$('[data-rv],[data-split]').forEach(e=>ob.observe(e));
  const ob2=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');ob2.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
  $$('.wk-c,.nt-t').forEach((e,i)=>{e.style.setProperty('--d',((Array.from(e.parentNode.children).indexOf(e))%4*.09)+'s');ob2.observe(e)});
}

/* nav colour follows whatever dark/light scene is under it */
let themed=[];
function navTheme(){const nav=$('.nav');if(!nav)return;const y=40;let dark=false;
  for(const s of themed){const r=s.getBoundingClientRect();if(r.top<=y&&r.bottom>y){dark=s.getAttribute('data-theme')==='dark';}}
  nav.classList.toggle('on-dark',dark)}
function initNav(){themed=$$('[data-theme]');let tick=false;const nv=$('.nav');const f=()=>{tick=false;navTheme();if(nv)nv.classList.toggle('scrolled',scrollY>30)};
  W.addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(f)}},{passive:true});
  W.__navTheme=navTheme;f();setInterval(navTheme,400)}

/* magnetic buttons: lean toward the cursor, label leans further, a little wiggle when you come close */
function initMagnetic(){if(!fine||reduce)return;const els=$$('[data-mag]');if(!els.length)return;
  const st=els.map(el=>({el,lbl:$('.lbl',el)||el.firstElementChild,x:0,y:0,lx:0,ly:0,tx:0,ty:0,tlx:0,tly:0,near:false,wig:-9,p:0,tp:0}));
  let px=-1e4,py=-1e4,run=false;
  W.addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;px=e.clientX;py=e.clientY;if(!run){run=true;requestAnimationFrame(loop)}},{passive:true});
  function loop(t){let busy=false;
    for(const s of st){const r=s.el.getBoundingClientRect();if(r.width===0){continue}
      const cx=r.left+r.width/2,cy=r.top+r.height/2,dx=px-cx,dy=py-cy,R=Math.max(r.width,r.height)*.7+56,d=Math.hypot(dx,dy);
      const f=d<R?Math.pow(1-d/R,1.2):0;const str=+s.el.dataset.mag||.32;
      s.tx=dx*str*f;s.ty=dy*str*f;s.tlx=dx*str*1.45*f;s.tly=dy*str*1.45*f;s.tp=f;
      if(f>0&&!s.near){s.near=true;s.wig=t}else if(f===0)s.near=false;
      s.x+=(s.tx-s.x)*.18;s.y+=(s.ty-s.y)*.18;s.lx+=(s.tlx-s.lx)*.16;s.ly+=(s.tly-s.ly)*.16;s.p+=(s.tp-s.p)*.15;
      const wt=(t-s.wig)/1000,rot=wt>=0&&wt<.9?6*Math.exp(-wt*5.5)*Math.sin(wt*30):0;
      s.el.style.transform=`translate3d(${s.x.toFixed(2)}px,${s.y.toFixed(2)}px,0) rotate(${rot.toFixed(2)}deg)`;
      if(s.lbl&&s.lbl!==s.el)s.lbl.style.transform=`translate3d(${(s.lx-s.x).toFixed(2)}px,${(s.ly-s.y).toFixed(2)}px,0)`;
      s.el.style.setProperty('--p',s.p.toFixed(3));
      if(Math.abs(s.tx-s.x)+Math.abs(s.ty-s.y)+Math.abs(s.tlx-s.lx)>.05||Math.abs(rot)>.01||Math.abs(s.tp-s.p)>.002)busy=true}
    if(busy)requestAnimationFrame(loop);else run=false}
}

/* gliding pill: the front edge leads, the back edge catches up */
function glider(group,sel,attr){const btns=$$(sel,group);if(!btns.length)return null;let g=$('.glide',group);if(!g){g=D.createElement('i');g.className='glide';group.prepend(g)}
  let L=0,R=0,TL=0,TR=0,run=false,dir=1,vl=0,vr=0;const set=()=>{g.style.transform=`translate3d(${L.toFixed(2)}px,0,0)`;g.style.width=Math.max(0,R-L).toFixed(2)+'px'};
  function to(b,instant){if(!b){g.classList.remove('on');return}const gr=group.getBoundingClientRect(),r=b.getBoundingClientRect();
    const nl=r.left-gr.left,nr=r.right-gr.left;g.style.top=(r.top-gr.top)+'px';g.style.height=r.height+'px';g.style.bottom='auto';
    dir=nl>TL?1:-1;TL=nl;TR=nr;g.classList.add('on');if(instant||reduce){L=TL;R=TR;vl=vr=0;set();return}if(!run){run=true;requestAnimationFrame(step)}}
  function step(){const kf=.30,ks=.13;const kl=dir>0?ks:kf,kr=dir>0?kf:ks;L+=(TL-L)*kl;R+=(TR-R)*kr;set();
    if(Math.abs(TL-L)+Math.abs(TR-R)>.3)requestAnimationFrame(step);else{L=TL;R=TR;set();run=false}}
  const cur=()=>btns.find(b=>b.getAttribute(attr)==='true');
  W.addEventListener('resize',()=>to(cur(),true));
  setTimeout(()=>to(cur(),true),60);
  return {to,btns}
}

/* origin-aware mega menu */
function initMenu(){const mm=$('.mm');if(!mm)return;let open=false,from=null,anim=null;
  const setO=b=>{const r=b.getBoundingClientRect();mm.style.setProperty('--ox',(r.left+r.width/2)+'px');mm.style.setProperty('--oy',(r.top+r.height/2)+'px')};
  const R=()=>Math.hypot(Math.max(innerWidth,innerHeight),Math.max(innerWidth,innerHeight))*1.1;
  function show(b){if(open)return;open=true;from=b;setO(b);D.body.classList.add('menu-open');mm.classList.add('open');mm.setAttribute('aria-hidden','false');$$('[data-menu]').forEach(x=>x.setAttribute('aria-expanded','true'));
    if(lenis)lenis.stop();anim&&anim.cancel();
    const ox=mm.style.getPropertyValue('--ox'),oy=mm.style.getPropertyValue('--oy');
    anim=mm.animate([{clipPath:`circle(0px at ${ox} ${oy})`},{clipPath:`circle(${R()}px at ${ox} ${oy})`}],{duration:reduce?1:760,easing:'cubic-bezier(.16,1,.3,1)',fill:'forwards'});
    /* Kip says hello for as long as the menu is open: a long wave first, then a short one now and then */
    const k=$('.mm-kip [data-kip]',mm);if(k){k.classList.add('hello');clearTimeout(k._hi);const hi=ms=>{if(!open)return;if(!k.classList.contains('busy'))kipWave(k,ms);k._hi=setTimeout(()=>hi(2500),ms+2600)};k._hi=setTimeout(()=>hi(5000),420)}
    setTimeout(()=>{const f=$('.mm-link',mm);f&&f.focus({preventScroll:true})},300)}
  function hide(){if(!open)return;open=false;const kp=$('.mm-kip [data-kip]',mm);if(kp){clearTimeout(kp._hi);setTimeout(()=>{if(!open)kp.classList.remove('hello','wave','happy')},560)}const b=from&&from.isConnected&&from.getBoundingClientRect().width?from:$('.nav [data-menu]');if(b)setO(b);
    const ox=mm.style.getPropertyValue('--ox'),oy=mm.style.getPropertyValue('--oy');anim&&anim.cancel();
    anim=mm.animate([{clipPath:`circle(${R()}px at ${ox} ${oy})`},{clipPath:`circle(0px at ${ox} ${oy})`}],{duration:reduce?1:560,easing:'cubic-bezier(.7,0,.2,1)',fill:'forwards'});
    D.body.classList.remove('menu-open');$$('[data-menu]').forEach(x=>x.setAttribute('aria-expanded','false'));
    anim.onfinish=()=>{if(!open){mm.classList.remove('open');mm.setAttribute('aria-hidden','true')}};if(lenis)lenis.start();b&&b.focus({preventScroll:true})}
  $$('[data-menu]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();open?hide():show(b)}));
  $$('a',mm).forEach(a=>a.addEventListener('click',()=>{if(a.getAttribute('href')&&a.getAttribute('href').startsWith('#'))hide()}));
  D.addEventListener('keydown',e=>{if(e.key==='Escape'&&open)hide()});
  W.__menu={show,hide,isOpen:()=>open};
}

/* start-a-project modal: opens from the button you clicked; send button becomes a progress bar */
function initModal(){const md=$('.md');if(!md)return;const box=$('.md-box',md),form=$('form',md),vid=$('video',md);let last=null;
  function show(b){last=b;if(W.__menu&&W.__menu.isOpen())W.__menu.hide();
    if(b){const r=b.getBoundingClientRect();const bw=Math.min(1080,innerWidth-32),bx=(innerWidth-bw)/2;box.style.setProperty('--mox',clamp(r.left+r.width/2-bx,0,bw)+'px');box.style.setProperty('--moy',(r.top<innerHeight/2?'0%':'100%'))}
    md.classList.remove('sent');md.classList.add('open');md.setAttribute('aria-hidden','false');H.classList.add('md-open');if(lenis)lenis.stop();
    if(vid){loadVideo(vid);vid.play().catch(()=>{})}setTimeout(()=>{const i=$('input',md);i&&i.focus({preventScroll:true})},380)}
  function hide(){md.classList.remove('open');md.setAttribute('aria-hidden','true');H.classList.remove('md-open');if(lenis)lenis.start();vid&&vid.pause();last&&last.focus&&last.focus({preventScroll:true})}
  D.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href="#start"],[data-start]');if(a){e.preventDefault();show(a)}});
  $$('.md-veil,.md-x',md).forEach(x=>x.addEventListener('click',hide));
  D.addEventListener('keydown',e=>{if(e.key==='Escape'&&md.classList.contains('open'))hide()});
  if(form)form.addEventListener('submit',e=>{e.preventDefault();const fd=new FormData(form),btn=$('button[type=submit]',form);
    const name=String(fd.get('name')||'').trim(),mail=String(fd.get('email')||'').trim(),msg=String(fd.get('message')||'').trim();
    const subj=encodeURIComponent('Hello from '+(name||'your portfolio')),body=encodeURIComponent((msg||'Hi Joel,')+'\n\n'+name+'\n'+mail);
    progress(btn,1100,()=>{W.location.href='mailto:'+form.dataset.to+'?subject='+subj+'&body='+body;md.classList.add('sent')})});
  W.__modal={show,hide};
}
function progress(btn,ms,done){if(!btn||btn.classList.contains('prog'))return;const lbl=$('.lbl',btn)||btn,old=lbl.textContent;let bar=$('.bar',btn);if(!bar){bar=D.createElement('i');bar.className='bar';btn.appendChild(bar)}
  btn.classList.add('prog');lbl.textContent=btn.dataset.busy||'Working…';const t0=performance.now();
  const f=t=>{const p=clamp((t-t0)/ms,0,1);btn.style.setProperty('--p',oc(p).toFixed(3));if(p<1)requestAnimationFrame(f);else{done&&done();lbl.textContent=btn.dataset.done||'Done ✳';
    setTimeout(()=>{bar.animate([{opacity:1},{opacity:0}],{duration:400,fill:'forwards'}).onfinish=()=>{btn.style.setProperty('--p',0);bar.getAnimations().forEach(a=>a.cancel());btn.classList.remove('prog');lbl.textContent=old}},1800)}};requestAnimationFrame(f)}
W.__progress=progress;

/* FAQ: smooth open/close */
function initFaq(){$$('.fq-q').forEach(d=>{const s=$('summary',d),a=$('.fq-a',d);if(!s||!a)return;
  s.addEventListener('click',e=>{e.preventDefault();if(reduce){d.open=!d.open;return}a.getAnimations().forEach(x=>x.cancel());
    if(!d.open){d.open=true;const h=a.scrollHeight;a.animate([{height:'0px',opacity:0},{height:h+'px',opacity:1}],{duration:480,easing:'cubic-bezier(.2,.7,.2,1)'})}
    else{d.classList.add('closing');const h=a.scrollHeight;const an=a.animate([{height:h+'px',opacity:1},{height:'0px',opacity:0}],{duration:380,easing:'cubic-bezier(.4,0,.2,1)'});an.onfinish=()=>{d.open=false;d.classList.remove('closing')}}})})}

/* footer: Kip says thanks and waves when the footer comes into view; animations pause while it is off screen */
function initFooter(){const ft=$('.ft');if(!ft)return;const k=$('.ft-kip [data-kip]',ft);let waved=false;
  new IntersectionObserver(([e])=>{ft.classList.toggle('off',!e.isIntersecting);if(e.isIntersecting){ft.classList.add('seen');if(k&&!waved){waved=true;setTimeout(()=>kipWave(k),900)}}},{rootMargin:'0px 0px -15% 0px'}).observe(ft)}

/* Kip: eyes follow the pointer, happy eyes and a wave on hover, a little boing on tap */
function kipWave(k,ms=1900){if(!k||reduce||!k.classList.contains('kip')||k.classList.contains('busy'))return;k.classList.remove('wave');void k.offsetWidth;k.classList.add('wave','happy');clearTimeout(k._wt);k._wt=setTimeout(()=>{if(!k.matches(':hover'))k.classList.remove('wave','happy');else k.classList.remove('wave')},ms)}
function initKip(){const bots=$$('[data-kip]');if(!bots.length)return;let mx=innerWidth/2,my=innerHeight*.4,raf=0;
  const upd=()=>{raf=0;for(const b of bots){const scr=$$('.kip-scr',b).find(x=>getComputedStyle(x).opacity!=='0')||$('.kip-scr',b);if(!scr)continue;const r=scr.getBoundingClientRect();
      if(!r.width||r.bottom<-50||r.top>innerHeight+50)continue;const dx=(mx-(r.left+r.width/2))/Math.max(260,innerWidth*.42),dy=(my-(r.top+r.height/2))/Math.max(220,innerHeight*.42);
      b.style.setProperty('--ex',clamp(dx,-1,1).toFixed(3));b.style.setProperty('--ey',clamp(dy,-1,1).toFixed(3))}};
  if(fine)addEventListener('pointermove',e=>{mx=e.clientX;my=e.clientY;if(!raf)raf=requestAnimationFrame(upd)},{passive:true});
  addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(upd)},{passive:true});
  /* Kip's own gestures (spin, smile, tip over) live in 55-kip.js; the desk scene on the contact page just smiles */
  bots.forEach(b=>{const isKip=b.classList.contains('kip');
    b.addEventListener('pointerenter',e=>{if(e.pointerType!=='mouse')return;if(isKip)kipWave(b,1400);else b.classList.add('happy')});
    b.addEventListener('pointerleave',()=>{if(!b.classList.contains('wave'))b.classList.remove('happy')});
    if(!isKip)b.addEventListener('click',()=>{b.classList.add('happy');if(!fine){clearTimeout(b._ht);b._ht=setTimeout(()=>b.classList.remove('happy'),1600)}})});
  upd()}

/* scroll pill: nudges you down, then offers the way back up once you are past halfway */
function initScrollPill(){const b=$('[data-scrl]');if(!b)return;let up=false,tick=false;
  const f=()=>{tick=false;const max=D.documentElement.scrollHeight-innerHeight,u=max>0&&scrollY>max*.5;
    if(u!==up){up=u;b.classList.toggle('up',up);b.setAttribute('aria-label',up?'Back to the top':'Scroll down')}};
  addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(f)}},{passive:true});
  onReady(()=>setTimeout(()=>b.classList.add('on'),700));
  b.addEventListener('click',()=>{if(up)scrollToY(0);else scrollToY(scrollY+innerHeight*.85)});f()}



/* skeleton handoff: the shimmer sweep itself uncovers the image */
function initSkeleton(){$$('.sk img').forEach(img=>{const wrap=img.closest('.sk');const go=()=>{if(wrap.classList.contains('ok'))return;if(reduce){wrap.classList.add('ok');return}wrap.classList.add('rv');const t0=performance.now();
    const f=t=>{const p=clamp((t-t0)/900,0,1),e=io(p);wrap.style.setProperty('--rv',(e*120-10).toFixed(2)+'%');if(p<1)requestAnimationFrame(f);else wrap.classList.add('ok')};requestAnimationFrame(f)};
  if(img.complete&&img.naturalWidth)setTimeout(go,120);else img.addEventListener('load',go,{once:true})})}

/* intro: a roller blind with the compass on it. The needle hunts for north, spins up, then the blind rolls away
   and the compass rolls into the "o" of the nav wordmark. About 3 s on the first page of a visit, under 1 s after that. */
function onReady(f){if(W.__ready)f();else W.addEventListener('jv:ready',f,{once:true})}
function loader(){const ld=$('.ld');
  const done=a=>{if(ld)ld.remove();H.classList.remove('ld-on','ld-quick');store.set('jv:ld','1');if(lenis)lenis.start();startNeedle(a||0);
    W.__ready=true;W.dispatchEvent(new Event('jv:ready'))};
  if(!ld||!H.classList.contains('ld-on')){done(0);return}
  const quick=H.classList.contains('ld-quick'),blind=$('.ld-blind',ld),bar=$('.ld-bar',ld),lc=$('.ld-c',ld),cn=$('.cn',lc),cd=$('.cd',lc),hi=$('.hi',lc),
    cap=$('.ld-cap',ld),skip=$('.ld-skip',ld),navr=$('.nav .nav-r'),wmo=$('.nav .brand .wm-o .cmp');
  if(!wmo||!cn){done(0);return}
  if(lenis)lenis.stop();
  const stop=e=>e.preventDefault();blind.addEventListener('wheel',stop,{passive:false});blind.addEventListener('touchmove',stop,{passive:false});
  const T=quick?{hunt0:0,spin0:0,roll0:.08,dock:.8}:{hunt0:.25,spin0:1.5,roll0:2.1,dock:2.95};
  // the hunt is precomputed from a fixed seed, so it looks the same on every visit
  const rnd=x=>{const v=Math.sin(x*127.1)*43758.5453;return v-Math.floor(v)},dt=1/240,trace=[];
  if(!quick){let ang=0,vel=0,tgt=0,nxt=T.hunt0,k=0;for(let t=0;t<=T.spin0+1e-9;t+=dt){if(t>=nxt){k++;const span=k<3?75:k<5?48:28;tgt=(rnd(k+3)*2-1)*span+(k%2?22:-16);nxt=t+.15+rnd(k+11)*.17}
    if(t<T.hunt0){trace.push(0);continue}const f=950*(tgt-ang)-15*vel;vel+=f*dt;ang+=vel*dt;trace.push(ang+Math.sin(t*90)*1.3)}}
  const hEnd=quick?0:trace[trace.length-1],SP=quick?820:1500;
  const needle=t=>{if(t<=T.spin0)return quick?0:trace[Math.min(trace.length-1,Math.round(t/dt))];const u=t-T.spin0,D=T.roll0-T.spin0;
    return u<=D?hEnd+(D>0?u*u/D*.5*SP:0):hEnd+.5*SP*D+SP*(u-D)};
  let t0=performance.now(),fin=false;
  skip&&skip.addEventListener('click',()=>{const t=(performance.now()-t0)/1000;if(t<T.roll0)t0-=(T.roll0-t)*1000});
  function frame(now){if(fin)return;const t=(now-t0)/1000,Wd=innerWidth,Hd=innerHeight,nb=wmo.getBoundingClientRect(),
      ncx=nb.left+nb.width/2,ncy=nb.top+nb.height/2,big=Math.max(120,Math.min(Wd,Hd)*.25),p=io(ramp(t,T.roll0,T.dock));
    let cx=Wd/2,cy=Hd*.47,sc=1,rot=0;
    if(t>=T.roll0){cx=lerp(Wd/2,ncx,p);cy=lerp(Hd*.47,ncy,p)-Math.sin(Math.PI*p)*Hd*.06;sc=lerp(1,nb.width/big,p);rot=-Math.hypot(ncx-Wd/2,ncy-Hd*.47)*p/(big/2)*57.3*.55}
    const nA=needle(t);
    lc.style.width=lc.style.height=big+'px';
    lc.style.transform=`translate3d(${(cx-big/2).toFixed(2)}px,${(cy-big/2).toFixed(2)}px,0) rotate(${rot.toFixed(2)}deg) scale(${sc.toFixed(4)})`;
    lc.style.opacity=quick?1:ramp(t,0,.25);
    cn.style.transform=`rotate(${(nA-rot).toFixed(2)}deg)`;
    const det=ramp(sc,.22,.55);if(cd)cd.style.opacity=det;if(hi)hi.style.opacity=det;
    const y=Hd*(1-io(ramp(t,T.roll0+.05,T.dock+.05)));
    blind.style.clipPath=`inset(0 0 ${(Hd-y).toFixed(1)}px 0)`;
    bar.style.display=t<T.roll0||t>=T.dock+.06?'none':'block';bar.style.transform=`translate3d(0,${(y-bar.offsetHeight).toFixed(1)}px,0)`;
    if(navr)navr.style.opacity=ramp(t,T.roll0+.3,T.dock);
    if(cap)cap.style.opacity=t<T.spin0?ramp(t,.35,.7):1-ramp(t,T.spin0,T.spin0+.3);
    if(skip)skip.style.opacity=1-ramp(t,T.roll0,T.roll0+.3);
    if(t>=T.dock+.06){fin=true;if(navr)navr.style.opacity='';done(nA);return}
    requestAnimationFrame(frame)}
  requestAnimationFrame(frame)}

/* the nav compass: after the intro its needle points at your cursor, with a little wobble; on touch screens it settles on north */
function startNeedle(a0){const g=$('.nav .brand .cn');if(!g)return;let a=((a0%360)+360)%360,v=0,last=0,run=false,px=null,py=null;
  const svg=g.ownerSVGElement,set=()=>{g.style.transform=`rotate(${a.toFixed(2)}deg)`};
  const aim=()=>{if(px==null||reduce)return 0;const r=svg.getBoundingClientRect();return Math.atan2(px-(r.left+r.width/2),-(py-(r.top+r.height/2)))*57.2958};
  function step(now){const h=Math.min(.05,(now-last)/1000);last=now;const d=((aim()-a+540)%360)-180;v+=(d*170-v*13)*h;a+=v*h;set();
    if(Math.abs(d)>.05||Math.abs(v)>.05)requestAnimationFrame(step);else run=false}
  const kick=()=>{if(!run){run=true;last=performance.now();requestAnimationFrame(step)}};
  if(fine)W.addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;px=e.clientX;py=e.clientY;kick()},{passive:true});
  W.addEventListener('scroll',()=>{if(px!=null)kick()},{passive:true});
  set();if(reduce){a=0;set()}else kick()}

/* expose helpers to the scene scripts */
W.JV={clamp,lerp,ramp,io,oc,ss,reduce,calm,osCalm,film,fine,$,$$,Smooth,Scrub,whenMedia,loadVideo,scrollToY,glider,progress,store,onReady,kipWave,get lenis(){return lenis}};

function boot(){initLenis();initReveal();initNav();initMagnetic();initMenu();initModal();initFaq();initFooter();initKip();initScrollPill();initSkeleton();loader();
  $$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
  const run=f=>{try{f(W.JV)}catch(e){console.error(e)}};
  (W.__scenes||[]).forEach(run);W.__scenes={push:run}}
/* site.js is deferred and the scene files are appended after this one, so start on DOMContentLoaded
   (it fires only after every deferred script has run); 'load' is a fallback, the flag stops a double start */
let booted=false;const start=()=>{if(booted)return;booted=true;boot()};
if(D.readyState==='complete')setTimeout(start,0);else{D.addEventListener('DOMContentLoaded',start,{once:true});W.addEventListener('load',start,{once:true})}
})();
