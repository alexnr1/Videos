// node thumb.mjs: YouTube thumbnails -> build/thumb-a.png (Nan at the foot of the 60 m bump), thumb-b.png (the bus in two)
import { open } from '../../midnight-breach/engine/browser.mjs'; import fs from 'fs'; import path from 'path';
const { b, p } = await open(path.resolve('.'));
for (const k of (process.argv[2] || 'ab')) { const u = await p.evaluate(k => { const c0 = cam;
  const T_ = (s, x, y, z, c, r = 0) => { C.save(); C.translate(x, y); C.rotate(r); C.font = `${z}px AB`; C.textAlign = 'center'; C.textBaseline = 'middle'; C.lineJoin = 'round'; C.shadowColor = 'rgba(0,0,0,.6)'; C.shadowBlur = 30; C.shadowOffsetY = 10; C.lineWidth = z * .20; C.strokeStyle = '#0c0d12'; C.strokeText(s, 0, 0); C.shadowColor = 'transparent'; C.fillStyle = c; C.fillText(s, 0, 0); C.restore(); };
  const old = [...SCN]; SCN.length = 0;
  if (k === 'a') SCN.push({ a: 0, act: t => { setB(6); put(NAN, rest(NAN, -128, { G: z => 0 }), 0, 0); drv(NAN, t, { face: { wd: .6, open: .4 } }); }, cams: [[0, () => cam([-2.3, .75, -133.6], [-1.5, 5.9, -112], 62, { hand: 0, box: 60 })]] });
  else SCN.push(...old);
  const t = k === 'a' ? 21.7 : 182.14; FRAME(t); if (k !== 'a') { CAM.position.set(-12.2, 1.0, 1.6); CAM.up.set(0, 1, 0); CAM.lookAt(0, 2.45, .25); CAM.fov = 37; CAM.updateProjectionMatrix(); GL.render(SC, CAM); } C.setTransform(1, 0, 0, 1, 0, 0); C.drawImage(GL.domElement, 0, 0); C.globalCompositeOperation = 'soft-light'; C.globalAlpha = .45; C.drawImage(GL.domElement, 0, 0); C.globalAlpha = 1; C.globalCompositeOperation = 'source-over';
  if (k === 'a') { T_('NAN', 520, 140, 205, '#8ff0d8'); T_('vs THIS', 1230, 140, 205, '#ffd21c'); }
  SCN.length = 0; SCN.push(...old); return C.canvas.toDataURL('image/png'); }, k); fs.writeFileSync(`build/thumb-${k}.png`, Buffer.from(u.split(',')[1], 'base64')); }
await b.close();
