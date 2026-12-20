const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const errs=[];p.on('pageerror',e=>errs.push('PAGEERROR '+e.message));p.on('console',m=>{if(m.type()==='error')errs.push('CONSOLE '+m.text())});
await p.addInitScript(()=>{try{localStorage.setItem('jv:consent',JSON.stringify({c:'no',t:Date.now()}));sessionStorage.setItem('jv:ld','1')}catch(e){}});
await p.goto('http://localhost:8765/privacy.html',{waitUntil:'networkidle'});await p.waitForTimeout(1500);
const g1=await p.evaluate(()=>{const g=document.querySelector('.lg-tabs .glide');return g?getComputedStyle(g).width+' '+g.style.transform:'none'});
await p.click('.lg-tabs a[href="terms.html"]');await p.waitForTimeout(150);
const g2=await p.evaluate(()=>{const g=document.querySelector('.lg-tabs .glide');return g?g.style.width+' '+g.style.transform:'none'});
await p.waitForURL('**/terms.html',{timeout:4000});console.log('tab glide', g1,'->',g2,'| now at',p.url().split('/').pop());
await p.waitForTimeout(1200);await p.click('.lg-toc a[href="#liability"]');await p.waitForTimeout(1800);
const r=await p.evaluate(()=>({top:Math.round(document.getElementById('liability').getBoundingClientRect().top),on:document.querySelector('.lg-toc a.on')?.textContent,hash:location.hash}));
console.log('toc jump',JSON.stringify(r));
for(const f of ['cookies.html','privacy.html']){await p.goto('http://localhost:8765/'+f,{waitUntil:'networkidle'});await p.waitForTimeout(800)}
console.log(errs.length?errs.join('\n'):'no errors');await b.close()})();
