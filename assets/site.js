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

/* closing CTA: rotating word + outlined band drift */
function initCta(){$$('.cta').forEach(sec=>{const ws=$$('.cta-word',sec);let i=0;if(ws.length>1&&!reduce)setInterval(()=>{const a=ws[i];i=(i+1)%ws.length;const b=ws[i];a.classList.remove('on');a.classList.add('off');b.classList.remove('off');b.classList.add('on');setTimeout(()=>a.classList.remove('off'),720)},2400);
  const rows=$$('.cta-band-row',sec);if(!rows.length||reduce)return;let vis=false;new IntersectionObserver(([e])=>{vis=e.isIntersecting;if(vis)requestAnimationFrame(f)}).observe(sec);
  const f=()=>{if(!vis)return;const r=sec.getBoundingClientRect(),p=(innerHeight-r.top)/(innerHeight+r.height);rows.forEach((row,k)=>{const dir=k%2?1:-1;row.style.transform=`translate3d(${(dir*(p-.5)*22-(k%2?30:5)).toFixed(2)}%,0,0)`});requestAnimationFrame(f)}})}

/* footer: signature draws in, loon plays only when visible */
function initFooter(){const ft=$('.ft');if(!ft)return;const head=$('.ft-head',ft),k=$('.ft-bot [data-kip]',ft);let waved=false;
  new IntersectionObserver(([e])=>{ft.classList.toggle('off',!e.isIntersecting);if(e.isIntersecting){head&&head.classList.add('drawn');if(k&&!waved){waved=true;setTimeout(()=>kipWave(k),900)}}},{rootMargin:'0px 0px -15% 0px'}).observe(ft)}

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
  const show=()=>{if(!shown){shown=true;b.classList.add('on')}};setTimeout(show,H.classList.contains('ld-on')?5200:900);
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
  const c=read();if(c==='yes')loadAnalytics();else if(c===null)setTimeout(open,H.classList.contains('ld-on')?5600:1400);
  W.__consent={open,read}}

/* skeleton handoff: the shimmer sweep itself uncovers the image */
function initSkeleton(){$$('.sk img').forEach(img=>{const wrap=img.closest('.sk');const go=()=>{if(wrap.classList.contains('ok'))return;if(reduce){wrap.classList.add('ok');return}wrap.classList.add('rv');const t0=performance.now();
    const f=t=>{const p=clamp((t-t0)/900,0,1),e=io(p);wrap.style.setProperty('--rv',(e*120-10).toFixed(2)+'%');if(p<1)requestAnimationFrame(f);else wrap.classList.add('ok')};requestAnimationFrame(f)};
  if(img.complete&&img.naturalWidth)setTimeout(go,120);else img.addEventListener('load',go,{once:true})})}

