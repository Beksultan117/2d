# what a speech recogniser hears in each file, with word times: python asr.py k/n_af_heart/0.wav ...
import sherpa_onnx,numpy as np,sys,os,subprocess
m=os.path.join(os.environ.get('MODELS') or os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'models'),'sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8','')
R=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=m+'encoder.int8.onnx',decoder=m+'decoder.int8.onnx',joiner=m+'joiner.int8.onnx',tokens=m+'tokens.txt',num_threads=4,model_type='nemo_transducer')
def words(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f4'); x=np.concatenate([np.zeros(4800,'f4'),x,np.zeros(8000,'f4')]); s=R.create_stream(); s.accept_waveform(16000,x); R.decode_stream(s); r=s.result; W=[]
    for t,a in zip(r.tokens,r.timestamps):
        if t.startswith(' ') or not W: W.append([t.strip(),round(a-.3,2)])
        else: W[-1][0]+=t
    return r.text.strip(),W
if __name__=='__main__':
    for f in sys.argv[1:]: t,w=words(f); print(f.split('/')[-2]+'/'+f.split('/')[-1],'|',t,'|',w)
