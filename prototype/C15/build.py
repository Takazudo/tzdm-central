"""Emit the fifteen independent comparison sheets from reviewed recipe calls."""
import json
import sys
from collections import Counter
from pathlib import Path
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from prototype.C01.interface import finish
from prototype.C01.parts import API
from prototype.C01.build import table
from prototype.C07.build import report,summary
from .cells import Weather
from .front import GATES,panel
from .engines import ENGINES
from .studies import STORY,CASES,CHANGES

ROOT=Path(__file__).resolve().parent
TIMING={
71:'Continuous. Allow 5 s for the DC block. B rest lasts about 0.405…1.099 s and ignores new contacts until the 16.8 ms nominal guard ends and the ramp drains below 49.5 mV.',
72:'Rising edges up to 20 Hz. Nominal 2.618 ms capture, 262 µs wait, 262 µs decision guard and 2.618 ms copy. Ignore busy clocks.',
73:'First and second apertures each last about 2.618 ms. External ceiling 10 Hz or 4 Hz with delayed transfer. Drop busy edges, including B discharge guard until time and voltage qualify.',
74:'Continuous. Use RESET high ≥20 ms and allow 250 ms recovery. Coordinate limit automatically stretches clear. Allow 10 ms between clean peak crossings.',
75:'Asynchronous. Fixed blanking about 7 ms inside an adjustable dwell of roughly 40…110 ms. Add a nominal 16.8 ms discharge guard and require ramp below 49.5 mV before rechecking PUSH.'
}
WORST={
71:('Untrimmed input error referred to displacement','4 mV × 500',2,'V','OTA example before parallel leak. Verify null across bias range'),
72:('Residual on 8 V step','8000 exp(−1700 / ((1.515 + 0.36) × 105))',1.422,'mV','1.7 ms minimum required aperture, 105 nF and conditional 360 Ω switch'),
73:('Half-link RMS loss','20 log10(sqrt(0.5))',-3.0103,'dB','Equal independent inputs and ideal weighting, no loudness correction'),
74:('Z command error from product offset','2 × 50',100,'mV','Untrimmed ±15 V data. Much larger than launch command, screen at actual supply'),
75:('Highest ideal switching magnitude','5/2 + 5/2 + 5 × 5/10',7.5,'V','Allow full scale AC white transient before optional recoil')
}


def create(i):
    key=i['key']
    s=int(key[1:4])
    v=key.split('-')[1]
    ids=i['controls']
    purpose,topology,to_path,to_time,reset,ordering,clipping,inactive=STORY[s]
    change=CHANGES.get(key,'')
    patch,subject,formula,result,units,assumptions,risk,test,criterion=CASES[key]
    b=Weather()
    gates=GATES.intersection(ids)
    power=['VCC','VEE','GND','5V','+REF','-REF']+(['CREF'] if gates else [])
    b.block('rack','engine','power','Supply the two boards','Shrouded input and independent protected rails',
            'Series Schottky and PTC, reservoirs, 5 V regulator, precision positive reference and inverter')
    b.block('hands','front','mixed','Read '+', '.join(c[1:] for c in ids if c[0]!='o'),
            'Break switched normals on insertion. Keep wipers local','Protected followers, metered sliders and switch conditioning as listed')
    b.block('path','engine','mixed',purpose,(ordering+' '+change).strip(),topology)
    b.block('time','engine','logic','Arbitrate '+to_path,TIMING[s],
            'RC power clear and Schmitt NAND logic'+(' with registered decisions and timed events' if s in (72,73,75) or v=='A' and s==74 else ''))
    b.block('send','front','analog','Drive '+', '.join(c[1:] for c in ids if c[0]=='o'),
            'Isolate each cable separately','Split DC feedback on CV and simple series isolation on logic')
    for recipe in ['power','logic','reference']+(['threshold'] if gates else []):
        b.call(recipe,'rack',recipe)
    b.cross('rack','hands','supply',power)
    b.edge('hands','send','VCC VEE GND','supply')
    b.edge('rack','path',', '.join(power),'supply')
    b.edge('rack','time','5V GND','supply')
    b.edge('time','path',to_path,'logic')
    if s in (72,74,75) or s in (71,73) and v=='B':
        b.edge('path','time',to_time,'collector logic')
    if s==75:
        b.edge('path','time','PUSH through decision pair','event')
    panel(b,s,ids)
    ENGINES[s](b,v)
    b.pack()
    finish(b,ids)
    out=API['expand'](b.plan,{x['id']:x['board'] for x in b.blocks},key+'.csv')
    pop=out['population']
    for block in b.blocks:
        block['instances']=[n['id'] for n in pop['needs'] if n['block']==block['id']]
    for c in b.controls:
        c['instance']=out['front'][c['id']]
        if c['role']=='input':
            assert c['normal']==out['normals'][c['id']]
    behavior=dict(timing=TIMING[s],startup='Apply both rails with gates low. Allow 5 s for bias and initial state. Discard partial cycles.',
        reset=reset,simultaneous=(ordering+' '+change).strip(),clipping=clipping,inactive=inactive,
        failure=risk+' A rail dip invalidates the state.',
        recovery='Remove the offending input or load. Discharge both rails and POR before restart. Verify the initial state and repeat the test.',
        impedance='Keep capacitors, summing nodes and thresholds on engine, raw wipers and jack protection on front. Only conditioned signals and named normals cross.',
        depth_with_cable='Two boards. Allow 53 mm with cable plus 5 mm provisional clearance. Confirm bend, shroud, internal height and 12 mm mate engagement.',
        processing=None)
    row=dict(scope='proposal',version=1,key=key,family=i['family'],hold=True,tests='NOT RUN',
        delta=i['delta'],patch=patch,controls=b.controls,supplemental=[],
        diagram=dict(drawing=key+'.md',blocks=b.blocks,edges=b.edges),behavior=behavior,
        experiment=dict(risk=risk,procedure=test,criterion=criterion),population=pop,sources=out['sources'],
        analysis=key+'.md',calculations=[])
    def calc(subject,formula,result,units,assumptions):
        row['calculations'].append(dict(subject=subject,formula=formula,result=round(result,7),units=units,assumptions=assumptions))
    calc(subject,formula,result,units,assumptions)
    calc(*WORST[s])
    budget(row,calc)
    check_circuit(row,i)
    API['reconcile'](row,b.plan)
    return row,b.plan


