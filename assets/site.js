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
const reduce=W.matchMedia('(prefers-reduced-motion: reduce)').matches;
const fine=W.matchMedia('(hover:hover) and (pointer:fine)').matches;
if(reduce) H.classList.add('no-motion');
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

/* smooth scroll */
let lenis=null;
function initLenis(){if(reduce||!W.Lenis)return;lenis=new W.Lenis({lerp:.1,smoothWheel:true,wheelMultiplier:1});W.__lenis=lenis;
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
function initNav(){themed=$$('[data-theme]');let tick=false;const f=()=>{tick=false;navTheme()};
  W.addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(f)}},{passive:true});
  W.__navTheme=navTheme;navTheme();setInterval(navTheme,400)}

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
    const k=$('.mm-kip [data-kip]',mm);if(k)setTimeout(()=>kipWave(k),650);
    setTimeout(()=>{const f=$('.mm-link',mm);f&&f.focus({preventScroll:true})},300)}
  function hide(){if(!open)return;open=false;const b=from&&from.isConnected&&from.getBoundingClientRect().width?from:$('.nav [data-menu]');if(b)setO(b);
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
    const subj=encodeURIComponent('Project enquiry from '+(name||'your website')),body=encodeURIComponent((msg||'Hi Joel,')+'\n\n'+name+'\n'+mail);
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
function kipWave(k,ms=1900){if(!k||reduce||!k.classList.contains('kip'))return;k.classList.remove('wave');void k.offsetWidth;k.classList.add('wave','happy');clearTimeout(k._wt);k._wt=setTimeout(()=>{if(!k.matches(':hover'))k.classList.remove('wave','happy');else k.classList.remove('wave')},ms)}
function initKip(){const bots=$$('[data-kip]');if(!bots.length)return;let mx=innerWidth/2,my=innerHeight*.4,raf=0;
  const upd=()=>{raf=0;for(const b of bots){const scr=$$('.kip-scr',b).find(x=>getComputedStyle(x).opacity!=='0')||$('.kip-scr',b);if(!scr)continue;const r=scr.getBoundingClientRect();
      if(!r.width||r.bottom<-50||r.top>innerHeight+50)continue;const dx=(mx-(r.left+r.width/2))/Math.max(260,innerWidth*.42),dy=(my-(r.top+r.height/2))/Math.max(220,innerHeight*.42);
      b.style.setProperty('--ex',clamp(dx,-1,1).toFixed(3));b.style.setProperty('--ey',clamp(dy,-1,1).toFixed(3))}};
  if(fine)addEventListener('pointermove',e=>{mx=e.clientX;my=e.clientY;if(!raf)raf=requestAnimationFrame(upd)},{passive:true});
  addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(upd)},{passive:true});
  bots.forEach(b=>{b.addEventListener('pointerenter',()=>{if(b.classList.contains('kip'))kipWave(b,1400);else b.classList.add('happy')});
    b.addEventListener('pointerleave',()=>{if(!b.classList.contains('wave'))b.classList.remove('happy')});
    b.addEventListener('click',()=>{b.classList.remove('boing');void b.offsetWidth;b.classList.add('boing');b.classList.add('happy');setTimeout(()=>b.classList.remove('boing'),800);
      if(!fine){clearTimeout(b._ht);b._ht=setTimeout(()=>b.classList.remove('happy'),1600)}})});
  upd()}

/* scroll pill: nudges you down, then offers the way back up once you are past halfway */
function initScrollPill(){const b=$('[data-scrl]');if(!b)return;H.classList.add('has-cue');let up=false,shown=false,tick=false;
  const fb=$('.ft-bottom');let lift=0;
  const f=()=>{tick=false;const max=D.documentElement.scrollHeight-innerHeight;const y=scrollY;const u=max>0&&y>max*.5;
    if(fb){const r=fb.getBoundingClientRect(),pr=b.getBoundingClientRect(),base=pr.bottom+lift;const l=r.top<base&&r.bottom>base-pr.height?Math.round(base-r.top+10):0;if(l!==lift){lift=l;b.style.setProperty('--lift',l+'px')}}
    if(u!==up){up=u;b.classList.toggle('up',up);b.setAttribute('aria-label',up?'Back to the top':'Scroll down')}};
  addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(f)}},{passive:true});
  const show=()=>{if(!shown){shown=true;b.classList.add('on')}};onReady(()=>setTimeout(show,700));
  b.addEventListener('click',()=>{if(up)scrollToY(0);else scrollToY(scrollY+innerHeight*.85)});f()}

/* cookie choice: nothing optional loads until Accept; the choice is kept for 12 months and can be changed from the footer */
const ANALYTICS={cfToken:''}; // Cloudflare Web Analytics token; leave empty and no analytics load at all
function loadAnalytics(){if(!ANALYTICS.cfToken||$('script[data-cf-beacon]'))return;const sc=D.createElement('script');sc.defer=true;sc.src='https://static.cloudflareinsights.com/beacon.min.js';
  sc.setAttribute('data-cf-beacon',JSON.stringify({token:ANALYTICS.cfToken}));D.head.appendChild(sc)}
function initConsent(){const ck=$('.ck');if(!ck)return;const KEY='jv:consent',YEAR=31536e6;
  const read=()=>{try{const v=JSON.parse(localStorage.getItem(KEY)||'null');return v&&Date.now()-v.t<YEAR?v.c:null}catch(e){return null}};
  const save=c=>{try{localStorage.setItem(KEY,JSON.stringify({c,t:Date.now()}))}catch(e){}};
  const open=()=>{ck.hidden=false;H.classList.add('ck-open');requestAnimationFrame(()=>requestAnimationFrame(()=>ck.classList.add('on')))};
  const close=()=>{ck.classList.remove('on');H.classList.remove('ck-open');setTimeout(()=>{ck.hidden=true},450)};
  $$('[data-ck]',ck).forEach(x=>x.addEventListener('click',()=>{const c=x.dataset.ck;save(c);close();if(c==='yes')loadAnalytics()}));
  $$('[data-cookie-prefs]').forEach(x=>x.addEventListener('click',open));
  const c=read();if(c==='yes')loadAnalytics();else if(c===null)onReady(()=>setTimeout(open,1300));
  W.__consent={open,read}}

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
W.JV={clamp,lerp,ramp,io,oc,ss,reduce,fine,$,$$,Smooth,Scrub,whenMedia,loadVideo,scrollToY,glider,progress,store,onReady,kipWave,get lenis(){return lenis}};

