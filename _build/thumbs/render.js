// Render each thumbs/<name>.html to <name>.png at 1600x1000.
const { chromium } = require('playwright');
const fs = require('fs');
const dir = __dirname;
const only = process.argv.slice(2);
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 1 });
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html'))) {
    const n = f.replace('.html', '');
    if (only.length && !only.includes(n)) continue;
    await p.goto('file://' + dir + '/' + f, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(400);
    await p.screenshot({ path: `${dir}/${n}.png` });
    console.log('rendered', n);
  }
  await b.close();
})();
