"""Regenerate this group from the authored paths, independent needs and operating hypotheses."""
import json
import sys
from pathlib import Path
from collections import Counter,defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from prototype.shared.contract import catalog
from prototype.shared.circuits import check_circuit
from ledger import ROOT,API,Bank
from paths import PATHS
from studies import study

def save(name,data):
    if not isinstance(data,str):
        data=json.dumps(data,ensure_ascii=False,indent=1)+'\n'
    p=ROOT/name
    if '--check' in sys.argv:
        if p.read_bytes()!=data.encode():raise ValueError(name+' drift')
    else:p.write_text(data,encoding='utf-8')

def table(columns,items):
    def render(values):
        return '| '+' | '.join(str(v).replace('|','&#124;') for v in values)+' |'
    return '\n'.join([render(columns),render(['---']*len(columns))]+[render(row) for row in items])

def budget(r):
    p=r['population']
    ids={x:l['mpn'] for l in p['lines'] for x in l['instances']}
    count=Counter(ids[c['instance']] for c in p['channels'])
    def current(code,mA):return count[code]*mA
    amps=current('OPA4197IPWR',6)+current('OPA4991IPWR',3)
    both=amps+current('SSI2164S-TU',8)+current('AD633ARZ',6)+current('TMUX6112PWR',.1)
    logic=current('UA78L05ACDR',20)
    high=1.2+current('LM393BIPWR',.8)+logic
    knobs=Counter(c['id'][0] for c in r['controls'])
    lit=sum(c['lamp'] is not None and 'position' in c['lamp'] for c in r['controls'])
    ref=round(.625*lit+1.25*knobs['b']+.063*knobs['k']+.6,3)
    lamps=round(2.35*lit+4.2*(knobs['s']-lit),2)
    # Reserve the full LED reverse half-cycle on audio tracks, ground returns on position meters.
    plus=round(both+high+ref+lamps+10,2)
    minus=round(both+1.25*knobs['b']+4.2*(knobs['s']-lit)+10,2)
    for label,value,formula in [('Positive rail',plus,f'{both:g} + {high:g} + {ref:g} + {lamps:g} + 10'),
                                 ('Negative magnitude',minus,f"{both:g} + {1.25*knobs['b']:g} + {4.2*(knobs['s']-lit):g} + 10")]:
        r['calculations'].append(dict(subject=label,result=value,formula=formula,units='mA',assumptions='Proposed package and load envelope in engineering.md, no short'))
    return plus,minus,ref,lamps,logic

