## P091-B · proposed population

Physical hold. Hardware tests NOT RUN. One instrument, either front.

| Board | Role | Value | Tolerance | Rating | Manufacturer | MPN | Package | Code | Route | Qty | Instances | Open fields |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| engine | shrouded power | IDC2.54-01-05PZS | See limits, no nominal passive tolerance | 3 A family, key and exact drawing open | XUNPU | IDC2.54-01-05PZS | 2x5 shrouded header, 2.54 mm (THT) | C7501626 | unresolved | 1 | rack.bus | assembly, manufacturer evidence, key |
| engine | series protection | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 2 | rack.VCCD, rack.VEED | assembly |
| engine | PTC | 160mA 30V PTC | See limits, no nominal passive tolerance | 30 V, hold 120 mA at 50 C still air (mirror) | Littelfuse | 1206L016WR | 1206 | C151161 | unresolved | 2 | rack.VCCF, rack.VEEF | assembly, manufacturer evidence |
| engine | bulk | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | rack.VCCC, rack.VEEC | assembly |
| engine | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | ref.ic | assembly |
| engine | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | ref.ic.VCC, logic.ic.output | assembly |
| engine | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | ref.noise | assembly |
| engine | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | ref.esr | assembly |
| engine | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.reservoir | assembly |
| engine | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.input | assembly |
| engine | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.feedback | assembly |
| engine | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | ref.comp | assembly |
| engine | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 5 | mate0.plug, mate3.plug, mate10.plug, mate23.plug, mate25.plug | assembly, manufacturer evidence |
| front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 5 | mate0.socket, mate3.socket, mate10.socket, mate23.socket, mate25.socket | assembly, manufacturer evidence |
| engine | regulator filter | 100 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100RL | 0603 | C105588 | unresolved | 1 | logic.filter | assembly |
| engine | logic | UA78L05ACDR | 4.75 to 5.25 V under rated conditions | 7 to 20 V in, 100 mA ceiling before thermal limits | Texas Instruments | UA78L05ACDR | SOIC-8 (D) | C87360 | unresolved | 1 | logic.ic | assembly |
| engine | local bypass | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | logic.ic.input | assembly |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | fiIN.panel, fiXCV.panel | assembly, manufacturer evidence, model |
| front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | fiIN.load, fiXCV.load | assembly |
| front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | fiIN.series, fiXCV.series | assembly |
| front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 2 | fiIN.clamp, fiXCV.clamp | assembly, pinout |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 2 | fsPASS.panel, fsRETURN.panel | assembly, lamp |
| front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 2 | fsPASS.sense, fsRETURN.sense | assembly |
| front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 2 | fsPASS.reverse, fsRETURN.reverse | assembly, manufacturer evidence |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 3 | mate15.plug, mate18.plug, mate21.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 3 | mate15.socket, mate18.socket, mate21.socket | assembly, manufacturer evidence |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.engine.amp.1 | assembly |
| engine | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 2 | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE | assembly |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.front.amp.1 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 2 | pool.front.amp.1.VCC, pool.front.amp.1.VEE | assembly |
| engine | 5V to POR | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | por | assembly |
| engine | POR to ground | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | porC | assembly |
| engine | VIN to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | supplydec0 | assembly |
| engine | Regulate VA | TPS562208 | See limits, no nominal passive tolerance | VIN 4.5 to 17 V, TJ ≤125 C | Texas Instruments | TPS562208DDCR | SOT-6 | C91301 | unresolved | 1 | supply | assembly |
| engine | VCC to EN | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | vaenable | assembly |
| engine | EN to ground | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | vabias | assembly |
| engine | VCC to ground at VIN | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | vabulk | assembly |
| engine | BST to SW | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | vaboot | assembly |
| engine | SW to VA | 4.7u 2.9A | 20% | 2.0 A RMS, 2.9 A saturation | Changjiang Microelectronics Tech | FNR4030S4R7MT | SMD,4x4mm | C167874 | unresolved | 1 | vaenergy | assembly, manufacturer evidence |
| engine | VA to tap | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | vaupper | assembly |
| engine | tap to FB | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | vamiddle | assembly |
| engine | FB to ground | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | vafoot | assembly |
| engine | VA to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | vaout0 | assembly |
| engine | VA to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | vaout1 | assembly |
| engine | VA to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | vaout2 | assembly |
| engine | Reverse rail guard | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 1 | railCatch | assembly |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 1 | partoA | assembly, manufacturer evidence, model |
| front | Adrive to tip | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | Alimit | assembly |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 1 | partoB | assembly, manufacturer evidence, model |
| front | Bdrive to tip | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | Blimit | assembly |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 1 | partoMIX | assembly, manufacturer evidence, model |
| front | MIXdrive to tip | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | MIXlimit | assembly |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | partsTIME1 | assembly, lamp |
| front | TIME1E to ground | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | TIME1light | assembly |
| front | Lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | TIME1catch | assembly, manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | partsTIME2 | assembly, lamp |
| front | TIME2E to ground | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | TIME2light | assembly |
| front | Lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | TIME2catch | assembly, manufacturer evidence |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | partkDAMP | assembly |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | partkWET | assembly |
| front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | parttKILL | assembly, manufacturer evidence, contacts |
| front | 5V to KILLpin | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | KILLpull | assembly |
| front | KILLpin to KILLrc | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | KILLr | assembly |
| front | KILLrc to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | KILLc | assembly |
| front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | parttFLIP | assembly, manufacturer evidence, contacts |
| front | 5V to FLIPpin | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | FLIPpull | assembly |
| front | FLIPpin to FLIPrc | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | FLIPr | assembly |
| front | FLIPrc to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | FLIPc | assembly |
| engine | fresh to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | freshIdle | assembly |
| engine | +REF to losshalf | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | lossplus | assembly |
| engine | losshalf to GND | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | lossground | assembly |
| engine | RETURN to losssense | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | lossminus | assembly |
| engine | loss to losssense | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | lossfeedback | assembly |
| engine | XCV to cvHalftap | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | cvHalftop | assembly |
| engine | cvHalftap to +REF | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | cvHalffoot | assembly |
| engine | PASS to steertap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | steer0 | assembly |
| engine | cvHalf to steertap | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | steer1 | assembly |
| engine | steertap to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | steersmooth | assembly |
| engine | +REF to inversehalf | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | inverseplus | assembly |
| engine | inversehalf to GND | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | inverseground | assembly |
| engine | steer to inversesense | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | inverseminus | assembly |
| engine | inverse to inversesense | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | inversefeedback | assembly |
| engine | steer to staytap | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | stay0 | assembly |
| engine | loss to staytap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | stay1 | assembly |
| engine | GND to staytap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | stay2 | assembly |
| engine | staytap to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | staysmooth | assembly |
| engine | inverse to crosstap | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | cross0 | assembly |
| engine | loss to crosstap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | cross1 | assembly |
| engine | GND to crosstap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | cross2 | assembly |
| engine | crosstap to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | crosssmooth | assembly |
| engine | Btap to anti virtual ground | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | antiin0 | assembly |
| engine | anti to virtual ground | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | antifb | assembly |
| engine | anti across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | anticomp | assembly |
| engine | sign to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | signIdle | assembly |
| engine | Btap to signSum virtual ground | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | signSumin0 | assembly |
| engine | sign to signSum virtual ground | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | signSumin1 | assembly |
| engine | sign to signSum virtual ground | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | signSumin2 | assembly |
| engine | signSum to virtual ground | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | signSumfb | assembly |
| engine | signSum across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | signSumcomp | assembly |
| engine | signSum to signed virtual ground | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | signedin0 | assembly |
| engine | signed to virtual ground | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | signedfb | assembly |
| engine | signed across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | signedcomp | assembly |
| engine | Atap to AsameI | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Asamefeed | assembly |
| engine | VCA input damping | 499 Ω | ±1% | 75 V 0.1 W | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | Asamedamp | assembly |
| engine | VCA stabilization | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | Asamestable | assembly |
| engine | signed to AswapI | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Aswapfeed | assembly |
| engine | VCA input damping | 499 Ω | ±1% | 75 V 0.1 W | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | Aswapdamp | assembly |
| engine | VCA stabilization | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | Aswapstable | assembly |
| engine | Areturn to Areturnsum | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | Areturnfb | assembly |
| engine | Areturn to Areturnsum | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Areturnpole | assembly |
| engine | Afeed to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Aidle | assembly |
| engine | fresh to Aexcite virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Aexcitein0 | assembly |
| engine | Afeed to Aexcite virtual ground | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Aexcitein1 | assembly |
| engine | Aexcite to virtual ground | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Aexcitefb | assembly |
| engine | Aexcite across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Aexcitecomp | assembly |
| engine | Aexcite to Alimited | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | Astop | assembly |
| engine | Diode steering | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | Abound | assembly, manufacturer evidence |
| engine | VA to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | Alinedec0 | assembly |
| engine | 44 kbit echo | 44 kbit echo | Parameter limits in cited tables | 4.5…5.5 V, recommended clock ≤5 MHz | Princeton Technology | PT2399S | SOP-16 300 mil | C85146 | unresolved | 1 | Aline | assembly, application |
| engine | A 6 to TIME1tap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Afloor | assembly |
| engine | A 7 to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | Acc7 | assembly |
| engine | A 8 to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | Acc8 | assembly |
| engine | A 9 to 10 | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | Aint9 | assembly |
| engine | A 11 to 12 | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | Aint11 | assembly |
| engine | A pin 2 to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Abias0 | assembly |
| engine | A pin 2 to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Abias1 | assembly |
| engine | A pin 2 to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Abias2 | assembly |
| engine | A VA to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Abulk0 | assembly |
| engine | A VA to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Abulk1 | assembly |
| engine | A VA to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Abulk2 | assembly |
| engine | A VA to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Abulk3 | assembly |
| engine | A VA to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Abulk4 | assembly |
| engine | A limited to AC | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | Acouple | assembly |
| engine | A AC to inmid | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Ainr | assembly |
| engine | A inmid to pre | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | Ains | assembly |
| engine | A 15 to inFBmid | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | AinFBr | assembly |
| engine | A inFBmid to pre | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | AinFBs | assembly |
| engine | A 12 to outmid | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Aoutr | assembly |
| engine | A outmid to post | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | Aouts | assembly |
| engine | A 14 to outFBmid | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | AoutFBr | assembly |
| engine | A outFBmid to post | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | AoutFBs | assembly |
| engine | A pre to 16 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Apresense | assembly |
| engine | A pre to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Aprec0 | assembly |
| engine | A pre to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Aprec1 | assembly |
| engine | A pre to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Aprec2 | assembly |
| engine | A pre to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Aprec3 | assembly |
| engine | A pre to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Aprec4 | assembly |
| engine | PT filter | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | Aprepole | assembly |
| engine | PT filter | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | Aprefb | assembly |
| engine | A post to 13 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Apostsense | assembly |
| engine | A post to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Apostc0 | assembly |
| engine | A post to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Apostc1 | assembly |
| engine | A post to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Apostc2 | assembly |
| engine | A post to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Apostc3 | assembly |
| engine | A post to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Apostc4 | assembly |
| engine | PT filter | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | Apostpole | assembly |
| engine | PT filter | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | Apostfb | assembly |
| engine | A 14 to out | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | Aisolate | assembly |
| engine | A out to ground | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | Arf | assembly |
| engine | A out to AACout | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | Adc | assembly |
| engine | AACout to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Aload | assembly |
| engine | Atap to A virtual ground | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Ain0 | assembly |
| engine | A to virtual ground | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Afb | assembly |
| engine | A across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Acomp | assembly |
| engine | Btap to BsameI | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Bsamefeed | assembly |
| engine | VCA input damping | 499 Ω | ±1% | 75 V 0.1 W | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | Bsamedamp | assembly |
| engine | VCA stabilization | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | Bsamestable | assembly |
| engine | Atap to BswapI | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Bswapfeed | assembly |
| engine | VCA input damping | 499 Ω | ±1% | 75 V 0.1 W | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | Bswapdamp | assembly |
| engine | VCA stabilization | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | Bswapstable | assembly |
| engine | Breturn to Breturnsum | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | Breturnfb | assembly |
| engine | Breturn to Breturnsum | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Breturnpole | assembly |
| engine | Bfeed to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Bidle | assembly |
| engine | fresh to Bexcite virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Bexcitein0 | assembly |
| engine | Bfeed to Bexcite virtual ground | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Bexcitein1 | assembly |
| engine | Bexcite to virtual ground | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Bexcitefb | assembly |
| engine | Bexcite across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Bexcitecomp | assembly |
| engine | Bexcite to Blimited | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | Bstop | assembly |
| engine | Diode steering | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | Bbound | assembly, manufacturer evidence |
| engine | VA to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | Blinedec0 | assembly |
| engine | 44 kbit echo | 44 kbit echo | Parameter limits in cited tables | 4.5…5.5 V, recommended clock ≤5 MHz | Princeton Technology | PT2399S | SOP-16 300 mil | C85146 | unresolved | 1 | Bline | assembly, application |
| engine | B 6 to TIME2tap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Bfloor | assembly |
| engine | B 7 to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | Bcc7 | assembly |
| engine | B 8 to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | Bcc8 | assembly |
| engine | B 9 to 10 | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | Bint9 | assembly |
| engine | B 11 to 12 | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | Bint11 | assembly |
| engine | B pin 2 to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Bbias0 | assembly |
| engine | B pin 2 to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Bbias1 | assembly |
| engine | B pin 2 to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Bbias2 | assembly |
| engine | B VA to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Bbulk0 | assembly |
| engine | B VA to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Bbulk1 | assembly |
| engine | B VA to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Bbulk2 | assembly |
| engine | B VA to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Bbulk3 | assembly |
| engine | B VA to GND | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 1 | Bbulk4 | assembly |
| engine | B limited to AC | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | Bcouple | assembly |
| engine | B AC to inmid | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Binr | assembly |
| engine | B inmid to pre | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | Bins | assembly |
| engine | B 15 to inFBmid | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | BinFBr | assembly |
| engine | B inFBmid to pre | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | BinFBs | assembly |
| engine | B 12 to outmid | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Boutr | assembly |
| engine | B outmid to post | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | Bouts | assembly |
| engine | B 14 to outFBmid | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | BoutFBr | assembly |
| engine | B outFBmid to post | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | BoutFBs | assembly |
| engine | B pre to 16 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Bpresense | assembly |
| engine | B pre to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Bprec0 | assembly |
| engine | B pre to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Bprec1 | assembly |
| engine | B pre to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Bprec2 | assembly |
| engine | B pre to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Bprec3 | assembly |
| engine | B pre to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Bprec4 | assembly |
| engine | PT filter | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | Bprepole | assembly |
| engine | PT filter | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | Bprefb | assembly |
| engine | B post to 13 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Bpostsense | assembly |
| engine | B post to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Bpostc0 | assembly |
| engine | B post to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Bpostc1 | assembly |
| engine | B post to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Bpostc2 | assembly |
| engine | B post to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Bpostc3 | assembly |
| engine | B post to ground | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | Bpostc4 | assembly |
| engine | PT filter | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | Bpostpole | assembly |
| engine | PT filter | 560 pF C0G | ±5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | Bpostfb | assembly |
| engine | B 14 to out | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | Bisolate | assembly |
| engine | B out to ground | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | Brf | assembly |
| engine | B out to BACout | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | Bdc | assembly |
| engine | BACout to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Bload | assembly |
| engine | Btap to B virtual ground | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Bin0 | assembly |
| engine | B to virtual ground | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Bfb | assembly |
| engine | B across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Bcomp | assembly |
| engine | A to BRIGHT virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | BRIGHTin0 | assembly |
| engine | B to BRIGHT virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | BRIGHTin1 | assembly |
| engine | BRIGHT to virtual ground | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | BRIGHTfb | assembly |
| engine | BRIGHT across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | BRIGHTcomp | assembly |
| engine | BRIGHT to DARKpole | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | DARKR | assembly |
| engine | DARKpole to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | DARKC | assembly |
| front | sendlow1 VCC to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | sendlow1VCC | assembly |
| front | sendlow1 VEE to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | sendlow1VEE | assembly |
| front | Signal and control processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | sendlow1 | assembly, loop stability |
| engine | pathlow1 VCC to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow1VCC | assembly |
| engine | pathlow1 VEE to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow1VEE | assembly |
| engine | Signal and control processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | pathlow1 | assembly, loop stability |
| engine | pathlow2 VCC to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow2VCC | assembly |
| engine | pathlow2 VEE to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow2VEE | assembly |
| engine | Signal and control processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | pathlow2 | assembly, loop stability |
| engine | pathlow3 VCC to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow3VCC | assembly |
| engine | pathlow3 VEE to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow3VEE | assembly |
| engine | Signal and control processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | pathlow3 | assembly, loop stability |
| engine | pathlow4 VCC to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow4VCC | assembly |
| engine | pathlow4 VEE to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow4VEE | assembly |
| engine | Signal and control processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | pathlow4 | assembly, loop stability |
| engine | pathlow5 VCC to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow5VCC | assembly |
| engine | pathlow5 VEE to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow5VEE | assembly |
| engine | Signal and control processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | pathlow5 | assembly, loop stability |
| front | handsslow1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsslow1VCC | assembly |
| front | handsslow1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsslow1VEE | assembly |
| front | Local followers and processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | handsslow1 | assembly, loop stability |
| front | handsslow2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsslow2VCC | assembly |
| front | handsslow2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsslow2VEE | assembly |
| front | Local followers and processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | handsslow2 | assembly, loop stability |
| engine | timenand1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand15V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand1 | assembly |
| engine | timenand2 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand25V | assembly |
| engine | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand2 | assembly |
| front | handsnand1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsnand15V | assembly |
| front | nand sections | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | handsnand1 | assembly |
| engine | pathmux1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux1VCC | assembly |
| engine | pathmux1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux1VEE | assembly |
| engine | mux sections | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux1 | assembly |
| engine | cell1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | cell1VCC | assembly |
| engine | cell1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | cell1VEE | assembly |
| engine | Gain control | Quad exponential VCA | −33 mV/dB nominal | ±4…18 V | Sound Semiconductor | SSI2164S-TU | SOP-16 tube | Ecomp_Chip_SSI_2164_Red | unresolved | 1 | cell1 | assembly, order_code |

Proposed fitted total 293

- Separate finish · 2 × Jtung LS10125ZW D shaft knobs, verify insert and pointer
- Separate finish · 2 × Black jack nuts
- Separate finish · 3 × Red jack nuts
- Separate finish · 5 × Silver 6 × 9 × 0.5 mm washers
- Separate finish · 2 × Toggle nut sets
- Separate finish · 2 × Toggle washers
- Separate finish · 2 × 1.4 mm toggle spacers
- Separate mechanical · 1 × Grounded 3U panel, selected alternative only
- Separate mechanical · 4 × 12 mm M3 loose stack posts
- Separate mechanical · 8 × M3 stack fasteners
- Separate mechanical · 2 × Rack fasteners, two diagonal
- Separate lead · 1 × Keyed rack power ribbon
