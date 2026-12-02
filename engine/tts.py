import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
import os
TTS=os.environ.get("TTS_DIR", os.path.expanduser("~/tts"))
k = Kokoro(f"{TTS}/kokoro.onnx", f"{TTS}/voices.bin")
PAUSE=json.load(open("meta.json"))["pause_after"]
voice = sys.argv[1]; speed=float(sys.argv[2])
lines=[l.strip() for l in open("lines.txt") if l.strip()]
out=[]; t=0.0; sr=24000; timing=[]
gap = np.zeros(int(0.24*sr),dtype=np.float32)
out.append(np.zeros(int(0.3*sr),dtype=np.float32)); t=0.3
for i,l in enumerate(lines):
    a,sr = k.create(l, voice=voice, speed=speed, lang="en-us")
    # trim silence
    nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-240):nz[-1]+1200]
    timing.append({"i":i,"text":l,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    out.append(a.astype(np.float32)); t+=len(a)/sr
    g = gap if i not in PAUSE else np.zeros(int(0.55*sr),dtype=np.float32)
    out.append(g); t+=len(g)/sr
y=np.concatenate(out); y=y/np.max(np.abs(y))*0.89
sf.write(f"voice_{voice}.wav", y, sr)
json.dump(timing, open(f"timing_{voice}.json","w"), indent=1)
print(voice, round(t,2))
