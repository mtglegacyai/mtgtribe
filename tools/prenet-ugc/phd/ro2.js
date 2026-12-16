const {chromium}=require('playwright');const fs=require('fs');const D=process.argv[2],A=+process.argv[3],B=+process.argv[4];
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+D+'/ov2.html');await p.waitForFunction(()=>window.READY===true);fs.mkdirSync(D+'/of2',{recursive:true});
for(let f=A;f<B;f++){await p.evaluate(t=>R(t),f/30);await p.screenshot({path:`${D}/of2/o${String(f).padStart(5,'0')}.png`,omitBackground:true});}
await b.close()})();
