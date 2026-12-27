"""Pitch tracking and current injection, with independent state machines."""
from .voices import blend, LOGIC


def memory(b,name,pins):
    b.part(name,'path','laneStore','passive','Low absorption timing',pins,limits={'V':50},stress=12)


def pll(b,v):
    # PC II counts positive edges. Square first so input level is independent of frequency.
    b.amp('Middle',b.pair('CentreTap','R100','R100','+REF'))
    b.pair('Sense','R100','R100','AUDIO','+REF')
    b.rc('Schmitt','R1M','Squared to Sense',12)
    b.comparator('Squared','Sense','Middle')
    b.edge('path','time','Squared','5 V input edges')
    b.chip('Phase','pll','16 5V, 8 GND, 5 INHIBIT on STOP, 1/2/10/15 open, 3 divided Q0, '
           '4 TrackLogic, 6–7 timing, 9 VcoIn, 11 R1, 12 open, 13 PCII, 14 Squared',
           [('VCO','Tune from filtered control'),('PCII','Compare tracking period with AUDIO')],
           LOGIC,'time',park=[('PCI','Unused XOR output 2 open')])
    b.rc('OscR','R51','11 to GND',block='time')
    b.rc('OscC','C10','6 to 7',block='time')
    # 00,01 and optionally 10. Recover from 11.
    b.reg('Q0',b.both('notQ0','notQ1'),'TrackLogic')
    b.reg('Q1',b.both('Q0',b.both('X3','notQ1')),'TrackLogic')
    b.edge('time','path','PCII, TrackLogic, STOP','three-state phase, square and reset')
    b.pair('VcoIn','R10','R100','Held' if v=='A' else 'RANGE',peak=6)
    b.diodes('CtrlClamp','GND','VcoIn','5V','C47546')
    b.edge('path','time','VcoIn','attenuated and clamped VCO command')
    b.pair('GlideSum','R100','R100','GLIDE','G-CV')
    # Bias both sides to avoid negative common mode with G-CV fully negative.
    b.rc('GlideBias','R100','+REF to GlideSum')
    for j in range(5):
        b.rc('Step'+str(j),'R100',('GND' if not j else 'T'+str(j))+' to '+('+REF' if j==4 else 'T'+str(j+1)))
    for j,lo,hi in [(1,'PCII','Joint'),(2,'Joint','Loop')]:
        b.rc('Lag'+str(j),'R100',lo+' to '+hi)
        b.comparator('Fast'+str(j),'T'+str(j+1),'GlideSum')
        b.mux(lo,'Fast'+str(j),hi)
    # Never short PCII to the store. Zero in the transfer provides phase lead.
    b.rc('Drive','R20','Loop to Servo')
    b.rc('Zero','R20','Servo to lag capacitor')
    memory(b,'LoopC','lag capacitor to GND')
    b.rc('Pole','C1','Servo to GND')
    b.rc('Park','R10','Middle to reset switch')
    b.mux('reset switch','STOP','Servo')
    b.amp('LoopReturn','Servo')
    b.invert('ERROR',[('LoopReturn','R100'),('-REF','R200')])
    if v=='A':
        high=b.neg('HOLD')
        acquire=b.either('STOP',high)
        b.rc('HoldR','R1','RANGE to acquisition switch',6)
        b.mux('acquisition switch',acquire,'Store')
        b.edge('time','path',acquire,'reset override')
        memory(b,'HoldC','Store to GND')
        b.amp('Held','Store')
    b.invert('TRACK',[('TrackLogic','R100'),('-REF','R200')])
    source='TRACK'
    if v=='B':
        # A leaky integrator gives the diodes a slope, even with a square input.
        b.rc('Recenter','C10u','TRACK to SlopeAC',12)
        b.invert('Slope',[('SlopeAC','R10')],'R100')
        memory(b,'Integrate','Slope across its 100 kΩ feedback')
        b.rc('Knee','R10','Slope to Clip',12)
        b.diodes('Bend','GND','Clip','GND')
        b.amp('Limited','Clip')
        b.invert('Straight',[('Slope','R100')])
        b.invert('Bent',[('Straight','R100'),('Limited','R51')])
        b.invert('FoldLoss',[('FOLD','R100'),('-REF','R100')],'R51')
        b.invert('DryInv',[('TRACK','R100')])
        b.vca('Bent','FoldLoss','VoiceBus')
        b.vca('DryInv','FoldLoss','VoiceBus')
        b.rc('Direct','R51','TRACK to VoiceBus',12)
        b.receiver('Voice')
        source=b.invert('TrackingVoice',[('Voice','R100')])
    blend(b,'AUDIO',source,'MIX')


def drone(b,v):
    # Positive VCA input current points into the virtual ground integrator.
    b.amp('Mid',b.pair('HalfSupply','R100','R100','5V'))
    b.invert('PullLoss',[('PULL','R100'),('TUG','R499'),('-REF','R100')],'R51')
    b.rc('GainStop','R10','PullLoss to Loss',6)
    b.diodes('GainClamp','GND','Loss','+REF','C47546')
    b.amp('Injection','Loss')
    b.edge('time','path','RING and inverse','return select')
    b.rc('LastIso','R10',('BREAK' if v=='A' else 'THREE')+' to last return switch',12)
    b.mux('last return switch','RING','Return')
    b.mux('GND',b.neg('RING'),'Return')
    b.rc('ReturnLoad','R1M','Return to GND',12)
    if v=='A':
        b.rc('NormalLimit','R15','THREE to ReturnTN',18)
    middle='TWO'
    if v=='B':
        b.invert('Reverse',[('TWO','R100')])
        for k,sig,en in [('Pos','TWO',b.neg('SPLIT')),('Neg','Reverse','SPLIT')]:
            b.rc(k+'Limit','R10',sig+' to '+k+' switch',12)
            b.mux(k+' switch',en,'Polarity')
        b.rc('PolarityLoad','R1M','Polarity to GND',12)
        b.edge('time','path','SPLIT and inverse','middle polarity')
        middle='Polarity'
    b.invert('NegativeSkew',[('SKEW','R100')])
    b.invert('NegativeMid',[('Mid','R100')])
    for name,out,inject,mod in [('A','ONE','Return','A-CV'),('B','TWO','ONE','SKEW'),('C','THREE',middle,'NegativeSkew')]:
        b.invert(name+'Neg',[(name,'R100'),(mod,'R499')])
        b.invert(name+'Bias',[(name+'Neg','R100')])
        b.rc(name+'I','R200',name+'Bias to '+name+' Iabc',18)
        # Inverting integrator. Comparator goes high at the upper triangle limit.
        b.invert(name+'Shift',[(out,'R100'),('NegativeMid','R100')])
        b.pair(name+'Threshold','R100','R100','Mid',name+'Q')
        b.comparator(name+'Q',name+'Threshold',name+'Shift')
        b.pair(name+'Diff','R100','R10',name+'Q','Mid',6)
        b.job('ota',name+' Iabc, + '+name+'Diff, − Mid, output '+name+
              'Bus. Diode and Darlington pins open')
        b.vca(inject,'Injection',name+'Bus','R200')
        memory(b,name+'Timing',out+' to '+name+'Bus')
        b.amp(out,'GND',name+'Bus')
    b.invert('RawCOLOR',[(x,'R100') for x in ('ONE','TWO','THREE')],'R37')
