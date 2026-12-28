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

def resistances(row):
    """Resolve nominal ohms from fitted order codes, never from study equations."""
    registry=API['recipes']['PARTS']
    result={}
    for line in row['population']['lines']:
        spec=registry.get(line['order_code'],{}).get('limits',{})
        if 'ohm' in spec:
            for instance in line['instances']:
                result[instance]=spec['ohm']
    return result

def transfer(row):
    ohm=resistances(row)
    def arm(prefix):
        values=[v for k,v in ohm.items() if k.startswith(prefix+'_')]
        check(bool(values),'missing '+prefix)
        return sum(values)
    gain=ohm['negativexFB']/ohm['negativexIn0']
    restore=arm('xR1')/arm('xR0')
    cancel=arm('cancelD1')/(arm('cancelD0')+arm('cancelD1'))
    even_gain=arm('ER2')/arm('ER0')
    bias=5*arm('ER2')/arm('ER1')
    odd_gain=arm('OR1')/arm('OR0')
    def products(source,external=None):
        # Calibrated EC = 0. Each AD633 has a nominal 10 V product scale.
        before=-gain*source
        x=-restore*before
        y=x if external is None else external
        square=x*y/10
        return bias-even_gain*square,-odd_gain*(x*square/10+before*cancel)
    return products

def verify_partials(row):
    polynomial=transfer(row)
    wave=[2*pi*i/4096 for i in range(4096)]
    even,odd=zip(*(polynomial(5*cos(t*20)) for t in wave))
    check(abs(coefficient(odd,20))<1e-8,'root null')
    third=coefficient(odd,60)
    check(isclose(third,-3.125),f'ODD third {third:.4f} V')
    check(isclose(coefficient(even,40),-2.5) and abs(sum(even))<1e-7,'second and DC')
    check(isclose(coefficient([polynomial(4*cos(t*20))[1] for t in wave],20),2.7),'drive leakage')
    return polynomial,wave

