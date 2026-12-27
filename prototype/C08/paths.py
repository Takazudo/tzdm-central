"""Five independent analog families. Names in the equations are logical signal labels."""
def gain(d,b,source,out,control):
    d.cell(b,'negative'+out,source,control)
    d.invert(b,out,{'negative'+out:'b'},'b')

def product(d,b,x,y,z,w,x2='ground'):
    d.stage(b,f'X1 {x}, X2 {x2}, Y1 {y}, Y2 ground, Z {z}, W {w}','multiply')

def harmonic(d):
    d.block('drive','Set the polynomial scale','Convert DRIVE and modulation to exponential gain',
            'Unity inversion after current to voltage conversion. EC = 0.125 − DRIVE/20 − D-CV/40 V.')
    d.block('multiply','Generate signed products','S = x·y/10, C = x·S/10 − 3x/16',
            'SOIC four quadrant pair. Buffered negative x divider 130 kΩ over 30 kΩ feeds the second Z.')
    d.block('draw','Extract and sum partials','E = 2.5 − 2S and O = −10C. OUT is one third of the three drawbars.',
            'Each tap precedes its level. Invert the sum twice, first through a divider-equivalent 30 kΩ input per voice.')
    d.front('iIN','drive','Sine, mark 5 V peak at unity','5 V peak with X empty, reduce x to 2 V peak before patching X' if d.b else '±5 V nominal')
    d.front('kDRIVE','drive','Raise amplitude to trade cancellation for root leakage','0–5 V, unity at 2.5 V without CV')
    d.front('iD-CV','drive','Positive opens drive','±1 V')
    d.flow('rack','drive','-REF')
    d.divider('drive','halfRef','-REF','r','ground','r')
    ctrl={'halfRef':'rr','DRIVE':'rr','D-CV':'rrrr'}
    if d.a:
        d.block('match','Follow mean square','Close a slow negative feedback loop around the input gain',
                'Two buffered 1 MΩ × 1 µF stages avoid audio ripple. Error amplifier subtracts 1.25 V and inverts ×4.')
        d.front('tMATCH','match','Free holds the correction at zero. Auto returns the filtered error to gain.','Two throws',
                ends=('ground','correction'),states=['FREE','AUTO'])
        d.flow('multiply','match','S')
        d.flow('match','drive','MATCH')
        d.flow('rack','match','-REF')
        for n,src in enumerate(['S','avg0']):
            d.part('match','meanR'+str(n),'m',src+' to slow node '+str(n))
            d.part('match','meanC'+str(n),'u','slow node '+str(n)+' to ground')
            d.buffer('match','slow node '+str(n),'avg'+str(n))
        d.invert('match','correction',{'avg1':'a','-REF':'bb'},'bb')
        ctrl['MATCH']='rr'
    d.invert('drive','EC',ctrl,'a')
    gain(d,'drive','IN','x','EC')
    d.flow('drive','multiply','x negativex')
    d.flow('drive','draw','x')
    if d.b:
        d.front('iX','multiply','Replace the second factor only. A grounded plug kills both products.','±5 V input, use 4 V peak with x at 2 V peak',normal='x through 1.5 kΩ')
        d.part('drive','normalLimit','f','x to X jack normal via protected feed',24)
        d.flow('drive','face','xNormal')
    product(d,'multiply','x','X' if d.b else 'x','ground','S')
    d.divider('multiply','cancel','negativex','rba','ground','ba')
    product(d,'multiply','x','S','cancel','C')
    d.flow('multiply','draw','S C')
    d.flow('rack','draw','-REF')
    d.invert('draw','E',{'S':'b','-REF':'bbbb'},'bb')
    d.invert('draw','O',{'C':'a'})
    for label,node in [('ROOT','x'),('H2','E'),('H3','O')]:
        d.front('s'+label,'draw','Raise '+node+' in OUT only','mute to unity',ends=('ground',node))
    d.invert('draw','negativeMix',{x:'ba' for x in ['ROOT','H2','H3']},'a')
    d.invert('draw','OUT',{'negativeMix':'r'})
    d.front('oEVEN','draw','E direct, including DC','2.5 V peak at calibration')
    d.front('oODD','draw','O direct, including leakage','3.125 V peak calibrated with X empty, up to 5.35 V peak in the reduced patch (ideal)' if d.b else '3.125 V peak ideal')
    d.front('oOUT','draw','Scaled sum of partials','≤3.55 V peak at calibration')

