import sys,json,math
sys.argv=[sys.argv[0]]+sys.argv[1:]
sys.path.insert(0,'/tmp/w/rt')
from drive import *
LOUD=NOISY|{'LP','BP','HP','D'}
S=('MBP','MLP','IBP','ILP','SR','SG','SD','MOUT','SF','PTC_A','FSUM','AUDIOR','AUDIOG','REFR','REFG','SH','PH','VCF','VCF_FB')
def sg(s,t):
    (a,b,w),(c,e,v)=s,t
    side=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    if side(a,b,c)*side(a,b,e)<0 and side(c,e,a)*side(c,e,b)<0: return -1
    def pt(p,q,r):
        dx,dy=r[0]-q[0],r[1]-q[1];k=((p[0]-q[0])*dx+(p[1]-q[1])*dy)/((dx*dx+dy*dy) or 1);k=min(1,max(0,k));return math.hypot(p[0]-q[0]-k*dx,p[1]-q[1]-k*dy)
    return min(pt(a,c,e),pt(b,c,e),pt(c,a,b),pt(e,a,b))-(w+v)/2
for f in sys.argv[1:]:
    T,V,b=json.load(open(f)); seg={}
    for n,l,w,p in T:
        for a,c in zip(p,p[1:]): seg.setdefault(n,[]).append((l,(a,c,w)))
    print(f)
    for n in S:
        ln=sum(math.dist(s[0],s[1]) for _,s in seg.get(n,[])); near={}
        for l,s in seg.get(n,[]):
            for m in LOUD:
                if m==n: continue
                for l2,t in seg.get(m,[]):
                    if l2==l:
                        g=sg(s,t)
                        if g<.6: near[m]=min(near.get(m,9),round(g,2))
        print(' ',n,round(ln,1),'vias',sum(v[0]==n for v in V),near)
