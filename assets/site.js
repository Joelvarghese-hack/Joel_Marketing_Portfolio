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

/* One scroll, one stop. A scene registers the page positions where it rests; a wheel or trackpad gesture then moves to the next one
   and no further, however hard it is pushed. Phones get the same from the browser's own snapping. Scrollbar, keyboard and tabs still work. */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const W=window,D=document,H=D.documentElement,{clamp}=JV,S=[];
  let endT=0,last=-1e4,prev=0,raf=0;
  const soft=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
  function go(y,ms){const now=performance.now();endT=now+ms;H.classList.remove('snap');const L=JV.lenis;
    if(L){L.scrollTo(y,{duration:ms/1000,easing:soft,lock:true,force:true});return}
    const a=W.scrollY;cancelAnimationFrame(raf);const f=t=>{const p=clamp((t-now)/ms,0,1);W.scrollTo({top:a+(y-a)*soft(p),behavior:'instant'});if(p<1)raf=requestAnimationFrame(f)};raf=requestAnimationFrame(f)}
  function next(dir,push,fresh){       /* returns true when the scene takes the gesture */
    const y=W.scrollY,L=JV.lenis,tgt=L?L.targetScroll:y;
    for(const s of S){const v=s.stops();if(!v.length)continue;const a=v[0],b=v[v.length-1];
      if(y>=a-2&&y<=b+2){let i=-1;if(dir>0)i=v.findIndex(q=>q>y+6);else for(let k=v.length-1;k>=0;k--)if(v[k]<y-6){i=k;break}
        if(i<0)return !fresh;if(fresh)go(v[i],s.ms(i,dir));return true}
      if((dir>0&&y<a&&Math.max(tgt,y)+push>=a-2)||(dir<0&&y>b&&Math.min(tgt,y)+push<=b+2)){const q=dir>0?a:b;go(q,clamp(Math.abs(q-y)*1.3,300,900));return true}}
    return false}
  const busy=()=>D.body.classList.contains('menu-open')||H.classList.contains('md-open')||H.classList.contains('ld-on');
  W.addEventListener('wheel',e=>{if(!S.length||e.ctrlKey||busy()||!e.deltaY||Math.abs(e.deltaX)>Math.abs(e.deltaY))return;
    const dy=e.deltaY*(e.deltaMode===1?32:e.deltaMode===2?innerHeight:1),n=performance.now(),abs=Math.abs(dy);
    /* a fresh push, not the tail of the last one: after a pause, or clearly stronger, or a real wheel click */
    const fresh=n-last>160||abs>prev*1.3+3||(abs>=50&&n>endT+90);last=n;prev=Math.max(abs,prev*.85);H.classList.remove('snap');
    if(n<endT||next(Math.sign(dy),dy,fresh)){e.preventDefault();e.stopImmediatePropagation()}},{passive:false,capture:true});
  D.addEventListener('keydown',e=>{if(!S.length||busy()||e.altKey||e.ctrlKey||e.metaKey)return;const t=e.target,tag=t&&t.tagName;
    if(/^(INPUT|TEXTAREA|SELECT)$/.test(tag||'')||(e.key===' '&&/^(BUTTON|A|SUMMARY)$/.test(tag||'')))return;
    const d=e.key==='ArrowDown'||e.key==='PageDown'||(e.key===' '&&!e.shiftKey)?1:e.key==='ArrowUp'||e.key==='PageUp'||(e.key===' '&&e.shiftKey)?-1:0;if(!d)return;
    if(performance.now()<endT||next(d,d*(e.key.startsWith('Arrow')?60:innerHeight*.9),true))e.preventDefault()});
  /* touch: invisible markers the browser may not scroll past in one swipe */
  const mark=s=>{const top=s.el.getBoundingClientRect().top+W.scrollY,v=s.stops();while(s.m.length<v.length){const i=D.createElement('i');i.className='snap-at';i.setAttribute('aria-hidden','true');s.el.appendChild(i);s.m.push(i)}
    s.m.forEach((m,k)=>{m.style.display=k<v.length?'':'none';if(k<v.length)m.style.top=(v[k]-top).toFixed(1)+'px'})};
  /* a slow swipe can end between two stops, out of reach of the snapping: once the page is still it glides on to the next stop
     in the direction of the swipe, or back if the finger barely moved. A new touch always wins over the glide */
  let down=false,armed=false,idle=0,from=0;
  W.addEventListener('touchstart',()=>{if(!S.length)return;down=true;clearTimeout(idle);
    if(performance.now()<endT){endT=0;cancelAnimationFrame(raf);const L=JV.lenis;L&&L.scrollTo(W.scrollY,{immediate:true,force:true})}
    if(!armed)from=W.scrollY;S.forEach(mark);H.classList.add('snap')},{passive:true});
  const wait=()=>{clearTimeout(idle);if(armed&&!down)idle=setTimeout(settle,130)};
  const lift=e=>{if(e.touches&&e.touches.length)return;down=false;armed=true;wait()};
  W.addEventListener('touchend',lift,{passive:true});W.addEventListener('touchcancel',lift,{passive:true});W.addEventListener('scroll',wait,{passive:true});
  function settle(){armed=false;if(down||busy()||performance.now()<endT)return;
    const y=W.scrollY,d=y-from,h=innerHeight;if(Math.abs(d)<2)return;
    for(const s of S){const v=s.stops();if(!v.length)continue;const a=v[0],b=v[v.length-1];let q=null;
      if(y>a&&y<b){const near=v.reduce((m,k)=>Math.abs(k-y)<Math.abs(m-y)?k:m,a);
        q=Math.abs(near-y)<h*.1||Math.abs(d)<h*.06?near:d>0?v.find(k=>k>y):v[v.findIndex(k=>k>y)-1]}
      else if(d>0&&y<a&&a-y<h*.3)q=a;else if(d<0&&y>b&&y-b<h*.3)q=b;
      if(q===null)continue;if(Math.abs(q-y)>2)go(q,clamp(Math.abs(q-y)*1.25,240,640));return}}
  /* stops(): page positions in order. ms(i,dir): how long the move to stop i takes */
  JV.steps=s=>{s.m=[];S.push(s);return{go:(i,ms)=>{const v=s.stops();go(v[clamp(i,0,v.length-1)],ms||s.ms(i,1))},mark:()=>mark(s)}};
});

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

