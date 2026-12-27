## P040-A · proposed population

Physical hold. Hardware tests NOT RUN. One instrument, either front.

| Board | Role | Value | Tolerance | Rating | Manufacturer | MPN | Package | Code | Route | Qty | Instances | Open fields |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| engine | shrouded power | IDC2.54-01-05PZS | See limits, no nominal passive tolerance | 3 A family, key and exact drawing open | XUNPU | IDC2.54-01-05PZS | 2x5 shrouded header, 2.54 mm (THT) | C7501626 | unresolved | 1 | entry.bus | assembly, manufacturer evidence, key |
| engine | series protection | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 2 | entry.VCCD, entry.VEED | assembly |
| engine | PTC | 160mA 30V PTC | See limits, no nominal passive tolerance | 30 V, hold 120 mA at 50 C still air (mirror) | Littelfuse | 1206L016WR | 1206 | C151161 | unresolved | 2 | entry.VCCF, entry.VEEF | assembly, manufacturer evidence |
| engine | bulk | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | entry.VCCC, entry.VEEC | assembly |
| engine | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | bias.ic | assembly |
| engine | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | bias.ic.VCC, five.ic.output | assembly |
| engine | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | bias.noise | assembly |
| engine | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | bias.esr | assembly |
| engine | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | bias.reservoir | assembly |
| engine | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bias.input | assembly |
| engine | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bias.feedback | assembly |
| engine | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | bias.comp | assembly |
| engine | regulator filter | 100 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100RL | 0603 | C105588 | unresolved | 1 | five.filter | assembly |
| engine | logic | UA78L05ACDR | 4.75 to 5.25 V under rated conditions | 7 to 20 V in, 100 mA ceiling before thermal limits | Texas Instruments | UA78L05ACDR | SOIC-8 (D) | C87360 | unresolved | 1 | five.ic | assembly |
| engine | local bypass | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | five.ic.input | assembly |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | iIN.panel, iD-CV.panel | assembly, manufacturer evidence, model |
| front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iIN.load, iD-CV.load | assembly |
| front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iIN.series, iD-CV.series | assembly |
| front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 2 | iIN.clamp, iD-CV.clamp | assembly, pinout |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 3 | sDRIVE.panel, sTOP.panel, sBOTTOM.panel | assembly, lamp |
| front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 3 | sDRIVE.sense, sTOP.sense, sBOTTOM.sense | assembly |
| front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 3 | sDRIVE.reverse, sTOP.reverse, sBOTTOM.reverse | assembly, manufacturer evidence |
| front | centre click | 10k linear, centre click | 20% | 50 mW 20 V DC | Bourns | PTV09A-4225F-B103 | 9 mm potentiometer, rear mount, 25 mm flat shaft, centre click (THT) | C5440403 | unresolved | 1 | bOFFSET.panel | assembly |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | oCLIP.panel, oCUT.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 2 | oCLIP.limit, oCUT.limit | assembly |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 6 | bus1.plug, bus2.plug, bus3.plug, bus4.plug, bus5.plug, bus6.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 6 | bus1.socket, bus2.socket, bus3.socket, bus4.socket, bus5.socket, bus6.socket | assembly, manufacturer evidence |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.engine.amp.1 | assembly |
| engine | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 2 | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE | assembly |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.front.amp.1, pool.front.amp.2 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 4 | pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE | assembly |
| front | VCC to ground at front arrival | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | railVCC | source reviewed |
| front | VEE to ground at front arrival | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | railVEE | source reviewed |
| engine | VCC to regulator input, parallel with five.filter | 100 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100RL | 0603 | C105588 | standard | 1 | feedParallel | source reviewed |
| engine | 5V regulator output to preload midpoint | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | standard | 1 | bleedHigh | source reviewed |
| engine | preload midpoint to ground | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | standard | 1 | bleedLow | source reviewed |
| engine | -REF to ec minus, series 1/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ecR0_0 | source reviewed |
| engine | -REF to ec minus, series 2/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ecR0_1 | source reviewed |
| engine | -REF to ec minus, series 3/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ecR0_2 | source reviewed |
| engine | -REF to ec minus, series 4/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ecR0_3 | source reviewed |
| engine | -REF to ec minus, series 5/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ecR0_4 | source reviewed |
| engine | D-CV to ec minus, series 1/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ecR1_0 | source reviewed |
| engine | D-CV to ec minus, series 2/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ecR1_1 | source reviewed |
| engine | D-CV to ec minus, series 3/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ecR1_2 | source reviewed |
| engine | D-CV to ec minus, series 4/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ecR1_3 | source reviewed |
| engine | D-CV to ec minus, series 5/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ecR1_4 | source reviewed |
| engine | DRIVE to ec minus, series 1/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ecR2_0 | source reviewed |
| engine | DRIVE to ec minus, series 2/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ecR2_1 | source reviewed |
| engine | DRIVE to ec minus, series 3/5 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ecR2_2 | source reviewed |
| engine | DRIVE to ec minus, series 4/5 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ecR2_3 | source reviewed |
| engine | DRIVE to ec minus, series 5/5 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | ecR2_4 | source reviewed |
| engine | ec to ec minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ecR3_0 | source reviewed |
| engine | IN to minusGain cell input series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | minusGainIn0 | source reviewed |
| engine | minusGain current input to stability junction | 499 Ω | 1% | 75 V, 0.1 W | YAGEO | RC0603FR-07499RL | 0603 | C137714 | standard | 1 | minusGainStop | source reviewed |
| engine | minusGain stability junction to ground | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | standard | 1 | minusGainStab | source reviewed |
| engine | minusGain to minus, conversion | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | minusGainFB | source reviewed |
| engine | minusGain to minus, compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | standard | 1 | minusGainHF | source reviewed |
| engine | OFFSET to negOffset minus, series 1/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negOffsetR0_0 | source reviewed |
| engine | OFFSET to negOffset minus, series 2/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negOffsetR0_1 | source reviewed |
| engine | OFFSET to negOffset minus, series 3/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negOffsetR0_2 | source reviewed |
| engine | OFFSET to negOffset minus, series 4/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negOffsetR0_3 | source reviewed |
| engine | OFFSET to negOffset minus, series 5/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negOffsetR0_4 | source reviewed |
| engine | negOffset to negOffset minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negOffsetR1_0 | source reviewed |
| engine | minusGain to driven minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | drivenR0_0 | source reviewed |
| engine | negOffset to driven minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | drivenR1_0 | source reviewed |
| engine | driven to driven minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | drivenR2_0 | source reviewed |
| engine | TOP to ceiling tap, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ceilingD0_0 | source reviewed |
| engine | +REF to ceiling tap, series 1/4 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ceilingD1_0 | source reviewed |
| engine | +REF to ceiling tap, series 2/4 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ceilingD1_1 | source reviewed |
| engine | +REF to ceiling tap, series 3/4 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ceilingD1_2 | source reviewed |
| engine | +REF to ceiling tap, series 4/4 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ceilingD1_3 | source reviewed |
| engine | BOTTOM to mag tap, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | magD0_0 | source reviewed |
| engine | +REF to mag tap, series 1/4 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | magD1_0 | source reviewed |
| engine | +REF to mag tap, series 2/4 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | magD1_1 | source reviewed |
| engine | +REF to mag tap, series 3/4 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | magD1_2 | source reviewed |
| engine | +REF to mag tap, series 4/4 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | magD1_3 | source reviewed |
| engine | mag to floor minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | floorR0_0 | source reviewed |
| engine | floor to floor minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | floorR1_0 | source reviewed |
| front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | standard | 1 | tLINK | manufacturer evidence, contacts |
| front | ground to LINK throw 1 | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | standard | 1 | linkThrow1 | source reviewed |
| front | 5V to LINK throw 3 | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | standard | 1 | linkThrow3 | source reviewed |
| engine | LINK common to ground at receiver | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | linkRest | source reviewed |
| engine | LINK common to tied Schmitt inputs | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | standard | 1 | linkLimit | source reviewed |
| engine | ceiling to mirror minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | mirrorR0_0 | source reviewed |
| engine | mirror to mirror minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | mirrorR1_0 | source reviewed |
| engine | floor to switch source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | standard | 1 | floorLimit | source reviewed |
| engine | mirror to switch source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | standard | 1 | mirrorLimit | source reviewed |
| engine | chosen to ground during switching | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | standard | 1 | chosenRest | source reviewed |
| engine | hard to switch source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | standard | 1 | hardLimit | source reviewed |
| engine | makeup to switch source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | standard | 1 | makeupLimit | source reviewed |
| engine | post to ground during switching | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | standard | 1 | postRest | source reviewed |
| engine | BOTTOM to makeEC minus, series 1/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | makeECR0_0 | source reviewed |
| engine | BOTTOM to makeEC minus, series 2/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | makeECR0_1 | source reviewed |
| engine | BOTTOM to makeEC minus, series 3/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | makeECR0_2 | source reviewed |
| engine | BOTTOM to makeEC minus, series 4/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | makeECR0_3 | source reviewed |
| engine | BOTTOM to makeEC minus, series 5/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | makeECR0_4 | source reviewed |
| engine | makeEC to makeEC minus, series 1/1 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | makeECR1_0 | source reviewed |
| engine | hard to negativemakeup cell input series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | negativemakeupIn0 | source reviewed |
| engine | negativemakeup current input to stability junction | 499 Ω | 1% | 75 V, 0.1 W | YAGEO | RC0603FR-07499RL | 0603 | C137714 | standard | 1 | negativemakeupStop | source reviewed |
| engine | negativemakeup stability junction to ground | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | standard | 1 | negativemakeupStab | source reviewed |
| engine | negativemakeup to minus, conversion | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | negativemakeupFB | source reviewed |
| engine | negativemakeup to minus, compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | standard | 1 | negativemakeupHF | source reviewed |
| engine | negativemakeup to makeup minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | makeupR0_0 | source reviewed |
| engine | makeup to makeup minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | makeupR1_0 | source reviewed |
| engine | driven to softInv minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | softInvR0_0 | source reviewed |
| engine | softInv to softInv minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | softInvR1_0 | source reviewed |
| engine | opposed feedback pair | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | standard | 1 | soft1 | manufacturer evidence |
| engine | opposed feedback pair | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | standard | 1 | soft2 | manufacturer evidence |
| engine | softSense to softInv minus | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | softR | source reviewed |
| engine | softInv to soft minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | softR0_0 | source reviewed |
| engine | soft to soft minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | softR1_0 | source reviewed |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | standard | 1 | kKNEE | source reviewed |
| engine | active and standby paths | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | standard | 1 | min0Pair | manufacturer evidence |
| engine | min bus to min0 sense | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | standard | 1 | min0FB | source reviewed |
| engine | min0 drive to sense | 47 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN470 | 0603 | C105622 | standard | 1 | min0Comp | source reviewed |
| engine | active and standby paths | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | standard | 1 | min1Pair | manufacturer evidence |
| engine | min bus to min1 sense | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | standard | 1 | min1FB | source reviewed |
| engine | min1 drive to sense | 47 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN470 | 0603 | C105622 | standard | 1 | min1Comp | source reviewed |
| engine | min bus to VCC | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | standard | 1 | minPull | source reviewed |
| engine | active and standby paths | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | standard | 1 | max0Pair | manufacturer evidence |
| engine | max bus to max0 sense | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | standard | 1 | max0FB | source reviewed |
| engine | max0 drive to sense | 47 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN470 | 0603 | C105622 | standard | 1 | max0Comp | source reviewed |
| engine | active and standby paths | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | standard | 1 | max1Pair | manufacturer evidence |
| engine | max bus to max1 sense | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | standard | 1 | max1FB | source reviewed |
| engine | max1 drive to sense | 47 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN470 | 0603 | C105622 | standard | 1 | max1Comp | source reviewed |
| engine | max bus to VEE | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | standard | 1 | maxPull | source reviewed |
| engine | driven to CUT plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | CUTR0 | source reviewed |
| engine | ground to CUT plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | CUTR1 | source reviewed |
| engine | hard to CUT minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | CUTR2 | source reviewed |
| engine | CUT to CUT minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | CUTR3 | source reviewed |
| front | front_amp1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | front_amp1VCC | source reviewed |
| front | front_amp1 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | front_amp1VEE | source reviewed |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | front_amp1 | source reviewed |
| engine | engine_amp1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp1VCC | source reviewed |
| engine | engine_amp1 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp1VEE | source reviewed |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | engine_amp1 | source reviewed |
| engine | engine_amp2 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp2VCC | source reviewed |
| engine | engine_amp2 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp2VEE | source reviewed |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | engine_amp2 | source reviewed |
| engine | engine_amp3 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp3VCC | source reviewed |
| engine | engine_amp3 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp3VEE | source reviewed |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | engine_amp3 | source reviewed |
| engine | engine_amp4 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp4VCC | source reviewed |
| engine | engine_amp4 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp4VEE | source reviewed |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | engine_amp4 | source reviewed |
| engine | engine_amp5 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp5VCC | source reviewed |
| engine | engine_amp5 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp5VEE | source reviewed |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | engine_amp5 | source reviewed |
| engine | engine_cell1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_cell1VCC | source reviewed |
| engine | engine_cell1 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_cell1VEE | source reviewed |
| engine | cell | four exponential current cells | −33 mV/dB nominal, 0.07 dB matching typical at unity | ±4 to ±18 V | Sound Semiconductor | SSI2164S-TU | 16-lead SOP, 150 mil | 4101 9303 | global | 1 | engine_cell1 | tube qualification |
| engine | engine_nand1 5V local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_nand15V | source reviewed |
| engine | nand | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | standard | 1 | engine_nand1 | source reviewed |
| engine | engine_mux1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_mux1VCC | source reviewed |
| engine | engine_mux1 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_mux1VEE | source reviewed |
| engine | mux | quad normally open switch | leakage max 20 pA off at 25 °C, ±15 V | ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | standard | 1 | engine_mux1 | source reviewed |
| engine | engine_clamp1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_clamp1VCC | source reviewed |
| engine | engine_clamp1 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_clamp1VEE | source reviewed |
| engine | clamp | quad RRIO | 1.8 mV offset allowance | 2.7–40 V total | Texas Instruments | OPA4991IPWR | TSSOP-14 (PW) | C2873620 | standard | 1 | engine_clamp1 | source reviewed |

Proposed fitted total 190

- Separate finish · 2 × Jtung LS10125ZW knob
- Separate finish · 2 × Black M6 fine nut
- Separate finish · 2 × Red M6 fine nut
- Separate finish · 4 × SUS304 jack washer 6 × 9 × 0.5 mm
- Separate finish · 1 × Lever nut
- Separate finish · 1 × Lever washer
- Separate finish · 1 × 1.4 mm lever spacer
- Separate mechanical · 1 × Grounded 1.5 mm black aluminium panel
- Separate mechanical · 2 × M3 rack fasteners
- Separate mechanical · 4 × 12 mm insulating threaded standoffs, verify mated gap
- Separate mechanical · 8 × M3 × 6 board screws, two per spacer
- Separate lead · 1 × Keyed 10-to-16 power ribbon
