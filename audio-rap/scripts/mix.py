import numpy as np, soundfile as sf, sys, json
from pedalboard import *
sr=44100; BPM=98.; B=60/BPM; BAR=4*B; IN=4; mt=np.load('meta.npz'); L=int(mt['L'])
def P(y,*fx): return Pedalboard(list(fx))(np.atleast_2d(y).astype(np.float32),sr)
def st(k):
    y,_=sf.read(f's_{k}.wav',always_2d=True); y=y.T; y=y if len(y)==2 else np.repeat(y,2,0); o=np.zeros((2,L)); n=min(L,y.shape[1]); o[:,:n]=y[:,:n]; return o
def lufs(y): # K-weight approx, gated rms
    z=P(y,HighpassFilter(60),HighShelfFilter(1500,4,.7)); w=int(.4*sr); r=[(z[:,i:i+w]**2).mean()*2 for i in range(0,z.shape[1]-w,w//4)]; r=np.array(r); r=r[r>1e-7]; r=r[r>r.mean()*.1]; return -.691+10*np.log10(r.mean())
def norm(y,t): return y*10**((t-lufs(y))/20)
off=int((IN*BAR-1.0)*sr)
def vx(f):
    y,_=sf.read(f); o=np.zeros(L); n=min(len(y),L-off); o[off:off+n]=y[:n]; return o
duck=np.ones(L); e=np.exp(-np.arange(int(.35*sr))/sr/.09)
for t in mt['kt']: a=int(t*sr); n=min(len(e),L-a); duck[a:a+n]=np.minimum(duck[a:a+n],1-.4*e[:n])
tm=np.arange(L)/sr; bar=(tm/BAR)-IN
def ramp(a,b): return np.clip((bar-a)/.02,0,1)*np.clip((b-bar)/.02,0,1)
def mix(lead,out):
    v=norm(P(vx(lead),HighpassFilter(95),NoiseGate(-46,4,2,120),PeakFilter(280,-2.5,1),PeakFilter(3200,3,.9),HighShelfFilter(7500,5,.7),Compressor(-22,3.5,4,90),Compressor(-14,2.5,15,160)),-17)
    v=np.repeat(v,2,0)
    # de-ess: duck >5.5k when it dominates
    hi=P(v,HighpassFilter(5500)); en=np.convolve((hi[0]**2),np.ones(441)/441,'same')**.5; g=np.minimum(1,.045/(en+1e-9)); v=v-hi*(1-np.maximum(g,.35))
    dl=P(vx('v_dl.wav'),Delay(.016,0,1),HighpassFilter(200),HighShelfFilter(6000,3,.7),Compressor(-26,4,4,90))[0]; dr=P(vx('v_dr.wav'),Delay(.024,0,1),HighpassFilter(200),HighShelfFilter(6000,3,.7),Compressor(-26,4,4,90))[0]
    dbl=norm(np.stack([dl*.95+dr*.1,dr*.95+dl*.1]),-24)*(.45+.55*ramp(5,13))
    oc=np.repeat(norm(P(vx('v_oct.wav'),LowpassFilter(2600),Distortion(6),Compressor(-24,4,4,90)),-28),2,0)*(ramp(8.4,13))
    send=v*.8+dbl*.6
    rv=P(send,HighpassFilter(350),Delay(.03,0,1),Reverb(.78,.45,1,0,1,0),LowpassFilter(8500))*.13
    dly=P(send*(.25+.75*np.maximum(ramp(2,3.6),ramp(3.9,4.4))),HighpassFilter(500),LowpassFilter(4200),Delay(B*.75,.38,1)); sw=dly.copy(); sw[0]=np.roll(dly[0],int(.012*sr)); 
    vox=v+dbl+oc+rv+sw*.17
    # music
    active=np.convolve(np.abs(v[0]),np.ones(4410)/4410,'same'); vd=1-.22*np.clip(active/.06,0,1)
    mus=norm(st('piano'),-22.5)+norm(st('str'),-26)*1.0+norm(st('choir'),-28)+norm(st('cello'),-28)+norm(st('koto'),-25)+norm(st('flute'),-27)
    mus=P(mus,HighpassFilter(60),PeakFilter(2800,-2.5,.8)); mus=mus+P(mus,Reverb(.85,.4,1,0,1,0),HighpassFilter(250))*.16
    dr_=norm(st('kick'),-21)+norm(st('clap'),-23)+norm(st('hat'),-30)*np.array([[.9],[1.1]])+st('fx')*.28
    cl=P(st('clap'),Reverb(.5,.5,1,0,1,0),HighpassFilter(500))*.03
    bs=P(st('bass'),LowpassFilter(3500)); bs=norm(bs,-22)*duck
    m=mus*vd*(.35+.65*duck)+dr_+cl+bs
    y=vox*1.42+m
    y[:,-int(2.2*sr):]*=np.linspace(1,0,int(2.2*sr))**1.5
    y=P(y,HighpassFilter(30),PeakFilter(330,-1.8,.8),HighShelfFilter(4500,3,.6),Compressor(-14,1.6,25,180)); y=norm(y,-14)
    sf.write(out,y.T,sr,subtype='FLOAT'); w=ramp(0,12)>0
    print(out,"LUFS~",round(lufs(y),1),"peak",round(20*np.log10(abs(y).max()),2),"voice/music in verses",round(lufs((vox*1.42)[:,w])-lufs(m[:,w]),1),
      "drop:",round(lufs((vox*1.42)[:,ramp(5,12)>0])-lufs(m[:,ramp(5,12)>0]),1),"dur",round(L/sr,1))
    return m
import concurrent.futures as cf
with cf.ProcessPoolExecutor(2) as ex: a=list(ex.map(mix,['v_forte.wav','v_leve.wav'],['m_forte.wav','m_leve.wav']))
y=norm(P(a[0],HighpassFilter(30),PeakFilter(330,-1.8,.8),HighShelfFilter(4500,3,.6)),-15); y[:,-int(2.2*sr):]*=np.linspace(1,0,int(2.2*sr))**1.5; sf.write('m_base.wav',y.T,sr,subtype='FLOAT')
