// node rec.js <out.mp4> <i0> <i1>   (frames i0..i1-1 at 30 fps);  node rec.js audio <out.wav>
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const fs = require('fs');
const [, , A, B, C] = process.argv;
(async () => { const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + __dirname + '/' + (process.env.PAGE || 'ep.html')); await pg.waitForFunction(() => window.READY === true, null, { timeout: 120000 });
  if (A === 'audio') {
    const wav = await pg.evaluate(async () => {
      const SR = 48000, len = Math.ceil(SR * (END + 0.2)); AC = new OfflineAudioContext(2, len, SR);
      master = AC.createGain(); master.gain.value = 0.9; const comp = AC.createDynamicsCompressor(); comp.threshold.value = -14; comp.ratio.value = 4; master.connect(comp); comp.connect(AC.destination);
      noiseBuf = AC.createBuffer(1, SR * 2, SR); const d = noiseBuf.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
      bus = null; scheduleSound(0); const buf = await AC.startRendering();
      const L = buf.getChannelData(0), R = buf.getChannelData(1), n = L.length, ab = new ArrayBuffer(44 + n * 4), v = new DataView(ab);
      const w = (o, s) => { for (let i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i)); };
      w(0, 'RIFF'); v.setUint32(4, 36 + n * 4, true); w(8, 'WAVE'); w(12, 'fmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 2, true);
      v.setUint32(24, SR, true); v.setUint32(28, SR * 4, true); v.setUint16(32, 4, true); v.setUint16(34, 16, true); w(36, 'data'); v.setUint32(40, n * 4, true);
      for (let i = 0, o = 44; i < n; i++, o += 4) { v.setInt16(o, Math.max(-1, Math.min(1, L[i])) * 32767, true); v.setInt16(o + 2, Math.max(-1, Math.min(1, R[i])) * 32767, true); }
      let s = ''; const u = new Uint8Array(ab); for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(s); });
    fs.writeFileSync(B, Buffer.from(wav, 'base64')); console.log('audio done', errs); await b.close(); return; }
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'png', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', A], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = +B; i < +C; i++) { await pg.evaluate(t => window.__frame(t), i / 30); const buf = await pg.screenshot({ type: 'png' });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); if (i % 150 === 0) console.log(A, 'frame', i); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); console.log('done', A, 'errors:', errs.length ? errs : 'none'); await b.close(); })();
