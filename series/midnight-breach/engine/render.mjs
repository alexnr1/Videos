// node render.mjs <episode dir> [--only a-b] [--jobs n]   parallel render -> build/<slug>.mp4 (frame count comes from timing.json)
// 5-second segments; --only 40-52 re-renders just the segments that touch those seconds, the rest are reused.
import { open, grab } from './browser.mjs'; import { spawn, execFileSync } from 'child_process'; import fs from 'fs'; import path from 'path'; import os from 'os';
const a = process.argv.slice(2), dir = path.resolve(a[0]), opt = k => { const i = a.indexOf(k); return i < 0 ? null : a[i + 1]; };
const T = JSON.parse(fs.readFileSync(dir + '/build/timing.json')), EPJ = JSON.parse(fs.readFileSync(dir + '/episode.json')), F = T.FPS, SEG = 5 * F, n = Math.ceil(T.FRAMES / SEG), sd = dir + '/build/seg'; fs.mkdirSync(sd, { recursive: true });
const KB = Math.min(9000, Math.floor((EPJ.max_mb || 80) * 7650 / T.END) - 192);   // bitrate cap that keeps any length safely under GitHub's 100 MB
const seg = i => `${sd}/s${String(i).padStart(3, '0')}.mp4`, only = opt('--only')?.split('-').map(Number), jobs = +(opt('--jobs') || os.cpus().length), t0 = Date.now();
const todo = [...Array(n).keys()].filter(i => !only || !fs.existsSync(seg(i)) || (i * 5 < only[1] && (i + 1) * 5 > only[0])), all = []; let done = 0;
await Promise.all([...Array(Math.min(jobs, todo.length))].map(async () => { const { b, p, errs } = await open(dir);
  while (todo.length) { const i = todo.shift(), tmp = seg(i) + '.tmp.mp4', ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', F, '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', EPJ.preset || 'medium', '-crf', '20', '-maxrate', KB + 'k', '-bufsize', KB + 'k', '-threads', '1', '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-g', 2 * F, tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = i * SEG; f < Math.min(T.FRAMES, (i + 1) * SEG); f++) if (!ff.stdin.write(await grab(p, f / F))) await new Promise(r => ff.stdin.once('drain', r));
    ff.stdin.end(); if (await new Promise(r => ff.on('close', r))) throw new Error('ffmpeg failed on segment ' + i); fs.renameSync(tmp, seg(i)); if (++done % 4 === 0) console.log(`segments ${done}  ${((Date.now() - t0) / 1000).toFixed(0)}s`); }
  all.push(...errs); await b.close(); }));
if (all.length) { console.error('PAGE ERRORS', [...new Set(all)]); process.exit(1); }
fs.writeFileSync(sd + '/list.txt', [...Array(n).keys()].map(i => `file '${seg(i)}'`).join('\n')); const out = `${dir}/build/${T.NAME}.mp4`;
execFileSync('ffmpeg', ['-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', sd + '/list.txt', '-i', dir + '/build/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-aac_tns', '0', '-aac_pns', '0', '-b:a', '192k', '-t', String(T.END), '-movflags', '+faststart', out]);
console.log('rendered', out, (fs.statSync(out).size / 1e6).toFixed(1), 'MB in', ((Date.now() - t0) / 1000).toFixed(0), 's');
