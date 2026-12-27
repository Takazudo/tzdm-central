"""Counterexamples at the actual logical interfaces. No hardware or timing qualification."""
import math
import unittest
from itertools import product
from .test import logic, parse

ROWS={r['key']:r for r in parse('records.json')}
FRONT=parse('interfaces.json')


def needs(row):
    return {x['id']:x['terminals'].split(' · ')[0] for x in row['population']['needs']}


def values(row):
    return {k:x['value_spec'] for x in row['population']['lines'] for k in x['instances']}


def control(key,label):
    return next(c for c in FRONT[key] if c['label']==label)


def fold_edges(f,d,swing,ri,rf,coupling,feedback):
    # Difference of periodic low-pass responses at both square transitions.
    def ends(tau):
        peak=-math.expm1(-d/(f*tau))/-math.expm1(-1/(f*tau))
        return peak,peak*math.exp(-(1-d)/(f*tau))
    a,b=ri*coupling*1e-3,rf*feedback*1e-6  # kΩ with µF and nF
    return tuple(swing*rf/ri*a/(a-b)*(x-y) for x,y in zip(ends(b),ends(a)))


def loaded(v=5,ratio=.5,pull=10,top=100,bottom=100,feed=100,tail=10,low=.2):
    mid=v*ratio
    adm=1/(top+bottom)+1/(feed+tail)
    high=(v/pull+mid*adm)/(1/pull+adm)
    k=top/(top+bottom)
    return (high,mid+k*(high-mid),mid+k*(low-mid),(high-low)*k,
            (v-low)/pull+(mid-low)*adm,(high-mid)*tail/(feed+tail),(low-mid)*tail/(feed+tail))


