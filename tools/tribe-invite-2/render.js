// node render.js test t1,t2 OUT | range FROM TO OUT (finished frames are kept) | info
const {chromium}=require('playwright'),path=require('path'),fs=require('fs'),[mode,...a]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});let bad=0;p.setDefaultTimeout(60000);p.on('pageerror',e=>{bad=1;console.error('PAGEERR',e.message,(e.stack||'').split('\n').slice(1,4).join(' '))});
 await p.goto('file://'+path.join(__dirname,process.env.FILM||'film.html')+'?s=9x16&v=site&av='+(process.env.AV||'av/'));await p.waitForFunction(()=>window.READY===true&&window.READYL!==false,null,{timeout:45000}).catch(()=>{bad=1});if(bad)process.exit(3);
 const I=await p.evaluate(()=>INFO),shot=async(t,f,q)=>{await p.evaluate(t=>R(t),t);if(bad)process.exit(3);await p.screenshot({path:f,type:'jpeg',quality:q})};
 if(mode=='info')console.log(JSON.stringify(I));
 else if(mode=='test'){fs.mkdirSync(a[1],{recursive:true});for(const t of a[0].split(',').map(Number)){const s=Date.now();await shot(t,path.join(a[1],`t${t.toFixed(2).padStart(6,'0')}.jpg`),85);const q=await p.evaluate(()=>QA());console.log(t,Date.now()-s,'ms',q.length?JSON.stringify(q):'')}}
 else{fs.mkdirSync(a[2],{recursive:true});for(let f=+a[0];f<Math.min(+a[1],Math.round(I.T*30));f++){const n=path.join(a[2],'f'+String(f).padStart(5,'0')+'.jpg');if(!fs.existsSync(n))await shot(f/30,n,95)}}
 await b.close()})();
