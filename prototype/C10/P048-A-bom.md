## P048-A · proposed population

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
| engine | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 4 | link0.plug, link3.plug, link6.plug, link20.plug | assembly, manufacturer evidence |
| front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 4 | link0.socket, link3.socket, link6.socket, link20.socket | assembly, manufacturer evidence |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 2 | kFREQ.panel, kWEIGHT.panel | assembly |
| front | centre click | 10k linear, centre click | 20% | 50 mW 20 V DC | Bourns | PTV09A-4225F-B103 | 9 mm potentiometer, rear mount, 25 mm flat shaft, centre click (THT) | C5440403 | unresolved | 1 | bDETUNE.panel | assembly |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 3 | sBRIDGE.panel, sTAILA.panel, sTAILB.panel | assembly, lamp |
| front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 3 | sBRIDGE.sense, sTAILA.sense, sTAILB.sense | assembly |
| front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 3 | sBRIDGE.reverse, sTAILA.reverse, sTAILB.reverse | assembly, manufacturer evidence |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 4 | iHIT.panel, iA-IN.panel, iB-IN.panel, iLINK.panel | assembly, manufacturer evidence, model |
| front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | iHIT.load | assembly |
| front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | iHIT.series | assembly |
| front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iHIT.clamp | assembly, suffix |
| front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | iHIT.hyst | assembly |
| front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | iHIT.pull | assembly |
| front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 3 | iA-IN.load, iB-IN.load, iLINK.load | assembly |
| front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 3 | iA-IN.series, iB-IN.series, iLINK.series | assembly |
| front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 3 | iA-IN.clamp, iB-IN.clamp, iLINK.clamp | assembly, pinout |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | oA.panel, oB.panel, oMIX.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 3 | oA.limit, oB.limit, oMIX.limit | assembly |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 5 | link10.plug, link13.plug, link16.plug, link17.plug, link18.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 5 | link10.socket, link13.socket, link16.socket, link17.socket, link18.socket | assembly, manufacturer evidence |
| engine | pulse timing R | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | hitPulse.timing | assembly |
| engine | pulse timing C | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | hitPulse.timecap | assembly |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.engine.amp.1 | assembly |
| engine | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 3 | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE, pool.engine.pulse.1.5V | assembly |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 3 | pool.front.amp.1, pool.front.amp.2, pool.front.amp.3 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 7 | pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE, pool.front.amp.3.VCC, pool.front.amp.3.VEE, pool.front.cmp.1.VCC | assembly |
| front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.front.cmp.1 | assembly |
| engine | pulse | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | pool.engine.pulse.1 | assembly |
| engine | Negative rail rise clamp | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 1 | negCatch | assembly |
| engine | hitPulse Q to attackA virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | attackAin0r0 | assembly |
| engine | A-IN to attackA virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | attackAin1r0 | assembly |
| engine | attackA to virtual earth of attackA | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | attackAfb | assembly |
| engine | attackA feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | attackAcf | assembly |
| engine | B-IN to attackB virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | attackBin0r0 | assembly |
| engine | attackB to virtual earth of attackB | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | attackBfb | assembly |
| engine | attackB feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | attackBcf | assembly |
| engine | -REF to pitchA0 tap 0 | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | pitchAin0r0 | assembly |
| engine | pitchA0 tap 0 to pitchA0 tap 1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | pitchAin0r1 | assembly |
| engine | pitchA0 tap 1 to pitchA virtual earth | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | pitchAin0r2 | assembly |
| engine | FREQ to pitchA virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | pitchAin1r0 | assembly |
| engine | pitchA to virtual earth of pitchA | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | pitchAfb | assembly |
| engine | pitchA feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | pitchAcf | assembly |
| engine | -REF to pitchB0 tap 0 | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | pitchBin0r0 | assembly |
| engine | pitchB0 tap 0 to pitchB0 tap 1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | pitchBin0r1 | assembly |
| engine | pitchB0 tap 1 to pitchB virtual earth | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | pitchBin0r2 | assembly |
| engine | FREQ to pitchB virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | pitchBin1r0 | assembly |
| engine | DETUNE to pitchB virtual earth | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | pitchBin2r0 | assembly |
| engine | pitchB to virtual earth of pitchB | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | pitchBfb | assembly |
| engine | pitchB feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | pitchBcf | assembly |
| engine | BRIDGE to link junction | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | linka | assembly |
| engine | LINK to link junction | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | linkb | assembly |
| engine | +REF to contact tap | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | contacttop | assembly |
| engine | contact tap to ground | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | contactfoot | assembly |
| engine | 5V to linked collector | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | linkedpull | assembly |
| engine | bridgeBX to minusB virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | minusBin0r0 | assembly |
| engine | minusB to virtual earth of minusB | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | minusBfb | assembly |
| engine | minusB feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | minusBcf | assembly |
| engine | bridgeAX to BA virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | BAin0r0 | assembly |
| engine | minusB to BA virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | BAin1r0 | assembly |
| engine | BA to virtual earth of BA | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | BAfb | assembly |
| engine | BA feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | BAcf | assembly |
| engine | BA to AB virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ABin0r0 | assembly |
| engine | AB to virtual earth of AB | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ABfb | assembly |
| engine | AB feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | ABcf | assembly |
| engine | WEIGHT to opposite virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | oppositein0r0 | assembly |
| engine | opposite to virtual earth of opposite | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | oppositefb | assembly |
| engine | opposite feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | oppositecf | assembly |
| engine | -REF to stiffA0 tap 0 | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | stiffAin0r0 | assembly |
| engine | stiffA0 tap 0 to stiffA virtual earth | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | stiffAin0r1 | assembly |
| engine | link to stiffA virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | stiffAin1r0 | assembly |
| engine | WEIGHT to stiffA2 tap 0 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | stiffAin2r0 | assembly |
| engine | stiffA2 tap 0 to stiffA2 tap 1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | stiffAin2r1 | assembly |
| engine | stiffA2 tap 1 to stiffA2 tap 2 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | stiffAin2r2 | assembly |
| engine | stiffA2 tap 2 to stiffA2 tap 3 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | stiffAin2r3 | assembly |
| engine | stiffA2 tap 3 to stiffA virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | stiffAin2r4 | assembly |
| engine | stiffA to virtual earth of stiffA | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | stiffAfb | assembly |
| engine | stiffA feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | stiffAcf | assembly |
| engine | joinA to forceA Iin | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | forceAfeed | assembly |
| engine | forceA Iin to forceA Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | forceAstable | assembly |
| engine | forceA Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | forceAz | assembly |
| engine | forceA to forceA virtual earth | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | forceAreturn | assembly |
| engine | forceA feedback capacitor | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | forceApole | assembly |
| engine | TAILA to tailA tap | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | tailAtop | assembly |
| engine | tailA tap to ground | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | tailAfoot | assembly |
| engine | bridgeAV to bridgeAD Iin | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeADfeed | assembly |
| engine | bridgeAD Iin to bridgeAD Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | bridgeADstable | assembly |
| engine | bridgeAD Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | bridgeADz | assembly |
| engine | bridgeAD to bridgeAD virtual earth | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | bridgeADreturn | assembly |
| engine | bridgeAD feedback capacitor | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | bridgeADpole | assembly |
| engine | bridgeAX to bridgeAH virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeAHin0r0 | assembly |
| engine | bridgeAD to bridgeAH virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeAHin1r0 | assembly |
| engine | attackA to bridgeAH virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | bridgeAHin2r0 | assembly |
| engine | forceA to bridgeAH virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeAHin3r0 | assembly |
| engine | bridgeAH to virtual earth of bridgeAH | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeAHfb | assembly |
| engine | bridgeAH feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | bridgeAHcf | assembly |
| engine | bridgeAH to bridgeAV Iin | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeAVfeed | assembly |
| engine | bridgeAV Iin to bridgeAV Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | bridgeAVstable | assembly |
| engine | bridgeAV Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | bridgeAVz | assembly |
| engine | bridgeAV to bridgeAV virtual earth | 10 MΩ | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-0710ML | 0603 | C114606 | unresolved | 1 | bridgeAVreturn | assembly |
| engine | bridgeAV feedback capacitor | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | bridgeAVpole | assembly |
| engine | bridgeAV soft state limit | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | bridgeAVbound | assembly, manufacturer evidence |
| engine | bridgeAV to bridgeAX Iin | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeAXfeed | assembly |
| engine | bridgeAX Iin to bridgeAX Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | bridgeAXstable | assembly |
| engine | bridgeAX Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | bridgeAXz | assembly |
| engine | bridgeAX to bridgeAX virtual earth | 10 MΩ | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-0710ML | 0603 | C114606 | unresolved | 1 | bridgeAXreturn | assembly |
| engine | bridgeAX feedback capacitor | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | bridgeAXpole | assembly |
| engine | bridgeAX soft state limit | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | bridgeAXbound | assembly, manufacturer evidence |
| engine | bridgeAX to A virtual earth | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | Ain0r0 | assembly |
| engine | A to virtual earth of A | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Afb | assembly |
| engine | A feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Acf | assembly |
| engine | -REF to stiffB0 tap 0 | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | stiffBin0r0 | assembly |
| engine | stiffB0 tap 0 to stiffB virtual earth | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | stiffBin0r1 | assembly |
| engine | link to stiffB virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | stiffBin1r0 | assembly |
| engine | opposite to stiffB2 tap 0 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | stiffBin2r0 | assembly |
| engine | stiffB2 tap 0 to stiffB2 tap 1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | stiffBin2r1 | assembly |
| engine | stiffB2 tap 1 to stiffB2 tap 2 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | stiffBin2r2 | assembly |
| engine | stiffB2 tap 2 to stiffB2 tap 3 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | stiffBin2r3 | assembly |
| engine | stiffB2 tap 3 to stiffB virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | stiffBin2r4 | assembly |
| engine | stiffB to virtual earth of stiffB | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | stiffBfb | assembly |
| engine | stiffB feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | stiffBcf | assembly |
| engine | joinB to forceB Iin | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | forceBfeed | assembly |
| engine | forceB Iin to forceB Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | forceBstable | assembly |
| engine | forceB Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | forceBz | assembly |
| engine | forceB to forceB virtual earth | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | forceBreturn | assembly |
| engine | forceB feedback capacitor | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | forceBpole | assembly |
| engine | TAILB to tailB tap | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | tailBtop | assembly |
| engine | tailB tap to ground | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | tailBfoot | assembly |
| engine | bridgeBV to bridgeBD Iin | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeBDfeed | assembly |
| engine | bridgeBD Iin to bridgeBD Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | bridgeBDstable | assembly |
| engine | bridgeBD Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | bridgeBDz | assembly |
| engine | bridgeBD to bridgeBD virtual earth | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | bridgeBDreturn | assembly |
| engine | bridgeBD feedback capacitor | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | bridgeBDpole | assembly |
| engine | bridgeBX to bridgeBH virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeBHin0r0 | assembly |
| engine | bridgeBD to bridgeBH virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeBHin1r0 | assembly |
| engine | attackB to bridgeBH virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | bridgeBHin2r0 | assembly |
| engine | forceB to bridgeBH virtual earth | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeBHin3r0 | assembly |
| engine | bridgeBH to virtual earth of bridgeBH | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeBHfb | assembly |
| engine | bridgeBH feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | bridgeBHcf | assembly |
| engine | bridgeBH to bridgeBV Iin | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeBVfeed | assembly |
| engine | bridgeBV Iin to bridgeBV Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | bridgeBVstable | assembly |
| engine | bridgeBV Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | bridgeBVz | assembly |
| engine | bridgeBV to bridgeBV virtual earth | 10 MΩ | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-0710ML | 0603 | C114606 | unresolved | 1 | bridgeBVreturn | assembly |
| engine | bridgeBV feedback capacitor | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | bridgeBVpole | assembly |
| engine | bridgeBV soft state limit | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | bridgeBVbound | assembly, manufacturer evidence |
| engine | bridgeBV to bridgeBX Iin | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bridgeBXfeed | assembly |
| engine | bridgeBX Iin to bridgeBX Z | 499 Ω | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | bridgeBXstable | assembly |
| engine | bridgeBX Z to GND | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | bridgeBXz | assembly |
| engine | bridgeBX to bridgeBX virtual earth | 10 MΩ | ±1% | 75 V, 0.1 W at 70 °C | YAGEO | RC0603FR-0710ML | 0603 | C114606 | unresolved | 1 | bridgeBXreturn | assembly |
| engine | bridgeBX feedback capacitor | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | bridgeBXpole | assembly |
| engine | bridgeBX soft state limit | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | bridgeBXbound | assembly, manufacturer evidence |
| engine | bridgeBX to B virtual earth | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | Bin0r0 | assembly |
| engine | B to virtual earth of B | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Bfb | assembly |
| engine | B feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Bcf | assembly |
| engine | A to MIX virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | MIXin0r0 | assembly |
| engine | B to MIX virtual earth | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | MIXin1r0 | assembly |
| engine | MIX to virtual earth of MIX | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | MIXfb | assembly |
| engine | MIX feedback compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | MIXcf | assembly |
| front | handsquad1 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsquad1VCC | assembly |
| front | handsquad1 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsquad1VEE | assembly |
| front | quad functions | quad voltage amplifier | Device limits by parameter | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 PW | C2873620 | unresolved | 1 | handsquad1 | assembly |
| engine | excitequad1 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitequad1VCC | assembly |
| engine | excitequad1 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | excitequad1VEE | assembly |
| engine | quad functions | quad voltage amplifier | Device limits by parameter | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 PW | C2873620 | unresolved | 1 | excitequad1 | assembly |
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
| engine | bodyquad5 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyquad5VCC | assembly |
| engine | bodyquad5 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyquad5VEE | assembly |
| engine | quad functions | quad voltage amplifier | Device limits by parameter | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 PW | C2873620 | unresolved | 1 | bodyquad5 | assembly |
| engine | bodyquad6 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyquad6VCC | assembly |
| engine | bodyquad6 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyquad6VEE | assembly |
| engine | quad functions | quad voltage amplifier | Device limits by parameter | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 PW | C2873620 | unresolved | 1 | bodyquad6 | assembly |
| engine | bodyC28697771 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyC28697771VCC | assembly |
| engine | C2869777 functions | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | bodyC28697771 | assembly |
| engine | bodymux1 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodymux1VCC | assembly |
| engine | bodymux1 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodymux1VEE | assembly |
| engine | mux functions | four high-true SPST | Device limits by parameter | ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 PW | C2673384 | unresolved | 1 | bodymux1 | assembly |
| engine | bodycell1 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodycell1VCC | assembly |
| engine | bodycell1 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodycell1VEE | assembly |
| engine | cell functions | quad exponential current VCA | Device limits by parameter | ±4 to ±18 V | Sound Semiconductor | SSI2164S-TU | 16-lead SOP | Ecomp_Chip_SSI_2164_Red | unresolved | 1 | bodycell1 | assembly, suffix |
| engine | bodycell2 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodycell2VCC | assembly |
| engine | bodycell2 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodycell2VEE | assembly |
| engine | cell functions | quad exponential current VCA | Device limits by parameter | ±4 to ±18 V | Sound Semiconductor | SSI2164S-TU | 16-lead SOP | Ecomp_Chip_SSI_2164_Red | unresolved | 1 | bodycell2 | assembly, suffix |
| engine | bodyC20573271 VCC bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyC20573271VCC | assembly |
| engine | bodyC20573271 VEE bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | bodyC20573271VEE | assembly |
| engine | C2057327 functions | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | bodyC20573271 | assembly |

Proposed fitted total 261

- Separate finish · 3 × Jtung LS10125ZW, verify D insert and index
- Separate finish · 4 × Black jack nut
- Separate finish · 3 × Red jack nut
- Separate finish · 7 × Silver 6 × 9 × 0.5 mm washer
- Separate mechanical · 1 × Grounded 3U aluminium front
- Separate mechanical · 4 × M3 loose 12 mm stack post
- Separate mechanical · 8 × M3 stack screw
- Separate mechanical · 2 × Diagonal rack screw
- Separate lead · 1 × Keyed power ribbon
