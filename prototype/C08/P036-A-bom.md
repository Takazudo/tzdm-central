## P036-A · proposed population

Physical hold. Hardware tests NOT RUN. One instrument, either front.

| Board | Role | Value | Tolerance | Rating | Manufacturer | MPN | Package | Code | Route | Qty | Instances | Open fields |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| engine | shrouded power | IDC2.54-01-05PZS | See limits, no nominal passive tolerance | 3 A family, key and exact drawing open | XUNPU | IDC2.54-01-05PZS | 2x5 shrouded header, 2.54 mm (THT) | C7501626 | unresolved | 1 | entry.bus | assembly, manufacturer evidence, key |
| engine | series protection | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 2 | entry.VCCD, entry.VEED | assembly |
| engine | PTC | 160mA 30V PTC | See limits, no nominal passive tolerance | 30 V, hold 120 mA at 50 C still air (mirror) | Littelfuse | 1206L016WR | 1206 | C151161 | unresolved | 2 | entry.VCCF, entry.VEEF | assembly, manufacturer evidence |
| engine | bulk | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | entry.VCCC, entry.VEEC | assembly |
| engine | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | bias.ic | assembly |
| engine | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | bias.ic.VCC | assembly |
| engine | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | bias.noise | assembly |
| engine | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | bias.esr | assembly |
| engine | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | bias.reservoir | assembly |
| engine | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bias.input | assembly |
| engine | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | bias.feedback | assembly |
| engine | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | bias.comp | assembly |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | iIN.panel, iD-CV.panel | assembly, manufacturer evidence, model |
| front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iIN.load, iD-CV.load | assembly |
| front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iIN.series, iD-CV.series | assembly |
| front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 2 | iIN.clamp, iD-CV.clamp | assembly, pinout |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | kDRIVE.panel | assembly |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | oEVEN.panel, oODD.panel, oOUT.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 3 | oEVEN.limit, oODD.limit, oOUT.limit | assembly |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 6 | bus1.plug, bus2.plug, bus3.plug, bus4.plug, bus5.plug, bus6.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 6 | bus1.socket, bus2.socket, bus3.socket, bus4.socket, bus5.socket, bus6.socket | assembly, manufacturer evidence |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.engine.amp.1 | assembly |
| engine | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 2 | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE | assembly |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.front.amp.1, pool.front.amp.2 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 4 | pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE | assembly |
| front | VCC to ground at front arrival | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | railVCC | source reviewed |
| front | VEE to ground at front arrival | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | railVEE | source reviewed |
| engine | -REF to halfRef tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | halfRefD0_0 | source reviewed |
| engine | ground to halfRef tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | halfRefD1_0 | source reviewed |
| front | ground to throw 1 | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | standard | 1 | tMATCHProtect0 | source reviewed |
| front | correction to throw 3 | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | standard | 1 | tMATCHProtect1 | source reviewed |
| front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | standard | 1 | tMATCH | manufacturer evidence, contacts |
| front | MATCH common to ground in break | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | standard | 1 | tMATCHRest | source reviewed |
| engine | S to slow node 0 | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | standard | 1 | meanR0 | source reviewed |
| engine | slow node 0 to ground | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | standard | 1 | meanC0 | source reviewed |
| engine | avg0 to slow node 1 | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | standard | 1 | meanR1 | source reviewed |
| engine | slow node 1 to ground | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | standard | 1 | meanC1 | source reviewed |
| engine | avg1 to correction minus, series 1/1 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | correctionR0_0 | source reviewed |
| engine | -REF to correction minus, series 1/2 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | correctionR1_0 | source reviewed |
| engine | -REF to correction minus, series 2/2 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | correctionR1_1 | source reviewed |
| engine | correction to correction minus, series 1/2 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | correctionR2_0 | source reviewed |
| engine | correction to correction minus, series 2/2 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | correctionR2_1 | source reviewed |
| engine | halfRef to EC minus, series 1/2 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECR0_0 | source reviewed |
| engine | halfRef to EC minus, series 2/2 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECR0_1 | source reviewed |
| engine | DRIVE to EC minus, series 1/2 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECR1_0 | source reviewed |
| engine | DRIVE to EC minus, series 2/2 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECR1_1 | source reviewed |
| engine | D-CV to EC minus, series 1/4 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECR2_0 | source reviewed |
| engine | D-CV to EC minus, series 2/4 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECR2_1 | source reviewed |
| engine | D-CV to EC minus, series 3/4 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECR2_2 | source reviewed |
| engine | D-CV to EC minus, series 4/4 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECR2_3 | source reviewed |
| engine | MATCH to EC minus, series 1/2 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECR3_0 | source reviewed |
| engine | MATCH to EC minus, series 2/2 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECR3_1 | source reviewed |
| engine | EC to EC minus, series 1/1 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | ECR4_0 | source reviewed |
| engine | IN to negativex cell input series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | negativexIn0 | source reviewed |
| engine | negativex current input to stability junction | 499 Ω | 1% | 75 V, 0.1 W | YAGEO | RC0603FR-07499RL | 0603 | C137714 | standard | 1 | negativexStop | source reviewed |
| engine | negativex stability junction to ground | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | standard | 1 | negativexStab | source reviewed |
| engine | negativex to minus, conversion | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | negativexFB | source reviewed |
| engine | negativex to minus, compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | standard | 1 | negativexHF | source reviewed |
| engine | negativex to x minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | xR0_0 | source reviewed |
| engine | x to x minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | xR1_0 | source reviewed |
| engine | negativex to cancel tap, series 1/3 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | cancelD0_0 | source reviewed |
| engine | negativex to cancel tap, series 2/3 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | cancelD0_1 | source reviewed |
| engine | negativex to cancel tap, series 3/3 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | cancelD0_2 | source reviewed |
| engine | ground to cancel tap, series 1/2 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | cancelD1_0 | source reviewed |
| engine | ground to cancel tap, series 2/2 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | cancelD1_1 | source reviewed |
| engine | S to E minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ER0_0 | source reviewed |
| engine | -REF to E minus, series 1/4 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ER1_0 | source reviewed |
| engine | -REF to E minus, series 2/4 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ER1_1 | source reviewed |
| engine | -REF to E minus, series 3/4 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ER1_2 | source reviewed |
| engine | -REF to E minus, series 4/4 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ER1_3 | source reviewed |
| engine | E to E minus, series 1/2 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ER2_0 | source reviewed |
| engine | E to E minus, series 2/2 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ER2_1 | source reviewed |
| engine | C to O minus, series 1/1 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | OR0_0 | source reviewed |
| engine | O to O minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | OR1_0 | source reviewed |
| front | sROOT E to ground | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | standard | 1 | sROOTLamp | source reviewed |
| front | reverse lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | standard | 1 | sROOTReverse | manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | standard | 1 | sROOT | lamp |
| front | sH2 E to ground | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | standard | 1 | sH2Lamp | source reviewed |
| front | reverse lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | standard | 1 | sH2Reverse | manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | standard | 1 | sH2 | lamp |
| front | sH3 E to ground | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | standard | 1 | sH3Lamp | source reviewed |
| front | reverse lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | standard | 1 | sH3Reverse | manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | standard | 1 | sH3 | lamp |
| engine | ROOT to negativeMix minus, series 1/2 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | negativeMixR0_0 | source reviewed |
| engine | ROOT to negativeMix minus, series 2/2 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | negativeMixR0_1 | source reviewed |
| engine | H2 to negativeMix minus, series 1/2 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | negativeMixR1_0 | source reviewed |
| engine | H2 to negativeMix minus, series 2/2 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | negativeMixR1_1 | source reviewed |
| engine | H3 to negativeMix minus, series 1/2 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | negativeMixR2_0 | source reviewed |
| engine | H3 to negativeMix minus, series 2/2 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | negativeMixR2_1 | source reviewed |
| engine | negativeMix to negativeMix minus, series 1/1 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | negativeMixR3_0 | source reviewed |
| engine | negativeMix to OUT minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | OUTR0_0 | source reviewed |
| engine | OUT to OUT minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | OUTR1_0 | source reviewed |
| engine | engine_amp1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp1VCC | source reviewed |
| engine | engine_amp1 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp1VEE | source reviewed |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | engine_amp1 | source reviewed |
| engine | engine_amp2 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp2VCC | source reviewed |
| engine | engine_amp2 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp2VEE | source reviewed |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | engine_amp2 | source reviewed |
| engine | engine_amp3 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp3VCC | source reviewed |
| engine | engine_amp3 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp3VEE | source reviewed |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | engine_amp3 | source reviewed |
| front | front_amp1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | front_amp1VCC | source reviewed |
| front | front_amp1 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | front_amp1VEE | source reviewed |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | front_amp1 | source reviewed |
| front | front_amp2 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | front_amp2VCC | source reviewed |
| front | front_amp2 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | front_amp2VEE | source reviewed |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | front_amp2 | source reviewed |
| engine | engine_cell1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_cell1VCC | source reviewed |
| engine | engine_cell1 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_cell1VEE | source reviewed |
| engine | cell | four exponential current cells | −33 mV/dB nominal, 0.07 dB matching typical at unity | ±4 to ±18 V | Sound Semiconductor | SSI2164S-TU | 16-lead SOP, 150 mil | 4101 9303 | global | 1 | engine_cell1 | tube qualification |
| engine | engine_multiply1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_multiply1VCC | source reviewed |
| engine | engine_multiply1 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_multiply1VEE | source reviewed |
| engine | multiply | four quadrant product, 10 V scale | 2% of full scale at rated conditions, ±15 V | ±8 to ±18 V operating | Analog Devices | AD633ARZ | 8-SOIC | 505-AD633ARZ-ND | global | 1 | engine_multiply1 | error |
| engine | engine_multiply2 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_multiply2VCC | source reviewed |
| engine | engine_multiply2 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_multiply2VEE | source reviewed |
| engine | multiply | four quadrant product, 10 V scale | 2% of full scale at rated conditions, ±15 V | ±8 to ±18 V operating | Analog Devices | AD633ARZ | 8-SOIC | 505-AD633ARZ-ND | global | 1 | engine_multiply2 | error |

Proposed fitted total 142

- Separate finish · 1 × Jtung LS10125ZW knob
- Separate finish · 2 × Black M6 fine nut
- Separate finish · 3 × Red M6 fine nut
- Separate finish · 5 × SUS304 jack washer 6 × 9 × 0.5 mm
- Separate finish · 1 × Lever nut
- Separate finish · 1 × Lever washer
- Separate finish · 1 × 1.4 mm lever spacer
- Separate mechanical · 1 × Grounded 1.5 mm black aluminium panel
- Separate mechanical · 2 × M3 rack fasteners
- Separate mechanical · 4 × 12 mm insulating threaded standoffs, verify mated gap
- Separate mechanical · 8 × M3 × 6 board screws, two per spacer
- Separate lead · 1 × Keyed 10-to-16 power ribbon
