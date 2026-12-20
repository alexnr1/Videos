# The Text From Yourself: one live SVG page. Ten house sets, the kid, "him", scene items, phone/iPad UI, cards, HUD.
import sys, os, json, math
sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters']
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import importlib.util as _u
_s = _u.spec_from_file_location('epgen', os.path.join(HERE, 'gen.py')); gen = _u.module_from_spec(_s); _s.loader.exec_module(gen); os.chdir(HERE)
from lib import *
import plains_cast as pc, kid, sets

SETS = ['bed', 'wardC', 'desk', 'landing', 'bath', 'bathDoor', 'bathWin', 'roof', 'street', 'wardIn']
_dd = Doc(1); sets.defs(_dd)
OL = '#040406'
HMDEFS = ('<linearGradient id="hmHood" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7a7e88"/><stop offset=".55" stop-color="#4a4e58"/><stop offset="1" stop-color="#1c1e24"/></linearGradient>'
          '<linearGradient id="hmSkin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfd2cc"/><stop offset="1" stop-color="#8a9090"/></linearGradient>'
          '<radialGradient id="torchG" cx=".5" cy=".5" r=".5"><stop offset=".35" stop-color="#000"/><stop offset="1" stop-color="#fff"/></radialGradient>'
          '<radialGradient id="redG" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff3a3a" stop-opacity=".95"/><stop offset="1" stop-color="#ff0000" stop-opacity="0"/></radialGradient>'
          '<radialGradient id="bluG" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#4a8aff" stop-opacity=".95"/><stop offset="1" stop-color="#0030ff" stop-opacity="0"/></radialGradient>'
          '<linearGradient id="wallP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1e46"/><stop offset=".6" stop-color="#121a3a"/><stop offset="1" stop-color="#060814"/></linearGradient>'
          '<clipPath id="gapClip"><rect x="532" y="300" width="20" height="1400"/></clipPath>'
          '<clipPath id="roofWin"><rect x="370" y="520" width="340" height="300"/></clipPath>'
          '<mask id="torchM"><rect x="-200" y="-200" width="1480" height="2320" fill="#fff"/><circle id="torchC" cx="540" cy="900" r="330" fill="url(#torchG)"/></mask>')
DEFS = gen.DEFS + kid.DEFS + ''.join(_dd.O) + HMDEFS
FONT = "Inter, 'DejaVu Sans', sans-serif"

