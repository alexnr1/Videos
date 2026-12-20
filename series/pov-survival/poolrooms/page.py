# Poolrooms: one page = WebGL canvas (720x1280 -> 1080x1920) + SVG overlay UI + captions + sound
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
A = 'font-family="Anton"'
def stroke(w): return f'stroke="#000" stroke-width="{w}" paint-order="stroke" stroke-linejoin="round"'
CH = [['RUN FOR THE DOOR', 'SWIM THE DARK TUNNEL', 'WADE ALONG THE WALL'], ['FOLLOW THE LIFEGUARD', 'TAKE THE RIGHT DOOR', 'DIVE IN THE DEEP END'],
      ['RUN', 'HIDE IN THE DARK', 'JUMP IN THE GLOWING POOL'], ['CLIMB THE LADDER', 'SWIM DOWN TO THE LIGHT', 'RUN BACK']]
o = []; a = o.append
a('<defs><radialGradient id="redVig" cx=".5" cy=".5" r=".75"><stop offset=".45" stop-color="#ff0000" stop-opacity="0"/><stop offset="1" stop-color="#c00000" stop-opacity=".9"/></radialGradient>'
  '<filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter></defs>')
a('<rect id="tint" width="1080" height="1920" fill="#ff1a00" opacity="0" style="mix-blend-mode:multiply"/>')
a('<rect id="redv" width="1080" height="1920" fill="url(#redVig)" opacity="0"/>')
a('<rect id="blk" width="1080" height="1920" fill="#000" opacity="0"/>')
a('<rect id="lidT" x="-50" y="-1000" width="1180" height="1000" fill="#000"/><rect id="lidB" x="-50" y="1920" width="1180" height="1000" fill="#000"/>')
a('<rect id="flash" width="1080" height="1920" fill="#fff" opacity="0"/>')
a(f'<g id="hdr" opacity="0" {A} text-anchor="middle" data-px="540" data-py="330"><rect x="40" y="170" width="1000" height="330" rx="28" fill="#000" opacity=".6"/>'
  f'<text x="540" y="290" font-size="104" fill="#fff" {stroke(14)}>CAN YOU ESCAPE</text><text x="540" y="450" font-size="150" fill="#ff2a2a" {stroke(18)} letter-spacing="4">THE POOLROOMS?</text></g>')
a(f'<g id="hud" opacity="0" {A}><rect x="36" y="120" width="380" height="76" rx="14" fill="#c8101a" stroke="#000" stroke-width="5"/><text x="226" y="178" text-anchor="middle" font-size="52" fill="#fff" {stroke(6)} letter-spacing="3">POOLROOMS</text>'
  '<rect x="690" y="120" width="354" height="132" rx="16" fill="#000" opacity=".55" stroke="#fff" stroke-width="3"/>'
  f'<text x="867" y="172" text-anchor="middle" font-size="40" fill="#fff" letter-spacing="3" {stroke(5)}>SURVIVED</text>'
  + ''.join(f'<g id="pip{i}" data-px="{745 + i * 82}" data-py="212"><circle cx="{745 + i * 82}" cy="212" r="27" fill="#222" stroke="#fff" stroke-width="4"/><path id="pipV{i}" d="M{731 + i * 82},212 l10,11 l20,-22" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity="0"/></g>' for i in range(4)) + '</g>')
a(f'<g id="rules" opacity="0" {A}>')
for i, (n, t) in enumerate([('1', 'NO RUNNING'), ('2', 'NEVER SWIM IN DARK WATER'), ('3', 'THE WATER NEVER LIES')]):
    y = 300 + i * 150
    a(f'<g id="rl{i}" opacity="0" data-px="540" data-py="{y + 60}"><rect x="40" y="{y}" width="1000" height="124" rx="20" fill="#0a0806" opacity=".82" stroke="#e8dcc0" stroke-width="4"/>'
      f'<rect x="40" y="{y}" width="124" height="124" rx="20" fill="#c8101a" stroke="#000" stroke-width="5"/><text x="102" y="{y + 92}" text-anchor="middle" font-size="84" fill="#fff" {stroke(8)}>{n}</text>'
      f'<text x="600" y="{y + 84}" text-anchor="middle" font-size="{60 if len(t) > 20 else 70}" fill="#f2ead8" {stroke(8)}>{t}</text></g>')
a('</g>')
# choice panel at the bottom (the clues live in the middle of the frame), countdown ring at the top
a(f'<g id="choice" opacity="0" {A}><g id="chHead" data-px="540" data-py="1440"><rect x="330" y="1398" width="420" height="84" rx="42" fill="#ffd84a" stroke="#000" stroke-width="6"/><text id="chT" x="540" y="1460" text-anchor="middle" font-size="56" fill="#000">CHOICE 1</text></g>')
for k, L in enumerate('ABC'):
    y = 1500 + k * 128
    a(f'<g id="cd{k}" opacity="0" data-px="540" data-py="{y + 55}"><rect id="cdR{k}" x="60" y="{y}" width="960" height="112" rx="24" fill="#0c0c12" opacity=".88" stroke="#fff" stroke-width="5"/>'
      f'<rect id="cdL{k}" x="60" y="{y}" width="112" height="112" rx="24" fill="#2a6ae0" stroke="#000" stroke-width="5"/><text x="116" y="{y + 86}" text-anchor="middle" font-size="80" fill="#fff" {stroke(8)}>{L}</text>'
      f'<text id="cdT{k}" x="596" y="{y + 80}" text-anchor="middle" font-size="62" fill="#fff" {stroke(8)}></text>'
      f'<g id="cdX{k}" opacity="0"></g><g id="cdV{k}" opacity="0"></g></g>')