def pole(d,p,x,ec):
    # L = k/s (x-L), H = x-L
    d.diff('poles','H'+p,x,'L'+p)
    d.invert('poles','N'+p,{'H'+p:'b'},'b')
    d.cell('poles','L'+p,'N'+p,ec,True)

def window(d):
    d.block('edges','Move independent boundaries','Pre-sum each external modulation with its slider before common shift',
            'EC = 1.2 − 0.2(slider + edge CV) − 0.02 SHIFT. '+('Sample both negative sums on one hold command.' if d.b else 'Both sums track continuously.'),'mixed' if d.b else 'analog')
    d.block('poles','Separate pass and reject bands','Each pole makes L = k(X−L)/s and H = X−L',
            'A difference stage, inversion and a 1 nF current integrator form one stable real pole. Cascade LOW high-pass then HIGH low-pass twice.')
    d.block('subtract','Return the complement','REST = original input minus selected BAND','Unity difference cell senses the pre-cable band voltage.')
    d.front('iIN','poles','Wideband source','±4 V')
    d.flow('poles','subtract','IN')
    d.front('bSHIFT','edges','Transpose both edges even during hold','±5 V, ±0.50 octave')
    d.flow('rack','edges','-REF')
    d.buffer('edges','-REF','neg5')
    if d.b:
        d.front('iLOCK','edges','High freezes both edges. Low tracks both.','0–5 V, ≥1 ms low before capture')
        d.flow('rack','edges','5V','power')
        d.stage('edges','Invert LOCK to TRACK','nand')
    for p,s in [('L','LOW'),('H','HIGH')]:
        d.front('s'+s,'edges','Raise '+s+' cutoff','0–5 V, ≈5 octaves')
        d.front('i'+p+'-CV','edges','Positive raises '+s,'±0.5 V, nominal octave/V')
        d.invert('edges','sum'+p,{s:'r',p+'-CV':'r'})
        if d.b:
            d.part('edges','feed'+p,'k','sum'+p+' to switch source',6)
            d.stage('edges',p+' limited sum to hold drain on TRACK','mux')
            for i in '12':d.part('edges','hold'+p+i,'t',p+' drain to ground, parallel storage')
            d.buffer('edges',p+' guarded drain','held'+p)
        d.invert('edges','pos'+p,{('held' if d.b else 'sum')+p:'r'})
        d.invert('edges','EC'+p,{'pos'+p:'r','SHIFT':'m','-REF':'r','neg5':'rrrrr'},'b')

        d.flow('edges','poles','EC'+p)
    pole(d,'1','IN','ECL')
    pole(d,'2','H1','ECH')
    pole(d,'3','L2','ECL')
    pole(d,'4','H3','ECH')
    d.front('kSLOPE','poles','Interpolate one and two complete windows'+('. In OUT mode the outer pair bypasses SLOPE.' if d.a else ''),'6 to 12 dB/octave per flank',ends=('L2','L4'))
    if d.a:
        pole(d,'5','IN','ECH')
        d.divider('poles','outer','L1','r','H5','r')
        d.front('tORDER','poles','Pass selects the window. Outer selects half the sum below LOW and above HIGH.','Series or parallel',ends=('SLOPE','outer'),states=['PASS','OUT'])
    d.flow('poles','subtract','ORDER' if d.a else 'SLOPE')
    d.diff('subtract','REST','IN','ORDER' if d.a else 'SLOPE')
    d.front('oBAND','subtract','Selected bands before subtraction','±4 V sine target')
    d.front('oREST','subtract','Dry minus BAND','±8 V design range')

