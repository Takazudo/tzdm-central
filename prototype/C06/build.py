"""Build and compare the records, panel joins, individual CSVs and reading tables."""
import json
import sys
from collections import defaultdict
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from .parts import API, ROOT
from .plan import design, quantities
from .studies import CASES, STATES, DELTA


def limits(row,plan):
    pop=row['population']
    count=quantities(pop)
    controls=[c['id'][0] for c in row['controls']]
    n=controls.count('s')
    cores=count['AS3340AD']
    gate=sum(x['recipe']=='gate' for x in plan['calls'])
    pulls=sum(x['need']['role'].startswith('5V to ') and 'bypass' not in x['need']['role']
              and x['selection']['order_code']=='C98220' for x in plan['local'])
    # Upper allowances for simultaneous loads. Keep actual physical package counts.
    amp=count['OPA4197IPWR']*6+count['OPA4991IPWR']*3
    vc=count['SSI2164S-TU']*8
    ota=count['LM13700MX/NOPB']*5
    m=amp+vc+ota+count['TMUX6112PWR']*.05
    cmp=count['LM393BIPWR']*.8
    ref=n*.625+1.25*controls.count('b')+.063*controls.count('k')+.67*cores+1
    per_led=2.31 if any(x['recipe']=='slider' for x in plan['calls']) else 1.08
    light=per_led*n
    logic=7+1.13*gate+pulls*.54+2
    pos=m+cmp+6.5*cores+logic+ref+1.2+light+6
    neg=m+(8*cores+6 if cores else 0)+8
    def calc(name,expr,out,scope,unit='mA'):
        row['calculations'].append(dict(subject=name,formula=expr,result=round(out,4),units=unit,assumptions=scope))
    calc('Shared analog per rail',f'{amp} + {vc} + {ota} + {m-amp-vc-ota:.2f}',m,
         'Quad amplifiers, gain cells, OTAs and switch allowance, including unused channels')
    calc('Reference',f'{n} × 0.625 + {controls.count("b")} × 1.25 + {controls.count("k")} × 0.063 + {cores} × 0.67 + 1',
         ref,'Minimum track resistances and 1 mA for networks. Count even rheostats as reference loads')
    calc('Lamps',f'{n} × {per_led}',light,'Every integral LED at full travel')
    calc('Logic feed',f'7 + {gate} × 1.13 + {pulls} × 0.54 + 2',logic,
         'Regulator, gate and local pull-ups, switching and threshold allowance')
    calc('Protected positive',f'{m:.2f} + {cmp:.2f} + {cores} × 6.5 + {logic:.2f} + {ref:.3f} + 1.2 + {light:.2f} + 6',
         pos,'Analog, comparators, oscillators, logic, reference and IQ, lamps and other loads')
    calc('Protected negative',f'{m:.2f} + {8*cores+6 if cores else 0} + 8',neg,
         'Analog, oscillator regulator including bias, return reserve')
    calc('Rack dissipation envelope',f'12 × ({pos:.3f} + {neg:.3f})',12*(pos+neg),
         'All input power as heat. Excludes shorts, inrush and external faults','mW')
    assert ref<10 and logic<20
    return round(pos,3),round(neg,3)


