from common import *
from PIL import Image,ImageDraw,ImageFont
P={}
for l in open(sys.argv[1]):
    a=l.split()
    if len(a)==4: P[a[0]]=(float(a[1]),float(a[2]),float(a[3]))
z=15; im=Image.new('RGB',(30*z,111*z),'white'); d=ImageDraw.Draw(im); X=lambda x:x*z; Y=lambda y:(y-9)*z; f=ImageFont.load_default(size=11)
sheet={p.ref:s for s,p in spec.parts(spec.BOARD)}
col={'power':'#fcc','control':'#cdf','signal':'#cfc','lamps':'#fe9'}
for r,(x,y,rot) in P.items():
    b=bbox(G.place(G.courtyard(pl[r]['footprint']),x,y,rot,True)); d.rectangle([X(b[0]),Y(b[1]),X(b[2]),Y(b[3])],fill=col[sheet[r]],outline='#555')
for r,(x,y,rot) in {**L.FRONT,'P1':FIXED['P1']}.items():
    fp=pl[r]['footprint']
    
    for q in G.pads(fp): b=bbox(G.place(G.pad_shape(q,fp),x,y,rot,rear(r))); d.rectangle([X(b[0]),Y(b[1]),X(b[2]),Y(b[3])],fill='#e90')
for r,(x,y,rot) in P.items(): d.text((X(x),Y(y)),r,fill='black',font=f,anchor='mm')
im.save(sys.argv[2])