def budget(row,calc):
    counts=Counter()
    for line in row['population']['lines']:
        counts[line['mpn']]+=line['qty']
    front=Counter(c['id'][0] for c in row['controls'])
    gate_count=sum(c['id'] in GATES for c in row['controls'])
    cmp=sum(len(a['used']) for a in row['population']['channels'] if a['instance'].startswith('pathcmp'))
    trim=counts['TC33X-2-203E']
    lamps=2.31*front['s']
    ref=.63*front['s']+.064*front['k']+1.26*front['b']+.68*trim+1.3
    logic=7+2+5*counts['NOISE2']+1.14*gate_count+.54*(cmp+front['t'])
    analog={'OPA4197IPWR':6,'OPA4990IPWR':.64,'LM13700MX/NOPB':5.4,'AD633ARZ-R7':6,
            'TMUX6112PWR':.05,'LM393BIPWR':1}
    shared=sum(counts[m]*a for m,a in analog.items())
    calc('Red meters',f"{front['s']} × 2.31",lamps,'mA','5.01 V and 2.178 kΩ, rounded upward')
    calc('Positive reference',f"{front['s']} × 0.63 + {front['k']} × 0.064 + {front['b']} × 1.26 + {trim} × 0.68 + 1.3",ref,'mA',
         'Track minimums, bipolar trims and divider allowance')
    calc('Package reserve',' + '.join(f'{counts[m]} × {a}' for m,a in analog.items() if counts[m]),shared,'mA',
         'Each rail, conservative mirrored comparator allowance. '+', '.join(m for m in analog if counts[m]))
    calc('Regulator input',f"7 + 2 + {counts['NOISE2']} × 5 + {gate_count} × 1.14 + {cmp+front['t']} × 0.54",logic,'mA',
         'Quiescence, logic and threshold allowance, provisional source, gate and collector or toggle pulls')
    calc('5 V heat','7 × 12 + (input − 7) × 7',84+(logic-7)*7,'mW','12 V upper rail ignoring feed loss')
    calc('Positive rail','Packages + regulator + meters + reference + 1.2 + 7',shared+logic+lamps+ref+8.2,'mA',
         'Active estimate. Verify 7 mA network and tip allocation plus reference quiescence')
    calc('Negative rail','Packages + reference + 7',shared+ref+7,'mA','Mirror full reference load to cover inverter and bipolar returns')
    assert logic<19.8 and ref<10,(row['key'],logic,ref)


def main(check):
    names,identities=catalog()
    rows,plans,totals,manifest=[],{},[],{}
    def save(name,content):
        path=ROOT/name
        if check:
            if content.encode()!=path.read_bytes():
                raise ValueError(name+' differs')
        else:
            path.write_text(content,encoding='utf-8')
    for i in identities.values():
        if i['circuit_group']!='C15':
            continue
        row,plan=create(i)
        key=row['key']
        rows.append(row)
        plans[key]=plan
        title=names[key[:4]]
        save(key+'.csv',API['expanded_csv'](row))
        save(key+'-bom.md',API['table'](row))
        save(key+'.md',report(row,title))
        parts={c:l for l in row['population']['lines'] for c in l['controls']}
        manifest[key]=[dict(**c,mpn=parts[c['id']]['mpn'],code=parts[c['id']]['order_code']) for c in row['controls']]
        totals.append([f'[{key}]({key}.md)',title]+summary(row)[0])
    for name,data in (('records',rows),('recipes',plans),('interfaces',manifest)):
        save(name+'.json',json.dumps(data,ensure_ascii=False,indent=1)+'\n')
    save('README.md',"""# Chance and chaos

Choose where uncertainty enters the patch. Tune a wandering pitch, redirect rejected notes, share the motion of two voices, explore a continuous orbit or let a noisy threshold switch a shade. The links follow a playing event through its controls and state changes to the proposed parts.

**Physical hold. Hardware tests NOT RUN.** Each row is one complete proposal with identical electrical content for Compact and Play. A and B independently modify Core. Read [design and sourcing limits](engineering.md) and [numerical checks](review.md) with every row. A rail estimate above 96 mA fails the conservative hot screen.

"""+table(['Version','Instrument','Front','Fitted','ICs','Used','Parked','Pairs','Groups','Open','+12 mA','−12 mA'],totals)+"""

Fitted includes each installed source and its separate socket. Pairs count board connectors. Open counts distinct part numbers flagged for manufacturer or suffix evidence. All assembly routes remain open. See each line for other limits and exact recovery actions.

[Editable panel handoff](interfaces.json) · [Standalone populations](records.json) · [Independent obligations](recipes.json)

Edit control copy in front.py, operating conditions in studies.py and electrical functions in cells.py and engines.py. From the repository root run the following commands, omitting `--check` to regenerate this directory.

```sh
python3 -B -m prototype.C15.build --check
python3 -B -m prototype.C15.test
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C15
```
""")
    print(len(rows),'versions,',sum(len(x['controls']) for x in rows),'interface mappings')


if __name__=='__main__':
    main(sys.argv[1:]==['--check'])
