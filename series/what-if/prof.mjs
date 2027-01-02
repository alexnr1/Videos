// node prof.mjs <episode> t...: where the time goes in one frame
import { open, grab } from '../midnight-breach/engine/browser.mjs'; import path from 'path';
const [d, ...ts] = process.argv.slice(2), { b, p } = await open(path.resolve(d));
for (const t of ts) console.log(t, JSON.stringify(await p.evaluate(t => { const g = GL.getContext(), px = new Uint8Array(4), R = (n, f) => { const t0 = performance.now(); f(); g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, px); return Math.round(performance.now() - t0); }, o = {}; FRAME(t); FRAME(t); GL.info.autoReset = false; GL.info.reset(); o.full = R('full', () => FRAME(t)); o.calls = GL.info.render.calls; o.tris = GL.info.render.triangles; o.render = R('', () => GL.render(SC, CAM)); GL.shadowMap.autoUpdate = false; o.noShadowPass = R('', () => GL.render(SC, CAM)); GL.shadowMap.autoUpdate = true;
GL.shadowMap.autoUpdate = false; const A = GL.getContextAttributes(); o.aa = A.antialias; GL.shadowMap.autoUpdate = true; const t1 = performance.now(); __jpg(t, .95); o.jpgFull = Math.round(performance.now() - t1); return o; }, +t)));
await b.close();
