const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
for(const [n,w,h,t] of [['badge',1280,720,1],['vert',1080,1920,0],['thumb',1920,1080,0]]){const p=await b.newPage({viewport:{width:w,height:h}});
await p.goto('file://'+process.cwd()+'/'+n+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
for(const f of ['400 100px Anton','800 40px Manrope','40px "Noto Color Emoji"'])await p.evaluate(f=>document.fonts.load(f),f);await p.waitForTimeout(300);
await p.screenshot({path:n+'.png',omitBackground:!!t});await p.close();}await b.close()})()