function boot(){initLenis();initReveal();initNav();initMagnetic();initMenu();initModal();initFaq();initFooter();initKip();initScrollPill();initConsent();initSkeleton();loader();
  $$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
  const run=f=>{try{f(W.JV)}catch(e){console.error(e)}};
  (W.__scenes||[]).forEach(run);W.__scenes={push:run}}
/* site.js is deferred and the scene files are appended after this one, so start on DOMContentLoaded
   (it fires only after every deferred script has run); 'load' is a fallback, the flag stops a double start */
let booted=false;const start=()=>{if(booted)return;booted=true;boot()};
if(D.readyState==='complete')setTimeout(start,0);else{D.addEventListener('DOMContentLoaded',start,{once:true});W.addEventListener('load',start,{once:true})}
})();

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
  const FACE={l:.555208,t:.277778,w:.193229,h:.185185};
  const mqTall=W.matchMedia('(max-aspect-ratio: 1/1)');
  let Wd=0,Ht=0,fcx=0,fcy=0,fW=1,fH=1,S=5,tall=false,TX=[0,0,0,0],cbox=null,FR={l:0,t:0,r:0,b:0},CK={x:0,y:0,rd:0,rr:0},LPS=[];
  let CWb=300,CHb=188,slot=[],wc=300,ws=200,cw=230,R=900,stepPx=260,stepDeg=17;
  function measure(){
    Wd=stage.clientWidth;Ht=stage.clientHeight;tall=mqTall.matches;
    const ar=16/9,bw=Math.max(Wd,Ht*ar),bh=Math.max(Ht,Wd/ar),bx=(Wd-bw)/2,by=(Ht-bh)/2;
    const fw=FACE.w*bw,fhh=FACE.h*bh;fW=fw;fH=fhh;fcx=bx+FACE.l*bw+fw/2;fcy=by+FACE.t*bh+fhh/2;
    /* the board's frame and hood around the face centre, so the nav can turn light-on-dark once the frame sits behind the logo */
    const ox=.651823,oy=.37037;FR={l:(1048/1920-ox)*bw,t:(266/1080-oy)*bh,r:(1465/1920-ox)*bw,b:(526/1080-oy)*bh};
    CK={x:(1054/1920-ox)*bw,y:(288/1080-oy)*bh,rd:43/1920*bw,rr:51/1920*bw};
    const lg=$('.nav .brand');if(lg){const r=lg.getBoundingClientRect(),y=r.top+r.height/2;LPS=[[r.left+6,y],[r.left+r.width/2,y],[r.right-6,y]]}
    S=Math.min(Math.max(Wd/fw,Ht/fhh)*1.02,(.72*Ht)/(.66*fhh));
    /* where each tile has to slide so the four glyphs sit like the wordmark (the compass tile grows 1.22x) */
    const th=tiles[0].offsetHeight,F=th*.7;
    let ms=$('.hx-ms',face);
    if(!ms){ms=D.createElement('span');ms.className='wm hx-ms';ms.innerHTML='<span>j</span><span class="wm-o">'+CMP+'</span><span>e</span><span>l</span>';face.appendChild(ms)}
    ms.style.fontSize=F+'px';
    const k=Array.from(ms.children),mw=ms.offsetWidth,fl=face.clientWidth,ow=k[1].offsetWidth+.075*F,spread=.11*ow;
    TX=k.map((c,i)=>{const tgt=fl/2-mw/2+c.offsetLeft+c.offsetWidth/2+(i===0?-spread:i===1?0:spread);
      const cur=tiles[i].offsetLeft+tiles[i].offsetWidth/2+(i===1?.0075*F:0);return tgt-cur});
    /* cards */
    if(!tall){wc=Math.min(.25*Wd,.42*Ht/.625);ws=wc*.68;cw=wc*.76;R=Ht*1.05;stepDeg=17;
      slot=[[.5,.25],[.765,.52],[.5,.79],[.235,.52]];stepPx=R*Math.sin(stepDeg*Math.PI/180)}
    else{wc=Math.min(.74*Wd,.36*Ht/.625);ws=wc*.86;cw=Math.min(.4*Wd,.2*Ht/.625);R=0;
      slot=[[.29,.33],[.71,.33],[.71,.55],[.29,.55]];stepPx=Wd*.8}
    CWb=wc;CHb=wc*.625;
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
      return {x:Wd/2+Math.sin(r)*R,y:Ht*1.5-Math.cos(r)*R,w:lerp(wc,ws,Math.min(1,a)),rot:off*stepDeg*.55,op:a<=2?1:clamp(3-a,0,1),z:100-Math.round(a*10)}}
    return {x:Wd/2+off*Wd*.8,y:Ht*.42,w:lerp(wc,ws,Math.min(1,a)),rot:off*2.5,op:a<=1?1:clamp(2-a,0,1),z:100-Math.round(a*10)}}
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
    [T.wind0+.3,T.rel0+.3,'02 · Make','Then I build the page, the post and the ad that <em>answer</em> it.'],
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
    put(copy,'opacity',f2(co));put(copy,'transform',`translate3d(${f2(-cp*40)}px,-50%,0)`);put(copy,'visibility',co>0?'visible':'hidden');put(haze,'opacity',f2(co));
    /* dark */
    const dk=reduce?(t>0?1:0):ramp(t,T.push1-.25,T.push1);
    put(dark,'opacity',f2(dk));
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