/* Skills: a stack of six clay plates. One scroll brings one plate forward and it opens like a book: the picture on the left, what Joel can do
   and where on the right. The next scroll closes it, lays it on the finished stack and opens the next. Phones and tablets get a plain stack of
   cards that slide over each other (native scrolling, one card per swipe). */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const {clamp,lerp,ramp,io,ss,$,$$,reduce}=JV,W=window;
  const sec=$('.pl');if(!sec||reduce)return;
  const track=$('.pl-track',sec),stage=$('.pl-stage',sec),world=$('.pl-world',sec),P=$$('.pl-p',sec),N=P.length;if(!N)return;
  const title=$('.pl-title',sec),night=$('.pl-night',sec),hud=$('.pl-hud',sec),bar=$('.pl-bar i',sec),num=$('.pl-num b',sec),nm=$('.pl-num span',sec),tabs=$$('.pl-tabs button',sec),sh=$('.pl-sh',sec);
  const B=P.map(p=>$('.pl-back',p)),DF=P.map(p=>$('.pl-front .pl-dim',p)),DB=P.map(p=>$('.pl-back .pl-dim',p));
  const wideQ=W.matchMedia('(min-width:960px) and (min-height:560px) and (hover:hover) and (pointer:fine)');
  let mode='',vw=0,vh=0,pw=0,ph=0,T=0,G=0,cy=0,PRE='',raf=0,vis=false,cur=-9,c=0,tw=null;
  const put=(el,k,v)=>{const s=el.__s||(el.__s={});if(s[k]!==v){s[k]=v;el.style[k]=v}};
  const wipe=el=>{el.__s={};el.removeAttribute('style')};
  const pageTop=el=>el.getBoundingClientRect().top+W.scrollY;
  const jit=i=>[3.2,-4.5,2,-2.6,5,-1.5][i%6],jx=i=>[.012,-.02,.016,-.008,.02,-.014][i%6];

  /* ---------------- wide screens: the pinned 3D stack ---------------- */
  const STEP=.5,TAIL=.08,MS=1150;                     /* screens of track per plate, and how long one plate takes */
  /* the rim: short strips on edge all the way round, corners included, so a plate has thickness from every side */
  const strips=(el,n)=>Array.from({length:n},()=>{const e=document.createElement('i');e.className='pl-e';el.appendChild(e);return e});
  let rims=null,rimb=null;
  function rim(es,K,w0,h0,z){const R=pw*.075,w=w0/2,h=h0/2;let n=0;
    const lay=(x,y,a,l)=>{es[n++].style.cssText=`width:${(l+1).toFixed(1)}px;height:${T}px;margin:${-T/2}px 0 0 ${(-(l+1)/2).toFixed(1)}px;transform:translate3d(${x.toFixed(2)}px,${y.toFixed(2)}px,${z}px) rotateZ(${a.toFixed(2)}deg) rotateX(90deg);--l:${(.5-.5*Math.cos((a-55)*Math.PI/180)).toFixed(2)}`};
    lay(0,-h,0,w0-2*R);lay(w,0,90,h0-2*R);lay(0,h,180,w0-2*R);lay(-w,0,270,h0-2*R);
    [[w-R,-h+R,0],[w-R,h-R,90],[-w+R,h-R,180],[-w+R,-h+R,270]].forEach(([cx,ky,a0])=>{for(let k=0;k<K;k++){const st=90/K,a=a0+(k+.5)*st,t=(a-90)*Math.PI/180,r=R*Math.cos(st/2*Math.PI/180);lay(cx+r*Math.cos(t),ky+r*Math.sin(t),a,2*R*Math.sin(st/2*Math.PI/180))}})}
  const RX=57,sn=Math.sin(RX*Math.PI/180),cs=Math.cos(RX*Math.PI/180);
  const pile=(x,y,sc,lvl,rz)=>{const h=lvl*(T+1.5)*sc;return{x,y:y-sn*h,z:cs*h,rx:RX,ry:0,rz,s:sc,o:0}};
  /* the waiting stack: large beside the title, then smaller and out to the right */
  const wait=(i,q)=>pile(lerp(vw*.23,vw*.425,q)+jx(i)*pw*lerp(1,.5,q),lerp(vh*.17,vh*.3,q),lerp(.7,.34,q),N-1-i,-31+jit(i));
  const done=i=>pile(-vw*.425+jx(i)*pw*.5,vh*.3,.34,i,27-jit(i));
  const mix=(a,b,t)=>({x:lerp(a.x,b.x,t),y:lerp(a.y,b.y,t),z:lerp(a.z,b.z,t),rx:lerp(a.rx,b.rx,t),ry:lerp(a.ry,b.ry,t),rz:lerp(a.rz,b.rz,t),s:lerp(a.s,b.s,t),o:lerp(a.o,b.o,t)});
  const mid={x:0,y:0,z:0,rx:0,ry:0,rz:0,s:1,o:0};
  function pose(i,fall){const t=c-(i+1),q=ss(clamp(c,0,1));mid.y=cy;let o,u=0;
    if(t<=-1){o=wait(i,q);if(fall<1){const k=N-1-i,f=clamp((fall*1.9-k*.18)/.8,0,1),d=1-f*f;o.y-=d*vh*1.4;o.rx-=d*(16+k*3);o.ry+=d*(k%2?-20:22);o.rz+=d*(k%2?46:-38);o.off=f<=0}}
    else if(t<0){const e=io(ramp(t,-1,-.26));u=ss(ramp(t,-.5,0));o=mix(wait(i,q),mid,e);const up=Math.sin(e*Math.PI);o.y-=up*vh*.1;o.z+=up*pw*.3}
    else{const e=io(ramp(t,.2,.96));u=1-ss(ramp(t,0,.44));o=mix(mid,done(i),e);const up=Math.sin(e*Math.PI);o.y-=up*vh*.08;o.z+=up*pw*.18}
    o.o=u;o.x-=u*(pw+G)/2;return o}
  function render(fall){
    const bg=ss(ramp(c,.05,.6));put(night,'opacity',bg.toFixed(3));const th=bg>.5?'dark':'light';if(sec.dataset.theme!==th){sec.dataset.theme=th;W.__navTheme&&W.__navTheme()}
    const tt=ss(ramp(c,0,.4));put(title,'opacity',(1-tt).toFixed(3));put(title,'transform',`translate3d(0,${(-tt*vh*.07).toFixed(1)}px,0)`);put(title,'visibility',tt>=1?'hidden':'visible');
    const hu=ramp(c,.55,.95);put(hud,'opacity',hu.toFixed(3));put(hud,'visibility',hu>0?'visible':'hidden');put(bar,'transform',`scaleX(${clamp(c/N,0,1).toFixed(4)})`);
    P.forEach((p,i)=>{const o=pose(i,fall),t=c-(i+1);put(p,'visibility',o.off?'hidden':'visible');if(o.off)return;
      put(p,'transform',PRE+`translate3d(${o.x.toFixed(2)}px,${o.y.toFixed(2)}px,${o.z.toFixed(2)}px) rotateX(${o.rx.toFixed(3)}deg) rotateY(${o.ry.toFixed(3)}deg) rotateZ(${o.rz.toFixed(3)}deg) scale3d(${o.s.toFixed(4)},${o.s.toFixed(4)},${o.s.toFixed(4)})`);
      put(p,'zIndex',String(t<=-1?20-i:t<0?70:t<.55?60:30+i));
      const b=B[i],th=180*(1-o.o);put(b,'visibility',o.o>.002&&!o.off?'inherit':'hidden');put(b,'transform',`translateZ(${T/2}px) rotateY(${th.toFixed(2)}deg)`);
      put(DF[i],'opacity',(t<=-1?.34*bg:t>=1?.34:t<0?.34*bg*(1-ramp(t,-1,-.4)):.34*ramp(t,.4,1)).toFixed(3));
      put(DB[i],'opacity',clamp(.62*Math.abs(Math.sin(th*Math.PI/180)),0,.7).toFixed(3))});
    const q=ss(clamp(c,0,1));put(sh,'opacity',(ramp(fall,.5,1)*(1-q)*.9).toFixed(3));
    put(sh,'transform',PRE+`translate3d(${(vw*.23+pw*.05).toFixed(1)}px,${(vh*.17+T*.9).toFixed(1)}px,${(-T*.6).toFixed(1)}px) rotateX(${RX}deg) rotateZ(-31deg) scale(.73)`);
    const k=clamp(Math.round(c)-1,-1,N-1);if(k!==cur){cur=k;const j=Math.max(0,k);num.textContent=j+1;nm.textContent=P[j].dataset.name;tabs.forEach((t,n)=>t.setAttribute('aria-current',n===j?'true':'false'));P.forEach((p,n)=>{p.inert=n!==k;p.classList.toggle('is-cur',n===k)})}}
  const stops=()=>{if(mode==='pin'){const y=pageTop(track);return Array.from({length:N+1},(_,k)=>y+k*STEP*vh)}
    if(mode==='stk'){const y=pageTop(world);return P.map((p,i)=>y+tops[i]-stick[i])}return[]};
  function pinFrame(now){const s=-track.getBoundingClientRect().top/vh,goal=clamp(Math.round(s/STEP),0,N),fall=clamp(1+s/.86,0,1);
    /* the plates move on their own clock towards the plate the scroll is at, so a fast scroll can't rush them */
    if(!tw||tw.to!==goal){if(goal!==c)tw={a:c,to:goal,t0:now,ms:MS*Math.pow(Math.max(.4,Math.abs(goal-c)),.62)};else tw=null}
    if(tw){const p=clamp((now-tw.t0)/tw.ms,0,1);c=lerp(tw.a,tw.to,p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2);if(p>=1){c=tw.to;tw=null}}
    render(fall);return !!tw}

  /* ---------------- phones and tablets: cards that slide over each other ---------------- */
  let tops=[],stick=[],hs=0;
  function layStack(){vh=W.innerHeight;P.forEach(p=>{p.style.height='';p.style.transform='none'});hs=Math.max(...P.map(p=>p.offsetHeight));const gap=18,nav=70;
    stick=P.map((p,i)=>Math.min(nav+i*9,vh-hs-14+i*3));tops=P.map((p,i)=>i*(hs+gap));
    P.forEach((p,i)=>{p.style.height=hs+'px';p.style.top=stick[i]+'px';p.style.marginBottom=(i<N-1?gap:0)+'px';p.style.zIndex=i+1})}
  function stkFrame(){const y=-world.getBoundingClientRect().top;P.forEach((p,i)=>{let d=0;for(let k=i+1;k<N;k++)d+=ramp(y,tops[k]-stick[k]-hs*.8,tops[k]-stick[k]);
      put(p,'transform',d>0?`scale(${(1-Math.min(d,4)*.028).toFixed(4)})`:'none');const q=(Math.min(d,1)*.4).toFixed(3);if(p.__d!==q){p.__d=q;p.style.setProperty('--d',q)}});
    document.documentElement.classList.toggle('pl-in-view',y>-vh*.6&&y<world.offsetHeight-vh*.3);return false}

  function setMode(){const m=wideQ.matches?'pin':'stk';if(m!==mode){mode=m;sec.classList.toggle('on',m==='pin');sec.classList.toggle('stk',m==='stk');[track,stage,world,title,night,hud,bar,sh,...P,...B,...DF,...DB].forEach(wipe);
      P.forEach((p,i)=>{p.style.setProperty('--c',p.dataset.c);p.__d='';p.inert=false;p.classList.remove('is-cur')});document.documentElement.classList.remove('pl-in-view');sec.dataset.theme='light';cur=-9;tw=null}
    if(m==='pin'){if(!rims){rims=P.map(p=>strips(p,4+4*4));rimb=B.map(b=>strips(b,4+4*3))}
      vw=stage.clientWidth;vh=stage.clientHeight;const nav=84,hd=88,room=vh-nav-hd;ph=Math.min(room,640);G=12;pw=Math.min(ph*.76,(vw*.76-G)/2,480);T=Math.round(pw*.056);cy=(nav-hd)/2;
      world.style.cssText=`--pw:${pw.toFixed(1)}px;--ph:${ph.toFixed(1)}px;--t:${T}px;--g:${G}px;--u:${Math.min(ph/620,pw/440).toFixed(4)}`;
      /* every plate carries its own copy of the same camera, so plates are layered by z-index and never cut into each other */
      const oy=(vh*.08).toFixed(1);PRE=`translate3d(0,-${oy}px,0) perspective(${Math.round(Math.max(vw,vh)*1.35)}px) translate3d(0,${oy}px,0) `;
      track.style.height=((N*STEP+TAIL+1)*vh).toFixed(0)+'px';rims.forEach(r=>rim(r,4,pw,ph,0));rimb.forEach(r=>rim(r,3,pw,ph,-T/2));
      c=clamp(Math.round(-track.getBoundingClientRect().top/vh/STEP),0,N);tw=null}
    else layStack()}
  function frame(now){raf=0;const more=mode==='pin'?pinFrame(now):stkFrame();if(more&&vis)kick()}
  const kick=()=>{if(!raf&&vis)raf=requestAnimationFrame(frame)};
  const ctl=JV.steps({el:sec,stops,ms:()=>mode==='pin'?980:620});
  tabs.forEach((t,i)=>t.addEventListener('click',()=>ctl.go(i+1,700)));
  new IntersectionObserver(es=>{vis=es[0].isIntersecting;sec.classList.toggle('far',!vis);if(vis)kick()},{rootMargin:'60% 0px'}).observe(sec);
  W.addEventListener('scroll',kick,{passive:true});let rw=0;
  /* phone address bars change the height all the time, so only a real change of size re-measures there */
  const size=f=>{if(!f&&mode==='stk'&&W.innerWidth===rw&&!wideQ.matches)return;rw=W.innerWidth;setMode();frame(performance.now())};
  W.addEventListener('resize',()=>size());W.addEventListener('load',()=>size(true));document.fonts&&document.fonts.ready.then(()=>size(true));size(true)});

