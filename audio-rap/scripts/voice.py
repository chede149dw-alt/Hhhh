import numpy as np, soundfile as sf, parselmouth as pm, noisereduce as nr, librosa
from parselmouth.praat import call
from scipy.signal import butter,sosfiltfilt
x,sr=sf.read('in.wav'); BPM=98.; S16=15/BPM; BAR=60/BPM*4
# --- clean
x=sosfiltfilt(butter(4,75,'hp',fs=sr,output='sos'),x)
x=nr.reduce_noise(y=x,sr=sr,y_noise=x[int(11.5*sr):int(12.6*sr)],prop_decrease=.85,stationary=True)
reg=[(.90,3.12),(3.28,9.45),(10.82,11.28),(12.90,17.45),(17.82,21.35),(21.45,25.30),(25.52,29.05)]
g=np.zeros(len(x)); 
for a,b in reg:
    t=np.arange(len(x))/sr; g=np.maximum(g,np.clip(np.minimum((t-a)/.02+1,(b-t)/.05+1),0,1))
x=x*g
# --- pitch
snd=pm.Sound(x,sr); H=.005
p=snd.to_pitch_ac(time_step=H,pitch_floor=75,pitch_ceiling=420,octave_jump_cost=.6,voicing_threshold=.4)
f=p.selected_array['frequency']; T=p.xs(); m=np.where(f>0,69+12*np.log2(np.maximum(f,1)/440),np.nan)
SC={10:0,0:.25,1:0,3:0,5:0,6:.2,8:0}  # Bb natural minor
N=[n for n in range(40,68) if n%12 in SC]; pen=np.array([SC[n%12] for n in N]); N=np.array(N)
v=np.where(f>0)[0]; runs=np.split(v,np.where(np.diff(v)>1)[0]+1); tgt=np.full(len(f),np.nan)
SW=9.
for r in runs:
    if len(r)<4: continue
    E=np.minimum(abs(m[r][:,None]-N[None]),2.5)+pen; C=E[0].copy(); bp=[]
    for e in E[1:]:
        j=C.argmin(); sw=C[j]+SW; b=np.where(C<=sw,np.arange(len(N)),j); C=np.minimum(C,sw)+e; bp.append(b)
    s=C.argmin(); path=[s]
    for b in bp[::-1]: s=b[s]; path.append(s)
    tgt[r]=N[np.array(path[::-1])]
ok=~np.isnan(tgt)
print("before: median cents off", np.nanmedian(abs(m-tgt)[ok])*100, " shift p90", np.nanpercentile(abs(m-tgt)[ok],90))
# --- timing: DP onsets -> 16th grid
on=np.array([.95,1.47,1.68,2.12,2.45,2.80,3.42,3.66,4.08,4.51,4.78,5.2,5.4,5.69,5.94,6.16,6.68,7.23,7.40,7.70,8.09,8.97,10.87,13.0,13.24,13.47,13.97,14.36,14.62,15.05,15.24,15.78,16.21,16.52,17.11,17.93,18.19,18.48,18.67,18.94,19.16,19.66,20.10,21.55,21.90,22.5,22.80,23.46,23.75,24.2,24.44,25.6,25.83,26.11,26.73,27.13,27.60,28.14])
anc={.95:0,3.42:16,10.87:64,13.0:80,17.93:112,21.55:136,25.6:160}  # phrase starts in 16ths
G=np.arange(0,192); INF=1e9; cost=np.full((len(on),len(G)),INF); back=np.zeros((len(on),len(G)),int)
cost[0,0]=0
for i in range(1,len(on)):
    d=on[i]-on[i-1]
    for gi in G:
        if on[i] in anc and gi!=anc[on[i]]: continue
        for st in range(1,34):
            if gi-st<0 or cost[i-1,gi-st]>=INF: continue
            free=on[i] in anc   # silence before phrase is free to stretch
            c=cost[i-1,gi-st]+(0 if free else (np.log(st*S16/d)*1.0)**2*22*min(d,.5)/.25)+(0 if gi%4==0 else .05 if gi%2==0 else .16)
            if c<cost[i,gi]: cost[i,gi]=c; back[i,gi]=gi-st
