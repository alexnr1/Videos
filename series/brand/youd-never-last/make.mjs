// node make.mjs   profile picture (1080x1080) and YouTube banner (2560x1440) for "You'd Never Last", drawn with the cavemen video's cast.
// needs ../../cavemen-winter/build/ep.html (python3 ../../midnight-breach/engine/build.py ../../cavemen-winter)
import { open } from '../../midnight-breach/engine/browser.mjs'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)), cw = path.resolve(here, '../../cavemen-winter'), tmp = cw + '/build/brand'; fs.mkdirSync(tmp + '/build', { recursive: true });
fs.writeFileSync(tmp + '/build/ep.html', fs.readFileSync(cw + '/build/ep.html', 'utf8').replace(/window\.SIZE *= *[^;]*;/, 'window.SIZE = [2560, 1440];'));
const { b, p, errs } = await open(tmp), save = (n, u) => fs.writeFileSync(`${here}/../../../channel/youd-never-last/${n}`, Buffer.from(u, 'base64'));
save('profile-picture.png', await p.evaluate(() => { window.NOCAP = true; const t = 2.2; __frame(0); flat(); C.scale(4 / 3, 4 / 3); BOIL = 1;
  C.fillStyle = '#0a1030'; C.fillRect(0, 0, 1920, 1080); C.save(); C.beginPath(); C.rect(0, 0, 960, 1080); C.clip(); C.fillStyle = rad(960, 520, 800, '#8fd0ff', [.45, '#2f74d0'], '#0e2a6e'); C.fillRect(0, 0, 1920, 1080); for (let i = 0; i < 46; i++) { C.fillStyle = 'rgba(255,255,255,.95)'; C.fill(oval(420 + rnd(i) * 540, rnd(i * 3) * 1080, 7 + rnd(i * 5) * 13)); } C.restore();
  C.save(); C.beginPath(); C.rect(960, 0, 960, 1080); C.clip(); C.fillStyle = rad(960, 520, 800, '#ffd45a', [.45, '#ff8a1e'], '#a82a10'); C.fillRect(0, 0, 1920, 1080); for (let i = 0; i < 9; i++) { const a = -1.5 + i * .375; C.fillStyle = 'rgba(255,240,160,.22)'; C.beginPath(); C.moveTo(960, 560); C.lineTo(960 + 1200 * cos(a - .08), 560 + 1200 * sin(a - .08)); C.lineTo(960 + 1200 * cos(a + .08), 560 + 1200 * sin(a + .08)); C.fill(); } blaze(t, 1385, 1010, 1.15, { g: .3 }); C.restore();
  const bg = mk(2560, 1440); bg.drawImage(MAIN.canvas, 0, 0);
  K_(t, 960, 1960, 2.5, { ...K0, shiver: 0, look: [0, 0], wide: 1.25, m: 'mT', brow: -1 }, { ...COLD, b: '#ff9a3e', ca: .12, wa: .3, sh: 0 });
  C.save(); C.beginPath(); C.moveTo(1132, 895); C.lineTo(1230, 895); C.lineTo(1230, 1080); C.lineTo(1199, 1080); C.lineTo(1196, 985); C.lineTo(1186, 950); C.lineTo(1160, 926); C.closePath(); C.clip(); C.drawImage(bg.canvas, 0, 0, 1920, 1080); C.restore();
  C.globalCompositeOperation = 'soft-light'; C.fillStyle = rad(960, 560, 420, 'rgba(255,244,225,.75)', 'rgba(255,244,225,0)'); C.fillRect(0, 0, 1920, 1080); C.globalCompositeOperation = 'source-over';
  const k = mk(1080, 1080); k.drawImage(MAIN.canvas, 560, 0, 1440, 1440, 0, 0, 1080, 1080); return k.canvas.toDataURL('image/png').split(',')[1]; }));
save('youtube-banner.png', await p.evaluate(() => { window.NOCAP = true; const t = 2.2; __frame(0); flat(); C.scale(4 / 3, 4 / 3); BOIL = 1;
  C.save(); C.translate(0, 0); land(t, { px: 40, moon: [1180, 250], gy: 700 }); C.restore(); for (let i = 0; i < 160; i++) { C.fillStyle = `rgba(255,255,255,${.35 + .6 * rnd(i * 7)})`; C.fill(oval(rnd(i) * 1920, rnd(i * 3) * 1080, 2 + rnd(i * 5) * 5)); }
  glow(1560, 860, 760, FIRE, .5); G(1650, 745, .44, 0, () => mammoth(t, { walk: 0 })); K_(t, 285, 1010, .9, { ...K0, shiver: 0, look: [10, 1], wide: 1.25, m: 'mT' }, COLD);
  C.fillStyle = rad(960, 540, 640, 'rgba(6,8,28,.6)', 'rgba(6,8,28,0)'); C.fillRect(0, 0, 1920, 1080);
  F_(t, 1225, 1078, .42, { ...UG, m: 'grin', L: [-170, -430], R: [170, -430] }, {}); F_(t, 715, 1078, .42, { ...OONA, m: 'smile' }, {}); blaze(t, 970, 1050, .7);
  txt("YOU'D NEVER LAST", 960, 560, 148, '#fff4dc', { sw: 20, ls: 3 }); txt('THE ICE AGE. YOUR OWN BODY. CHRISTMAS DINNER.', 960, 644, 45, '#ffb02e', { sw: 10, ls: 2 });
  return MAIN.canvas.toDataURL('image/png').split(',')[1]; }));
console.log(errs.length ? errs : 'ok'); await b.close();