def vowel(d):
    d.block('source','Excite the resonators','Blend the external source with AC coupled white noise',
            'Fixed programmed noise generator, filtered white output and passive blend.'+(' A product of the source difference and a slewed gate overrides the blend.' if d.b else ''),'mixed')
    d.block('pitch','Maintain octave intervals','Offset the common bus separately for each resonance',
            'EC = base − 0.1 F − 0.02 SIZE − 0.2 SCALE. WIDTH sets damping independently.')
    d.block('tract','Three parallel state-variable bands','Integrate inverted high then inverted band, feed both back',
            'H = −0.1 source − L − D, B = −kH/s, L = −kB/s, D = −dB. Keep each triplet in a separate quad.')
    solo,tap=('Isolate the F3 band on HIGH','Feed HIGH from B3 even when F2 is higher.') if d.key=='P038-Core' else (
              'Preserve a high solo','Independent high tap.')
    d.block('voice',solo,'Average the three B voltages for VOICE',
            'One inverting average then polarity restoration. '+tap)
    d.flow('rack','source','5V','power')
    d.flow('rack','pitch','-REF')
    d.front('iIN','source','Saw or external noise','±4 V')
    d.stage('source','White pulses to reconstruction filter','white')
    d.part('source','noiseR','e','pin 3 to white filter')
    d.part('source','noiseC','n','white filter to ground')
    d.part('source','blockDC','d','white filter to AC input')
    d.part('source','returnDC','m','AC input to ground')
    d.buffer('source','AC input','air')
    d.front('kBREATH','source','Turn toward filtered noise from external saw','dry to air',ends=('IN','air'))
    excite='BREATH'
    if d.b:
        d.front('iWHISP','source','High fades to full air, low restores BREATH','0–5 V, hold 100 ms')
        d.part('source','slewR','a','WHISP logic to ramp')
        d.part('source','slewC','u','ramp to ground')
        d.buffer('source','ramp','g')
        product(d,'source','air','g','ground','wind','BREATH')
        d.invert('source','fadeNeg',{'wind':'a','BREATH':'b'},'b')
        d.invert('source','fade',{'fadeNeg':'r'})
        excite='fade'
    d.flow('source','tract',excite)
    if d.a:
        d.block('notch','Cut only the middle excitation','Bootstrap the common returns of a balanced twin T',
                'Two 10 kΩ arms with 20 nF shunt, two 10 nF arms with 5 kΩ shunt. Return both to 20/21 of filtered voltage.')
        d.flow('source','notch',excite)
        for n in '12':
            d.part('notch','armR'+n,'a',['BREATH to R midpoint','R midpoint to notch sense'][int(n)-1])
            d.part('notch','armC'+n,'t',['BREATH to C midpoint','C midpoint to notch sense'][int(n)-1])
            d.part('notch','footR'+n,'a','C midpoint to bootstrap, parallel')
            d.part('notch','footC'+n,'t','R midpoint to bootstrap, parallel')
        d.buffer('notch','notch sense','dip')
        d.divider('notch','bootstrap','dip','a','ground','rr')
        d.front('sNASAL','notch','Fade the F2 excitation into the 1.59 kHz notch','dry to full notch',ends=('BREATH','dip'))
        d.flow('notch','tract','NASAL')
    d.front('bSIZE','pitch','Shift all peaks together. Positive raises frequencies.','±5 V, ±0.50 octave')
    d.front('iSCALE','pitch','External transpose','±0.5 V at ≈1 octave/V')
    d.front('sWIDTH','pitch','Increase damping and broaden all bands','0–5 V, Q ≈5.72 to 2.39')
    d.invert('pitch','damping',{'-REF':'r','WIDTH':'rr'},'a')
    d.flow('pitch','tract','damping')
    d.divider('pitch','neg4','-REF','b','ground','bbbb')
    d.divider('pitch','neg3','-REF','b','ground','ba')
    for p,ref in zip('123',['-REF','neg4','neg3']):
        d.front('sF'+p,'pitch','Raise peak '+p+' without changing the other two','0–5 V, 2.52 octaves')
        d.invert('pitch','EC'+p,{'F'+p:'r','SIZE':'rrrrr','SCALE':'bba',ref:'bba'},'a')
        d.flow('pitch','tract','EC'+p)
        src='NASAL' if d.a and p=='2' else excite
        d.invert('tract','H'+p,{src:'r','L'+p:'a','D'+p:'a'},'a')
        d.cell('tract','B'+p,'H'+p,'EC'+p,True)
        d.cell('tract','L'+p,'B'+p,'EC'+p,True)
        d.cell('tract','D'+p,'B'+p,'damping')
        d.stage('tract',None,'cell')
        d.flow('tract','voice','B'+p)
    d.invert('voice','negativeVoice',{'B'+p:'ba' for p in '123'},'a')
    d.invert('voice','VOICE',{'negativeVoice':'r'})
    d.front('oVOICE','voice','Three-band mean','±3 V design target')
    d.front('oHIGH','voice','B3 alone','±3 V design target')

