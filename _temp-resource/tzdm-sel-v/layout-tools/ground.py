# adds stitching vias: first to join islands, then an even spread. usage: ground.py placement route.json
import sys,json,math; sys.dont_write_bytecode=True
sys.argv=sys.argv
C='/work/tzdm-vcf/hardware/tzdm-vcf-3u/cad'; sys.path[:0]=[C,'/tmp/w/vcf','/work/tzdm-vcf/hardware/tzdm-vcf-3u/test']
import numpy as np
from PIL import Image,ImageDraw
import tolay
P=tolay.load(sys.argv[1]); T,V,bad=json.load(open(sys.argv[2])); P={r:p for r,p in P.items() if r not in tolay.FIXED}
tolay.ST[:]=[tuple(x) for x in json.load(open(sys.argv[3]))] if len(sys.argv)>3 else []
import importlib,pcbnew
import build as B, copper
Z=20; WW,HH=41*Z,129*Z
def erode(m,r):
    k=int(round(r*Z)); out=m.copy()
    for a in range(-k,k+1):
        for b in range(-k,k+1):
            if a*a+b*b<=k*k and (a*a+b*b>(k-1.5)**2): out&=np.roll(np.roll(m,a,0),b,1)
    return out
def cycle():
    tolay.write(P,T,V); importlib.reload(B.L); board=B.draw_board(); B.write(board); b=pcbnew.LoadBoard(str(B.PCB))
    lab=[];polys=[]
    for l in (pcbnew.F_Cu,pcbnew.B_Cu):
        im=Image.new('I',(WW,HH),0); d=ImageDraw.Draw(im)
        for z in b.Zones():
            if z.IsOnLayer(l):
                p=z.GetFilledPolysList(l)
                for i in range(p.OutlineCount()):
                    o=p.Outline(i); pts=[((o.CPoint(j).x/1e6-100)*Z,(o.CPoint(j).y/1e6-100)*Z) for j in range(o.PointCount())]
                    polys.append((l,i)); d.polygon(pts,fill=len(polys))
        lab.append(np.array(im))
    n=len(polys); par=list(range(n+1))
    def root(i):
        while par[i]!=i: i=par[i]
        return i
    items=[]
    for t in b.GetTracks():
        if t.GetNetname()=='GND': items.append(t)
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if p.GetNetname()=='GND': items.append(p)
    # clusters through copper contact
    m=len(items); par+=[n+1+i for i in range(m)]
    sh=[{l:t.GetEffectiveShape(l) for l in (pcbnew.F_Cu,pcbnew.B_Cu) if t.IsOnLayer(l)} for t in items]
    ps=[];
    for (l,i) in polys:
        z=[z for z in b.Zones() if z.IsOnLayer(l)][0]; ps.append((l,pcbnew.SHAPE_POLY_SET(z.GetFilledPolysList(l).Outline(i))))
    for a in range(m):
        for q,(l,s) in enumerate(ps):
            if l in sh[a] and sh[a][l].Collide(s,0): par[root(n+1+a)]=root(q+1)
        for c in range(a):
            if root(n+1+a)!=root(n+1+c) and any(sh[a][l].Collide(sh[c][l],0) for l in sh[a].keys()&sh[c].keys()): par[root(n+1+a)]=root(n+1+c)
    size={}
    for i in range(1,n+1): size[root(i)]=size.get(root(i),0)+(lab[polys[i-1][0]!=pcbnew.F_Cu]==i).sum()
    main=max(size,key=size.get); left=[]
    for i in range(n+1+m):
        if i and root(i)!=main: left.append(root(i))
    rt=np.array([0]+[root(i) for i in range(1,n+1)])
    ok=erode(lab[0]>0,.33)&erode(lab[1]>0,.33)
    for t in b.GetTracks():
        if t.GetNetname()!='GND' and t.GetLayer()==pcbnew.In1_Cu:
            q=t.GetWidth()/2e6+.3+.21; ax,ay,bx,by=[v/1e6-100 for v in (t.GetStart().x,t.GetStart().y,t.GetEnd().x,t.GetEnd().y)]
            im=Image.new('1',(WW,HH),0); d=ImageDraw.Draw(im); d.line([(ax*Z,ay*Z),(bx*Z,by*Z)],fill=1,width=int(2*q*Z)+2)
            for u,v in((ax,ay),(bx,by)): d.ellipse([(u-q)*Z-1,(v-q)*Z-1,(u+q)*Z+1,(v+q)*Z+1],fill=1)
            ok&=~np.array(im)
    cl=[rt[lab[0]],rt[lab[1]]]
    vv=[(x,y) for k,x,y in V if k=='GND']+list(tolay.ST)
    pads=[p for p in items if p.GetClass()=='PAD']
    pp=[((p.GetPosition().x/1e6-100),(p.GetPosition().y/1e6-100)) for p in pads if p.GetAttribute()==pcbnew.PAD_ATTRIB_PTH]
    # keep off SMD pads
    for p in pads:
        if p.GetAttribute()!=pcbnew.PAD_ATTRIB_PTH:
            bb=p.GetBoundingBox(); x0,y0,x1,y1=[(v/1e6-100) for v in (bb.GetLeft(),bb.GetTop(),bb.GetRight(),bb.GetBottom())]; ok[max(0,int((y0-.38)*Z)):int((y1+.38)*Z)+1,max(0,int((x0-.38)*Z)):int((x1+.38)*Z)+1]=False
    return b,cl,ok,main,sorted(set(left)),vv,pp,items,[root(n+1+i) for i in range(m)],size
def far(x,y,vv,pp,d): return all(math.hypot(x-a,y-b)>=d for a,b in vv) and all(math.hypot(x-a,y-b)>=1.5 for a,b in pp)
for it in range(5):
    b,cl,ok,main,left,vv,pp,items,ir,size=cycle()
    print('round',it,'separate',len(left),[ (round(size.get(k,0)/Z/Z,1)) for k in left])
    add=0; joined=set()
    for k in left:
        if k in joined: continue
        c=ok&(((cl[0]==k)&(cl[1]!=k))|((cl[1]==k)&(cl[0]!=k))); ys,xs=np.nonzero(c)
        best=None
        for y,x in zip(ys,xs):
            if x%2 or y%2: continue
            o=cl[1][y,x] if cl[0][y,x]==k else cl[0][y,x]
            if o in joined: continue
            if far(x/Z,y/Z,vv,pp,.8) and (best is None or (o==main)>best[0]): best=(o==main,x/Z,y/Z,o)
            if best and best[0]: break
        if best: tolay.ST.append((round(best[1],2),round(best[2],2))); vv.append(tolay.ST[-1]); add+=1; joined.add(k)
        else:
            for t,r in zip(items,ir):
                if r==k: q=t.GetPosition(); print('   stuck',t.GetClass(),t.GetParentFootprint().GetReference()+'.'+t.GetNumber() if t.GetClass()=='PAD' else '',round(q.x/1e6-100,2),round(q.y/1e6-100,2))
    if not add: break
ys,xs=np.nonzero(ok); n0=len(tolay.ST)
for y,x in zip(ys,xs):
    if x%4==0 and y%4==0 and far(x/Z,y/Z,vv,pp,2.6): tolay.ST.append((round(x/Z,2),round(y/Z,2))); vv.append(tolay.ST[-1])
print('joins',n0,'all',len(tolay.ST)); tolay.write(P,T,V)
