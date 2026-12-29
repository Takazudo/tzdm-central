"""Count individual obligations before recipe expansion. Pilot helpers are read only."""
import json
from pathlib import Path
from prototype.C01.parts import Build, API, REG, VALUES, select

ROOT = Path(__file__).resolve().parent
OWNER = json.loads((ROOT / 'identities.json').read_text())
DATE = '2026-12-27'
R = {'R499r':('C137714',499), 'R470':('C114669',470), 'R24':('C137760',24000),
     'R5760':('C861489',5760), 'R1500':('C705741',1500), 'R499':('C131054',499000),
     'R1200':('C137774',1200000), 'R2490':('C482797',2490000), 'R15k':('C114661',15000),
     'R200':('C105574',200000)}
SPECS = {c:(str(r)+' Ω','0.1%' if k in ('R5760','R1500') else '1%','0.1 W, 75 V') for k,(c,r) in R.items()}
SPECS.update(C2873620=('Quad low-current amplifier','limits by parameter','2.7…40 V total'), C107054=('560 pF C0G','5%','50 V'),
             C7374=('−5 V regulator','AC grade, confirm loaded limits','−7…−20 V input, 100 mA ceiling'),
             C5645=('8 to 1 analog switch','limits by parameter','5 V unipolar proposal'),
             C9900110722=('Temperature compensated VCO','trim individually','+10…18 V, external −5 V'),
             ssi=('Four exponential current cells','limits by parameter','±4…18 V'),
             pll=('CMOS phase locked loop','limits by parameter','5 V operating point'),
             enc=('8 input priority encoder','limits by parameter','2…6 V'))
for code,value in [('C719176',10000),('C720649',500),('C720648',20000)]:
    SPECS[code]=(str(value)+' Ω trimmer','25%','0.15 W at 70 °C, 50 V max')
TI='https://www.ti.com/lit/ds/symlink/'
FRESH={
 'pll':('Texas Instruments','CD4046BPWR','TSSOP-16 (PW)',TI+'cd4046b.pdf','SCHS043B',
        'index 0 printed 3-124 pins, index 3 printed 3-127 Fig 4, package addendum p1',
        'DigiKey','296-14109-2-ND','https://www.digikey.com/en/products/detail/texas-instruments/CD4046BPWR/525911'),
 'enc':('Texas Instruments','SN74HC148DR','SOIC-16 (D)',TI+'sn74hc148.pdf','SCLS109H',
        'indices 2–4 printed 3–5 pin diagram, 6.2 and 6.5, function table and package addendum',
        'LCSC','C6819','https://www.lcsc.com/product-detail/C6819.html'),
 'ssi':('Sound Semiconductor','SSI2164S-TU','16-lead SOP, 150 mil',
        'https://www.soundsemiconductor.com/downloads/ssi2164datasheet.pdf','Rev 3.4',
        'indices 1–4 printed 2–5 order table, terminal descriptions, input networks and unused channels',
        'Thonk',None,None)
}


def choice(code):
    if code not in SPECS:
        return select(code)
    gaps=[]
    def gap(field,why,how):
        gaps.append(dict(field=field,consequence=why,resolve=how))
    sources=[]
    if code in OWNER:
        row=OWNER[code]
        maker,mpn,pkg,url,rev,loc,date,order_url,order_date=[row[k] for k in
            'manufacturer mpn package document revision locator date order_url order_date'.split()]
        vendor,order='JLCPCB',code
        primary=row['authority']=='MANUFACTURER_PRIMARY'
        if code=='C7374':
            primary=True
            url,rev,date=TI+'mc79l.pdf','SLVS011D',DATE
            loc='Indices 0–2 printed 1–3 D package map, order table, recommended input and AC output at 1…40 mA'
        if code=='C5645':
            primary=True
            url='https://assets.nexperia.com/documents/data-sheet/74HC_HCT4051.pdf'
            rev,date='Rev. 12, 21 March 2024',DATE
            loc='Indices 1, 3–7 printed 2, 4–8 PW package, pin map, truth table, supplies and peak ON resistance at 4.5 V'
        sources.append(dict(id='owner-'+code,authority='project',url=row['owner'],
            revision=row['owner'].split('/blob/')[1].split('/')[0],date=row['project_date'],
            locator='LINES · '+mpn+' · '+code+' · '+row['project_source'],
            conditions='Pinned design comparison only',verdict='NEEDS BENCH'))
    else:
        maker,mpn,pkg,url,rev,loc,vendor,order,order_url=FRESH[code]
        date=order_date=DATE
        primary=True
    spec,tol,rating=SPECS[code]
    f=dict(manufacturer=maker,mpn=mpn,package=pkg,suffix=mpn,supplier=vendor,order_code=order,
           value_spec=spec,tolerance=tol,rating=rating,assembly='unresolved',
           rationale='Check JLCPCB standard process, Global Sourcing, then consignment',gaps=gaps)
    gap('assembly','No process commitment','Confirm '+mpn+' acceptance, temperature, wash and test sequence')
    def tokens(names):
        return ' · '.join(k+'='+f[k] for k in names.split())
    if not primary:
        gap('manufacturer evidence','Mirrored document only','Check '+mpn+' operating limits and pins on current manufacturer issue')
    sources.append(dict(id='spec-'+code,authority='manufacturer' if primary else 'project',
        url=url,revision=rev,locator=loc,date=date,
        conditions=tokens('manufacturer mpn package suffix value_spec tolerance rating')+' · Identity and stated envelope only',
        verdict='PASS - primary-source confirmed' if primary else 'UNSOURCED'))
    if code=='C5645':
        sources.append(dict(id='orderable-C5645',authority='manufacturer',
            url='https://www.nexperia.com/chemical-content/74HC4051PW.html',revision='Product database '+DATE,
            locator='12NC 935187480118, OPN and SOT403-1 package row',date=DATE,
            conditions=tokens('manufacturer mpn package suffix value_spec tolerance rating')+' · Orderable identity only, electrical fields from spec-C5645',
            verdict='PASS - primary-source confirmed'))
    if order_url:
        uncertain=code=='C9900110722'
        if uncertain:
            gap('brand','Service identity does not establish ALFA manufacture','Require traceable AS3340AD SOIC lot and confirm −5 V before final fit')
        sources.append(dict(id='order-'+code,authority='supplier',url=order_url,revision='Listing '+order_date,
            date=order_date,locator='MPN, package and order row',
            conditions=('AS3340AD SOIC-16-150mil, brand shown as JLCPCB Assembly' if uncertain else
                        tokens('manufacturer mpn package supplier order_code')),
            verdict='UNSOURCED' if uncertain else 'CONFIRMED - distributor identity only'))
    else:
        gap('order_code','No exact tube suffix established by the shop listing',
            'Match SSI2164S-TU tube label and distributor order code to the maker order table')
        sources.append(dict(id='lead-ssi',authority='supplier',url='https://www.thonk.co.uk/shop/ssi2164/',
            date=DATE,revision='Web listing '+DATE,locator='Product name and SKU',
            conditions='Ecomp_Chip_SSI_2164_Red names SSI2164 SOP/SOIC-16 only. Tube suffix open',verdict='UNSOURCED'))
        sources.append(dict(id='shop-ssi',authority='project',revision='f4d617be44ae93662578301b24a5e621a1c5b227',
            date=DATE,url='https://github.com/Takazudo/tzdm-central/blob/f4d617be44ae93662578301b24a5e621a1c5b227/doc/src/content/docs/project/hand-parts.mdx',
            locator='SSI2164S-TU shop row',conditions='Thonk lead only, no exact code',verdict='UNSOURCED'))
    return f,sources