# ---------------------------------------------------------------- "him": tall, thin, grey hoodie, pale face, your iPad
def him(d, P='HM'):
    a = d.a; pc.begin(a, P, 0, 0, 1, 'rimCoolR')
    pc.leg(a, P, 'legR', 24, '#15171d', '#08080a', w=(46, 40, 34), knee=(-4, 250), foot=(-2, 470))
    pc.arm(a, P, 'armR', 62, -440, 'url(#hmHood)', hand='#b8bcb4', w=(42, 36, 30), el=(34, 160), hd=(-6, 280))
    pc.leg(a, P, 'legL', -24, '#1b1e26', '#08080a', w=(46, 40, 34), knee=(-6, 250), foot=(-4, 470))
    pc.torso(a, [(-86, -456), (86, -456), (98, -240), (88, 40), (-88, 40), (-98, -240)], 'url(#hmHood)')
    a(f'<path d="M-64,-140 L64,-140 L76,-30 L-76,-30 Z" fill="#3a3e48" stroke="{OL}" stroke-width="4"/>')
    pc.folds(a, [(-50, -440, -60, 30), (46, -440, 56, 30), (0, -300, 0, -150)], '#000', .4, 5)
    a('<path d="M-20,-440 L-24,-330 M20,-440 L24,-336" stroke="#d8d8d0" stroke-width="5"/>')
    # the iPad: held at the chest, its back to us; the screen lights his face from below
    pc._G(a, P, 'pad', 0, -190)
    a(f'<g id="{P}_padG" opacity=".85"><ellipse cx="0" cy="-260" rx="170" ry="190" fill="url(#scrG)"/></g>')
    a(f'<g transform="rotate(-8 0 -190)"><rect x="-82" y="-250" width="164" height="118" rx="12" fill="#2a2c32" stroke="{OL}" stroke-width="5"/>'
      '<rect x="-82" y="-252" width="164" height="8" rx="4" fill="#9ad4ff" opacity=".9"/><circle cx="58" cy="-228" r="7" fill="#0a0a0c"/>'
      '<path d="M-6,-200 a8,8 0 1 0 12,0" stroke="#55575e" stroke-width="3" fill="none"/></g>')
    a('</g>')
    pc._G(a, P, 'head', 0, -470)
    a(f'<path d="M-24,-480 L24,-480 L22,-440 L-22,-440 Z" fill="#9a9e98" stroke="{OL}" stroke-width="4"/>')
    a(f'<path d="M-86,-500 C-96,-660 96,-660 86,-500 L74,-450 L-74,-450 Z" fill="url(#hmHood)" stroke="{OL}" stroke-width="6"/>')
    a(f'<path d="M-56,-560 C-58,-610 58,-610 56,-560 L50,-500 C40,-470 -40,-470 -50,-500 Z" fill="url(#hmSkin)" stroke="{OL}" stroke-width="5"/>')
    a('<path d="M-64,-570 C-40,-620 40,-620 64,-570 L62,-600 C30,-640 -30,-640 -62,-600 Z" fill="#141518"/>')
    a('<path d="M-40,-528 q14,10 28,0 M12,-528 q14,10 28,0" stroke="#5a5e66" stroke-width="5" fill="none" opacity=".8"/>')
    a(f'<g id="{P}_eyes"><ellipse cx="-24" cy="-542" rx="15" ry="11" fill="#eef0ea" stroke="{OL}" stroke-width="3"/><ellipse cx="24" cy="-542" rx="15" ry="11" fill="#eef0ea" stroke="{OL}" stroke-width="3"/>'
      f'<g id="{P}_pup"><circle cx="-24" cy="-541" r="4.5" fill="#050505"/><circle cx="24" cy="-541" r="4.5" fill="#050505"/></g></g>')
    a('<path d="M-4,-532 L-8,-508 L4,-506" stroke="#6a6e6a" stroke-width="3" fill="none"/>')
    a(f'<path id="{P}_mN" d="M-18,-490 L18,-490" stroke="#2a2a2a" stroke-width="4"/>')
    a(f'<g id="{P}_mS" opacity="0"><path d="M-34,-498 Q0,-470 34,-498 Q0,-482 -34,-498 Z" fill="#1a0a0a" stroke="#1a1a1a" stroke-width="3"/><path d="M-24,-492 L24,-492" stroke="#e8e4d8" stroke-width="4"/></g>')
    a(f'<ellipse id="{P}_glow" cx="0" cy="-500" rx="70" ry="80" fill="#9ad4ff" opacity=".22" style="mix-blend-mode:screen"/>')
    a('</g>')
    pc.arm(a, P, 'armL', -62, -440, 'url(#hmHood)', hand='#b8bcb4', w=(42, 36, 30), el=(-34, 160), hd=(6, 280))
    pc.end(a)

