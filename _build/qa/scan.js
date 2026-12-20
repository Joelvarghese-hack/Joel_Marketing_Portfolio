// Scroll each page top to bottom like a visitor, screenshot every step, and stitch one tall strip per page.
// usage: node scan.js desk|phone outdir page1.html page2.html ...
const { chromium } = require('playwright');
const fs = require('fs');
const [,, mode, outdir, ...pages] = process.argv;
const phone = mode === 'phone';
const VP = phone ? { width: 390, height: 844 } : { width: 1440, height: 900 };
fs.mkdirSync(outdir, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: VP, deviceScaleFactor: 1, hasTouch: phone, isMobile: phone });
  await ctx.addInitScript(() => { try { sessionStorage.setItem('jv:ld', '1'); } catch (e) {} });
  for (const page of pages) {
    const pg = await ctx.newPage();
    pg.on('pageerror', e => console.log('PAGEERROR', page, e.message));
    pg.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', page, m.text().slice(0, 160)); });
    await pg.goto('http://127.0.0.1:8765/' + page, { waitUntil: 'domcontentloaded' });
    await pg.waitForTimeout(2200);
    const ck = await pg.$('.ck-no');
    if (ck && await ck.isVisible()) { await ck.click(); await pg.waitForTimeout(400); }
    const H = await pg.evaluate(() => document.documentElement.scrollHeight);
    const step = Math.round(VP.height * 0.9);
    let y = 0, k = 0;
    while (y < H) {
      await pg.evaluate(yy => { if (window.__lenis) window.__lenis.scrollTo(yy, { immediate: true }); window.scrollTo(0, yy); }, y);
      await pg.waitForTimeout(1000);
      await pg.screenshot({ path: `${outdir}/${page.replace('.html', '')}_${String(k++).padStart(2, '0')}.jpg`, quality: 62 });
      y += step;
      if (k > 40) break;
    }
    console.log(page, 'height', H, 'shots', k);
    await pg.close();
  }
  await b.close();
})();
