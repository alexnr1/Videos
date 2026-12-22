// node bed.mjs <episode dir>   the synth bed (sched.js) rendered offline -> build/bed.wav
import { open } from './browser.mjs'; import fs from 'fs'; import path from 'path';
const dir = path.resolve(process.argv[2]), { b, p, errs } = await open(dir);
const dur = await p.evaluate(() => END), LONG = dur > 100;   // long videos: 24 s chunks in parallel pages, 6 s run-up, 30 ms crossfades
const s = LONG ? null : await p.evaluate(async () => {
  const SR = 48000; AC = new OfflineAudioContext(2, Math.ceil(SR * (END + 0.3)), SR); master = AC.createGain(); master.gain.value = 0.9;
  const c = AC.createDynamicsCompressor(); c.threshold.value = -14; c.ratio.value = 4; master.connect(c); c.connect(AC.destination);
  noiseBuf = AC.createBuffer(1, SR * 2, SR); const d = noiseBuf.getChannelData(0); let s0 = 7; for (let i = 0; i < d.length; i++) { s0 = (s0 * 16807) % 2147483647; d[i] = s0 / 1073741823.5 - 1; }
  scheduleSound(0); const buf = await AC.startRendering(), L = buf.getChannelData(0), R = buf.getChannelData(1), o = new Int16Array(L.length * 2);
  for (let i = 0; i < L.length; i++) { o[2 * i] = Math.max(-1, Math.min(1, L[i])) * 32767; o[2 * i + 1] = Math.max(-1, Math.min(1, R[i])) * 32767; }
  const u = new Uint8Array(o.buffer); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); });
async function long() { const SR = 48000, L = 24, PRE = 6, X = .03, n = Math.ceil((dur + .3) / L), out = new Float32Array(Math.ceil(SR * (dur + .3)) * 2), todo = [...Array(n).keys()];
  await Promise.all([p, null, null, null].map(async pg => { let q = null; if (!pg) { q = await open(dir); pg = q.p; }
    while (todo.length) { const i = todo.shift(), a = i * L, from = Math.max(0, a - PRE), to = Math.min(dur + .3, a + L + X); const b64 = await pg.evaluate(async ([from, a, to]) => {
      const SR = 48000; AC = new OfflineAudioContext(2, Math.ceil(SR * (to - from)), SR); master = AC.createGain(); master.gain.value = .9; const c = AC.createDynamicsCompressor(); c.threshold.value = -14; c.ratio.value = 4; master.connect(c); c.connect(AC.destination);
      noiseBuf = AC.createBuffer(1, SR * 2, SR); const d = noiseBuf.getChannelData(0); let s0 = 7; for (let i = 0; i < d.length; i++) { s0 = (s0 * 16807) % 2147483647; d[i] = s0 / 1073741823.5 - 1; }
      if (!window.TONE0) { window.TONE0 = tone; window.NOISE0 = noise; let r = 7; Math.random = () => (r = (r * 16807) % 2147483647) / 2147483647; } const len = to - from, ok = T => T >= 0 && T < len; tone = (T, ...q) => { if (ok(T)) TONE0(T, ...q); }; noise = (T, ...q) => { if (ok(T)) NOISE0(T, ...q); };
      scheduleSound(-from); const buf = await AC.startRendering(), k = Math.round((a - from) * SR), l = buf.getChannelData(0).subarray(k), r = buf.getChannelData(1).subarray(k), o = new Float32Array(l.length * 2); for (let i = 0; i < l.length; i++) { o[2 * i] = l[i]; o[2 * i + 1] = r[i]; }
      const u = new Uint8Array(o.buffer); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); }, [from, a, to]);
      const B = Buffer.from(b64, 'base64'), f = new Float32Array(B.buffer.slice(B.byteOffset, B.byteOffset + B.length)), o0 = Math.round(a * SR) * 2, xn = Math.round(X * SR), N = f.length / 2; for (let j = 0; j < N; j++) { let g = 1; if (i && j < xn) g = j / xn; if (i < n - 1 && j >= N - xn) g = (N - j) / xn; for (const ch of [0, 1]) if (o0 + 2 * j + ch < out.length) out[o0 + 2 * j + ch] += f[2 * j + ch] * g; } }
    if (q) { errs.push(...q.errs); await q.b.close(); } }));
  const o = new Int16Array(out.length); for (let i = 0; i < out.length; i++) o[i] = Math.max(-1, Math.min(1, out[i])) * 32767; return Buffer.from(o.buffer); }
const pcm = LONG ? await long() : Buffer.from(s, 'base64'), h = Buffer.alloc(44); h.write('RIFF', 0); h.writeUInt32LE(36 + pcm.length, 4); h.write('WAVEfmt ', 8); h.writeUInt32LE(16, 16); h.writeUInt16LE(1, 20); h.writeUInt16LE(2, 22); h.writeUInt32LE(48000, 24); h.writeUInt32LE(192000, 28); h.writeUInt16LE(4, 32); h.writeUInt16LE(16, 34); h.write('data', 36); h.writeUInt32LE(pcm.length, 40);
fs.writeFileSync(dir + '/build/bed.wav', Buffer.concat([h, pcm])); console.log('bed.wav', (pcm.length / 192000).toFixed(1), 's, errors:', errs.length ? errs : 'none'); await b.close();
