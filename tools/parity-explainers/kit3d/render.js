// node render.js FILM SHAPE VARIANT test t1,t2 OUT  |  range FROM TO OUT  |  info      (SHAPE 16x9 9x16 4x5, VARIANT site mtg)
// While the camera flies fast a frame is several moments of the shutter (fNNNNN_0..n.jpg); mix.py averages them.
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const[fl,sh,va,mode,...a]=process.argv.slice(2);
(async()=>{const[w,h]={'16x9':[1920,1080],'9x16':[1080,1920],'4x5':[1080,1350]}[sh],b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:w,height:h}});let bad=0;p.setDefaultTimeout(60000);p.on('pageerror',e=>{bad=1;console.error('PAGEERR',e.message,(e.stack||'').split('\n').slice(1,3).join(' '))});
 await p.goto('file://'+path.join(__dirname,'stage.html')+`?f=${fl}&s=${sh}&v=${va}`);await p.waitForFunction(()=>window.READY===true,null,{timeout:45000}).catch(()=>{bad=1});if(bad)process.exit(3);
 const fps=30,I=await p.evaluate(()=>INFO);const shot=async(t,f,q=95)=>{await p.evaluate(t=>R(t),t);if(bad)process.exit(3);await p.screenshot({path:f,type:'jpeg',quality:q})};
 if(mode=='info')console.log(JSON.stringify(I));
 else if(mode=='test'){fs.mkdirSync(a[1],{recursive:true});for(const t of a[0].split(',').map(Number)){await shot(t,path.join(a[1],`t${t.toFixed(2).padStart(6,'0')}.jpg`),88);const q=await p.evaluate(()=>QA());if(q.length)console.log(t,JSON.stringify(q))}}
 else{fs.mkdirSync(a[2],{recursive:true});for(let f=+a[0];f<Math.min(+a[1],Math.round(I.T*fps));f++){const t=f/fps,n=path.join(a[2],'f'+String(f).padStart(5,'0'));if(fs.existsSync(n+'.jpg')||fs.existsSync(n+'_3.jpg'))continue;const z=I.FAST.find(q=>t>q[0]&&t<q[1]);if(z&&z[2]>12){for(let k=0;k<4;k++)await shot(t+k/4*.55/fps,`${n}_${k}.jpg`)}else await shot(t,n+'.jpg')}}
 await b.close()})();