def generate():
    names,ids=catalog()
    rows,plans,manifest,summary=[],{}, {},[]
    for key,info in ids.items():
        if info['circuit_group']!='C08':continue
        d=Bank(key,info)
        PATHS[int(key[1:4])](d)
        out=d.pack()
        p=out['population']
        patch,note,behavior,calc,experiment=study(key)
        for n in p['needs']:d.blocks[n['block']]['instances'].append(n['id'])
        for c in d.controls.values():c['instance']=out['front'][c['id']]
        blocks=list(d.blocks.values())
        r=dict(version=1,scope='proposal',hold=True,tests='NOT RUN',key=key,family=info['family'],
               delta=info['delta'],patch=patch,controls=[d.controls[x] for x in info['controls']],supplemental=[],
               diagram=dict(drawing=key+'.md',blocks=blocks,edges=d.edges),behavior=behavior,calculations=calc,
               experiment=experiment,population=p,sources=out['sources'],analysis=key+'.md')
        pos,neg,ref,lamp,logic=budget(r)
        flag='HOLD above 96 mA' if max(pos,neg)>96 else 'Below 96 mA screen only'
        check_circuit(r,info)
        API['reconcile'](r,d.plan)
        rows.append(r)
        plans[key]=d.plan
        lines={i:l for l in p['lines'] for i in l['instances']}
        opts=[dict(**c,proposed_part=lines[c['instance']]['mpn'],order_code=lines[c['instance']]['order_code']) for c in r['controls']]
        manifest[key]=dict(controls=opts,delta=info['delta'],supplemental=[],hold=True,arrangements=['Compact','Play'])
        save(key+'.csv',API['expanded_csv'](r))
        save(key+'-bom.md',API['table'](r))
        ch=p['channels']
        used=sum(len(x['used']) for x in ch)
        total=sum(x['capacity'] for x in ch)
        missing=sum(l['qty'] for l in p['lines'] if not l['order_code'])
        exception=Counter()
        for l in p['lines']:
            if l['assembly']!='standard':exception[l['assembly']]+=l['qty']
        exc=', '.join(f'{k} {v}' for k,v in sorted(exception.items())) or 'none'
        summary.append([f'[{key}]({key}.md)',len(opts),p['fitted'],len(ch),f'{used}/{total}',len(p['links']),missing,exc,pos,neg,flag])
        drawing=['flowchart LR']
        for v in blocks:drawing.append(f'  {v["id"]}["{v["purpose"]} · {v["board"]}"]')
        groups=defaultdict(list)
        for e in d.edges:groups[e['source'],e['destination'],e['kind'],e['link']].append(e['signal'])
        for (x,y,kind,link),signals in groups.items():
            label=' '.join(signals)+' · '+kind+(' '+link if link else '')
            drawing.append(f'  {x} -->|"{label}"| {y}')
        title=names[key[:4]]
        if isinstance(title,dict):title=title['name']
        text=[f'# {key} · {title}',patch,
              f'**Physical hold · hardware NOT RUN.** One instrument with either front. [Grouped parts]({key}-bom.md) · [Expanded obligations]({key}.csv) · [Electrical assumptions](engineering.md)',
              '## Playing surface',table(['Source','Legend','Function','Range or throws','Normal','Load or lamp','Priority','Part'],
                [(c['id'],c['label'],c['function'],c['range']+' '+' → '.join(c['states']),c['normal'],c['lamp'] or c['load'],c['priority'],c['proposed_part']) for c in opts]),
              '## Signal and supply paths','\x60\x60\x60mermaid\n'+'\n'.join(drawing)+'\n\x60\x60\x60',
              table(['Block','Domain','Purpose','Operation','Topology'],[(v['id'],v['domain'],v['purpose'],v['behavior'],v['topology']) for v in blocks]),
              note,'## Operating states',table(['Condition','Proposed response'],[(k.replace('_',' ').title(),v) for k,v in behavior.items() if v]),
              '## Calculated limits',table(['Quantity','Calculation','Result','Conditions'],[(c['subject'],c['formula'],str(c['result'])+' '+c['units'],c['assumptions']) for c in calc]),
              f'**{flag}.** Reference load allowance {ref:g} mA, lamps {lamp:g} mA, regulator including overhead {logic:g} mA. Screen every sustained fault separately. Recheck hot hold before any physical step.',
              '## Experiment · NOT RUN',experiment['risk'],experiment['procedure'],f"Proposed pass condition — {experiment['criterion']}",
              '## Physical accounting',
              f"{p['fitted']} proposed items, {len(ch)} IC packages, {used}/{total} assigned slots, {len(opts)} controls and {len(p['links'])} connector pairs. Missing exact order codes on {missing} items. Routes outside Standard include {exc}.",
              table(['Pair','Front','Engine','Contacts in order'],[(x['id'],x['first'],x['second'],' / '.join(x['signals']+['NC']*(3-len(x['signals'])))) for x in p['links']]),
              table(['Package','Part','Used slots','Parked slots','Bypass IDs'],[(a['instance'],lines[a['instance']]['mpn'],*[' · '.join(z['slot']+' '+z['function'] for z in a[field]) or '—' for field in ('used','unused')],', '.join(a['bypass'])) for a in ch]),
              '## Open evidence by identity']
        gaps=defaultdict(set)
        for l in p['lines']:
            for g in l['gaps']:gaps[l['mpn']].add(g['field']+' — '+g['consequence']+' '+g['resolve'])
        text.append(table(['Candidate','Unresolved fields and next checks'],[(m,' '.join(sorted(g))) for m,g in sorted(gaps.items())]))
        save(key+'.md','\n\n'.join(text)+'\n')
    save('records.json',rows)
    save('interfaces.json',manifest)
    save('recipes.json',plans)
    stats=table(['Option','Front','Fitted','ICs','Used/all','Pairs','Missing code','Other routes','+mA','−mA magnitude','Hot PTC'],summary)
    print(stats)
    save('README.md','''# Five ways to change timbre

Use the option links to compare gestures, operating limits, experiments and parts. These are quantity-one proposals for either panel. Hardware tests are **NOT RUN**. Every option stays on physical hold. Counts across alternatives are audit totals only.

'''+stats+'''

[Engineering decisions and source review](engineering.md) · [Panel handoff](interfaces.json) · [Independent needs plans](recipes.json) · [Expanded circuits](records.json) · [Local candidate evidence](components.json)

The panel handoff retains every original key and legend. Edit the authored control definitions in paths.py and regenerate after review. No added indicators or trims. Keep the two versions of each front electrically identical. A and B each start from Core. The two choices of panel are independent of the circuit changes.

Run `python3 -B prototype/C08/build.py` to regenerate, or add `--check` for a byte comparison. Run `python3 -B prototype/C08/test.py` for arithmetic and failure probes. Validate with `python3 prototype/circuit-tools/test.py` and `python3 prototype/shared/check.py --circuit C08`. The latter checks only these 15 records.
''')
if __name__=='__main__':generate()
