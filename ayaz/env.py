# loudness of the voice, one value per 1/24 s -> env.json (opens the mouths): python env.py VOICE.mp4
import subprocess,sys,os,json,numpy as np
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16)/32768.
json.dump([round(float(np.sqrt((a[i:i+667]**2).mean())),6) for i in range(0,len(a),667)],open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'env.json'),'w'))
