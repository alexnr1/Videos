// node still.mjs <episode dir> <out dir> t1 t2 CUE CUE+0.5 ...   full 1080x1920 test frames + sheet.jpg
import { open, grab } from './browser.mjs'; import fs from 'fs'; import path from 'path'; import { execFileSync } from 'child_process';
const [, , d, out, ...ts] = process.argv, dir = path.resolve(d), T = JSON.parse(fs.readFileSync(dir + '/build/timing.json'));
const at = s => { if (!isNaN(+s)) return +s; const m = s.match(/^(\w+)([+-][\d.]+)?$/); if (!(m && m[1] in T.CUE)) throw new Error('unknown cue ' + s); return T.CUE[m[1]] + (+m[2] || 0); };
fs.mkdirSync(out, { recursive: true }); const N = Math.min(3, ts.length), files = ts.map((s, i) => `${out}/${String(i).padStart(2, '0')}_${s}.jpg`); let ms = 0, bad = [];
await Promise.all([...Array(N).keys()].map(async w => { const { b, p, errs } = await open(dir); for (let i = w; i < ts.length; i += N) { const t0 = Date.now(); fs.writeFileSync(files[i], await grab(p, at(ts[i]), 0.95)); ms += Date.now() - t0; } bad.push(...errs); await b.close(); }));
execFileSync('python3', [path.dirname(new URL(import.meta.url).pathname) + '/sheet.py', out + '/sheet.jpg', ...files]);
console.log(ts.length, 'frames,', Math.round(ms / ts.length), 'ms each, errors:', bad.length ? [...new Set(bad)] : 'none');
