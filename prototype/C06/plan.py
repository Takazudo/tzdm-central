"""One expansion per independently specified version."""
from collections import Counter
from .parts import API,Tone
from .front import surface
from .voices import duet,packets,drawn
from .loops import pll,drone

BLOCKS={
 26:('Commit pair assignments','Delay the root wrap until the sampled controls settle',
     'Alternating register and gated one-shot','Generate three pitches','Sum currents into pin 15 on all three cores. Steer pin 6 on the two slaves and crossfade the buffered triangles.'),
 27:('Frame each syllable','Start the discharge before allowing a new attack',
     'One-shot and comparator window','Shape one carrier','Compare one shared age ramp with the end command. Convert remaining attack distance to exponential gain.'),
 28:('Choose an address','Prioritise the highest crossed boundary, then invert each bit',
     'Five thresholds per encoder and Schmitt inversions','Read and reconstruct','Resolve the address against a supply-proportional ladder. AC couple before the variable front filter.'),
 29:('Compare rising edges','Return the divided clock to comparator II',
     'VCO with synchronous modulo counter','Translate phase into pitch','Filter sourcing and sinking pulses. Return a variable proportion of correction through the front interpolator.'),
 30:('Change loop direction','Filter the lever before connecting the return',
     'Schmitt NAND and complement','Couple three ramps','Each comparator reverses its own OTA current. Add a bounded neighbour contribution at each integrating input.')}


def design(i):
    s,v=int(i['key'][1:4]),i['key'].split('-')[1]
    b=Tone()
    b.study=s
    tp,tb,tt,pp,pb=BLOCKS[s]
    b.block('rack','engine','power','Protect and derive rails','Shroud and protect each polarity, regulate local logic','Series Schottky and PTC, 5 V linear regulator')
    b.block('hands','front','mixed','Read '+', '.join(x[1:] for x in i['controls'] if x[0]!='o'),
            'Buffer jacks and tracks. Meter physical travel separately.','REF5050 and inverter, switched jacks, clamp pairs, followers and local filters')
    b.block('time','engine','logic' if s!=29 else 'mixed',tp,tb,tt)
    b.block('path','engine','mixed',pp,pb,['Three AS3340AD, SSI2164 blend','Two AS3340AD, reset RC and SSI2164','AS3340AD, LM393B and 4051','Active lead-lag loop and tracking mixer','LM13700 current integrators, shared SSI2164'][s-26])
    b.block('send','front','analog','Drive '+', '.join(x[1:] for x in i['controls'] if x[0]=='o'),
            'Drive one cable per jack','Audio followers with 1.5 kΩ out of loop')
    for op in ('power','logic','reference'):
        b.call(op,'hands' if op=='reference' else 'rack',op)
    if set(i['controls']) & {'iSKIP','iHOLD','iRESET'}:
        b.call('threshold','rack','threshold')
    b.edge('rack','time','5V and GND','supply')
    b.edge('rack','path','VCC, VEE, 5V, GND','supply')
    surface(b,s,v,i['controls'])
    if s!=30:b.run()
    {26:duet,27:packets,28:drawn,29:pll,30:drone}[s](b,v)
    b.pack()
    out=API['expand'](b.plan,{x['id']:x['board'] for x in b.blocks},i['key']+'.csv')
    for x in b.blocks:
        x['instances']=[p['id'] for p in out['population']['needs'] if p['block']==x['id']]
    for c in b.controls:
        c['instance']=out['front'][c['id']]
    return b,out


def quantities(pop):
    counts=Counter()
    for line in pop['lines']:
        counts[line['mpn']]+=line['qty']
    return counts


if __name__=='__main__':
    from prototype.shared.contract import catalog
    for i in catalog()[1].values():
        if i['circuit_group']=='C06':
            b,out=design(i)
            pop=out['population']
            print(i['key'],pop['fitted'],{k:v for k,v in quantities(pop).items() if k.startswith(('OPA','LM','SSI','SN','CD','AS33'))},flush=True)
