import numpy as np,subprocess,re,wave
SR=48000
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','vo_orig.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
o=subprocess.run(['ffmpeg','-i','vo_orig.mp3','-af','silencedetect=noise=-38dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
S=[float(x) for x in re.findall(r'silence_start: ([\d.-]+)',o)];E=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
print([round(e-s,2) for s,e in zip(S,E)])
out=[];p=0;f=int(.02*SR)
for s,e in zip(S,E):
    keep=min(e-s,.34 if s>.1 else .05)
    if e-s<=keep+.05: continue
    m1=int((s+keep*.5)*SR) if s>.1 else 0;m2=int((e-keep*.5)*SR)
    x=a[p:m1].copy()
    if len(x)>f:x[-f:]*=np.linspace(1,0,f)
    out.append(x);p=m2;a=a.copy();a[p:p+f]*=np.linspace(0,1,f)
out.append(a[p:]);v=np.concatenate(out);print(len(a)/SR,len(v)/SR)
w=wave.open('vo.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(v,-1,1)*32767).astype(np.int16).tobytes())
