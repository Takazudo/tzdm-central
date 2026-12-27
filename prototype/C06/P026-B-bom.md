## P026-B · proposed population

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
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | kFREQ.panel | assembly |
| front | centre click | 10k linear, centre click | 20% | 50 mW 20 V DC | Bourns | PTV09A-4225F-B103 | 9 mm potentiometer, rear mount, 25 mm flat shaft, centre click (THT) | C5440403 | unresolved | 1 | bTUNE.panel | assembly |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | iPITCH.panel, iA-CV.panel, iB-CV.panel | assembly, manufacturer evidence, model |
| front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 3 | iPITCH.load, iA-CV.load, iB-CV.load | assembly |
| front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 3 | iPITCH.series, iA-CV.series, iB-CV.series | assembly |
| front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 3 | iPITCH.clamp, iA-CV.clamp, iB-CV.clamp | assembly, pinout |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 4 | oROOT.panel, oA.panel, oB.panel, oPAIR.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 4 | oROOT.limit, oA.limit, oB.limit, oPAIR.limit | assembly |
| engine | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 4 | mate2.plug, mate5.plug, mate19.plug, mate22.plug | assembly, manufacturer evidence |
| front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 4 | mate2.socket, mate5.socket, mate19.socket, mate22.socket | assembly, manufacturer evidence |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 5 | mate6.plug, mate9.plug, mate10.plug, mate13.plug, mate16.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 5 | mate6.socket, mate9.socket, mate10.socket, mate13.socket, mate16.socket | assembly, manufacturer evidence |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 3 | pool.front.amp.1, pool.front.amp.2, pool.front.amp.3 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 6 | pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE, pool.front.amp.3.VCC, pool.front.amp.3.VEE | assembly |
| front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | unresolved | 1 | parttBOTH | assembly, manufacturer evidence, contacts |
| front | 5V to BOTHContact | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | BOTHPull | assembly |
| front | BOTHContact to BOTHFilter | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | BOTHDeb | assembly |
| front | BOTHFilter to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | BOTHCap | assembly |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | partsRATIOA | assembly, lamp |
| front | RATIOA E to GND | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | RATIOAMeter | assembly |
| front | Reverse LED return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | RATIOAReverse | assembly, manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | partsRATIOB | assembly, lamp |
| front | RATIOB E to GND | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | RATIOBMeter | assembly |
| front | Reverse LED return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | RATIOBReverse | assembly, manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | partsBLEND | assembly, lamp |
| front | BLEND E to GND | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | BLENDMeter | assembly |
| front | Reverse LED return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | BLENDReverse | assembly, manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | partsCROSS | assembly, lamp |
| front | CROSS E to GND | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | CROSSMeter | assembly |
| front | Reverse LED return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | CROSSReverse | assembly, manufacturer evidence |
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
| engine | ROOTCore VCC to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | ROOTCoreVCC | assembly |
| engine | ROOTCore N5 to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | ROOTCoreN5 | assembly |
| engine | Temperature compensated VCO | Temperature compensated VCO | trim individually | +10…18 V, external −5 V | ALFA RPAR | AS3340AD | SOIC-16, 150 mil | C9900110722 | unresolved | 1 | ROOTCore | assembly, brand |
| engine | ROOT pin 1 to temperature trim | 24000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-0724KL | 0603 | C137760 | unresolved | 1 | ROOTRz | assembly |
| engine | ROOT pin 2 to N5 | 5760 Ω | 0.1% | 0.1 W, 75 V | YAGEO | RT0603BRD075K76L | 0603 | C861489 | unresolved | 1 | ROOTRt | assembly |
| engine | ROOT pin 14 to scale trim | 1500 Ω | 0.1% | 0.1 W, 75 V | YAGEO | RT0603BRD071K5L | 0603 | C705741 | unresolved | 1 | ROOTRs | assembly |
| engine | ROOT HF wiper to 15 | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | ROOTHf | assembly |
| engine | ROOT VCC to 13 | 1200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-071M2L | 0603 | C137774 | unresolved | 1 | ROOTLin | assembly |
| engine | ROOT 11 to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | ROOTCt | assembly |
| engine | ROOT FREQ to 15 | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | ROOTFreq | assembly |
| engine | ROOT TUNE to 15 | 2490000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-072M49L | 0603 | C482797 | unresolved | 1 | ROOTTune | assembly |
| engine | ROOT PITCH to 15 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | ROOTPitch | assembly |
| engine | ROOT +REF to 15 | 499000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499KL | 0603 | C131054 | unresolved | 1 | ROOTBias | assembly |
| engine | ROOT base wiper to 15 | 499000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499KL | 0603 | C131054 | unresolved | 1 | ROOTBase | assembly |
| engine | ROOT 13 to damping junction 13 | 470 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | ROOTR13 | assembly |
| engine | ROOT damping junction 13 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | ROOTC13 | assembly |
| engine | ROOT 15 to damping junction 15 | 470 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | ROOTR15 | assembly |
| engine | ROOT damping junction 15 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | ROOTC15 | assembly |
| engine | ROOT internal calibration Temp | 10000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-103E | 3 mm SMD trimmer | C719176 | unresolved | 1 | ROOTTemp | assembly |
| engine | ROOT internal calibration Scale | 500 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-501E | 3 mm SMD trimmer | C720649 | unresolved | 1 | ROOTScale | assembly |
| engine | ROOT internal calibration Track | 20000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-203E | 3 mm SMD trimmer | C720648 | unresolved | 1 | ROOTTrack | assembly |
| engine | ROOT internal calibration Zero | 10000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-103E | 3 mm SMD trimmer | C719176 | unresolved | 1 | ROOTZero | assembly |
| engine | ROOTSaw to ROOT virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | ROOTin0 | assembly |
| engine | minusThird to ROOT virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | ROOTin1 | assembly |
| engine | ROOT to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | ROOTfb | assembly |
| engine | ROOT across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | ROOTcomp | assembly |
| engine | 5V to Cycle | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Cyclepull | assembly |
| engine | RUN to ReadyRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ReadyR | assembly |
| engine | ReadyRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | ReadyC | assembly |
| engine | Beat to LateRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | LateR | assembly |
| engine | LateRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | LateC | assembly |
| engine | Strobe RXCX to 5V | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | StrobeR | assembly |
| engine | Strobe CX to RXCX | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | StrobeC | assembly |
| engine | ACore VCC to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | ACoreVCC | assembly |
| engine | ACore N5 to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | ACoreN5 | assembly |
| engine | Temperature compensated VCO | Temperature compensated VCO | trim individually | +10…18 V, external −5 V | ALFA RPAR | AS3340AD | SOIC-16, 150 mil | C9900110722 | unresolved | 1 | ACore | assembly, brand |
| engine | A pin 1 to temperature trim | 24000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-0724KL | 0603 | C137760 | unresolved | 1 | ARz | assembly |
| engine | A pin 2 to N5 | 5760 Ω | 0.1% | 0.1 W, 75 V | YAGEO | RT0603BRD075K76L | 0603 | C861489 | unresolved | 1 | ARt | assembly |
| engine | A pin 14 to scale trim | 1500 Ω | 0.1% | 0.1 W, 75 V | YAGEO | RT0603BRD071K5L | 0603 | C705741 | unresolved | 1 | ARs | assembly |
| engine | A HF wiper to 15 | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | AHf | assembly |
| engine | A VCC to 13 | 1200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-071M2L | 0603 | C137774 | unresolved | 1 | ALin | assembly |
| engine | A 11 to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | ACt | assembly |
| engine | A FREQ to 15 | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | AFreq | assembly |
| engine | A TUNE to 15 | 2490000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-072M49L | 0603 | C482797 | unresolved | 1 | ATune | assembly |
| engine | A PITCH to 15 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | APitch | assembly |
| engine | A +REF to 15 | 499000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499KL | 0603 | C131054 | unresolved | 1 | ABias | assembly |
| engine | A base wiper to 15 | 499000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499KL | 0603 | C131054 | unresolved | 1 | ABase | assembly |
| engine | A 13 to damping junction 13 | 470 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | AR13 | assembly |
| engine | A damping junction 13 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | AC13 | assembly |
| engine | A 15 to damping junction 15 | 470 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | AR15 | assembly |
| engine | A damping junction 15 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | AC15 | assembly |
| engine | A internal calibration Temp | 10000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-103E | 3 mm SMD trimmer | C719176 | unresolved | 1 | ATemp | assembly |
| engine | A internal calibration Scale | 500 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-501E | 3 mm SMD trimmer | C720649 | unresolved | 1 | AScale | assembly |
| engine | A internal calibration Track | 20000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-203E | 3 mm SMD trimmer | C720648 | unresolved | 1 | ATrack | assembly |
| engine | A internal calibration Zero | 10000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-103E | 3 mm SMD trimmer | C719176 | unresolved | 1 | AZero | assembly |
| engine | A RATIOA to 15 | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | ARatio | assembly |
| engine | A A-CV to 15 | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | AMod | assembly |
| engine | A fromB to linear pin 13 | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | AX | assembly |
| engine | notN21 to A attack diode | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | ALimit | assembly |
| engine | Steering and limiting | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | AAttack | assembly, manufacturer evidence |
| engine | A Peak to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | ADecay | assembly |
| engine | A Peak to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | ASlew | assembly |
| engine | A Driver to coupling capacitor | 15000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-0715KL | 0603 | C114661 | unresolved | 1 | ASyncR | assembly |
| engine | A coupling capacitor to 6 | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | ASyncC | assembly |
| engine | A pin 10 to A virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Ain0 | assembly |
| engine | minusThird to A virtual ground | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | Ain1 | assembly |
| engine | A to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Afb | assembly |
| engine | A across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Acomp | assembly |
| engine | BCore VCC to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | BCoreVCC | assembly |
| engine | BCore N5 to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | BCoreN5 | assembly |
| engine | Temperature compensated VCO | Temperature compensated VCO | trim individually | +10…18 V, external −5 V | ALFA RPAR | AS3340AD | SOIC-16, 150 mil | C9900110722 | unresolved | 1 | BCore | assembly, brand |
| engine | B pin 1 to temperature trim | 24000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-0724KL | 0603 | C137760 | unresolved | 1 | BRz | assembly |
| engine | B pin 2 to N5 | 5760 Ω | 0.1% | 0.1 W, 75 V | YAGEO | RT0603BRD075K76L | 0603 | C861489 | unresolved | 1 | BRt | assembly |
| engine | B pin 14 to scale trim | 1500 Ω | 0.1% | 0.1 W, 75 V | YAGEO | RT0603BRD071K5L | 0603 | C705741 | unresolved | 1 | BRs | assembly |
| engine | B HF wiper to 15 | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | BHf | assembly |
| engine | B VCC to 13 | 1200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-071M2L | 0603 | C137774 | unresolved | 1 | BLin | assembly |
| engine | B 11 to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | BCt | assembly |
| engine | B FREQ to 15 | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | BFreq | assembly |
| engine | B TUNE to 15 | 2490000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-072M49L | 0603 | C482797 | unresolved | 1 | BTune | assembly |
| engine | B PITCH to 15 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | BPitch | assembly |
| engine | B +REF to 15 | 499000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499KL | 0603 | C131054 | unresolved | 1 | BBias | assembly |
| engine | B base wiper to 15 | 499000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499KL | 0603 | C131054 | unresolved | 1 | BBase | assembly |
| engine | B 13 to damping junction 13 | 470 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | BR13 | assembly |
| engine | B damping junction 13 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | BC13 | assembly |
| engine | B 15 to damping junction 15 | 470 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | BR15 | assembly |
| engine | B damping junction 15 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | BC15 | assembly |
| engine | B internal calibration Temp | 10000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-103E | 3 mm SMD trimmer | C719176 | unresolved | 1 | BTemp | assembly |
| engine | B internal calibration Scale | 500 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-501E | 3 mm SMD trimmer | C720649 | unresolved | 1 | BScale | assembly |
| engine | B internal calibration Track | 20000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-203E | 3 mm SMD trimmer | C720648 | unresolved | 1 | BTrack | assembly |
| engine | B internal calibration Zero | 10000 Ω trimmer | 25% | 0.15 W at 70 °C, 50 V max | Bourns | TC33X-2-103E | 3 mm SMD trimmer | C719176 | unresolved | 1 | BZero | assembly |
| engine | B RATIOB to 15 | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | BRatio | assembly |
| engine | B B-CV to 15 | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | BMod | assembly |
| engine | B fromA to linear pin 13 | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | BX | assembly |
| engine | notN26 to B attack diode | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | BLimit | assembly |
| engine | Steering and limiting | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | BAttack | assembly, manufacturer evidence |
| engine | B Peak to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | BDecay | assembly |
| engine | B Peak to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | BSlew | assembly |
| engine | B Driver to coupling capacitor | 15000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-0715KL | 0603 | C114661 | unresolved | 1 | BSyncR | assembly |
| engine | B coupling capacitor to 6 | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | BSyncC | assembly |
| engine | B pin 10 to B virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Bin0 | assembly |
| engine | minusThird to B virtual ground | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | Bin1 | assembly |
| engine | B to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Bfb | assembly |
| engine | B across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Bcomp | assembly |
| engine | BLEND to Balance virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Balancein0 | assembly |
| engine | -REF to Balance virtual ground | 200000 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07200KL | 0603 | C105574 | unresolved | 1 | Balancein1 | assembly |
| engine | Balance to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Balancefb | assembly |
| engine | Balance across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Balancecomp | assembly |
| engine | Balance to Opposite virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Oppositein0 | assembly |
| engine | Opposite to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Oppositefb | assembly |
| engine | Opposite across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | Oppositecomp | assembly |
| engine | Steering and limiting | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | FadeLDiode | assembly, manufacturer evidence |
| engine | FadeL to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | FadeLLoad | assembly |
| engine | A to cell1 current input | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | cell1In | assembly |
| engine | cell1 input to damping junction | 499 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | cell1R | assembly |
| engine | cell1 damping junction to GND | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | cell1C | assembly |
| engine | Steering and limiting | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | FadeRDiode | assembly, manufacturer evidence |
| engine | FadeR to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | FadeRLoad | assembly |
| engine | B to cell2 current input | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | cell2In | assembly |
| engine | cell2 input to damping junction | 499 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | cell2R | assembly |
| engine | cell2 damping junction to GND | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | cell2C | assembly |
| engine | PAIR feedback to PAIRBus | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | PAIRR | assembly |
| engine | PAIR across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | PAIRC | assembly |
| engine | CROSS to CrossLoss virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | CrossLossin0 | assembly |
| engine | -REF to CrossLoss virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | CrossLossin1 | assembly |
| engine | CrossLoss to virtual ground | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | CrossLossfb | assembly |
| engine | CrossLoss across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | CrossLosscomp | assembly |
| engine | A to cell3 current input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | cell3In | assembly |
| engine | cell3 input to damping junction | 499 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | cell3R | assembly |
| engine | cell3 damping junction to GND | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | cell3C | assembly |
| engine | fromA feedback to fromABus | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | fromAR | assembly |
| engine | fromA across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | fromAC | assembly |
| engine | B to cell4 current input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | cell4In | assembly |
| engine | cell4 input to damping junction | 499 Ω | 1% | 0.1 W, 75 V | YAGEO | RC0603FR-07499RL | 0603 | C137714 | unresolved | 1 | cell4R | assembly |
| engine | cell4 damping junction to GND | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | unresolved | 1 | cell4C | assembly |
| engine | fromB feedback to fromBBus | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | fromBR | assembly |
| engine | fromB across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | fromBC | assembly |
| engine | gain1 VCC to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | gain1VCC | assembly |
| engine | gain1 VEE to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | gain1VEE | assembly |
| engine | Four exponential current cells | Four exponential current cells | limits by parameter | ±4…18 V | Sound Semiconductor | SSI2164S-TU | 16-lead SOP, 150 mil | open | unresolved | 1 | gain1 | assembly, order_code |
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
| front | handsamp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp1VCC | assembly |
| front | handsamp1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp1VEE | assembly |
| front | amp sections | Quad low-current amplifier | limits by parameter | 2.7…40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 (PW) | C2873620 | unresolved | 1 | handsamp1 | assembly |
| front | handsamp2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp2VCC | assembly |
| front | handsamp2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp2VEE | assembly |
| front | amp sections | Quad low-current amplifier | limits by parameter | 2.7…40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 (PW) | C2873620 | unresolved | 1 | handsamp2 | assembly |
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

Proposed fitted total 273

- Separate finish · 2 × Jtung LS10125ZW D shaft knobs, verify insert and pointer
- Separate finish · 3 × Black jack nuts
- Separate finish · 4 × Red jack nuts
- Separate finish · 7 × Silver 6 × 9 × 0.5 mm washers
- Separate finish · 1 × Toggle nut sets
- Separate finish · 1 × Toggle washers
- Separate finish · 1 × 1.4 mm toggle spacers
- Separate mechanical · 1 × Grounded 3U panel, selected alternative only
- Separate mechanical · 4 × 12 mm M3 loose stack posts
- Separate mechanical · 8 × M3 stack fasteners
- Separate mechanical · 2 × Rack fasteners, two diagonal
- Separate lead · 1 × Keyed rack power ribbon