/* Five-skills deck: dealt hand -> fanned row -> flip-through (desktop stage) or stacked cards (phone) */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
document.querySelectorAll('.dk').forEach(root=>deck(root,JV));
function deck(root,JV){
  const {clamp:c,lerp:x,io:h,oc:m,ss:g,scrollToY}=JV;
  const stage=root.querySelector('.dk-stage'),slots=Array.from(root.querySelectorAll('.dk-slot')),cards=Array.from(root.querySelectorAll('.dk-card')),r=cards.length;
  if(!stage||!r||slots.length!==r||JV.reduce)return;
  const imgs=cards.map(e=>e.querySelector('.dk-art img')),dims=cards.map(e=>e.querySelector('.dk-dim')),bodies=cards.map(e=>e.querySelector('.dk-body')),
    glares=cards.map(e=>e.querySelector('.dk-glare')),tags=cards.map(e=>e.querySelector('.dk-tag')),backs=cards.map(e=>Array.from(e.querySelectorAll('.dk-bk > *')));
  const zk=cards.map((e,t)=>-t),zs=cards.map(()=>-1),order=cards.map((e,t)=>t);
  const shs=Array.from(root.querySelectorAll('.dk-sh')),night=root.querySelector('.dk-night'),glow=root.querySelector('.dk-glow'),intro=root.querySelector('.dk-intro-in'),
    hud=root.querySelector('.dk-hud'),bar=root.querySelector('.dk-bar i'),roll=root.querySelector('.dk-roll > span'),sr=root.querySelector('.dk-sr'),rail=Array.from(root.querySelectorAll('.dk-rail button')),railBox=root.querySelector('.dk-rail');
  const RAD=Math.PI/180,O=Math.max(0,r-1),P=(r-1)/2,I=2.05+.9*O+.45;
  let mode='',T=0,K=0,Hh=0,Y=0,z=0,X=0,D=.9,G=40,U=-1,J=-2,V=0,Q=NaN,t0=-1,Ws=0,Zw=false,inView=false,raf=0,need=true;
  const pt={x:0,y:0,tx:0,ty:0,g:0,tg:0};
  const lerpA=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
  const hand=(e,t,s)=>{const a=5*Math.sin(.9*t),i=.6*Math.sin(.6*t+.25*e);return[X-(1-s)*40,G+a-(1-s)*(1.1*K+60*e),(1-s)*200,56-(1-s)*30,0,-22+.9*e+i+(1-s)*(24-6*e),D,-10*e]};
  const fan=e=>{const t=e-P;return[t*Ws,34+t*t*9,40-40*e,8,-4*t,32/Math.max(1,r-1)*t,.8,0]};
  const flat=[0,0,0,0,0,0,1,0];
  const css=e=>`translate3d(${e[0].toFixed(1)}px,${e[1].toFixed(1)}px,${e[2].toFixed(1)}px) rotateY(${e[4].toFixed(2)}deg) rotateX(${e[3].toFixed(2)}deg) rotateZ(${e[5].toFixed(2)}deg) translateZ(${e[7].toFixed(1)}px) scale(${e[6].toFixed(4)})`;
  const next=e=>[.31*T+(e-1)*T*.052,14+(e-1)*10,-250-(e-1)*120,3,-32,3+(e-1)*1.6,.84,0];
  const prev=e=>[-(.31*T+(e-1)*T*.05),18+(e-1)*6,-270-(e-1)*110,3,212,-4-(e-1)*2.2,.84,0];
  const pose=e=>{const s=Math.abs(e);if(s>=1)return e>0?next(s):prev(s);const a=h(s),i=Math.sin(Math.PI*s);let t;
    if(e>=0){t=lerpA(flat,next(1),a);t[4]-=42*i;t[2]+=90*i;t[3]+=7*i;t[1]-=18*i}else{t=lerpA(flat,prev(1),a);t[2]-=30*i;t[1]-=34*i;t[5]-=4*i}return t};
  function measure(){
    K=innerHeight;T=Math.min(stage.clientWidth,1376);Hh=cards[0].offsetHeight;Y=.07*cards[0].offsetWidth;z=slots[0].offsetHeight;
    const s=.8*cards[0].offsetWidth;Zw=.31*T>.95*cards[0].offsetWidth;Ws=r>1?c((.82*T-s)/(r-1),.42*s,.62*s):0;X=.2*T;D=.9;G=40;
    if(mode!=='stage')return;
    const box=root.querySelector('.dk-intro')||stage,pad=parseFloat(getComputedStyle(box).paddingLeft)||0,sr0=stage.getBoundingClientRect(),br=box.getBoundingClientRect(),keep=cards.map(e=>e.style.transform);
    const bounds=()=>{let l=1/0,rr=-1/0,tp=1/0,bt=-1/0;cards.forEach((e,i)=>{e.style.transform=css(hand(i,0,1));const n=e.getBoundingClientRect();l=Math.min(l,n.left);rr=Math.max(rr,n.right);tp=Math.min(tp,n.top);bt=Math.max(bt,n.bottom)});return{l,r:rr,w:rr-l,h:bt-tp,cy:(tp+bt)/2}};
    let hx=br.left+pad;root.querySelectorAll('.dk-intro-in h2, .dk-intro-in p').forEach(e=>{const rg=document.createRange();rg.selectNodeContents(e);hx=Math.max(hx,rg.getBoundingClientRect().right)});
    const mr=br.right-pad,gap=c(.07*T,72,180),b0=bounds();
    if(Number.isFinite(b0.w)&&b0.w>0){const top=sr0.top+.13*K,bot=sr0.top+.95*K;D=.9*c(Math.min((mr-hx-gap)/b0.w,(bot-top)/b0.h),.85,1.5);const b1=bounds();X+=mr-b1.r;G+=(top+bot)/2-b1.cy}
    cards.forEach((e,i)=>e.style.transform=keep[i]);
  }
  function reset(){[...cards,...imgs,...dims,...bodies,...tags,...backs.flat(),...glares,...shs,night,glow,intro,hud,bar,roll].forEach(e=>{if(e){e.style.transform='';e.style.opacity=''}});
    cards.forEach(e=>e.classList.remove('is-front'));slots.forEach((e,t)=>{e.style.zIndex='';zs[t]=-1});hud&&hud.classList.remove('on');rail.forEach(e=>e.removeAttribute('aria-current'));
    if(stage.getAttribute('data-theme')!=='light')stage.setAttribute('data-theme','light');U=-1;J=-2;root.style.height=''}
  function setFront(e){if(e===J)return;J=e;cards.forEach((t,s)=>t.classList.toggle('is-front',s===e));rail.forEach((t,s)=>t.setAttribute('aria-current',s===e?'true':'false'));
    const t=Math.max(0,e);if(roll)roll.style.transform=`translate3d(0,${-t}em,0)`;if(sr)sr.textContent=`Skill ${t+1} of ${r}`;if(gl)gl.to(e>=0?rail[e]:null)}
  function stageFrame(now,dt){
    if(t0<0)t0=now;const b=(now-t0)/1000,R=root.getBoundingClientRect().top;
    if(Number.isNaN(Q)&&R<.6*K)Q=R<0?now-5000:now;
    const Te=Number.isNaN(Q)?0:(now-Q)/1000,Wt=c(-R/K,0,I);
    if(U<0)U=Wt;U+=(Wt-U)*(1-Math.pow(.87,dt/16.7));if(Math.abs(Wt-U)<4e-4)U=Wt;
    const Yp=c((U-.35)/.9,0,1),Zp=c((U-1.25)/.8,0,1),Xp=c((U-2.05)/.9,0,O),Df=Math.floor(Xp),Gp=Df>=O?O:Df+h(c((Xp-Df-.38)/.62,0,1));
    pt.x+=(pt.tx-pt.x)*.1;pt.y+=(pt.ty-pt.y)*.1;pt.g+=(pt.tg-pt.g)*.1;
    for(let e=0;e<r;e++){
      const te=m(c((Te-.15-(r-1-e)*.09)/.9,0,1)),s=g(c(1.35*Yp-.07*e,0,1)),a=h(c(1.3*Zp-.06*e,0,1)),p=e-Gp,y=Math.abs(p);
      const j=lerpA(lerpA(hand(e,b,te),fan(e),s),pose(p),a),E=a*Math.max(0,1-2.5*y);j[3]+=pt.y*E;j[4]+=pt.x*E;cards[e].style.transform=css(j);
      if(dims[e])dims[e].style.opacity=(a*Math.min(.74,.66*y)+.12*(e?1:0)*(1-s)).toFixed(3);
      if(bodies[e])bodies[e].style.opacity=x(e===0?1:0,g(c(1-3*y,0,1)),a).toFixed(3);
      if(tags[e])tags[e].style.opacity=x(e===0?1:0,c((Zw?1.6:1)-y*(Zw?.9:2.4),0,1),a).toFixed(3);
      const bo=(c((1.3-y)/.3,0,1)*a).toFixed(3);backs[e].forEach(t=>t.style.opacity=bo);
      zk[e]=x(-e,-y+.001*(p>0?1:0),a);
      const ry=(j[4]%360+540)%360-180,ix=-(16*(Math.abs(ry)<90?c(ry/45,-1.3,1.3):0))+pt.x*E*1.2,iy=9*c(-p,-2,2)*a+(1-a)*s*(e-P)*4-pt.y*E*1.2;
      if(imgs[e])imgs[e].style.transform=`translate3d(${ix.toFixed(1)}px,${iy.toFixed(1)}px,0)`;
      if(glares[e]){glares[e].style.opacity=(pt.g*E).toFixed(3);if(E>0)glares[e].style.transform=`translate3d(${(2.4*pt.x).toFixed(1)}%,${(-3*pt.y).toFixed(1)}%,0)`}
      const sh=shs[e];if(sh){const a2=1800/(1800-j[2]),sx=j[0]*a2,sy=(j[1]+Hh/2*j[6]*Math.abs(Math.cos(j[3]*RAD))+14)*a2,n=j[6]*a2*Math.max(.3,Math.abs(Math.cos(j[4]*RAD))),o=Math.max(0,j[2])/160,op=x(.85*(e===0?1:0),.6*Math.min(1,a2*a2),s)*(1-.35*o)*te;
        sh.style.opacity=op.toFixed(3);sh.style.transform=`translate3d(${sx.toFixed(1)}px,${sy.toFixed(1)}px,0) scale(${(n*(1+.25*o)*x(1.12,1,s)).toFixed(3)},${(x(2.6,1,s)*(1+.4*o)).toFixed(3)})`}
    }
    order.sort((a,b)=>zk[a]-zk[b]);order.forEach((e,t)=>{if(zs[e]!==t+1){zs[e]=t+1;slots[e].style.zIndex=String(t+1)}});
    const Vi=1-g(c((U-.05)/.4,0,1));if(intro){intro.style.opacity=Vi.toFixed(3);intro.style.transform=`translate3d(0,${(-90*(1-Vi)).toFixed(1)}px,0)`}
    const nt=g(c((U-.5)/1,0,1));if(night)night.style.opacity=nt.toFixed(3);
    const th=nt>.5?'dark':'light';if(stage.getAttribute('data-theme')!==th){stage.setAttribute('data-theme',th);window.__navTheme&&window.__navTheme()}
    if(glow)glow.style.opacity=(Zp*(.85+.15*Math.sin(1.4*b))).toFixed(3);
    const hu=g(c((U-1.55)/.5,0,1));if(hud){hud.style.opacity=hu.toFixed(3);hud.classList.toggle('on',hu>.5)}
    if(bar)bar.style.transform=`scaleX(${c((U-2.05+.45)/(.9*(O+.5)),0,1).toFixed(4)})`;
    setFront(Zp>.55?Math.round(Gp):-1);
    const moving=Math.abs(pt.tx-pt.x)+Math.abs(pt.ty-pt.y)+Math.abs(pt.tg-pt.g)>.01;
    return Number.isNaN(Q)||Te<2||Math.abs(Wt-U)>4e-4||U<1.25||moving;
  }
  function deckFrame(){
    const tops=slots.map(e=>e.getBoundingClientRect().top);
    for(let t=0;t<r;t++){const s=78+9*t,a=c((K-tops[t])/(K-s-.16*K),0,1),d=m(a),hh=t<r-1?c((K-tops[t+1])/(K-s-9),0,1):0,gg=t%2?1:-1;
      cards[t].style.transform=`translate3d(0,${(-14*hh).toFixed(1)}px,${(-150*(1-d)-70*hh).toFixed(1)}px) rotateY(${(gg*(1-d)*52).toFixed(2)}deg) rotateX(${((1-d)*14).toFixed(2)}deg) rotateZ(${(-gg*(1-d)*4).toFixed(2)}deg) scale(${(1-.06*hh).toFixed(4)})`;
      if(dims[t])dims[t].style.opacity=(.55*hh+(1-d)*.25).toFixed(3);
      const nb=t<r-1?tops[t+1]:1/0;if(bodies[t])bodies[t].style.opacity=c((nb-(tops[t]+z-Y))/40,0,1).toFixed(3);if(tags[t])tags[t].style.opacity=c((nb-(tops[t]+56))/40,0,1).toFixed(3);
      if(imgs[t])imgs[t].style.transform=`translate3d(${(gg*(1-d)*18).toFixed(1)}px,${(-(1-a)*26+14*hh).toFixed(1)}px,0)`}
    return false}
  let lastT=0;
  function loop(now){raf=0;if(!inView)return;const dt=Math.min(64,now-(lastT||now));lastT=now;need=mode==='stage'?stageFrame(now,dt):deckFrame();if(need)raf=requestAnimationFrame(loop)}
  function kick(){if(!raf&&inView){lastT=0;raf=requestAnimationFrame(loop)}}
  function setMode(){const nm=innerWidth>820?'stage':'deck';if(nm!==mode){reset();mode=nm;root.classList.toggle('is-stage',mode==='stage');root.classList.toggle('is-deck',mode==='deck');
      if(mode==='stage')root.style.height=((I+1)*100)+'vh'}
    measure();need=true;kick()}
  new IntersectionObserver(([e])=>{inView=e.isIntersecting;if(inView)kick()},{rootMargin:'200px 0px'}).observe(root);
  addEventListener('scroll',kick,{passive:true});
  let rt=0;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(setMode,120)});
  // pointer tilt + glare on the front card
  if(JV.fine)cards.forEach(card=>{card.addEventListener('pointermove',e=>{if(mode!=='stage'||!card.classList.contains('is-front'))return;const b=card.getBoundingClientRect(),a=c((e.clientX-b.left)/b.width*2-1,-1,1),i=c((e.clientY-b.top)/b.height*2-1,-1,1);pt.tx=11*a;pt.ty=-8*i;pt.tg=1;kick()});
    card.addEventListener('pointerleave',()=>{pt.tx=pt.ty=pt.tg=0;kick()})});
  // click the front card = open it; rail jumps to a card
  cards.forEach(card=>card.addEventListener('click',e=>{if(e.target.closest('a'))return;if(mode==='stage'&&!card.classList.contains('is-front'))return;const a=card.querySelector('.dk-go');if(a)a.click()}));
  rail.forEach((b,i)=>b.addEventListener('click',()=>{const top=root.getBoundingClientRect().top+scrollY;scrollToY(top+(2.05+.9*(i+.15))*innerHeight)}));
  const gl=railBox?JV.glider(railBox,'button','aria-current'):null;
  setMode();
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{measure();kick()});
}
});

