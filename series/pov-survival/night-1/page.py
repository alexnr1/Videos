# Night 1: one page = WebGL canvas (540x960, pixel-scaled to 1080x1920) + SVG overlay UI + captions + sound
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
A = 'font-family="Anton"'
def stroke(w): return f'stroke="#000" stroke-width="{w}" paint-order="stroke" stroke-linejoin="round"'
CH = [['THE DOOR', 'THE WINDOW', 'UNDER THE BED'], ['FOLLOW THE VOICE', 'WHISPER BACK', 'KEEP WALKING'],
      ['CALL ON THE RADIO', 'THROW A ROCK', 'SPRINT DOWN THE DOCK'], ['PADDLE TO THE LIGHT', 'STAY IN THE MIDDLE', 'TURN BACK']]
o = []; a = o.append
a('<defs><radialGradient id="redVig" cx=".5" cy=".5" r=".75"><stop offset=".45" stop-color="#ff0000" stop-opacity="0"/><stop offset="1" stop-color="#c00000" stop-opacity=".9"/></radialGradient>'
  '<radialGradient id="vig" cx=".5" cy=".48" r=".78"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>'
  '<filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter><filter id="glowR" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
a('<image id="grain" x="0" y="0" width="1080" height="1920" preserveAspectRatio="none" opacity=".10" style="mix-blend-mode:overlay"/>')
a('<rect width="1080" height="1920" fill="url(#vig)"/>')
a('<rect id="tint" width="1080" height="1920" fill="#ff1a00" opacity="0" style="mix-blend-mode:multiply"/>')
a('<rect id="redv" width="1080" height="1920" fill="url(#redVig)" opacity="0"/>')
a('<rect id="blk" width="1080" height="1920" fill="#000" opacity="0"/>')
a('<rect id="lidT" x="-50" y="-1000" width="1180" height="1000" fill="#000"/><rect id="lidB" x="-50" y="1920" width="1180" height="1000" fill="#000"/>')
a('<rect id="flash" width="1080" height="1920" fill="#fff" opacity="0"/>')
# hook header
a(f'<g id="hdr" opacity="0" {A} text-anchor="middle" data-px="540" data-py="330"><rect x="40" y="170" width="1000" height="330" rx="28" fill="#000" opacity=".6"/>'
  f'<text x="540" y="290" font-size="104" fill="#fff" {stroke(14)}>CAN YOU SURVIVE</text><text x="540" y="450" font-size="170" fill="#ff2a2a" {stroke(18)} letter-spacing="6">NIGHT 1?</text></g>')
# HUD
a(f'<g id="hud" opacity="0" {A}><rect x="36" y="120" width="330" height="76" rx="14" fill="#c8101a" stroke="#000" stroke-width="5"/><text x="201" y="178" text-anchor="middle" font-size="54" fill="#fff" {stroke(6)} letter-spacing="3">NIGHT 1</text>'
  '<rect x="36" y="212" width="150" height="40" rx="8" fill="#000" opacity=".55" stroke="#fff" stroke-width="3"/><rect x="186" y="222" width="10" height="20" rx="3" fill="#fff"/>'
  + ''.join(f'<rect id="bat{i}" x="{44 + i * 35}" y="219" width="29" height="26" rx="3" fill="#7ce05a"/>' for i in range(4)) +
  '<rect x="690" y="120" width="354" height="132" rx="16" fill="#000" opacity=".55" stroke="#fff" stroke-width="3"/>'
  f'<text x="867" y="172" text-anchor="middle" font-size="40" fill="#fff" letter-spacing="3" {stroke(5)}>SURVIVED</text>'
  + ''.join(f'<g id="pip{i}" data-px="{745 + i * 82}" data-py="212"><circle cx="{745 + i * 82}" cy="212" r="27" fill="#222" stroke="#fff" stroke-width="4"/><path id="pipV{i}" d="M{731 + i * 82},212 l10,11 l20,-22" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity="0"/></g>' for i in range(4)) + '</g>')
# rules list (while they are read)
a(f'<g id="rules" opacity="0" {A}>')
for i, (n, t) in enumerate([('1', 'NEVER ANSWER A VOICE IN THE TREES'), ('2', 'IT HUNTS BY SOUND'), ('3', "IT WON'T CROSS THE WATER")]):
    y = 330 + i * 150
    a(f'<g id="rl{i}" opacity="0" data-px="540" data-py="{y + 60}"><rect x="40" y="{y}" width="1000" height="124" rx="20" fill="#0a0806" opacity=".82" stroke="#e8dcc0" stroke-width="4"/>'
      f'<rect x="40" y="{y}" width="124" height="124" rx="20" fill="#c8101a" stroke="#000" stroke-width="5"/><text x="102" y="{y + 92}" text-anchor="middle" font-size="84" fill="#fff" {stroke(8)}>{n}</text>'
      f'<text x="600" y="{y + 84}" text-anchor="middle" font-size="{58 if len(t) > 24 else 66}" fill="#f2ead8" {stroke(8)}>{t}</text></g>')
a('</g>')
# choice panel: chip + 3 cards (A/B/C) + countdown ring
a(f'<g id="choice" opacity="0" {A}><g id="chHead" data-px="540" data-py="1000"><rect x="330" y="952" width="420" height="92" rx="46" fill="#ffd84a" stroke="#000" stroke-width="6"/><text id="chT" x="540" y="1018" text-anchor="middle" font-size="62" fill="#000">CHOICE 1</text></g>')
for k, L in enumerate('ABC'):
    y = 1080 + k * 168
    a(f'<g id="cd{k}" opacity="0" data-px="540" data-py="{y + 70}"><rect id="cdR{k}" x="70" y="{y}" width="940" height="140" rx="26" fill="#0c0c12" opacity=".88" stroke="#fff" stroke-width="5"/>'
      f'<rect id="cdL{k}" x="70" y="{y}" width="140" height="140" rx="26" fill="#2a6ae0" stroke="#000" stroke-width="5"/><text x="140" y="{y + 104}" text-anchor="middle" font-size="96" fill="#fff" {stroke(8)}>{L}</text>'
      f'<text id="cdT{k}" x="610" y="{y + 96}" text-anchor="middle" font-size="70" fill="#fff" {stroke(8)}></text>'
      f'<g id="cdX{k}" opacity="0"><rect x="70" y="{y}" width="940" height="140" rx="26" fill="#000" opacity=".5"/><path d="M{870},{y + 30} l80,80 m0,-80 l-80,80" stroke="#ff2a2a" stroke-width="20" stroke-linecap="round"/></g>'
      f'<g id="cdV{k}" opacity="0"><circle cx="910" cy="{y + 70}" r="48" fill="#2ad06a" stroke="#000" stroke-width="6"/><path d="M884,{y + 70} l18,20 l34,-40" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/></g></g>')
a(f'<g id="ring" opacity="0" data-px="540" data-py="700"><circle cx="540" cy="700" r="150" fill="#000" opacity=".6"/><circle cx="540" cy="700" r="150" fill="none" stroke="#333" stroke-width="22"/>'
  f'<circle id="ringA" cx="540" cy="700" r="150" fill="none" stroke="#ff2a2a" stroke-width="22" stroke-dasharray="942.5" stroke-dashoffset="0" transform="rotate(-90 540 700)" stroke-linecap="round"/>'
  f'<text id="ringT" x="540" y="770" text-anchor="middle" font-size="200" fill="#fff" {stroke(14)}>3</text></g></g>')
# result banner (which option is playing) + stamp
a(f'<g id="ban" opacity="0" {A} data-px="540" data-py="360"><rect id="banR" x="70" y="300" width="940" height="128" rx="24" fill="#0c0c12" opacity=".88" stroke="#fff" stroke-width="5"/>'
  f'<rect id="banL" x="70" y="300" width="128" height="128" rx="24" fill="#2a6ae0" stroke="#000" stroke-width="5"/><text id="banLT" x="134" y="398" text-anchor="middle" font-size="90" fill="#fff" {stroke(8)}>A</text>'
  f'<text id="banT" x="604" y="390" text-anchor="middle" font-size="66" fill="#fff" {stroke(8)}></text></g>')
a(f'<g id="stamp" opacity="0" {A} text-anchor="middle" data-px="540" data-py="900"><rect id="stR" x="90" y="770" width="900" height="270" rx="30" fill="#000" opacity=".35" stroke="#ff2a2a" stroke-width="16"/>'
  f'<text id="stT" x="540" y="980" font-size="200" fill="#ff2a2a" {stroke(16)} letter-spacing="8">YOU DIED</text></g>')
# end card
a(f'<g id="endc" opacity="0" {A} text-anchor="middle"><rect width="1080" height="1920" fill="#000" opacity=".45"/>'
  f'<text x="540" y="560" font-size="96" fill="#fff" {stroke(12)}>HOW FAR DID</text><text x="540" y="690" font-size="130" fill="#ffd84a" {stroke(14)}>YOU MAKE IT?</text>')
for i in range(5):
    x = 140 + i * 200
    a(f'<g id="sc{i}" data-px="{x}" data-py="900"><rect x="{x - 88}" y="820" width="176" height="160" rx="26" fill="{["#c8101a", "#c8501a", "#c8901a", "#6aa82a", "#2ad06a"][i]}" stroke="#000" stroke-width="7"/>'
      f'<text x="{x}" y="935" font-size="92" fill="#fff" {stroke(10)}>{i}/4</text></g>')
a(f'<g id="endCta" data-px="540" data-py="1150"><rect x="170" y="1080" width="740" height="140" rx="30" fill="#ffd84a" stroke="#000" stroke-width="8"/><text x="540" y="1180" font-size="92" fill="#000">COMMENT YOURS ↓</text></g>'
  f'<text x="540" y="1340" font-size="60" fill="#fff" {stroke(8)} opacity=".9">NIGHT 2 IS COMING...</text></g>')
a('<g id="cap" data-px="540" data-py="1580"></g>')
svg = '<svg id="S" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">' + ''.join(o) + '</svg>'
caps = json.load(open('caps.json')) if os.path.exists('caps.json') else []
W = '/home/user/Videos/work'
fs = open(f'{W}/fullnight/fsched.js').read(); fs = fs[:fs.index('function scheduleSound')]
three = open('node_modules/three/build/three.cjs').read()
js = ('var THREE=(function(){var module={exports:{}},exports=module.exports;\n' + three + '\nreturn module.exports;})();\n' + 'window.CAPS=' + json.dumps(caps) + ';\nwindow.CHO=' + json.dumps(CH) + ';\n'
      + open('beats.js').read() + open('world.js').read() + open('story.js').read() + '\n' + open(f'{W}/months/sound.js').read() + '\n' + fs + '\n'
      + (open('sched.js').read() if os.path.exists('sched.js') else 'function scheduleSound(){}'))
html = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>' + open('font.css').read() + '</style></head><body style="margin:0;background:#000;width:1080px;height:1920px;overflow:hidden">'
        '<div style="position:relative;width:1080px;height:1920px"><canvas id="gl" width="540" height="960" style="position:absolute;left:0;top:0;width:1080px;height:1920px;image-rendering:pixelated"></canvas>'
        + svg + '</div><script>' + js + '</script></body></html>')
open('ep.html', 'w').write(html); print('page', len(html) // 1000, 'KB')
