// A real screen recording of mtgtribe.com/mint on a phone (390 x 844, 2x), scrolled steadily from the top menu to the very bottom.
const { chromium } = require('playwright'); const fs = require('fs');
const N = +process.argv[2] || 210, OUT = process.argv[3] || 'site';
(async () => { fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  await p.goto('http://127.0.0.1:8792/mint/', { waitUntil: 'networkidle' });
  await p.addStyleTag({ content: '#toast{display:none!important} html{scroll-behavior:auto!important}' });
  const H = await p.evaluate(() => document.documentElement.scrollHeight - innerHeight);
  for (let y = 0; y <= H; y += 300) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(40); }   // load every lazy picture first
  await p.waitForLoadState('networkidle'); await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(900);
  const A = 0.1, sc = q => q < A ? q * q / (2 * A * (1 - A)) : q > 1 - A ? 1 - (1 - q) * (1 - q) / (2 * A * (1 - A)) : (q - A / 2) / (1 - A);   // steady, soft start and stop
  for (let i = 0; i < N; i++) {
    await p.evaluate(y => scrollTo(0, y), Math.round(sc(i / (N - 1)) * H));
    await p.waitForTimeout(25);
    await p.screenshot({ path: `${OUT}/s${String(i).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 88 });
  }
  console.log('height', H, 'frames', N); await b.close(); })();
