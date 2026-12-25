import numpy as np, soundfile as sf, subprocess, mido
from scipy.signal import butter,sosfilt
sr=44100; BPM=98.; B=60/BPM; BAR=4*B; IN=4; V=12; OUT=4; NB=IN+V+OUT; rng=np.random.default_rng(7)
d=np.load('mel.npz'); 
C={'Bbm':(10,1,5),'Gb':(6,10,1),'Db':(1,5,8),'Ab':(8,0,3),'Ebm':(3,6,10),'Fm':(5,8,0)}
K=list(C); pri={'Bbm':0,'Gb':0,'Db':.02,'Ab':.02,'Ebm':.06,'Fm':.1}
def sc(b,k):
    s=(d['t']>=b*BAR)&(d['t']<(b+1)*BAR); n=d['n'][s].astype(int)%12
    if len(n)<20: return 0
    ext={'Gb':(5,),'Db':(),'Bbm':(8,),'Ab':(5,),'Ebm':(1,),'Fm':()}[k]
    return np.mean([1. if a in C[k] else .6 if a in ext else 0 for a in n])
# best chord path, no immediate repeats, Bbm at the end
S=np.array([[sc(b,k)-pri[k] for k in K] for b in range(V)]); D=S[0].copy(); D[[i for i,k in enumerate(K) if k not in('Bbm','Gb')]]-=1; bp=[]
for b in range(1,V):
    M=D[:,None]-np.eye(len(K))*.5; bp.append(M.argmax(0)); D=M.max(0)+S[b]
D[K.index('Bbm')]+=.5; i=D.argmax(); path=[i]
for q in bp[::-1]: i=q[i]; path.append(i)
vc=[K[i] for i in path[::-1]]; print("chords",vc,"fit",[round(float(S[b,K.index(k)]),2) for b,k in enumerate(vc)])
ch=['Bbm','Gb','Db','Ab']+vc+['Gb','Ab','Bbm','Bbm']
tr={k:[] for k in('piano','str','choir','koto','cello','flute')}
prog=dict(piano=0,str=48,choir=52,koto=107,cello=42,flute=77)
def nt(t,k,b,p,l,v): tr[k].append((b*4+t,p,l,int(np.clip(v+rng.integers(-5,6),1,127))))
def near(pc,c): return min(range(24,100),key=lambda n:(abs(n-c)+(0 if n%12==pc else 99)))
prev=[58,61,65]
for b,c in enumerate(ch):
    pcs=C[c]; root=near(pcs[0],38); vo=sorted(near(p,x) for p,x in zip(pcs,(57,61,65)))
    full=(b>=IN+5 and b<IN+V) or b in(IN+V,IN+V+1); last=b==NB-1
    # piano arpeggio, low+mid; stays under/around the voice
    if last:
        for i,n in enumerate([root,root+12]+vo): nt(i*.06,'piano',b,n,4,62)
    else:
        nt(0,'piano',b,root,3.8,70 if full else 58); nt(0,'piano',b,root+12,2,56)
        ar=[vo[0],vo[1],vo[2],vo[0]+12,vo[2],vo[1],vo[2],vo[1]]
        for i,n in enumerate(ar): nt(i*.5+rng.uniform(0,.012),'piano',b,n+(12 if b<IN else 0),.9,(60 if i%4==0 else 48)+(8 if full else 0))
    if b>=2:
        lv=40+min(b-2,3)*6 if b<IN+5 else 76
        for n in vo: nt(0,'str',b,n,3.98,lv)
        nt(0,'str',b,vo[2]+12 if b>=IN+9 else vo[0]+12,3.98,lv-8)
        nt(0,'cello',b,root+12,3.95,lv+6)
    if full and b>=IN+7:
        for n in vo: nt(0,'choir',b,n+(0),3.95,74)
# original intro/outro motif (Bb minor pentatonic), koto + bamboo flute
mot=[(0,77,1),(1,80,.5),(1.5,77,.5),(2,75,1),(3,73,1),(4,70,1.5),(5.5,73,.5),(6,75,2),(8,77,1),(9,80,.5),(9.5,82,.5),(10,80,1),(11,77,1),(12,75,1.5),(13.5,73,.5),(14,72,2)]
for t,p,l in mot: nt(t,'koto',0,p,l,78)
for t,p,l in mot: 
    if t>=8: nt(t,'flute',0,p,l,58)
