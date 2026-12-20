import numpy as np, struct, wave, math

SR=44100; DUR=152.0
n=int(SR*DUR); t=np.arange(n)/SR
rng=np.random.default_rng(7)

def note(f): return f
# F major-ish warm loop, 4 chords x 8s = 32s loop
CHORDS=[  # (root, [scale degrees in Hz])
 (174.61,[174.61,261.63,349.23,392.00]),   # F  (F3 C4 F4 G4)
 (146.83,[146.83,220.00,293.66,349.23]),   # Dm (D3 A3 D4 F4)
 (116.54,[116.54,233.08,349.23,466.16]),   # Bb (Bb2 Bb3 F4 Bb4)
 (130.81,[130.81,196.00,261.63,392.00]),   # C  (C3 G3 C4 G4)
]
PENTA=[349.23,392.00,440.00,523.25,587.33,698.46]  # F G A C D F (octave 4-5)

out=np.zeros(n)

# ---------- pad ----------
bar=8.0
for i in range(int(DUR/bar)+1):
    c=CHORDS[i%4]; s=i*bar; e=s+bar+1.2
    i0,i1=int(s*SR),min(int(e*SR),n)
    if i1<=i0: continue
    lt=np.arange(i1-i0)/SR
    env=np.minimum(lt/1.6,1.0)*np.exp(-np.maximum(lt-bar+0.6,0)/0.9)
    env=np.clip(env,0,1)
    seg=np.zeros(i1-i0)
    for k,f in enumerate(c[1]):
        det=1+ (rng.random()-0.5)*0.0025
        amp=0.34/(k+1.35)
        seg+=amp*np.sin(2*np.pi*f*det*lt)
        seg+=amp*0.18*np.sin(2*np.pi*f*2*det*lt)     # soft octave
    # slow tremolo for life
    seg*=(0.90+0.10*np.sin(2*np.pi*0.11*lt+i))
    out[i0:i1]+=seg*env*0.5

# ---------- soft plucks (marimba-ish) ----------
beat=60/76*2   # ~1.58s
pos=2.0; idx=0
while pos<DUR-2:
    f=PENTA[(idx*3+ (idx//4))%len(PENTA)]
    if rng.random()<0.22: f*=2
    L=2.6; i0=int(pos*SR); i1=min(i0+int(L*SR),n)
    lt=np.arange(i1-i0)/SR
    env=np.exp(-lt/0.42)*(1-np.exp(-lt/0.004))
    v=(np.sin(2*np.pi*f*lt)+0.30*np.sin(2*np.pi*f*2*lt)+0.10*np.sin(2*np.pi*f*3.01*lt))
    out[i0:i1]+=v*env*0.17
    pos+=beat*(1 if rng.random()<0.72 else 2); idx+=1

# ---------- air / tape hiss ----------
hiss=rng.normal(0,1,n)
# cheap one-pole lowpass on the hiss
a=0.02; hs=np.zeros(n); acc=0.0
hs=np.convolve(hiss,np.ones(140)/140,mode='same')
out+=hs*0.0035

# ---------- cheap reverb ----------
irn=int(SR*1.4); ir=rng.normal(0,1,irn)*np.exp(-np.arange(irn)/(SR*0.30))
ir[:int(SR*0.012)]=0; ir/=np.abs(ir).sum()/3.0
wet=np.convolve(out,ir,mode='full')[:n]
out=out*0.80+wet*0.26

# ---------- gentle lowpass + fades ----------
out=np.convolve(out,np.ones(9)/9,mode='same')
fi=int(SR*2.5); fo=int(SR*4.0)
out[:fi]*=np.linspace(0,1,fi); out[-fo:]*=np.linspace(1,0,fo)
out/=max(np.abs(out).max(),1e-9); out*=0.80

st=np.stack([out,np.roll(out,int(SR*0.012))*0.97],axis=1)
pcm=(np.clip(st,-1,1)*32767).astype('<i2')
with wave.open('/home/user/shortvideo/audio/bed.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("wrote bed.wav", round(len(out)/SR,2),"s")
