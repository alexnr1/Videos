"""Named moments. Every spoken line id is also a cue (0.06 s before the line starts)."""
from script import L
CUES = {x[0]: x[0] + '-0.06' for x in L}; CUES['a1'] = 'a1-%.2f' % L[0][1]
CUES.update({'ONE': 'a1:one-0.1', 'WINCE': 'b3:likes-0.06', 'SMALL': 'c1:smallest-0.1', 'BIGL': 'c2:biggest-0.06', 'ASIDE': 'c4.end+0.05', 'POCKET': 'c5:i#2-0.06', 'RUN': 'd1:on-0.06', 'SAME': 'd2:she-0.06', 'HARD': 'd4:a-0.1', 'NOLET': 'e1:there-0.06', 'PEN': 'e3:next-0.06', 'KNOW': 'e4.end+0.35', 'TEAR': 'e4.end+1.35', 'PHOTO': 'f2.end+0.35', 'NOSE': 'f2.end+1.35', 'HIGH': 'g1:i#2-0.06', 'BIG': "g2:he's-0.06", 'FEET': 'g3.end+0.1', 'WAIT': 'g3.end+1.45', 'PROUD': 'g4.end+0.15', 'LAST': 'g4.end+1.5'})
