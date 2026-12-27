"""Editable public control copy with a fixed electrical source key."""
from prototype.shared.contract import ROLES

ACTIONS={
    'sWANDER':'Open the AC disturbance path before MUTE',
    'sPULL':'Increase the restoring conductance without moving home',
    'kBOUND':'Raise the magnitude at which the diode return assists PULL',
    'bHOME':'Tune the resting point by −2.5…+2.5 V',
    'iMUTE':'Hold high for return alone. Leave the restoring current active after any rest',
    'iTARGET':'Add half of the incoming voltage to the resting pitch',
    'sREST':'Lengthen the pause at either approaching boundary',
    'oPATH':'Tune from the moving centre plus displacement',
    'oERROR':'Read signed displacement above or below the moving centre',
    'sMIN':'First endpoint of the permitted jump, either endpoint can be lower',
    'sMAX':'Second endpoint of the permitted jump, either endpoint can be higher',
    'kSLEW':'Slow KEPT after its comparison memory updates',
    'iSOURCE':'Replace internal white voltage even with a grounded plug',
    'kMERCY':'Wait longer before overriding the window on the next draw',
    'tUP':'BOTH permits either sign. UP requires a positive jump',
    'iHOME':'Hold high to zero all three stores and cancel a pending copy',
    'oKEPT':'Glide to the last accepted voltage',
    'oSPARE':'Hold the last rejected voltage without glide',
    'oMISS':'Pulse for the rejected write aperture only',
    'sPACE':'Increase the internal update rate when TRIG is empty',
    'sSPAN':'Scale both target excursions from zero to unity',
    'kSMOOTH':'Reduce the steering current of both channels',
    'bLINK':'Blend B from inverted shared to private at the click to shared',
    'iWIND':'Replace the shared sample feeding A and the signed branch of B',
    'sLAG':'Wait longer between saving the mixed target and transferring it to B',
    'oA':'First sample after range and smoothing',
    'oB':'Signed common and private mix after any delay and smoothing',
    'sSPEED':'Increase all three integration currents together',
    'sFLARE':'Raise the bounded orbit parameter from 1.94 to 5.92',
    'bPUSH':'Add or subtract a steady X drive around the centre click',
    'kLIMIT':'Set the common automatic restart magnitude from 5 to 7.5 V',
    'iNUDGE':'Apply a temporary X drive at the PUSH scaling',
    'iRESET':'Hold high to reseed the orbit with positive X and zero Y and Z',
    'kHEIGHT':'Raise the Z crossing needed to start a pulse',
    'oPEAK':'Fire on an upward crossing, including one caused by lowering HEIGHT',
    'iSTOP':'Hold all three integrators while high. RESET takes precedence',
    'oX':'First orbit coordinate at half mathematical scale',
    'oY':'Quadrature partner at half mathematical scale',
    'oZ':'Positive flare coordinate at quarter scale',
    'sNOISE':'Increase the random term at the switching thresholds',
    'sWALL':'Widen both thresholds symmetrically around zero',
    'sGLIDE':'Reduce SHADE steering current without moving the thresholds',
    'kLOCK':'Increase the minimum dwell after either transition',
    'bBIAS':'Favour the low or high state equally about the click',
    'iPUSH':'Add half of an external voltage before both thresholds',
    'sLOW':'Tune the low-state destination independently of HIGH',
    'sHIGH':'Tune the high-state destination independently of LOW',
    'kRECOIL':'Increase the transient bias toward the previous state',
    'oSTATE':'Read the accepted high or low decision immediately',
    'oSHADE':'Follow the selected destination with adjustable glide'
}
NORMAL={'iSOURCE':'DRAW','iWIND':'GUST'}
GATES={'iTRIG','iSTOP','iRESET','iMUTE','iHOME'}
PULSES={'oMISS','oPEAK','oSTATE'}
OUTPUTS={'oPATH':'±9','oERROR':'±4','oKEPT':'±4','oSPARE':'±4','oA':'±5','oB':'±5',
         'oX':'±7.5','oY':'±7.5','oZ':'0…7.5'}
SECONDARY={'kBOUND','kSLEW','kMERCY','kSMOOTH','kHEIGHT','kLIMIT','kLOCK','kRECOIL'}

def panel(b,s,ids):
    contacts={}
    def wire(a,z,kind,name):
        contacts.setdefault((a,z,kind),[]).append(name)
    for c in ids:
        p,label=c[0],c[1:]
        mode='secondary' if c in SECONDARY else 'live'
        action=ACTIONS.get(c)
        normal='As set, up increases' if p=='s' else 'As set, clockwise increases'
        load='Buffered wiper'
        states=[]
        lamp=None
        block='hands'
        args={}
        if p=='i':
            mode='patch'
            recipe='gate' if c in GATES else 'input'
            if c=='iTRIG':
                action='Request one new candidate on a rising edge' if s==72 else 'Replace the free clock. A rising edge starts the pair'
            normal='LOCAL' if s==73 and c=='iTRIG' else NORMAL.get(c,'0 V')
            if normal!='0 V':
                args=dict(normal=normal,reason='Switched contact opens the protected internal feed on insertion')
                wire('path','hands','switched normal',normal)
            span='0/5 V, ≤0.8 low and ≥2.2 high' if recipe=='gate' else '±4 V' if c=='iSOURCE' else '±5 V'
            load='100 kΩ shunt and 100 kΩ series to detector' if recipe=='gate' else '1 MΩ shunt'
            wire('hands','time' if recipe=='gate' else 'path',recipe,'HALT' if c=='iSTOP' else label)
        elif p=='o':
            mode,block='patch','send'
            recipe='audio' if c in PULSES else 'cv'
            span=OUTPUTS.get(c,'0/5')+' V nominal'
            normal='Driven, TN open'
            load='≥100 kΩ and ≤1 nF, 1.5 kΩ isolated' if c in PULSES else '≥100 kΩ and ≤10 nF, DC feedback'
            wire('time' if c in PULSES else 'path','send','logic' if c in PULSES else 'CV',label)
        elif p=='t':
            recipe=None
            mode='setup'
            states=['BOTH','UP']
            normal='Open then grounded'
            span='Maintained positions'
            load='10 kΩ pull-up to 5 V'
            b.front(c,'C908280','2 sense, 1 GND, 3 isolated')
            b.rc('switchPull','R10','5V to sense',block='hands')
            b.rc('debounce','R100','sense to mode',block='hands')
            b.rc('bounce','C100','mode to ground',block='hands')
            b.gate('mode','mode','UP')
            wire('hands','time','switch','mode')
        else:
            recipe={'s':'slider','b':'signed','k':'knob'}[p]
            span='±5 V, centre nominal zero' if p=='b' else '0…5 V'
            if p=='s':
                lamp='Red meter follows travel, dark to 2.3 mA. No CV or event indication'
                b.amp(label,label+' wiper',block='hands')
            wire('hands','path','control',label)
        if recipe:
            b.call(recipe,block,c,control=c,**args)
        assert action,c
        b.controls.append(dict(id=c,label=label,role=ROLES[p],role_alias=None,reason=None,
             function=action,priority=mode,range=span,normal=normal,load=load,states=states,
             lamp=lamp,centre_zero=p=='b',block=block,instance='pending'))
    for (a,z,kind),names in contacts.items():
        for i in range(0,len(names),2):
            b.cross(a,z,kind,names[i:i+2]+['GND'])