/* Ferry ride: one continuous clay film of the whole trip past five docks. One scroll sails to the next dock and stops there
   (the water keeps moving and Kip waves). The last leg ends behind the boat as it reaches Wolfe Island. */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.rd');if(!root)return;
if(JV.reduce){root.classList.add('reduce');return}
const {clamp,lerp,ss}=JV,q=k=>root.querySelector(`[data-rd="${k}"]`);
const cv=q('film'),cx=cv.getContext('2d'),card=q('card'),line=q('line'),done=q('done'),boat=q('boat'),stage=q('stage');
const stops=JSON.parse(q('data').textContent),N=stops.length,buoys=Array.from(root.querySelectorAll('.rd-buoy')),META=JSON.parse(root.dataset.film||'{}');
const f={title:q('title'),no:q('no'),when:q('when'),desc:q('desc'),get:q('get')};
/* the timetable, in screen heights: a hold at each dock, then the crossing. AT is the film frame of each dock */
const AT=[0,48,96,144,228],HOLD=[.16,.2,.2,.2,.3],LEG=[.85,.85,.85,1.35],LAST=AT[N-1],IDLE=11,FPS=12;
const T0=[];let tot=0;for(let i=0;i<N;i++){T0.push(tot);tot+=HOLD[i]+(LEG[i]||0)}
/* the film: frames arrive in parts, so the ride works after the first small one and gets smoother as the rest lands */
const PQ=matchMedia(root.dataset.pq),lite=navigator.connection&&navigator.connection.saveData;let film=null,base='';
function load(){const v=PQ.matches&&META.p?'p':META.d?'d':'p',m=META[v];if(!m||base===v)return;base=v;cv.width=m.w;cv.height=m.h;
  const parts=(lite?'a':v==='p'?m.parts.replace('c',''):m.parts);film=JV.film(`media/ride/${v}`,LAST+1+N*IDLE,()=>{at=-1;root.classList.add('vid')},parts)}
PQ.addEventListener&&PQ.addEventListener('change',()=>{if(base)load()});
let at=-1,soft=0;      /* soft: time until which the step from the idle loop back to the film is blended */
function put(im,a){cx.globalAlpha=a;cx.drawImage(im,0,0,cv.width,cv.height)}
function draw(x,idle,A){if(!film)return;const g=film.img;
  if(idle>0&&g(LAST+idle)){put(g(LAST+idle),A);return}
  let a=Math.floor(x),b=a+1;while(a>=0&&!g(a))a--;while(b<=LAST&&!g(b))b++;const p=g(a),n=b<=LAST?g(b):null;if(!p&&!n)return;
  const t=(x-a)/(b-a);if(!p){put(n,A);return}put(n&&t>.5?n:p,A)}
/* scroll */
const PAN=[60,50,60,50,64];let pan=-1;
let shown=-1,lw=1,vh=1,on=false,raf=0,last=0,still=-1,since=0;const sm=new JV.Smooth(15),spot=i=>.04+(i+.5)*.92/N;
function show(i){shown=i;const s=stops[i];f.title.textContent=s.title;f.no.textContent=`Stop ${i+1} of ${N}`;f.when.textContent=s.note;f.desc.textContent=s.desc;f.get.textContent=s.get;
  root.dataset.side=i%2?'r':'l';buoys.forEach((b,k)=>{b.classList.toggle('on',k<=i);b.classList.toggle('cur',k===i)})}
function paint(s,now){
  let i=0;while(i<N-1&&s>=T0[i+1])i++;const u=s-T0[i],leg=i<N-1&&u>HOLD[i],t=leg?clamp((u-HOLD[i])/LEG[i],0,1):0;
  /* picture */
  const x=leg?lerp(AT[i],AT[i+1],t):AT[i];let idle=0;
  if(!leg&&!JV.calm){if(still!==i){still=i;since=now}const j=Math.floor((now-since)/1000*FPS)%(IDLE+1);idle=j?i*IDLE+j:0}else if(still>=0){still=-1;soft=now+110}
  /* narrow phones crop the sides of the film, so the picture leans towards the dock it is at */
  if(base==='p'){const o=leg?lerp(PAN[i],PAN[i+1],ss(t)):PAN[i];if(o!==pan){pan=o;cv.style.objectPosition=o.toFixed(1)+'% 50%'}}else if(pan>=0){pan=-1;cv.style.objectPosition=''}
  const key=idle?1e4+idle:x;if(key!==at||soft){const mix=soft&&now<soft;draw(x,idle,mix?.45:1);at=key;if(!mix)soft=0}
  /* boarding pass: it leaves with the boat and the next one is handed over as the dock comes up */
  const w=leg&&t>.5?i+1:i,r=!leg?1:t>.5?ss(clamp((t-.84)/.15,0,1)):1-ss(clamp(t/.1,0,1));if(w!==shown)show(w);
  card.style.opacity=r.toFixed(3);card.style.visibility=r<.01?'hidden':'visible';card.style.transform=`translate3d(${((1-r)*(w%2?46:-46)).toFixed(1)}px,${((1-r)*14).toFixed(1)}px,0)`;
  /* the small boat on the route */
  const m=s<0?lerp(.04,spot(0),clamp(1+s,0,1)):leg?lerp(spot(i),spot(i+1),t):i===N-1?lerp(spot(i),.96,clamp(u/HOLD[i],0,1)):spot(i);
  done.style.clipPath=`inset(0 ${(100-100*m).toFixed(2)}% 0 0)`;boat.style.transform=`translate3d(${(m*lw).toFixed(1)}px,0,0)`}
