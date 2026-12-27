"""The three pitch-based instruments. Only the pitch engine is common."""
from .parts import Tone

LOGIC=[('5V','C100',5.3)]


def oscillator(b,name,ratio=None,cv=None,sync=None,fm=None):
    def rc(tag,val,ends,volts=12):
        b.rc(name+tag,val,name+' '+ends,volts)
    b.chip(name+'Core','C9900110722',
           '16 VCC, 3 N5, 12 GND, 4 pulse open, 5 ground fixed width, 9 internal bias only. '
           '1/2/14 calibration, 7 HF, 11 timing, 15 pitch, 13 linear, 8 saw, 10 triangle. '
           +('6 shaped '+sync if sync else '6 open, no external sync'),
           [('1',name+' oscillator')],[('VCC','C100',12),('N5','C100',5.3)])
    for tag,val,ends,volts in [
        ('Rz','R24','pin 1 to temperature trim',6),('Rt','R5760','pin 2 to N5',2),
        ('Rs','R1500','pin 14 to scale trim',4),('Hf','R1M','HF wiper to 15',12),
        ('Lin','R1200','VCC to 13',12),('Ct','C1','11 to GND',12),
        ('Freq','R200','FREQ to 15',6),('Tune','R2490','TUNE to 15',6),
        ('Pitch','R100','PITCH to 15',12),('Bias','R499','+REF to 15',6),
        ('Base','R499','base wiper to 15',6)]:
        rc(tag,val,ends,volts)
    for pin in ('13','15'):
        rc('R'+pin,'R470',pin+' to damping junction '+pin,2)
        rc('C'+pin,'C10','damping junction '+pin+' to GND')
    for tag,code,ends in [
        ('Temp','C719176','1 and 2 N5, 3 temperature trim'),
        ('Scale','C720649','1 and 2 GND, 3 scale trim'),
        ('Track','C720648','1 GND, 2 HF wiper, 3 pin 7'),
        ('Zero','C719176','1 GND, 2 base wiper, 3 +REF')]:
        b.part(name+tag,'path',code,'other',name+' internal calibration '+tag,ends)
    if ratio:
        rc('Ratio','R200',ratio+' to 15',6)
        rc('Mod','R200',cv+' to 15')
        if ratio=='VOWEL':rc('Oct','R499','+REF to 15 for carrier octave',6)
    if fm:
        rc('X','R1M',fm+' to linear pin 13')
    if sync:
        # Fast positive edge, controlled trailing slope to discourage a second hit.
        b.rc(name+'Limit','R15',sync+' to '+name+' attack diode',6)
        b.diodes(name+'Attack',name+' attack diode',name+'Peak','open')
        rc('Decay','R100','Peak to GND',6)
        rc('Slew','C1','Peak to GND',6)
        b.amp(name+'Driver',name+'Peak')
        rc('SyncR','R15k','Driver to coupling capacitor')
        rc('SyncC','C1','coupling capacitor to 6')
    if name in ('ROOT','BASE','RAMP'):
        b.amp(name+'Saw',name+' pin 8')
        b.invert(name,[(name+'Saw','R100'),('minusThird','R100')])
    else:
        b.invert(name,[(name+' pin 10','R100'),('minusThird','R200')])


def arm(b,raw,event):
    # The 221 can trigger on /CLR release. Hold B low until low was seen
    # after the RUN recovery delay. Repeated idle clocks only reload a one.
    b.delay('RUN','Ready')
    idle=b.both('Ready',b.neg(raw))
    b.reg('Armed','5V',idle)
    n=b.gate('Armed',raw)
    return b.gate(n,n,event)


def engine(b,root):
    b.chip('minus5','C7374','1 N5, 2/3/6/7 VEE, 5 GND, 4/8 open',
           [('1','Dedicated negative oscillator rail')],[('VEE','C1u',12),('N5','C1u',5.3)],'rack')
    b.edge('rack','path','N5','regulated negative')
    b.amp('Third',b.pair('Div3','R20','R10','VCC'))
    b.invert('minusThird',[('Third','R100')])
    oscillator(b,root,sync='Fire' if root=='RAMP' else None)
    if root!='RAMP':
        b.comparator('Cycle','Third',root+'Saw')
        b.edge('path','time','Cycle','5 V collector, rising on saw wrap')
        b.gate(b.neg('Cycle'),b.neg('Cycle'),'RawBeat')
        arm(b,'RawBeat','Beat')