/* intro loader: petals swirl in from scattered points, the ring pops, the bloom spins while the letters rise, then it flies into the nav */
async function loader(){const ld=$('.ld');if(!ld)return;const done=()=>{ld.style.display='none';H.classList.remove('ld-on');store.set('jv:ld','1')};
  if(!H.classList.contains('ld-on')){done();return}
  try{const mark=$('.ld-mark',ld),svg=$('svg',mark),ps=$$('.p',mark),hub=$('.hub',mark),chs=$$('.ch',mark),bg=$('.ld-bg',ld),page=$('main');
    const ez='cubic-bezier(.2,.7,.2,1)',wait=ms=>new Promise(r=>setTimeout(r,ms));
    // fixed scatter (no Math.random) so the bloom looks the same every visit
    const SC=[[-38,300,-210],[52,250,160],[-64,330,250],[30,280,-140],[70,240,200],[-26,310,-260]];
    ps.forEach((p,i)=>{const a=+p.dataset.a,R=a*Math.PI/180,px=31*Math.sin(R),py=-31*Math.cos(R),[oa,dist,spin]=SC[i%6],S=(a+oa)*Math.PI/180,sx=dist*Math.sin(S),sy=-dist*Math.cos(S);
      p.animate([{transform:`rotate(${-oa}deg) translate(${sx.toFixed(1)}px,${sy.toFixed(1)}px) rotate(${spin}deg) scale(.3) translate(${(-px).toFixed(1)}px,${(-py).toFixed(1)}px)`,opacity:0,offset:0},
                 {opacity:1,offset:.3},
                 {transform:`rotate(0deg) translate(${px.toFixed(1)}px,${py.toFixed(1)}px) rotate(0deg) scale(1) translate(${(-px).toFixed(1)}px,${(-py).toFixed(1)}px)`,opacity:1,offset:1}],
        {duration:1050,delay:140+120*i,easing:'cubic-bezier(.22,1.12,.36,1)',fill:'both'})});
    hub&&hub.animate([{transform:'scale(0)',opacity:0},{transform:'scale(1)',opacity:1}],{duration:560,delay:1180,easing:'cubic-bezier(.34,1.56,.64,1)',fill:'both'});
    await wait(1900);
    const spin=svg.animate([{transform:'rotate(0)'},{transform:'rotate(-360deg)'}],{duration:1500,easing:'cubic-bezier(.45,0,.2,1)'});
    chs.forEach((c,i)=>c.animate([{opacity:0,transform:'translateY(60%)'},{opacity:1,transform:'none'}],{duration:620,delay:520+90*i,easing:ez,fill:'forwards'}));
    await spin.finished;
    const brand=$('.nav .brand'),m=mark.getBoundingClientRect(),h=brand&&brand.getBoundingClientRect();
    bg.animate([{opacity:1},{opacity:0}],{duration:620,delay:100,easing:'ease',fill:'forwards'});
    page&&page.animate([{transform:'translateY(18px)'},{transform:'none'}],{duration:700,delay:140,easing:ez});
    if(h&&h.width>0){const s=h.width/m.width,col=getComputedStyle(brand).color,dx=h.left-m.left,dy=h.top+h.height/2-m.height*s/2-m.top;
      await mark.animate([{transform:'translate(-50%,-50%)'},{transform:`translate(-50%,-50%) translate(${dx.toFixed(1)}px,${dy.toFixed(1)}px) scale(${s.toFixed(4)})`,color:col}],{duration:860,easing:'cubic-bezier(.65,0,.2,1)',fill:'forwards'}).finished}
    else await mark.animate([{opacity:1},{opacity:0}],{duration:400,fill:'forwards'}).finished}catch(e){}
  done()}

/* expose helpers to the scene scripts */
W.JV={clamp,lerp,ramp,io,oc,ss,reduce,fine,$,$$,Smooth,Scrub,whenMedia,loadVideo,scrollToY,glider,progress,store,get lenis(){return lenis}};

function boot(){initLenis();initReveal();initNav();initMagnetic();initMenu();initModal();initFaq();initCta();initFooter();initKip();initScrollPill();initConsent();initSkeleton();loader();
  $$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
  const run=f=>{try{f(W.JV)}catch(e){console.error(e)}};
  (W.__scenes||[]).forEach(run);W.__scenes={push:run}}
/* site.js is deferred and the scene files are appended after this one, so start on DOMContentLoaded
   (it fires only after every deferred script has run); 'load' is a fallback, the flag stops a double start */
let booted=false;const start=()=>{if(booted)return;booted=true;boot()};
if(D.readyState==='complete')setTimeout(start,0);else{D.addEventListener('DOMContentLoaded',start,{once:true});W.addEventListener('load',start,{once:true})}
})();

