// small static server for the browser-rendered films: serves this repository on a free local port
const http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.dirname(__dirname);
const TYPES = {'.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.ttf': 'font/ttf'};
module.exports = () => new Promise(done => {
  const s = http.createServer((q, r) => {
    const f = path.join(ROOT, path.normalize(decodeURIComponent(q.url.split('?')[0])));
    if (!f.startsWith(ROOT + path.sep) || !fs.existsSync(f) || !fs.statSync(f).isFile()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, {'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream'}); r.end(fs.readFileSync(f));
  }).listen(0, '127.0.0.1', () => done({url: `http://127.0.0.1:${s.address().port}`, close: () => s.close()}));
});
