// single stills for a quick look: node snap.cjs FOLDER 3.5 12 47.2
const {chromium}=require('playwright'),fs=require('fs'),serve=require('../../tools/serve.cjs');
(async()=>{process.chdir(__dirname);const s=await serve();
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const g=await b.newPage({viewport:{width:1080,height:1920}});g.on('console',m=>m.type()=='error'&&console.log(m.text().slice(0,500)));g.on('pageerror',e=>console.log('ERR',e.message));
await g.goto(s.url+'/ss/film/index.html');await g.waitForFunction('window.ready',null,{timeout:60000});
const D=process.argv[2];fs.mkdirSync(D,{recursive:true});for(const n of process.argv.slice(3)){const t=Date.now();await g.evaluate(n=>window.renderAt(+n),n);await g.screenshot({path:D+'/'+String(Math.round(n*100)).padStart(5,'0')+'.jpg',type:'jpeg',quality:88});process.stdout.write(n+':'+(Date.now()-t)+' ')}await b.close();s.close()})();
