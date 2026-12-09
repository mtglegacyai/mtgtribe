const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
let p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/vert-bg.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
for(const f of ['400 100px Anton','800 40px Manrope','40px "Noto Color Emoji"'])await p.evaluate(f=>document.fonts.load(f),f);await p.waitForTimeout(300);
await p.screenshot({path:'vert-bg.png'});await p.close();
p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/anim.html',{waitUntil:'networkidle'});await p.waitForFunction(()=>window.READY===true);
for(const f of ['800 40px Manrope','40px "Noto Color Emoji"'])await p.evaluate(f=>document.fonts.load(f),f);
for(let i=0;i<42;i++){await p.evaluate(t=>window.R(t),i/30);await p.screenshot({path:`af/a${String(i).padStart(3,'0')}.png`,omitBackground:true,clip:{x:0,y:1240,width:1080,height:280}});}
await b.close()})()
