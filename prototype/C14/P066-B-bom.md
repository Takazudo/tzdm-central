## P066-B · proposed population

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
| engine | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 4 | mate0.plug, mate3.plug, mate8.plug, mate14.plug | assembly, manufacturer evidence |
| front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 4 | mate0.socket, mate3.socket, mate8.socket, mate14.socket | assembly, manufacturer evidence |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | frontkGUARD.panel | assembly |
| front | centre click | 10k linear, centre click | 20% | 50 mW 20 V DC | Bourns | PTV09A-4225F-B103 | 9 mm potentiometer, rear mount, 25 mm flat shaft, centre click (THT) | C5440403 | unresolved | 1 | frontbFINE.panel | assembly |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | frontsFLOOR.panel | assembly, lamp |
| front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | frontsFLOOR.sense | assembly |
| front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | frontsFLOOR.reverse | assembly, manufacturer evidence |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 1 | frontiPITCH.panel | assembly, manufacturer evidence, model |
| front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | frontiPITCH.load | assembly |
| front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | frontiPITCH.series | assembly |
| front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 1 | frontiPITCH.clamp | assembly, pinout |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | frontoFOLDED.panel, frontoSHIFT.panel, frontoJUMP.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 3 | frontoFOLDED.limit, frontoSHIFT.limit, frontoJUMP.limit | assembly |
| front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 3 | frontoFOLDED.sense, frontoSHIFT.sense, frontoJUMP.sense | assembly |
| front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 3 | frontoFOLDED.fast, frontoSHIFT.fast, frontoJUMP.fast | assembly |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 2 | mate10.plug, mate13.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 2 | mate10.socket, mate13.socket | assembly, manufacturer evidence |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.engine.amp.1 | assembly |
| engine | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 2 | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE | assembly |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.front.amp.1, pool.front.amp.2 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 4 | pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE | assembly |
| engine | GND to tap1 | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | step1 | assembly |
| engine | tap1 to tap2 | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | step2 | assembly |
| engine | tap2 to tap3 | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | step3 | assembly |
| engine | tap3 to tap4 | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | step4 | assembly |
| engine | tap4 to +REF | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | step5 | assembly |
| engine | FLOOR to floorMid | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | floor1 | assembly |
| engine | floorMid to floorTap | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | floor2 | assembly |
| engine | floorTap to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | floor3 | assembly |
| engine | FINE to trimtap | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | trimtop | assembly |
| engine | trimtap to GND | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | trimfoot | assembly |
| engine | base to negFloor virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | negFloorin0 | assembly |
| engine | trim to negFloor virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | negFloorin1 | assembly |
| engine | negFloor to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | negFloorfb | assembly |
| engine | negFloor across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | negFloorcomp | assembly |
| engine | PITCH to negX virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | negXin0 | assembly |
| engine | negFloor to negX virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | negXin1 | assembly |
| engine | negX to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | negXfb | assembly |
| engine | negX across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | negXcomp | assembly |
| engine | negX to x virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | xin0 | assembly |
| engine | x to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | xfb | assembly |
| engine | x across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | xcomp | assembly |
| engine | v1 to minusOne virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | minusOnein0 | assembly |
| engine | minusOne to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | minusOnefb | assembly |
| engine | minusOne across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | minusOnecomp | assembly |
| engine | GUARD to guardHightap | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | guardHightop | assembly |
| engine | guardHightap to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | guardHighfoot | assembly |
| engine | guardHigh to guardLow virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | guardLowin0 | assembly |
| engine | guardLow to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | guardLowfb | assembly |
| engine | guardLow across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | guardLowcomp | assembly |
| engine | x to q0p | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q0psignal | assembly |
| engine | +REF to q0p | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q0plevel | assembly |
| engine | q0guard to q0p | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | q0pmargin | assembly |
| engine | minusOne to q0m | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q0msignal | assembly |
| engine | +REF to q0m | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q0mlevel | assembly |
| engine | q0balance to q0m | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | q0mmargin | assembly |
| engine | q0balance to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q0match | assembly |
| engine | 5V to q0 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q0pull | assembly |
| engine | guardHigh to q0guardHighsafe | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q0guardHigh | assembly |
| engine | guardLow to q0guardLowsafe | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q0guardLow | assembly |
| engine | x to q1p | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q1psignal | assembly |
| engine | +REF to q1p | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q1plevel | assembly |
| engine | q1guard to q1p | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | q1pmargin | assembly |
| engine | GND to q1m | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q1msignal | assembly |
| engine | +REF to q1m | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q1mlevel | assembly |
| engine | q1balance to q1m | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | q1mmargin | assembly |
| engine | q1balance to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q1match | assembly |
| engine | 5V to q1 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q1pull | assembly |
| engine | guardHigh to q1guardHighsafe | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q1guardHigh | assembly |
| engine | guardLow to q1guardLowsafe | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q1guardLow | assembly |
| engine | x to q2p | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q2psignal | assembly |
| engine | +REF to q2p | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q2plevel | assembly |
| engine | q2guard to q2p | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | q2pmargin | assembly |
| engine | v1 to q2m | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q2msignal | assembly |
| engine | +REF to q2m | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q2mlevel | assembly |
| engine | q2balance to q2m | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | q2mmargin | assembly |
| engine | q2balance to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q2match | assembly |
| engine | 5V to q2 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q2pull | assembly |
| engine | guardHigh to q2guardHighsafe | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q2guardHigh | assembly |
| engine | guardLow to q2guardLowsafe | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q2guardLow | assembly |
| engine | x to q3p | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q3psignal | assembly |
| engine | +REF to q3p | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q3plevel | assembly |
| engine | q3guard to q3p | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | q3pmargin | assembly |
| engine | v2 to q3m | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q3msignal | assembly |
| engine | +REF to q3m | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q3mlevel | assembly |
| engine | q3balance to q3m | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | q3mmargin | assembly |
| engine | q3balance to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q3match | assembly |
| engine | 5V to q3 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q3pull | assembly |
| engine | guardHigh to q3guardHighsafe | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q3guardHigh | assembly |
| engine | guardLow to q3guardLowsafe | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q3guardLow | assembly |
| engine | x to q4p | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q4psignal | assembly |
| engine | +REF to q4p | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q4plevel | assembly |
| engine | q4guard to q4p | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | q4pmargin | assembly |
| engine | v3 to q4m | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q4msignal | assembly |
| engine | +REF to q4m | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | q4mlevel | assembly |
| engine | q4balance to q4m | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | q4mmargin | assembly |
| engine | q4balance to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q4match | assembly |
| engine | 5V to q4 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q4pull | assembly |
| engine | guardHigh to q4guardHighsafe | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q4guardHigh | assembly |
| engine | guardLow to q4guardLowsafe | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | q4guardLow | assembly |
| engine | minusOne to SHIFT virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | SHIFTin0 | assembly |
| engine | minusOne to SHIFT virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | SHIFTin1 | assembly |
| engine | unit0 to SHIFT virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | SHIFTin2 | assembly |
| engine | unit1 to SHIFT virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | SHIFTin3 | assembly |
| engine | unit2 to SHIFT virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | SHIFTin4 | assembly |
| engine | unit3 to SHIFT virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | SHIFTin5 | assembly |
| engine | unit4 to SHIFT virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | SHIFTin6 | assembly |
| engine | SHIFT to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | SHIFTfb | assembly |
| engine | SHIFT across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | SHIFTcomp | assembly |
| engine | PITCH to negOut virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | negOutin0 | assembly |
| engine | SHIFT to negOut virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | negOutin1 | assembly |
| engine | negOut to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | negOutfb | assembly |
| engine | negOut across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | negOutcomp | assembly |
| engine | negOut to FOLDED virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | FOLDEDin0 | assembly |
| engine | FOLDED to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | FOLDEDfb | assembly |
| engine | FOLDED across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | FOLDEDcomp | assembly |
| engine | 5V to POR | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | por | assembly |
| engine | POR to ground | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | porC | assembly |
| engine | q0 to past0RC | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | past0R | assembly |
| engine | past0RC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | past0C | assembly |
| engine | q1 to past1RC | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | past1R | assembly |
| engine | past1RC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | past1C | assembly |
| engine | q2 to past2RC | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | past2R | assembly |
| engine | past2RC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | past2C | assembly |
| engine | q3 to past3RC | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | past3R | assembly |
| engine | past3RC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | past3C | assembly |
| engine | q4 to past4RC | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | past4R | assembly |
| engine | past4RC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | past4C | assembly |
| engine | JUMP RXCX to 5V | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | JUMPR | assembly |
| engine | JUMP CX to RXCX | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | JUMPC | assembly |
| front | handsslow1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsslow1VCC | assembly |
| front | handsslow1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsslow1VEE | assembly |
| front | Local followers and processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | handsslow1 | assembly, loop stability |
| engine | pathamp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp1VCC | assembly |
| engine | pathamp1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp1VEE | assembly |
| engine | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pathamp1 | assembly |
| engine | pathamp2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp2VCC | assembly |
| engine | pathamp2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp2VEE | assembly |
| engine | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pathamp2 | assembly |
| engine | pathamp3 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp3VCC | assembly |
| engine | pathamp3 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp3VEE | assembly |
| engine | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pathamp3 | assembly |
| engine | pathamp4 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp4VCC | assembly |
| engine | pathamp4 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp4VEE | assembly |
| engine | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pathamp4 | assembly |
| engine | pathcmp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathcmp1VCC | assembly |
| engine | cmp sections | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pathcmp1 | assembly |
| engine | pathcmp2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathcmp2VCC | assembly |
| engine | cmp sections | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pathcmp2 | assembly |
| engine | pathcmp3 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathcmp3VCC | assembly |
| engine | cmp sections | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pathcmp3 | assembly |
| engine | timenand1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand15V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand1 | assembly |
| engine | timenand2 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand25V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand2 | assembly |
| engine | timenand3 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand35V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand3 | assembly |
| engine | timenand4 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand45V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand4 | assembly |
| engine | timenand5 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand55V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand5 | assembly |
| engine | timenand6 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand65V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand6 | assembly |
| engine | timenand7 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand75V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand7 | assembly |
| engine | timenand8 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand85V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand8 | assembly |
| engine | timenand9 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand95V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand9 | assembly |
| engine | timenand10 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand105V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand10 | assembly |
| engine | timenand11 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand115V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand11 | assembly |
| engine | timenand12 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand125V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand12 | assembly |
| engine | timenand13 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand135V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand13 | assembly |
| engine | timenand14 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand145V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand14 | assembly |
| engine | timenand15 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand155V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand15 | assembly |
| engine | timenand16 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand165V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand16 | assembly |
| engine | pathmux1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux1VCC | assembly |
| engine | pathmux1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux1VEE | assembly |
| engine | mux sections | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux1 | assembly |
| engine | pathmux2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux2VCC | assembly |
| engine | pathmux2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux2VEE | assembly |
| engine | mux sections | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux2 | assembly |
| engine | pathmux3 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux3VCC | assembly |
| engine | pathmux3 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux3VEE | assembly |
| engine | mux sections | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux3 | assembly |
| engine | pathmux4 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux4VCC | assembly |
| engine | pathmux4 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux4VEE | assembly |
| engine | mux sections | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux4 | assembly |
| engine | timetime1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timetime15V | assembly |
| engine | time sections | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | timetime1 | assembly |

Proposed fitted total 237

- Separate finish · 2 × Jtung LS10125ZW D shaft knobs, verify insert and pointer
- Separate finish · 1 × Black jack nuts
- Separate finish · 3 × Red jack nuts
- Separate finish · 4 × Silver 6 × 9 × 0.5 mm washers
- Separate mechanical · 1 × Grounded 3U panel, selected alternative only
- Separate mechanical · 4 × 12 mm M3 loose stack posts
- Separate mechanical · 8 × M3 stack fasteners
- Separate mechanical · 2 × Rack fasteners, two diagonal
- Separate lead · 1 × Keyed rack power ribbon
