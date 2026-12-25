import sys,math,random; sys.dont_write_bytecode=True
sys.path[:0]=['/work/tzdm-vcf/hardware/tzdm-vcf-3u/cad']
import numpy as np, pcbnew
import build as B
T,L,G,spec=B.T,B.L,B.G,B.T.spec
Z=20; W,H=int(41*Z),int(129*Z)
hard=np.zeros((H,W),bool); soft=np.zeros((H,W))
def rect(b,e=0): return max(0,int((b[1]-e)*Z)),min(H,int(math.ceil((b[3]+e)*Z))),max(0,int((b[0]-e)*Z)),min(W,int(math.ceil((b[2]+e)*Z)))
def block(b,e=0,m=hard):
    a,c,x,y=rect(b,e); m[a:c,x:y]=True if m is hard else m[a:c,x:y]+.5
bb=lambda s:(s[1]-s[3]/2,s[2]-s[3]/2,s[1]+s[3]/2,s[2]+s[3]/2) if s[0]=='circle' else s[1:]
nets=spec.nets(); pos=L.positions()
if len(sys.argv)>1:
    for l in open(sys.argv[1]):
        a=l.split()
        if len(a)==4 and a[0][0]!='L': pos[a[0]]=tuple(map(float,a[1:]))
    L.STITCH=[];L.VIAS={}
pos=dict(pos); pl=spec.placed(); P=[]
for r,(x,y,rot) in pos.items():
    fp=pl[r]['footprint']; rear=fp not in spec.FRONT_FP
    for q in G.pads(fp):
        s=bb(G.place(G.pad_shape(q,fp),x,y,rot,rear))
        if rear or fp in spec.THROUGH_FP: block(s,.17); P.append((r,q,(nets.get((r,q)) or '').split('/')[-1],s))
    if fp not in spec.FRONT_FP and fp!=spec.POWER_FP: bodies.append(bb(G.place(G.courtyard(fp),x,y,rot,True))) if 0 else block(bb(G.place(G.courtyard(fp),x,y,rot,True)),-.12)
block(bb(G.place(G.features(spec.POWER_FP)[0]['shape'],*pos['P1'],True)),.15)
(x0,x1),(y0,y1)=L.BOARD_X,L.BOARD_Y
m=np.ones_like(hard); a,c,x,y=rect((x0+.4,y0+.4,x1-.4,y1-.4)); m[a:c,x:y]=False; hard|=m
for x,y in L.STITCH: block((x-.3,y-.3,x+.3,y+.3),0,soft)
for n,v in L.VIAS.items():
    for x,y in v: block((x-.3,y-.3,x+.3,y+.3),0,soft)
def size(t,h=1.0,th=.15):
    b=pcbnew.BOARD(); T.text(b,t,0,0,size=h,thickness=th); q=list(b.GetDrawings())[0].GetBoundingBox(); return q.GetWidth()/1e6,h+th
labels=[] # name,text,targets rect list, max distance, size
for r,(n,*_) in (spec.JACKS|spec.POTS).items(): labels.append((r,n,[('p',*L.FRONT[r][:2])],20 if r in ('RV1','RV2','RV3') else 8,1.0))
def padof(r,q): return next(s for a,b,n,s in P if (a,b)==(r,q))
labels.append(('SCALE','SCALE',[('p',*pos['RV7'][:2])],8,1.0)); labels.append(('CW','CW +',[('p',*pos['RV7'][:2])],8,1.0))
PT=next(r for r,p in pl.items() if p['MPN'].startswith('TFPT')); labels.append(('PTC','PTC',[('p',*pos[PT][:2])],6,1.0))
labels.append(('ARROW','PANEL',[('p',20.15,10)],14,1.0))
for n in ('VCC','VEE','+5V','-5V','GND','VCF','VCR','VCG','D'):
    labels.append(('T'+n,n,[('r',s,n) for a,b,m,s in P if m==n and a[0] not in ('JPSF' if n=='VCG' else 'JPSFU') and a[:2]!='RV'],2.6,1.0))
labels.append(('NAME',f'{L.VARIANT} {L.REVISION}',[('p',20,60)],60,1.0))
def integral(a): return np.pad(a.astype(float).cumsum(0).cumsum(1),((1,0),(1,0)))
cands={}; silkr=[]
def near(a,b,c,d):
    if b<c: return b,c
    if d<a: return a,d
    m=(max(a,c)+min(b,d))/2; return m,m
for f in B.draw_board().GetFootprints():
    for g in f.GraphicalItems():
        if g.GetLayer()==pcbnew.B_SilkS:
            q=g.GetBoundingBox(); w=[(v/1e6-100) for v in (q.GetLeft(),q.GetTop(),q.GetRight(),q.GetBottom())]
            if g.GetClass()=='PCB_SHAPE' and g.GetShape()==pcbnew.SHAPE_T_CIRCLE and w[2]-w[0]>3: continue
            block(w,.16); silkr.append(w)
