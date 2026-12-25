import sys,math
sys.dont_write_bytecode=True
B='/work/tzdm-vcf/hardware/'
sys.path[:0]=[B+'tzdm-vcf-3u/cad',B+'shared/gen']
import layout as L, model_geometry as G, spec
N=spec.nets(); pl=spec.placed()
FIXED={'P1': (L.HEADER_X - 5.08, L.HEADER_Y - 1.27, 270)}
rear=lambda r: pl[r]['footprint'] not in spec.FRONT_FP
def centre(s): return (s[1],s[2]) if s[0]=='circle' else ((s[1]+s[3])/2,(s[2]+s[4])/2)
def bbox(s): return (s[1]-s[3]/2,s[2]-s[3]/2,s[1]+s[3]/2,s[2]+s[3]/2) if s[0]=='circle' else s[1:]
sh=lambda n: n.split('/')[-1] if n else None
DECAP=[]
for r,p in pl.items():
    role=p['Role'].split()
    if role[-1]=='decoupling':
        u,net=role[:2]
        DECAP.append((u,next(q for (a,q),n in N.items() if a==u and n==net),r,next(q for (a,q),n in N.items() if a==r and n==net)))
SENS={'MBP':18,'MLP':15,'IBP':10,'ILP':10,'SD':22,'MOUT':22,'SH':10,'SF':30,'SR':45,'SG':22,'PTC_A':6}
