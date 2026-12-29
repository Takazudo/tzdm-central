"""Recompute polarities, dynamics and discharge permission from the actual C15 plans."""
from functools import lru_cache
from math import exp, log, sqrt, tanh
import re


class Network:
    def __init__(self, plan):
        self.parts={x['id']:x for x in plan['local']}
        self.jobs=[job['function'] for p in self.parts.values()
                   for job in p.get('allocation',{}).get('used',[])]
        self.gates={}
        for j in self.jobs:
            match=re.fullmatch(r'(\w+) = NAND\((\w+), (\w+)\)',j)
            if match:
                out,a,b=match.groups()
                self.gates[out]=(a,b)

    def terminals(self, key):
        return self.parts[key]['need']['terminals']

    def r(self,key):
        return self.parts[key]['limits']['ohm']

    def c(self,key):
        token=self.parts[key]['selection']['value_spec'].split()[0]
        return float(token[:-1])*{'n':1e-9,'u':1e-6}[token[-1]]

    def read(self, name, values):
        if name in values:
            return values[name]
        a,b=self.gates[name]
        return not (self.read(a,values) and self.read(b,values))

    def register(self,name):
        job,=[j for j in self.jobs if j.startswith(name+' samples ')]
        return job.split()[2],job.split()[4]

    def difference(self, name, values):
        assert name+' from + '+name+' plus and − '+name+' minus' in self.jobs
        a,b=[values[self.terminals(name+leg).split()[0]] for leg in ('plus','minus')]
        plus=a*self.r(name+'base')/(self.r(name+'plus')+self.r(name+'base'))
        return plus+(plus-b)*self.r(name+'fb')/self.r(name+'minus')

    def invert(self,name,values):
        assert name+' from + GND and − '+name+' virtual ground' in self.jobs
        legs=[k for k in self.parts if k.startswith(name+'in')]
        return -self.r(name+'fb')*sum(values[self.terminals(k).split()[0]]/self.r(k) for k in legs)


def clamps(b):
    assert b.terminals('boundtop')=='BOUND to bound tap'
    assert b.terminals('boundfoot')=='bound tap to GND'
    assert b.terminals('edge')=='1 upper anode, 3 clamp common, 2 lower cathode'
    assert b.terminals('soft')=='clamp common to soft current'
    assert any(j.startswith('soft current through switch') and j.endswith('to ERROR virtual ground') for j in b.jobs)
    for knob in (0,2,5):
        bound=knob*b.r('boundfoot')/(b.r('boundtop')+b.r('boundfoot'))
        for e in (-4,-1,0,1,4):
            volt={'ERROR':e,'bound':bound}
            for name in ('minusError','negBound','lower'):
                volt[name]=b.invert(name,volt)
            hi=b.difference('upper',volt)
            lo=volt['lower']
            assert abs(hi-(e-bound))<1e-9 and abs(lo-(e+bound))<1e-9
            current=(max(0,hi-.7)+min(0,lo+.7))/(b.r('soft')+120)
            if abs(e)<=bound+.7:
                assert current==0
            else:
                assert e*current>0  # integrator subtracts this current


@lru_cache(None)
def response(bias,ratio,rc,rd,cap,start,target,dt):
    # w is voltage across the local feedback capacitor. A hard limit on drive
    # changes the minus input during saturation. Never clamp w to hide windup.
    w=0.
    y=start
    last_bad=peak=rail=0.
    for step in range(round(3.6/dt)):
        u=max(-10,min(10,w+target))
        current=bias*tanh(u*ratio/.052)
        sense=y+rd*current
        w+=dt*((u-w)-sense)/rc
        y+=dt*current/cap
        if abs(y-target)>.001:
            last_bad=(step+1)*dt
        if abs(u)==10:
            rail=(step+1)*dt
        peak=max(peak,(y-target)*(1 if target>start else -1))
    return last_bad,peak,rail


