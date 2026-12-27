// node tres/render3.js DIR worker total [t1,t2...]  (desde estudio/): fotogramas de una escena 3D
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const [,,dir,w,n,only]=process.argv,B=path.resolve(__dirname,'..'),D=path.resolve(dir);
const TY={'.js':'text/javascript','.html':'text/html'};
const sv=http.createServer((q,r)=>{const f=path.join(B,path.normalize(decodeURIComponent(q.url.split('?')[0])));if(!f.startsWith(B)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':TY[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)});
sv.listen(0,'127.0.0.1',async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage();p.on('pageerror',e=>console.log('ERROR',e.message));p.on('console',m=>{if(m.type()=='error')console.log(m.text().slice(0,400))});
await p.goto(`http://127.0.0.1:${sv.address().port}/${path.relative(B,D)}/index.html`);await p.waitForFunction(()=>window.LISTO,null,{timeout:60000});await p.evaluate(()=>document.fonts.load('900 50px Inter'));const N=await p.evaluate(()=>Math.floor(DUR*30));
const list=only?only.split(',').map(s=>Math.round(s*30)):[...Array(N).keys()].filter(i=>i%n==w);const t0=Date.now();let k=0;
for(const i of list){const o=D+(only?`/t${String(i).padStart(4,0)}.jpg`:`/f/${String(i).padStart(4,0)}.jpg`);if(!only&&fs.existsSync(o))continue;const d=await p.evaluate(t=>{draw(t);return c.toDataURL('image/jpeg',.94)},i/30);fs.writeFileSync(o,Buffer.from(d.split(',')[1],'base64'));k++}
console.log('ms/fotograma',Math.round((Date.now()-t0)/Math.max(1,k)));await b.close();sv.close()})
