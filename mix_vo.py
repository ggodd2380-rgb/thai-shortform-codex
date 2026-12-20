import json,wave,numpy as np
SR=44100; N=int(SR*150.4)
track=np.zeros(N)
plan=json.load(open('audio/vo/plan.json'))
for p in plan:
    with wave.open(f"audio/vo/p{p['i']:03d}.wav",'rb') as w:
        a=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(np.float32)/32768
        sr=w.getframerate()
    if sr!=SR:  # resample (espeak usually 22050)
        x=np.arange(len(a))/sr; xn=np.arange(0,len(a)/sr,1/SR)
        a=np.interp(xn,x,a)
    # 15ms fades so phrases don't click
    f=int(SR*0.015)
    if len(a)>2*f: a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f)
    i0=int(p['start']*SR); i1=min(i0+len(a),N)
    track[i0:i1]+=a[:i1-i0]
track/=max(np.abs(track).max(),1e-9); track*=0.92
pcm=(np.clip(np.stack([track,track],1),-1,1)*32767).astype('<i2')
with wave.open('audio/vo_track.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('vo_track.wav', round(N/SR,2),'s')
