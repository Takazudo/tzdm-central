"""Five signal paths, with independent A and B branches."""


def drift(b,v):
    b.run()
    b.source()
    b.div('centre','HOME','R100','R100')
    if v=='A':
        b.div('shift','TARGET','R100','R100')
    b.invsum('minusHome','centre',*(['shift'] if v=='A' else []))
    b.invsum('minusError','ERROR')
    b.diff('PATH','ERROR','minusHome')
    b.div('bound','BOUND','R100','R100')
    b.diff('upper','ERROR','bound')
    b.invsum('lower','minusError','bound')
    # The lower clamp sees E+B via -(−E−B) implemented below.
    b.rc('soft','R15','clamp common to soft current',12)
    b.part('edge','path','C2500','discrete','Opposed soft limits',
           '1 upper anode, 3 clamp common, 2 lower cathode')
    enable='RUN'
    if v=='B':
        b.diff('negativeEdge','minusError','bound')
        b.div('knee','+REF','R100','R10')
        hit=b.either(b.above('high','upper','knee'),b.above('low','negativeEdge','knee'))
        enable=b.both('RUN',b.neg(b.window('rest',hit,'REST')))
    b.mux('soft current',enable,'ERROR virtual ground')
    b.rc('leak','R1M','ERROR to decay feed',12)
    b.mux('decay feed',enable,'ERROR virtual ground')
    b.product('wind','WHITE','WANDER')
    b.filter('centred','wind','R1M','C1u',high=True)
    b.rc('walk','R15','centred to drive feed',12)
    b.mux('drive feed',b.both(enable,b.neg('MUTE')),'ERROR virtual ground')
    b.invert('pullDrive',[('PULL','R51'),('-REF','R100')],'R100')
    b.invsum('pull','pullDrive')
    b.current('restore','ERROR','pull','ERROR',enable)
    b.integrate('ERROR')


def redraw(b,v):
    b.run('HOME' if v=='B' else None)
    b.source()
    b.rc('normal','R15','WHITE to DRAW normal feed',18)
    b.phase(b.admission('copy'),'capture')
    b.phase(b.neg('capture'),'settle','R37','C10')
    b.phase(b.neg('settle'),'guard','R37','C10')
    b.phase(b.neg('guard'),'copy')
    b.memory('trial','SOURCE','capture')
    b.diff('difference','trial','last')
    b.invsum('opposite','difference')
    positive=b.above('positive','difference','GND')
    b.swap('magnitude','opposite','difference',positive)
    x=b.above('pastMin','magnitude','MIN')
    y=b.above('pastMax','magnitude','MAX')
    valid=b.either(b.both(x,b.neg(y)),b.both(y,b.neg(x)))
    if v=='A':
        b.level('grace','MERCY')
        b.rc('elapsed','R1M','+REF to elapsed node')
        b.rc('elapsedCap','C1u','elapsed node to ground')
        b.rc('elapsedReset','R1','elapsed node to discharge')
        b.mux('discharge',b.gate('RUN','notrefresh'),'GND')
        b.amp('age','elapsed node')
        valid=b.either(valid,b.above('expired','age','grace',False))
    if v=='B':
        valid=b.both(valid,b.either(b.neg('UP'),positive))
    b.reg('accept',valid,'guard')
    kept=b.both('copy','accept')
    spare=b.both('copy','notaccept')
    if v=='A':
        b.phase(kept,'refresh','R100','C100')
    b.memory('last','trial',kept)
    b.memory('SPARE','trial',spare)
    b.gate(b.neg(spare),b.neg(spare),'MISS')
    b.steering('KEPT','last',b.invsum('negativeSlew','SLEW'))


def weather(b,v):
    b.run()
    b.source()
    b.level('loBase','PACE')
    b.div('lo','loBase','R100','R100')
    b.diff('hi','+REF','lo')
    b.swap('threshold','lo','hi','osc')
    b.rc('clockR','R1M','osc to clock cap')
    b.rc('clockC','C100','clock cap to GND')
    b.amp('ramp','clock cap')
    b.above('osc','threshold','ramp',False)
    b.rc('internal','R15','osc to LOCAL normal',12)
    b.phase(b.admission('release' if v=='B' else 'second'),'first')
    b.phase(b.neg('first'),'second')
    b.memory('private','WHITE','second')
    if v=='A':
        b.rc('commonFeed','R15','WHITE to GUST normal feed',18)
    b.memory('shared','WIND' if v=='A' else 'WHITE','first')
    b.invsum('reverse','LINK')
    b.swap('absolute','reverse','LINK',b.above('direct','LINK','GND'))
    b.diff('residual','+REF','absolute')
    b.product('common','shared','LINK')
    b.product('mix','private','residual','common')
    b.gain('blend','mix')
    b.product('rawA','shared','SPAN')
    b.product('rawB','blend','SPAN')
    b.gain('goalA','rawA')
    b.gain('goalB','rawB')
    if v=='B':
        b.phase(b.neg('second'),'save')
        b.memory('waiting','goalB','save')
        b.window('lag',b.neg('save'),'LAG','R100')
        b.phase(b.neg('lag'),'release')
        b.memory('delayed','waiting','release')
    speed=b.invsum('smoothBias','SMOOTH')
    b.steering('A','goalA',speed)
    b.steering('B','delayed' if v=='B' else 'goalB',speed)


