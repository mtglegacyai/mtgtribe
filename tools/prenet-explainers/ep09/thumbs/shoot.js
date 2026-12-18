const {chromium}=require('playwright');const D=process.env.TD||__dirname;
const V=[['tt',1080,1920,'1-TikTok-cover-9x16'],['pin',1000,1500,'2-Pinterest-pin-2x3'],['fb',1080,1920,'3-Facebook-Reels-cover-9x16'],['tg',1080,1920,'4-Telegram-status-9x16'],['ig',1080,1920,'5-Instagram-Reels-cover-9x16'],['yt',1280,720,'6-YouTube-thumbnail-16x9']];
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
for(const [v,w,h,n] of V){const p=await b.newPage({viewport:{width:w,height:h}});await p.goto(`file://${D}/cover.html?v=${v}`);await p.waitForTimeout(800);await p.evaluate(()=>document.fonts.ready);
const ov=await p.evaluate(()=>{const r=[...document.querySelectorAll('#w > *, #w .rib, #w .zc, #w .A, #w .pill')].map(e=>e.getBoundingClientRect());return r.filter(x=>x.right>innerWidth+1||x.left<-1||x.bottom>innerHeight+1).length});
await p.screenshot({path:`${process.env.OUT||D}/PRENET-Promo-3-${n}.jpg`,type:'jpeg',quality:90});console.log(n,'outside:',ov);}
await b.close();})();