a(f'<g id="ring" opacity="0" data-px="540" data-py="420"><circle cx="540" cy="420" r="115" fill="#000" opacity=".6"/><circle cx="540" cy="420" r="115" fill="none" stroke="#333" stroke-width="18"/>'
  f'<circle id="ringA" cx="540" cy="420" r="115" fill="none" stroke="#ff2a2a" stroke-width="18" stroke-dasharray="722.6" stroke-dashoffset="0" transform="rotate(-90 540 420)" stroke-linecap="round"/>'
  f'<text id="ringT" x="540" y="475" text-anchor="middle" font-size="160" fill="#fff" {stroke(12)}>3</text></g></g>')
a(f'<g id="ban" opacity="0" {A} data-px="540" data-py="350"><rect id="banR" x="60" y="290" width="960" height="120" rx="24" fill="#0c0c12" opacity=".88" stroke="#fff" stroke-width="5"/>'
  f'<rect id="banL" x="60" y="290" width="120" height="120" rx="24" fill="#2a6ae0" stroke="#000" stroke-width="5"/><text id="banLT" x="120" y="383" text-anchor="middle" font-size="86" fill="#fff" {stroke(8)}>A</text>'
  f'<text id="banT" x="600" y="375" text-anchor="middle" font-size="62" fill="#fff" {stroke(8)}></text></g>')
a(f'<g id="stamp" opacity="0" {A} text-anchor="middle" data-px="540" data-py="900"><rect id="stR" x="90" y="770" width="900" height="270" rx="30" fill="#000" opacity=".35" stroke="#ff2a2a" stroke-width="16"/>'
  f'<text id="stT" x="540" y="980" font-size="200" fill="#ff2a2a" {stroke(16)} letter-spacing="8">YOU DIED</text></g>')
a(f'<g id="endc" opacity="0" {A} text-anchor="middle"><rect width="1080" height="1920" fill="#000" opacity=".45"/>'
  f'<text x="540" y="560" font-size="96" fill="#fff" {stroke(12)}>HOW FAR DID</text><text x="540" y="690" font-size="130" fill="#ffd84a" {stroke(14)}>YOU MAKE IT?</text>')
for i in range(5):
    x = 140 + i * 200
    a(f'<g id="sc{i}" data-px="{x}" data-py="900"><rect x="{x - 88}" y="820" width="176" height="160" rx="26" fill="{["#c8101a", "#c8501a", "#c8901a", "#6aa82a", "#2ad06a"][i]}" stroke="#000" stroke-width="7"/>'
      f'<text x="{x}" y="935" font-size="92" fill="#fff" {stroke(10)}>{i}/4</text></g>')
a(f'<g id="endCta" data-px="540" data-py="1150"><rect x="170" y="1080" width="740" height="140" rx="30" fill="#ffd84a" stroke="#000" stroke-width="8"/><text x="540" y="1180" font-size="92" fill="#000">COMMENT YOURS ↓</text></g>'
  f'<text x="540" y="1340" font-size="60" fill="#fff" {stroke(8)} opacity=".9">THE WATER NEVER LIES...</text></g>')
a('<g id="cap" data-px="540" data-py="1580"></g>')
svg = '<svg id="S" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">' + ''.join(o) + '</svg>'
caps = json.load(open('caps.json')) if os.path.exists('caps.json') else []
W = '/home/user/Videos/work'
fs = open(f'{W}/fullnight/fsched.js').read(); fs = fs[:fs.index('function scheduleSound')].replace('function bubbles(', 'function bubblesS(')
js = (open('three.bundle.js').read() + '\n' + 'window.CAPS=' + json.dumps(caps) + ';\nwindow.CHO=' + json.dumps(CH) + ';\n' + open('beats.js').read()
      + ''.join(open(f).read() + '\n' for f in ['world_base.js', 'areas.js', 'world_post.js', 'cam.js', 'story.js'])
      + '\n' + open(f'{W}/months/sound.js').read() + '\n' + fs + '\n' + (open('sched.js').read() if os.path.exists('sched.js') else 'function scheduleSound(){}'))
html = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>' + open('font.css').read() + '</style></head><body style="margin:0;background:#000;width:1080px;height:1920px;overflow:hidden">'
        '<div style="position:relative;width:1080px;height:1920px"><canvas id="gl" width="720" height="1280" style="position:absolute;left:0;top:0;width:1080px;height:1920px"></canvas>'
        + svg + '</div><script>' + js + '</script></body></html>')
open('ep.html', 'w').write(html); print('page', len(html) // 1000, 'KB')
