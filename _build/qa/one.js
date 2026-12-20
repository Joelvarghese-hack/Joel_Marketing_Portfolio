const { chromium } = require('playwright');
(async () => { const [,, page, out, w, h, y] = process.argv; const phone = +w < 600;
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: +w, height: +h }, isMobile: phone, hasTouch: phone });
  await ctx.addInitScript(() => { try { sessionStorage.setItem('jv:ld', '1'); } catch (e) {} });
  const p = await ctx.newPage(); await p.goto('http://127.0.0.1:8765/' + page, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(2000);
  const ck = await p.$('.ck-no'); if (ck && await ck.isVisible()) { await ck.click(); await p.waitForTimeout(300); }
  if (+y) { await p.evaluate(yy => { if (window.__lenis) window.__lenis.scrollTo(yy, { immediate: true }); window.scrollTo(0, yy); }, +y); await p.waitForTimeout(1200); }
  await p.screenshot({ path: out, quality: 80 }); await b.close(); })();