gi=cost[-1].argmin(); print("cost",cost[-1,gi]); gr=[gi]
for i in range(len(on)-1,0,-1): gi=back[i,gi]; gr.append(gi)
gr=np.array(gr[::-1]); q=gr*S16
Q=.8; free=on-on[0]
# partial quantise inside phrase relative to phrase-local best offset
new=q.astype(float)
for a in sorted(anc):
    k=(on>=a)&(on<min([z for z in anc if z>a],default=99)); off=np.median((q-on)[k]); new[k]=Q*q[k]+(1-Q)*(on[k]+off)
    new[np.where(on==a)[0]]=q[np.where(on==a)[0]]
rat=np.diff(new)/np.diff(on); inner=np.array([o not in anc for o in on[1:]]); print("stretch range",rat[inner].min(),rat[inner].max(), "p10/50/90",np.percentile(rat[inner],[10,50,90]))
# warp points: phrase region edges at ratio 1
src=[0.];dst=[0.]; LEAD=1.0   # 1 s before bar 0
pts=[]
for a,b in reg:
    k=(on>=a)&(on<b); o=on[k]; n=new[k]+LEAD; pts+= [(a,n[0]-(o[0]-a))]+list(zip(o,n))+[(b,n[-1]+(b-o[-1])*np.clip(rat[inner].mean(),.9,1.1))]
P=[(0.,0.)]+pts+[(32.,pts[-1][1]+3)]
P=[list(p) for p in P]
for i in range(1,len(P)-2):
    if P[i+1][1]<=P[i][1]+.01: P[i][1]=P[i+1][1]-.01
P=np.array(P); assert (np.diff(P[:,0])>0).all(); 
bad=np.where(np.diff(P[:,1])<=0.0)[0]; print("overlap pts",P[bad])
def render(retune,keep,name,shift=0,detune=0):
    man=call(snd,"To Manipulation",H,75,420); pt=call("Create PitchTier","x",0,snd.duration)
    c=m-tgt; out=np.where(ok,tgt+shift,m+shift)
    for r in runs:
        r=r[ok[r]]
        if len(r)<4: continue
        L=max(1,int(retune/H)); base=tgt[r].copy(); k=np.ones(L)/L
        base=np.convolve(np.pad(base,(L//2,L-1-L//2),'edge'),k,'valid'); 
        mm=np.convolve(np.pad(m[r],(3,3),'edge'),np.ones(7)/7,'valid')
        out[r]=base+np.clip((mm-base)*keep,-.5,.5)+shift
    for i in range(len(f)):
        if ok[i]: call(pt,"Add point",T[i],440*2**((out[i]+detune/100-69)/12))
    call([pt,man],"Replace pitch tier")
    dt=call("Create DurationTier","d",0,snd.duration)
    for i in range(len(P)-1):
        ra=(P[i+1,1]-P[i,1])/(P[i+1,0]-P[i,0]); ra=float(np.clip(ra,.05,20)); e=1e-4
        call(dt,"Add point",P[i,0]+e,ra); call(dt,"Add point",P[i+1,0]-e,ra)
    call([dt,man],"Replace duration tier")
    y=call(man,"Get resynthesis (overlap-add)").values[0]
    sf.write(name,y,sr); return y
y=render(.03,.06,'v_forte.wav'); print("len",len(y)/sr, "expected",P[-1,1])
render(.09,.40,'v_leve.wav')
render(.03,.06,'v_dl.wav',0,-11); render(.03,.06,'v_dr.wav',0,11); render(.03,.06,'v_oct.wav',-12)
# melody map in new time (chord fitting)
nt=np.interp(T,P[:,0],P[:,1])-LEAD; np.savez('mel.npz',t=nt[ok],n=tgt[ok],on=new,gr=gr)
z,_=sf.read('v_forte.wav'); fz=pm.Sound(z,sr).to_pitch_ac(time_step=H,pitch_floor=75,pitch_ceiling=420).selected_array['frequency']; fz=fz[fz>0]; mz=69+12*np.log2(fz/440)
sc=np.array(sorted(SC)); dd=np.min(abs((mz[:,None]-sc[None]+6)%12-6),1); print("after: median cents off scale",np.median(dd)*100,"p90",np.percentile(dd,90)*100)
for b in range(12):
    k=(nt[ok]>=b*BAR)&(nt[ok]<(b+1)*BAR); n=tgt[ok][k].astype(int); print(b,{int(a):int((n==a).sum()) for a in np.unique(n)})
