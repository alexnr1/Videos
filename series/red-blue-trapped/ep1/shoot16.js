const { chromium } = require('playwright');
const [, , file, list, prefix] = process.argv;
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 960, height: 540 } });
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + file + '?t=0');
  await pg.evaluate(() => { cv.width = 960; cv.height = 540; SC = 1; });
  if (list === 'info') { console.log(await pg.evaluate(() => JSON.stringify({ END, S_TITLE, S_WHITE, S_LAVA, S_ELEV, S_DOORS, S_ENDC, JR, CRUMB, CATCH, CF, PULL, Q0 }))); await b.close(); return; }
  const L = list === 'shots' ? await pg.evaluate(() => [...new Set(SHOTS.map(s => +(s[0] + 0.6).toFixed(2)))]) : list.split(',').map(Number);
  for (const t of L) { await pg.evaluate(t => window.__frame(t), t);
    const url = await pg.evaluate(() => cv.toDataURL('image/png')); require('fs').writeFileSync(`${prefix}_${t.toFixed(2).padStart(7, '0')}.png`, Buffer.from(url.slice(22), 'base64')); }
  console.log('errors:', errs.length ? errs : 'none'); await b.close(); })();
