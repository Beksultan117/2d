# word times of an English voice: run it in the folder that holds vo16.wav (16 kHz mono) -> words.json
import sherpa_onnx, wave, numpy as np, json, os
M=os.path.join(os.environ.get('MODELS') or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'models'),'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8','')
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=M+'encoder.int8.onnx',decoder=M+'decoder.int8.onnx',joiner=M+'joiner.int8.onnx',tokens=M+'tokens.txt',model_type='nemo_transducer')
w=wave.open('vo16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
s=r.create_stream(); s.accept_waveform(16000,a); r.decode_stream(s); res=s.result
toks,ts=res.tokens,res.timestamps
words=[]
for t,st in zip(toks,ts):
    if t.startswith(' ') or not words: words.append({'w':t.strip(),'s':st})
    else: words[-1]['w']+=t
for i,x in enumerate(words): x['e']=words[i+1]['s'] if i+1<len(words) else len(a)/16000
json.dump(words,open('words.json','w'))
print(res.text); print(' '.join(f"{x['w']}@{x['s']:.2f}" for x in words))