class Tone(Build):
    def part(self,key,block,code,kind,role,terminals,**params):
        if code=='C2057327' and block in ('hands','path') and not (self.study==28 and block=='path'):
            code='C2873620'
        f,src=choice(code)
        need=dict(id=key,block=block,role=role,kind=kind,terminals=terminals)
        self.plan['local'].append(dict(id=key,need=need,selection=f,sources=src,
            reason=role+' requires '+terminals,
            test='Check '+key+' at both limits and on reset, including the stated experiment',**params))

    def rc(self,key,val,ends,v=5.3,block='path'):
        if val in R:
            code,r=R[val]
            limits=dict(ohm=r,pct=float(SPECS[code][1][:-1]),W=.1,V=75)
        elif val=='C560':
            code,limits='C107054',dict(V=50)
        else:
            code={**VALUES,'R100r':'C105588','R3':'C705772','C10u':'C13585'}[val]
            limits=REG[code]['limits']
        self.part(key,block,code,'passive',ends,ends,limits=limits,stress=v)
        return key

    def chip(self,key,code,pins,jobs,rails,block='path',park=()):
        bypass={rail:self.rc(key+rail,cap,key+' '+rail+' to GND',peak,block)
                for rail,cap,peak in rails}
        def entries(rows):
            return [dict(slot=s,function=f) for s,f in rows]
        allocation=dict(instance=key,capacity=len(jobs)+len(park),used=entries(jobs),
                        unused=entries(park),bypass=list(bypass.values()))
        self.part(key,block,code,'ic',SPECS[code][0],pins,allocation=allocation,
                  rails=bypass,programming=None)

    def pair(self,name,top,bottom,high,low='GND',peak=12,block='path'):
        self.rc(name+'Top',top,high+' to '+name,peak,block)
        self.rc(name+'Low',bottom,name+' to '+low,peak,block)
        return name

    def diodes(self,name,anode,middle,cathode,code='C2500'):
        self.part(name,'path',code,'discrete','Steering and limiting',
                  '1 anode '+anode+', 3 midpoint '+middle+', 2 cathode '+cathode)

    def vca(self,src,control,dest,rin='R51'):
        if not hasattr(self,'cells'):
            self.cells=[]
        key='cell'+str(1+len(self.cells))
        self.rc(key+'In',rin,src+' to '+key+' current input',12)
        self.rc(key+'R','R499r',key+' input to damping junction',2)
        self.rc(key+'C','C560',key+' damping junction to GND',12)
        self.cells.append(key+' from '+src+', VC '+control+', current to '+dest)

    def receiver(self,name,r='R51'):
        self.rc(name+'R',r,name+' feedback to '+name+'Bus',12)
        self.rc(name+'C','C22p',name+' across feedback',12)
        return self.amp(name,'GND',name+'Bus')

    def pack(self):
        ar=getattr(self,'cells',[])
        for i in range(0,len(ar),4):
            pins='2/3/4 7/6/5 10/11/12 15/14/13'.split()
            used=list(zip(pins,ar[i:i+4]))
            self.chip('gain'+str(i//4+1),'ssi','16 VCC, 9 VEE, 8 GND, 1 open AB. Input/control/output',
                      used,[('VCC','C100',12),('VEE','C100',12)],
                      park=[(k,'Ground input, control and output') for k in pins[len(used):]])
        super().pack()
