## P050-B · proposed population

Physical hold. Hardware tests NOT RUN. One instrument, either front.

| Board | Role | Value | Tolerance | Rating | Manufacturer | MPN | Package | Code | Route | Qty | Instances | Open fields |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| engine | shrouded power | IDC2.54-01-05PZS | See limits, no nominal passive tolerance | 3 A family, key and exact drawing open | XUNPU | IDC2.54-01-05PZS | 2x5 shrouded header, 2.54 mm (THT) | C7501626 | unresolved | 1 | power.bus | assembly, manufacturer evidence, key |
| engine | series protection | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 2 | power.VCCD, power.VEED | assembly |
| engine | PTC | 160mA 30V PTC | See limits, no nominal passive tolerance | 30 V, hold 120 mA at 50 C still air (mirror) | Littelfuse | 1206L016WR | 1206 | C151161 | unresolved | 2 | power.VCCF, power.VEEF | assembly, manufacturer evidence |
| engine | bulk | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | power.VCCC, power.VEEC | assembly |
| engine | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | reference.ic | assembly |
| engine | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | reference.ic.VCC, logic.ic.output | assembly |
| engine | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | reference.noise | assembly |
| engine | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | reference.esr | assembly |
| engine | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | reference.reservoir | assembly |
| engine | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | reference.input | assembly |
| engine | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | reference.feedback | assembly |
| engine | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | reference.comp | assembly |
| engine | regulator filter | 100 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100RL | 0603 | C105588 | unresolved | 1 | logic.filter | assembly |
| engine | logic | UA78L05ACDR | 4.75 to 5.25 V under rated conditions | 7 to 20 V in, 100 mA ceiling before thermal limits | Texas Instruments | UA78L05ACDR | SOIC-8 (D) | C87360 | unresolved | 1 | logic.ic | assembly |
| engine | local bypass | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | logic.ic.input | assembly |
| engine | threshold upper | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | threshold.top | assembly |
| engine | threshold lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | threshold.foot | assembly |
| engine | threshold filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | threshold.filter | assembly |
| engine | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 4 | link0.plug, link3.plug, link6.plug, link17.plug | assembly, manufacturer evidence |
| front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 4 | link0.socket, link3.socket, link6.socket, link17.socket | assembly, manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 3 | sAIR.panel, sHISS.panel, sVENT.panel | assembly, lamp |
| front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 3 | sAIR.sense, sHISS.sense, sVENT.sense | assembly |
| front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 3 | sAIR.reverse, sHISS.reverse, sVENT.reverse | assembly, manufacturer evidence |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | kFREQ.panel | assembly |
| front | centre click | 10k linear, centre click | 20% | 50 mW 20 V DC | Bourns | PTV09A-4225F-B103 | 9 mm potentiometer, rear mount, 25 mm flat shaft, centre click (THT) | C5440403 | unresolved | 1 | bTUNE.panel | assembly |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | iBREATH.panel, iV-CV.panel, iTONGUE.panel | assembly, manufacturer evidence, model |
| front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iBREATH.load, iV-CV.load | assembly |
| front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iBREATH.series, iV-CV.series | assembly |
| front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 2 | iBREATH.clamp, iV-CV.clamp | assembly, pinout |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | oPIPE.panel, oWIND.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 2 | oPIPE.limit, oWIND.limit | assembly |
| front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | iTONGUE.load | assembly |
| front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | iTONGUE.series | assembly |
| front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iTONGUE.clamp | assembly, suffix |
| front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | iTONGUE.hyst | assembly |
| front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | iTONGUE.pull | assembly |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 4 | link10.plug, link13.plug, link15.plug, link19.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 4 | link10.socket, link13.socket, link15.socket, link19.socket | assembly, manufacturer evidence |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.engine.amp.1 | assembly |
| engine | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 2 | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE | assembly |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 3 | pool.front.amp.1, pool.front.amp.2, pool.front.amp.3 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 7 | pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE, pool.front.amp.3.VCC, pool.front.amp.3.VEE, pool.front.cmp.1.VCC | assembly |
| front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.front.cmp.1 | assembly |
| engine | Negative rail rise clamp | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 1 | negCatch | assembly |
| engine | windSource 5V bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | windSource5V | assembly |
| engine | noise functions | fixed white and pink noise source | Device limits by parameter | 5 V nominal | Electric Druid | NOISE2 | DIP-8 | NOISE2 | hand | 1 | windSource | current and restart |
| engine | Replaceable noise source | machined pin, 7.62 mm rows | Device limits by parameter | 5 V application, contact rating pending | CONNFLY | DS1001-01-08BT1NSF6X-JKB | DIP-8 socket | C72129 | unresolved | 1 | noiseSeat | assembly, contacts |
| engine | WHITE to centred noise | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | dc | assembly |
| engine | centred noise to ground | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | bias | assembly |
| engine | centred noise to noiseAC filter | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | noiseACpole | assembly |
| engine | noiseAC filter to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | noiseACcap | assembly |
| engine | AIR to air junction | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | aira | assembly |
| engine | BREATH to air junction | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | airb | assembly |
| engine | VENT to vent junction | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | venta | assembly |
| engine | V-CV to vent junction | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | ventb | assembly |
| engine | -REF to airEC virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | airECin0r0 | assembly |
| engine | air to airEC virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | airECin1r0 | assembly |
| engine | airEC to virtual earth of airEC | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | airECfb | assembly |
| engine | airEC feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | airECcf | assembly |
| engine | -REF to hissEC virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | hissECin0r0 | assembly |
| engine | HISS to hissEC virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | hissECin1r0 | assembly |
| engine | hissEC to virtual earth of hissEC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | hissECfb | assembly |
| engine | hissEC feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | hissECcf | assembly |
| engine | noiseAC to breathy filter | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | breathypole | assembly |
| engine | breathy filter to ground | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | breathycap | assembly |
| engine | noiseAC to hiss Iin | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | hissfeed | assembly |
| engine | hiss Iin to hiss Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | hissstable | assembly |
| engine | hiss Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | hissz | assembly |
| engine | hiss to hiss virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | hissreturn | assembly |
| engine | hiss feedback capacitor | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | hisspole | assembly |
| engine | breathy to jet virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | jetin0r0 | assembly |
| engine | hiss to jet virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | jetin1r0 | assembly |
| engine | jet to virtual earth of jet | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | jetfb | assembly |
| engine | jet feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | jetcf | assembly |
| engine | jet to wind Iin | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | windfeed | assembly |
| engine | wind Iin to wind Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | windstable | assembly |
| engine | wind Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | windz | assembly |
| engine | wind to wind virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | windreturn | assembly |
| engine | wind feedback capacitor | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | windpole | assembly |
| engine | +REF to minimum tap | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | minimumtop | assembly |
| engine | minimum tap to ground | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | minimumfoot | assembly |
| engine | 5V to breathing collector | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | breathingpull | assembly |
| engine | 5V to unblocked collector | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | unblockedpull | assembly |
| engine | gated to WIND virtual earth | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | WINDin0r0 | assembly |
| engine | WIND to virtual earth of WIND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | WINDfb | assembly |
| engine | WIND feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | WINDcf | assembly |
| engine | high to register sense | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | hyst | assembly |
| engine | air to register sense | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | sense | assembly |
| engine | vent to set junction | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | seta | assembly |
| engine | +REF to set junction | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | setb | assembly |
| engine | set to breakpoint tap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | breakpointtop | assembly |
| engine | breakpoint tap to ground | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | breakpointfoot | assembly |
| engine | 5V to high collector | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | highpull | assembly |
| engine | 5V to low collector | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | lowpull | assembly |
| engine | -REF to pitch0 tap 0 | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | pitchin0r0 | assembly |
| engine | pitch0 tap 0 to pitch0 tap 1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | pitchin0r1 | assembly |
| engine | pitch0 tap 1 to pitch virtual earth | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | pitchin0r2 | assembly |
| engine | FREQ to pitch virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | pitchin1r0 | assembly |
| engine | TUNE to pitch virtual earth | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | pitchin2r0 | assembly |
| engine | pitch to virtual earth of pitch | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | pitchfb | assembly |
| engine | pitch feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | pitchcf | assembly |
| engine | -REF to baseTail virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | baseTailin0r0 | assembly |
| engine | highDrive to baseTail virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | baseTailin1r0 | assembly |
| engine | baseTail to virtual earth of baseTail | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | baseTailfb | assembly |
| engine | baseTail feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | baseTailcf | assembly |
| engine | baseV to baseD Iin | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | baseDfeed | assembly |
| engine | baseD Iin to baseD Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | baseDstable | assembly |
| engine | baseD Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | baseDz | assembly |
| engine | baseD to baseD virtual earth | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | baseDreturn | assembly |
| engine | baseD feedback capacitor | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | baseDpole | assembly |
| engine | baseX to baseH virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | baseHin0r0 | assembly |
| engine | baseD to baseH virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | baseHin1r0 | assembly |
| engine | baseJet to baseH virtual earth | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | baseHin2r0 | assembly |
| engine | baseH to virtual earth of baseH | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | baseHfb | assembly |
| engine | baseH feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | baseHcf | assembly |
| engine | baseH to baseV Iin | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | baseVfeed | assembly |
| engine | baseV Iin to baseV Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | baseVstable | assembly |
| engine | baseV Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | baseVz | assembly |
| engine | baseV to baseV virtual earth | 10 MΩ | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-0710ML | 0603 | C114606 | unresolved | 1 | baseVreturn | assembly |
| engine | baseV feedback capacitor | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | baseVpole | assembly |
| engine | baseV soft state limit | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | baseVbound | assembly, manufacturer evidence |
| engine | baseV to baseX Iin | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | baseXfeed | assembly |
| engine | baseX Iin to baseX Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | baseXstable | assembly |
| engine | baseX Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | baseXz | assembly |
| engine | baseX to baseX virtual earth | 10 MΩ | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-0710ML | 0603 | C114606 | unresolved | 1 | baseXreturn | assembly |
| engine | baseX feedback capacitor | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | baseXpole | assembly |
| engine | baseX soft state limit | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | baseXbound | assembly, manufacturer evidence |
| engine | -REF to overTail virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | overTailin0r0 | assembly |
| engine | lowDrive to overTail virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | overTailin1r0 | assembly |
| engine | overTail to virtual earth of overTail | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | overTailfb | assembly |
| engine | overTail feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | overTailcf | assembly |
| engine | overV to overD Iin | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | overDfeed | assembly |
| engine | overD Iin to overD Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | overDstable | assembly |
| engine | overD Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | overDz | assembly |
| engine | overD to overD virtual earth | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | overDreturn | assembly |
| engine | overD feedback capacitor | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | overDpole | assembly |
| engine | overX to overH virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | overHin0r0 | assembly |
| engine | overD to overH virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | overHin1r0 | assembly |
| engine | overJet to overH virtual earth | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | overHin2r0 | assembly |
| engine | overH to virtual earth of overH | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | overHfb | assembly |
| engine | overH feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | overHcf | assembly |
| engine | overH to overV Iin | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | overVfeed | assembly |
| engine | overV Iin to overV Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | overVstable | assembly |
| engine | overV Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | overVz | assembly |
| engine | overV to overV virtual earth | 10 MΩ | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-0710ML | 0603 | C114606 | unresolved | 1 | overVreturn | assembly |
| engine | overV feedback capacitor | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | overVpole | assembly |
| engine | overV soft state limit | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | overVbound | assembly, manufacturer evidence |
| engine | overH to overV Iin, second equal current | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | overVsecond | assembly |
| engine | overV to overX Iin | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | overXfeed | assembly |
| engine | overX Iin to overX Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | overXstable | assembly |
| engine | overX Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | overXz | assembly |
| engine | overX to overX virtual earth | 10 MΩ | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-0710ML | 0603 | C114606 | unresolved | 1 | overXreturn | assembly |
| engine | overX feedback capacitor | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | overXpole | assembly |
| engine | overX soft state limit | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | overXbound | assembly, manufacturer evidence |
| engine | overV to overX Iin, second equal current | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | overXsecond | assembly |
| engine | baseX to PIPE virtual earth | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | PIPEin0r0 | assembly |
| engine | overX to PIPE virtual earth | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | PIPEin1r0 | assembly |
| engine | PIPE to virtual earth of PIPE | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | PIPEfb | assembly |
| engine | PIPE feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | PIPEcf | assembly |
| front | handsquad1 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsquad1VCC | assembly |
| front | handsquad1 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsquad1VEE | assembly |
| front | quad functions | quad voltage amplifier | Device limits by parameter | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 PW | C2873620 | unresolved | 1 | handsquad1 | assembly |
| engine | excitequad1 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitequad1VCC | assembly |
| engine | excitequad1 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitequad1VEE | assembly |
| engine | quad functions | quad voltage amplifier | Device limits by parameter | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 PW | C2873620 | unresolved | 1 | excitequad1 | assembly |
| engine | excitequad2 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitequad2VCC | assembly |
| engine | excitequad2 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitequad2VEE | assembly |
| engine | quad functions | quad voltage amplifier | Device limits by parameter | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 PW | C2873620 | unresolved | 1 | excitequad2 | assembly |
| engine | excitequad3 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitequad3VCC | assembly |
| engine | excitequad3 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitequad3VEE | assembly |
| engine | quad functions | quad voltage amplifier | Device limits by parameter | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 PW | C2873620 | unresolved | 1 | excitequad3 | assembly |
| engine | excitequad4 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitequad4VCC | assembly |
| engine | excitequad4 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitequad4VEE | assembly |
| engine | quad functions | quad voltage amplifier | Device limits by parameter | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 PW | C2873620 | unresolved | 1 | excitequad4 | assembly |
| engine | excitecell1 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitecell1VCC | assembly |
| engine | excitecell1 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitecell1VEE | assembly |
| engine | cell functions | quad exponential current VCA | Device limits by parameter | ±4 to ±18 V | Sound Semiconductor | SSI2164S-TU | 16-lead SOP | Ecomp_Chip_SSI_2164_Red | unresolved | 1 | excitecell1 | assembly, suffix |
| engine | exciteC28697771 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | exciteC28697771VCC | assembly |
| engine | C2869777 functions | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | exciteC28697771 | assembly |
| engine | exciteC28697772 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | exciteC28697772VCC | assembly |
| engine | C2869777 functions | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | exciteC28697772 | assembly |
| engine | excitemux1 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitemux1VCC | assembly |
| engine | excitemux1 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitemux1VEE | assembly |
| engine | mux functions | four high-true SPST | Device limits by parameter | ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 PW | C2673384 | unresolved | 1 | excitemux1 | assembly |
| engine | bodyquad1 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyquad1VCC | assembly |
| engine | bodyquad1 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyquad1VEE | assembly |
| engine | quad functions | quad voltage amplifier | Device limits by parameter | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 PW | C2873620 | unresolved | 1 | bodyquad1 | assembly |
| engine | bodyquad2 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyquad2VCC | assembly |
| engine | bodyquad2 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyquad2VEE | assembly |
| engine | quad functions | quad voltage amplifier | Device limits by parameter | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 PW | C2873620 | unresolved | 1 | bodyquad2 | assembly |
| engine | bodyquad3 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyquad3VCC | assembly |
| engine | bodyquad3 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyquad3VEE | assembly |
| engine | quad functions | quad voltage amplifier | Device limits by parameter | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 PW | C2873620 | unresolved | 1 | bodyquad3 | assembly |
| engine | bodyquad4 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyquad4VCC | assembly |
| engine | bodyquad4 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyquad4VEE | assembly |
| engine | quad functions | quad voltage amplifier | Device limits by parameter | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 PW | C2873620 | unresolved | 1 | bodyquad4 | assembly |
| engine | bodymux1 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodymux1VCC | assembly |
| engine | bodymux1 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodymux1VEE | assembly |
| engine | mux functions | four high-true SPST | Device limits by parameter | ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 PW | C2673384 | unresolved | 1 | bodymux1 | assembly |
| engine | bodycell1 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodycell1VCC | assembly |
| engine | bodycell1 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodycell1VEE | assembly |
| engine | cell functions | quad exponential current VCA | Device limits by parameter | ±4 to ±18 V | Sound Semiconductor | SSI2164S-TU | 16-lead SOP | Ecomp_Chip_SSI_2164_Red | unresolved | 1 | bodycell1 | assembly, suffix |
| engine | bodycell2 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodycell2VCC | assembly |
| engine | bodycell2 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodycell2VEE | assembly |
| engine | cell functions | quad exponential current VCA | Device limits by parameter | ±4 to ±18 V | Sound Semiconductor | SSI2164S-TU | 16-lead SOP | Ecomp_Chip_SSI_2164_Red | unresolved | 1 | bodycell2 | assembly, suffix |

Proposed fitted total 243

- Separate finish · 2 × Jtung LS10125ZW, verify D insert and index
- Separate finish · 3 × Black jack nut
- Separate finish · 2 × Red jack nut
- Separate finish · 5 × Silver 6 × 9 × 0.5 mm washer
- Separate mechanical · 1 × Grounded 3U aluminium front
- Separate mechanical · 4 × M3 loose 12 mm stack post
- Separate mechanical · 8 × M3 stack screw
- Separate mechanical · 2 × Diagonal rack screw
- Separate lead · 1 × Keyed power ribbon
