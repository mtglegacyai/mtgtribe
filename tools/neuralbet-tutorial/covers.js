// The covers of both deposit videos: node covers.js WORK_DIR OUT_DIR   (WORK_DIR also holds the original's frames: o-title.png, o-steps.png, o-confirm.png)
// 1. takes the phone's sample screens from the stage at full sharpness, 2. draws the 16:9 covers (1280 x 720) and the 9:16 posters (720 x 1280).
// The middle of every picture stays clear for the play button (16:9: a circle of 200 px; 9:16: y 520 to 760 of 1280). No address on a website cover.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [, , W, OUT] = process.argv, A = 'neural-bet-deposit-withdraw-tutorial', B = 'neural-bet-deposit-withdrawal-tutorial';
const NB = 'file://' + path.resolve(__dirname, '../../neuralbet');
const css = `@font-face{font-family:Sora;src:url(${NB}/fonts/FONT_S) format('woff2');font-weight:100 900}@font-face{font-family:Manrope;src:url(${NB}/fonts/FONT_M) format('woff2');font-weight:100 900}
*{margin:0;box-sizing:border-box}body{position:relative;overflow:hidden;background:#050b24;color:#fff;font-family:Manrope}
.a{position:absolute}.g1{left:-22%;top:-30%;width:75%;height:110%;background:radial-gradient(closest-side,rgba(30,190,190,.52),transparent)}.g2{right:-24%;top:-10%;width:85%;height:120%;background:radial-gradient(closest-side,rgba(122,72,232,.55),transparent)}.g3{left:10%;bottom:-60%;width:90%;height:110%;background:radial-gradient(closest-side,rgba(40,84,235,.4),transparent)}
h1{font:800 104px/1 Sora;letter-spacing:-.055em}h1 b{font-weight:800;background:linear-gradient(100deg,#5fe0e0,#76aaff 45%,#b698ff);-webkit-background-clip:text;color:transparent;padding:0 .06em .12em 0;margin-bottom:-.12em;display:inline-block}
p{font:700 38px/1.2 Manrope;color:#dbe6ff}.bot{background:url(${NB}/img/bot.webp) 0 0/900% 100% no-repeat}.coin{background:url(${NB}/img/coin.webp) 0 0/1600% 100% no-repeat;filter:drop-shadow(0 14px 22px rgba(0,2,20,.6))}
.ph{filter:drop-shadow(0 40px 60px rgba(0,2,20,.7))}.fr{border-radius:26px;box-shadow:0 0 0 3px #a9c0ff,0 40px 70px rgba(0,2,20,.7);overflow:hidden}.fr img{display:block;width:100%}`;
const coin = (x, y, s, f, r = 0) => `<div class="a coin" style="left:${x}px;top:${y}px;width:${s}px;height:${s}px;background-position-x:${f / 15 * 100}%;transform:rotate(${r}deg)"></div>`;
const bot = (x, y, s, f) => `<div class="a bot" style="left:${x}px;top:${y}px;width:${s}px;height:${s}px;background-position-x:${f / 8 * 100}%"></div>`;
const bg = '<div class="a g1"></div><div class="a g2"></div><div class="a g3"></div>';
(async () => {
  const b = await chromium.launch(), f = fs.readdirSync(path.resolve(__dirname, '../../neuralbet/fonts')), fo = k => f.find(x => x.toLowerCase().includes(k) && x.endsWith('.woff2'));
  const st = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1.5 }); await st.goto('file://' + path.resolve(__dirname, 'stage/stage.html')); await st.evaluate(() => window.READY);
  await st.evaluate(() => document.querySelectorAll('.smp').forEach(e => e.style.color = '#cbd8f8')); await st.addStyleTag({ content: '#bg,#scenes,#sidebot,#ann,#step,#hud,#emo,#cap,#fing,#rings{display:none!important}html,body,#stage{background:transparent!important}' });
  for (const [t, n] of [[46.0, 'home'], [84.9, 'send'], [191.3, 'back']]) { await st.evaluate(t => window.R(t), t); await st.locator('#phone').screenshot({ path: path.join(W, 'ph-' + n + '.png'), omitBackground: true }); }
  const url = n => 'file://' + path.resolve(W, n);
  const pages = {
    [A + '|w']: `${bg}<div class="a" style="left:56px;top:142px"><h1 style="font-size:82px">Deposit &amp;<br><b>Withdraw</b></h1></div><p class="a" style="left:58px;top:506px;width:420px">Every tap,<br>step by step</p>${bot(330, 480, 200, 7)}
      <img class="a ph" src="${url('ph-back.png')}" style="left:1010px;top:86px;width:320px;transform:rotate(9deg)"><img class="a ph" src="${url('ph-home.png')}" style="left:796px;top:44px;width:330px;transform:rotate(-5deg)">${coin(726, 78, 92, 1, -10)}${coin(738, 560, 112, 14, 8)}${coin(1150, 590, 96, 2, 6)}`,
    [A + '|v']: `${bg}<div class="a" style="left:0;top:96px;width:720px;text-align:center"><p style="font-size:46px;color:#fff;font-weight:800">How To</p><h1 style="font-size:106px;margin-top:10px"><b>Deposit</b><br><b>&amp; Withdraw</b></h1><p style="font-size:42px;margin-top:4px">On Neural Bet, step by step</p></div>
      <img class="a ph" src="${url('ph-back.png')}" style="left:372px;top:812px;width:300px;transform:rotate(7deg)"><img class="a ph" src="${url('ph-home.png')}" style="left:60px;top:790px;width:320px;transform:rotate(-5deg)">${bot(262, 1000, 230, 7)}${coin(44, 560, 96, 1, -10)}${coin(588, 590, 104, 14, 8)}${coin(600, 1130, 92, 2, 6)}`,
    [B + '|w']: `${bg}<div class="a" style="left:56px;top:190px"><h1 style="font-size:98px">The<br><b>Original</b></h1></div><p class="a" style="left:58px;top:450px;width:460px;font-size:36px">Neural Bet's own video</p>
      <div class="a fr" style="left:1010px;top:92px;width:310px;transform:rotate(8deg)"><img src="${url('o-confirm.png')}"></div><div class="a fr" style="left:800px;top:62px;width:330px;transform:rotate(-4deg)"><img src="${url('o-title.png')}"></div>`,
    [B + '|v']: `<img class="a" src="${url('o-title.png')}" style="left:0;top:0;width:720px;height:1280px"><p class="a" style="left:0;top:1150px;width:720px;text-align:center;font-size:36px;color:#fff">Neural Bet's own video</p>`,
  };
  for (const [k, h] of Object.entries(pages)) {
    const [n, o] = k.split('|'), v = o === 'v', p = await b.newPage({ viewport: v ? { width: 720, height: 1280 } : { width: 1280, height: 720 }, deviceScaleFactor: 1 });
    const file = path.join(W, `cover-${n}-${o}.html`); fs.writeFileSync(file, `<!doctype html><meta charset="utf-8"><style>${css.replace('FONT_S', fo('sora')).replace('FONT_M', fo('manrope'))}body{width:${v ? 720 : 1280}px;height:${v ? 1280 : 720}px}</style>${h}`);
    await p.goto('file://' + file); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300); const png = path.join(W, `cover-${n}-${o}.png`); await p.screenshot({ path: png });
    const py = v ? `im.save(${JSON.stringify(path.join(OUT, n + '-poster.webp'))},quality=84,method=6)` : `[im.resize((w,w*9//16),Image.LANCZOS).save(${JSON.stringify(path.join(OUT, n))}+'-cover-%d.webp'%w,quality=84,method=6) for w in (640,960,1280)];im.save(${JSON.stringify(path.join(OUT, n + '-cover-1280.jpg'))},quality=86,optimize=True)`;
    execFileSync('python3', ['-c', `from PIL import Image;im=Image.open(${JSON.stringify(png)}).convert('RGB');${py}`]);
  }
  await b.close(); console.log('covers written to', OUT);
})();