def orbit(b,v):
    # Normalised states X=x/2, Y=y/2, Z=z/4. Each command is −1/10 derivative.
    b.invert('negRate',[('SPEED','R51'),('-REF','R100')])
    b.invsum('rate','negRate')
    b.div('centreTerm','+REF','R100','R24')
    b.rc('flareFeed','R51','FLARE to flare leg')
    b.div('flareTerm','flare leg','R100','R100')
    b.invsum('negParameter','centreTerm','flareTerm')
    b.invsum('parameter','negParameter')
    b.invsum('negZ','Z')
    b.invsum('negPush','PUSH','NUDGE')
    b.invert('force',[('negPush','R1M')])
    b.invsum('negY','Y')
    b.invert('dx',[('negY','R1M'),('negZ','R1M'),('negZ','R1M'),('force','R1M')])
    b.div('damping','Y','R100','R24')
    b.invert('dy',[('X','R1M'),('damping','R1M')])
    b.rc('nullProduct','T20','1 −REF, 3 +REF, 2 balance',10.1)
    b.div('zero','balance','R1M','R20')
    b.product('curve','X','Z','zero',x2='parameter')
    b.div('constant','+REF','R1M','R10')
    b.invert('dz',[('curve','R100'),('curve','R100'),('constant','R1M')])
    b.div('margin','LIMIT','R100','R100')
    b.invsum('negLimit','margin','+REF')
    b.invsum('ceiling','negLimit')
    fault='RESET'
    for a in 'XYZ':
        for tag,p,n in [('High',a,'ceiling'),('Low','negLimit',a)]:
            fault=b.either(fault,b.above(a+tag,p,n))
    # Stretch a limit or reset even if its cause disappears during discharge.
    b.rc('extend','R100',fault+' to resetTail',block='time')
    b.rc('extendC','C1u','resetTail to ground',block='time')
    b.part('fast','time','C2500','discrete','Fast reset attack','1 reset feed, 3 resetTail, 2 open')
    b.rc('attack','R1',fault+' to reset feed',block='time')
    b.run(b.neg(b.neg('resetTail')))
    en=b.both('RUN',b.neg('HALT')) if v=='B' else 'RUN'
    b.div('seed','-REF','R100','R10')
    for a in 'XYZ':
        b.current('speed'+a,'d'+a.lower(),'rate',a,en)
        b.integrate(a,'seed' if a=='X' else 'GND')
    if v=='A':
        b.phase(b.above('over','Z','HEIGHT'),'PEAK')


def latch(b,v):
    b.run()
    b.source()
    b.product('random','WHITE','NOISE')
    b.filter('stimulus','random','R1M','C100',high=True)
    b.div('biased','BIAS','R100','R100')
    b.div('pushed','PUSH','R100','R100')
    b.div('wallSpan','WALL','R100','R100')
    b.div('floor','+REF','R1M','R20')
    b.invsum('down','floor','wallSpan')
    b.invsum('up','down')
    if v=='B':
        b.filter('kick','STATE','R100','C1u',high=True)
        b.product('recoil','kick','RECOIL')
        b.invsum('opposing','recoil')
    b.invsum('negative','stimulus','biased','pushed',*(['opposing'] if v=='B' else []))
    b.invsum('drive','negative')
    rise=b.above('upward','drive','up')
    fall=b.above('downward','down','drive')
    event=b.either(b.both(rise,'notSTATE'),b.both(fall,'STATE'))
    b.reg('STATE','notSTATE',b.both(b.both(event,b.neg('inhibit')),'RUN'))
    b.delay('STATE','echo','R10','C10')
    change=b.either(b.both('STATE',b.neg('echo')),b.both('notSTATE','echo'))
    b.phase(change,'blank','R100','C100')
    b.window('dwell',change,'LOCK','R100')
    b.gate(b.neg('blank'),b.neg('dwell'),'inhibit')
    b.swap('goal','LOW' if v=='A' else 'GND','HIGH' if v=='A' else '+REF','STATE')
    b.steering('SHADE','goal',b.invsum('slewBias','GLIDE'))


ENGINES={71:drift,72:redraw,73:weather,74:orbit,75:latch}
