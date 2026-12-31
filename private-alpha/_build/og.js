// the picture people see when the link is shared: node private-alpha/_build/og.js -> img/og.jpg, and img/og-access.jpg for the sign-up page (1200 x 630)
const {chromium}=require('playwright'),fs=require('fs'),R=__dirname+'/../',b=f=>fs.readFileSync(R+f).toString('base64');
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1200,height:630}});
await p.setContent(`<style>@font-face{font-family:I;src:url(data:font/woff2;base64,${b('fonts/instrument-sans-latin.woff2')});font-weight:400 700}*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;font-family:I,"Noto Color Emoji";color:#f3f6f9;background:#07090c;overflow:hidden;position:relative}
.bg{position:absolute;inset:-10px;background:url(data:image/jpeg;base64,${b('img/room-poster.jpg')}) center/cover;filter:brightness(1.25)}.sh{position:absolute;inset:0;background:radial-gradient(ellipse 62% 74% at 50% 50%,rgba(7,9,12,.94),rgba(7,9,12,.8) 62%,rgba(7,9,12,.3))}
.c{position:absolute;inset:0;display:grid;justify-items:center;align-content:center;text-align:center}
.tag{font-size:27px;font-weight:600;color:#f0cf8a;border:1.5px solid rgba(240,207,138,.6);background:rgba(40,31,16,.75);border-radius:40px;padding:9px 26px}
h1{font-size:112px;line-height:1;letter-spacing:-.045em;font-weight:690;margin:26px 0 14px;white-space:nowrap}h2{font-size:49px;line-height:1.1;letter-spacing:-.03em;font-weight:650;margin-bottom:18px}h1 i{font-style:normal;color:#7be7da}
p{font-size:35px;line-height:1.3;color:#d5dce3;max-width:900px}
.b{margin-top:30px;display:flex;align-items:center;gap:22px}.btn{background:linear-gradient(180deg,#fff,#b9c1cc);color:#0d1115;font-weight:680;font-size:34px;border-radius:44px;padding:17px 42px}.u{font-size:32px;font-weight:600}
.me{position:absolute;left:34px;top:30px;display:flex;align-items:center;gap:14px;font-size:27px;font-weight:620}.me img{width:70px;height:70px;border-radius:50%;box-shadow:0 0 0 2px #07090c,0 0 0 5px #e3bd6b}</style>
<div class=bg></div><div class=sh></div><div class=me><img src="data:image/webp;base64,${b('img/mtg-face-200.webp')}">Invited by MTG 👑</div>
<div class=c style="padding-top:42px"><div class=tag>Private beta, by invitation</div><h1><i>Beta Testers Wanted.</i></h1><h2>Be One Of The First Inside Private Alpha.</h2><p>Register free. Invitations come by email, in small groups.</p><div class=b><span class=btn>Register Free</span><span class=u>mtgtribe.com/private-alpha</span></div></div>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
const shot=async f=>{await p.screenshot({path:R+'img/'+f,type:'jpeg',quality:86});console.log(f,(fs.statSync(R+'img/'+f).size/1024|0)+' KB')};await shot('og.jpg');
await p.evaluate(()=>{const q=s=>document.querySelector(s);q('.c p').textContent="It's free. I'll show you how to get on the list.";q('.btn').textContent='Get Access';q('.u').textContent='mtgtribe.com/private-alpha/access'});await shot('og-access.jpg');await br.close()})()