const where=()=>clamp(-root.getBoundingClientRect().top/vh,-1,tot);
/* the boat never goes faster than a boat: a hard scroll still sails, it doesn't jump */
let at0=where();
function frame(now){raf=on?requestAnimationFrame(frame):0;const dt=clamp((now-last)/1000,.001,.05);last=now;const s=sm.step((where()+1)/20,dt)*20-1,d=s-at0,v=.66*Math.max(1,Math.abs(d)*1.1)*dt;at0+=clamp(d,-v,v);if(at0<0&&s<0)at0=s;paint(at0,now)}
function measure(){vh=stage.clientHeight||innerHeight;root.style.height=Math.round((tot+1)*vh)+'px';lw=line.clientWidth||1;at=-1}
let rw=innerWidth;addEventListener('resize',()=>{if(innerWidth===rw&&innerWidth<900)return;rw=innerWidth;measure()});
measure();show(0);sm.x=(where()+1)/20;at0=where();paint(at0,0);
JV.steps({el:root,stops:()=>{const y=root.getBoundingClientRect().top+scrollY;return T0.map((t,i)=>y+(t+HOLD[i]/2)*vh)},ms:(i,d)=>i===N-1&&d>0||i===N-2&&d<0?2100:1450});
new IntersectionObserver(([e])=>{if(e.isIntersecting)load()},{rootMargin:'220% 0px'}).observe(root);
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on){load();measure();if(!raf){last=performance.now();raf=requestAnimationFrame(frame)}}},{rootMargin:'80px 0px'}).observe(root);
});

/* Skill pages: one clay scene per skill, in real 3D. This file runs the scroll (one scroll, one stop), the words, the colours and the light that
   follows the cursor; assets/clay.js (built from _build/clay) builds and draws the objects. Without WebGL a still picture takes its place. */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const {clamp,ss,$,$$,reduce,calm,fine}=JV,W=window,root=$('.clay');if(!root)return;
  const stage=$('.clay-stage',root),cv=$('.clay-cv',root),box=$('.clay-w',root),caps=$$('.clay-cap',root),tabs=$$('.clay-tabs button',root),N=caps.length,STEP=.62;
  const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),BG=root.dataset.bg.split(' ').map(hex),TH=root.dataset.th.split(' ');
  root.classList.add('live');
  let vw=1,vh=1,tall=false,view=null,t=0,on=false,raf=0,last=0,cur=-1,foot=0,px=0,py=0,mx=0,my=0,hot=0;
  const where=()=>clamp(-root.getBoundingClientRect().top/vh/STEP,0,N-1);
  function measure(){vw=stage.clientWidth;vh=stage.clientHeight;tall=vw<820||vw/vh<1;root.classList.toggle('tall',tall);
    /* phones: the words take the room they need at the bottom, and the scene fits whatever is left above them */
    if(tall){root.style.setProperty('--cap',Math.max(...caps.map(c=>c.offsetHeight))+4+'px');foot=box.offsetTop;root.style.setProperty('--foot',foot+'px')}
    root.style.height=((N-1)*STEP+1.12)*vh+'px';view&&view.size(vw,vh,tall,foot/vh)}
  function words(){const k=Math.round(t),i=Math.min(N-2,Math.floor(t)),f=ss(clamp(t-i,0,1));
    stage.style.backgroundColor=`rgb(${BG[i].map((a,n)=>Math.round(a+(BG[i+1][n]-a)*f))})`;
    caps.forEach((c,n)=>{const d=t-n,o=1-clamp((Math.abs(d)-.16)/.24,0,1);if(c._o===o&&o===0)return;c._o=o;c.style.opacity=o.toFixed(3);c.style.transform=`translate3d(0,${(-d*(tall?26:54)).toFixed(1)}px,0)`;c.style.pointerEvents=o>.6?'auto':'none'});
    if(k!==cur){cur=k;if(root.dataset.theme!==TH[k]){root.dataset.theme=TH[k];W.__navTheme&&W.__navTheme()}tabs.forEach((b,n)=>b.setAttribute('aria-current',n===k?'true':'false'))}}
  function loop(now){raf=on?requestAnimationFrame(loop):0;const dt=clamp((now-last)/1000,.001,.05);last=now;
    /* the scene follows the scroll at its own steady pace, so a hard flick never skips the good part */
    const g=where(),d=g-t,v=reduce?99:(.95+Math.max(0,Math.abs(d)-1)*.9)*dt;t=reduce||Math.abs(d)<.0015?g:t+clamp(d*(1-Math.exp(-dt*7)),-v,v);
    if(!fine&&!calm){px=Math.sin(now/2600)*.7;py=Math.sin(now/1900+1)*.5}
    if(!reduce){mx+=(px-mx)*(1-Math.exp(-dt*5));my+=(py-my)*(1-Math.exp(-dt*5))}
    words();view&&view.frame(t,now/1000,dt,mx,my)}
  const ctl=JV.steps({el:root,stops:()=>{const y=root.getBoundingClientRect().top+scrollY;return caps.map((_,k)=>y+k*STEP*vh)},ms:()=>1000});
  tabs.forEach((b,i)=>b.addEventListener('click',()=>ctl.go(i,800)));
  root.addEventListener('focusin',e=>{const i=caps.findIndex(c=>c.contains(e.target));if(i>=0&&i!==Math.round(where()))ctl.go(i,500)});
  root.addEventListener('pointermove',e=>{if(e.pointerType==='mouse'||!calm){px=e.clientX/vw*2-1;py=1-e.clientY/vh*2}},{passive:true});
  new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf){last=performance.now();raf=requestAnimationFrame(loop)}},{rootMargin:'80px 0px'}).observe(root);
  let rw=0;W.addEventListener('resize',()=>{if(W.innerWidth===rw&&!fine)return;rw=W.innerWidth;measure()});
  rw=W.innerWidth;measure();t=where();words();document.fonts&&document.fonts.ready.then(measure);
  const fail=()=>root.classList.add('nogl');
  let ok=false;try{const c=document.createElement('canvas');ok=!!(c.getContext('webgl2'))}catch(e){}
  if(!ok)fail();else import(new URL('assets/clay.js',document.baseURI).href).then(m=>m.start({kind:root.dataset.sk,canvas:cv,calm,reduce})).then(v=>{view=v;W.__clay=v;measure();cv.classList.add('in')}).catch(e=>{console.warn('clay scene:',e);fail()});
});

