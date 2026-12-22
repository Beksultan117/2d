# flow-based motion blur (180-degree shutter), only where the motion is fast and the flow is trustworthy
import cv2,numpy as np,os
cv2.setNumThreads(1)
def load(D,f): 
    p=f'{D}/{f:04d}.png'; return cv2.imread(p) if os.path.exists(p) else None
def flow(a,b):
    s=.5; A=cv2.cvtColor(cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),6); B=cv2.cvtColor(cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),6)
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); f=d.calc(A,B,None); g=d.calc(B,A,None); h,w=A.shape; X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
    gb=cv2.remap(g,X+f[...,0],Y+f[...,1],1,borderMode=cv2.BORDER_REPLICATE); er=np.hypot(f[...,0]+gb[...,0],f[...,1]+gb[...,1]); mg=np.hypot(f[...,0],f[...,1]); ok=np.exp(-(er/(1.2+.18*mg))**2)
    H,W=a.shape[:2]; f=cv2.GaussianBlur(f,(0,0),2.0)*ok[...,None]; ok=cv2.GaussianBlur(ok.astype('f4'),(0,0),2.5); return cv2.resize(cv2.GaussianBlur(f,(0,0),2.5),(W,H))/s,cv2.resize(ok,(W,H))
def mblur(D,f,lo,hi,shutter=.5,taps=13,cap=70):
    """lo/hi: first and last frame of the shot (no flow across a cut)"""
    I=load(D,f); P=load(D,f-1) if f>lo else None; N=load(D,f+1) if f<hi else None
    if P is None and N is None: return I
    if N is not None: fn,on=flow(I,N)
    if P is not None: fp,op=flow(I,P); fp=-fp
    if N is None: fn,on=fp,op
    if P is None: fp,op=fn,on
    on,op=on[...,None].clip(0,1),op[...,None].clip(0,1); fn,fp=fn+fp*(1-on),fp+fn*(1-op)   # where one side is unreliable (edges of frame, occlusion) borrow the other side
    h,w=I.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4')); m=np.maximum(np.hypot(*np.moveaxis(fn,2,0)),np.hypot(*np.moveaxis(fp,2,0)))*shutter
    if np.percentile(m,99.7)<1.6: return I
    k=np.clip((m-1.2)/2.5,0,1); c=np.minimum(1,cap/np.maximum(m,1e-3)); acc=np.zeros((h,w,3),'f4'); L=(I.astype('f4')/255)**2.2
    for i in range(taps):
        u=(i+.5)/taps-.5; F=fn if u>0 else fp; q=2*abs(u)*.5*shutter*np.sign(u)*c*k; acc+=cv2.remap(L,(X-F[...,0]*q).astype('f4'),(Y-F[...,1]*q).astype('f4'),1,borderMode=cv2.BORDER_REPLICATE)
    return ((acc/taps)**(1/2.2)*255+.5).clip(0,255).astype('u1')
