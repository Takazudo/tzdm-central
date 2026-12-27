"""Analog building blocks. Calls describe individual terminal and load obligations."""
from functools import cache
from pathlib import Path
from prototype.C07.parts import Voice
from prototype.shared.contract import decode, require
from .low_power import selection


@cache
def resistor_listing(mpn, order_code, maker, package):
    """Cite the owner's linkable evidence for the LCSC identity in the proposal."""
    root=Path(__file__).resolve().parents[2]
    owner=root/'.claude/skills/component-yageo-rc-l-resistors'
    policy=decode((root/'circuit/publication/selection.json').read_text())
    record='rec-'+mpn.lower()
    fact_id='fact-'+mpn.lower()+'-lcsc-identity'
    fact,=[f for f in decode((owner/'facts.json').read_text())['facts'] if f['fact_id']==fact_id]
    sid=fact['source_id']
    src,=[s for s in decode((owner/'sources.json').read_text())['sources'] if s['source_id']==sid]
    require(record==fact['record_id']==src['record_id'] and record in policy['recordIds']
            and sid in policy['sourceIds'] and sid in policy['linkableSourceIds'],
            mpn+' needs a reviewed public listing')
    identity=fact['value']
    fields=decode(src['evidence_extract'])
    require(src['availability']=='AVAILABLE' and src['authority_class']=='DISTRIBUTOR_IDENTITY'
            and fact['verdict']=='CONFIRMED - distributor identity only'
            and order_code==identity['lcsc']==src['document_number']==fields['componentCode']
            and maker==identity['manufacturer']==fields['componentBrandEn']
            and mpn==identity['mpn']==fields['componentModelEn']
            and package==fields['componentSpecificationEn'], mpn+' distributor identity mismatch')
    return dict(url=src['authoritative_url'], revision=src['revision'], date=src['retrieval_date'],
                locator=src['document_title']+' · '+fact_id+' · '+sid)


