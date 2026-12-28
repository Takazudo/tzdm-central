"""Independent checks for populated branches and design arithmetic, no hardware."""
import csv
import json
import math
import re
from collections import Counter
from pathlib import Path
from prototype.shared.contract import catalog
from prototype.C15.build import ROOT, main
from prototype.C15.cells import resistor_listing


def public_listings(rows):
    expected={'voice-R470order':('RC0603FR-07470RL','C114669',9),
              'voice-R499korder':('RC0603FR-07499KL','C131054',6)}
    counts=Counter()
    for row in rows:
        source,=[s for s in row['sources'] if s['id'] in expected]
        mpn,code,_=expected[source['id']]
        counts[source['id']]+=1
        assert source['url']=='https://jlcpcb.com/partdetail/'+code
        assert source['verdict']=='CONFIRMED - distributor identity only'
        assert 'src-'+mpn.lower()+'-jlcpcb' in source['locator']
        lines=[line for line in row['population']['lines'] if source['id'] in line['evidence']]
        assert lines and all((l['mpn'],l['supplier'],l['order_code'])==(mpn,'LCSC',code) for l in lines)
    assert counts=={k:n for k,(_,_,n) in expected.items()}
    try:
        resistor_listing('RC0603FR-07470RL','C131054','YAGEO','0603')
    except ValueError as exc:
        assert 'distributor identity mismatch' in str(exc)
    else:
        raise AssertionError('accepted the other resistance’s order code')


def audit():
    rows=json.loads((ROOT/'records.json').read_text())
    plans=json.loads((ROOT/'recipes.json').read_text())
    fronts=json.loads((ROOT/'interfaces.json').read_text())
    expected=catalog()[1]
    assert len(rows)==len(plans)==len(fronts)==15
    assert sum(len(x['controls']) for x in rows)==130
    ledger={}
    for row in rows:
        key=row['key']
        s,v=key.split('-')
        pop=row['population']
        controls=set(expected[key]['controls'])
        assert controls=={c['id'] for c in fronts[key]}
        parts={n['id']:n for n in pop['needs']}
        ledger[key]=set(parts)
        with (ROOT/(key+'.csv')).open() as f:
            listed=Counter(r['instance'] for r in csv.DictReader(f))
        assert listed==Counter(parts.keys())
        assert Counter(i for line in pop['lines'] for i in line['instances'])==listed
        assert all(line['qty']==len(line['instances']) for line in pop['lines'])
        assert len([p for p in parts.values() if p['kind']=='mate'])==2*len(pop['links'])
        assert {x['instance'] for x in pop['channels']}=={i for i,n in parts.items() if n['kind']=='ic'}
        pins=[]
        logic=[]
        for a in pop['channels']:
            slots=a['used']+a['unused']
            assert len(slots)==len(set(x['slot'] for x in slots))==a['capacity']
            pins+=a['bypass']
            for job in a['used']:
                desc=job['function']
                if a['instance'].startswith('timenand'):
                    logic.append(desc.split()[0])
                if a['instance'].startswith(('timeff','timetime')):
                    logic.extend([desc.split()[0],desc.split()[-1]])
        assert len(set(pins))==len(pins)
        assert all(parts[i]['kind']=='passive' for i in pins)
        assert len(set(logic))==len(logic),(key,Counter(logic).most_common(2))
        assert sum(p['kind']=='socket' for p in parts.values())==int(s!='P074')
        assert len([n for n in parts if n.endswith('store')])=={'P072':3,'P073':4 if v=='B' else 2}.get(s,0)
        assert max(x['result'] for x in row['calculations'][-2:])<96
        assert all(parts[c['instance']]['role']==c['role'] for c in fronts[key])
        assert {i['id'] for i in plans[key]['local']} <= set(parts)
        assert all(len(i['rails'])==2 for i in plans[key]['local'] if i['selection']['mpn'] in
                   ('OPA4990IPWR','OPA4197IPWR','LM13700MX/NOPB','AD633ARZ-R7','TMUX6112PWR'))
    for i,a,b in [(71,'shiftfoot','restcap'),(72,'elapsedCap','debounce'),(73,'commonFeed','waitingstore'),
                  (74,'PEAKC','iSTOP.load'),(75,'sLOW.sense','kickseries')]:
        for v in ('Core','A','B'):
            parts=ledger[f'P0{i}-{v}']
            assert (a in parts)==(v=='A') and (b in parts)==(v=='B'),(i,v,a,b)
    return rows