/* The three steps on a skill page: a round trip for the small ferry. Scrolling sails it to each stop; after the third it goes round again */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const {clamp,$,$$,reduce,calm}=JV,root=$('.lp-map');if(!root)return;
  const a=$('.lp-a',root),b=$('.lp-b',root),boat=$('.lp-boat',root),li=$$('li',root),dk=$$('.lp-dock',root);let L=1,at=[],p=0,on=false,raf=0,last=0;
  function lay(){const R=root.getBoundingClientRect(),c=dk.map(d=>{const r=d.getBoundingClientRect();return[r.left-R.left+r.width/2,r.top-R.top+r.height/2]}),wide=c[1][0]-c[0][0]>80,w=R.width,h=R.height;let d;
    if(wide){const [x0,y]=c[0],x1=c[1][0],x2=c[2][0],e=Math.min(w-26,x2+Math.max(120,(x2-x1)*.62)),t=22;d=`M${x0} ${y}C${x0+(x1-x0)*.35} ${y-26} ${x0+(x1-x0)*.65} ${y+26} ${x1} ${y}S${x1+(x2-x1)*.65} ${y+26} ${x2} ${y}S${e} ${y-4} ${e} ${y-34}S${e-60} ${t} ${e-110} ${t}L${x0+40} ${t}Q${x0-22} ${t} ${x0-22} ${(t+y)/2}T${x0} ${y}Z`}
    else{const x=c[0][0],y0=c[0][1],y1=c[1][1],y2=c[2][1],q=w-14;d=`M${x} ${y0}C${x-9} ${y0+(y1-y0)*.35} ${x+9} ${y0+(y1-y0)*.65} ${x} ${y1}S${x+9} ${y1+(y2-y1)*.65} ${x} ${y2}V${h-34}Q${x} ${h-10} ${x+26} ${h-10}H${q-26}Q${q} ${h-10} ${q} ${h-36}V34Q${q} 10 ${q-26} 10H${x+26}Q${x} 10 ${x} 34Z`}
    a.setAttribute('d',d);b.setAttribute('d',d);L=a.getTotalLength();at=c.map(([x,y],i)=>{let m=1e9,s=0;for(let k=0;k<=(i?200:0);k++){const l=L*.8*k/200,q=a.getPointAtLength(l),e=Math.hypot(q.x-x,q.y-y);if(e<m){m=e;s=l}}return s/L})}
  function draw(){const q=((p%1)+1)%1,l=q*L,u=a.getPointAtLength(l),v=a.getPointAtLength(Math.min(L,l+3)),back=v.x<u.x-.4,up=Math.abs(v.x-u.x)<1.2;
    boat.style.transform=`translate3d(${u.x.toFixed(1)}px,${u.y.toFixed(1)}px,0) scaleX(${back?-1:1}) rotate(${up?0:clamp((v.y-u.y)*(back?-3:3),-12,12).toFixed(1)}deg)`;
    b.style.strokeDasharray=`${p>=1?L:l} ${L}`;li.forEach((e,i)=>e.classList.toggle('on',p>=1||q>=at[i]-.012));li.forEach((e,i)=>e.classList.toggle('here',Math.abs(q-at[i])<.03))}
  const goal=()=>{const r=root.getBoundingClientRect(),H=innerHeight;return clamp((H*.82-r.top)/Math.max(H*.5,r.height*.8),0,1)};
  function loop(now){raf=on?requestAnimationFrame(loop):0;const dt=clamp((now-last)/1000,.001,.05);last=now;const g=goal();
    if(p<at[2]||g<.999){const t=g*at[2];p+=clamp(t-(p>=1?p%1:p),-.35*dt,.3*dt)}else if(!calm)p+=.055*dt;draw()}
  if(reduce){lay();p=.999;draw();return}
  lay();draw();new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf){lay();last=performance.now();raf=requestAnimationFrame(loop)}}).observe(root);addEventListener('resize',lay);document.fonts&&document.fonts.ready.then(lay)});

/* Work archive: folder tabs, search that unrolls from its icon, grid or list view */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.wa');if(!root)return;
const items=Array.from(root.querySelectorAll('.wa-item')),chips=root.querySelector('.wa-chips'),empty=root.querySelector('.wa-empty'),count=root.querySelector('[data-wa-count]');
let kind='all',term='';
function apply(){let n=0;items.forEach(it=>{const k=(it.dataset.kind||'').split(' '),txt=it.textContent.toLowerCase();const show=(kind==='all'||k.includes(kind))&&(!term||txt.includes(term));
    if(show)n++;if(show===!it.hidden)return;
    if(show){it.hidden=false;if(!JV.reduce)it.animate([{opacity:0,transform:'translateY(18px) scale(.98)'},{opacity:1,transform:'none'}],{duration:420,easing:'cubic-bezier(.2,.7,.2,1)'})}else it.hidden=true});
  if(empty)empty.hidden=n>0;if(count)count.textContent=String(n)}
// chips
if(chips){chips.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;kind=b.dataset.kind;chips.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));b.scrollIntoView({block:'nearest',inline:'center',behavior:JV.reduce?'auto':'smooth'});apply()})}
// search expand: the icon unrolls into a field and slides aside
const se=root.querySelector('.wa-search'),inp=se&&se.querySelector('input'),sbtn=se&&se.querySelector('button');
if(se){const open=()=>{se.classList.add('open');sbtn.setAttribute('aria-expanded','true');setTimeout(()=>inp.focus({preventScroll:true}),JV.reduce?0:220)};
  const close=()=>{if(inp.value)return;se.classList.remove('open');sbtn.setAttribute('aria-expanded','false')};
  sbtn.addEventListener('click',()=>{se.classList.contains('open')&&!inp.value?close():open()});
  inp.addEventListener('input',()=>{term=inp.value.trim().toLowerCase();apply()});
  inp.addEventListener('blur',()=>setTimeout(close,120));
  inp.addEventListener('keydown',e=>{if(e.key==='Escape'){inp.value='';term='';apply();close();sbtn.focus()}})}
// grid or list, the same two buttons on every screen size
const vw=Array.from(root.querySelectorAll('.wa-view button'));
vw.forEach(b=>b.addEventListener('click',()=>{const list=b.dataset.view==='list';if(root.classList.contains('as-list')===list)return;
  root.classList.toggle('as-list',list);vw.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
  items.forEach(it=>{it.classList.add('in');if(!it.hidden&&!JV.reduce)it.animate([{opacity:0},{opacity:1}],{duration:260,easing:'ease-out'})})}));
apply();
});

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

/* About: the vector Kingston scene draws itself frame by frame as you scroll, then the billboard lights up with Joel's poster */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.ab-hero');if(!root)return;
const cv=root.querySelector('canvas'),ctx=cv.getContext('2d'),dim=root.querySelector('.ab-dim'),board=root.querySelector('.ab-board'),copy=root.querySelector('.ab-copy');
const N=+root.dataset.frames||91,base=root.dataset.base,frames=new Array(N);let loaded=0,shown=-1,W=0,H=0,dpr=1;
const src=i=>`${base}f${String(i+1).padStart(3,'0')}.webp`;
function load(i){if(frames[i])return frames[i];const im=new Image();im.decoding='async';im.onload=()=>{loaded++;if(shown<0||Math.abs(i-want)<Math.abs(shown-want))draw(true)};im.src=src(i);frames[i]=im;return im}
/* the greeting is painted on the billboard: the corners of its dark panel in every fourth frame, in picture pixels */
const QS=[[289,164,740,197,733,420,289,432],[288,163,737,197,734,420,288,432],[287,163,738,196,736,421,287,433],[285,161,740,196,738,422,285,435],[282,159,742,194,742,423,282,436],[278,157,746,193,746,426,278,439],[273,153,755,192,749,429,273,443],[267,150,758,189,756,432,267,447],[258,144,766,186,765,437,258,454],[248,140,776,183,773,441,248,460],[237,133,785,180,785,447,237,468],[220,124,801,174,799,456,220,480],[204,115,815,169,812,464,202,492],[183,103,837,164,830,474,183,506],[154,86,856,154,856,487,151,526],[123,69,881,146,879,500,120,548],[89,49,907,135,907,517,87,570],[52,29,934,127,933,527,52,595]];
const panel=i=>{const k=Math.min(QS.length-1.001,i/4),a=Math.floor(k),t=k-a,A=QS[a],B=QS[a+1];return[0,2,4,6].map(j=>[A[j]+(B[j]-A[j])*t,A[j+1]+(B[j+1]-A[j+1])*t])};let uv=null,edge=1;
const quad=q=>{const [[a0,b0],[a1,b1],[a2,b2],[a3,b3]]=q,sx=a0-a1+a2-a3,sy=b0-b1+b2-b3,x1=a1-a2,x2=a3-a2,y1=b1-b2,y2=b3-b2,D=x1*y2-x2*y1,g=(sx*y2-x2*sy)/D,h=(x1*sy-sx*y1)/D;
  return {a:a1-a0+g*a1,b:a3-a0+h*a3,c:a0,d:b1-b0+g*b1,e:b3-b0+h*b3,f:b0,g,h}};
