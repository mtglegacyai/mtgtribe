// node still.js OUT.png WIDTH HEIGHT SECOND "[eye],[look],lens": one clean picture of a scene (no words, no face), any shape. TABLE scene by default.
const {chromium}=require('playwright'),path=require('path');const[out,w,h,t,c,k='T']=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:+w,height:+h}});p.on('pageerror',e=>console.error(e.message));
await p.route(/world\.js/,async r=>{const s=require('fs').readFileSync(path.join(__dirname,'../../parity-explainers/kit3d/world.js'),'utf8').replace('const cv=$(',`W=${w};H=${h};const cv=$(`).replace(/const (\[?W\s*,\s*H)/,'let $1');await r.fulfill({body:s,contentType:'text/javascript'})});
await p.goto('file://'+path.join(__dirname,'../film-long.html')+'?s=9x16&v=site');await p.waitForFunction(()=>window.READYL===true);
await p.evaluate(([t,c,k])=>{const[e,l,f]=JSON.parse('['+c+']'),x=PL[k];G.begin();G.cam(V.add(e,[x,0,0]),V.add(l,[x,0,0]),f);ground(x);hills(x);trees(x,t);(SC[k]||NS[k])(t,x);const E={...(ENV[k]||NE(k,t))};E.sc=[x,0,Math.min(0,l[2])-1];E.foc=V.ln(V.sub(e,l));G.end(E);for(const i of document.querySelectorAll('#stage>*'))if(i.id!='cv')i.style.display='none'},[+t,c,k]);
await p.screenshot({path:out});await b.close()})();
