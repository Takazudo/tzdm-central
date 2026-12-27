"""Run offline from any directory. Mathematical screens do not simulate components."""
from copy import deepcopy
from collections import Counter
from math import pi, cos, isclose
from build import API,ROOT,catalog,check_circuit,json
from prototype.shared.contract import decode

rows={r['key']:r for r in decode((ROOT/'records.json').read_text())}
plans=decode((ROOT/'recipes.json').read_text())
panels=decode((ROOT/'interfaces.json').read_text())
catalogue=json.loads((ROOT.parents[1]/'catalog/usage.json').read_text())
pinned={x['mpn']:x for x in catalogue['parts']}
expected=catalog()[1]
def check(value,detail):
    if not value:raise ValueError(detail)

def reject(key,fn):
    r=deepcopy(rows[key])
    fn(r['population'])
    try:
        check_circuit(r,expected[key])
        API['reconcile'](r,plans[key])
    except ValueError:return
    raise AssertionError('Accepted faulty population '+key)

def coefficient(terms,h):
    return sum(x*cos(2*pi*h*j/len(terms)) for j,x in enumerate(terms))*2/len(terms)

def polynomial(x,y):
    square=x*y/10
    return 2.5-2*square,-10*(x*square/10-3*x/16)

def exercise(key):
    ver=key.split('-')[1]
    if key.startswith('P036'):
        wave=[2*pi*i/4096 for i in range(4096)]
        even,odd=zip(*(polynomial(5*cos(t*20),5*cos(t*20)) for t in wave))
        check(abs(coefficient(odd,20))<1e-8 and isclose(coefficient(odd,60),-3.125),'root null')
        check(isclose(coefficient(even,40),-2.5),'second')
        if ver=='A':
            # Integrate the two sensor lags at the cycle-average value.
            one=two=1.25
            for _ in range(6000):
                x=4*10**(-.2*(two-1.25)/(.66*1.0047))
                one,two=one+.001*(x*x/20-one),two+.001*(one-two)
            check(4.5<x<5 and 1.875*x-.075*x**3<.7*2.7,'mean square feedback polarity')
        if ver=='B':
            mixed=[polynomial(5*cos(20*t),4*cos(31*t))[0] for t in wave]
            check(all(isclose(coefficient(mixed,h),-2) for h in (11,51)),'X products')
    if key.startswith('P037'):
        s=400j
        for lo,hi,mag in [(100,1600,16/17),(1600,100,1/17)]:
            w=s/(s+lo)*hi/(s+hi)
            check(isclose(abs(w),mag),'window')
            for slope in (0,.5,1):
                band=(1-slope)*w+slope*w*w
                check(abs(1-band+band-1)<1e-12,'complement')
        if ver=='A':check(isclose(abs((100/(100+s)+s/(1600+s))/2),1/17),'outer bands')
        if ver=='B':
            check((100e-12*.1+1e-12)/19e-9*1200/.9933<5,'hold cents')
            check(15e-9*.1/19e-9*1200/.9933>5,'hot leakage failure expected')
    if key.startswith('P038'):
        def peaks(v):
            return [7957.75*10**(-(base-.25-.2*v)/.66) for base in (1,.8,.6)]
        for low,high in zip(peaks(0),peaks(.5)):
            check(abs(high/low-2**.5)<.01,'shared transpose')
        for width in (0,5):
            d=10**(-(.5-.05*width)/.66)
            check(.17<d<.42 and .1/d*4<2.4,'finite damping and coincident gain')
        if ver=='A':
            q=1/(4*(1-200/210))
            check(isclose(q,5.25) and isclose(abs((1+1j**2)/(1+1j/q+1j**2)),0),'nasal notch')
        if ver=='B':
            for gate,target in [(0,3),(2.5,1),(5,-1)]:
                check(isclose(3+2*(-1-3)*gate/10,target),'breath override')
    if key.startswith('P039'):
        def code(x,v):
            bits=[int(x<t) for t in (-v,-v/3,v/3,v)]
            return 2-sum(w*b for w,b in zip([3,-1,-1,3] if ver=='A' else [1]*4,bits))
        check([code(x,1) for x in (-2,-.6,0,.6,2)]==([-2,1,0,-1,2] if ver=='A' else [-2,-1,0,1,2]),'code order')
        check(len({code(x/100,3) for x in range(-200,201)})==3,'wide count')
        if ver=='B':
            held=0
            for rise,x,target in [(False,2,0),(True,2,2),(False,-2,2),(True,-2,-2)]:
                if rise:held=code(x,1)
                check(held==target,'edge hold')
    if key.startswith('P040'):
        for x in (4.5,-4.5,.25):
            y=max(-3 if ver=='A' else -5,min(3,x))
            cut=x-y
            check(isclose(y+cut,x),'cut identity')
            if ver=='A':check(abs(y*10**(.1/.66))<4.3,'post makeup')
            elif ver=='B':check(abs(y+cut/1.0015-x)<.003,'cable return')
            else:check(cut==(1.5 if x>3 else 0),'one sided clip')

