import re
src = open('/home/user/Videos/series/engine-template.html').read().split('\n')
head = '\n'.join(src[:421]); snd = '\n'.join(src[431:561]); play = '\n'.join(src[569:])
head = head.replace('const W = 540, H = 960, G = 780;', 'const W = 540, H = 960, G = 470;').replace('const END = 3.0, FREEZE = 99;', 'let END = 200, FREEZE = 9999;')
head = head.replace('<title>Stickman engine template</title>', '<title>Red &amp; Blue: Trapped, Episode 1</title>').replace('Stickman engine template, a stickman animation', 'Red and Blue: Trapped, episode 1').replace('About 1 minute · sound on', 'About 3 minutes · sound on')
talk = """  if (p.talk > 0.1 && p.face !== 'sleep') {
    ctx.fillStyle = '#fffdf6'; ctx.beginPath(); ctx.ellipse(9.5, 10.5, 7.6, 6.4, 0, 0, 2 * PI); ctx.fill();
    const a = p.talk; ctx.fillStyle = '#5a1f24'; ctx.beginPath(); ctx.ellipse(9.5, 10, 4 + a, 1.4 + 5 * a, 0, 0, 2 * PI); ctx.fill();
    if (a > 0.45) { ctx.fillStyle = '#ff7a8a'; ctx.beginPath(); ctx.ellipse(9.5, 10 + 3.2 * a, 2.6, 1.6, 0, 0, 2 * PI); ctx.fill(); }
  } else if (p.talk > 0.1) { ctx.fillStyle = '#5a1f24'; ctx.beginPath(); ctx.ellipse(9.5, 10, 3, 1 + 3 * p.talk, 0, 0, 2 * PI); ctx.fill(); }
  if (p.shades !== undefined) {"""
assert head.count('  if (p.shades !== undefined) {') == 1
head = head.replace('  if (p.shades !== undefined) {', talk)
out = '\n'.join([head, open('vo_data.js').read(), open('ep1s.js').read(), snd, open('sched.js').read(), play])
open('ep1s.html', 'w').write(out); print(len(out))
