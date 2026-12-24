// Inside The Gap, frame by frame.  node render.js SHAPE VARIANT test t1,t2 OUT  |  node render.js SHAPE VARIANT range FROM TO OUT  |  ... info
// Frames inside a whip pan are the average of 8 moments (a real shutter): fNNNNN_0..7.jpg, joined by mix.py.
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const[sh,va,mode,...a]=process.argv.slice(2);
(async()=>{const[w,h]={'16x9':[1920,1080],'9x16':[1080,1920],'4x5':[1080,1350]}[sh],b=await chromium.launch(),p=await b.newPage({viewport:{width:w,height:h}});let bad=0;p.on('pageerror',e=>{bad=1;console.error('PAGEERR',e.message,(e.stack||'').split('\n')[1])});
 await p.goto('file://'+path.join(__dirname,'stage/stage.html')+`?s=${sh}&v=${va}`);await p.waitForFunction(()=>window.READY===true,null,{timeout:15000}).catch(()=>{bad=1});if(bad)process.exit(3);
 const fps=30,T=await p.evaluate(()=>TL.T),WH=await p.evaluate(()=>WHIP);const shot=async(t,f,q=95)=>{await p.evaluate(t=>R(t),t);if(bad)process.exit(3);await p.screenshot({path:f,type:'jpeg',quality:q})};
 if(mode=='info')console.log(JSON.stringify(await p.evaluate(()=>({...INFO,SEG:TL.SEG}))));
 else if(mode=='test'){fs.mkdirSync(a[1],{recursive:true});for(const t of a[0].split(',').map(Number)){await shot(t,path.join(a[1],`t${t.toFixed(2).padStart(6,'0')}.jpg`),86);const q=await p.evaluate(()=>QA());if(q.length)console.log(t,JSON.stringify(q))}}
 else{fs.mkdirSync(a[2],{recursive:true});for(let f=+a[0];f<Math.min(+a[1],Math.round(T*fps));f++){const t=f/fps,n=path.join(a[2],'f'+String(f).padStart(5,'0'));if(WH.some(w=>t>w[0]-.02&&t<w[1]+.02))for(let k=0;k<8;k++)await shot(t+k/8*.6/fps,`${n}_${k}.jpg`);else await shot(t,n+'.jpg')}}
 await b.close()})();