# ---------------------------------------------------------------- scene items (stage coordinates of their set)
def items(a):
    # bed set
    a(f'<g id="IT_duvet" display="none"><path d="M330,1160 C420,1140 560,1150 700,1156 C820,1160 930,1158 972,1176 L986,1348 L322,1348 Z" fill="url(#duvetG)" stroke="{OL}" stroke-width="6"/>'
      '<path d="M380,1200 C520,1186 700,1196 940,1190 M360,1270 C560,1256 760,1266 960,1258" stroke="#0a1220" stroke-width="4" fill="none" opacity=".6"/></g>')
    a(f'<g id="IT_duvetL" display="none"><path d="M478,1098 C560,1076 700,1084 790,1098 C880,1110 940,1130 970,1170 L986,1348 L470,1348 Z" fill="url(#duvetG)" stroke="{OL}" stroke-width="6"/>'
      '<path d="M520,1140 C640,1126 800,1136 950,1180 M500,1250 C640,1236 800,1246 970,1238" stroke="#0a1220" stroke-width="4" fill="none" opacity=".6"/></g>')
    a(f'<g id="IT_bph" display="none"><ellipse id="IT_bphG" cx="0" cy="-60" rx="150" ry="120" fill="url(#scrG)" opacity="0"/>'
      f'<rect x="-46" y="-10" width="92" height="12" rx="4" fill="#111216" stroke="{OL}" stroke-width="3"/><rect id="IT_bphS" x="-40" y="-12" width="80" height="4" fill="#9ad4ff" opacity="0"/></g>')
    a(f'<g id="IT_kph" display="none"><ellipse cx="0" cy="0" rx="230" ry="230" fill="url(#scrG)" opacity=".75"/><rect x="-38" y="-74" width="76" height="148" rx="14" fill="#16171d" stroke="{OL}" stroke-width="5"/>'
      '<circle cx="-18" cy="-52" r="7" fill="#050506" stroke="#3a3a40" stroke-width="2"/><rect x="-38" y="-74" width="76" height="148" rx="14" fill="none" stroke="#9ad4ff" stroke-width="3" opacity=".6"/></g>')
    a('<ellipse id="IT_fglow" display="none" cx="0" cy="0" rx="200" ry="220" fill="url(#scrG)" opacity=".3" style="mix-blend-mode:screen"/>')
    a('<g id="IT_lampOn" display="none"><circle cx="120" cy="960" r="420" fill="url(#lampW)"/><ellipse cx="120" cy="980" rx="40" ry="26" fill="#fff4c8" opacity=".9"/></g>')
    a('<rect id="IT_sepia" display="none" x="-400" y="-400" width="1880" height="2720" fill="#6a4a20" opacity=".28" style="mix-blend-mode:color"/>')
    a('<g id="IT_gapB" display="none"><rect x="886" y="600" width="18" height="700" fill="#9ad4ff" opacity=".5" filter="url(#blur8)"/><rect x="892" y="640" width="6" height="620" fill="#d8f0ff" opacity=".8"/></g>')
    # wardrobe close: the gap glow and the eye
    a('<g id="IT_gapC" display="none"><rect x="470" y="400" width="144" height="1200" fill="#5aa8ff" opacity=".35" filter="url(#blur8)"/><rect x="532" y="420" width="20" height="1160" fill="#cfe6ff" opacity=".85"/></g>')
    a(f'<g id="IT_eye" display="none" clip-path="url(#gapClip)"><rect x="532" y="300" width="20" height="1400" fill="#06070a"/>'
      f'<g id="IT_eyeB" data-px="542" data-py="830"><ellipse cx="542" cy="830" rx="34" ry="15" fill="#e6e8e0" stroke="{OL}" stroke-width="3"/><circle id="IT_eyeP" cx="546" cy="830" r="8" fill="#050505"/></g>'
      '<ellipse cx="542" cy="890" rx="40" ry="60" fill="#9ad4ff" opacity=".3" filter="url(#blur8)"/></g>')
    # desk: red ring for clues (generic)
    a('<g id="IT_ring" display="none"><ellipse cx="0" cy="0" rx="200" ry="150" fill="none" stroke="#ff2a2a" stroke-width="12" stroke-dasharray="1300" id="IT_ringE"/></g>')
    # landing: eleven boards
    for i in range(1, 12):
        z = 1 + (i - 1) * 0.42; y = 1080 + 760 / z; s = 1.25 / z
        bad = i == 6
        a(f'<g id="IT_bd{i}" display="none" data-px="540" data-py="{f(y)}"><g transform="translate(540 {f(y)}) scale({f(s)})">'
          f'<path d="M-330,-14 L330,-14 L346,14 L-346,14 Z" fill="{"#ff2a2a" if bad else "#ffd84a"}" opacity=".35"/>'
          f'<rect x="-62" y="-118" width="124" height="96" rx="18" fill="{"#d01a1a" if bad else "#101218"}" stroke="#000" stroke-width="6"/>'
          f'<text x="0" y="-44" text-anchor="middle" font-family="Anton" font-size="70" fill="#fff">{"6" if bad else i}</text>'
          + ('<path d="M-100,-150 L100,10 M100,-150 L-100,10" stroke="#ff2a2a" stroke-width="22" stroke-linecap="round"/>' if bad else '') + '</g></g>')
    # bathroom door: thumb-turn, the light under the door, his feet
    a(f'<g id="IT_lock" display="none" data-px="760" data-py="860"><circle cx="760" cy="860" r="48" fill="#c8ccd4" stroke="{OL}" stroke-width="5"/>'
      f'<rect x="748" y="816" width="24" height="88" rx="10" fill="#7a7e88" stroke="{OL}" stroke-width="4"/></g>')
    a('<g id="IT_under" display="none"><rect x="140" y="1694" width="800" height="26" fill="#ffb060" opacity=".45" filter="url(#blur8)"/><rect x="140" y="1700" width="800" height="14" fill="#ffc890" opacity=".9"/>'
      '<g id="IT_feet"><ellipse cx="460" cy="1707" rx="70" ry="9" fill="#050506"/><ellipse cx="640" cy="1707" rx="70" ry="9" fill="#050506"/></g></g>')
    # bathroom window open + rain beyond
    a(f'<g id="IT_winO" display="none"><rect x="575" y="435" width="350" height="300" fill="#05070e"/><path d="M575,435 L925,435 L925,735 L575,735 Z" fill="none" stroke="#3a4a6a" stroke-width="4"/>'
      + ''.join(f'<path d="M{590 + k * 27},{440 + (k * 71) % 240} l-6,34" stroke="#8aa8e0" stroke-width="2" opacity=".6"/>' for k in range(13)) +
      f'<path d="M575,435 L925,435 L980,390 L620,390 Z" fill="#c8d8f0" opacity=".55" stroke="{OL}" stroke-width="5"/></g>')
    # doorway leaf in the "through the window" set
    a(f'<g id="IT_leaf" display="none" data-px="400" data-py="900"><rect x="400" y="520" width="300" height="760" fill="#3e434e" stroke="{OL}" stroke-width="6"/>'
      '<rect x="430" y="560" width="240" height="300" fill="none" stroke="#22252c" stroke-width="5"/><rect x="430" y="900" width="240" height="330" fill="none" stroke="#22252c" stroke-width="5"/>'
      '<rect x="660" y="880" width="18" height="60" rx="6" fill="#b8bcc4" stroke="#000" stroke-width="3"/></g>')
    a('<rect id="IT_doorLight" display="none" x="400" y="520" width="300" height="760" fill="#ffb060" opacity=".14"/>')
    # roof: his silhouette in the lit window, the garden gate
    a(f'<g id="IT_sil" display="none" clip-path="url(#roofWin)"><path d="M470,820 L480,700 C470,610 610,610 600,700 L612,820 Z" fill="#07080a"/><ellipse cx="540" cy="660" rx="60" ry="74" fill="#07080a"/>'
      '<ellipse cx="540" cy="760" rx="90" ry="50" fill="url(#scrG)" opacity=".9"/><ellipse id="IT_silE" cx="540" cy="664" rx="34" ry="8" fill="#cfd8e8" opacity="0"/></g>')
    a(f'<g id="IT_gate" display="none" data-px="120" data-py="1600">' + ''.join(f'<rect x="{122 + k * 40}" y="{1470 + (k % 2) * 8}" width="36" height="290" fill="#2a2016" stroke="{OL}" stroke-width="4"/>' for k in range(5)) +
      f'<path d="M122,1530 L320,1530 M122,1700 L320,1700" stroke="#1a120a" stroke-width="12"/></g>')
    # street: the police car at the far end
    a(f'<g id="IT_police" display="none"><g id="IT_pB"><circle cx="-40" cy="-60" r="260" fill="url(#bluG)"/></g><g id="IT_pR"><circle cx="40" cy="-60" r="260" fill="url(#redG)"/></g>'
      f'<path d="M-90,0 L-80,-40 L-50,-62 L50,-62 L80,-40 L90,0 Z" fill="#d8dce4" stroke="{OL}" stroke-width="4"/><rect x="-40" y="-74" width="80" height="12" fill="#222"/>'
      '<rect x="-38" y="-73" width="36" height="10" id="IT_pb" fill="#4a8aff"/><rect x="2" y="-73" width="36" height="10" id="IT_pr" fill="#ff3a3a"/>'
      '<path d="M-90,-20 L90,-20" stroke="#2a58c8" stroke-width="8"/><circle cx="-56" cy="2" r="14" fill="#0a0a0a"/><circle cx="56" cy="2" r="14" fill="#0a0a0a"/></g>')
    # wardrobe inside: torch mask
    a('<rect id="IT_torch" display="none" x="-200" y="-200" width="1480" height="2320" fill="#000" opacity=".94" mask="url(#torchM)"/>')
    a('<rect id="IT_wash" display="none" x="-200" y="-200" width="1480" height="2320" fill="#2a50ff" opacity="0" style="mix-blend-mode:screen"/>')

