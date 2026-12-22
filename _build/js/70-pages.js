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