/* Ferry ride: the ferry crosses a parallax Kingston harbour, docks at five stops, then heads for Wolfe Island at golden hour.
   Everything moves with transform and opacity only; progress is a pure function of scroll, so scrubbing back is exact. */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.rd');if(!root)return;
const {clamp:d,io,oc,ss,ramp,Smooth}=JV;const c=t=>io(d(t,0,1));
if(JV.reduce){root.classList.add('reduce');return}
const q=k=>root.querySelector(`[data-rd="${k}"]`);
const stage=q('stage'),card=q('card'),mk=q('mk'),fill=q('fill'),hint=q('hint'),world=q('world'),shore=q('shore'),clouds=q('clouds'),
  rip1=q('rip1'),rip2=q('rip2'),ferry=q('ferry'),pitch=q('pitch'),wake=q('wake'),trail=q('trail'),bow=q('bow'),warm=q('warm'),
  end=q('end'),endbg=q('endbg'),stern=q('stern'),vw=q('vw');
const stops=JSON.parse(q('data').textContent),N=stops.length,LAST=N-1;
const dots=Array.from(root.querySelectorAll('.rd-dot'));
const pier0=root.querySelector('.rd-pier'),track=root.querySelector('.rd-track');
const f={bul:q('bul'),title:q('title'),note:q('note'),desc:q('desc'),get:q('get'),art:q('art')};

