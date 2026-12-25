'''Trial placement and panel sketch of tzdm-sel-v, 3U 8HP. Outlines only, no tracks. A hint, not evidence.

    python3 sketch.py <folder panels/ of a tzdm-central checkout>

a8() is the accepted layout. The labels of the toggle are added by hand here.'''
import sys; sys.path.insert(0,sys.argv[1])
import panel_art as A
from shapely.geometry import box
Y=dict(slider=32.15)
def slider(r,x,n): return A.Part(r,'window',x,32.15,n,window=(3.0,38.0,1.5),dy=21.1,size=2.3)
def ch(X,pots,yi,yo,sz=2.1,yp=61.2):
  P=[]
  for i,x in enumerate(X):
    k=i+1; P.append(slider(f'RV{k}',x,f'V{k}'))
    if pots: P.append(A.Part(f'RV{k+3}','trimmer',x,yp,'ATTEN',7.0,bipolar=True,size=1.9))
    P+=[A.Part(f'J{k}','in',x,yi,f'IN {k}',size=sz),A.Part(f'J{k+3}','out',x,yo,f'OUT {k}',size=sz)]
  return P
def ext(t,j,r,m,sz=2.1):
  return [A.Part('SW1','toggle',*t,bore=5.8,size=1.8),A.Part('J8','in',*j,'OFFSET',size=sz),A.Part('RV7','trimmer',*r,'ATTEN',7.0,bipolar=True,size=1.9),A.Part('J7','out',*m,'MAIN',size=sz)]
def a8():
  Y5=113.1
  P=ch((7.0,20.15,33.3),1,75.95,89.65,2.0,60.6)+ext((33.3,100.75),(7.0,Y5),(20.15,111.1),(33.3,Y5),2.0)
  for q in P:
    if q.ref in('RV1','RV2','RV3'): q.y=32.1
  return A.Panel('sel-v',40.3,128.5,P,[[f'RV{k}',f'RV{k+3}',f'J{k}',f'J{k+3}'] for k in(1,2,3)]+[['J4',(7.0,100.75),'SW1'],['J5',(20.15,100.75)],['J6','SW1'],['SW1','J7'],['J8','RV7','J7']])
orig=A.labels
def labels(p):
  o=orig(p); s=p['SW1']
  return o+[(s,s.x-5.0,s.y-3.9,'1',2.0),(s,s.x,s.y-5.35,'2',2.0),(s,s.x+5.0,s.y-3.9,'3',2.0)]
A.labels=labels
def hw(p):
  o=[]
  for q in p.parts:
    x,y=q.x,q.y
    if q.kind in('in','out'):
      c='#be222c' if q.kind=='out' else '#2a2b2f'
      o.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#c4c6c8"/><circle cx="{x}" cy="{y}" r="4" fill="{c}" stroke="#0008" stroke-width=".2"/><circle cx="{x}" cy="{y}" r="2.9" fill="#9a9ca0"/><circle cx="{x}" cy="{y}" r="1.8" fill="#050505"/>')
    if q.kind=='trimmer': o.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#050505"/><circle cx="{x}" cy="{y}" r="3" fill="#2d2e32"/><path d="M{x} {y-2.8}V{y-.3}" stroke="#eee" stroke-width=".55"/>')
    if q.kind=='toggle': o.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#aeb1b5"/><circle cx="{x}" cy="{y}" r="2.4" fill="#808388"/><path d="M{x} {y}H{x-4.2}" stroke="#e8eaec" stroke-width="2.4" stroke-linecap="round"/>')
    if q.window:
      t={'RV1':8,'RV2':0,'RV3':-11}[q.ref]; o.append(f'<rect x="{x-1.5}" y="{y-19}" width="3" height="38" rx="1.5" fill="#050505"/><rect x="{x-1.1}" y="{y+t-3.3}" width="2.2" height="6.6" rx=".5" fill="#ff4d3f"/>')
  for x,y,l,d in A.screws(p): o.append(f'<circle cx="{x}" cy="{y}" r="3" fill="#b9bbbe"/><circle cx="{x}" cy="{y}" r="1.3" fill="#55585c"/>')
  return ''.join(o)
# courtyard check: front bodies against each other and the board, header body against through-hole pads
def fit(p,bw,hdr):
  R={'window':lambda x,y:box(x-4.75,y-22.75,x+4.75,y+22.75),'trimmer':lambda x,y:box(x-5.95,y-5.6,x+5.95,y+7.95),
     'in':lambda x,y:box(x-4.75,y-7.35,x+4.75,y+5.95),'toggle':lambda x,y:box(x-4.32,y-3.25,x+4.32,y+3.25)}; R['out']=R['in']
  PAD={'window':[(-3.75,20),(-1.25,20),(1.25,20),(3.75,20),(-1.25,-20),(3.75,-20)],'trimmer':[(-2.5,7),(0,7),(2.5,7),(-4.4,0),(4.4,0)],'in':[(0,-6.25),(0,-3.5),(0,4.5)],'toggle':[(-2.54,0),(0,0),(2.54,0)]}; PAD['out']=PAD['in']
  B=box((p.w-bw)/2,9.35,(p.w+bw)/2,119.15); b={q.ref:R[q.kind](q.x,q.y) for q in p.parts}; bad=[]
  ks=list(b); mn=9
  for i,k in enumerate(ks):
    if not B.contains(b[k]): bad.append(f'{k} leaves board {[round(v,2) for v in b[k].bounds]}')
    for m in ks[:i]:
      d=b[k].distance(b[m]); mn=min(mn,d)
      if b[k].intersection(b[m]).area>1e-6: bad.append(f'{k}/{m} overlap')
  hx,hy=hdr; body=box(hx-10.4,hy-4.7,hx+10.4,hy+4.7); pins=box(hx-6,hy-2.2,hx+6,hy+2.2)
  if not B.contains(body): bad.append('header leaves board')
  for q in p.parts:
    if pins.intersects(b[q.ref]): bad.append(f'header pins under {q.ref}')
    for dx,dy in PAD[q.kind]:
      if box(q.x+dx-1,q.y+dy-1,q.x+dx+1,q.y+dy+1).intersects(body): bad.append(f'header body over pad of {q.ref}')
  return bad, round(mn,2)
if __name__=='__main__':
  for n,p,bw,h in(('a8',a8(),40.0,(10.75,100.75)),):
    print(n,A.check(p),fit(p,bw,h))
    s=A.svg(p); open(f'panel-{n}.svg','w').write(s); open(f'front-{n}.svg','w').write(s.replace('</svg>',hw(p)+'</svg>'))
