"""Stable panel keys, performance semantics and electrical interface to D06."""
from prototype.shared.contract import ROLES
from prototype.C01.interface import finish

SWITCH={
 'BOTH':('ALT','ALL','Alternate A then B, or reset both on each root cycle'),
 'ODD':('ALL','ODD','Launch every packet or only odd numbers, first is odd'),
 'MIRROR':('FWD','BACK','Read the ramp or read both slopes of the triangle'),
 'X3':('×2','×3','Use two or three tracking cycles per audio period'),
 'RING':('LINE','LOOP','Leave the return silent or feed the last source to A'),
 'SPLIT':('POS','NEG','Keep or reverse only the B to C injection')}
MANUAL={
 'FREQ':('Raise the shared pitch before external modulation','0…2.5 octaves'),
 'TUNE':('Trim pitch around the centre click','±0.201 octave'),
 'RATIOA':('Raise free A against ROOT','1…5.66 times'),
 'RATIOB':('Raise free B against ROOT','1…5.66 times'),
 'CROSS':('Increase both triangle FM currents','near zero to about 20%'),
 'VOWEL':('Raise the synchronous carrier','2…11.3 times'),
 'LENGTH':('Raise the packet end threshold','about 1…11 ms including clear'),
 'ATTACK':('Delay full level within the packet','0…approximately 7 ms'),
 'EDGE':('Lower reconstruction bandwidth','about 16 kHz to 158 Hz'),
 'MARK':('Choose the height replaced even with zero volts','six rising sectors, 1…6'),
 'GLIDE':('Slow the chase as GLIDE plus G-CV increases','three regions below 1 V, 1…4 V, above 4 V'),
 'CENTER':('Raise free centre voltage','0…5 V command'),
 'RANGE':('Widen loop authority around CENTER','0…100% tracking'),
 'FOLD':('Add bent triangle in place of the clean tracking voice','dry to diode return'),
 'PULL':('Increase the three injection currents together','near zero to nominal full'),
 'SKEW':('Detune B and C in opposite directions about centre','±5 V, positive raises B'),
 'COLOR':('Roll off the combined output only','bright to dark')}
INPUT={
 'PITCH':('Transpose all oscillators','0…1 V, 1 V/octave'),
 'B-CV':('Move B alone','±1 V, half octave/V'),
 'V-CV':('Shift the carrier ratio','±1 V, half octave/V'),
 'L-CV':('Move packet end voltage','±1 V'),
 'G-CV':('Add to GLIDE before the two region thresholds','±1 V'),
 'WRITE':('Replace the selected sample continuously','0…5 V'),
 'AUDIO':('Supply both phase reference and dry voice','±5 V, clean bipolar edges'),
 'TUG':('Modulate injection depth','±1 V'),
 'INSERT':('Open the carrier normal and gate external sound','±5 V'),
 'BREAK':('Replace the C return while LOOP is engaged','±5 V'),
 'HOLD':('Hold tuning after RANGE while ERROR stays live','gate'),
 'RESET':('Restart on a fresh rise after observing low when ready','gate'),
 'SKIP':('Suppress one scheduled event per sampled high episode','gate')}
OUTPUT={
 'ROOT':('Timing saw before steering','±3.8 V'), 'A':('A triangle','±1.9 V'),
 'B':('B triangle','±1.9 V'), 'PAIR':('Blended triangles','about ±2 V'),
 'BASE':('Continuous timing saw','±3.8 V'), 'BURST':('Inverted packet of carrier or substituted audio','up to ±5 V'),
 'RAMP':('Continuous centred forward saw','±3.8 V'), 'DRAW':('AC coupled height stream','up to ±5 V'),
 'TRACK':('Square before shaping or blend','2.5 V minus logic output'),
 'ERROR':('Live 2.5 V minus LoopReturn','±2.5 V nominal'),
 'MIX':('Dry and tracking crossfade','up to ±5 V'), 'SUM':('Filtered inverted sum at −0.374 per ramp','about −1.29…+1.23 V coherent')}
for j in range(1,7):
    MANUAL['H'+str(j)]=('Raise sample '+str(j)+' before DC removal','0…5 V track')
for j,x in enumerate(['ONE','TWO','THREE']):
    y='ABC'[j]
    MANUAL[y]=('Increase '+y+' bias current','0…5 V command')
    OUTPUT[x]=(y+' triangle before COLOR','about −1.10…+1.15 V nominal')


