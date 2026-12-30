"""Named moments. Every spoken line id is also a cue (0.06 s before the line starts)."""
from script import L
CUES = {x[0]: x[0] + '-0.06' for x in L}; CUES['h1'] = 'h1-%.2f' % L[0][1]
CUES.update({'LEFT3': 'h2:three-0.08', 'ABUS': 'h3:and-0.06', 'FREE': 'h4:thinking-0.06', 'CNTR': 'a1:counter-0.55', 'MUMW': 'a2:mum-0.02', 'CRY': 'a2:she-0.06', 'KIND': 'a2:it-0.06', 'WHY0': 'a3:why-0.02', 'HUND': 'a3:i-0.06', 'BOARD': 'a4:dad#2-0.06', 'NOASK': 'b1:the#2-0.06',
 'CROWD': 'b2:the-0.06', 'WILD': 'b2:this-0.06', 'YEP1': 'b3.end+0.12', 'YEP2': 'b3.end+0.52', 'FORTY': 'b4:he#1-0.06', 'PARK': 'b4:he#2-0.06', 'SOFA': "b5:it's-0.06", 'PLAY': 'b6:i-0.06', 'UMS': 'b6.end+0.18', 'NEVER': 'c1:pip#2-0.06', 'NOBODY': 'c1:nobody-0.06', 'LONG': 'c2:it#1-0.06', 'HORSE': 'c2:it#2-0.06',
 'THREE': 'd1:three-0.06', 'BUS2': 'd1:and-0.06', 'WAVE': 'd2:i#2-0.06', 'BACKW': 'd2:she-0.06', 'W1': 'd4:pip-0.03', 'W2': 'd4:bus-0.03', 'W3': 'd4:move-0.03', 'PASS': 'd4.end+0.05', 'HUSH': 'd4.end+1.15', 'LOOKD': 'e1:looked-0.06', 'OFF': 'e2.end+0.55', 'SIGN': 'e3-0.1'})
