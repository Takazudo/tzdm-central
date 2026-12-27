## P027-B · proposed population

Physical hold. Hardware tests NOT RUN. One instrument, either front.

| Board | Role | Value | Tolerance | Rating | Manufacturer | MPN | Package | Code | Route | Qty | Instances | Open fields |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| engine | shrouded power | IDC2.54-01-05PZS | See limits, no nominal passive tolerance | 3 A family, key and exact drawing open | XUNPU | IDC2.54-01-05PZS | 2x5 shrouded header, 2.54 mm (THT) | C7501626 | unresolved | 1 | power.bus | assembly, manufacturer evidence, key |
| engine | series protection | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 2 | power.VCCD, power.VEED | assembly |
| engine | PTC | 160mA 30V PTC | See limits, no nominal passive tolerance | 30 V, hold 120 mA at 50 C still air (mirror) | Littelfuse | 1206L016WR | 1206 | C151161 | unresolved | 2 | power.VCCF, power.VEEF | assembly, manufacturer evidence |
| engine | bulk | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | power.VCCC, power.VEEC | assembly |
| engine | regulator filter | 100 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100RL | 0603 | C105588 | unresolved | 1 | logic.filter | assembly |
| engine | logic | UA78L05ACDR | 4.75 to 5.25 V under rated conditions | 7 to 20 V in, 100 mA ceiling before thermal limits | Texas Instruments | UA78L05ACDR | SOIC-8 (D) | C87360 | unresolved | 1 | logic.ic | assembly |
| engine | local bypass | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | logic.ic.input | assembly |
| engine | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | logic.ic.output | assembly |
| front | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | reference.ic | assembly |
| front | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | reference.ic.VCC | assembly |
| front | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | reference.noise | assembly |
| front | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | reference.esr | assembly |
| front | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | reference.reservoir | assembly |
| front | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | reference.input | assembly |
| front | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | reference.feedback | assembly |
| front | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | reference.comp | assembly |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 3 | sVOWEL.panel, sLENGTH.panel, sATTACK.panel | assembly, lamp |
| front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 3 | sVOWEL.sense, sLENGTH.sense, sATTACK.sense | assembly |
| front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 3 | sVOWEL.reverse, sLENGTH.reverse, sATTACK.reverse | assembly, manufacturer evidence |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | kFREQ.panel | assembly |
| front | centre click | 10k linear, centre click | 20% | 50 mW 20 V DC | Bourns | PTV09A-4225F-B103 | 9 mm potentiometer, rear mount, 25 mm flat shaft, centre click (THT) | C5440403 | unresolved | 1 | bTUNE.panel | assembly |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | iPITCH.panel, iV-CV.panel, iL-CV.panel | assembly, manufacturer evidence, model |
| front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 3 | iPITCH.load, iV-CV.load, iL-CV.load | assembly |
| front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 3 | iPITCH.series, iV-CV.series, iL-CV.series | assembly |
| front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 3 | iPITCH.clamp, iV-CV.clamp, iL-CV.clamp | assembly, pinout |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | oBASE.panel, oBURST.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 2 | oBASE.limit, oBURST.limit | assembly |
| engine | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 3 | mate2.plug, mate5.plug, mate18.plug | assembly, manufacturer evidence |
| front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 3 | mate2.socket, mate5.socket, mate18.socket | assembly, manufacturer evidence |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 5 | mate6.plug, mate9.plug, mate10.plug, mate13.plug, mate16.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 5 | mate6.socket, mate9.socket, mate10.socket, mate13.socket, mate16.socket | assembly, manufacturer evidence |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 3 | pool.front.amp.1, pool.front.amp.2, pool.front.amp.3 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 6 | pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE, pool.front.amp.3.VCC, pool.front.amp.3.VEE | assembly |
| front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | parttODD | assembly, manufacturer evidence, contacts |
| front | 5V to ODDContact | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ODDPull | assembly |
| front | ODDContact to ODDFilter | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | ODDDeb | assembly |
| front | ODDFilter to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | ODDCap | assembly |
| engine | 5V to POR | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | por | assembly |
| engine | POR to ground | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | porC | assembly |
| engine | minus5 VEE to GND | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | minus5VEE | assembly |
| engine | minus5 N5 to GND | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | minus5N5 | assembly |
| engine | −5 V regulator | −5 V regulator | AC grade, confirm loaded limits | −7…−20 V input, 100 mA ceiling | Texas Instruments | MC79L05ACDR | SOIC-8 (D) | C7374 | unresolved | 1 | minus5 | assembly |
| engine | VCC to Div3 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | Div3Top | assembly |
| engine | Div3 to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Div3Low | assembly |
| engine | Third to minusThird virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | minusThirdin0 | assembly |
| engine | minusThird to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | minusThirdfb | assembly |
| engine | minusThird across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | minusThirdcomp | assembly |
| engine | BASECore VCC to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | BASECoreVCC | assembly |
| engine | BASECore N5 to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | BASECoreN5 | assembly |
| engine | Temperature compensated VCO | Temperature compensated VCO | trim individually | +10…18 V, external −5 V | ALFA RPAR | AS3340AD | SOIC-16, 150 mil | C9900110722 | unresolved | 1 | BASECore | assembly, brand |
| engine | BASE pin 1 to temperature trim | 24000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-0724KL | 0603 | C137760 | unresolved | 1 | BASERz | assembly |
| engine | BASE pin 2 to N5 | 5760 Ω | 0.1% | 0.1 W, 75 V | YAGEO | RT0603BRD075K76L | 0603 | C861489 | unresolved | 1 | BASERt | assembly |
| engine | BASE pin 14 to scale trim | 1500 Ω | 0.1% | 0.1 W, 75 V | YAGEO | RT0603BRD071K5L | 0603 | C705741 | unresolved | 1 | BASERs | assembly |
| engine | BASE HF wiper to 15 | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | BASEHf | assembly |
| engine | BASE VCC to 13 | 1200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-071M2L | 0603 | C137774 | unresolved | 1 | BASELin | assembly |
| engine | BASE 11 to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | BASECt | assembly |
| engine | BASE FREQ to 15 | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | BASEFreq | assembly |
| engine | BASE TUNE to 15 | 2490000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-072M49L | 0603 | C482797 | unresolved | 1 | BASETune | assembly |
| engine | BASE PITCH to 15 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | BASEPitch | assembly |
| engine | BASE +REF to 15 | 499000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499KL | 0603 | C131054 | unresolved | 1 | BASEBias | assembly |
| engine | BASE base wiper to 15 | 499000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499KL | 0603 | C131054 | unresolved | 1 | BASEBase | assembly |
| engine | BASE 13 to damping junction 13 | 470 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | BASER13 | assembly |
| engine | BASE damping junction 13 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | BASEC13 | assembly |
| engine | BASE 15 to damping junction 15 | 470 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | BASER15 | assembly |
| engine | BASE damping junction 15 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | BASEC15 | assembly |
| engine | BASE internal calibration Temp | 10000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-103E | 3 mm SMD trimmer | C719176 | unresolved | 1 | BASETemp | assembly |
| engine | BASE internal calibration Scale | 500 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-501E | 3 mm SMD trimmer | C720649 | unresolved | 1 | BASEScale | assembly |
| engine | BASE internal calibration Track | 20000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-203E | 3 mm SMD trimmer | C720648 | unresolved | 1 | BASETrack | assembly |
| engine | BASE internal calibration Zero | 10000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-103E | 3 mm SMD trimmer | C719176 | unresolved | 1 | BASEZero | assembly |
| engine | BASESaw to BASE virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | BASEin0 | assembly |
| engine | minusThird to BASE virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | BASEin1 | assembly |
| engine | BASE to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | BASEfb | assembly |
| engine | BASE across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | BASEcomp | assembly |
| engine | 5V to Cycle | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Cyclepull | assembly |
| engine | RUN to ReadyRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ReadyR | assembly |
| engine | ReadyRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | ReadyC | assembly |
| engine | Beat to LateRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | LateR | assembly |
| engine | LateRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | LateC | assembly |
| engine | Clear RXCX to 5V | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | ClearR | assembly |
| engine | Clear CX to RXCX | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | ClearC | assembly |
| engine | CarrierCore VCC to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | CarrierCoreVCC | assembly |
| engine | CarrierCore N5 to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | CarrierCoreN5 | assembly |
| engine | Temperature compensated VCO | Temperature compensated VCO | trim individually | +10…18 V, external −5 V | ALFA RPAR | AS3340AD | SOIC-16, 150 mil | C9900110722 | unresolved | 1 | CarrierCore | assembly, brand |
| engine | Carrier pin 1 to temperature trim | 24000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-0724KL | 0603 | C137760 | unresolved | 1 | CarrierRz | assembly |
| engine | Carrier pin 2 to N5 | 5760 Ω | 0.1% | 0.1 W, 75 V | YAGEO | RT0603BRD075K76L | 0603 | C861489 | unresolved | 1 | CarrierRt | assembly |
| engine | Carrier pin 14 to scale trim | 1500 Ω | 0.1% | 0.1 W, 75 V | YAGEO | RT0603BRD071K5L | 0603 | C705741 | unresolved | 1 | CarrierRs | assembly |
| engine | Carrier HF wiper to 15 | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | CarrierHf | assembly |
| engine | Carrier VCC to 13 | 1200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-071M2L | 0603 | C137774 | unresolved | 1 | CarrierLin | assembly |
| engine | Carrier 11 to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | CarrierCt | assembly |
| engine | Carrier FREQ to 15 | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | CarrierFreq | assembly |
| engine | Carrier TUNE to 15 | 2490000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-072M49L | 0603 | C482797 | unresolved | 1 | CarrierTune | assembly |
| engine | Carrier PITCH to 15 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | CarrierPitch | assembly |
| engine | Carrier +REF to 15 | 499000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499KL | 0603 | C131054 | unresolved | 1 | CarrierBias | assembly |
| engine | Carrier base wiper to 15 | 499000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499KL | 0603 | C131054 | unresolved | 1 | CarrierBase | assembly |
| engine | Carrier 13 to damping junction 13 | 470 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | CarrierR13 | assembly |
| engine | Carrier damping junction 13 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | CarrierC13 | assembly |
| engine | Carrier 15 to damping junction 15 | 470 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | CarrierR15 | assembly |
| engine | Carrier damping junction 15 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | CarrierC15 | assembly |
| engine | Carrier internal calibration Temp | 10000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-103E | 3 mm SMD trimmer | C719176 | unresolved | 1 | CarrierTemp | assembly |
| engine | Carrier internal calibration Scale | 500 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-501E | 3 mm SMD trimmer | C720649 | unresolved | 1 | CarrierScale | assembly |
| engine | Carrier internal calibration Track | 20000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-203E | 3 mm SMD trimmer | C720648 | unresolved | 1 | CarrierTrack | assembly |
| engine | Carrier internal calibration Zero | 10000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-103E | 3 mm SMD trimmer | C719176 | unresolved | 1 | CarrierZero | assembly |
| engine | Carrier VOWEL to 15 | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | CarrierRatio | assembly |
| engine | Carrier V-CV to 15 | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | CarrierMod | assembly |
| engine | Carrier +REF to 15 for carrier octave | 499000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499KL | 0603 | C131054 | unresolved | 1 | CarrierOct | assembly |
| engine | Clear to Carrier attack diode | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | CarrierLimit | assembly |
| engine | Steering and limiting | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | CarrierAttack | assembly, manufacturer evidence |
| engine | Carrier Peak to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | CarrierDecay | assembly |
| engine | Carrier Peak to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | CarrierSlew | assembly |
| engine | Carrier Driver to coupling capacitor | 15000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-0715KL | 0603 | C114661 | unresolved | 1 | CarrierSyncR | assembly |
| engine | Carrier coupling capacitor to 6 | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | CarrierSyncC | assembly |
| engine | Carrier pin 10 to Carrier virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Carrierin0 | assembly |
| engine | minusThird to Carrier virtual ground | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | Carrierin1 | assembly |
| engine | Carrier to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Carrierfb | assembly |
| engine | Carrier across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Carriercomp | assembly |
| engine | +REF to charge node | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Rise | assembly |
| engine | Packet timebase | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | RampCap | assembly, warm insulation |
| engine | charge node to clear switch | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | Discharge | assembly |
| engine | LENGTH to packet threshold | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | EndLen | assembly |
| engine | L-CV to packet threshold | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | EndCv | assembly |
| engine | +REF to packet threshold | 499000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499KL | 0603 | C131054 | unresolved | 1 | EndFloor | assembly |
| engine | GND to packet threshold | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | EndFoot | assembly |
| engine | 5V to BeforeEnd | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | BeforeEndpull | assembly |
| engine | ATTACK to AttackNeg virtual ground | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | AttackNegin0 | assembly |
| engine | AttackNeg to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | AttackNegfb | assembly |
| engine | AttackNeg across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | AttackNegcomp | assembly |
| engine | Age to Remain virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Remainin0 | assembly |
| engine | AttackNeg to Remain virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Remainin1 | assembly |
| engine | Remain to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Remainfb | assembly |
| engine | Remain across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Remaincomp | assembly |
| engine | Steering and limiting | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | ContourDiode | assembly, manufacturer evidence |
| engine | Contour to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ContourLoad | assembly |
| engine | +REF to Half | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | HalfTop | assembly |
| engine | Half to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | HalfLow | assembly |
| engine | Contour to On switch | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | RouteOn | assembly |
| engine | Off to Off switch | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | RouteOff | assembly |
| engine | Shape to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | Envelope | assembly |
| engine | Shape to Off | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | Keeper | assembly |
| engine | Carrier to cell1 current input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | cell1In | assembly |
| engine | cell1 input to damping junction | 499 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | cell1R | assembly |
| engine | cell1 damping junction to GND | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | cell1C | assembly |
| engine | BURST feedback to BURSTBus | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | BURSTR | assembly |
| engine | BURST across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | BURSTC | assembly |
| engine | gain1 VCC to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | gain1VCC | assembly |
| engine | gain1 VEE to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | gain1VEE | assembly |
| engine | Four exponential current cells | Four exponential current cells | limits by parameter | ±4…18 V | Sound Semiconductor | SSI2164S-TU | 16-lead SOP, 150 mil | open | unresolved | 1 | gain1 | assembly, order_code |
| front | handsamp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp1VCC | assembly |
| front | handsamp1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp1VEE | assembly |
| front | amp sections | Quad low-current amplifier | limits by parameter | 2.7…40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 (PW) | C2873620 | unresolved | 1 | handsamp1 | assembly |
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
| engine | pathamp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp1VCC | assembly |
| engine | pathamp1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp1VEE | assembly |
| engine | amp sections | Quad low-current amplifier | limits by parameter | 2.7…40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 (PW) | C2873620 | unresolved | 1 | pathamp1 | assembly |
| engine | pathamp2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp2VCC | assembly |
| engine | pathamp2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp2VEE | assembly |
| engine | amp sections | Quad low-current amplifier | limits by parameter | 2.7…40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 (PW) | C2873620 | unresolved | 1 | pathamp2 | assembly |
| engine | pathamp3 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp3VCC | assembly |
| engine | pathamp3 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp3VEE | assembly |
| engine | amp sections | Quad low-current amplifier | limits by parameter | 2.7…40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 (PW) | C2873620 | unresolved | 1 | pathamp3 | assembly |
| engine | pathamp4 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp4VCC | assembly |
| engine | pathamp4 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp4VEE | assembly |
| engine | amp sections | Quad low-current amplifier | limits by parameter | 2.7…40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 (PW) | C2873620 | unresolved | 1 | pathamp4 | assembly |
| engine | pathcmp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathcmp1VCC | assembly |
| engine | cmp sections | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pathcmp1 | assembly |
| engine | timeff1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff15V | assembly |
| engine | ff sections | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff1 | assembly |
| engine | timeff2 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff25V | assembly |
| engine | ff sections | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff2 | assembly |
| engine | timetime1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timetime15V | assembly |
| engine | time sections | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | timetime1 | assembly |
| engine | pathmux1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux1VCC | assembly |
| engine | pathmux1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux1VEE | assembly |
| engine | mux sections | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux1 | assembly |

Proposed fitted total 222

- Separate finish · 2 × Jtung LS10125ZW D shaft knobs, verify insert and pointer
- Separate finish · 3 × Black jack nuts
- Separate finish · 2 × Red jack nuts
- Separate finish · 5 × Silver 6 × 9 × 0.5 mm washers
- Separate finish · 1 × Toggle nut sets
- Separate finish · 1 × Toggle washers
- Separate finish · 1 × 1.4 mm toggle spacers
- Separate mechanical · 1 × Grounded 3U panel, selected alternative only
- Separate mechanical · 4 × 12 mm M3 loose stack posts
- Separate mechanical · 8 × M3 stack fasteners
- Separate mechanical · 2 × Rack fasteners, two diagonal
- Separate lead · 1 × Keyed rack power ribbon