def create(i):
    b,out=design(i)
    key=i['key']
    s=int(key[1:4])
    timing,reset,sim,clip,idle=STATES[s]
    patch,risk,test,accept,name,expression,value,unit,condition=CASES[key]
    extra=DELTA.get(key,'')
    for block in b.blocks:
        if block['id']=='path' and extra:
            block['behavior']+=' '+extra
    reset_start=('Let the self-starting integrators run with PULL down.' if s==30 else
                 '100 kΩ and 1 µF feed Schmitt power-on logic. Ignore incomplete first period.')
    if s in (26,27,28):
        reset_start='100 kΩ and 1 µF feed Schmitt power-on logic. Delay RUN through 10 kΩ and 1 nF to Ready before sensing low.'
        test+=' Release power-on clear with the raw input high, low and rising during clear. Repeat after a full discharge.'
        accept+=' No pulse on release or while held high. After at least 50 µs low following Ready, exactly one pulse on the next rise.'
    if key=='P029-B':
        reset_start+=' Allow 1 s of steady square before judging fold symmetry.'
    if key=='P028-B':
        idle+=' With empty WRITE and all heights 2.5 V, expect a periodic dip.'
    if key=='P029-A':
        idle+=' HOLD isolates the tuning store only. ERROR remains live at either RANGE stop.'
    if key=='P030-A':
        clip+=' The degraded supply case fails the 20% reserve screen. Keep BREAK on physical hold.'
    row=dict(version=1,scope='proposal',hold=True,tests='NOT RUN',key=key,family=i['family'],
             delta=i['delta'],patch=patch,controls=b.controls,supplemental=[],
             diagram=dict(drawing=key+'.md',blocks=b.blocks,edges=b.edges),
             population=out['population'],sources=out['sources'],analysis=key+'.md',
             experiment=dict(risk=risk,procedure=test,criterion=accept),
             calculations=[dict(subject=name,formula=expression,result=round(value,6),units=unit,assumptions=condition)],
             behavior=dict(timing=timing,startup=reset_start+' Allow 0.5 s after both rails stabilize.',
                           reset=reset,simultaneous=(sim+' '+extra).strip(),clipping=clip,inactive=idle,
                           failure=risk+' Disregard output on undervoltage, missing rail or short.',
                           recovery='Remove fault and power down to discharge. Restore both rails, wait for startup and repeat the experiment with the stated patch.',
                           impedance='High impedance wipers stay on front. Engine keeps timing capacitors and current nodes local. Cross buffered signals, protected supplies and filtered switch contacts only.',
                           depth_with_cable='Two boards, 10 mm shoulder, 12 mm posts. Allow 53 mm including plug and bend plus provisional 5 mm reserve. Check cable and engagement.',
                           processing=None))
    if s==30:
        row['calculations'].append(dict(subject='Loaded threshold span',formula='(4.691235 − 0.2)/2',
            result=2.245618,units='V',assumptions='5 V collector pull through 10 kΩ, 200 kΩ parallel 110 kΩ to Mid'))
    rails=limits(row,b.plan)
    check_circuit(row,i)
    API['reconcile'](row,b.plan)
    return row,b.plan,rails


def table(header,rows):
    def line(vals):
        return '| '+' | '.join(str(x).replace('|','&#124;') for x in vals)+' |'
    return '\n'.join([line(header),line(['---']*len(header))]+[line(r) for r in rows])


def audit(row):
    p=row['population']
    channels=p['channels']
    missing=sorted({l['mpn'] for l in p['lines'] if any(g['field']!='assembly' for g in l['gaps'])})
    return [len(row['controls']),p['fitted'],len(channels),
            sum(len(k['used']) for k in channels),sum(len(k['unused']) for k in channels),
            len(p['links']),len(p['lines']),len(missing)],missing