/* Home hero: limestone window -> fly over the harbour -> billboard logo -> project wheel */
(window.__scenes=window.__scenes||[]).push(function(JV){
'use strict';
const root=document.querySelector('.hx');if(!root)return;
const {clamp,lerp:P,ramp:V,io:C,Smooth,Scrub,whenMedia,loadVideo,scrollToY,glider}=JV;
const RM=JV.reduce, D=document;
const q=k=>root.querySelector(`[data-hx="${k}"]`);
const stage=q('stage'),ext=q('ext'),live=q('live'),flyv=q('flyv'),win=q('win'),shade=q('shade'),grain=q('grain'),flat=q('flat'),fly=q('fly'),
  copy=q('copy'),cue=q('cue'),skip=q('skip'),center=q('center'),hub=q('hub'),mini=q('mini'),wl=q('wl'),wr=q('wr'),head=q('head'),
  panel=q('panel'),ctrl=q('ctrl'),dots=q('dots'),inds=q('inds'),pnum=q('pnum'),pname=q('pname'),pind=q('pind'),pres=q('pres'),pview=q('pview');
const beats=[0,1,2].map(i=>q('b'+i));
const cards=Array.from(root.querySelectorAll('[data-hx-card]'));
const dotEls=Array.from(dots.children);
const data=JSON.parse(q('data').textContent);
const N=cards.length, STEP=360/N;           // 6 petals -> 6 cards, 60deg apart
const ROT=120, SPIN=120;                    // rotor turn while still a logo, spin while it becomes the wheel
// window art: 1876x1055, glass opening centred at (938.5,474.5), 1239x789
const WIN_W=1876,WIN_H=1055,HOLE_X=938.5,HOLE_Y=474.5,HOLE_W=1239,HOLE_H=789;
// billboard logo inside the fly video's last frame (fractions of the frame)
const LX=.50344,LY=.44556,LW=.181875;
// billboard panel edges in the fly video every 0.25 s (fractions of the frame width), so narrow screens can keep it in view
const BB=[[.756,.907],[.755,.907],[.752,.905],[.745,.901],[.736,.897],[.725,.89],[.71,.883],[.693,.873],[.672,.861],[.648,.848],[.62,.832],[.588,.815],[.553,.796],[.515,.775],[.476,.754],[.438,.734],[.403,.715],[.374,.699],[.352,.687],[.339,.679],[.333,.676],[.333,.676],[.333,.676],[.333,.676],[.333,.676]];
const WARP=[0,.859,1.235,1.521,1.778,1.993,2.197,2.383,2.551,2.711,2.86,3.013,3.168,3.318,3.47,3.628,3.79,3.961,4.167,4.444,5.958];
const TY='-50.4%';
if(RM)root.classList.add('reduce');

/* cached style writes */
function set(el,k,v){if(!el)return;const c=el.__s||(el.__s={});if(c[k]===v)return;c[k]=v;if(k[0]==='-')el.style.setProperty(k,v);else el.style[k]=v}

/* ---------- measure ---------- */
let W=0,H=0,e8,e9,e6,tl,tt,ta,ti,tr,e7,te,eY,eZ,eU,eX,eQ,eK,eJ,e0,e1,e4,e2,e5,mu;let PW=0;const tn=new Float32Array(129);
function to(u){const m=P(1,tr,Math.pow(u,2.1)),x0=P(ti[0],W/2,C(u)),x1=P(ti[1],H/2,C(u));
  return Math.max(P(Math.max(1.12*tt/e7,1.12*ta/te),1,C(u)),Math.min(Math.max(tt*m*1.02/e7,ta*m*1.02/te),Math.max(2*Math.max(x0,W-x0)/e7,2*Math.max(x1,H-x1)/te)))}
const mctx=D.createElement('canvas').getContext('2d');
function measure(){
  W=stage.clientWidth||innerWidth;H=stage.clientHeight||innerHeight;const portrait=W/H<.8;PW=Math.min(1,Math.max(0,(1.05-W/H)/.25));
  e8=Math.max(W,WIN_W*H/WIN_H);e9=WIN_H*e8/WIN_W;e6=e8/WIN_W;win.style.width=e8+'px';win.style.height=e9+'px';
  const ts=[(W-e8)/2,(H-e9)/2];tl=[HOLE_X*e6,HOLE_Y*e6];tt=HOLE_W*e6;ta=HOLE_H*e6;ti=[ts[0]+tl[0],ts[1]+tl[1]];
  if(portrait)stage.style.setProperty('--cyc',Math.min(64,Math.max(40,ti[1]/H*100))+'%');
  else{const e=copy.offsetHeight/2,t=Math.min(H-e-24,Math.max(e+88,ti[1]-.12*ta));stage.style.setProperty('--cyc',(t/H*100).toFixed(2)+'%')}
  tr=1.5*Math.max(W/tt,H/ta);e7=Math.max(W,16*H/9);te=9*e7/16;ext.style.width=e7+'px';ext.style.height=te+'px';
  for(let i=0,t=0;i<=128;i++){t=Math.max(t,to(i/128));tn[i]=t}
  shade.style.setProperty('--bw',copy.offsetWidth+'px');shade.style.setProperty('--bh',copy.offsetHeight+'px');
  eY=Math.min(.095*W,.2*H);eU=Math.min(.36*W,500);eX=Math.min(.15*H,140);eQ=Math.min(230,.28*W);eJ=.54;
  if(W<700){eY=Math.min(eY,.1*W);eU=.34*W;eX=.09*H;eQ=.3*W;eJ=.46}
  eZ=1.05*eY/88;eK=.66*eQ;mu=.86*eY/100;
  stage.style.setProperty('--cy',100*eJ+'%');center.style.setProperty('--wsz',eY+'px');
  e0=wl.offsetWidth;e1=wr.offsetWidth;
  const sT=center.style.transform,lT=wl.style.transform,rT=wr.style.transform;
  center.style.transform='none';wl.style.transform=wr.style.transform=`translate(0px,${TY})`;
  const sr=stage.getBoundingClientRect(),n=wl.getBoundingClientRect(),o=wr.getBoundingClientRect();
  center.style.transform=sT;wl.style.transform=lT;wr.style.transform=rT;
  // ink extents of "j" and "el", so the page wordmark lands exactly on the billboard logo
  const ff=getComputedStyle(wl).fontFamily;mctx.font=`800 ${eY}px ${ff}`;const mj=mctx.measureText('j'),me=mctx.measureText('el');
  const fa=mj.fontBoundingBoxAscent||.88*eY,fd=mj.fontBoundingBoxDescent||.21*eY,base=n.top+(n.height-(fa+fd))/2+fa;
  const d=(e0-e1)/2,c=n.left-(mj.actualBoundingBoxLeft||0),u=o.left+(me.actualBoundingBoxRight||o.width),m=base-(mj.actualBoundingBoxAscent||.73*eY),p=base+(mj.actualBoundingBoxDescent||.2*eY);
  e4=Math.max(1,u-c);e2=(c+u)/2-sr.left-W/2+d;e5=(m+p)/2-sr.top-eJ*H;
}

/* ---------- state ---------- */
let filt=null,th=0,tu=0,tm=0,tp=-1,tx=0,tb=0,last=-1,dirty=true,prog=0,inView=false,raf=0,flyT=0,flyDur=0,mediaOn=false;
let extR={x:0,y:0,w:0,h:0},winR={x:0,y:0,w:0,h:0},tiltV=0,tilt=0,dragVX=0;
const smooth=new Smooth(10);
const snap=e=>STEP+STEP*Math.round((e-STEP)/STEP);
const CUT=.3257; // share of the (now taller) section spent on the fly; the rest is the logo -> wheel
const remap=p=>p<CUT?p/CUT*.385:.385+(p-CUT)/(1-CUT)*.615;
function rawProg(){const r=root.getBoundingClientRect(),a=root.offsetHeight-H;const p=a>0?clamp(-r.top/a,0,1):0;return RM?(p<.5?0:1):p}
function mid(){const r=root.getBoundingClientRect();return r.top<.5*H&&r.bottom>.5*H}
function setPanel(i){const a=data[i];if(!a)return;
  pnum.textContent=String(i+1).padStart(2,'0')+' / '+String(N).padStart(2,'0');pname.textContent=a.title;pind.textContent=a.ind;
  pres.textContent=a.res||'';pres.hidden=!a.res;pview.hidden=!a.href;if(a.href){pview.href=a.href;pview.setAttribute('aria-label','Open the case study: '+a.title)}
  dotEls.forEach((t,k)=>t.classList.toggle('on',k===i))}
function step(dir){tu=snap(tu-STEP*dir);tm=performance.now();dirty=true}
const flyS=new Scrub(flyv,{fps:60,lo:1.5/60,hi:.75,rate:a=>clamp(8*a,.5,6)});
flyv.addEventListener('loadedmetadata',()=>{flyDur=flyv.duration||0;dirty=true});
flyv.addEventListener('seeked',()=>{dirty=true});
flyv.addEventListener('canplay',()=>{mediaOn=true;dirty=true},{once:true});

/* ---------- frame ---------- */
function frame(t){
  const n=t??prog;last=n;dirty=false;
  const d=V(n,0,.05);
  set(copy,'opacity',String(1-d));set(copy,'transform',`translate(-50%,calc(-50% - ${30*d}px))`);set(copy,'pointerEvents',d>.5?'none':'');set(copy,'visibility',d>=1?'hidden':'');
  set(cue,'opacity',String(1-V(n,0,.04)));
  const c=1-V(n,.74,.78);set(skip,'opacity',String(c));set(skip,'visibility',c<=0?'hidden':'');
  set(shade,'opacity',String(1-d));if(shade.classList.contains('gone')!==(d>=1))shade.classList.toggle('gone',d>=1);
  // the window flies towards you
  const u=V(n,.02,.17),m=P(1,tr,Math.pow(u,2.1)),x=[P(ti[0],W/2,C(u)),P(ti[1],H/2,C(u))];
  winR={x:x[0]-tl[0]*m,y:x[1]-tl[1]*m,w:e8*m,h:e9*m};
  set(win,'transform',`translate(${winR.x}px,${winR.y}px) scale(${m})`);set(win,'opacity',String(1-V(n,.15,.175)));set(win,'visibility',n>.18?'hidden':'visible');
  // the street behind it scales so the glass is always covered
  const a=128*u,i=Math.min(127,Math.floor(a));
  let b=Math.max(P(tn[i],tn[i+1],a-i),Math.min(tn[128],to(u))),g=x[0]-e7*b/2,G=x[1]-te*b/2;const T=C(V(n,.34,.38));
  // narrow screens: steer towards the billboard so it stays in view for the whole flight
  if(PW>0){const fe=20*V(n,.12,.34),fk=Math.min(19,Math.floor(fe)),ft=flyDur&&mediaOn&&!RM?P(WARP[fk],WARP[fk+1],fe-fk):0,f=Math.min(BB.length-1.001,ft*4),j=Math.floor(f),q=f-j,bl=g+P(BB[j][0],BB[j+1][0],q)*e7*b,br=g+P(BB[j][1],BB[j+1][1],q)*e7*b,mg=.07*W,dx=br-bl>W-2*mg?W/2-(bl+br)/2:bl<mg?mg-bl:br>W-mg?W-mg-br:0;g=Math.min(0,Math.max(W-e7*b,g+dx*PW*C(V(n,.03,.14))))}
  if(T>0){const e=LW*e7*b,cx=g+LX*e7*b,cy=G+LY*te*b,r=Math.exp(P(Math.log(e),Math.log(e4),T)),sx=P(cx,W/2+e2,T),sy=P(cy,eJ*H+e5,T);b=r/(LW*e7);g=sx-LX*e7*b;G=sy-LY*te*b}
  extR={x:g,y:G,w:e7*b,h:te*b};
  set(ext,'transform',`translate(${g}px,${G}px) scale(${b})`);
  const fw=V(n,.096,.12);set(flyv,'opacity',String(fw));
  if(flyDur&&!RM&&mediaOn){const e=20*V(n,.12,.34),k=Math.min(19,Math.floor(e));flyT=Math.min(flyDur-.03,P(WARP[k],WARP[k+1],e-k));flyS.set(flyT)}
  // the live harbour (ferry, glints, sun) settles out of the way once the window starts to move
  const lo=1-V(n,.004,.05);set(live,'opacity',String(lo));set(live,'visibility',lo<=0?'hidden':'');if(live.classList.contains('still')!==(lo<=0))live.classList.toggle('still',lo<=0);
  // the flat ink layer closes in around the billboard logo
  const R={x:g+LX*e7*b,y:G+LY*te*b,w:LW*e7*b};
  const qf=C(V(n,.338,.356)),B=V(n,.352,.362),hc=1-tx*(1-B),O=qf>0&&hc<.999;
  if(flat.classList.contains('hole')!==O)flat.classList.toggle('hole',O);
  if(O){set(flat,'--hx',R.x.toFixed(1)+'px');set(flat,'--hy',R.y.toFixed(1)+'px');set(flat,'--hrx',(.9*R.w).toFixed(1)+'px');set(flat,'--hry',(.55*R.w).toFixed(1)+'px');set(flat,'--hc',hc.toFixed(3))}
  set(flat,'opacity',String(qf));
  const z=1-V(n,.09,.15);set(grain,'opacity',String(z));set(grain,'visibility',z<=0?'hidden':'');set(grain,'animationPlayState',z<=0?'paused':'');
  set(ext,'visibility',qf>=1&&hc>=.999?'hidden':'visible');set(fly,'opacity',String(B));fly.classList.toggle('live',n>.385);
  const theme=qf>.5||(u>=1&&G>52)?'dark':'light';if(root.getAttribute('data-theme')!==theme){root.setAttribute('data-theme',theme);window.__navTheme&&window.__navTheme()}
  // logo -> wheel
  const X=V(n,.385,1),K=ROT*C(clamp(X/.14,0,1)),ea=C(clamp((X-.14)/.38,0,1)),er=C(clamp((X-.52)/.4,0,1)),el=1-clamp((X-.06)/.1,0,1),ei=(e0-e1)/2*(1-C(clamp((X-.04)/.14,0,1)));
  const tf=n<.38?R:null,en=tf?tf.w/e4:1,eo=tf?tf.x-W/2-en*e2:0,ed=tf?tf.y-eJ*H-en*e5:0;
  set(center,'transform',`translate(${eo}px,${ed}px) scale(${en}) translateX(${ei}px)`);
  set(wl,'opacity',String(el));set(wr,'opacity',String(el));
  set(wl,'transform',`translate(${-(40*(1-el))}px,${TY})`);set(wr,'transform',`translate(${(1-el)*40}px,${TY})`);
  const wins=[[.02,.06,.12,.18],[.2,.26,.38,.44],[.46,.52,.6,.66]];
  beats.forEach((e,k)=>{if(!e)return;const w=wins[k],o=Math.min(clamp((X-w[0])/(w[1]-w[0]),0,1),1-clamp((X-w[2])/(w[3]-w[2]),0,1));set(e,'opacity',String(o));set(e,'transform',`translateY(${(1-o)*14}px)`)});
  const em=clamp((X-.66)/.08,0,1);set(head,'opacity',String(em));set(head,'transform',`translateY(${(1-em)*14}px)`);set(head,'pointerEvents',em>.5?'auto':'none');set(head,'visibility',em>0?'':'hidden');
  const ep=SPIN*er+th;
  const hk=1-.4*ea,hs=22.4*mu*hk;set(hub,'width',hs+'px');set(hub,'height',hs+'px');set(hub,'borderWidth',(5.6*mu*hk)+'px');set(hub,'opacity',String(1-ea));
  const ms=P(.2,1,ea)*Math.min(W,H)*.075;set(mini,'width',ms+'px');set(mini,'height',ms+'px');set(mini,'opacity',String(clamp((ea-.6)/.4,0,1)));set(mini,'transform',`translate(-50%,-50%) rotate(${-.5*ep}deg)`);
  let best=-2,front=0;const tl2=tilt*clamp((ea-.9)/.1,0,1);
  for(let e=0;e<N;e++){
    const ang=STEP*e,rad=(ang+K)*Math.PI/180,dist=31*mu,pw=18*mu,ph=34*mu,pr=9*mu;
    const px=Math.sin(rad)*dist,py=-Math.cos(rad)*dist,o=ang+K,dd=(ang+ep)*Math.PI/180,cc=(1-Math.cos(dd))/2,sc=.62+.5*cc+.5*Math.pow(cc,24);
    const ux=Math.sin(dd)*eU,uy=-Math.cos(dd)*eX,w=P(pw,eQ,ea),h=P(ph,eK,ea),xx=P(px,ux,ea),yy=P(py,uy,ea),rr=P(o,360*Math.round(o/360),ea)+tl2*(.35+.65*cc),s=P(1,sc,ea),v=cards[e];
    set(v,'width',w+'px');set(v,'height',h+'px');set(v,'borderRadius',P(pr,12,ea)+'px');
    set(v,'transform',`translate(${xx-w/2}px,${yy-h/2}px) rotate(${rr}deg) scale(${s})`);
    set(v,'zIndex',String(Math.round(P(10,40*cc,ea))));set(v,'opacity',String(P(1,.4+.6*cc,ea)));set(v,'background',e===2&&ea<.5?'#e85526':'#f6f3ec');
    const f=String(clamp((ea-.45)/.4,0,1));set(v.firstElementChild,'opacity',f);set(v.lastElementChild,'opacity',f);
    v.classList.toggle('dim',ea>.98&&!!filt&&data[e].ind!==filt);
    if(cc>best){best=cc;front=e}}
  const lit=ea>.98;cards.forEach((v,k)=>{const on=lit&&k===front&&(!filt||data[k].ind===filt);v.classList.toggle('front',on);v.setAttribute('aria-current',on?'true':'false')});
  const ej=clamp((X-.7)/.12,0,1);for(const e of[panel,ctrl]){set(e,'opacity',String(ej));set(e,'pointerEvents',ej>.5?'auto':'none');set(e,'visibility',ej>0?'':'hidden')}
  if(front!==tp){tp=front;setPanel(front)}
}

/* ---------- loop ---------- */
function loop(t){
  raf=0;if(!inView)return;
  const a=rawProg(),dt=tb?Math.min(.1,(t-tb)/1000):1/60;tb=t;
  const s=remap(RM?a:smooth.step(a,dt));prog=s;
  if(a>0)goMedia();
  if(!RM&&s>=.999&&!filt&&t-tm>4200&&mid()&&!drag){tu-=STEP;tm=t}
  if(flyDur&&mediaOn&&s>.1&&s<.37)flyS.set(flyT);
  const endT=flyDur?Math.min(flyDur-.03,WARP[20]):-1,nn=flyDur>0&&!flyv.seeking&&Math.abs(flyv.currentTime-endT)<2/60?1:0;
  if(tx!==nn){tx+=(nn-tx)*(1-Math.exp(-dt/.06));if(Math.abs(nn-tx)<.01)tx=nn;if(s>.338&&s<.362)dirty=true}
  // velocity tilt: cards swing with how fast you drag, then settle
  const tgt=drag?clamp(-dragVX*.011,-16,16):0;tiltV+=(tgt-tilt)*.2;tiltV*=.72;tilt+=tiltV;if(Math.abs(tilt)<.01&&!drag)tilt=0;
  const dd=tu-th,mv=Math.abs(dd)>.001;th=mv?th+dd*(RM?1:.09):tu;
  if(dirty||mv||s!==last||Math.abs(tilt)>.01)frame(s);
  raf=requestAnimationFrame(loop)}
function kick(){if(!raf&&inView){tb=0;raf=requestAnimationFrame(loop)}}
new IntersectionObserver(([e])=>{inView=e.isIntersecting;dirty=true;root.classList.toggle('off',!inView);if(inView)kick();else{flyS.pause();smooth.x=-1}},{rootMargin:'120px 0px'}).observe(root);

/* ---------- media ---------- */
let mediaAsked=false;
function goMedia(){if(mediaAsked||RM)return;mediaAsked=true;
  const big=innerWidth>1100&&!(navigator.connection&&navigator.connection.saveData);
  const fs=flyv.querySelector('source');if(fs&&fs.dataset[big?'src':'small']){fs.dataset.src=fs.dataset[big?'src':'small']}
  flyv.addEventListener('canplay',()=>{mediaOn=true;dirty=true;kick()},{once:true});loadVideo(flyv)}
whenMedia(goMedia);

/* ---------- controls ---------- */
skip.addEventListener('click',e=>{e.preventDefault();let a=root;while(a&&!a.nextElementSibling)a=a.parentElement;const nx=a?a.nextElementSibling:null;
  scrollToY(root.getBoundingClientRect().bottom+scrollY,true);if(nx){if(!nx.hasAttribute('tabindex'))nx.setAttribute('tabindex','-1');nx.focus({preventScroll:true})}});
q('prev').addEventListener('click',()=>step(-1));q('next').addEventListener('click',()=>step(1));
addEventListener('keydown',e=>{if((e.key!=='ArrowRight'&&e.key!=='ArrowLeft')||remap(rawProg())<.85||!mid())return;const t=e.target;if(t&&t.closest&&t.closest('input,textarea,select,[contenteditable],[role=tab],[role=slider]'))return;step(e.key==='ArrowRight'?1:-1)});
let drag=null,moved=0;
stage.addEventListener('pointerdown',e=>{if(remap(rawProg())<.85||e.target.closest('a,button'))return;drag={x:e.clientX,y:e.clientY,o:tu,px:e.clientX,pt:performance.now(),on:e.pointerType==='mouse',id:e.pointerId,type:e.pointerType};moved=0;dragVX=0;if(drag.on)stage.setPointerCapture(e.pointerId)});
stage.addEventListener('pointermove',e=>{if(!drag||e.pointerId!==drag.id)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
  if(!drag.on){if(Math.abs(dx)>10&&Math.abs(dx)>Math.abs(dy)*1.2){drag.on=true;try{stage.setPointerCapture(e.pointerId)}catch(_){}}else return}
  moved=Math.max(moved,Math.abs(dx));const now=performance.now(),dtp=Math.max(8,now-drag.pt);dragVX=P(dragVX,(e.clientX-drag.px)/dtp*1000,.35);drag.px=e.clientX;drag.pt=now;
  tu=drag.o+dx*.35;tm=now;dirty=true});
const endDrag=e=>{if(!drag||(e&&e.pointerId!==drag.id))return;if(drag.on)tu=snap(tu);drag=null;dragVX=0};
stage.addEventListener('pointerup',endDrag);stage.addEventListener('pointercancel',endDrag);
cards.forEach((v,k)=>v.addEventListener('click',()=>{if(moved>6||remap(rawProg())<.85)return;if(v.classList.contains('front')){const h=data[k].href;if(h)location.href=h;return}
  let t=STEP-STEP*k;while(t-tu>180)t-=360;while(tu-t>180)t+=360;tu=t;tm=performance.now()+3000;dirty=true}));
// industry filter with the gliding pill
const gl=glider(inds,'button','aria-pressed');
inds.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;let ind=b.getAttribute('data-ind')||null;if(ind&&ind===filt)ind=null;filt=ind;
  inds.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String((x.getAttribute('data-ind')||null)===filt)));
  gl&&gl.to(inds.querySelector('button[aria-pressed=true]'));
  if(filt){const k=data.findIndex(p=>p.ind===filt);if(k>=0){let t=STEP-STEP*k;while(t-tu>180)t-=360;while(tu-t>180)t+=360;tu=t}}
  tm=performance.now()+6000;tp=-1;dirty=true});

/* ---------- boot ---------- */
addEventListener('resize',()=>{measure();dirty=true;frame()});
measure();prog=remap(rawProg());setPanel(0);frame();
if(D.fonts&&D.fonts.ready)D.fonts.ready.then(()=>{measure();dirty=true;frame()});
});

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