def terraces(d):
    d.block('span','Set the terrace walls','Build symmetric boundaries around the biased waveform',
            'V = 1 + 0.4 STEP + 0.2 S-CV. Buffered outer values and one-third taps set four transitions.')
    d.block('compare','Read the thermometer','Compare level-shifted signal and references in the positive domain',
            'Buffer each midpoint with +5 reference. One offsetX follower drives four plus inputs. Each threshold follower drives one minus input. Each collector has a pull-up to logic and a Schmitt inverter.','mixed')
    d.block('dac','Turn counts into plateaux','Read complementary thermometer bits as negative weights',
            'Four equal 100 kΩ inputs and 20 kΩ feedback. Two −5 V branches add 2 V. Capture, when present, precedes conversion.','mixed')
    d.block('error','Expose the missing voltage','Subtract the staircase from the original input','Equal-ratio subtractor and separate dry to wet fade.')
    d.flow('rack','span','-REF')
    for b in ['compare','dac']:d.flow('rack',b,'5V +REF','power')
    d.flow('rack','dac','-REF')
    d.front('iIN','span','Triangle or audio','±3 V')
    d.front('kDRIVE','span','Set amplitude presented to the thresholds','silence to unity',ends=('ground','IN'))
    d.front('bBIAS','span','Offset only the comparator signal','±5 V for ±1 V offset')
    d.front('sSTEP','span','Increase the span, leaving DAC heights fixed','0–5 V')
    d.front('iS-CV','span','Positive spreads the boundaries','±2 V')
    d.invert('span','negX',{'DRIVE':'r','BIAS':'rrrrr'})
    d.invert('span','X',{'negX':'r'})
    d.invert('span','negSpan',{'STEP':'bba','S-CV':'r'},'b')
    d.invert('span','V',{'negSpan':'r','-REF':'rrrrr'})
    d.invert('span','negV',{'V':'r'})
    d.divider('span','third','V','rr','ground','r')
    d.divider('span','negThird','negV','rr','ground','r')
    d.flow('span','error','IN')
    d.flow('span','compare','X negV negThird third V')
    for x in ['X','negV','negThird','third','V']:
        d.divider('compare','offset'+x,x,'r','+REF','r')
    for j,ref in enumerate(['negV','negThird','third','V']):
        bit='Q'+str(j)
        d.stage('compare',f'plus offsetX, minus offset{ref}, collector T{j} high above threshold','cmp')
        d.part('compare','pull'+str(j),'e','T'+str(j)+' to logic +5 V',5.25)
        d.stage('compare',f'Invert T{j} to N{j}, high below threshold','nand')
        d.flow('compare','dac','N'+str(j),'logic')
        if d.b:
            clear,preset=('RUN','5V') if j<2 else ('5V','RUN')
            d.stage('dac',f'/CLR {clear}, D N{j}, CLK RISE, /PRE {preset}, Q {bit}','bit')
        else:d.buffer('dac','N'+str(j),bit)
    if d.b:
        d.front('iCLOCK','dac','Capture the code on a rising edge only','0–5 V, ≤10 kHz')
        d.part('dac','startR','r','5V to start',5.25)
        d.part('dac','startC','d','start to ground',5.25)
        d.local('dac','release','C2500','discrete','reset discharge','1 start through 1 kΩ, 3 to 5V, 2 open')
        d.part('dac','discharge','k','start to reset discharge diode',5.25)
        for s in ('start to stop','stop to RUN','CLOCK to lowClock','lowClock to RISE'):
            d.stage('dac','Invert '+s,'nand')
    def convert(y,fold):
        data={}
        for j in range(4):
            x='Q'+str(j)
            if fold and j in (1,2):
                d.invert('dac','negative'+x,{x:'r'})
                x='negative'+x
            data[x]='r'
            if fold and j in (0,3):
                for k in 'ab':
                    d.part('dac',y+x+k,'r',x+' extra outer weight to '+y+' minus')
        d.invert('dac',y,{**data,'-REF':'r'},'b')
        d.part('dac',y+'Bias','r','-REF second branch to '+y+' minus')
    convert('linear',False)
    if d.a:
        convert('folded',True)
        d.front('tCODE','dac','Straight counts or alternating signed levels at each crossing','Two code books',ends=('linear','folded'),states=['UP','FOLD'])
    d.flow('dac','error','CODE' if d.a else 'linear')
    d.diff('error','ERROR','IN','CODE' if d.a else 'linear')
    d.front('sBLEND','error','Interpolate original input and selected staircase','dry to wet',ends=('IN','CODE' if d.a else 'linear'))
    d.front('oSTAIR','error','Selected voltage code','nominal ±2 V')
    d.front('oERROR','error','IN minus STAIR','up to ±5 V')
    d.front('oMIX','error','Buffered BLEND','nominal ±3 V')

