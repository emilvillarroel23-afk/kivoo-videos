// node render.js DIR worker total [t1,t2...]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const [,,dir,w,n,only]=process.argv,D=path.resolve(dir);(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log(e.message));
await p.goto('file://'+D+'/index.html');await p.evaluate(()=>document.fonts.load('900 50px Inter'));const N=await p.evaluate(()=>Math.floor(DUR*30));
const list=only?only.split(',').map(s=>Math.round(s*30)):[...Array(N).keys()].filter(i=>i%n==w);
for(const i of list){const d=await p.evaluate(t=>{draw(t);return c.toDataURL('image/jpeg',.95)},i/30);fs.writeFileSync(D+(only?`/t${String(i).padStart(4,0)}.jpg`:`/f/${String(i).padStart(4,0)}.jpg`),Buffer.from(d.split(',')[1],'base64'))}await b.close()})()
