# vo.wav (loudness per 1/30 s) + words.json (word times) -> ../film/data.js; run inside this folder
import json,wave,numpy as np
w=wave.open('vo.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
n=1600; e=[float(np.sqrt((a[i:i+n]**2).mean())) for i in range(0,len(a),n)]; m=np.percentile(e,95)
open('../film/data.js','w').write('export const ENV='+json.dumps([round(min(1,x/m),2) for x in e])+';export const WORDS='+json.dumps(json.load(open('words.json'))))