/* timeline (fractions of the pinned scroll) */
const A0=.06,DW=.07,TR=.10,LEG=DW+TR;
const DEP0=A0+LAST*LEG+DW,DEP1=DEP0+.07;      // .81 -> .88: ferry leaves the last stop and the frame
const X0=DEP0+.05,X1=X0+.03;                  // .86 -> .89: cut to the stern view over the lake
const PCMAX=LAST+.2;

/* measured layout */
let W=1,H=1,G=1,anchor=0,fw=0,shoreRun=0,trackW=0;
function measure(){W=stage.clientWidth||innerWidth;H=stage.clientHeight||innerHeight;const u=pier0.offsetHeight||H*.4;G=3.4*u;
  anchor=W*(W<=760?.5:.6);fw=ferry.offsetWidth;shoreRun=Math.max(0,shore.offsetWidth-W);trackW=track.clientWidth;last.clear()}

/* where the ferry (pf) and camera (pc) are, in stop units; s = speed 0..1, a = pitch drive -1..1 */
const S={pf:0,pc:0,s:0,a:0};
function state(h){
  if(h<A0){const t=h/A0;S.pf=-.62*(1-oc(t));S.pc=0;S.s=(1-t)*(1-t);S.a=-.6*Math.sin(Math.PI*t);return S}
  if(h<DEP0){const k=Math.min(LAST-1,Math.floor((h-A0)/LEG)),l=h-A0-k*LEG;
    if(l<DW||k>=LAST){S.pf=S.pc=Math.min(k,LAST);S.s=0;S.a=0;return S}
    const t=d((l-DW)/TR,0,1);S.pf=k+io(t);S.pc=S.pf-.045*W*Math.sin(2*Math.PI*t)/G;S.s=t<.5?4*t*t:4*(1-t)*(1-t);S.a=Math.sin(2*Math.PI*t);return S}
  const t=d((h-DEP0)/(DEP1-DEP0),0,1);S.pf=LAST+1.25*t*t;S.pc=LAST+.2*ss(t);S.s=Math.min(1,1.6*t);S.a=.8*Math.sin(Math.PI*t/2);return S}

/* write a style only when it changed */
const last=new Map();
function set(el,p,v){const k=el;let m=last.get(k);if(!m){m={};last.set(k,m)}if(m[p]!==v){m[p]=v;el.style[p]=v}}
const px=n=>n.toFixed(1)+'px',fx=(n,k=3)=>n.toFixed(k);
const mod=(a,n)=>((a%n)+n)%n;

let shown=-1;
function show(i){const s=stops[i];if(!s)return;f.bul.textContent=String(i+1).padStart(2,'0');f.title.textContent=s.title;
  f.note.textContent=s.note||'';f.note.hidden=!s.note;f.desc.textContent=s.desc;f.get.lastElementChild.textContent=s.get;f.art.innerHTML=s.art||''}