const at=(m,u,v)=>{const w=m.g*u+m.h*v+1;return [(m.a*u+m.b*v+m.c)/w,(m.d*u+m.e*v+m.f)/w]};
function sign(im,i){if(!copy||JV.reduce||i>QS.length*4)return;const s=Math.max(W/im.naturalWidth,H/im.naturalHeight),ox=(W-im.naturalWidth*s)/2,oy=(H-im.naturalHeight*s)/2;
  const m=quad(panel(i).map(([x,y])=>[x*s+ox,y*s+oy]));
  if(!uv){if(i)return sign(im,0);const find=x=>{let a=0,b=1;for(let k=0;k<22;k++){const c=(a+b)/2;at(m,c,.5)[0]<x?a=c:b=c}return a},L=at(m,0,.5)[0],R=at(m,1,.5)[0],pad=Math.max(16,(R-L)*.06),u0=find(Math.max(18,L+pad)),u1=find(Math.min(W-18,R-pad));
    const q=[at(m,u0,.09),at(m,u1,.09),at(m,u1,.91),at(m,u0,.91)];uv={u0,u1,w:q[1][0]-q[0][0],h:(q[3][1]-q[0][1]+q[2][1]-q[1][1])/2};copy.style.width=uv.w+'px';copy.style.height=uv.h+'px';copy.style.setProperty('--w',uv.w+'px')}
  const {u0,u1,w,h}=uv,q=[at(m,u0,.09),at(m,u1,.09),at(m,u1,.91),at(m,u0,.91)],t=quad(q);edge=JV.clamp((Math.min(q[0][0],q[3][0],W-q[1][0],W-q[2][0])+6)/14,0,1);
  copy.style.transform=`matrix3d(${[t.a/w,t.d/w,0,t.g/w,t.b/h,t.e/h,0,t.h/h,0,0,1,0,t.c,t.f,0,1].map(n=>n.toFixed(8)).join()})`;root.classList.add('painted')}
function size(){dpr=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;uv=null;cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);shown=-1;draw(true)}
let want=0;
function best(i){for(let k=0;k<N;k++){for(const j of[i-k,i+k]){if(j>=0&&j<N&&frames[j]&&frames[j].complete&&frames[j].naturalWidth)return j}}return -1}
function draw(force){const j=best(want);if(j<0||(!force&&j===shown))return;shown=j;const im=frames[j],s=Math.max(W/im.naturalWidth,H/im.naturalHeight),w=im.naturalWidth*s,h=im.naturalHeight*s;
  sign(im,j);ctx.setTransform(dpr,0,0,dpr,0,0);ctx.drawImage(im,(W-w)/2,(H-h)/2,w,h)}
const {clamp,ss}=JV;
function frame(){const r=root.getBoundingClientRect(),span=root.offsetHeight-innerHeight,p=span>0?clamp(-r.top/span*.79,0,1):0;
  root.classList.toggle('go',p>.05);const z=clamp(p/.62,0,1);want=JV.reduce?N-1:Math.round(z*(N-1));draw(false);
  const k=clamp((p-.42)/.13,0,1),th=k>.5?'dark':'light';if(dim)dim.style.opacity=k.toFixed(3);if(root.dataset.theme!==th){root.dataset.theme=th;window.__navTheme&&window.__navTheme()}
  if(board){const b=ss(clamp((p-.5)/.15,0,1));board.style.opacity=b.toFixed(3);board.style.transform=`translate3d(0,${((1-b)*40).toFixed(1)}px,0)`;board.style.pointerEvents=b>.5?'auto':'none'}
  if(copy){const t=Math.max(ss(clamp((p-.36)/.08,0,1)),1-edge);copy.style.opacity=(1-t).toFixed(3);copy.style.visibility=t>.99?'hidden':'visible'}}
// load the first frame now, the rest progressively
load(0);load(N-1);let next=1;(function more(){let k=0;while(next<N-1&&k<6){load(next++);k++}if(next<N-1)setTimeout(more,60)})();
let raf=0,on=false;const loop=()=>{raf=on?requestAnimationFrame(loop):0;frame()};
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf)raf=requestAnimationFrame(loop)}).observe(root);
addEventListener('resize',size);size();frame();
});
/* About: "Where I've been". The route line fills with scroll, each stop lights as the line reaches it,
   and the big city name swaps from Mumbai to Kingston when the route crosses over. */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const sec=document.querySelector('.rt');if(!sec)return;
const line=sec.querySelector('.rt-line'),stops=[...sec.querySelectorAll('.rt-stop')],kgn=sec.querySelector('.rt-city[data-city="1"]');
const {clamp}=JV;let raf=0,on=false,last=-1;
function frame(){const mark=innerHeight*.62,r=line.getBoundingClientRect();
  const p=clamp((mark-r.top)/Math.max(1,r.height-30),0,1);if(Math.abs(p-last)>.0004){line.style.setProperty('--p',p.toFixed(4));last=p}
  for(const s of stops)s.classList.toggle('on',s.getBoundingClientRect().top+30<mark);
  if(kgn)sec.classList.toggle('kgn',kgn.getBoundingClientRect().top<mark)}
const loop=()=>{raf=on?requestAnimationFrame(loop):0;frame()};
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf)raf=requestAnimationFrame(loop)},{rootMargin:'120px 0px'}).observe(sec);
frame();
});

/* legal pages: the tab pill glides to the page you picked before it opens, and the contents list follows your reading position */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const lg=document.querySelector('.lg');if(!lg)return;
const tabs=lg.querySelector('.lg-tabs');
if(tabs){const gl=JV.glider(tabs,'a','data-on');
  tabs.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;
    if(a.getAttribute('data-on')==='true'){e.preventDefault();return}
    if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button)return;
    e.preventDefault();tabs.querySelectorAll('a').forEach(x=>x.setAttribute('data-on',String(x===a)));if(gl)gl.to(a);
    setTimeout(()=>{location.href=a.href},JV.reduce?0:320)})}
const links=[...lg.querySelectorAll('.lg-toc a')];if(!links.length)return;
const secs=links.map(a=>document.getElementById(a.hash.slice(1)));
links.forEach((a,i)=>a.addEventListener('click',e=>{const t=secs[i];if(!t)return;e.preventDefault();
  JV.scrollToY(t.getBoundingClientRect().top+scrollY-110);try{history.replaceState(null,'',a.hash)}catch(err){}}));
let cur=-1,raf=0;
function frame(){raf=0;const mark=160;let k=0;
  secs.forEach((s,i)=>{if(s&&s.getBoundingClientRect().top<mark)k=i});
  if(k!==cur){cur=k;links.forEach((a,i)=>{a.classList.toggle('on',i===k);if(i===k)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})}}
addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(frame)},{passive:true});
addEventListener('resize',()=>{if(!raf)raf=requestAnimationFrame(frame)});
frame();
});

/* Inner pages: pinned sideways sailings, split-flap boards, count-ups, filters, contact form, small scroll moments */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const {clamp,ss,$,$$,glider,progress,scrollToY}=JV,RM=JV.reduce,D=document;

/* scroll-linked helpers: one rAF loop, only for elements on screen */
const jobs=[];let raf=0;
const tick=()=>{raf=0;let any=false;for(const j of jobs)if(j.on){j.fn();any=true}if(any)raf=requestAnimationFrame(tick)};
const kick=()=>{if(!raf)raf=requestAnimationFrame(tick)};
function watch(el,fn,margin){const j={el,fn,on:false};jobs.push(j);new IntersectionObserver(([e])=>{j.on=e.isIntersecting;if(j.on)kick()},{rootMargin:margin||'100px 0px'}).observe(el);fn();return j}
addEventListener('scroll',kick,{passive:true});addEventListener('resize',()=>{jobs.forEach(j=>j.fn())});

