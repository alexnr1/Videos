# narration clips: [id, src_start, src_end, place_at]; builds vo.wav for the mix
import subprocess
END = 76.0
CL = [('A',22.90,28.75,0.5),('B',29.75,35.80,6.7),('C',37.45,39.70,13.1),('D',40.60,46.00,15.7),('E',47.62,53.45,21.5),
      ('F',54.98,59.45,27.7),('G',60.55,65.20,32.4),('H',66.80,70.05,37.4),('I',71.00,77.22,41.0),('J',78.88,80.55,47.6),
      ('K',81.90,82.45,52.9),('L',82.88,87.05,53.9),('M',88.62,92.10,58.5),('N',93.30,99.48,62.4),('O',100.72,104.42,69.0)]
f = []
for i,(n,a,b,p) in enumerate(CL):
    f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-0.06:.3f}:d=0.06,adelay={int(p*1000)}[c{i}]")
f.append(''.join(f'[c{i}]' for i in range(len(CL))) + f"amix=inputs={len(CL)}:normalize=0,apad,atrim=0:{END}[o]")
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','voice.raw.wav','-filter_complex',';'.join(f),'-map','[o]','-ar','48000','-ac','1','vo.wav'],check=True)
print('vo.wav ok')