def surface(b,s,v,ids):
    controls,outs,normalled,gates=[],[],[],[]
    for c in ids:
        k,x=c[0],c[1:]
        block='hands'
        lamp=None
        states=[]
        priority='secondary' if x in ('TUNE','FREQ','COLOR') else 'live'
        params={}
        if k=='t':
            a,z,fn=SWITCH[x]
            states=[a,z]
            span='First open, second grounded'
            normal='Maintained position'
            load='10 kΩ to 5 V'
            recipe=None
            b.front(c,'C908280','2 sense, 1 ground, 3 isolated. Verify lever polarity')
            b.rc(x+'Pull','R10','5V to '+x+'Contact',block=block)
            b.rc(x+'Deb','R100',x+'Contact to '+x+'Filter',block=block)
            b.rc(x+'Cap','C100',x+'Filter to GND',block=block)
            b.gate(x+'Filter',x+'Filter',x)
            gates.append(x+'Filter')
        elif k=='i':
            if x=='A-CV':
                fn,span=('Change A bias','±1 V') if s==30 else ('Move A alone','±1 V, half octave/V')
            else:
                fn,span=INPUT[x]
            priority='patch'
            normal='0 V'
            if x in ('INSERT','BREAK'):
                normal='CarrierTN' if x=='INSERT' else 'ReturnTN'
                normalled.append(normal)
                params=dict(normal=normal,reason='Isolated internal source until a plug lifts the normal')
            if span=='gate':
                recipe='gate'
                load='100 kΩ shunt and 100 kΩ series'
                span='0…5 V, low ≤0.8 V, high ≥2.2 V'
                gates.append(x)
            else:
                recipe='input'
                load='1 MΩ nominal'
                controls.append(x)
        elif k=='o':
            fn,span=OUTPUT[x]
            if x=='BURST' and v!='A':fn,span='Inverted packet of carrier','about ±1.9 V'
            recipe='audio'
            block='send'
            priority='patch'
            load='≥100 kΩ, ≤2 nF'
            normal='Free running' if x not in ('BURST','ERROR','MIX','TRACK') else {
                'BURST':'Near zero between packets','ERROR':'Filter stays live, tends toward +2.5 V with no AUDIO edges and continuing feedback',
                'MIX':'Dry silent, tracking component follows TRACK','TRACK':'CENTER free at zero RANGE, can stop at full RANGE'}[x]
            if s==29 and v=='A' and x in ('MIX','TRACK'):
                normal+='. HOLD retains tuning during the rest'
            if s==28 and v=='B' and x=='DRAW':
                normal='Unpatched WRITE imposes zero at MARK. Only equal effective heights cancel'
            outs.append(x)
        else:
            fn,span=MANUAL[x] if x!='BLEND' else (
                'Fade from A to B' if s==26 else 'Fade from dry to tracking voice','0…100% travel')
            normal='Clockwise increases' if k!='s' else 'Up increases'
            load='Wiper follower'
            recipe={'s':'slider','b':'signed','k':'knob'}[k]
            if k=='s':
                lamp='Integral red follows physical travel, dark at bottom. External CV excluded'
                b.amp(x,x+' raw wiper',block='hands')
                if s in (26,28,30):
                    # Use the pilot meter topology at lower current. Never use its cathode as pitch.
                    recipe=None
                    lamp+=' · 4.7 kΩ return, brightness on hold'
                    b.front(c,'C17590043','Bottom ground, top +REF, 2 raw wiper, B anode, E cathode, L free')
                    b.rc(x+'Meter','R4',x+' E to GND',block='hands')
                    b.part(x+'Reverse','hands','C2500','discrete','Reverse LED return',x+' 1 E, 3 B, 2 open')
                    b.amp(x+' B',x+' raw wiper',x+' E',block='hands')
            if x in ('EDGE','COLOR'):
                recipe=None
                load='1 kΩ series plus local 10 nF filter'
                b.front(c,'C5830005','1 tied to 2 at filter input, 3 to smoothing capacitor. Confirm clockwise adds R')
                b.rc(x+'R','R1','Raw'+x+' to filter input',8,'hands')
                b.rc(x+'C','C10',x+' filtered to GND',12,'hands')
                out='DRAW' if s==28 else 'SUM'
                b.amp(out,x+' filtered',block='hands')
            elif x=='RANGE':
                recipe=None
                load='Buffered 100 kΩ interpolator'
                b.front(c,'C5830005','1 CENTER, 2 wiper, 3 LoopReturn')
                b.amp(x,'RANGE wiper',block='hands')
                controls.append(x)
            else:
                controls.append(x)
        if recipe:
            b.call(recipe,block,c,control=c,**params)
        b.controls.append(dict(id=c,label=x,role=ROLES[k],role_alias=None,reason=None,
            function=fn,priority=priority,range=span,normal=normal,load=load,states=states,
            lamp=lamp,centre_zero=k=='b',block=block,instance='assigned on expansion'))
    b.cross('rack','hands','supply',['VCC','VEE','GND','5V']+
            (['CREF'] if any(c['recipe']=='gate' for c in b.plan['calls']) else []))
    b.cross('hands','path','reference',['+REF','-REF'])
    b.edge('hands','send','VCC, VEE, GND','supply')
    b.cross('hands','time','logic or RC sense',gates)
    b.cross('hands','path','buffered CV and audio',[x for x in controls if x!='CENTER'])
    if s in (28,30):
        out,control=('DRAW','EDGE') if s==28 else ('SUM','COLOR')
        outs.remove(out)
        normalled.append('Raw'+control)
        b.edge('hands','send',out,'smoothed audio')
    if s==29:normalled.append('LoopReturn')
    b.cross('path','hands','buffered internal source',normalled)
    b.cross('path','send','audio and monitor',outs)
    finish(b,ids)