/* sideways sailings: the cards slide past while the section is pinned */
$$('.hs').forEach(root=>{const stage=$('.hs-stage',root),track=$('.hs-track',root),bar=$('.hs-prog i',root),cards=$$('.hs-card',root),arts=cards.map(c=>$('.hs-art img',c)),N=cards.length;
  /* every card stops in the exact middle of the screen, holds there, then hands over to the next one */
  const LEAD=.03,SPAN=.94,HOLD=.24;let X=[],span=0,flat=false,cur=-1;
  const size=()=>{flat=RM||innerWidth<=820;root.classList.toggle('flat',flat);if(flat){root.style.height='';track.style.transform='';return}
    X=cards.map(c=>innerWidth/2-c.offsetLeft-c.offsetWidth/2);span=(N-1)*innerHeight*.95;root.style.height=(span+innerHeight)+'px'};
  const paint=()=>{if(flat)return;const r=root.getBoundingClientRect(),p=span>0?clamp(-r.top/span,0,1):0,u=clamp((p-LEAD)/SPAN,0,1)*(N-1),k=Math.min(N-2,Math.floor(u)),pos=k+JV.io(clamp((u-k-HOLD)/(1-2*HOLD),0,1)),x=X[k]+(X[k+1]-X[k])*(pos-k);
    track.style.transform=`translate3d(${x.toFixed(1)}px,0,0)`;if(bar)bar.style.transform=`scaleX(${((pos+1)/N).toFixed(4)})`;
    cards.forEach((c,i)=>{const m=i-pos,d=Math.min(1,Math.abs(m));c.style.opacity=(1-.45*d).toFixed(3);c.style.transform=`scale(${(1-.06*d).toFixed(4)})`;if(arts[i])arts[i].style.transform=`translate3d(${(clamp(m,-1,1)*-4).toFixed(2)}%,0,0) scale(1.03)`});
    const q=Math.round(pos);if(q!==cur){cur=q;cards.forEach((c,i)=>c.classList.toggle('on',i===q))}};
  size();addEventListener('resize',()=>{size();paint()});if(D.fonts&&D.fonts.ready)D.fonts.ready.then(()=>{size();paint()});
  watch(root,paint,'200px 0px');
  // board rows jump straight to their card
  $$('a[href^="#sail-"]').forEach(a=>a.addEventListener('click',e=>{const c=D.getElementById(a.getAttribute('href').slice(1));if(!c||!root.contains(c))return;e.preventDefault();
    if(flat){scrollToY(c.getBoundingClientRect().top+scrollY-90);return}
    scrollToY(root.getBoundingClientRect().top+scrollY+(LEAD+SPAN*cards.indexOf(c)/(N-1))*span+2)}))});

/* split-flap text */
const CH=' ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:·-&+/'.split('');
$$('.flap[data-text]').forEach(el=>{const txt=el.dataset.text.toUpperCase();el.textContent='';el.setAttribute('aria-label',el.dataset.text);
  const cells=[...txt].map(ch=>{const s=D.createElement('span');s.setAttribute('aria-hidden','true');s.textContent=ch===' '?'\u00a0':(RM?ch:'\u00a0');el.appendChild(s);return{s,ch}});
  for(let k=txt.length;k<(+el.dataset.pad||0);k++){const s=D.createElement('span');s.className='p';s.setAttribute('aria-hidden','true');s.textContent='\u00a0';el.appendChild(s)}
  if(RM)return;
  const run=()=>cells.forEach((c,i)=>{if(c.ch===' ')return;let n=0;const steps=5+((i*7)%10);const it=setInterval(()=>{n++;if(n>=steps){c.s.textContent=c.ch;clearInterval(it)}else c.s.textContent=CH[1+((Math.random()*(CH.length-1))|0)]},50)});
  new IntersectionObserver(([e],ob)=>{if(e.isIntersecting){setTimeout(run,(+el.dataset.delay||0));ob.disconnect()}},{threshold:.3}).observe(el)});

/* looping art videos outside the big scenes: load once near the screen, play only while visible */
$$('video[loop]').forEach(v=>{if(JV.calm||v.closest('.mm,.md,.ft,.hx,.rd,.sc'))return;new IntersectionObserver(([e])=>{if(e.isIntersecting){JV.loadVideo(v);v.play().catch(()=>{})}else v.pause()},{rootMargin:'150px 0px'}).observe(v)});

/* live Kingston clock */
const fmt=new Intl.DateTimeFormat('en-CA',{hour:'2-digit',minute:'2-digit',hour12:false,timeZone:'America/Toronto'});
const clocks=$$('[data-kclock]');if(clocks.length){const t=()=>{const s=fmt.format(new Date());clocks.forEach(c=>{if(c.dataset.kclock==='tiles'){if(c.textContent!==s){c.setAttribute('aria-label',s);c.innerHTML=[...s].map(ch=>'<span aria-hidden="true">'+ch+'</span>').join('')}}else c.textContent=s})};t();setInterval(t,15000)}

/* numbers count up once */
$$('[data-count]').forEach(el=>{const end=parseFloat(el.dataset.count),dec=(el.dataset.count.split('.')[1]||'').length,nx=x=>x?'<span class="nu">'+x+'</span>':'',pre=nx(el.dataset.pre),suf=nx(el.dataset.suf),nf=x=>x.toLocaleString('en-CA',{minimumFractionDigits:dec,maximumFractionDigits:dec});
  const fin=()=>{el.innerHTML=pre+nf(end)+suf};if(RM){fin();return}el.innerHTML=pre+nf(0)+suf;
  new IntersectionObserver(([e],ob)=>{if(!e.isIntersecting)return;ob.disconnect();const t0=performance.now(),d=1400;
    const f=t=>{const p=clamp((t-t0)/d,0,1),v=end*(1-Math.pow(1-p,4));el.innerHTML=pre+nf(v)+suf;if(p<1)requestAnimationFrame(f);else fin()};requestAnimationFrame(f)},{threshold:.6}).observe(el)});

/* insights filter */
const bar=$('.in-bar');if(bar){const items=$$('.in-item'),cnt=$('[data-in-count]'),gl=glider(bar,'button','aria-pressed');
  bar.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.k;bar.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));gl&&gl.to(b);let n=0;
    items.forEach(it=>{const show=k==='all'||(it.dataset.k||'').split(' ').includes(k);if(show)n++;if(show===!it.hidden)return;it.hidden=!show;if(show&&!RM)it.animate([{opacity:0,transform:'translateY(16px)'},{opacity:1,transform:'none'}],{duration:420,easing:'cubic-bezier(.2,.7,.2,1)'})});
    if(cnt)cnt.textContent=String(n)})}

/* service nav: the pill glides to whatever you point at, then settles back on this page */
$$('.svn').forEach(nav=>{const gl=glider(nav,'a','aria-current');if(!gl)return;const home=()=>gl.to(nav.querySelector('a[aria-current=page]'));
  nav.addEventListener('pointerover',e=>{const a=e.target.closest('a');if(a)gl.to(a)});nav.addEventListener('pointerleave',home);nav.addEventListener('focusin',e=>{const a=e.target.closest('a');if(a)gl.to(a)});nav.addEventListener('focusout',home)});

/* contact form: chips + fields -> an email draft, with the button turning into a progress bar */
$$('form[data-mailto]').forEach(form=>{form.addEventListener('submit',e=>{e.preventDefault();const fd=new FormData(form),btn=$('button[type=submit]',form);
  const need=fd.getAll('need').join(', '),get=k=>String(fd.get(k)||'').trim();
  const lines=[get('message')||'Hi Joel,','',need?'Looking for: '+need:'',get('about')?'This is about: '+get('about'):'',get('company')?'Company: '+get('company'):'','',get('name'),get('email')].filter((l,i,a)=>l!==''||a[i-1]!=='');
  const subj=encodeURIComponent((get('about')||'Project enquiry')+' from '+(get('name')||'your website'));
  progress(btn,1100,()=>{location.href='mailto:'+form.dataset.mailto+'?subject='+subj+'&body='+encodeURIComponent(lines.join('\n'));form.closest('.ct-form').classList.add('sent')})})});

if(RM)return;

/* service hero: art drifts slower than the page, the UI card faster */
$$('.sh').forEach(sec=>{const img=$('.sh-art img',sec),ui=$('.sh-ui',sec);watch(sec,()=>{const r=sec.getBoundingClientRect(),p=clamp(-r.top/Math.max(1,r.height),0,1);
  if(img)img.style.transform=`translate3d(0,${(p*8).toFixed(2)}%,0) scale(${(1+p*.06).toFixed(4)})`;if(ui)ui.style.transform=`translate3d(0,${(-p*90).toFixed(1)}px,0)`})});