def positive(b,name,src):
    """Half-wave follower, feedback taken after diode."""
    b.amp(name+'Driver',src,name)
    b.diodes(name+'Diode',name+'Driver',name,'open')
    b.rc(name+'Load','R10',name+' to GND',8)
    return name


def blend(b,left,right,out):
    # Clamp the negative half of each opposite gain command to unity gain.
    b.invert('Balance',[('BLEND','R100'),('-REF','R200')])
    b.invert('Opposite',[('Balance','R100')])
    b.vca(left,positive(b,'FadeL','Opposite'),out+'Bus','R100')
    b.vca(right,positive(b,'FadeR','Balance'),out+'Bus','R100')
    b.receiver(out)


def duet(b,v):
    engine(b,'ROOT')
    b.reg('Even','notEven','Beat')
    b.reg('All','BOTH','Beat')
    if v=='A':
        b.reg('SkipNow','SKIP','Beat')
        b.reg('SkipLast','SkipNow','Beat')
        allow=b.neg(b.both('SkipNow','notSkipLast'))
    else:
        allow='RUN'
    b.delay('Beat','Late','R10','C1')
    b.timer('Strobe',b.both('Beat','Late'),'R37','C1')
    for name,q,other in [('A','Even','B'),('B','notEven','A')]:
        fire=b.both(b.both('Strobe',allow),b.either('All',q))
        b.edge('time','path',fire+' to '+name,'steered positive reset')
        oscillator(b,name,'RATIO'+name,name+'-CV',fire,'from'+other if v=='B' else None)
    blend(b,'A','B','PAIR')
    if v=='B':
        b.invert('CrossLoss',[('CROSS','R100'),('-REF','R100')],'R51')
        for name in 'AB':
            b.vca(name,'CrossLoss','from'+name+'Bus')
            b.receiver('from'+name)


def packets(b,v):
    engine(b,'BASE')
    b.delay('Beat','Late')
    b.timer('Clear',b.both('Beat','Late'),'R100','C10')
    oscillator(b,'Carrier','VOWEL','V-CV','Clear')
    b.edge('time','path','Clear','5 V sync and envelope restart')
    if v=='B':
        b.reg('Phase','notPhase','Clear')
        b.reg('Thin','ODD','Clear')
        permit=b.either('Phase','notThin')
    else:
        permit='RUN'
    b.rc('Rise','R100','+REF to charge node')
    b.part('RampCap','path','laneStore','passive','Packet timebase','charge node to GND',
           limits={'V':50},stress=6)
    b.rc('Discharge','R1','charge node to clear switch',6)
    b.mux('clear switch','Clear','GND')
    b.amp('Age','charge node')
    # Length threshold is a passive weighted mean. Resistors include CV attenuation.
    for key,src,r in [('Len','LENGTH','R51'),('Cv','L-CV','R200'),('Floor','+REF','R499'),('Foot','GND','R100')]:
        b.rc('End'+key,r,src+' to packet threshold',12)
    b.comparator('BeforeEnd','packet threshold','Age')
    b.edge('path','time','BeforeEnd','collector window')
    b.reg('Seen','5V','notClear')
    opened=b.both(b.both('BeforeEnd',permit),b.both('Seen','notClear'))
    b.edge('time','path',opened+' and '+b.neg(opened),'gate and inverse')
    b.invert('AttackNeg',[('ATTACK','R200')])
    b.invert('Remain',[('Age','R100'),('AttackNeg','R100')])
    positive(b,'Contour','Remain')
    b.amp('Off',b.pair('Half','R100','R100','+REF'))
    for key,src,gate in [('On','Contour',opened),('Off','Off',b.neg(opened))]:
        b.rc('Route'+key,'R10',src+' to '+key+' switch')
        b.mux(key+' switch',gate,'Shape')
    b.rc('Envelope','C10','Shape to GND')
    b.rc('Keeper','R1M','Shape to Off')
    b.amp('EnvelopeDrive','Shape')
    if v=='A':
        b.rc('Iso','R15','Carrier to CarrierTN, plug transition limit',18)
    b.vca('INSERT' if v=='A' else 'Carrier','EnvelopeDrive','BURSTBus')
    b.receiver('BURST')


