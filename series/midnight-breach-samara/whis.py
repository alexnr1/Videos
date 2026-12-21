import json,re,difflib,soundfile as sf
from faster_whisper import WhisperModel
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'; S=json.load(open(D+'script.json')); m=WhisperModel('base.en',device='cpu',compute_type='int8'); W={}
norm=lambda s:re.sub(r"[^a-z' ]",' ',re.sub(r'\[[a-z ]+\]','',s.lower()).replace('ó','o')).split()
for k in S:
    a=sf.read(D+f'vo/{k}_16.wav',dtype='float32')[0]
    segs,_=m.transcribe(a,word_timestamps=True,language='en',beam_size=5)
    ws=[[w.word.strip(),round(w.start,3),round(w.end,3)] for s in segs for w in s.words]; W[k]=ws
    A,B=norm(S[k]),norm(' '.join(w[0] for w in ws))
    diff=[(op,A[i1:i2],B[j1:j2]) for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B).get_opcodes() if op!='equal']
    print(k,len(A),len(B),diff)
json.dump(W,open(D+'vo/whisper.json','w'))
