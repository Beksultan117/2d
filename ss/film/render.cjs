// frames/00000.jpg ... at 30 fps; existing frames are skipped, so several can run side by side:
//   node render.cjs FIRST END STEP        whole film: node render.cjs 0 2442 1
const {chromium}=require('playwright'),fs=require('fs'),serve=require('../../tools/serve.cjs');
(async()=>{process.chdir(__dirname);const [a,b,st]=process.argv.slice(2).map(Number);fs.mkdirSync('frames',{recursive:true});const s=await serve();
const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const g=await br.newPage({viewport:{width:1080,height:1920}});g.on('pageerror',e=>console.log('ERR',e.message));await g.goto(s.url+'/ss/film/index.html');await g.waitForFunction('window.ready',null,{timeout:120000});
for(let f=a;f<b;f+=st){const o=`frames/${String(f).padStart(5,'0')}.jpg`;if(fs.existsSync(o))continue;await g.evaluate(t=>window.renderAt(t),f/30);await g.screenshot({path:o+'.tmp',type:'jpeg',quality:92});fs.renameSync(o+'.tmp',o)}await br.close();s.close();console.log('done',a)})();
