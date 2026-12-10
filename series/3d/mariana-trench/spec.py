import json
TAKES = ['1', '2', '3', '4', '5']
SRC = {k: f'v{k}.raw.wav' for k in TAKES}
START_GAP = {'1': 0.8, '2': 2.8, '3': 3.2, '4': 3.0, '5': 3.4}
PAUSE = {'1': {6: 0.6, 8: 4.4, 10: 0.6, 21: 0.3, 23: 0.8, 25: 0.3, 26: 0.9, 27: 0.4},
         '2': {13: 0.8, 14: 1.0, 16: 0.5, 22: 0.6, 28: 0.5, 29: 0.6},
         '3': {6: 0.8, 11: 0.6, 12: 1.2, 16: 0.4, 18: 0.8, 22: 1.0},
         '4': {3: 0.3, 4: 0.8, 8: 0.8, 12: 0.8, 14: 0.4},
         '5': {3: 0.8, 7: 0.8, 10: 0.6, 11: 0.3, 14: 0.6, 17: 1.0, 18: 0.6, 19: 1.0, 22: 0.8, 26: 0.7, 28: 0.8, 30: 0.6, 33: 0.8}}
FIX = {'1 meter at a time.': 'One meter at a time.'}
CLIPS, CAPS, t = [], [], 0.0
for k in TAKES:
    segs = [s for s in json.load(open(f'seg{k}.json')) if s['text'].strip()]
    t += START_GAP[k]
    for i, s in enumerate(segs):
        if i > 0:
            gap = s['s'] - segs[i - 1]['e']; t += gap + (0.35 if gap >= 0.55 else 0)
        t += PAUSE[k].get(i, 0)
        a = max(0, s['s'] - 0.05); b = s['e'] + 0.07
        if i + 1 < len(segs): b = min(b, segs[i + 1]['s'] - 0.02)
        CLIPS.append([k, round(a, 3), round(b, 3), round(t - (s['s'] - a), 3), i])
        CAPS.append([round(t, 3), round(t + s['e'] - s['s'], 3), FIX.get(s['text'], s['text']), k, i])
        t += s['e'] - s['s']
END = round(t + 5.5, 2)
if __name__ == '__main__':
    print('END', END)
    for c in CAPS: print(f'{c[3]}{c[4]:>3} {c[0]:7.2f} {c[2][:60]}')