# ---------------------------------------------------------------- overlays (screen space)
def phone(a):
    a(f'<g id="ph" opacity="0" data-px="540" data-py="800">')
    a(f'<rect x="164" y="244" width="752" height="1122" rx="76" fill="#07080a" stroke="#2a2c34" stroke-width="6"/>')
    a('<rect x="190" y="270" width="700" height="1070" rx="56" fill="#0c0e14"/>')
    # lock screen
    a('<g id="phLock" opacity="0"><rect x="190" y="270" width="700" height="1070" rx="56" fill="url(#wallP)"/>'
      f'<text x="540" y="420" text-anchor="middle" font-family="{FONT}" font-size="34" fill="#cfd4e8">Tuesday 22 December</text>'
      f'<text id="phClock" x="540" y="610" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="200" fill="#f0f2ff">3:07</text>'
      '<g id="phNote" data-px="540" data-py="790"><rect x="220" y="700" width="640" height="170" rx="34" fill="#e8ecf8" opacity=".2" stroke="#fff" stroke-opacity=".25" stroke-width="2"/>'
      '<rect x="250" y="734" width="70" height="70" rx="16" fill="#34c759"/><path d="M268,756 h34 a6,6 0 0 1 6,6 v14 a6,6 0 0 1 -6,6 h-20 l-10,8 v-8 h-4 a6,6 0 0 1 -6,-6 v-14 a6,6 0 0 1 6,-6 z" fill="#fff"/>'
      f'<text x="344" y="762" font-family="{FONT}" font-weight="700" font-size="34" fill="#fff">Me</text><text x="830" y="762" text-anchor="end" font-family="{FONT}" font-size="28" fill="#c8cce0">now</text>'
      f'<text id="phNoteT" x="344" y="814" font-family="{FONT}" font-size="34" fill="#eef0ff">Don\'t turn on the light.</text></g>'
      '<rect id="phHi" x="208" y="688" width="664" height="194" rx="40" fill="none" stroke="#ff2a2a" stroke-width="10" opacity="0"/></g>')
    # thread
    a('<g id="phThread">')
    a(f'<text x="252" y="330" font-family="{FONT}" font-weight="700" font-size="30" fill="#fff" id="phTime">3:07</text>')
    a('<rect x="760" y="306" width="62" height="28" rx="7" fill="none" stroke="#fff" stroke-width="3"/><rect x="824" y="314" width="6" height="12" rx="2" fill="#fff"/><rect id="phBatF" x="764" y="310" width="20" height="20" rx="4" fill="#ff3a3a"/>')
    a(f'<text id="phBatT" x="748" y="330" text-anchor="end" font-family="{FONT}" font-weight="700" font-size="26" fill="#ff5a5a">9%</text>')
    a(f'<circle cx="540" cy="410" r="50" fill="#5a6070"/><text id="phAv" x="540" y="428" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="44" fill="#fff">ME</text>')
    a(f'<text id="phName" x="540" y="500" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="34" fill="#fff">Me</text>')
    a(f'<text id="phSub" x="540" y="538" text-anchor="middle" font-family="{FONT}" font-size="26" fill="#8a90a8">your own number</text>')
    a('<path d="M190,560 L890,560" stroke="#222632" stroke-width="2"/>')
    a('<g id="phMsgs"></g>')
    a('<rect x="214" y="1222" width="652" height="80" rx="40" fill="#0c0e14" stroke="#3a3e4c" stroke-width="3"/>')
    a(f'<text id="phIn" x="250" y="1274" font-family="{FONT}" font-size="34" fill="#8a90a8">Text message</text>')
    a('<circle id="phSend" cx="826" cy="1262" r="30" fill="#2a2e3a"/><path d="M826,1278 L826,1248 M814,1260 L826,1248 L838,1260" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>')
    a('</g>')
    a('<rect id="phDim" x="190" y="270" width="700" height="1070" rx="56" fill="#000" opacity="0"/>')
    a('</g>')