function paint(h){
  const {pf,pc,s,a}=state(h),cx=pc*G;
  set(world,'transform',`translate3d(${px(anchor-cx)},0,0)`);
  set(clouds,'transform',`translate3d(${px(-cx*.025)},0,0)`);
  set(shore,'transform',`translate3d(${px(-d(pc/PCMAX,0,1)*shoreRun)},-77.5%,0)`);
  set(rip1,'transform',`translate3d(${px(-mod(cx*.55,640))},0,0)`);
  set(rip2,'transform',`translate3d(${px(-mod(cx*1.35,900))},0,0)`);
  const fx0=anchor+(pf-pc)*G-fw/2,ft=`translate3d(${px(fx0)},0,0)`;
  set(ferry,'transform',ft);set(wake,'transform',ft);
  set(pitch,'transform',`rotate(${fx(-1.1*a,3)}deg)`);
  set(trail,'opacity',fx(s));set(trail,'transform',`scaleX(${fx(.3+.7*s)})`);set(bow,'opacity',fx(.9*s));
  // station card: content swaps while it is invisible between stops
  const k=d(Math.round(pf),0,LAST),r=1-c(Math.abs(pf-k)/.22);
  if(k!==shown){shown=k;show(k)}
  set(card,'opacity',fx(r));set(card,'transform',`translate3d(0,${px((1-r)*40)},0)`);set(card,'pointerEvents',r>.5?'':'none');
  const m=d(pf/LAST,0,1);set(fill,'transform',`scaleX(${fx(m,4)})`);set(mk,'transform',`translate3d(${px(m*trackW)},0,0)`);
  dots.forEach((e,i)=>{const on=i<=pf+.05;if(e.classList.contains('on')!==on)e.classList.toggle('on',on)});
  set(hint,'opacity',fx(1-c(h/.03)));
  set(warm,'opacity',fx(ss(ramp(h,.72,.88))));
  // golden-hour ending: cut to the stern view, then the ferry shrinks toward Wolfe Island
  const e1=io(ramp(h,X0,X1));set(end,'opacity',fx(e1));set(end,'visibility',e1>0?'visible':'hidden');
  if(e1>0){set(endbg,'transform',`scale(${fx(1.07-.07*oc(ramp(h,X0,1)),4)})`);
    const sc=1/(1+9*ss(ramp(h,DEP1,1))),hz=.502*H,yb=hz+(1.04*H-hz)*sc+(1-oc(ramp(h,X0,X1+.02)))*.2*H;
    set(stern,'transform',`translate3d(-50%,${px(yb-H)},0) scale(${fx(sc,4)})`);
    const vis=d((H-yb)/(.12*H),0,1);set(vw,'opacity',fx(.9*vis));
    if(vis>0)set(vw,'transform',`translate3d(0,${px(yb)},0) scaleY(${fx((H-yb)/H,4)})`)}}

const sm=new Smooth(9);
let raf=0,on=false,t0=0,K=-1,cur=-1;
function frame(t){raf=on?requestAnimationFrame(frame):0;const dt=Math.min(.1,Math.max(0,(t-(t0||t))/1000));t0=t;
  const b=root.getBoundingClientRect(),inn=Math.round(1000*c(1-b.top/(.9*innerHeight)))/1000;
  if(inn!==K){K=inn;stage.style.setProperty('--in',String(inn));stage.classList.toggle('full',inn>=1)}
  const span=root.offsetHeight-innerHeight,h=span>0?d(-b.top/span,0,1):0,v=sm.step(h,dt);
  if(v!==cur){cur=v;paint(v)}}
function kick(){if(on&&!raf){t0=0;raf=requestAnimationFrame(frame)}}
measure();
if('ResizeObserver' in window)new ResizeObserver(()=>{measure();cur=-1;kick()}).observe(stage);else addEventListener('resize',()=>{measure();cur=-1});
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on){cur=-1;kick()}},{rootMargin:'400px 0px'}).observe(root);
paint(0);
});

/* Shop scene: fly from the whole city to one shop door, then into the phone screen where the search happens */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.sc');if(!root)return;
const {clamp:o,ramp:c,ss:d}=JV;
const q=k=>root.querySelector(`[data-sc="${k}"]`);
const fly=q('fly'),plate=q('plate'),cam=q('cam'),vid=q('video'),screen=q('screen'),ui=q('screen-ui'),typed=q('typed'),hit=q('hit'),copy=q('copy'),shade=q('shade'),hint=q('hint'),alt=q('alt'),cap=q('cap');
const alts=Array.from(root.querySelectorAll('[data-sc-alt]'));
const SD=JSON.parse(root.dataset.screen),SP=root.dataset.screenP?JSON.parse(root.dataset.screenP):SD,PQ=root.dataset.pq||'',QUERY=root.dataset.query||'',DD=parseFloat(root.dataset.door)||5.9,DP=parseFloat(root.dataset.doorP)||DD,PIN=parseFloat(root.dataset.pin)||.5;
// phones (PQ) get the tall 9:16 flight with its own laptop screen rect; the CSS swaps the plate ratio and poster with the same query
const isP=()=>!!PQ&&matchMedia(PQ).matches;let P=isP(),S=P?SP:SD,DOOR=P?DP:DD;
const srcs=Array.from(vid.querySelectorAll('source[data-src]')).map(s=>[s.dataset.src,s.media]);let vP=P;
if(JV.reduce){root.classList.add('reduce');typed.textContent=QUERY;return}
root.classList.add('live');vid.muted=true;
let dur=0;const md=()=>{dur=vid.duration||0};vid.addEventListener('loadedmetadata',md);if(vid.readyState>=1)md();
let pend=-1,lastF=-1,target=-1,playing=false,block=0;
const seek=t=>{if(vid.seeking){pend=t;return}pend=-1;if(Math.abs(vid.currentTime-t)>.004)vid.currentTime=t};
vid.addEventListener('seeked',()=>{if(pend>=0)seek(pend);root.classList.add('vid')});
vid.addEventListener('playing',()=>root.classList.add('vid'));
const pause=()=>{if(!vid.paused)vid.pause();playing=false};vid.addEventListener('ended',()=>{playing=false});
function setTime(e){target=e;if(!dur)return;const a=e-vid.currentTime;
  if(performance.now()>=block&&!vid.seeking&&a>.0625&&a<1.2){const r=o(6*a,.5,6);if(Math.abs(vid.playbackRate-r)>.04)vid.playbackRate=r;lastF=-1;if(vid.paused&&!playing){playing=true;vid.play().catch(()=>{playing=false;block=performance.now()+4000})}return}
  if(Math.abs(a)<=.0625){if(playing||!vid.paused)pause();return}
  pause();const t=Math.max(0,Math.floor(24*e));if(t!==lastF){lastF=t;seek(Math.min(dur-.03,(t+.5)/24))}}
let pw=0,ph=0,sw=0,sh=0;const measure=()=>{const p=isP();if(p!==P){P=p;S=P?SP:SD;DOOR=P?DP:DD;
    if(asked&&vP!==P){vP=P;const u=(srcs.find(([,m])=>!m||matchMedia(m).matches)||[])[0];if(u){root.classList.remove('vid');pause();dur=0;lastF=-1;pend=-1;vid.src=u;vid.load()}}}
  pw=plate.offsetWidth;ph=plate.offsetHeight;sw=root.clientWidth;sh=fly.querySelector('.sc-stage').clientHeight};
