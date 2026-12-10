const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const [, , HTML, OUT, I0, I1, MODE] = process.argv;   // usage: node record16.js <page.html> <out-dir> [frame0 frame1] [audio|video]
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 960, height: 540 } });
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + HTML + '?t=0');
  if (MODE !== 'video') {
  const wavB64 = await pg.evaluate(async () => {
    const SR = 48000, len = Math.ceil(SR * (END + 0.2));
    AC = new OfflineAudioContext(2, len, SR);
    master = AC.createGain(); master.gain.value = 0.9;
    const comp = AC.createDynamicsCompressor(); comp.threshold.value = -14; comp.ratio.value = 4; master.connect(comp); comp.connect(AC.destination);
    noiseBuf = AC.createBuffer(1, SR * 2, SR); const d = noiseBuf.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    bus = null; scheduleSound(0);
    const buf = await AC.startRendering();
    const L = buf.getChannelData(0), R = buf.getChannelData(1), n = L.length;
    const ab = new ArrayBuffer(44 + n * 4), v = new DataView(ab);
    const w = (o, s) => { for (let i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i)); };
    w(0, 'RIFF'); v.setUint32(4, 36 + n * 4, true); w(8, 'WAVE'); w(12, 'fmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 2, true);
    v.setUint32(24, SR, true); v.setUint32(28, SR * 4, true); v.setUint16(32, 4, true); v.setUint16(34, 16, true); w(36, 'data'); v.setUint32(40, n * 4, true);
    for (let i = 0, o = 44; i < n; i++, o += 4) { v.setInt16(o, Math.max(-1, Math.min(1, L[i])) * 32767, true); v.setInt16(o + 2, Math.max(-1, Math.min(1, R[i])) * 32767, true); }
    let s = ''; const u = new Uint8Array(ab); for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000));
    return btoa(s);
  });
  fs.writeFileSync(OUT + '/audio.wav', Buffer.from(wavB64, 'base64'));
  console.log('audio done');
  }
  if (MODE === 'audio') { await b.close(); return; }
  // 2) frames at 1920x1080, straight from the canvas (no HTML buttons)
  await pg.evaluate(() => { cv.width = 1920; cv.height = 1080; SC = 2; });
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', OUT + '/video.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] });
  const END_S = await pg.evaluate(() => END);
  const N = Math.round(END_S * 30);
  const a0 = I0 ? +I0 : 0, a1 = I1 ? Math.min(+I1, N) : N;
  for (let i = a0; i < a1; i++) {
    const url = await pg.evaluate(t => { window.__frame(t); return cv.toDataURL('image/jpeg', 0.93); }, i / 30);
    const buf = Buffer.from(url.slice(url.indexOf(',') + 1), 'base64');
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 300 === 0) console.log('frame', i, '/', N);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  console.log('page errors:', errs.length ? errs : 'none'); await b.close();
})();
