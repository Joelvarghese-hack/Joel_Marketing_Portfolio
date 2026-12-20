const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.addInitScript(() => { try { sessionStorage.setItem('jv:ld', '1'); } catch (e) {} });
  for (const p of process.argv.slice(2)) {
    const pg = await ctx.newPage();
    await pg.goto('http://127.0.0.1:8765/' + p, { waitUntil: 'domcontentloaded' });
    await pg.waitForTimeout(1500);
    const n = await pg.$$('[data-count]');
    for (const el of n) { await el.scrollIntoViewIfNeeded(); }
    await pg.waitForTimeout(4000);
    const v = await pg.$$eval('[data-count]', els => els.map(e => e.getAttribute('data-count') + ' -> ' + e.textContent.trim()));
    console.log(p, JSON.stringify(v));
    await pg.close();
  }
  await b.close();
})();
