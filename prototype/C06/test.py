"""Independent ledger checks, logical steering and arithmetic. No analog model."""
import csv
import json
import math
import re
from collections import Counter
from itertools import product
from prototype.shared.contract import catalog
from .parts import ROOT, OWNER
from .plan import quantities


def parse(path):
    return json.loads((ROOT/path).read_text())


def logic(row):
    sections=[u['function'] for ic in row['population']['channels'] for u in ic['used']]
    nand={}
    ff={}
    for desc in sections:
        match=re.fullmatch(r'(\S+) = NAND\((\S+), (\S+)\)',desc)
        if match:
            key,a,b=match.groups()
            assert key not in nand
            nand[key]=(a,b)
        match=re.match(r'(\S+) samples (\S+) on (\S+) rise',desc)
        if match:
            q,d,clk=match.groups()
            assert q not in ff
            ff[q]=(d,clk)
    def run(data):
        values={'RUN':1,'STOP':0,'5V':1,'GND':0,**data}
        for q in ff:
            if q in data:values['not'+q]=1-data[q]
        def read(k):
            if k not in values:
                a,b=nand[k]
                values[k]=1-read(a)*read(b)
            return values[k]
        return read
    return run,ff,sections


def steering(row):
    run,ff,sections=logic(row)
    state=dict.fromkeys(ff,0)
    key=row['key']
    if key.startswith('P026'):
        drives=[x['terminals'].split()[0] for x in row['population']['needs']
                if x['id'] in ('ALimit','BLimit')]
        assert len(drives)==2
        last=0
        for index in range(1024):
            all_on=(index//8)%2
            skip=int(key.endswith('A') and index%13 in (3,4,5))
            r=run(dict(state,BOTHFilter=1-all_on,SKIP=skip))
            state={q:r(d) for q,(d,clk) in ff.items() if clk=='Beat'}
            r=run(dict(state,Strobe=1))
            assert [r(x) for x in drives]==[int((all_on or index%2==j) and not(skip and not last)) for j in range(2)]
            last=skip
    if key.startswith('P027'):
        route=next(s.split('high on ')[1].split()[0] for s in sections if s.startswith('On switch through'))
        for index in range(64):
            thin=(index//16)%2
            r=run(dict(state,ODDFilter=1-thin))
            state={q:r(d) for q,(d,clk) in ff.items() if clk=='Clear'}
            for before,clear in product(range(2),repeat=2):
                r=run(dict(state,BeforeEnd=before,notClear=1-clear,Seen=1))
                assert r(route)==int(before and not clear and not (key.endswith('B') and thin and index%2))
    if key=='P028-B':
        match=next(s.split('high on ')[1].split()[0] for s in sections if s.startswith('New switch through'))
        for scan,mark in product(range(8),repeat=2):
            r=run({name+'BitN'+str(bit):1-((n>>bit)&1)
                   for name,n in [('Scan',scan),('Mark',mark)] for bit in range(3)})
            assert r(match)==int(scan==mark)
    if key.startswith('P029'):
        switch,=[c for c in row['controls'] if c['id']=='tX3']
        assert switch['label']=='X3' and switch['states']==['2X','3X']
        for n in [2,3]:
            state=dict.fromkeys(ff,0)
            for cycle in range(60):
                r=run(dict(state,X3Filter=3-n))
                state={q:r(d) for q,(d,clk) in ff.items() if clk=='TrackLogic'}
                assert state['Q0']+2*state['Q1']==(cycle+1)%n
            r=run(dict(Q0=1,Q1=1,X3Filter=3-n))
            assert all(not r(d) for d,_ in ff.values())
    if key.startswith('P030'):
        assert sum(' Iabc, +' in x for x in sections)==3
        for ring,split in product(range(2),repeat=2):
            r=run(dict(RINGFilter=1-ring,SPLITFilter=1-split))
            for label,level in [('last return switch',ring),('GND',1-ring),('Pos switch',1-split),('Neg switch',split)]:
                if 'switch' in label and label!='last return switch' and key!='P030-B':continue
                signal=next(x.split('high on ')[1].split()[0] for x in sections if x.startswith(label+' through'))
                assert r(signal)==level


def ledger(row,front,expected):
    p=row['population']
    byid={x['id']:x for x in p['needs']}
    ids=Counter(x for l in p['lines'] for x in l['instances'])
    assert len(byid)==len(p['needs'])==p['fitted'] and ids==Counter(byid.keys())
    assert all(l['qty']==len(l['instances']) and l['gaps'] for l in p['lines'])
    with (ROOT/p['csv']).open(newline='') as stream:
        expanded=list(csv.DictReader(stream))
    assert Counter(x['instance'] for x in expanded)==ids
    assert {x['control']:x['mpn'] for x in expanded if x['control']}=={x['id']:x['mpn'] for x in front}
    assert {x['id'] for x in front}==set(expected['controls'])
    assert all(x['role']==byid[x['instance']]['role'] for x in front)
    ends=[link[k] for link in p['links'] for k in ('first','second')]
    assert len(ends)==len(set(ends))==sum(x['kind']=='mate' for x in byid.values())
    assert {x['instance'] for x in p['channels']}=={k for k,x in byid.items() if x['kind']=='ic'}
    caps=[c for ic in p['channels'] for c in ic['bypass']]
    assert len(caps)==len(set(caps))
    for ic in p['channels']:
        slots=[c['slot'] for c in ic['used']+ic['unused']]
        assert len(set(slots))==len(slots)==ic['capacity']
        assert all(byid[c]['kind']=='passive' for c in ic['bypass'])
    n=int(row['key'][1:4])-26
    counts=quantities(p)
    assert counts['AS3340AD']==[3,2,1,0,0][n]
    assert counts['SSI2164S-TU']==int(n!=2)
    assert counts['LM13700MX/NOPB']==2*(n==4)
    assert counts['CD4046BPWR']==(n==3)
    assert counts['SN74HC148DR']==(n==2)+(row['key']=='P028-B')
    assert sum(x.startswith('TC33X') and q or 0 for x,q in counts.items())==4*counts['AS3340AD']
    assert counts['PTL30-10R0-103B2']==sum(x['id'][0]=='s' for x in front)
    assert sum(x['id'].endswith('Reverse') or x['id'].endswith('.reverse') for x in byid.values())==counts['PTL30-10R0-103B2']
    assert all(x['result']<96 for x in row['calculations'] if x['subject'].startswith('Protected'))
    assert row['hold'] and row['tests']=='NOT RUN'


def project_sources(data):
    """The catalog pins the owner bundle. Its selected project source can be older."""
    usage=json.loads((ROOT.parents[1]/'catalog/usage.json').read_text())
    seen=set()
    for row in data:
        refs={s['id']:s for s in row['sources']}
        for s in refs.values():
            if '/.claude/' in s['url']:
                assert s['verdict']=='UNSOURCED', (row['key'],s['id'])
        for line in row['population']['lines']:
            code=line['order_code']
            if code not in OWNER:continue
            owner=OWNER[code]
            ref=refs['owner-'+code]
            assert ref['id'] in line['evidence'] and ref['verdict']=='NEEDS BENCH'
            assert ref['authority']=='project' and ref['url']==owner['owner']
            module=ref['url'].split('/')[4]
            assert usage['modules'][module]==owner['catalog_pin']
            part,=[p for p in usage['parts'] if p['lcsc']==code and module in p['modules']]
            assert all(part[k]==owner[k]==line[k] for k in ('manufacturer','mpn','package'))
            assert ref['url']==f"https://github.com/Takazudo/{module}/blob/{ref['revision']}/hardware/shared/gen/spec.py"
            assert re.fullmatch('[0-9a-f]{40}',ref['revision']) and ref['date']==owner['project_date']
            assert owner['project_source']=='src-'+owner['record'][4:]+'-project'
            assert all(t in ref['locator'] for t in (owner['project_source'],part['mpn'],code))
            seen.add(code)
    assert seen==set(OWNER)


def main():
    if not __debug__:raise ValueError('assertions required')
    data=parse('records.json')
    controls=parse('interfaces.json')
    expected=catalog()[1]
    assert len(data)==len(controls)==15
    project_sources(data)
    for row in data:
        k=row['key']
        ledger(row,controls[k],expected[k])
        steering(row)
    # A handful of boundary calculations independent of formatted prose.
    assert 1.1*1.04*1.01/.99*.2<.25
    end=(2.5/51+5/499)/(1/51+1/200+1/499+1/100)
    assert 3.8 < -10*math.log(1-end/5) < 4.0
    assert 5.005*100.1/110<4.75 and 8e-6*350*12<.05
    assert (1010+350)*105e-9*math.log(1000)<.001
    from .revision_tests import Boundaries
    import unittest
    result=unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Boundaries))
    if not result.wasSuccessful():raise SystemExit(1)
    print('PASS',len(data),'plans,',sum(len(x) for x in controls.values()),'controls,',
          sum(r['population']['fitted'] for r in data),'individual obligations across independent proposals')
    print('PASS register and NAND truth tables, scanner equality, injection routing and calculation bounds. Hardware NOT RUN.')


if __name__=='__main__':
    main()
