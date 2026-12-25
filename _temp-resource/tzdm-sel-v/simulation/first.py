'''First simulation of the tzdm-sel-v circuit with a simple op amp. Needs ngspice and numpy. Writes d.cir beside itself.'''
import subprocess,re,numpy as np
OP=""".subckt op p n o vp vm
Rin p n 1e12
Cin p n 3p
G1 0 x p n 1m
R1 x 0 1e9
C1 x 0 15.9p
D1 x cp dl
Vcp cp 0 11.3
D2 cn x dl
Vcn cn 0 -11.3
E1 y 0 x 0 1
Ro y o 50
.ends
.model dl d(n=0.01)
.model led d(is=1e-20 n=1.8)
"""
def deck(vin,s=(.2,.5,1.),w=(1,1,1),ve=0,we=.5,pos=2,ctl='',load='',main='Rl MOUT 0 100k'):
  d=['* selv',OP,'V5 P5 0 5','XR 0 nf N5 0 0 op','Ra P5 nf 51k','Rb nf N5 51k','Cb nf N5 22p']
  for i in range(3):
    k=i+1; a=s[i]*1e4+.001; b=1e4-s[i]*1e4+.001; pw=w[i]*1e5+.001; pr=1e5-w[i]*1e5+.001
    d+=[f'Vi{k} IN{k} 0 {vin[i]}',
     f'Rpa{k} IN{k} W{k} {pw}',f'Rpb{k} W{k} 0 {pr}',   # clockwise: wiper at ground = gain -1, inverted again by the sum
     f'R1{k} IN{k} AF{k} 100k',f'Ci{k} IN{k} AF{k} 22p',f'R2{k} AF{k} AT{k} 100k',f'Ca{k} AF{k} AT{k} 22p',f'R3{k} W{k} AP{k} 10k',f'XA{k} AP{k} AF{k} AT{k} 0 0 op',
     f'Rsa{k} 0 S{k} {a}',f'Rsb{k} S{k} N5 {b}',
     f'R4{k} S{k} SF{k} 100k',f'R5{k} AT{k} SF{k} 100k',f'R6{k} SF{k} V{k} 100k',f'Cs{k} SF{k} V{k} 22p',f'XS{k} 0 SF{k} V{k} 0 0 op',
     f'Ro{k} V{k} OUT{k} 1k',f'Rlo{k} OUT{k} 0 100k']
  ra,rc=(0.02,1e12) if pos==1 else (1e12,0.02) if pos==3 else (1e12,1e12)
  if pos!='t': d+=[f'Rta V1 COM {ra}',f'Rtc V3 COM {rc}']
  d+=['Cta V1 COM 1p','Ctc V3 COM 1p','Rmid V2 COM 4.7k','XB COM CB CB 0 0 op',f'Ve EXT 0 {ve}',f'Rea EXT WE {1e5-we*1e5+.001}',f'Reb WE 0 {we*1e5+.001}','Re1 EXT EF 100k','Ci EXT EF 22p','Re2 EF EA 100k','Ce EF EA 22p','Re3 WE EP 10k','XE EP EF EA 0 0 op','Rm1 CB MP 10k','Rm2 EA MP 10k','Rg MF 0 10k','XM MP MF MD 0 0 op','Rf MF MOUT 10k',f'Cf MF MD {CF}','Rm MD MOUT 1k',main,load]
  return '\n'.join(d+['.control',ctl,'quit','.endc','.end'])
CF='220p'
def run(d):
  open('d.cir','w').write(d); r=subprocess.run(['ngspice','-b','d.cir'],capture_output=True,text=True,stdin=subprocess.DEVNULL); return r.stdout+r.stderr
def dc(**k):
  o=run(deck(ctl='op\nprint v(v1) v(v2) v(v3) v(mout) v(out1)',**k)); return [float(x) for x in re.findall(r'v\(\w+\) = (\S+)',o)]

def dc(**k):
  o=run(deck(ctl='op\nprint v(v1) v(v2) v(v3) v(mout) v(out1)',**k)); return [float(x) for x in re.findall(r'v\(\w+\) = (\S+)',o)]
for p in(1,2,3): print('switch',p,'offset jack empty',dc(vin=(0,0,0),pos=p))
for we in(0,.25,.5,.75,1): print('EXT +3 V, knob',we,'MAIN-V2 =',round((lambda r:r[3]-r[1])(dc(vin=(0,0,0),pos=2,ve=3,we=we)),4))
print('short MAIN',dc(vin=(0,0,0),pos=3,main='Rl MOUT 0 0.01'))
def ac(vin,pos,**k):
  o=run(deck(vin,pos=pos,ctl='ac dec 1 100 100k\nprint db(v(mout))',s=(0,0,0),**k)); return [(float(a),round(float(b),3)) for a,b in re.findall(r'^\d+\s+(\S+)\s+(\S+)',o,re.M)]
print('channel 2 to MAIN',ac((0,'0 ac 1',0),2)); print('channel 1 leaking at centre',ac(('0 ac 1',0,0),2))
print('EXT, knob right',ac((0,0,0),2,ve='0 ac 1',we=1)); print('EXT, knob centre',ac((0,0,0),2,ve='0 ac 1',we=.5))
for c in('1p','1n','10n'):
  o=run(deck((0,'pulse(0 1 10u 10n 10n 1 2)',0),pos=2,s=(0,0,0),main=f'Rl MOUT 0 100k\nCl MOUT 0 {c}',ctl='tran 0.1u 400u\nmeas tran mx max v(mout)\nmeas tran fin find v(mout) at=390u'));print('step, cable',c,re.findall(r'(mx|fin)\s+=\s+(\S+)',o))

print('channel 1 at MAIN, atten knob centre',ac(('0 ac 1',0,0),1,w=(.5,1,1)))
for CF in('100p','220p','330p','470p'):
  o=run(deck((0,'pulse(0 1 10u 10n 10n 1 2)',0),pos=2,s=(0,0,0),main='Rl MOUT 0 100k\nCl MOUT 0 10n',ctl='tran 0.1u 400u\nmeas tran mx max v(mout)'));print('Cf',CF,'10 nF peak',re.findall(r'mx\s+=\s+(\S+)',o),ac((0,'0 ac 1',0),2)[-2:])
