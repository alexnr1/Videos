// node bed.mjs <episode dir>   the synth bed (sched.js) rendered offline -> build/bed.wav
import { open } from './browser.mjs'; import fs from 'fs'; import path from 'path';
const dir = path.resolve(process.argv[2]), { b, p, errs } = await open(dir);
const s = await p.evaluate(async () => {
  const SR = 48000; AC = new OfflineAudioContext(2, Math.ceil(SR * (END + 0.3)), SR); master = AC.createGain(); master.gain.value = 0.9;
  const c = AC.createDynamicsCompressor(); c.threshold.value = -14; c.ratio.value = 4; master.connect(c); c.connect(AC.destination);
  noiseBuf = AC.createBuffer(1, SR * 2, SR); const d = noiseBuf.getChannelData(0); let s0 = 7; for (let i = 0; i < d.length; i++) { s0 = (s0 * 16807) % 2147483647; d[i] = s0 / 1073741823.5 - 1; }
  scheduleSound(0); const buf = await AC.startRendering(), L = buf.getChannelData(0), R = buf.getChannelData(1), o = new Int16Array(L.length * 2);
  for (let i = 0; i < L.length; i++) { o[2 * i] = Math.max(-1, Math.min(1, L[i])) * 32767; o[2 * i + 1] = Math.max(-1, Math.min(1, R[i])) * 32767; }
  const u = new Uint8Array(o.buffer); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); });
const pcm = Buffer.from(s, 'base64'), h = Buffer.alloc(44); h.write('RIFF', 0); h.writeUInt32LE(36 + pcm.length, 4); h.write('WAVEfmt ', 8); h.writeUInt32LE(16, 16); h.writeUInt16LE(1, 20); h.writeUInt16LE(2, 22); h.writeUInt32LE(48000, 24); h.writeUInt32LE(192000, 28); h.writeUInt16LE(4, 32); h.writeUInt16LE(16, 34); h.write('data', 36); h.writeUInt32LE(pcm.length, 40);
fs.writeFileSync(dir + '/build/bed.wav', Buffer.concat([h, pcm])); console.log('bed.wav', (pcm.length / 192000).toFixed(1), 's, errors:', errs.length ? errs : 'none'); await b.close();