def ladder(b,key,source,top):
    prev='GND'
    for i in range(1,7):
        dest=key+str(i) if i<6 else top
        b.rc(key+'Step'+str(i),'R100',prev+' to '+dest)
        if i<6:
            if key=='Mark':
                q='Above'+str(i)
                b.rc(q+'Sense','R10',source+' to '+q+' positive input')
                b.rc(q+'Hyst','R1M',q+' to '+q+' positive input')
                b.comparator(q,q+' positive input',dest)
                b.gate(q,q,'MarkLow'+str(i))
            else:
                b.comparator(key+'Low'+str(i),dest,source)
        prev=dest
    b.edge('path','time','Above1…5' if key=='Mark' else 'ScanLow1…5','thermometer to active low')
    b.chip(key+'Encoder','enc','16 5V, 8 GND, 5 EI and 10 low. 11/12/13/1/2 '+key+
           'Low1…5, 3/4 high, 14/15 open, 9/7/6 active low bits 0/1/2',
           [('1','Highest passed '+key+' boundary')],LOGIC,'time')
    return [b.neg(key+'BitN'+str(i)) for i in range(3)]


def drawn(b,v):
    engine(b,'RAMP')
    b.timer('Fire',arm(b,'RESET','FreshReset'),'R37','C1')
    b.edge('time','path','Fire','shaped reset request')
    b.amp('HalfSaw',b.pair('HalfSawNode','R100','R100','RAMPSaw'))
    src='HalfSaw'
    if v=='A':
        b.amp('Triangle','RAMP pin 10')
        for k,x,sel in [('Saw','HalfSaw',b.neg('MIRROR')),('Tri','Triangle','MIRROR')]:
            b.rc(k+'Iso','R10',x+' to '+k+' switch')
            b.mux(k+' switch',sel,'Selected')
        b.rc('AddressLoad','R1M','Selected to GND')
        src=b.amp('Address','Selected')
        b.edge('time','path','MIRROR and inverse','source select')
    bits=ladder(b,'Scan',src,'Third')
    # Reduce all heights before the 5 V scanner. Reference errors cannot exceed switch span.
    for i in range(1,7):
        b.pair('Y'+str(i-1),'R10','R100','H'+str(i),peak=6)
    b.chip('Read','C5645','16 5V, 8/7/6 GND. 11/10/9 binary LSB first '+','.join(bits)+
           '. Common 3 to ReadBuffer',[(p,'Y'+str(i)) for i,p in enumerate('13 14 15 12 1 5'.split())],
           LOGIC,park=[('2','Ground Y6'),('4','Ground Y7')])
    b.edge('time','path',', '.join(bits),'positive scanner address')
    read=b.amp('ReadBuffer','Read common 3')
    if v=='B':
        mark=ladder(b,'Mark','MARK','+REF')
        eq=[]
        for x,y in zip(bits,mark):
            t=b.gate(x,y)
            eq.append(b.neg(b.gate(b.gate(x,t),b.gate(y,t))))
        match=b.both(eq[0],b.both(eq[1],eq[2]))
        b.edge('time','path',match+' and '+b.neg(match),'all bits equal and inverse')
        b.amp('Written',b.pair('WriteDiv','R10','R100','WRITE'))
        for key,source,en in [('Original',read,b.neg(match)),('New','Written',match)]:
            b.rc(key+'Limit','R10',source+' to '+key+' switch',12)
            b.mux(key+' switch',en,'Merged')
        b.rc('MergeLoad','R1M','Merged to GND')
        read=b.amp('Replacement','Merged')
    b.rc('RemoveDC','C1u',read+' to AC node',12)
    b.rc('Baseline','R100','AC node to GND',12)
    b.amp('RawEDGE','AC node')