block((9.4,108.2,30.4,109.9))
I=integral(hard); S=integral(soft); pads=[(n,s) for _,_,n,s in P]
def rd(b,s): return math.hypot(max(b[0]-s[2],s[0]-b[2],0),max(b[1]-s[3],s[1]-b[3],0))
for key,t,tg,far,h in labels:
    w0,h0=size(t,h,.15 if h==1 else .18)
    if key=='ARROW': w0,h0=4.9,5.0
    c=[]
    for ang in (0,90):
        w,hh=(w0,h0) if ang==0 or key=='ARROW' else (h0,w0)
        if key=='ARROW' and ang: continue
        a,b=int(math.ceil((w+.04)*Z)),int(math.ceil((hh+.04)*Z))
        F=lambda A:A[b:,a:]-A[:-b,a:]-A[b:,:-a]+A[:-b,:-a]
        f=F(I)==0; sv=F(S)/Z/Z; ys,xs=np.nonzero(f)
        for y,x in zip(ys,xs):
            if (x%3 or y%3) and tg[0][0]=='p': continue
            X,Y=(x+a/2)/Z,(y+b/2)/Z; bx=(X-w/2,Y-hh/2,X+w/2,Y+hh/2); best=None
            for q in tg:
                if q[0]=='p': d=math.hypot(X-q[1],Y-q[2]); 
                else: d=rd(bx,q[1])
                if d<=far and (best is None or d<best):
                    if q[0]=='r' and len(q)==3:
                        if d<.9: continue
                        o=q[1]; ax,ox=near(bx[0]+.1,bx[2]-.1,o[0]+.05,o[2]-.05); ay,oy=near(bx[1]+.1,bx[3]-.1,o[1]+.05,o[3]-.05)
                        if any(rd((ax+(ox-ax)*k/12,ay+(oy-ay)*k/12)*2,s)<.24 for k in range(4,10) for s in silkr if rd(bx,s)<2.5): continue
                        if any(s!=o and any(rd((ax+(ox-ax)*k/6,ay+(oy-ay)*k/6)*2,s)<.3 for k in range(7)) for n,s in pads if rd(bx,s)<2.5): continue
                    best=d
            if best is not None: c.append((best*(3 if tg[0][0]=='r' else 3 if key in('SCALE','PTC') or key[:2]=='CW' else 1)+sv[y,x]*4+(.4 if ang else 0),round(X,2),round(Y,2),ang,bx))
    c.sort(key=lambda q:q[0]); cands[key]=c; print(key,t,round(w0,1),len(c)) if len(c)<20 else 0
hit=lambda a,b:a[0]<b[2]+.25 and b[0]<a[2]+.25 and a[1]<b[3]+.25 and b[1]<a[3]+.25
best=None; R=random.Random(1)
order0=sorted(cands,key=lambda k:len(cands[k]))
print({k:len(cands[k]) for k in order0}); print(cands['TVCG'][:5]); print({r:p for r,p in pos.items() if (r,'1') in nets and 'VCG' in (nets.get((r,'1')) or '',nets.get((r,'2')) or '')})
for trial in range(400):
    o=order0[:] 
    if trial: 
        for _ in range(R.randint(1,12)): i,j=R.randrange(len(o)),R.randrange(len(o)); o[i],o[j]=o[j],o[i]
    got={};tot=0
    for k in o:
        for c in cands[k]:
            if not any(hit(c[4],g[4]) for g in got.values()): got[k]=c;tot+=c[0];break
        else: tot+=1000
    if best is None or tot<best[0]: best=(tot,got)
print('ARROW',best[1].get('ARROW')); print(best[0],[k for k in cands if k not in best[1]])
tx={l[0]:l[1] for l in labels}; tg={l[0]:l[2] for l in labels}
print('LABELS = [')
for k in cands:
    c=best[1][k]
    if k[0]!='T' and k not in('ARROW',): print(f"    ('{tx[k]}', {c[1]:g}, {c[2]:g}, {c[3]}),")
print(']\nTEST_POINTS = {')
for k in cands:
    if k[0]=='T':
        c=best[1][k]; bx=c[4]; o=min((q[1] for q in tg[k]),key=lambda s:rd(bx,s))
        ax,ox=near(bx[0]+.1,bx[2]-.1,o[0]+.05,o[2]-.05); ay,oy=near(bx[1]+.1,bx[3]-.1,o[1]+.05,o[3]-.05)
        D=math.hypot(ox-ax,oy-ay); u,v=(ox-ax)/D,(oy-ay)/D
        p=(ax+u*.38,ay+v*.38); q=(ox-u*.36,oy-v*.36); print(f"    '{tx[k]}': ({c[1]:g}, {c[2]:g}, {c[3]}, ({p[0]:.2f}, {p[1]:.2f}), ({q[0]:.2f}, {q[1]:.2f})),  # {D:.2f}")
print('}')
