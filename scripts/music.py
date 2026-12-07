import numpy as np, wave
SR=44100; D=132.0; n=int(SR*D); t=np.arange(n)/SR
def hz(m): return 440*2**((m-69)/12)
chords=[[48,55,64,71],[45,52,60,67],[41,48,57,64],[43,50,59,65]]  # Cmaj7 Am7 Fmaj7 G7sus-ish
L=4.0; out=np.zeros(n)
for k in range(int(D/L)+1):
    ch=chords[k%4]; s0=k*L
    i0=int(s0*SR); i1=min(n,int((s0+L+1.5)*SR))
    if i0>=n: break
    tt=np.arange(i1-i0)/SR
    env=np.minimum(1,tt/1.2)*np.minimum(1,np.maximum(0,(L+1.5-tt)/1.5))
    pad=sum(np.sin(2*np.pi*hz(m)*tt)+0.5*np.sin(2*np.pi*hz(m)*1.003*tt)+0.15*np.sin(4*np.pi*hz(m)*tt) for m in ch)
    out[i0:i1]+=0.09*pad*env
    # soft plucks
    for j,m in enumerate([ch[0]+24,ch[2]+12,ch[1]+24,ch[3]+12]):
        p0=int((s0+j*1.0)*SR)
        if p0>=n: continue
        pl=min(n,p0+int(2.5*SR)); u=np.arange(pl-p0)/SR
        out[p0:pl]+=0.12*np.exp(-u*2.2)*(np.sin(2*np.pi*hz(m)*u)+0.3*np.sin(4*np.pi*hz(m)*u))*np.minimum(1,u/0.01)
# gentle lowpass
k=np.ones(8)/8; out=np.convolve(out,k,'same')
out*=np.minimum(1,t/2)*np.minimum(1,(D-t)/3)
out=out/np.abs(out).max()*0.6
st=np.stack([out,np.roll(out,int(0.012*SR))],1)
w=wave.open('music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
