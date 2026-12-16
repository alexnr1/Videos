const fs = require('fs'); eval(fs.readFileSync('timeline.js', 'utf8').replace(/^const /gm, 'var '));
const SAY = { 'KUCHI-SAKEH': 'Kuchisake-onna.', 'ONNA.': '' };
const lines = []; let cur = null;
for (const w of WORDS) { let s = w.w; const u = s.toUpperCase(); if (SAY[u] !== undefined) { s = SAY[u]; if (!s) { if (cur) cur.b = w.b; continue; } }
  if (!cur || cur.c !== w.c || /[.?!]$/.test(cur.t) || cur.n >= 7 || w.a - cur.b > 0.8) { cur = { a: w.a, b: w.b, t: s, n: 1, c: w.c }; lines.push(cur); } else { cur.t += ' ' + s; cur.b = w.b; cur.n++; } }
const f = (x, sep) => { const ms = Math.round(x * 1000), h = Math.floor(ms / 3600000), m = Math.floor(ms / 60000) % 60, s = Math.floor(ms / 1000) % 60; return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}${sep}${String(ms % 1000).padStart(3, '0')}`; };
fs.writeFileSync('ep.srt', lines.map((l, i) => `${i + 1}\n${f(l.a, ',')} --> ${f(Math.min(l.b + 0.3, lines[i + 1] ? lines[i + 1].a - 0.02 : 1e9), ',')}\n${l.t}\n`).join('\n'));
fs.writeFileSync('ep.vtt', 'WEBVTT\n\n' + lines.map((l, i) => `${f(l.a, '.')} --> ${f(Math.min(l.b + 0.3, lines[i + 1] ? lines[i + 1].a - 0.02 : 1e9), '.')}\n${l.t}\n`).join('\n'));
console.log(lines.length);