class Boundaries(unittest.TestCase):
    def check_arm(self,key,initial,late):
        row=ROWS[key]
        run,ff,sections=logic(row)
        timer=next(s for s in sections if ' rise at B, A low, /CLR RUN' in s)
        pulse,_,trigger=timer.split()[:3]
        packet=pulse=='Clear'
        scan=pulse=='Fire'
        if packet:
            play=next(s.split('high on ')[1].split()[0] for s in sections if s.startswith('On switch through'))
        parts=needs(row)
        for s in sections:
            if ' samples ' in s:self.assertIn('/CLR RUN, /PRE high',s)
        data=dict.fromkeys(ff,0)
        data.update(Cycle=initial,RESET=initial,RUN=0,STOP=1,ReadyRC=0,LateRC=late,
                    Clear=0,notClear=1,BeforeEnd=1,ODDFilter=0,BOTHFilter=1,SKIP=0)
        def read(signal):
            return run(data)(signal)
        def sample(clk):
            r=run(data)
            data.update({q:r(d) for q,(d,c) in ff.items() if c==clk})
        # A low, B previously low then high during clear is a real trigger on release.
        for restart in range(2):
            data.update(dict.fromkeys(ff,0))
            data.update(RUN=0,STOP=1,Cycle=0,RESET=0,ReadyRC=0,LateRC=0)
            self.assertEqual(read(trigger),0)
            data.update(Cycle=initial,RESET=initial,LateRC=late)
            data.update(RUN=1,STOP=0)
            self.assertEqual(read(trigger),0,'release can itself trigger the 221')
            if initial and not scan:
                # Even if Late was low at release it may charge while raw stays high.
                data['LateRC']=read(parts['LateR'].split()[0])
                self.assertFalse(read(trigger))
            self.assertEqual(parts.get('ReadyR'),'RUN to ReadyRC')
            self.assertEqual(values(row)['ReadyR'].split()[0],'10k')
            self.assertEqual(parts['ReadyC'],'ReadyRC to GND')
            self.assertEqual(values(row)['ReadyC'].split()[0],'1n')
            self.assertEqual(ff['Armed'][0],'5V')
            idle=ff['Armed'][1]
            self.assertFalse(read(idle))
            if packet:self.assertFalse(read(play))
            data.update(ReadyRC=1)
            self.assertEqual(read(idle),1-initial)
            if initial:
                self.assertFalse(read(trigger))
                data.update(Cycle=0,RESET=0)
            self.assertTrue(read(idle))
            sample(idle)
            self.assertTrue(data['Armed'])
            self.assertFalse(read(trigger))
            for n in range(5):
                data.update(Cycle=1,RESET=1,LateRC=0)
                if not scan:
                    self.assertTrue(read('Beat'))
                    self.assertFalse(read(trigger))
                    sample('Beat')
                    data['LateRC']=read(parts['LateR'].split()[0])
                self.assertTrue(read(trigger))
                if packet:
                    data.update(Clear=1,notClear=0)
                    sample('Clear')
                    self.assertFalse(read(play))
                    if key=='P027-B':self.assertEqual(data['Phase'],1-n%2)
                    data.update(Clear=0,notClear=1)
                    sample('notClear')
                    self.assertEqual(read(play),int(key!='P027-B' or n%2==0))
                elif not scan:
                    self.assertEqual(data['Even'],1-n%2)
                data.update(Cycle=0,RESET=0,LateRC=0)
                self.assertFalse(read(trigger))
            # Repeat with an asserted input and clear state re-entered.
            # Assert reset with B still high. Clear overrides the one-shot and
            # every allocated FF, including the odd state left by five pulses.
            data.update(Cycle=1,RESET=1,LateRC=1)
            self.assertTrue(read(trigger))
            data.update(RUN=0,STOP=1,**dict.fromkeys(ff,0))
            self.assertFalse(read(trigger))
            if packet:self.assertFalse(read(play))
            initial=late=1

    def test_arming(self):
        for k in ROWS:
            if k[:4] in ('P026','P027','P028'):
                for initial,late in product((1,0),repeat=2):
                    with self.subTest(key=k,initial=initial,late=late):
                        self.check_arm(k,initial,late)

    def test_fold(self):
        row=ROWS['P029-B']
        p=needs(row)
        self.assertTrue(p['Direct'].startswith('TRACK to VoiceBus'))
        self.assertEqual(p['TRACKin0'],'TrackLogic to TRACK virtual ground')
        ac=p.get('Recenter')=='TRACK to SlopeAC' and p['Slopein0']=='SlopeAC to Slope virtual ground'
        for rail in (4.75,4.85,5.15,5.25):
            old=5*rail*math.tanh(1/(4*495*.01))-abs(10*(2.5-rail/2))
            self.assertLess(old,.65)
            with self.subTest(rail=rail):
                self.assertGreater(fold_edges(495,.5,rail,10,100,10,100.022)[0] if ac else old,.65)
        self.assertTrue(ac)
        specs=values(row)
        self.assertEqual([specs[x].split()[0] for x in ['Slopein0','Slopefb','Slopecomp','Integrate']],
                         ['10k','100k','22p','100'])
        self.assertTrue(specs['Integrate'].startswith('100 nF'))
        self.assertTrue(any('Recenter' in x['instances'] and x['order_code']=='C13585'
                            for x in row['population']['lines']))
        margins=[]
        for f,d,v,drop,g,ri,rf,c1,c2 in product((110,220,330,495),(.4,.45,.5,.55,.6),
                (4.75,4.85,5,5.15,5.25),(0,.4),(.998,1.0021),(9.9,10.1),(99.9,100.1),
                (4.7,12),(95.0209,105.0231)):
            hi,lo=fold_edges(f,d,(v-drop)*g,ri,rf,c1,c2)
            margins.extend([hi,-lo])
        self.assertGreater(min(margins)-.05,.65)
        self.assertLess(max(margins)+.05,6.33)
        self.assertAlmostEqual(min(margins),.98348,places=4)

    def test_live_error(self):
        for k in ('P029-Core','P029-A','P029-B'):
            p=needs(ROWS[k])
            self.assertEqual(p['ERRORin0'],'LoopReturn to ERROR virtual ground')
            self.assertEqual(p['ERRORin1'],'-REF to ERROR virtual ground')
            self.assertIn('+2.5 V',control(k,'ERROR')['normal'])
            self.assertIn('three',control(k,'GLIDE')['range'])
            specs=values(ROWS[k])
            for name,value in [('ERRORin0','100k'),('ERRORfb','100k'),('ERRORin1','200000'),
                               ('VcoInTop','10k'),('VcoInLow','100k')]:
                self.assertEqual(specs[name].split()[0],value)
            self.assertIn('3 LoopReturn',p['partkRANGE'])
            sections=logic(ROWS[k])[2]
            self.assertIn('LoopReturn from + Servo and − LoopReturn unity feedback',sections)
            self.assertIn('Fast1 open collector, + T2 and − GlideSum',sections)
            self.assertIn('Fast2 open collector, + T3 and − GlideSum',sections)
            for summed,ms in [(-1,4),(.99,4),(1.01,14),(3.99,14),(4.01,24),(6,24)]:
                driven=40+100*sum((summed+5)/3>tap for tap in (2,3))
                self.assertEqual(driven*.1,ms)
            self.assertEqual(p['VcoInTop'],('Held' if k=='P029-A' else 'RANGE')+' to VcoIn')
        run,_,sections=logic(ROWS['P029-A'])
        gate=next(x.split('high on ')[1].split()[0] for x in sections if x.startswith('acquisition switch through'))
        for stop,hold,r in product(range(2),repeat=3):
            acquire=run(dict(STOP=stop,RUN=1-stop,HOLD=hold))(gate)
            self.assertEqual(acquire,int(stop or not hold))
            if stop:continue
            before=(1-r)*2+r*3.5
            after=(1-r)*2 if acquire else before
            self.assertAlmostEqual(after*100/110,((2,2),(0,3.5))[r][hold]/1.1)
            # Compare against the erroneous post-RANGE tap, especially HOLD high.
            for loop,expected in [(3.5,-.98522),(0,2.46305)]:
                source={'LoopReturn':loop,'Held':after,'RANGE':(1-r)*2+r*loop}
                error=(2.5-source[needs(ROWS['P029-A'])['ERRORin0'].split()[0]])*100/101.5
                self.assertAlmostEqual(error,expected,places=4)
        self.assertIn('live',control('P029-A','ERROR')['normal'])

    def test_empty_write(self):
        k='P028-B'
        self.assertEqual(control(k,'WRITE')['normal'],'0 V')
        run,_,sections=logic(ROWS[k])
        sense=next(x.split('high on ')[1].split()[0] for x in sections if x.startswith('New switch through'))
        for write in (0,2.5):
            values=[]
            for slot in range(6):
                r=run({name+'BitN'+str(bit):1-((n>>bit)&1)
                       for name,n in [('Scan',slot),('Mark',3)] for bit in range(3)})
                values.append((write if r(sense) else 2.5)*100/110*1000/1010.35)
            ac=[round(x-sum(values)/6,3) for x in values]
            self.assertEqual(ac,[.375,.375,.375,-1.875,.375,.375] if not write else [0]*6)
        self.assertIn('equal effective',ROWS[k]['behavior']['inactive'])
        self.assertIn('2.5 V',ROWS[k]['experiment']['procedure'])

    def test_scanner(self):
        for k in ('P028-Core','P028-A','P028-B'):
            evidence={x['id']:x for x in ROWS[k]['sources']}
            self.assertEqual(evidence['spec-C5645']['authority'],'manufacturer')
            self.assertIn('935187480118',evidence['orderable-C5645']['locator'])

    def test_insert(self):
        row=ROWS['P027-A']
        self.assertEqual(needs(row)['cell1In'],'INSERT to cell1 current input')
        self.assertEqual(values(row)['cell1In'],values(row)['BURSTR'])
        self.assertEqual(needs(row)['BURSTR'],'BURST feedback to BURSTBus')
        gain=-10**(-.025/.66)*100/101.5
        self.assertAlmostEqual(gain,-.903,places=3)
        self.assertIn('inverted',ROWS['P027-A']['experiment']['criterion'])
        self.assertIn('magnitude',ROWS['P027-A']['experiment']['criterion'])

    def test_drone(self):
        h,th,tl,span,*_=loaded()
        self.assertAlmostEqual(h,4.691235,places=6)
        self.assertAlmostEqual(th,3.595618,places=6)
        self.assertAlmostEqual(tl,1.35)
        self.assertAlmostEqual(310/span,ROWS['P030-Core']['calculations'][0]['result'],places=4)
        grid=[loaded(*args) for args in product((4.75,5.25),(.4995,.5005),(9.9,10.1),
              (99.9,100.1),(99.9,100.1),(99.9,100.1),(9.9,10.1),(0,.4))]
        self.assertTrue(all(2.024<s<2.468 and sink<.568 and dh>.186 and dl<-.177
                            for _,_,_,s,sink,dh,dl in grid))
        for k in ('P030-Core','P030-A','P030-B'):
            self.assertIn('1.15',control(k,'ONE')['range'])
            specs=values(ROWS[k])
            for osc in 'ABC':
                self.assertEqual([specs[osc+x].split()[0] for x in
                    ['Qpull','ThresholdTop','ThresholdLow','DiffTop','DiffLow']],
                    ['10k','100k','100k','100k','10k'])
        worst=5*1.43*1.04/(198+9.9+198*9.9/990)
        reserve=1-worst/(.95*(10-1.6-.205)/202)
        self.assertAlmostEqual(reserve,.08072,places=5)
        self.assertIn('20%',ROWS['P030-A']['experiment']['criterion'])
        self.assertAlmostEqual(100*reserve,ROWS['P030-A']['calculations'][0]['result'],places=5)


if __name__=='__main__':
    unittest.main()
