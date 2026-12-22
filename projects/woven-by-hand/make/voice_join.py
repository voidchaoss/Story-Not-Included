"""Joins the lines with pauses and writes word timings, which drive every on-screen cue."""
import soundfile as sf,numpy as np,json,re
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
gap=[.35,.42,.38,.34,.40,.38,.42,.30,.0]; t=.30; out=[]; words=[]; sr=24000
for i in range(9):
    a,sr=sf.read(f'vo/af_heart_{i}.wav'); a=a.astype('f'); e=np.abs(a)>.01; a=a[max(0,np.argmax(e)-240):len(a)-max(0,np.argmax(e[::-1])-1200)]
    s,_=m.transcribe(resample_poly(a,2,3).astype('f'),word_timestamps=True,language='en',beam_size=3); w=[(round(t+x.start,2),round(t+x.end,2),x.word.strip()) for g in s for x in g.words]
    out.append((int(t*sr),a)); words.append(dict(line=i,start=round(t,2),end=round(t+len(a)/sr,2),w=w)); print(i,round(t,2),round(t+len(a)/sr,2),' '.join(f'{x[2]}@{x[0]}' for x in w)); t+=len(a)/sr+gap[i]
N=int((t+1.6)*sr); mix=np.zeros(N,'f')
for p,a in out: mix[p:p+len(a)]+=a
sf.write('vo/narration.wav',mix,sr); json.dump(words,open('vo/words.json','w')); print('dur',N/sr)