def verify_cross_patch(row,polynomial,wave):
    # One 100 ms period, including the opposite peaks at 50 ms.
    results={c['subject']:c['result'] for c in row['calculations']}
    for level,sideband,peak,even_label,odd_label in (
            (5,2,19.375,'EVEN-only calibration','Overload demand'),
            (2,.8,5.35,'Cross sideband','Cross ODD bound')):
        even,odd=zip(*(polynomial(level*cos(20*t),4*cos(31*t)) for t in wave))
        check(all(isclose(coefficient(even,h),-sideband) for h in (11,51))
              and isclose(results[even_label],sideband),even_label)
        check(isclose(odd[len(wave)//2],peak) and isclose(max(map(abs,odd)),peak)
              and isclose(results[odd_label],peak),odd_label)
    check(isclose(min(even),.9) and isclose(max(even),4.1),'EVEN playing range')
    check(isclose(polynomial(2,0)[1],3.75) and results['X grounded']==3.75,'grounded X')
    check(isclose(polynomial(2)[0],1.7),'restored square')

def verify_crossed_peaks(row):
    results={c['subject']:c['result'] for c in row['calculations']}
    f2,f3=[10**(-(base-.1*slider)/.66)/(2*pi*20000*1e-9)
           for base,slider in ((.8,5),(.6,0))]
    check(f2>f3 and isclose(results['Crossed F2'],f2,rel_tol=1e-6)
          and isclose(results['Crossed F3 on HIGH'],f3,rel_tol=1e-6),'reversed peak order')
    high=next(c for c in row['controls'] if c['id']=='oHIGH')
    check(high['function'].endswith('driver takes B3')
          and any(e['signal']=='B3' and e['destination']=='face' and e['link']
                  for e in row['diagram']['edges']),'fixed HIGH tap')

def reject_reconciled_ratio():
    """Change the authored load and regenerate a structurally consistent 20 kΩ case."""
    key='P036-Core'
    plan=deepcopy(plans[key])
    part=next(x for x in plan['local'] if x['id']=='OR0_0')
    donor=next(x for x in plan['local'] if x['selection']['order_code']=='C105575')
    for field in ('selection','limits','sources'):
        part[field]=deepcopy(donor[field])
    row=deepcopy(rows[key])
    boards={x['id']:x['board'] for x in row['diagram']['blocks']}
    rebuilt=API['expand'](plan,boards,key+'.csv')
    row.update(population=rebuilt['population'],sources=rebuilt['sources'])
    check_circuit(row,expected[key])
    API['reconcile'](row,plan)
    check(resistances(row)['OR0_0']==20000,'bad test mutation')
    try:
        verify_partials(row)
    except ValueError as exc:
        check(str(exc)=='ODD third -1.5625 V','unexpected rejection '+str(exc))
        print('Rejected reconciled 20 kΩ OR0_0:',exc)
    else:
        raise AssertionError('Halved ODD gain accepted')

def corners(row):
    key=row['key']
    parts=resistances(row)
    limits={c['subject']:c['result'] for c in row['calculations']}
    def approx(name,value):
        check(abs(limits[name]-value)<1e-5,key+' '+name)
    if key in ('P037-B','P040-A') or key.startswith(('P038','P039')):
        preload=parts['bleedHigh']+parts['bleedLow']
        approx('Guaranteed resistor load floor',4750/(preload*1.01))
        check(limits['Guaranteed resistor load floor']>=1,'no idle guarantee')
        approx('Preload ceiling',5250/(preload*.99))
        feed=1/(1/parts['five.filter']+1/parts['feedParallel'])
        reserve=25 if key.startswith('P038') else 22
        approx('Regulator input floor',11.3-reserve*feed*1.01/1000)
        check(limits['Logic feed sum']<=reserve and limits['Regulator input floor']>=8,'regulator')
        approx('Regulator junction screen',50+reserve*.012*115)
    if key=='P040-A':
        lever=next(x for x in row['population']['needs'] if x['id']=='tLINK')
        check('5V' in lever['terminals'] and 'REF' not in lever['terminals'],'LINK domain')
        check(any(e['signal']=='5V' and e['destination']=='face' and e['link']
                  for e in row['diagram']['edges']),'missing local rail')
        rest=parts['linkRest']*.99
        throw=parts['linkThrow3']*1.001
        series=parts['linkLimit']*1.001
        low=parts['linkThrow1']*.999
        overlap=5250/(parts['linkThrow3']*.999+1/(1/low+1/rest))
        check(overlap<2.76,'LINK overlap')
        approx('Logic output allowance',1.21+2.76+3)
        for vcc in (4.75,5.25):
            check(4.2<vcc*rest/(rest+throw)-2e-6*(throw+series)<vcc,'LINK high')
            check((parts['linkRest']*1.01+series)*2e-6<.9,'LINK break')
    if key.startswith('P040'):
        for side,v,j in [('min',9,5.1),('max',5.1,9)]:
            pull=parts[side+'Pull']*.99
            feedback=min(parts[side+t+'FB'] for t in '01')*.99
            approx(side.upper()+' winner '+('sink' if side=='min' else 'source'),
                   1000*((12+v)/pull+(v+j)/feedback))
        check(limits['Clamp supply reserve']>=limits['MIN winner sink']+limits['MAX winner source'],'bus reserve')
    if key.startswith('P039'):
        jobs=[x['function'] for chip in row['population']['channels'] for x in chip['used']]
        count=sum('plus offsetX,' in job for job in jobs)
        check(count==4,'shared fanout')
        approx('Shared comparator load',count*75)
        approx('Comparator load referred to X',2*(count+1)*75e-6*parts['offsetXD0_0']*1.001/2)
        # Cascaded worst-case gain, bias and offset errors in mV.
        ratio=1.001/.999
        def stage(error,level,noise_gain):
            return error*ratio+level*(ratio-1)+noise_gain*.5+1.502
        x=stage(stage(0,4000,2.21),4000,2.01)
        sp=2000*(1.01/.99-1)+400*(1.01/.999-1)+1.64*.5+.303
        wall=stage(stage(sp+10,3400,2.21),3400,2.01)
        check(x<22 and wall<76,'synthesis allowance')
        combined=x+wall+2*(9+1.51+1+4)+limits['Comparator load referred to X']
        check(combined<limits['Wall uncertainty']<180<200,'wall spacing')


def exercise(key):
    ver=key.split('-')[1]
    if key.startswith('P036'):
        polynomial,wave=verify_partials(rows[key])
        if ver=='A':
            # Integrate the two sensor lags at the cycle-average value.
            one=two=1.25
            for _ in range(6000):
                x=4*10**(-.2*(two-1.25)/(.66*1.0047))
                one,two=one+.001*(x*x/20-one),two+.001*(one-two)
            check(4.5<x<5 and 1.875*x-.075*x**3<.7*2.7,'mean square feedback polarity')
        if ver=='B':
            verify_cross_patch(rows[key],polynomial,wave)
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
        if ver=='Core':verify_crossed_peaks(rows[key])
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
        corners(r)
        exercise(key)
        tally.update(items=p['fitted'],controls=len(r['controls']),ICs=len(p['channels']),pairs=len(p['links']),
                     used=sum(len(a['used']) for a in p['channels']),parked=sum(len(a['unused']) for a in p['channels']))
        tally.update(l['assembly'] for l in parts.values())
        print(key,'PASS analytical screen and reconciliation')
    check(tally['controls']==149 and set(holds)==set('P037-B P038-Core P038-A P038-B P039-Core P039-A P040-A P040-B'.split()),'scope or budget drift')
    check({k for k,r in rows.items() if max(z['result'] for z in r['calculations'][-2:])>120}
          =={'P038-Core','P038-A','P038-B'},'hot hold drift')
    print(dict(tally),len(mpns),'distinct MPNs. Hot screen:',*holds)
    for change in (lambda p:p['needs'].pop(),lambda p:p['needs'].append(p['needs'][0]),
                   lambda p:p['lines'][0].update(qty=2),lambda p:p['channels'][0]['used'].pop(),
                   lambda p:p['channels'][0]['bypass'].clear(),lambda p:p['links'].pop(),
                   lambda p:p['lines'][0].update(controls=['oMIX']),lambda p:p['lines'][0].update(mpn='wrong')):
        reject('P039-B',change)
    reject_reconciled_ratio()
    print('8 structural and 1 electrical mutation rejected. Physical tests NOT RUN.')
if __name__=='__main__':main()