function paint(e){
  const t=d(c(e,.02,.1));copy.style.opacity=(1-t).toFixed(3);copy.style.transform=`translate3d(0,${(-60*t).toFixed(1)}px,0)`;copy.style.visibility=t>=1?'hidden':'';
  shade.style.opacity=(1-d(c(e,.03,.14))).toFixed(3);hint.style.opacity=(1-d(c(e,0,.03))).toFixed(3);
  setTime(dur?(e<=.42?DOOR*d(c(e,.04,.42)):e<=.5?DOOR:DOOR+(dur-.05-DOOR)*d(c(e,.5,.74))):0);
  const pin=(PIN*100+(50-PIN*100)*d(c(e,.04,.24)))/100,x=o(sw/2-pin*pw,sw-pw,0);plate.style.transform=`translate3d(${x.toFixed(1)}px,-50%,0)`;
  const scW=S.width/100*pw,scH=S.height/100*ph;ui.style.paddingInline=`calc(8cqw + ${Math.max(0,(scW-.92*sw)/2).toFixed(0)}px)`;
  const A=c(e,.74,.8);screen.style.opacity=d(o(A/.4,0,1)).toFixed(3);
  const n=Math.round(QUERY.length*c(A,.2,.8));if(typed.textContent.length!==n)typed.textContent=QUERY.slice(0,n);hit.classList.toggle('on',A>=.85);
  const k=c(e,.84,1);
  if(k>0){const cx=x+(S.left+S.width/2)/100*pw,cy=sh/2-ph/2+(S.top+S.height/2)/100*ph,a=k*k*(3-2*k),sc=1+(1.04*Math.max(sw/scW,sh/scH)-1)*Math.pow(a,1.6);
    cam.style.transformOrigin=`${cx}px ${cy}px`;cam.style.transform=`translate3d(${((sw/2-cx)*a).toFixed(1)}px,${((sh/2-cy)*a).toFixed(1)}px,0) scale(${sc.toFixed(4)})`;ui.style.opacity=(1-d(c(k,.15,.5))).toFixed(3)}
  else{cam.style.transform='';ui.style.opacity=''}
  const L=e<.16?0:e<.4?1:e<.58?2:3;alts.forEach((a,i)=>a.classList.toggle('on',i<=L));
  if(alt)alt.style.opacity=(1-d(c(e,.8,.86))).toFixed(3);if(cap)cap.style.opacity=(1-d(c(e,.9,.96))).toFixed(3)}
const prog=()=>{const r=fly.getBoundingClientRect(),t=r.height-sh;return t>0?o(-r.top/t,0,1):0};
let raf=0,on=false,last=-1,asked=false;
function loop(){raf=on?requestAnimationFrame(loop):0;const e=prog();if(playing&&target>=0)setTime(target);if(e!==last){last=e;paint(e)}}
new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!asked){asked=true;vP=isP();JV.loadVideo(vid)}if(on&&!raf){measure();last=-1;raf=requestAnimationFrame(loop)}if(!on)pause()},{rootMargin:'300px 0px'}).observe(fly);
addEventListener('resize',()=>{measure();last=-1});
measure();paint(prog());
});

/* Work archive: filter chips (gliding pill), search that unrolls from its icon, grid/list toggle that squashes */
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
if(chips){const gl=JV.glider(chips,'button','aria-pressed');chips.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;kind=b.dataset.kind;chips.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));gl&&gl.to(b);apply()})}
// search expand: the icon unrolls into a field and slides aside
const se=root.querySelector('.wa-search'),inp=se&&se.querySelector('input'),sbtn=se&&se.querySelector('button');
if(se){const open=()=>{se.classList.add('open');sbtn.setAttribute('aria-expanded','true');setTimeout(()=>inp.focus({preventScroll:true}),JV.reduce?0:220)};
  const close=()=>{if(inp.value)return;se.classList.remove('open');sbtn.setAttribute('aria-expanded','false')};
  sbtn.addEventListener('click',()=>{se.classList.contains('open')&&!inp.value?close():open()});
  inp.addEventListener('input',()=>{term=inp.value.trim().toLowerCase();apply()});
  inp.addEventListener('blur',()=>setTimeout(close,120));
  inp.addEventListener('keydown',e=>{if(e.key==='Escape'){inp.value='';term='';apply();close();sbtn.focus()}})}
// grid/list toggle: the knob stretches as it slides, then lands round
const tg=root.querySelector('.wa-toggle');
if(tg){const knob=tg.querySelector('i');tg.addEventListener('click',()=>{const list=tg.getAttribute('aria-checked')!=='true';tg.setAttribute('aria-checked',String(list));root.classList.toggle('as-list',list);
  if(!JV.reduce&&knob){knob.getAnimations().forEach(a=>a.cancel());const w=tg.clientWidth-knob.offsetWidth-8,from=list?0:w,to=list?w:0;
    knob.animate([{transform:`translateX(${from}px) scaleX(1)`},{transform:`translateX(${(from+to)/2}px) scaleX(1.55)`,offset:.45},{transform:`translateX(${to}px) scaleX(.92)`,offset:.8},{transform:`translateX(${to}px) scaleX(1)`}],{duration:520,easing:'cubic-bezier(.3,.7,.2,1)',fill:'forwards'})}
  else if(knob){knob.style.transform=list?`translateX(${tg.clientWidth-knob.offsetWidth-8}px)`:''}
  items.forEach((it,i)=>{if(!it.hidden&&!JV.reduce)it.animate([{opacity:.2,transform:'translateY(10px)'},{opacity:1,transform:'none'}],{duration:380,delay:i*30,easing:'cubic-bezier(.2,.7,.2,1)'})})})}
apply();
});

/* About: the vector Kingston scene draws itself frame by frame as you scroll, then the billboard lights up with Joel's poster */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.ab-hero');if(!root)return;
const cv=root.querySelector('canvas'),ctx=cv.getContext('2d'),dim=root.querySelector('.ab-dim'),board=root.querySelector('.ab-board'),copy=root.querySelector('.ab-copy');
const N=+root.dataset.frames||91,base=root.dataset.base,frames=new Array(N);let loaded=0,shown=-1,W=0,H=0,dpr=1;
const src=i=>`${base}f${String(i+1).padStart(3,'0')}.webp`;
function load(i){if(frames[i])return frames[i];const im=new Image();im.decoding='async';im.onload=()=>{loaded++;if(shown<0||Math.abs(i-want)<Math.abs(shown-want))draw(true)};im.src=src(i);frames[i]=im;return im}
function size(){dpr=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);shown=-1;draw(true)}
let want=0;
function best(i){for(let k=0;k<N;k++){for(const j of[i-k,i+k]){if(j>=0&&j<N&&frames[j]&&frames[j].complete&&frames[j].naturalWidth)return j}}return -1}
function draw(force){const j=best(want);if(j<0||(!force&&j===shown))return;shown=j;const im=frames[j],s=Math.max(W/im.naturalWidth,H/im.naturalHeight),w=im.naturalWidth*s,h=im.naturalHeight*s;
  ctx.setTransform(dpr,0,0,dpr,0,0);ctx.drawImage(im,(W-w)/2,(H-h)/2,w,h)}