def servo(b,name,span):
    assert name+'sense from + '+name+' damping and − '+name+'sense unity feedback' in b.jobs
    assert b.terminals(name+'feedback')==name+'sense to '+name+' feedback'
    assert b.terminals(name+'damp')==name+' damping to '+name+' node'
    assert b.terminals(name+'comp')==name+'steer to '+name+' feedback'
    assert any('current to '+name+' damping' in j for j in b.jobs)
    assert name+' from + '+name+' node and − '+name+' unity feedback' in b.jobs
    ratio=b.r(name+'positive')/(b.r(name+'positive')+b.r(name+'feed'))
    rc=b.r(name+'feedback')*b.c(name+'comp')
    rd=b.r(name+'damp')
    cap=b.c(name+'state')
    for knob in (0,5):
        bias=(9.8-knob)/b.r(name+'abc')
        g=19.2*bias*ratio
        omega=sqrt(g/(rc*cap))
        zeta=rd*cap*omega/2
        assert .7<zeta<1.1
        for start,end in [(0,.05),(.05,0),span,span[::-1]]:
            params=(bias,ratio,rc,rd,cap,start,end)
            t,peak,rail=response(*params,20e-6)
            fine=response(*params,10e-6)
            assert abs(t-fine[0])<.001 and abs(peak-fine[1])<.0001
            if abs(end-start)<.1:
                assert rail==0 and peak<.003 and t<.15
            else:
                assert 0<rail<t<3.5 and t-rail<.2 and peak<.012
            if name=='A' and not knob:
                assert response(bias,ratio,rc,rd,cap,-2.4,2.4,20e-6)[0]<.95
            print(name,round(bias*1e6,2),start,end,'settle/peak/last rail',*(round(x,6) for x in fine))


def timer(b,name,recoil):
    guard=name+'guard'
    assert b.terminals(name+'feed')=='+REF to '+name+' charge'
    assert b.terminals(name+'drain')==name+' ramp to '+name+' sink'
    assert b.terminals(name+'top')=='+REF to '+name+' threshold'
    assert b.terminals(name+'base')==name+' threshold to GND'
    assert b.register(guard+'request')==('5V','not'+name)
    assert any(j.startswith(guard+' on '+guard+'request rise') for j in b.jobs)
    assert name+' charge through switch high on '+name+' to '+name+' ramp' in b.jobs
    assert name+' sink through switch high on not'+name+' to GND' in b.jobs
    assert name+'empty open collector, + '+name+' threshold and − '+name+'read' in b.jobs
    guard_ms=.7*b.r(guard+'R')*b.c(guard+'C')*1000
    threshold=5*b.r(name+'base')/(b.r(name+'top')+b.r(name+'base'))
    assert guard_ms*.99*.8>12 and .045<threshold<.055
    if name=='lag':
        assert b.register('donerequest')==('5V','notlagguard')
        assert b.register('releaserequest')==('5V','notlag')
    # Model two independently necessary conditions, including stuck-high ramp.
    for active in (False,True):
        for empty in (False,True):
            for guarding in (False,True):
                ins={name+'empty':empty,'not'+guard:not guarding,'not'+name:not active,
                     'notbusy':not active,'RUN':True,'notblank':True}
                permission=empty and not guarding
                if name=='dwell':
                    for high in (True,False):
                        ins.update(STATE=high,notSTATE=not high)
                        for demand in (False,True):
                            ins.update(upward=demand and not high,downward=demand and high)
                            clock=b.read(b.register('STATE')[1],ins)
                            assert clock==(permission and demand and not active)
                else:
                    d,_=b.register('rest' if name=='rest' else 'busy')
                    assert b.read(d,ins)==(active or permission)
    # Use the worse of an early request and the measured guard. An expired
    # time alone must not release a state if the capacitor remains charged.
    for h in (1/3,.5,2/3):
        for delay in (0,.1,1,12,guard_ms,guard_ms+1):
            admitted=max(delay,guard_ms)
            initial=5*h*exp(-admitted/((b.r(name+'drain')*1.01+360)*b.c(name+'cap')*1200))
            assert initial<threshold
            tau=(b.r(name+'feed')+120)*b.c(name+'cap')
            interval=tau*log((5-initial)/(5*(1-h)))
            assert interval>-.999*tau*log(1-h)
            if recoil:
                # A preceding rising state favours a downward reversal and vice versa.
                assert 'recoil = (kick − GND) × (RECOIL − GND) / 10 V + GND' in b.jobs
                assert b.invert('opposing',{'recoil':1})==-1
                for sign in (-1,1):
                    kick=-sign*2.5*exp(-(interval+admitted/1000)/(b.r('kickreturn')*b.c('kickseries')))
                    assert kick*sign<0
                    high=sign>0
                    # With WALL at minimum the residual can reverse the state.
                    # Raising the wall removes the pending request.
                    for wall in (.098,2.598):
                        inputs=dict(STATE=high,notSTATE=not high,RUN=True,notblank=True,
                                    notdwell=True,upward=kick>wall,downward=kick<-wall)
                        for ready in (False,True):
                            inputs.update(dwellempty=True,notdwellguard=ready)
                            assert b.read(b.register('STATE')[1],inputs)==(ready and abs(kick)>wall)



