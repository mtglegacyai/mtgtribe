const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto(`file://${process.env.TD||__dirname}/cover.html?v=ig`);await p.waitForTimeout(800);
console.log(await p.evaluate(()=>{const r=[...document.querySelectorAll('#w > *')].map(e=>e.getBoundingClientRect());return [Math.min(...r.map(x=>x.top)),Math.max(...r.map(x=>x.bottom))]}));await b.close();})();
