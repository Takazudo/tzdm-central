import json,re,sys
sys.path.insert(0,'/tmp/w/vcf')
from drive import *
def write(P,T,V,NL=2,path=B+'tzdm-vcf-3u/cad/layout.py'):
    s=open(path).read(); a=s.index('PARTS = {')
    b=s.index('\ndef positions()') if 'def positions()' in s else len(s)
    head=s[:a]
    g=lambda v:'%g'%round(v,3)
    sheets={}
    for name,p in spec.parts(spec.BOARD): sheets.setdefault(p.ref,name)
    out=['PARTS = {']
    title={'power':'Power entry and references','core':'Input, filter and its outputs','resonance':'RES and the limiter','frequency':'FREQ control','gain':'GAIN and OUT','lamps':'Lamp drivers'}
    allP={**{r:FIXED[r] for r in FIXED},**P}
    for sn in title:
        out.append(f'    # {title[sn]}'); line='   '
        for r in sorted((r for r in allP if sheets[r]==sn),key=lambda r:(r[0]!='P',re.match('[A-Z]+',r)[0],int(re.search(r'\d+',r)[0]))):
            x,y,ro=allP[r]; t=f" '{r}': ({g(x)}, {g(y)}, {g(ro)}),"
            if len(line+t)>128: out.append(line); line='   '
            line+=t
        out.append(line)
    out+=['}','','','def positions() -> dict[str, tuple[float, float, float]]:','    return FRONT | PARTS','','',
      'SIGNAL, WIDE, POWER = 0.2, 0.4, 0.8','','# (net, layer, width, points)','TRACKS = [']
    lay={0:'F',NL-1:'B'} | ({1:'IN1'} if NL==3 else {})
    wn={.2:'SIGNAL',.4:'WIDE',.8:'POWER'}
    for n,l,w,p in sorted(T,key=lambda t:(t[0]=='GND',t[0],)):
        q=[]
        for a in p:
            if not q or tuple(a)!=tuple(q[-1]): q.append(tuple(a))
        if len(q)<2: continue
        out.append(f"    ('{n}', {lay[l]}, {wn[w]}, [{', '.join(f'({g(a)}, {g(b)})' for a,b in q)}]),")
    out+=[']','','VIAS = {']
    vs={}
    for n,x,y in V: vs.setdefault(n,[]).append(f'({g(x)}, {g(y)})')
    for n in sorted(vs):
        line=f"    '{n}': ["; first=True
        for t in vs[n]:
            if len(line+t)>124: out.append(line.rstrip()); line='        '
            line+=t+', '
        out.append(line.rstrip(', ')+'],')
    out+=['}','','# Extra ground vias, (x, y).','STITCH = [',*STITCHES(),']','','POUR_INSET = 0.4','','',
    'def copper():','    """(tracks, vias) of the whole board. Tracks: (net, layer, width, points). Vias: (net, x, y)."""',
    "    full = {net.split('/')[-1]: net for net in spec.nets().values() if net}",
    '    return ([(full[n], layer, width, points) for n, layer, width, points in TRACKS],',
    '            [(full[n], x, y) for n, points in VIAS.items() for x, y in points] + [(GND, x, y) for x, y in STITCH])','']
    open(path,'w').write(head+'\n'.join(out))
ST=[]
def STITCHES():
    o=[];line='   '
    for a,b in ST:
        t=f' ({a:g}, {b:g}),'
        if len(line+t)>124: o.append(line); line='   '
        line+=t
    return o+([line] if ST else [])
def stitch(P,T,V,step=.4,apart=3.6,near=2.2,NL=2):
    pos={**L.FRONT,'P1':FIXED['P1'],**{r:FIXED[r] for r in FIXED},**P}; obs=[];cy=[]
    for r,(x,y,rot) in pos.items():
        fp=pl[r]['footprint']
        for q in G.pads(fp): obs.append((sh(N.get((r,q))),G.place(G.pad_shape(q,fp),x,y,rot,rear(r)),fp in spec.THROUGH_FP))
    segs=[(n,a,b,w) for n,l,w,p in T for a,b in zip(p,p[1:])]
    pts=[]
    y=10.0
    def ok(x,y):
        for n,s,t in obs:
            if G.clearance(s,('circle',x,y,.6))<(.22 if n!='GND' else (.15 if t else .1)): return 0
        for n,a,b in V:
            if math.hypot(x-a,y-b)<(.82 if n!='GND' else near): return 0
        for n,a,b,w in segs:
            vx,vy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((x-a[0])*vx+(y-a[1])*vy)/((vx*vx+vy*vy) or 1)))
            if n!='GND' and math.hypot(x-a[0]-t*vx,y-a[1]-t*vy)<w/2+.3+.22: return 0
        return 1
    while y<118.6:
        x=1.0
        while x<39.3:
            if all(math.hypot(x-a,y-b)>=apart for a,b in pts) and ok(x,y): pts.append((round(x,2),round(y,2)))
            x+=step
        y+=step
    return pts
if __name__=='__main__':
    P=load(sys.argv[1]); T,V,bad=json.load(open(sys.argv[2])); NL=int(sys.argv[3])
    P={r:p for r,p in P.items() if r not in FIXED}
    ST[:]=stitch(P,T,V); print('stitch',len(ST)); write(P,T,V,NL)
