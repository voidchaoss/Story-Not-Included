"""Narration with Kokoro-82M (Apache 2.0). Step 1: python voice.py af_heart 1.0   Step 2: python voice_join.py"""
import sys,soundfile as sf,numpy as np,time
from kokoro_onnx import Kokoro
k=Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin'); v=sys.argv[1]; sp=float(sys.argv[2])
L=["The software that landed us on the Moon... was woven by hand.",
"Nineteen sixty-nine. Apollo's entire program was smaller than one photo on your phone.",
"So engineers turned code into copper.",
"Through the ring: one. Around the ring: zero.",
"In a factory outside Boston, women threaded every single bit with a needle.",
"One wrong stitch... was a bug you couldn't delete.",
"Then, minutes before touchdown: alarms. Twelve-oh-two.",
"The computer choked. Restarted. And held.",
"Everyone remembers the footprint. Almost no one remembers the thread."]
t=time.time(); out=[]
for i,l in enumerate(L):
    a,sr=k.create(l,voice=v,speed=sp,lang='en-us'); a=np.trim_zeros(a); sf.write(f'vo/{v}_{i}.wav',a,sr); out.append(len(a)/sr)
print(v,sp,'lines',np.round(out,2),'total',round(sum(out),1),'took',round(time.time()-t,1))