def endpoints(b):
    assert 'common = (shared − GND) × (LINK − GND) / 10 V + GND' in b.jobs
    assert 'mix = (private − GND) × (residual − GND) / 10 V + common' in b.jobs
    for name in ('blend','goalA','goalB'):
        assert b.r(name+'fb')==b.r(name+'ground')==100000
    assert abs(.8*(3*.01+5*.012)+.075-.147)<1e-9
    for sign in (-1,1):
        for residual in (0,40,500):
            link=sign*(5-10*residual/10000)
            branch=b.r('absolutehi' if sign>0 else 'absolutelo')+120
            absolute=abs(link)*b.r('absolutebias')/(branch+b.r('absolutebias'))
            private=b.difference('residual',{'+REF':5,'absolute':absolute})
            assert (abs(link/5-sign)<=.01 and abs(private/5)<=.012)==(residual!=500)
            for sample in (-5,0,5):
                out=.8*(3*link+sample*private)/5
                if residual==500 and sample==0:
                    assert abs(out-sign*2.16)<1e-9 and abs(out-sign*2.4)>.15
                if residual<=40:
                    assert abs(out-sign*2.4)+.075<.15


def reject_old(plans):
    def reject(fn,*args):
        try:
            fn(*args)
        except AssertionError:
            return
        raise AssertionError('regression escaped '+fn.__name__)

    drift=Network(plans['P071-Core'])
    drift.parts['lowerin1']['need']['terminals']='bound to lower virtual ground'
    reject(clamps,drift)
    for key,name,span in [('P072-B','KEPT',(-4,4)),('P073-B','B',(-5,5)),('P075-A','SHADE',(0,5))]:
        old=Network(plans[key])
        old.parts[name+'feedback']['need']['terminals']=name+' to '+name+' feedback'
        reject(servo,old,name,span)
    old=Network(plans['P075-B'])
    old.gates['inhibit']=('notblank','notdwell')
    reject(timer,old,'dwell',True)
    # Reproduce the old residual-charge failure with the charge feed still on.
    floor=5*1.62/101.62
    for gap,expected in [(.1,7),(1,37.23)]:
        v=floor+(2.5-floor)*exp(-gap/(1.62*100/101.62))
        assert abs(max(7,100*log((5-v)/2.5))-expected)<.01
    print('Rejected wrong clamp sign, three downstream sense paths and premature dwell release.')


def check(plans):
    from copy import deepcopy
    reject_old(deepcopy(plans))
    for key,plan in plans.items():
        b=Network(plan)
        if key.startswith('P071'):
            clamps(b)
        if key.startswith('P072'):
            servo(b,'KEPT',(-4,4))
        if key.startswith('P073'):
            endpoints(b)
            for name in 'AB':
                servo(b,name,(-5,5))
        if key.startswith('P075'):
            servo(b,'SHADE',(0,5))
            timer(b,'dwell',key.endswith('-B'))
        if key=='P071-B':
            timer(b,'rest',False)
        if key=='P073-B':
            timer(b,'lag',False)