const {clamp,ss}=JV;
function frame(){const r=root.getBoundingClientRect(),span=root.offsetHeight-innerHeight,p=span>0?clamp(-r.top/span,0,1):0;
  const z=clamp(p/.62,0,1);want=JV.reduce?N-1:Math.round(z*(N-1));draw(false);
  if(dim)dim.style.opacity=clamp((p-.5)/.14,0,1).toFixed(3);
  if(board){const b=ss(clamp((p-.6)/.16,0,1));board.style.opacity=b.toFixed(3);board.style.transform=`translate3d(0,${((1-b)*40).toFixed(1)}px,0)`;board.style.pointerEvents=b>.5?'auto':'none'}
  if(copy){const t=ss(clamp(p/.08,0,1));copy.style.opacity=(1-t).toFixed(3);copy.style.transform=`translate3d(0,${(-50*t).toFixed(1)}px,0)`}}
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
$$('.hs').forEach(root=>{const stage=$('.hs-stage',root),track=$('.hs-track',root),bar=$('.hs-prog i',root),cards=$$('.hs-card',root),arts=cards.map(c=>$('.hs-art img',c));
  let span=0,flat=false;
  const size=()=>{flat=RM||innerWidth<=820;root.classList.toggle('flat',flat);if(flat){root.style.height='';track.style.transform='';return}
    span=Math.max(0,track.scrollWidth-innerWidth);root.style.height=(span+innerHeight)+'px'};
  const paint=()=>{if(flat)return;const r=root.getBoundingClientRect(),p=span>0?clamp(-r.top/span,0,1):0;track.style.transform=`translate3d(${(-p*span).toFixed(1)}px,0,0)`;
    if(bar)bar.style.transform=`scaleX(${p.toFixed(4)})`;
    cards.forEach((c,i)=>{const cr=c.getBoundingClientRect(),m=(cr.left+cr.width/2-innerWidth/2)/innerWidth;if(arts[i])arts[i].style.transform=`translate3d(${(m*-6).toFixed(2)}%,0,0) scale(1.08)`})};
  size();addEventListener('resize',()=>{size();paint()});if(D.fonts&&D.fonts.ready)D.fonts.ready.then(()=>{size();paint()});
  watch(root,paint,'200px 0px');
  // board rows jump straight to their card
  $$('a[href^="#sail-"]').forEach(a=>a.addEventListener('click',e=>{const c=D.getElementById(a.getAttribute('href').slice(1));if(!c||!root.contains(c))return;e.preventDefault();
    if(flat){scrollToY(c.getBoundingClientRect().top+scrollY-90);return}
    const top=root.getBoundingClientRect().top+scrollY,p=span>0?clamp((c.offsetLeft-parseFloat(getComputedStyle(track).paddingLeft))/span,0,1):0;scrollToY(top+p*span+2)}))});

/* split-flap text */
const CH=' ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:·-&+/'.split('');
$$('.flap[data-text]').forEach(el=>{const txt=el.dataset.text.toUpperCase();el.textContent='';el.setAttribute('aria-label',el.dataset.text);
  const cells=[...txt].map(ch=>{const s=D.createElement('span');s.setAttribute('aria-hidden','true');s.textContent=ch===' '?'\u00a0':(RM?ch:'\u00a0');el.appendChild(s);return{s,ch}});
  for(let k=txt.length;k<(+el.dataset.pad||0);k++){const s=D.createElement('span');s.className='p';s.setAttribute('aria-hidden','true');s.textContent='\u00a0';el.appendChild(s)}
  if(RM)return;
  const run=()=>cells.forEach((c,i)=>{if(c.ch===' ')return;let n=0;const steps=5+((i*7)%10);const it=setInterval(()=>{n++;if(n>=steps){c.s.textContent=c.ch;clearInterval(it)}else c.s.textContent=CH[1+((Math.random()*(CH.length-1))|0)]},50)});
  new IntersectionObserver(([e],ob)=>{if(e.isIntersecting){setTimeout(run,(+el.dataset.delay||0));ob.disconnect()}},{threshold:.3}).observe(el)});

/* looping art videos outside the big scenes: load once near the screen, play only while visible */
$$('video[loop]').forEach(v=>{if(RM||v.closest('.mm,.md,.ft,.hx,.rd,.sc'))return;new IntersectionObserver(([e])=>{if(e.isIntersecting){JV.loadVideo(v);v.play().catch(()=>{})}else v.pause()},{rootMargin:'150px 0px'}).observe(v)});

/* live Kingston clock */
const fmt=new Intl.DateTimeFormat('en-CA',{hour:'2-digit',minute:'2-digit',hour12:false,timeZone:'America/Toronto'});
const clocks=$$('[data-kclock]');if(clocks.length){const t=()=>{const s=fmt.format(new Date());clocks.forEach(c=>{if(c.dataset.kclock==='tiles'){if(c.textContent!==s){c.setAttribute('aria-label',s);c.innerHTML=[...s].map(ch=>'<span aria-hidden="true">'+ch+'</span>').join('')}}else c.textContent=s})};t();setInterval(t,15000)}

/* numbers count up once */
$$('[data-count]').forEach(el=>{const end=parseFloat(el.dataset.count),dec=(el.dataset.count.split('.')[1]||'').length,pre=el.dataset.pre||'',suf=el.dataset.suf||'',nf=x=>x.toLocaleString('en-CA',{minimumFractionDigits:dec,maximumFractionDigits:dec});
  const fin=()=>{el.textContent=pre+nf(end)+suf};if(RM){fin();return}el.textContent=pre+nf(0)+suf;
  new IntersectionObserver(([e],ob)=>{if(!e.isIntersecting)return;ob.disconnect();const t0=performance.now(),d=1400;
    const f=t=>{const p=clamp((t-t0)/d,0,1),v=end*(1-Math.pow(1-p,4));el.textContent=pre+nf(v)+suf;if(p<1)requestAnimationFrame(f);else fin()};requestAnimationFrame(f)},{threshold:.6}).observe(el)});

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