def main():
    check(set(rows)==set(plans)==set(panels)=={k for k,v in expected.items() if v['circuit_group']=='C08'},'options')
    tally=Counter()
    mpns=set()
    holds=[]
    for key,r in rows.items():
        check_circuit(r,expected[key])
        API['reconcile'](r,plans[key])
        p=r['population']
        parts={i:l for l in p['lines'] for i in l['instances']}
        for c,entry in zip(r['controls'],panels[key]['controls'],strict=True):
            check(entry==dict(**c,proposed_part=parts[c['instance']]['mpn'],order_code=parts[c['instance']]['order_code']),'manifest')
        for line in p['lines']:
            m=line['mpn']
            mpns.add(m)
            if m=='AD633ARZ':
                check(line['order_code']=='505-AD633ARZ-ND','SOIC product')
            else:
                x=pinned[m]
                check(line['manufacturer']==x['manufacturer'] and (not x['lcsc'] or x['lcsc']==line['order_code']),m)
        counts=Counter(l['mpn'] for l in parts.values())
        check(counts['DS1001-01-08BT1NSF6X-JKB']==counts['NOISE2']==int(key.startswith('P038')),'socket')
        check(counts['AD633ARZ']==(2 if key.startswith('P036') else int(key=='P038-B')),'products')
        check(counts['SN74HC74PWR']==2*int(key=='P039-B'),'bits')
        check(counts['TMUX6112PWR']==int(key in ('P037-B','P040-A')),'switch obligations')
        check(counts['SSI2164S-TU']=={36:1,37:1+int(key=='P037-A'),38:3,39:0,40:1}[int(key[1:4])],'cells')
        check(all(len({e['source'] for e in r['diagram']['edges'] if e['link'] and e['signal']==s})==1
                  for pair in p['links'] for s in pair['signals']),'multiple board drivers')
        check(len({i for pair in p['links'] for i in pair['signals']})==sum(len(pair['signals']) for pair in p['links']),'repeat contact')
        if max(c['result'] for c in r['calculations'][-2:])>96:holds.append(key)
        exercise(key)
        tally.update(items=p['fitted'],controls=len(r['controls']),ICs=len(p['channels']),pairs=len(p['links']),
                     used=sum(len(a['used']) for a in p['channels']),parked=sum(len(a['unused']) for a in p['channels']))
        tally.update(l['assembly'] for l in parts.values())
        print(key,'PASS analytical screen and reconciliation')
    check(tally['controls']==149 and len(holds)==7,'scope or budget drift')
    print(dict(tally),len(mpns),'distinct MPNs. Hot screen:',*holds)
    for change in (lambda p:p['needs'].pop(),lambda p:p['needs'].append(p['needs'][0]),
                   lambda p:p['lines'][0].update(qty=2),lambda p:p['channels'][0]['used'].pop(),
                   lambda p:p['channels'][0]['bypass'].clear(),lambda p:p['links'].pop(),
                   lambda p:p['lines'][0].update(controls=['oMIX']),lambda p:p['lines'][0].update(mpn='wrong')):
        reject('P039-B',change)
    print('8 rejected corruptions. Physical tests NOT RUN.')
if __name__=='__main__':main()