for t,p,l in mot[:7]+[(6,72,2),(8,70,4)]: nt(t,'koto',IN+V,p,l,80); nt(t,'flute',IN+V,p,l,62)
# answer in the gap (vocal bar 4)
for t,p,l in[(1,77,.5),(1.5,80,.5),(2,82,.5),(2.5,80,.5),(3,77,1)]: nt(t,'koto',IN+4,p,l,72)
Lg=int((NB*BAR+3)*sr)
for k,ev in tr.items():
    mf=mido.MidiFile(ticks_per_beat=480); t=mido.MidiTrack(); mf.tracks.append(t); t.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM))); t.append(mido.Message('program_change',program=prog[k]))
    e=[]
    for s,p,l,v in ev: e+=[(int(s*480),1,p,v),(int((s+l)*480)-4,0,p,0)]
    now=0
    for a,on,p,v in sorted(e): t.append(mido.Message('note_on' if on else 'note_off',note=p,velocity=v,time=a-now)); now=a
    mf.save(k+'.mid'); subprocess.run(['fluidsynth','-ni','-q','-g','.6','-R','0','-C','0','-r',str(sr),'-F',f's_{k}.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',k+'.mid'],check=True,capture_output=True)
# --- drums
def env(n,t): return np.exp(-np.arange(n)/sr/t)
def filt(x,f,b): return sosfilt(butter(2,f,b,fs=sr,output='sos'),x)
def kick():
    n=int(.35*sr); t=np.arange(n)/sr; return np.tanh(1.8*np.sin(2*np.pi*(48*t+ (150*.03)*(1-np.exp(-t/.03))))*env(n,.11))+.25*filt(rng.normal(size=n),3000,'hp')*env(n,.003)
def clap():
    n=int(.3*sr); y=np.zeros(n); 
    for o in(0,.011,.022): a=int(o*sr); y[a:]+=rng.normal(size=n-a)*env(n-a,.007 if o<.02 else .085)
    t=np.arange(n)/sr; return .5*filt(y,[900,7000],'bp')+.45*np.sin(2*np.pi*190*t)*env(n,.05)
def hat(o=False):
    n=int((.25 if o else .06)*sr); return filt(rng.normal(size=n),7500,'hp')*env(n,.08 if o else .018)*.35
def b808(p,l):
    n=int(l*sr); t=np.arange(n)/sr; f=440*2**((p-69)/12); y=np.sin(2*np.pi*(f*t+f*.5*.03*(1-np.exp(-t/.03)))); y=np.tanh(2.2*y*np.exp(-t/1.1)); r=np.minimum(1,(n-np.arange(n))/(.03*sr)); return y*r*np.minimum(1,t/.004)
tk={k:np.zeros(Lg) for k in('kick','clap','hat','bass','fx')}
def put(k,b,beat,y,g=1): a=int((b*BAR+beat*B)*sr); y=y[:Lg-a]; tk[k][a:a+len(y)]+=y*g
kt=[]
for b,c in enumerate(ch):
    rt=near(C[c][0],31); vb=b-IN
    if 2<=b<IN and True:
        for i in range(8): put('hat',b,i*.5,hat(),.35)
    if 0<=vb<4:            # half-energy verse: soft kick/clap
        for q in((0,) if vb==0 else (0,2.5)): put('kick',b,q,kick(),.75); kt.append((b,q))
        put('clap',b,2,clap(),.55); put('bass',b,0,b808(rt,2.3*B),.6)
        for i in range(8): put('hat',b,i*.5,hat(),.5+.2*(i%2==0))
    if vb==4:              # break + riser
        put('kick',b,0,kick(),.9); kt.append((b,0)); put('bass',b,0,b808(rt,2*B),.6)
        n=int(2*B*sr); put('fx',b,2,filt(rng.normal(size=n),2500,'hp')*np.linspace(0,1,n)**2.5*.22)
        for i in range(8): put('clap',b,3+i*.125,clap(),.12+.05*i)
    if 5<=vb<V+2:
        pat=[(0,1),(.75,.8),(2.5,1)] if b%2 else [(0,1),(1.5,.85),(2.75,.9),(3.5,.7)]
        for q,g in pat: put('kick',b,q,kick(),g); kt.append((b,q))
        put('clap',b,2,clap(),.9)
        put('bass',b,0,b808(rt,2.4*B),.8); put('bass',b,2.5,b808(rt,1.4*B),.75)
        for i in range(16):
            if i%2==0 or i in(7,11): put('hat',b,i*.25,hat(),.75 if i%4==0 else .5)
        if vb%2==0:
            for i in range(6): put('hat',b,3+i/6,hat(),.35+.07*i)
        put('hat',b,1.5,hat(True),.4)
    if vb in(5,9,V):
        n=int(2.2*sr); put('fx',b,0,filt(rng.normal(size=n),3500,'hp')*env(n,.6)*.3)
        t=np.arange(n)/sr; put('fx',b,0,np.sin(2*np.pi*38*t)*env(n,.5)*.5)
    if vb==V+2: put('kick',b,0,kick(),.9); put('bass',b,0,b808(rt,4*B),.6)
for k,y in tk.items(): sf.write(f's_{k}.wav',y,sr)
np.savez('meta.npz',kt=np.array([(b*4+q)*B for b,q in kt]),L=Lg)
