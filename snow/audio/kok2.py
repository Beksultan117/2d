# voices (Kokoro, local): python kok2.py n af_heart 1.0  = narrator lines,  python kok2.py s bm_lewis 1.0  = the snowman
import sherpa_onnx,numpy as np,wave,sys,os
A=os.path.dirname(os.path.abspath(__file__))+'/'; d=os.path.join(os.environ.get('MODELS') or os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'models'),'kokoro-multi-lang-v1_0','')
def lex(gb):   # Kokoro's own lexicon plus "opened", which it lacks
    o=A+('lex_gb.txt' if gb else 'lex_us.txt')
    if not os.path.exists(o):
        t=open(d+('lexicon-gb-en.txt' if gb else 'lexicon-us-en.txt'),encoding='utf-8').read()
        if '\nopened ' not in t: t+='opened '+t.split('\nopen ',1)[1].split('\n',1)[0]+' d\n'
        open(o,'w',encoding='utf-8').write(t)
    return o
def mk(gb): return sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon=lex(gb)+','+d+'lexicon-zh.txt'),num_threads=2),max_num_sentences=1))
names="af_alloy af_aoede af_bella af_heart af_jessica af_kore af_nicole af_nova af_river af_sarah af_sky am_adam am_echo am_eric am_fenrir am_liam am_michael am_onyx am_puck am_santa bf_alice bf_emma bf_isabella bf_lily bm_daniel bm_fable bm_george bm_lewis".split()
L=["Never bring a snowman inside!","But every Christmas, he just stood there. Watching.","So this year, Lily opened the door.","He loved the lights!","He loved the cookies!","And the fire? He really loved the fire.","Uh-oh!","She had ten seconds, and one crazy idea!","So now, he has his very own room."]
S=["Hey! Close the door!","You're letting the heat in!"]
def f0(x,sr=24000):
    n=1024; o=[]
    for i in range(0,len(x)-n*2,480):
        w=x[i:i+n*2]*np.hanning(n*2)
        if np.sqrt((w**2).mean())<.02: continue
        c=np.fft.irfft(np.abs(np.fft.rfft(w,n*4))**2); c/=c[0]+1e-9; a,b=sr//500,sr//65; k=a+np.argmax(c[a:b])
        if c[k]>.4: o.append(sr/k)
    return np.array(o)
def save(x,n):
    w=wave.open(n,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
if __name__=='__main__':
    lines=L if sys.argv[1]=='n' else S; T={}
    for v in sys.argv[2].split(','):
        g=v[0]=='b'; T.setdefault(g,mk(g)); P=[np.array(T[g].generate(l,sid=names.index(v),speed=float(sys.argv[3])).samples,'f4') for l in lines]
        F=np.concatenate([f0(p) for p in P]); print(v,'dur',[round(len(p)/24000,2) for p in P],'sum',round(sum(map(len,P))/24000,2),'f0 %.0f  semitone-std %.2f'%(np.median(F),np.std(12*np.log2(F/np.median(F)))),flush=True)
        os.makedirs(A+f'k/{sys.argv[1]}_{v}',exist_ok=True)
        for i,p in enumerate(P): save(p,A+f'k/{sys.argv[1]}_{v}/{i}.wav')
