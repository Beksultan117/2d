// single stills for a quick look: node snap.cjs 3.5,12,47.2 [folder]
const { chromium } = require('playwright'), serve = require('../tools/serve.cjs');
(async () => {
  process.chdir(__dirname);
  const times = process.argv[2].split(',').map(Number), dir = process.argv[3] || 'snaps', s = await serve();
  require('fs').mkdirSync(dir, {recursive: true});
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('PAGEERR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('ERR', m.text()); });
  await p.goto(s.url + '/alex2/index.html');
  await p.waitForFunction(() => window.__ready === true, null, { timeout: 180000 });
  for (const t of times) { const t0 = Date.now(); await p.evaluate(t => window.renderAt(t), t); await p.screenshot({ path: `${dir}/s_${t.toFixed(2)}.jpg`, type: 'jpeg', quality: 80 }); console.log(t, Date.now() - t0); }
  await b.close(); s.close();
})();
