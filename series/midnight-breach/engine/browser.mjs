// shared page loader for still.mjs / render.mjs / bed.mjs
import { createRequire } from 'module'; const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { pw = createRequire('/opt/node22/lib/node_modules/')('playwright'); }
export async function open(dir) {
  const b = await pw.chromium.launch({ args: ['--disable-gpu'] }), p = await b.newPage({ viewport: { width: 1080, height: 1920 } }), errs = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + dir + '/build/ep.html'); await p.waitForTimeout(200); if (errs.length) throw new Error('page not ready: ' + errs.join(' | ')); await Promise.race([p.waitForFunction(() => window.READY === true, null, { timeout: 180000 }), new Promise((_, no) => p.on('pageerror', e => setTimeout(() => no(e), 3000)))]).catch(() => { throw new Error('page not ready: ' + errs.join(' | ')); });
  return { b, p, errs };
}
// draw frame t and hand back a JPEG: the canvas encodes itself, no screenshot round trip
export const grab = async (p, t, q = 0.95) => Buffer.from(await p.evaluate(([t, q]) => window.__jpg(t, q), [t, q]), 'base64');
