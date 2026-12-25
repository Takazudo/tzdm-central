from common import *
o=[]
mv=[r for r in pl if rear(r) and r not in FIXED]
LB={}
def lab(k,t,anchor=None,pad=None,h=1.0): LB[k]=((.93*len(t)*h+.35 if len(t)>1 else 1.3),h+.35,anchor,pad)
for r,(n,*_) in (spec.JACKS|spec.POTS).items(): lab('L'+r,n,L.FRONT[r][:2])
lab('LSCALE','SCALE',None,('RV7','2')); lab('LCW','CW +',None,('RV7','2')); PT=next(r for r,p in pl.items() if p['MPN'].startswith('TFPT')); lab('LPTC','PTC',None,(PT,'1')); lab('LNAME','tzdm-vcf-3u r1',(20,60))
for n,q in dict(VCC='C2.1',VEE='C4.1',GND='C4.2',VCF='R310.1',VCR='R210.1',VCG='R409.1',D='R214.1').items(): pass
allp=mv+list(FIXED)+list(LB); allp=[r for r in allp if r!='P1']
idx={r:i for i,r in enumerate(allp)}
names=sorted({sh(n) for n in N.values() if n}); ni={n:i for i,n in enumerate(names)}
W={'GND':0,'VCC':.12,'VEE':.12,'+5V':.25,'-5V':.3,**{k:2.5 for k in SENS},'PTC_A':5,'IBP':4,'ILP':4,'SH':4,'MLP':3.5,'MBP':3.5,'SF':2,'SR':1.7,'PH':3,'AUDIOR':2,'AUDIOG':2,'REFR':2,'REFG':2}
for n in names:
    if n.endswith('_FB') or n.endswith('_P') or n.endswith('_E') or n.endswith('_M'): W.setdefault(n,1.6)
print(len(allp),len(mv),len(names)+len(LB))
for n in names: o.append(str(W.get(n,1)))
o+=[('.15' if k=='LNAME' else '1.2') if LB[k][2] else '0' for k in LB]
print(' '.join(o))
for r in allp:
    if r in LB:
        w,h,a,p=LB[r]; x,y=a or (20,60); print(r,0,x,y,0,1)
        for k in range(4): print(*((-w/2,-h/2,w/2,h/2) if k%2==0 else (-h/2,-w/2,h/2,w/2)))
        print(len(names)+list(LB).index(r),*[0]*8); continue
    fp=pl[r]['footprint']; f=r in FIXED
    x,y,rot=FIXED.get(r,(20,60,0))
    print(r,int(f),x,y,int(rot//90)%4, len(G.pads(fp)))
    e=.12 if r in('U1','U2') else 0
    for k in range(4):
        b=bbox(G.place(G.courtyard(fp),0,0,k*90,True)); print(b[0]-e,b[1]-e,b[2]+e,b[3]+e)
    for q in G.pads(fp):
        n=sh(N.get((r,q)))
        print(ni[n] if n else -1,*[v for k in range(4) for v in centre(G.place(G.pad_shape(q,fp),0,0,k*90,True))])
obs=[[18.2,10.2,22.1,14.6]];term=[(len(names)+i,*LB[k][2]) for i,k in enumerate(LB) if LB[k][2]]
for r,(x,y,rot) in {**L.FRONT,'P1':FIXED['P1']}.items():
    fp=pl[r]['footprint']
    for q in G.pads(fp):
        s=G.place(G.pad_shape(q,fp),x,y,rot,rear(r)); b=bbox(s)
        m=2.27 if fp==spec.SLIDER_FP else .37; obs.append([b[0]-m,b[1]-m,b[2]+m,b[3]+m])
        n=sh(N.get((r,q)))
        if n: term.append((ni[n],*centre(s)))
b=bbox(G.place(G.features(spec.POWER_FP)[0]['shape'],*FIXED['P1'],True)); obs.append([b[0]-.37,b[1]-1.6,b[2]+.37,b[3]+.37])
print(len(obs)); [print(*x) for x in obs]
print(len(term)); [print(*x) for x in term]
pin=lambda r,q:(idx[r],list(G.pads(pl[r]['footprint'])).index(q))
pairs=[(*pin(u,q),*pin(c,cq),2.4,8) for u,q,c,cq in DECAP]
at={}
for (r,q),n in N.items(): at.setdefault(sh(n),[]).append((r,q))
for nets,lim in ((('IBP','ILP','REFR','AUDIOR','REFG','AUDIOG'),5.5),(('MBP','MLP','SH','PH','SD','MOUT'),7)):
    for n in nets:
        us=[x for x in at[n] if x[0][0]=='U']; us.sort(key=lambda x:pl[x[0]]['MPN']!='OPA4197IPWR')
        for x in at[n]:
            if x[0][0] in 'RCD' and x[0][:2]!='RV': pairs.append((*pin(*us[0]),*pin(*x),lim,3))
pairs+=[(idx[k],0,*pin(*v[3]),v[0]/2+(1.0 if k[:2]=='LT' else 3.0),2) for k,v in LB.items() if v[3]]
pairs+=[(*pin('U1','8'),*pin(PT,'1'),5.5,6),(*pin('U1','8'),*pin(PT,'2'),5.5,6)]
print(len(pairs)); [print(*x) for x in pairs]
aw=[(idx[a],idx[b],21) for a in ('U1',PT) for b in ('D1','D2','F1','F2')]
print(len(aw)); [print(*x) for x in aw]
print(*L.BOARD_X,*L.BOARD_Y)