def ipad(a):
    a('<g id="pad" opacity="0" data-px="540" data-py="860">')
    a('<rect x="60" y="430" width="960" height="720" rx="46" fill="#08090c" stroke="#30323a" stroke-width="6"/><rect x="92" y="462" width="896" height="656" rx="20" fill="#0c0e14"/>')
    a(f'<text x="540" y="520" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="32" fill="#fff">Me</text>')
    a(f'<text x="540" y="552" text-anchor="middle" font-family="{FONT}" font-size="22" fill="#8a90a8">iPad · signed in to your number</text>')
    a('<path d="M92,572 L988,572" stroke="#222632" stroke-width="2"/><g id="padMsgs"></g>')
    a('<rect x="120" y="1036" width="840" height="64" rx="32" fill="#0c0e14" stroke="#3a3e4c" stroke-width="3"/>')
    a(f'<text id="padIn" x="150" y="1078" font-family="{FONT}" font-size="30" fill="#8a90a8">Text message</text>')
    a('</g>')

def card(a, n, A, B):
    a(f'<g id="card{n}" opacity="0">')
    a('<rect x="0" y="0" width="1080" height="1920" fill="#000" opacity=".55"/>')
    for k, (lab, src, vb, y) in enumerate(((A[0], A[1], A[2], 300), (B[0], B[1], B[2], 960))):
        a(f'<g id="c{n}{k}" data-px="540" data-py="{y + 300}"><rect x="56" y="{y}" width="968" height="600" rx="30" fill="#000" stroke="#fff" stroke-width="8"/>'
          f'<svg x="64" y="{y + 8}" width="952" height="584" viewBox="{vb}" preserveAspectRatio="xMidYMid slice"><image href="layers/bg_{src}.png" width="1080" height="1920" preserveAspectRatio="none"/></svg>'
          f'<rect x="64" y="{y + 470}" width="952" height="122" fill="#000" opacity=".7"/>'
          f'<text x="540" y="{y + 560}" text-anchor="middle" font-family="Anton" font-size="84" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke" letter-spacing="3">{lab}</text>'
          f'<rect id="c{n}{k}D" x="64" y="{y + 8}" width="952" height="584" fill="#000" opacity="0"/>'
          f'<g id="c{n}{k}M" opacity="0" data-px="540" data-py="{y + 250}"></g></g>')
    a('<circle cx="540" cy="930" r="74" fill="#d01a1a" stroke="#000" stroke-width="8"/><circle id="orRing" cx="540" cy="930" r="74" fill="none" stroke="#fff" stroke-width="10" stroke-dasharray="465" transform="rotate(-90 540 930)"/>'
      '<text x="540" y="958" text-anchor="middle" font-family="Anton" font-size="76" fill="#fff">OR</text>')
    a('</g>')