def clipping(d):
    d.block('push','Set drive and DC','Drive both half cycles, then translate by OFFSET',
            'EC = 0.2 − 0.08 DRIVE − 0.04 D-CV. Add signed offset after gain.')
    d.block('limits','Set positive and negative limits','Map fader ends to magnitudes of 1 to 5 V',
            'Average each fader with +REF using 20 kΩ and 80 kΩ. Invert the lower magnitude.','mixed' if d.a else 'analog')
    d.block('knee','Round before limiting','Crossfade raw and diode-compressed drive',
            'A reverse parallel pair bypasses part of an inverting feedback resistor at high amplitude. Restore polarity before blending.')
    d.block('shave','Enforce independent stops','Select the lesser of KNEE and ceiling, then the greater of that and floor',
            'Two active-diode contestants on each bus with opposite standby paths. Buffer each bus separately.')
    d.block('residual','Separate lost peaks','CUT = driven input minus the clamped signal, always before post gain or return',
            'Four equal ratios feed the residual driver. CLIP has its own finishing path.','mixed' if d.a else 'analog')
    d.flow('rack','push','-REF')
    d.flow('rack','limits','+REF')
    d.front('iIN','push','Source for asymmetric saturation','±3 V')
    d.front('iD-CV','push','Positive raises gain','±1 V')
    d.front('sDRIVE','push','Raise gain before offset','0–5 V, about 0.50 to 2.01× at zero CV')
    d.front('bOFFSET','push','Move the waveform against fixed stops','±5 V, adds ±1 V')
    d.invert('push','ec',{'-REF':'rrrrr','D-CV':'rrrrr','DRIVE':'rrbba'},'b')
    d.cell('push','minusGain','IN','ec')
    d.invert('push','negOffset',{'OFFSET':'rrrrr'})
    d.invert('push','driven',{'minusGain':'r','negOffset':'r'})
    d.flow('push','knee','driven')
    d.flow('push','residual','driven')
    for f,y in [('TOP','ceiling'),('BOTTOM','mag')]:
        desc='Raise ceiling' if f=='TOP' else 'Move the floor farther below zero'
        if d.a:desc+=', linked '+('symmetric magnitude' if f=='TOP' else 'makeup')
        d.front('s'+f,'limits',desc,'0–5 V')
        d.divider('limits',y,f,'b','+REF','bbbb')
    d.invert('limits','floor',{'mag':'r'})
    if d.a:
        d.front('tLINK','limits','Split uses each limit. Link mirrors TOP and maps BOTTOM to makeup.','0 or about 0.91 × local logic rail',states=['SPLIT','LINK'])
        d.invert('limits','mirror',{'ceiling':'r'})
        d.flow('rack','limits','5V','power')
        d.stage('limits','Invert LINK through linkLimit to split','nand')
        d.stage('limits','Invert split to linked','nand')
        d.flow('limits','residual','split linked','logic')
        d.flow('limits','residual','BOTTOM')
        for b,node,pairs in [('limits','chosen',[('floor','split'),('mirror','linked')]),
                             ('residual','post',[('hard','split'),('makeup','linked')])]:
            for src,sel in pairs:
                d.part(b,src+'Limit','k',src+' to switch source',8)
                d.stage(b,src+' limited via '+sel+' to '+node,'mux')
            d.part(b,node+'Rest','m',node+' to ground during switching')
            d.buffer(b,node,node+'Out')
        d.invert('residual','makeEC',{'BOTTOM':'rrrrr'},'a')
        gain(d,'residual','hard','makeup','makeEC')
    d.flow('limits','shave','ceiling '+('chosenOut' if d.a else 'floor'))
    d.invert('knee','softInv',{'driven':'b'},'b')
    for n in '12':
        d.local('knee','soft'+n,'C2500','discrete','opposed feedback pair',
                '1 '+('softInv' if n=='1' else 'softSense')+', 2 '+('softSense' if n=='1' else 'softInv')+', 3 series junction')
    d.part('knee','softR','a','softSense to softInv minus')
    d.invert('knee','soft',{'softInv':'b'},'b')
    d.front('kKNEE','knee','Turn toward diode rounding before the stops','hard to soft',ends=('driven','soft'))
    d.flow('knee','shave','KNEE')
    for side,a,b,pull in [('min','KNEE','ceiling','VCC'),('max','upper','chosenOut' if d.a else 'floor','VEE')]:
        for i,x in enumerate([a,b]):
            tag=side+str(i)
            d.stage('shave',f'{tag} plus {x}, minus {tag} sense, drive diode junction','clamp')
            diode='1 bus, 3 drive, 2 sense' if side=='min' else '1 sense, 3 drive, 2 bus'
            d.local('shave',tag+'Pair','C2500','discrete','active and standby paths',tag+' '+diode)
            d.part('shave',tag+'FB','c',side+' bus to '+tag+' sense',20)
            d.part('shave',tag+'Comp','q',tag+' drive to sense')
        d.part('shave',side+'Pull','c',side+' bus to '+pull,22)
        d.buffer('shave',side+' bus','upper' if side=='min' else 'hard')
    d.flow('shave','residual','hard')
    d.diff('residual','CUT','driven','hard')
    if d.b:
        d.front('iRETURN','residual','External processed CUT, empty is silent','±3 V')
        d.front('sADD','residual','Return level after subtraction','mute to unity',ends=('ground','RETURN'))
        d.invert('residual','postNeg',{'hard':'r','ADD':'r'})
        d.invert('residual','postOut',{'postNeg':'r'})
    d.front('oCLIP','residual','hard'+(' after linked makeup' if d.a else ' plus ADD' if d.b else ' directly'),'±8 V budget')
    d.front('oCUT','residual','Driven minus hard, includes soft rounding','±9 V budget')

PATHS={36:harmonic,37:window,38:vowel,39:terraces,40:clipping}
