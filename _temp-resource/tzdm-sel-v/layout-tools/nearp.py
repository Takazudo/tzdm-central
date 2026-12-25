import sys,math; sys.path.insert(0,'/tmp/w/vcf')
from drive import *
import importlib
r,q,R=sys.argv[1],sys.argv[2],float(sys.argv[3])
pos={**L.FRONT,**L.PARTS}
c=bbox(G.place(G.pad_shape(q,pl[r]['footprint']),*pos[r],rear(r))); print('pad',[round(v,2) for v in c]); cx,cy=(c[0]+c[2])/2,(c[1]+c[3])/2
for a in pl:
    for p in G.pads(pl[a]['footprint']):
        b=bbox(G.place(G.pad_shape(p,pl[a]['footprint']),*pos[a],rear(a)))
        if max(b[0]-cx,cx-b[2],b[1]-cy,cy-b[3])<R: print(a,p,sh(N.get((a,p))),[round(v,2) for v in b])
for n,l,w,p in L.TRACKS:
    for a,b in zip(p,p[1:]):
        if min(abs(a[0]-cx)+abs(a[1]-cy),abs(b[0]-cx)+abs(b[1]-cy),abs((a[0]+b[0])/2-cx)+abs((a[1]+b[1])/2-cy))<R*1.6: print(n,l,w,a,b)
for n,v in L.VIAS.items():
    for a in v:
        if math.dist(a,(cx,cy))<R: print('via',n,a)
