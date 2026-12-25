from common import *
P={a[0]:tuple(map(float,a[1:])) for a in (l.split() for l in open(sys.argv[1])) if len(a)==4}
P['P1']=FIXED['P1']
pad=lambda r,q: G.place(G.pad_shape(q,pl[r]['footprint']),*P[r],True)
for u,q,c,cq in DECAP:
    d=math.dist(centre(pad(u,q)),centre(pad(c,cq)))
    if d>2.8: print(u,q,c,round(d,2))
P={k:v for k,v in P.items() if k[0]!='L'}
box={r:G.place(G.courtyard(pl[r]['footprint']),*P[r],True) for r in P if r!='P1'}
rs=list(box)
hdr=G.place(G.features(spec.POWER_FP)[0]['shape'],*P['P1'],True)
for i,a in enumerate(rs):
    for b in rs[:i]:
        c=G.clearance(box[a],box[b])
        if c<0.02: print('OVER',a,b,round(c,3))
    if G.clearance(box[a],hdr)<.35: print('HDR',a)
    for r,(x,y,rot) in {**L.FRONT,'P1':P['P1']}.items():
        fp=pl[r]['footprint']
        
        for q in G.pads(fp):
            c=G.clearance(box[a],G.place(G.pad_shape(q,fp),x,y,rot,rear(r)))
            if c<.35: print('PAD',a,r,q,round(c,3))
    b=box[a]; m=min(b[1]-L.BOARD_X[0],L.BOARD_X[1]-b[3],b[2]-L.BOARD_Y[0],L.BOARD_Y[1]-b[4])
    if m<.1: print('EDGE',a,m)