def report(row,name,rails):
    k=row['key']
    pop=row['population']
    d=row['diagram']
    edges=defaultdict(list)
    for e in d['edges']:
        edges[e['source'],e['destination'],e['kind']].append(e['signal'])
    data=row['experiment']
    total,missing=audit(row)
    flag=('**Warm rail screen exceeded.** Do not advance without reducing demand or reviewing protection.'
          if max(rails)>=96 else 'Within the 96 mA arithmetic screen only. Check actual hot current and inrush.')
    return '\n\n'.join([f'# {name} · {k}',row['patch'],
        f'**Physical hold · tests NOT RUN.** [Design and component evidence](engineering.md#{k[:4].lower()}) · [Grouped population]({k}-bom.md) · [Expanded CSV]({k}.csv)',
        '## Playing states',
        table(['Condition','Response'],[(x.replace('_',' ').capitalize(),v) for x,v in row['behavior'].items() if v]),
        '## Signal flow',
        '\n'.join(['```mermaid','flowchart LR']+
            [f'  {x["id"]}["{x["id"]} · {x["domain"]} · {x["board"]}"]' for x in d['blocks']]+
            [f'  {a} -->|"{", ".join(z)} · {kind}"| {b}' for (a,b,kind),z in edges.items()]+['```']),
        table(['Block','Purpose','Operation','Topology','Instances'],
              [[x['id'],x['purpose'],x['behavior'],x['topology'],len(x['instances'])] for x in d['blocks']]),
        table(['Pair','Mates','Contacts in order'],[[l['id'],l['first']+' ↔ '+l['second'],
            ', '.join(l['signals']+['NC']*(3-len(l['signals'])))] for l in pop['links']]),
        '## Interface',
        'ID retains the physical role and original legend. Toggle meanings run from open to grounded sense. Verify lever direction before print.',
        table(['ID','Print','Role','Action','Priority','Range','Default or normal','Load','States or lamp','Instance'],
              [[c['id'],c['label'],c['role'],c['function'],c['priority'],c['range'],c['normal'],c['load'],
                ' → '.join(c['states']) or c['lamp'] or '—',c['instance']] for c in row['controls']]),
        '## Calculated checks',flag,
        table(['Quantity','Calculation','Result','Assumption'],[[x['subject'],x['formula'],
               str(x['result'])+' '+x['units'],x['assumptions']] for x in row['calculations']]),
        '## First rejection test',data['risk'],data['procedure'],'Proposed pass condition — '+data['criterion'],
        '## Allocation',
        f'{total[1]} proposed fitted parts. All {total[6]} groups have an open assembly route. Additional open fields affect '+', '.join(missing)+'. See the expanded CSV for their consequences and resolution.',
        table(['Package','Active sections','Parked sections','Bypass'],[[x['instance']]+
            [' · '.join(y['slot']+' '+y['function'] for y in x[q]) or '—' for q in ['used','unused']]+
            [', '.join(x['bypass'])] for x in pop['channels']])])+'\n'


def main(check):
    titles,identities=catalog()
    rows,plans,front,summary=[],{},{},[]
    def save(name,s):
        path=ROOT/name
        if check:
            if s.encode()!=path.read_bytes():raise ValueError(name+' drift')
        else:
            path.write_bytes(s.encode())
    for i in identities.values():
        if i['circuit_group']!='C06':continue
        row,plan,rails=create(i)
        key=i['key']
        rows.append(row)
        plans[key]=plan
        name=titles[key[:4]]
        lines={c:l for l in row['population']['lines'] for c in l['controls']}
        front[key]=[dict(**x,mpn=lines[x['id']]['mpn'],code=lines[x['id']]['order_code']) for x in row['controls']]
        save(key+'.md',report(row,name,rails))
        save(key+'.csv',API['expanded_csv'](row))
        save(key+'-bom.md',API['table'](row))
        summary.append([f'[{key}]({key}.md)',name,*audit(row)[0],*rails,'Over' if max(rails)>=96 else 'Within'])
    for name,data in [('recipes',plans),('records',rows),('interfaces',front)]:
        save(name+'.json',json.dumps(data,ensure_ascii=False,indent=1)+'\n')
    summary=table(['Version','Instrument','Front','Fitted','ICs','Active','Idle','Pairs','Groups','Gaps','+12','−12','96 mA'],summary)
    save('README.md','''# Tone sources · circuits and proposed parts

Choose a row to follow the gesture through its states, signal flow, proposed population and first rejection test. Core, A and B are independent instruments. Compact and Play use the same parts for a given instrument.

**Physical hold. Hardware tests NOT RUN.** Rail columns are calculated mA magnitudes. “Over” fails the preliminary warm protection screen. Active and idle count IC sections. Every group still needs assembly verification. Gaps counts distinct part numbers with open fields beyond assembly.

'''+summary+'''

[Design rationale and evidence](engineering.md) · [Front assignments](interfaces.json) · [Full records](records.json) · [Independent build plans](recipes.json) · [Local identities](identities.json)

Edit the panel assignments in front.py, retaining each original key. Physical roles and candidate parts apply to either layout. Each CSV row represents one proposed installed package. Group quantity is descriptive. Finishing items and hardware are separate in the population tables. No purchase, placement or release is authorized.

Run from the repository root. Omit --check only to regenerate this directory.

```sh
python3 -B -m prototype.C06.build --check
python3 -B -m prototype.C06.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C06
```
''')
    print(summary)


if __name__=='__main__':
    main(sys.argv[1:]==['--check'])
