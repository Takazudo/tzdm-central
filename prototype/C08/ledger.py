"""Physical obligations for one signal chain. A new Bank is used for every option."""
import json
from pathlib import Path
from runpy import run_path
from collections import defaultdict
from prototype.shared.contract import ROLES

ROOT = Path(__file__).resolve().parent
API = run_path(str(ROOT.parent / 'circuit-tools/validate.py'))
REGISTER = API['recipes']['PARTS']
PARTS = json.loads((ROOT/'components.json').read_text())
PASSIVES = dict(g='C105588', r='C122538', m='C105578', k='C110776', a='C98220', b='C105575',
                c='C114065', e='C99782', f='C4049550', h='C137714', j='C114662',
                p='C105620', q='C105622', z='C107054', n='C163508', t='C85973',
                u='C15849', d='C14663')
QUAD = ['1/2/3','7/6/5','8/9/10','14/13/12']
PARK = 'Plus grounded, local follower with isolated output'
FAMILY = {
 'amp': ('C2057327', QUAD, 'OUT/−/+, 4 VCC 11 VEE', PARK),
 'clamp': ('C2873620', QUAD, 'OUT/−/+, 4 VCC 11 VEE', PARK),
 'cell': ('SSI2164S-TU', ['2/3/4','7/6/5','10/11/12','15/14/13'],
          'I/EC/O, 1 open AB, 8 ground, 16 VCC 9 VEE', 'I, EC and O grounded'),
 'cmp': ('C2869777',['1/2/3','7/6/5'],'collector/−/+, 8 VCC 4 ground','Plus ground, minus +REF, collector open'),
 'mux': ('C2673384',['3/1/2','14/16/15','11/9/10','6/8/7'],
         'S/SEL/D, 13 VCC 4 VEE 5 ground 12 open','Ground S, D and select'),
 'nand': ('C132995',['1/2/3','4/5/6','9/10/8','12/13/11'],
          'A/B/Y, tie inputs together for inversion, 14 +5 V 7 ground','A and B ground, output open'),
 'bit': ('C6761',['1/2/3/4/5/6','13/12/11/10/9/8'],
         '/CLR,D,CLK,/PRE,Q,/Q open, 14 +5 V 7 ground','D, CLK low, async high, outputs open'),
 'multiply': ('AD',['7/8/1/2/4/5'],'X1/X2/Y1/Y2/Z/W, 6 VCC 3 VEE. SOIC only',''),
 'white': ('noise',['3'],'1 +5 V, 2/4/5/6/8 ground, 7 pink isolated. Insert into seat after rail test','')
}