def marks(a):   # big tick / cross, placed by JS
    a('<g id="mkY" display="none"><circle r="130" fill="#2aa860" stroke="#000" stroke-width="10"/><path d="M-62,4 L-16,52 L70,-52" stroke="#fff" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    a('<g id="mkN" display="none"><circle r="130" fill="#d01a1a" stroke="#000" stroke-width="10"/><path d="M-56,-56 L56,56 M56,-56 L-56,56" stroke="#fff" stroke-width="30" stroke-linecap="round"/></g>')

def hud(a):
    a('<g id="hud" font-family="Anton">')
    a('<g id="hB" opacity="0" data-px="250" data-py="130"><rect x="40" y="58" width="420" height="140" rx="18" fill="#05060c" opacity=".75" stroke="#5a2a2a" stroke-width="3"/>'
      '<text x="66" y="100" font-size="28" fill="#e8b0b0" letter-spacing="5">BATTERY</text>'
      '<rect x="66" y="118" width="190" height="62" rx="10" fill="none" stroke="#fff" stroke-width="5"/><rect x="258" y="136" width="10" height="26" rx="3" fill="#fff"/>'
      '<rect id="hBF" x="74" y="126" width="30" height="46" rx="5" fill="#ff3a3a"/>'
      '<text id="hBT" x="290" y="178" font-size="66" fill="#ff3a3a" stroke="#000" stroke-width="6" paint-order="stroke">9%</text></g>')
    a('<g id="hP" opacity="0" data-px="830" data-py="130"><rect x="620" y="58" width="420" height="140" rx="18" fill="#05060c" opacity=".75" stroke="#2a3a7a" stroke-width="3"/>'
      '<text x="646" y="100" font-size="28" fill="#a8c0ff" letter-spacing="5">POLICE ARRIVE IN</text>'
      '<circle id="hPL" cx="1000" cy="90" r="12" fill="#4a8aff"/>'
      '<text id="hPT" x="646" y="182" font-size="78" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">9:00</text></g>')
    # meter: which one is you?
    a('<g id="mt" opacity="0" data-px="540" data-py="275"><rect x="40" y="214" width="1000" height="122" rx="18" fill="#05060c" opacity=".78" stroke="#444" stroke-width="3"/>'
      '<text x="540" y="252" text-anchor="middle" font-size="30" fill="#fff" letter-spacing="6">WHICH ONE IS REALLY YOU?</text>'
      '<rect x="200" y="276" width="680" height="34" rx="17" fill="#1a1c24" stroke="#000" stroke-width="3"/>'
      '<circle cx="130" cy="292" r="36" fill="#ffd84a" stroke="#000" stroke-width="5"/><text x="130" y="314" text-anchor="middle" font-size="56" fill="#000">1</text>'
      '<circle id="mt2C" cx="950" cy="292" r="36" fill="#3ad0ff" stroke="#000" stroke-width="5"/><text x="950" y="314" text-anchor="middle" font-size="56" fill="#000">2</text>'
      '<g id="mtN"><path d="M540,268 L556,248 L524,248 Z" fill="#fff" stroke="#000" stroke-width="3"/><rect x="530" y="266" width="20" height="54" rx="6" fill="#fff" stroke="#000" stroke-width="4"/></g>'
      '<text id="mtL1" x="130" y="380" text-anchor="middle" font-size="40" fill="#ffd84a" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">YOU</text>'
      '<text id="mtL2" x="950" y="380" text-anchor="middle" font-size="40" fill="#ff3a3a" stroke="#000" stroke-width="6" paint-order="stroke" opacity="0">HIM</text></g>')
    a('</g>')
    # big centred inserts (battery / police) used as punch-ins
    a('<g id="big" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="820"><rect x="140" y="560" width="800" height="520" rx="40" fill="#05060c" opacity=".85" stroke="#fff" stroke-width="6"/>'
      '<text id="bigH" x="540" y="660" font-size="60" fill="#e8b0b0" letter-spacing="8">BATTERY</text>'
      '<text id="bigT" x="540" y="900" font-size="230" fill="#ff3a3a" stroke="#000" stroke-width="10" paint-order="stroke">9%</text>'
      '<text id="bigS" x="540" y="1020" font-size="50" fill="#fff" letter-spacing="4"></text></g>')

def overlays(a):
    a('<g id="hdr" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="170"><rect x="60" y="80" width="960" height="190" rx="24" fill="#d01a1a" stroke="#000" stroke-width="8"/>'
      '<text id="hdrT" x="540" y="214" font-size="118" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke" letter-spacing="4">3:07 AM</text></g>')
    a('<g id="stamp" opacity="0" font-family="Anton"><rect x="30" y="236" width="12" height="96" fill="#d01a1a"/><rect x="42" y="236" width="620" height="96" fill="#000" opacity=".55"/>'
      '<text id="stT" x="62" y="276" font-size="34" fill="#ff5a4a" letter-spacing="3"></text><text id="stP" x="62" y="318" font-size="38" fill="#fff" letter-spacing="2"></text></g>')
    a('<g id="tag" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="560"><rect id="tagR" x="80" y="490" width="920" height="120" rx="16" fill="#2aa860" stroke="#000" stroke-width="6"/>'
      '<text id="tagT" x="540" y="575" font-size="66" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" letter-spacing="2"></text></g>')
    a('<g id="chip" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="400"><rect id="chipR" x="340" y="360" width="400" height="86" rx="14" fill="#d01a1a" stroke="#000" stroke-width="6"/>'
      '<text id="chipT" x="540" y="425" font-size="56" fill="#fff" letter-spacing="4" stroke="#000" stroke-width="6" paint-order="stroke"></text><g id="chipX" opacity="0"></g></g>')
    a('<g id="ono" opacity="0" font-family="Anton" text-anchor="middle" data-px="0" data-py="0"><text id="onoT" x="0" y="0" font-size="150" fill="#fff" stroke="#000" stroke-width="16" paint-order="stroke" letter-spacing="6">TAP</text></g>')
    a('<g id="ono2" opacity="0" font-family="Anton" text-anchor="middle"><text id="ono2T" x="0" y="0" font-size="150" fill="#fff" stroke="#000" stroke-width="16" paint-order="stroke">2</text></g>')

def build_page():
    d = Doc(91); a = d.a
    a('<g id="cam">')
    for n in SETS:
        a(f'<image id="bg_{n}" display="none" href="layers/bg_{n}.png" width="1080" height="1920" preserveAspectRatio="none"/>')
    a('<g id="stage">')
    kid.kid(d, 0, 0, 1, 'KD'); him(d, 'HM')
    items(a)
    a('</g>')
    a('<g id="rain" opacity="0"><image id="rain0" href="layers/fg_rain.png" width="1080" height="1920"/><image id="rain1" href="layers/fg_rain.png" y="-1920" width="1080" height="1920"/></g>')
    a('</g>')
    a('<rect id="blk" width="1080" height="1920" fill="#000" opacity="0"/>')
    a('<image href="layers/grade.png" width="1080" height="1920"/>')
    a('<rect id="redv" width="1080" height="1920" fill="url(#redVig)" opacity="0"/>')
    phone(a); ipad(a)
    card(a, 1, ('STAY IN BED', 'bed', '200 900 800 490'), ('GO NOW', 'landing', '140 700 800 490'))
    card(a, 2, ('HOLD THE LOCK', 'bathDoor', '440 600 640 390'), ('THE WINDOW', 'bath', '420 330 680 415'))
    marks(a)
    a('<rect id="flash" width="1080" height="1920" fill="#fff" opacity="0"/>')
    a('<g id="glitch" opacity="0">' + ''.join(f'<rect id="gl{i}" x="0" y="{i * 160}" width="1080" height="30" fill="#fff" opacity=".25"/>' for i in range(12)) + '</g>')
    hud(a); overlays(a)
    a('<g id="cap" data-px="540" data-py="1400"></g>')
    svg = f'<svg id="S" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{DEFS}</defs>' + ''.join(d.O) + '</svg>'
    caps = json.load(open('caps.json'))
    W = '/home/user/Videos/work'
    fs = open(f'{W}/fullnight/fsched.js').read(); fs = fs[:fs.index('function scheduleSound')]
    js = 'window.CAPS=' + json.dumps(caps) + ';\n' + open('ep.js').read() + '\n' + open(f'{W}/months/sound.js').read() + '\n' + fs + '\n' + open('sched.js').read()
    open('ep.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:#000">' + svg + '<script>' + js + '</script></body></html>')
    print('page', len(svg) // 1000, 'KB')

build_page()
