import json,sys,numpy as np
# mergulho: sai do lugar e volta quase ao mesmo ponto em menos de ~0,6 s
q=json.load(open(f'{sys.argv[1]}/cena.json'))['quadros']
def acha(x,lim,nome):
    x=np.array(x,float); x[np.isnan(x)]=0; r=[]
    for i in range(len(x)):
        for w in (6,9):
            if i<w or i+w>=len(x): continue
            a,b,c=x[i-w],x[i],x[i+w]; d=min(abs(b-a),abs(b-c))
            if (b-a)*(b-c)>0 and d>lim: r.append((i,round(float(d),2))); break
    g=[]
    for i,d in r:
        if g and i-g[-1][1]<8: g[-1][1]=i; g[-1][2]=max(g[-1][2],d)
        else: g.append([i,i,d])
    print(nome,[f'{a/30:.1f}s:{d}' for a,b,d in g])
for n in q[0]['atores']:
    A=[f['atores'].get(n) for f in q]
    if not A[400] or 'cabeca' not in A[400]: continue
    acha([a['p'][1]*100 if a and a['p'][1]>-90 else 0 for a in A],4,n+' altura cm'); acha([a['cabeca'][0] if a else 0 for a in A],4,n+' cabeca graus'); acha([(a.get('tomba') or [0])[0] if a else 0 for a in A],3,n+' corpo')
acha([f['cam'][1]*100 for f in q],5,'camera altura'); acha([f['cam'][4] for f in q],4,'camera olhar')
