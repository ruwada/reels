import numpy as np, wave, sys, sherpa_onnx as so
def rd(p):
    f=wave.open(p); sr=f.getframerate(); x=np.frombuffer(f.readframes(f.getnframes()),dtype=np.int16).astype(np.float32)/32768; return x,sr
def wr(p,x,sr):
    f=wave.open(p,'wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes())
x,sr=rd('f78.wav'); a,b=float(sys.argv[1]),float(sys.argv[2])
seg=x[int(a*sr):int(b*sr)]
import subprocess
wr('seg48.wav',seg,sr)
subprocess.run(['ffmpeg','-v','error','-y','-i','seg48.wav','-ar','16000','seg16.wav'])
cfg=so.OfflineSpeechDenoiserConfig(model=so.OfflineSpeechDenoiserModelConfig(gtcrn=so.OfflineSpeechDenoiserGtcrnModelConfig(model='gtcrn_simple.onnx')))
dn=so.OfflineSpeechDenoiser(cfg)
s16,_=rd('seg16.wav'); out=dn(s16,16000)
d16=np.array(out.samples,dtype=np.float32); wr('den16.wav',d16,16000)
# mask transfer
def stft(y,n,h):
    w=np.hanning(n); fr=[np.fft.rfft(y[i:i+n]*w) for i in range(0,len(y)-n,h)]; return np.array(fr)
S=stft(s16,512,160); D=stft(d16[:len(s16)],512,160)
T=min(len(S),len(D)); M=np.clip(np.abs(D[:T])/(np.abs(S[:T])+1e-6),0,1)  # T x 257, 0..8k
# smooth mask in time slightly
from numpy.lib.stride_tricks import sliding_window_view
X=stft(seg,1536,480)  # 48k: same hop time (10ms), 769 bins 0..24k
T2=min(T,len(X)); X=X[:T2]; M=M[:T2]
f48=np.fft.rfftfreq(1536,1/48000); f16=np.fft.rfftfreq(512,1/16000)
hiM=M[:,(f16>5500)&(f16<7800)].mean(1,keepdims=True)
M48=np.where(f48[None,:]<7800, np.array([np.interp(f48,f16,m) for m in M]), hiM)
M48=np.maximum(M48,0.08)
Y=X*M48
w=np.hanning(1536); y=np.zeros(len(seg)); ws=np.zeros(len(seg))
for k,fr in enumerate(Y):
    i=k*480; y[i:i+1536]+=np.fft.irfft(fr)*w; ws[i:i+1536]+=w*w
y/=np.maximum(ws,1e-3)
wr(sys.argv[3] if len(sys.argv)>3 else 'clean48.wav',y.astype(np.float32),sr)
