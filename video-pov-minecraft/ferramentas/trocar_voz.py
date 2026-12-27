"""Troca a voz de um personagem num vídeo pronto: encaixa cada frase nova no tempo da antiga (usado na guarda, voz Graziella). Os caminhos são os daquela troca."""
import json,re,subprocess,sys
import numpy as np
sys.path.insert(0,'ferramentas'); from estudio import ler,SR,pontas
S='/tmp/claude-0/s/818739045043/scratchpad/vz/'; A=json.load(open('cenas/guarda/vozes/g.json')); B=json.load(open(S+'nova.json')); print([a[0] for a in A]==[b[0] for b in B])
fonte=open('ferramentas/guarda.py').read(); linhas=[(float(a),float(b)) for a,b in re.findall(r"'g', ([\d.]+), ([\d.]+)\)",fonte)]; print(len(linhas))
novo=ler(S+'nova.mp3'); out=np.zeros(int(46*SR),np.float32); g=[]; ini=0
for i,w in enumerate(A):
    fim=w[0][-1] in '.!?,' or i==len(A)-1
    if fim: g.append((ini,i)); ini=i+1
def fala_real(x):       # tira o silêncio das pontas
    e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same')); k=np.where(e>.012)[0]; return (max(0,k[0]-600),min(len(x),k[-1]+900)) if len(k) else (0,len(x))
old=ler(S+'g_antiga.mp3'); rel=[]
for n,(a,b) in enumerate(g):
    lim=lambda W,k: (max(0,W[a][1]-.06), W[b][2]+.12 if b==len(W)-1 else min(W[b][2]+.12,W[b+1][1]-.02))
    oa,ob=lim(A,0); na,nb=lim(B,0); xo=old[int(oa*SR):int(ob*SR)]; xn=novo[int(na*SR):int(nb*SR)]; p,q=fala_real(xo); r,s=fala_real(xn); xn=xn[r:s]; alvo=(q-p)/SR; t=float(np.clip(len(xn)/SR/alvo,.82,1.28))
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'rubberband=tempo={t:.4f}:pitchq=quality:transients=smooth','-f','f32le','-ac','1','-ar',str(SR),'-'],input=xn.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).copy()
    i0=int(oa*SR)+p
    if n+1<len(g):                       # não pode entrar na frase seguinte
        prox=int(A[g[n+1][0]][1]*SR)-300; sobra=i0+len(y)-prox
        if sobra>0: i0-=min(sobra,int(.15*SR)); y=y[:max(2000,prox-i0)]
    y=pontas(y,.02); m=min(len(y),len(out)-i0); out[i0:i0+m]+=y[:m]; rel.append((A[a][0],round(t,2),round(len(y)/SR-alvo,2)))
print(rel); out*=.9/np.abs(out).max(); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k','cenas/guarda/vozes/g.mp3'],input=out.tobytes(),check=True)
