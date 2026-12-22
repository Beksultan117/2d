// frames/00000.jpg ... at 30 fps; existing frames are skipped, so several can run side by side:
//   node render.cjs FIRST END STEP        whole film: node render.cjs 0 2010 1
const { chromium } = require('playwright'), fs = require('fs'), serve = require('../tools/serve.cjs');
(async () => {
  process.chdir(__dirname); fs.mkdirSync('frames', {recursive: true});
  const [a, b, step] = process.argv.slice(2).map(Number), s = await serve();
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('PAGEERR', e.message));
  await p.goto(s.url + '/alex2/index.html');
  await p.waitForFunction(() => window.__ready === true, null, { timeout: 180000 });
  for (let f = a; f < b; f += step) { const out = `frames/${String(f).padStart(5, '0')}.jpg`; if (fs.existsSync(out)) continue;
    await p.evaluate(t => window.renderAt(t), f / 30); await p.screenshot({ path: out + '.tmp', type: 'jpeg', quality: 90 }); fs.renameSync(out + '.tmp', out); }
  await br.close(); s.close();
})();
