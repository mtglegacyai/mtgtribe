const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.error('ERR', e.message)); await p.goto('http://127.0.0.1:8795/stage/cover.html'); await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
  await p.waitForTimeout(300); await p.screenshot({ path: 'cover-raw.png' }); await b.close(); })();