class Weather(Voice):
    def part(self,key,block,code,kind,role,terminals,**params):
        super().part(key,block,code,kind,role,terminals,**params)
        if code in ('R24','R470','R499k'):
            row=self.plan['local'][-1]
            item=row['selection']
            if code in ('R470','R499k'):
                listing,=[s for s in row['sources'] if s['id']=='voice-'+code+'order']
                listing.update(resistor_listing(item['mpn'],item['order_code'],item['manufacturer'],item['package']))
            fields='manufacturer mpn package suffix value_spec tolerance rating'.split()
            row['sources'].append(dict(id='rc-'+code,authority='manufacturer',
                url='https://www.yageogroup.com/content/datasheet/asset/file/pyu-rc_group_51_rohs_l',
                revision='PYu-RC_Group_51_RoHS_L V.14',date='2026-12-27',
                locator='Ordering fields p 2, dimensions p 4, RC0603 standard power Table 2 p 5',
                conditions=' · '.join(k+'='+item[k] for k in fields)+' · 07 standard power, F tolerance, within E24 or E96 range',
                verdict='PASS - primary-source confirmed'))
            item['gaps']=[g for g in item['gaps'] if g['field']!='manufacturer evidence']

    def pack(self):
        # Group precision jobs first, then allocate low-current quads only to
        # packages with no precision obligations. All quad terminal maps coincide.
        precise={'ERROR','PATH','centre','minusHome','centred','shift','X','Y','Z','dx','dy','dz','constant','zero'}
        for (block,kind),jobs in self.jobs.items():
            if kind=='amp':
                jobs.sort(key=lambda j:j.split()[0] not in precise)
        super().pack()
        for entry in self.plan['local']:
            if entry['selection']['mpn']!='OPA4197IPWR':
                continue
            if any(job['function'].split()[0] in precise for job in entry['allocation']['used']):
                continue
            if ('path','amp') in self.jobs and any(j.startswith('trial ') for j in self.jobs['path','amp']):
                continue
            entry['selection'],entry['sources']=selection()

    def invsum(self, name, *signals, r="R100"):
        return self.invert(name, [(s,r) for s in signals], r)

    def diff(self, name, a, b):
        self.rc(name+"plus", "R100", a+" to "+name+" plus", 12)
        self.rc(name+"base", "R100", name+" plus to GND", 6)
        self.rc(name+"minus", "R100", b+" to "+name+" minus", 12)
        self.rc(name+"fb", "R100", name+" to minus", 12)
        return self.amp(name, name+" plus", name+" minus")

    def above(self, key, a, b, bipolar=True):
        # Equal legs make room for negative signals at ground-referenced LM393B inputs.
        if bipolar:
            for tag,src in [('P',a),('N',b)]:
                for j,x in enumerate((src, '+REF', '+REF')):
                    self.rc(key+tag+str(j),'R100',x+' to '+key+tag,15)
            a,b=key+'P',key+'N'
        return self.comparator(key,a,b)

    def source(self):
        self.job("noise","White pulses into WHITEband, pink unused")
        self.part("carrier","path","socket","socket","Replaceable noise source",
                  "Pins 1…8 straight through, orient to pin 1", installed="pathnoise1")
        self.filter("WHITEband","white pin 3","R10","C1")
        self.filter("WHITE","WHITEband","R1M","C100",high=True)

    def memory(self, name, src, track):
        for suffix,contact,signal in [('write',track,src),('clear','STOP','GND')]:
            self.rc(name+suffix,'R15',signal+' to '+name+suffix+' source',18)
            self.mux(name+suffix+' source',contact,name+' cap')
        self.part(name+'store','path','laneStore','passive','Sample memory',
                  name+' cap to GND',limits={'V':50},stress=10)
        return self.amp(name,name+' cap')

    def admission(self, final, ready=None):
        # A held trigger cannot pass through the gate when a cycle finishes.
        data=self.gate('notbusy',self.neg(ready)) if ready else '5V'
        self.reg('busy',data,'TRIG',self.both('RUN','notdone'))
        self.phase('not'+final,'done','R37','C10')
        return 'busy'

    def window(self, name, event, control, r='R1M'):
        """Switch off the feed during discharge. Require both time and voltage clearance."""
        self.rc(name+'feed',r,'+REF to '+name+' charge',5.1)
        self.mux(name+' charge',name,name+' ramp')
        self.rc(name+'drain','R15',name+' ramp to '+name+' sink',5.1)
        self.mux(name+' sink','not'+name,'GND')
        self.rc(name+'cap','C1u',name+' ramp to ground')
        self.level(name+'level',control)
        self.amp(name+'read',name+' ramp')
        ok=self.above(name+'early',name+'level',name+'read',False)
        # Empty falls well before expiry, bridging the delay to the guard pulse.
        self.rc(name+'top','R100','+REF to '+name+' threshold')
        self.rc(name+'base','R1',name+' threshold to GND',.1)
        empty=self.above(name+'empty',name+' threshold',name+'read',False)
        guard=self.phase('not'+name,name+'guard','R24','C1u')
        blocked=self.gate(empty,self.neg(guard))
        if name!='rest':
            self.gate(blocked,blocked,name+'Ready')
        # REST clocks directly on contact. Sample permission on that edge only.
        # Q feedback keeps another hit from truncating an active rest.
        data=self.gate('notrest',blocked) if name=='rest' else '5V'
        self.reg(name,data,event,self.both('RUN',ok))
        return name

    def level(self, name, control):
        # 1:1:1 control, reference and ground, always separated from both rails
        for j,x in enumerate((control,'+REF','GND')):
            self.rc(name+str(j),'R100',x+' to '+name+' tap')
        return self.amp(name,name+' tap')

    def phase(self, event, name, r='R37',c='C100'):
        # Q recovery clears only its own request. A static high at RUN is not an edge.
        req=name+'request'
        self.reg(req,'5V',event,self.both('RUN',self.neg(name+'ack')))
        self.timer(name,req,r,c)
        self.delay(name,name+'ack')
        return name

    def steering(self, name, target, control):
        # Buffer the OTA side so the error network cannot shunt the state.
        self.amp(name+'sense',name+' damping')
        self.rc(name+'feedback','R10',name+'sense to '+name+' feedback')
        self.rc(name+'comp','C10',name+'steer to '+name+' feedback',18)
        self.amp(name+'steer',target,name+' feedback')
        self.rc(name+'feed','R100',name+'steer to '+name+' positive',12)
        for side in ('positive','negative'):
            self.rc(name+side,'R470',name+' '+side+' to GND',0.2)
        self.rc(name+'abc','R1M',control+' to '+name+' IABC',18)
        self.job('ota',name+' IABC, diode open, + positive and − negative of '+name+
                 ', current to '+name+' damping, both buffer pins open')
        self.rc(name+'damp','R22',name+' damping to '+name+' node',2)
        self.rc(name+'state','C1u',name+' node to GND',10)
        self.amp(name,name+' node')
        return name

    def current(self,name,signal,bias,dest,enable):
        """Transconductance into an inverting integrator, shunted during holds."""
        self.rc(name+'ia','R100',bias+' to '+name+' IABC',20)
        self.rc(name+'sense','R499k' if dest=='ERROR' else 'R100',signal+' to '+name+' plus',12)
        self.rc(name+'p','R1',name+' plus to GND',0.15)
        self.rc(name+'n','R1',name+' minus to GND',0.15)
        self.rc(name+'null','T20','1 −REF, 3 +REF, 2 '+name+' null wiper',10.1)
        self.rc(name+'trim','R499k',name+' null wiper to '+name+' minus',6)
        self.job('ota',name+' IABC, diode open, + and − at '+name+' plus and minus, I to '+
                 name+' current, both buffer pins open')
        self.mux(name+' current',enable,dest+' virtual ground')
        self.mux(name+' current',self.neg(enable),'GND')

    def integrate(self,name,initial='GND'):
        self.rc(name+'cap','C1u',name+' feedback to '+name+' virtual ground',12)
        self.rc(name+'start','R15',name+' to '+name+' reset feed',18)
        self.mux(name+' reset feed','STOP',name+' virtual ground')
        if initial!='GND':
            self.rc(name+'seed','R15',initial+' to '+name+' initial',6)
            self.mux(name+' initial','STOP',name+' virtual ground')
        self.amp(name,'GND',name+' virtual ground')
