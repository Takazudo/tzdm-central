import sys,subprocess,json,os
sys.path.insert(0,'/tmp/w/vcf')
from common import *
def load(fn):
    P={}
    for l in open(fn):
        a=l.split()
        if len(a)==4 and a[0][0]!='L': P[a[0]]=(float(a[1]),float(a[2]),float(a[3]))
    return P
RAILS={'VCC','VEE','+5V','-5V'}|{sh(n) for (r,p),n in N.items() if r in('D1','D2','F1','F2','P1')}-{'GND'}
NOISY=set()
FC=float(os.environ.get('FC','1.25'))
def route(P,NL,iters=60,exe='/tmp/w/vcf/r',quiet=()):
    pos={**L.FRONT,'P1':FIXED['P1'],**P}
    names=sorted({sh(n) for n in N.values() if n}); ni={n:i for i,n in enumerate(names)}; k=1000
    allm=(1<<NL)-1; back=1<<(NL-1); shapes=[]; pins={}
    for r,(x,y,rot) in pos.items():
        fp=pl[r]['footprint']; tht=fp in spec.THROUGH_FP
        for q in G.pads(fp):
            n=sh(N.get((r,q)))
            if n is None: k+=1
            s=G.place(G.pad_shape(q,fp),x,y,rot,rear(r)); m=allm if tht else (1 if not rear(r) else back)
            shapes.append((ni[n] if n else k,m,1,s[1],s[2],s[3],0,0) if s[0]=='circle' else (ni[n] if n else k,m,0,*s[1:],int(not tht)))
            if n: pins.setdefault(n,[]).append((len(shapes)-1,tht))
    nets=[]
    for n,ps in pins.items():
        lc=[1.0]*NL
        if n=='GND':
            for i,(s,t) in enumerate(ps):
                if not t: nets.append(('GND',ni[n],.3 if False else .2,[s],1,0,lc))
            continue
        w=.4 if n in RAILS else .3 if n in SENS else .2
        if NL==2: lc=[FC,1.0]
        if NL==3: lc=[1.2,.6 if n in('VCC','VEE','+5V') else 1.6,1.0]
        
        nets.append((n,ni[n],w,[s for s,_ in ps],0,int(n in NOISY),lc))
    X=[*L.BOARD_X,*L.BOARD_Y]
    o=[f'{X[0]} {X[2]} {X[1]} {X[3]} {NL}',str(len(shapes))]+[' '.join(map(str,s)) for s in shapes]+[str(len(nets))]
    for n,i,w,ps,st,no,lc in nets: o.append(f'{n} {i} {w} {len(ps)} {st} {no} '+' '.join(map(str,lc))+' '+' '.join(map(str,ps)))
    q=[]
    for (r,p),n in N.items():
        if 0:
            b=bbox(G.place(G.pad_shape(p,pl[r]['footprint']),*pos[r],True)); q.append((b[0]-1,b[1]-1,b[2]+1,b[3]+1,3))
    for r,(x,y,rot) in pos.items():
        fp=pl[r]['footprint']
        for p in G.pads(fp):
            if N.get((r,p))=='GND':
                b=bbox(G.place(G.pad_shape(p,fp),x,y,rot,rear(r))); e=.75 if fp in spec.THROUGH_FP else .45; q.append((b[0]-e,b[1]-e,b[2]+e,b[3]+e,-1.2))
    o.append(str(len(q)));o+=[' '.join(map(str,a)) for a in q]
    r=subprocess.run([exe,str(iters)],input='\n'.join(o)+'\n',capture_output=True,text=True)
    T,V,bad=[],[],[]
    for l in r.stdout.splitlines():
        a=l.split()
        if a[0]=='T': v=list(map(float,a[4:])); T.append((a[1],int(a[2]),float(a[3]),list(zip(v[::2],v[1::2]))))
        elif a[0]=='V': V.append((a[1],float(a[2]),float(a[3])))
        else: bad.append(l)
    return [(n,l,.2 if n in SENS else w,p) for n,l,w,p in T],V,bad,r.stderr
if __name__=='__main__':
    P=load(sys.argv[1]); T,V,bad,e=route(P,int(sys.argv[2]),int(sys.argv[3])); print(e.strip()); print(len(bad),bad[:40]); print('vias',len(V),'len',round(sum(math.dist(a,b) for *_,p in T for a,b in zip(p,p[1:]))))
    json.dump([T,V,bad],open(sys.argv[4],'w'))