class Bank:
    def __init__(self,key,info):
        self.key=key
        self.a=key.endswith('-A')
        self.b=key.endswith('-B')
        self.plan=dict(version=1,calls=[],local=[],extras=[])
        self.stages=defaultdict(list)
        self.blocks={}
        self.edges=[]
        self.crossings=[]
        self.controls={}
        self.expected=info['controls']
        self.block('rack','Protection and bias','Isolate polarity faults and establish quiet references',
                   'Shrouded ±12 V entry, Schottky and PTC per rail, bulk storage and ±5 V reference','power')
        self.block('face','Playing surface','Sense patch and movement, drive lamps and isolate cables',
                   'Buffered controls and protected tips. Cross only driven nodes.','mixed','front')
        self.call('power','rack','entry')
        self.call('reference','rack','bias')
        self.flow('rack','face','VCC VEE GND +REF -REF','power')
        for rail in ['VCC','VEE']:
            self.part('face','rail'+rail,'d',rail+' to ground at front arrival')
        if any(x in self.expected for x in ('iLOCK','iWHISP','iCLOCK','tLINK')) or key.startswith(('P038','P039')):
            self.call('logic','rack','five')
            # Keep the stock 100 ohm feed and add a second branch for the higher envelope.
            self.part('rack','feedParallel','g','VCC to regulator input, parallel with five.filter',1.27)
            self.part('rack','bleedHigh','j','5V regulator output to preload midpoint',5.25)
            self.part('rack','bleedLow','j','preload midpoint to ground',5.25)
            self.blocks['rack']['topology']+=' and 5 V logic with two 100 Ω parallel feeds and permanent 4.4 kΩ series preload.'
        if any(x in self.expected for x in ('iLOCK','iWHISP','iCLOCK')):
            self.call('threshold','face','trigger')
            self.flow('rack','face','5V','power')

    def block(self,i,purpose,behavior,topology,domain='analog',board='engine'):
        self.blocks[i]=dict(id=i,board=board,domain=domain,purpose=purpose,behavior=behavior,
                            topology=topology,instances=[])
        if i not in ('rack','face'):
            self.flow('rack',i,'VCC VEE GND','power')

    def flow(self,x,y,names,domain='analog'):
        for signal in names.split():
            item=dict(source=x,destination=y,signal=signal,kind=domain,output=x+'.'+signal,
                      input=y+'.'+signal,link=None)
            self.edges.append(item)
            if self.blocks[x]['board']!=self.blocks[y]['board']:
                self.crossings.append(item)

    def call(self,recipe,block,i,**kw):
        self.plan['calls'].append(dict(id=i,recipe=recipe,block=block,**kw))

    def local(self,block,i,code,kind,role,terminals,**kw):
        if code in REGISTER:
            fields,sources,gaps=API['candidate'](code)
            if any(s['verdict']=='CONFIRMED - distributor identity only' for s in sources):
                fields['assembly']='standard'
                fields['rationale']='Propose JLCPCB Standard using the dated code and reviewed package. Confirm process acceptance before use.'
                gaps=[g for g in gaps if g['field']!='assembly']
            fields['gaps']=gaps
        else:
            fields,sources=PARTS[code]
        self.plan['local'].append(dict(id=i,need=dict(id=i,block=block,kind=kind,role=role,terminals=terminals),
             reason=role+' for '+self.blocks[block]['purpose']+' outside the stock recipe',
             test='Exercise '+terminals+' against the signal and stress limits in '+self.key,
             selection=fields,sources=sources,**kw))

    def part(self,b,i,s,term,v=12):
        c=PASSIVES[s]
        limits=REGISTER[c]['limits'] if c in REGISTER else (
            dict(ohm=499,pct=1,W=.1,V=75) if s=='h' else dict(V=50))
        self.local(b,i,c,'passive',term,term,limits=limits,stress=v)

    def stage(self,b,what,fam='amp'):
        self.stages[self.blocks[b]['board'],fam].append((b,what))

    def buffer(self,b,x,y):
        self.stage(b,f'{y} follows {x} at plus, output to minus')

    def invert(self,b,y,inputs,fb='r',cap=None):
        """The characters in a resistance string denote series elements."""
        self.stage(b,f'{y} inverting sum of '+', '.join(inputs)+' with plus grounded')
        for j,(x,res) in enumerate(list(inputs.items())+[(y,fb)]):
            for k,r in enumerate(res):
                self.part(b,f'{y}R{j}_{k}',r,f'{x} to {y} minus, series {k+1}/{len(res)}')
        if cap:self.part(b,y+'Cf',cap,y+' to its minus, HF feedback')

    def divider(self,b,y,x,a,lo,c):
        for n,(node,res) in enumerate([(x,a),(lo,c)]):
            for k,r in enumerate(res):
                self.part(b,f'{y}D{n}_{k}',r,f'{node} to {y} tap, series {k+1}/{len(res)}')
        self.buffer(b,y+' tap',y)

    def diff(self,b,y,x,z):
        self.stage(b,f'{y} = {x} minus {z}, equal matched ratios')
        for n,(node,pin) in enumerate([(x,'plus'),('ground','plus'),(z,'minus'),(y,'minus')]):
            self.part(b,y+'R'+str(n),'r',node+' to '+y+' '+pin,24)

    def cell(self,b,y,x,ec,integrate=False,rin='b',rf='b'):
        self.stage(b,f'{y} from {x}, control {ec}, current to {y} minus','cell')
        for n,r in enumerate(rin):
            self.part(b,y+'In'+str(n),r,f'{x} to {y} cell input series {n+1}/{len(rin)}')
        self.part(b,y+'Stop','h',y+' current input to stability junction',1)
        self.part(b,y+'Stab','z',y+' stability junction to ground')
        self.stage(b,y+' transimpedance, plus ground, minus at current output')
        if integrate:
            self.part(b,y+'Int','n',y+' to minus, integration')
        else:
            self.part(b,y+'FB',rf,y+' to minus, conversion')
            self.part(b,y+'HF','p',y+' to minus, compensation')

    def front(self,c,b,description,scale,priority='live',ends=None,states=None,normal='0 V'):
        tag=c[0]
        role=ROLES[tag]
        lamp=None
        load='Buffered wiper'
        signal=c[1:]
        if tag=='i':
            gate=signal in ('LOCK','CLOCK','WHISP')
            custom={} if normal=='0 V' else dict(normal=normal,reason='Preserve square when second voice is absent')
            self.call('gate' if gate else 'input','face',c,control=c,**custom)
            load='100 kΩ to ground plus hysteresis path' if gate else '1 MΩ shunt, 4.7 kΩ sense'
            self.flow('face',b,signal,'logic' if gate else 'analog')
            priority='patch'
        elif tag=='o':
            self.call('audio','face',c,control=c)
            # Use a single driven conductor for a tap that also feeds a panel divider.
            tap={'EVEN':'E','ODD':'O','HIGH':'B3','BAND':'ORDER' if self.a else 'SLOPE',
                 'STAIR':'CODE' if self.a else 'linear','MIX':'BLEND',
                 'CLIP':'postOut' if self.a or self.b else 'hard'}.get(signal,signal)
            description+=' · driver takes '+tap
            if not any(edge['signal']==tap for edge in self.crossings):
                self.flow(b,'face',tap)
            load='1.5 kΩ source, ≥100 kΩ, ≤1 nF'
            normal='Continuous even when unloaded, normal isolated'
            priority='patch'
        elif c=='tLINK':
            # Passive lever in the receiver's own supply domain, no ± rail buffer.
            normal='SPLIT on open contact. Physical position wins when powered.'
            self.flow('rack','face','5V','power')
            self.local('face',c,'C908280','front',role,
                       '1 ground and 3 local 5V through separate 1 kΩ limits, 2 common returns LINK',control=c)
            for n,x in [('1','ground'),('3','5V')]:
                self.part('face','linkThrow'+n,'k',x+' to LINK throw '+n,5.25)
            self.part(b,'linkRest','a','LINK common to ground at receiver',5.25)
            self.part(b,'linkLimit','k','LINK common to tied Schmitt inputs',5.25)
            self.flow('face',b,'LINK','logic')
            load='10 kΩ pull-down, 1 kΩ per throw and 1 kΩ receiver series'
            priority='setup'
        elif tag=='t':
            normal=states[0]+' suggested at start, physical position wins'
            lo,hi=ends
            for n,x in enumerate(ends):
                if x not in ('ground','+REF'):self.flow(b,'face',x)
                self.part('face',c+'Protect'+str(n),'e',x+' to throw '+str(1+2*n),10)
            self.local('face',c,'C908280','front',role,f'1 {lo}, 3 {hi} through individual limits. 2 common to follower',control=c)
            self.part('face',c+'Rest','m',signal+' common to ground in break')
            self.buffer('face',signal+' common',signal)
            self.flow('face',b,signal,'mode')
            load='1 MΩ pull-down, 4.7 kΩ per throw'
            priority='setup'
        else:
            normal='Click for zero' if tag=='b' else 'Start down or fully anticlockwise'
            if ends:
                lo,hi=ends
                for x in ends:
                    if x!='ground':self.flow(b,'face',x)
                pins=f'1 low {lo}, 3 high {hi}, 2 wiper'
                if tag=='s':
                    pins+=', B anode driven, E cathode sensed, L isolated'
                    self.part('face',c+'Lamp','j',c+' E to ground',10)
                    self.local('face',c+'Reverse','C2500','discrete','reverse lamp return',c+' E to 1, B to 3, 2 isolated')
                    self.stage('face',c+' lamp plus buffered wiper, minus E, output B')
                    lamp='Positive wiper half cycles and DC. Dark at zero, 2.2 kΩ sense.'
                self.local('face',c,'C17590043' if tag=='s' else 'C5830005','front',role,pins,control=c)
                self.buffer('face',c+' wiper',signal)
                load=('10' if tag=='s' else '100')+' kΩ track between driven ends'
            else:
                self.call(dict(s='slider',k='knob',b='signed')[tag],'face',c,control=c)
                if tag=='s':
                    self.buffer('face',c+' wiper',signal)
                    lamp='Red position meter, 0–2.27 mA as raised. Does not follow external modulation.'
            self.flow('face',b,signal)
        self.controls[c]=dict(id=c,label=signal,role=role,role_alias=None,reason=None,function=description,
            priority=priority,range=scale,normal=normal,load=load,states=states or [],lamp=lamp,
            centre_zero=tag=='b',block='face',instance='unset')

    def pack(self):
        for (board,fam),jobs in self.stages.items():
            code,slots,pins,park=FAMILY[fam]
            for at in range(0,len(jobs),len(slots)):
                chunk=jobs[at:at+len(slots)]
                i=f'{board}_{fam}{at//len(slots)+1}'
                b=chunk[0][0]
                rails={}
                for rail in (['5V'] if fam in ('nand','bit','white') else ['VCC'] if fam=='cmp' else ['VCC','VEE']):
                    self.part(b,i+rail,'d',i+' '+rail+' local bypass to ground',5.25 if rail=='5V' else 12)
                    rails[rail]=i+rail
                alloc=dict(instance=i,capacity=len(slots),bypass=list(rails.values()),
                    used=[dict(slot=s,function=f'{j} / {job}') for s,(j,job) in zip(slots,chunk) if job],
                    unused=[dict(slot=s,function=park) for j,s in enumerate(slots) if j>=len(chunk) or chunk[j][1] is None])
                self.local(b,i,code,'ic',fam,pins,allocation=alloc,rails=rails,programming=None)
                if fam=='white':
                    self.local(b,'seat','C72129','socket','noise chip socket','Match 1–8 and notch to NOISE2',installed=i)
        # A front buffer can feed both a local track and an engine input.
        # Do not draw a fictitious output back from the engine on that conductor.
        driven={e['signal'] for e in self.crossings if e['source']=='face'}
        for edge in self.crossings.copy():
            if edge['signal'] in driven and edge['destination']=='face':
                self.crossings.remove(edge)
                self.edges.remove(edge)
        # A purely local signal never needs to travel through an otherwise idle pin.
        local={'P037-A':{'SLOPE'}, 'P038-Core':{'IN'},'P038-A':{'IN'},'P038-B':{'IN'},
               'P040-B':{'RETURN'}}
        if self.key.startswith('P039'):
            local[self.key]={'BLEND'}
        for edge in self.crossings.copy():
            if edge['signal'] in local.get(self.key,set()):
                self.edges.remove(edge)
                self.crossings.remove(edge)
        # Carry each unique crossing once. Vacant contacts remain isolated.
        nets=list(dict.fromkeys(e['signal'] for e in self.crossings))
        for k in range(0,len(nets),3):
            link='bus'+str(k//3+1)
            group=nets[k:k+3]
            for e in self.crossings:
                if e['signal'] in group:e['link']=link
            self.call('stack','face',link,other='rack',signals=group)
        def extra(i,desc,n,kind='mechanical',ids=None):
            if n:self.plan['extras'].append(dict(id=i,description=desc,category=kind,qty=n,controls=ids or []))
        for prefix,desc in [('kb','Jtung LS10125ZW knob'),('i','Black M6 fine nut'),('o','Red M6 fine nut'),
                            ('io','SUS304 jack washer 6 × 9 × 0.5 mm'),('t','Lever nut'),('t','Lever washer'),
                            ('t','1.4 mm lever spacer')]:
            keys=[k for k in self.expected if k[0] in prefix]
            extra('trim'+str(len(self.plan['extras'])),desc,len(keys),'finish',keys)
        extra('front','Grounded 1.5 mm black aluminium panel',1)
        extra('case','M3 rack fasteners',2)
        extra('support','12 mm insulating threaded standoffs, verify mated gap',4)
        extra('boards','M3 × 6 board screws, two per spacer',8)
        extra('lead','Keyed 10-to-16 power ribbon',1,'lead')
        assert self.controls.keys()==set(self.expected)
        return API['expand'](self.plan,{k:v['board'] for k,v in self.blocks.items()},self.key+'.csv')