def redraw(row):
    # Evaluate the allocated NAND functions that drive the decision register.
    jobs=[j['function'] for a in row['population']['channels'] for j in a['used']]
    gates={}
    for j in jobs:
        match=re.fullmatch(r'(\w+) = NAND\((\w+), (\w+)\)',j)
        if match:
            out,a,b=match.groups()
            gates[out]=(a,b)
    data=next(j.split()[2] for j in jobs if j.startswith('accept samples'))
    def read(name):
        if name in ins:
            return ins[name]
        a,b=gates[name]
        return not (read(a) and read(b))
    for mask in range(32):
        x,y,pos,up,expired=[bool(mask&(1<<i)) for i in range(5)]
        ins=dict(pastMin=x,pastMax=y,positive=pos,mode=not up,expired=expired)
        want=x!=y
        if row['key'].endswith('-A'):
            want|=expired
        if row['key'].endswith('-B'):
            want&=pos or not up
        assert read(data)==want
    assert any('accept samples' in j and 'on guard rise' in j for j in jobs)
    assert any('copyrequest samples 5V on notguard rise' in j for j in jobs)
    assert any('busy samples 5V on TRIG rise' in j for j in jobs)


def orbit(c,dt=.02):
    """Ideal scaled equations only. Do not infer chaos or component performance."""
    a=24/124
    x,y,z=5/11,0.,0.
    maxima=[]
    top=0.
    dz=0.
    def f(x,y,z):
        return (-y-2*z,x+a*y,5/101+z*(2*x-c))
    for i in range(round(600/dt)):
        u,v,w=f(x,y,z)
        if dz>0>=w and i*dt>120:
            maxima.append(z)
        dz=w
        p,q,r=f(x+.5*dt*u,y+.5*dt*v,z+.5*dt*w)
        g,h,k=f(x+.5*dt*p,y+.5*dt*q,z+.5*dt*r)
        l,m,n=f(x+dt*g,y+dt*h,z+dt*k)
        x+=dt*(u+2*p+2*g+l)/6
        y+=dt*(v+2*q+2*h+m)/6
        z+=dt*(w+2*r+2*k+n)/6
        top=max(top,abs(x),abs(y),abs(z))
    return len(maxima),min(maxima),max(maxima),top


def calculations(rows):
    for r in rows:
        if r['key'].startswith('P072'):
            redraw(r)
    assert 1.42<8000*math.exp(-1700/(1.875*105))<1.43
    for e in (-1,1):
        slow,fast=[e*math.exp(-.3*(1+19.2*i/500)) for i in (48,146.04)]
        assert 0<fast*e<slow*e
    assert abs(math.log(2)-.693147)<1e-6
    pairs=[(1,1),(1,-1),(-1,1),(-1,-1)]
    for l in (-1,-.5,0,.5,1):
        b=[l*x+(1-abs(l))*y for x,y in pairs]
        rms=math.sqrt(sum(u*u for u in b)/4)
        assert math.isclose(rms, math.hypot(l,1-abs(l)))
        assert math.isclose(sum(x*u for (x,_),u in zip(pairs,b))/4,l)
    for c in (240/124,5.7,240/124+1000/251):
        n,low,high,top=orbit(c)
        print('Ideal orbit',c,n,low,high,top)
        assert top<7.5 and n>60
        assert high-low<.01 if c<2 else high-low>1
    for sign in (-1,1):
        assert abs(sign*2.196078/2-sign*(1+5*20/1020))<1e-6
        assert math.isclose(-sign*2.5*math.exp(-1),-sign*.919699,abs_tol=1e-6)


if __name__=='__main__':
    main(True)
    rows=audit()
    public_listings(rows)
    calculations(rows)
    from .feedback_test import check
    check(json.loads((ROOT/"recipes.json").read_text()))
    print('C15 ledgers, independent deltas, decision truth tables and numerical checks passed. Hardware NOT RUN.')