/* case study: the browser window settles flat as it arrives */
$$('.cs-win').forEach(w=>watch(w,()=>{const r=w.getBoundingClientRect(),p=ss(clamp((innerHeight-r.top)/(innerHeight*.75),0,1));w.style.transform=`perspective(1600px) rotateX(${((1-p)*12).toFixed(2)}deg) scale(${(.94+.06*p).toFixed(4)})`}));

/* tablet tips up as you reach it */
$$('.tab-dev').forEach(t=>watch(t,()=>{const r=t.getBoundingClientRect(),p=ss(clamp((innerHeight-r.top)/(innerHeight*.9),0,1));t.style.transform=`perspective(1600px) rotateX(${((1-p)*24).toFixed(2)}deg) scale(${(.9+.1*p).toFixed(4)})`}));

/* values: the line nearest the middle of the screen lights up */
$$('.vals ol').forEach(ol=>{const lis=$$('li',ol);watch(ol,()=>{let best=null,bd=1e9;lis.forEach(li=>{const r=li.getBoundingClientRect(),d=Math.abs(r.top+r.height/2-innerHeight*.5);if(d<bd){bd=d;best=li}});lis.forEach(li=>li.classList.toggle('on',li===best))})});
});

/* 404: Kip walks in with his bindle, stops, shakes his head, sighs and heads off fast.
   The compass in the 0 hunts while he searches, then swings to point at "Take me home" (and at "See my portfolio" while you hover it).
   Kip comes back for another lap every so often; the compass only hunts the first time. */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const {clamp,$,calm:reduce}=JV;const st=$('.nf');if(!st)return;
  const sc=$('.nf-scene',st),kip=$('.nf-kip',st),sh=$('.nf-sh',st),bub=$('.nf-bub',st),zero=$('.nf-zero',st),cn=$('.nf-zero .cn',st),
        hw=$('.nf-hw',st),home=$('.nf-home',st),port=$('.nf-port',st);
  const T={in0:.45,stop:2.9,shake0:3.15,shake1:4.35,go0:4.75,go1:7.15,find:6.2,ping:7.2,end:7.4},C=T.end+4.2,STOPX=.17,LEFT=-.14,RIGHT=1.16;
  const rp=(t,a,b)=>clamp((t-a)/(b-a),0,1),eo=t=>1-Math.pow(1-t,3);
  let W=0,KW=0,KH=0,BW=0,aims={home:0,port:0},want='home';
  function measure(){W=sc.clientWidth;KW=kip.offsetWidth;KH=kip.offsetHeight;BW=bub.offsetWidth;
    const z=zero.getBoundingClientRect(),zx=z.left+z.width/2,zy=z.top+z.height/2;
    const ang=el=>{const r=el.getBoundingClientRect();return Math.atan2(r.left+r.width/2-zx,-(r.top+r.height/2-zy))*57.2958};
    aims.home=ang(home);aims.port=ang(port)}
  /* Kip's centre as a fraction of the dock width */
  function kx(t){if(t<T.in0)return LEFT;
    if(t<T.stop){const u=rp(t,T.in0,T.stop);return LEFT+(STOPX-LEFT)*(u<.85?u/.85*.92:.92+.08*eo((u-.85)/.15))}
    if(t<T.go0)return STOPX;
    const u=rp(t,T.go0,T.go1),a=.18,f=u<a?u*u/(2*a):u-a/2;return STOPX+(RIGHT-STOPX)*f/(1-a/2)}
  function walk(t){if(t>=T.in0&&t<T.stop)return t>T.stop-.25?rp(T.stop-t,0,.25):1;if(t>=T.go0&&t<T.go1)return rp(t,T.go0,T.go0+.22);return 0}
  function drawKip(t){const x=kx(t),w=walk(t),ph=t*Math.PI*(t>T.go0?3.5:2.9);
    let bob=-Math.abs(Math.sin(ph))*.032*w,tilt=Math.sin(ph)*3.6*w,sq=1-.025*w*Math.abs(Math.cos(ph));
    if(t>=T.stop&&t<T.go0)sq*=1+.006*Math.sin(t*4.2);                         /* breathing while he stands */
    let shake=0;if(t>=T.shake0&&t<T.shake1){const u=rp(t,T.shake0,T.shake1);shake=Math.sin(u*Math.PI*6)*5*(1-u)}
    const sigh=Math.sin(Math.PI*rp(t,T.shake1-.05,T.go0));sq*=1-.05*sigh;
    const px=x*W-KW*.45;
    kip.style.transform=`translate3d(${px.toFixed(1)}px,${(bob*KH).toFixed(1)}px,0) rotate(${(tilt+shake-2.5*sigh).toFixed(2)}deg) scaleY(${sq.toFixed(3)})`;
    sh.style.transform=`translate3d(${(x*W-KH*.28).toFixed(1)}px,0,0) scaleX(${(1+bob*3).toFixed(3)})`;sh.style.opacity=(1+bob*6).toFixed(2);
    const bo=Math.min(rp(t,T.shake0+.1,T.shake0+.35),1-rp(t,T.go0-.15,T.go0+.1));
    bub.style.opacity=bo.toFixed(2);
    bub.style.transform=`translate3d(${clamp(x*W+KW*.06,8,W-BW-8).toFixed(1)}px,${((1-bo)*8).toFixed(1)}px,0) scale(${(.85+.15*bo).toFixed(3)})`}

  /* compass needle: a spring that hunts at random, then settles on the button it is told to point at */
  let ang=0,vel=0,tgt=0,nxt=0,kk=0,found=false;
  const setNeedle=(a,j)=>{cn.style.transform=`rotate(${(a+(j||0)).toFixed(2)}deg)`};
  function needle(t,dt){if(!found&&t>=T.find)found=true;
    if(!found){if(t>=nxt){kk++;tgt=(Math.random()*2-1)*150+(kk%3?40:-60)+kk*25;nxt=t+.18+Math.random()*.3}}
    else{const g=aims[want];tgt=g+Math.round((ang-g)/360)*360}
    const k=found?260:520,d=found?9:13;let n=Math.max(1,Math.ceil(dt/(1/240)));const h=dt/n;
    while(n--){vel+=(k*(tgt-ang)-d*vel)*h;ang+=vel*h}
    setNeedle(ang,found?0:Math.sin(t*70)*1.6);return found&&Math.abs(tgt-ang)<.05&&Math.abs(vel)<.05}

  if(reduce){const still=()=>{measure();drawKip(T.stop);bub.style.opacity=0;setNeedle(aims[want])};
    for(const [el,w] of [[home,'home'],[port,'port']]){el.addEventListener('pointerenter',()=>{want=w;still()});el.addEventListener('focus',()=>{want=w;still()});
      el.addEventListener('pointerleave',()=>{want='home';still()});el.addEventListener('blur',()=>{want='home';still()})}
    addEventListener('resize',still);document.fonts.ready.then(still);still();return}

  let raf=0,last=0,t0=0,pinged=false;
  function frame(now){raf=0;const dt=Math.min(.05,(now-last)/1000||0);last=now;
    const t=(now-t0)/1000;
    drawKip(t<C?t:(t-C)%C);                       /* every lap: he walks on, gives up, walks off, then a pause off screen */
    if(!pinged&&t>=T.ping){pinged=true;hw.classList.add('ping');setTimeout(()=>hw.classList.remove('ping'),3200)}
    needle(t,dt);
    raf=requestAnimationFrame(frame)}
  const point=w=>{want=w;found=true};             /* any hover or focus ends the hunt at once */
  for(const [el,w] of [[home,'home'],[port,'port']]){el.addEventListener('pointerenter',()=>point(w));el.addEventListener('focus',()=>point(w));
    el.addEventListener('pointerleave',()=>point('home'));el.addEventListener('blur',()=>point('home'))}
  addEventListener('resize',measure,{passive:true});
  measure();document.fonts.ready.then(measure);     /* the buttons move a little once the fonts arrive, so aim again then */
  JV.onReady(()=>{t0=last=performance.now();if(!raf)raf=requestAnimationFrame(frame)});
  document.addEventListener('visibilitychange',()=>{if(document.hidden){cancelAnimationFrame(raf);raf=0;st.__hid=performance.now()}
    else if(!raf){if(st.__hid){t0+=performance.now()-st.__hid;st.__hid=0}last=performance.now();raf=requestAnimationFrame(frame)}});
});
