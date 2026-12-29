## P039-A · proposed population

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
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | iIN.panel, iS-CV.panel | assembly, manufacturer evidence, model |
| front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 2 | iIN.load, iS-CV.load | assembly |
| front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 2 | iIN.series, iS-CV.series | assembly |
| front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 2 | iIN.clamp, iS-CV.clamp | assembly, pinout |
| front | centre click | 10k linear, centre click | 20% | 50 mW 20 V DC | Bourns | PTV09A-4225F-B103 | 9 mm potentiometer, rear mount, 25 mm flat shaft, centre click (THT) | C5440403 | unresolved | 1 | bBIAS.panel | assembly |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | sSTEP.panel | assembly, lamp |
| front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | sSTEP.sense | assembly |
| front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | sSTEP.reverse | assembly, manufacturer evidence |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 3 | oSTAIR.panel, oERROR.panel, oMIX.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 3 | oSTAIR.limit, oERROR.limit, oMIX.limit | assembly |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 5 | bus1.plug, bus2.plug, bus3.plug, bus4.plug, bus5.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 5 | bus1.socket, bus2.socket, bus3.socket, bus4.socket, bus5.socket | assembly, manufacturer evidence |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.engine.amp.1 | assembly |
| engine | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 2 | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE | assembly |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.front.amp.1, pool.front.amp.2 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 4 | pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE | assembly |
| front | VCC to ground at front arrival | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | railVCC | source reviewed |
| front | VEE to ground at front arrival | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | railVEE | source reviewed |
| engine | VCC to regulator input, parallel with five.filter | 100 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100RL | 0603 | C105588 | standard | 1 | feedParallel | source reviewed |
| engine | 5V regulator output to preload midpoint | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | standard | 1 | bleedHigh | source reviewed |
| engine | preload midpoint to ground | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | standard | 1 | bleedLow | source reviewed |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | standard | 1 | kDRIVE | source reviewed |
| engine | DRIVE to negX minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negXR0_0 | source reviewed |
| engine | BIAS to negX minus, series 1/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negXR1_0 | source reviewed |
| engine | BIAS to negX minus, series 2/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negXR1_1 | source reviewed |
| engine | BIAS to negX minus, series 3/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negXR1_2 | source reviewed |
| engine | BIAS to negX minus, series 4/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negXR1_3 | source reviewed |
| engine | BIAS to negX minus, series 5/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negXR1_4 | source reviewed |
| engine | negX to negX minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negXR2_0 | source reviewed |
| engine | negX to X minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | XR0_0 | source reviewed |
| engine | X to X minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | XR1_0 | source reviewed |
| engine | STEP to negSpan minus, series 1/3 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | negSpanR0_0 | source reviewed |
| engine | STEP to negSpan minus, series 2/3 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | negSpanR0_1 | source reviewed |
| engine | STEP to negSpan minus, series 3/3 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | standard | 1 | negSpanR0_2 | source reviewed |
| engine | S-CV to negSpan minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negSpanR1_0 | source reviewed |
| engine | negSpan to negSpan minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | negSpanR2_0 | source reviewed |
| engine | negSpan to V minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | VR0_0 | source reviewed |
| engine | -REF to V minus, series 1/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | VR1_0 | source reviewed |
| engine | -REF to V minus, series 2/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | VR1_1 | source reviewed |
| engine | -REF to V minus, series 3/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | VR1_2 | source reviewed |
| engine | -REF to V minus, series 4/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | VR1_3 | source reviewed |
| engine | -REF to V minus, series 5/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | VR1_4 | source reviewed |
| engine | V to V minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | VR2_0 | source reviewed |
| engine | V to negV minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negVR0_0 | source reviewed |
| engine | negV to negV minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negVR1_0 | source reviewed |
| engine | V to third tap, series 1/2 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | thirdD0_0 | source reviewed |
| engine | V to third tap, series 2/2 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | thirdD0_1 | source reviewed |
| engine | ground to third tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | thirdD1_0 | source reviewed |
| engine | negV to negThird tap, series 1/2 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negThirdD0_0 | source reviewed |
| engine | negV to negThird tap, series 2/2 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negThirdD0_1 | source reviewed |
| engine | ground to negThird tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negThirdD1_0 | source reviewed |
| engine | X to offsetX tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | offsetXD0_0 | source reviewed |
| engine | +REF to offsetX tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | offsetXD1_0 | source reviewed |
| engine | negV to offsetnegV tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | offsetnegVD0_0 | source reviewed |
| engine | +REF to offsetnegV tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | offsetnegVD1_0 | source reviewed |
| engine | negThird to offsetnegThird tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | offsetnegThirdD0_0 | source reviewed |
| engine | +REF to offsetnegThird tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | offsetnegThirdD1_0 | source reviewed |
| engine | third to offsetthird tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | offsetthirdD0_0 | source reviewed |
| engine | +REF to offsetthird tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | offsetthirdD1_0 | source reviewed |
| engine | V to offsetV tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | offsetVD0_0 | source reviewed |
| engine | +REF to offsetV tap, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | offsetVD1_0 | source reviewed |
| engine | T0 to logic +5 V | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | standard | 1 | pull0 | source reviewed |
| engine | T1 to logic +5 V | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | standard | 1 | pull1 | source reviewed |
| engine | T2 to logic +5 V | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | standard | 1 | pull2 | source reviewed |
| engine | T3 to logic +5 V | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | standard | 1 | pull3 | source reviewed |
| engine | Q0 to linear minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | linearR0_0 | source reviewed |
| engine | Q1 to linear minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | linearR1_0 | source reviewed |
| engine | Q2 to linear minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | linearR2_0 | source reviewed |
| engine | Q3 to linear minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | linearR3_0 | source reviewed |
| engine | -REF to linear minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | linearR4_0 | source reviewed |
| engine | linear to linear minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | linearR5_0 | source reviewed |
| engine | -REF second branch to linear minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | linearBias | source reviewed |
| engine | Q0 extra outer weight to folded minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | foldedQ0a | source reviewed |
| engine | Q0 extra outer weight to folded minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | foldedQ0b | source reviewed |
| engine | Q1 to negativeQ1 minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negativeQ1R0_0 | source reviewed |
| engine | negativeQ1 to negativeQ1 minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negativeQ1R1_0 | source reviewed |
| engine | Q2 to negativeQ2 minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negativeQ2R0_0 | source reviewed |
| engine | negativeQ2 to negativeQ2 minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | negativeQ2R1_0 | source reviewed |
| engine | Q3 extra outer weight to folded minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | foldedQ3a | source reviewed |
| engine | Q3 extra outer weight to folded minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | foldedQ3b | source reviewed |
| engine | Q0 to folded minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | foldedR0_0 | source reviewed |
| engine | negativeQ1 to folded minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | foldedR1_0 | source reviewed |
| engine | negativeQ2 to folded minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | foldedR2_0 | source reviewed |
| engine | Q3 to folded minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | foldedR3_0 | source reviewed |
| engine | -REF to folded minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | foldedR4_0 | source reviewed |
| engine | folded to folded minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | foldedR5_0 | source reviewed |
| engine | -REF second branch to folded minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | foldedBias | source reviewed |
| front | linear to throw 1 | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | standard | 1 | tCODEProtect0 | source reviewed |
| front | folded to throw 3 | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | standard | 1 | tCODEProtect1 | source reviewed |
| front | two-state toggle | ON-ON | See limits, no nominal passive tolerance | 3 A at 28 V DC resistive, low current open | Dailywell | 2MS1T1B1M2QES-5 | miniature toggle, SPDT ON-ON, 10-48 bushing (THT) | C908280 | standard | 1 | tCODE | manufacturer evidence, contacts |
| front | CODE common to ground in break | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | standard | 1 | tCODERest | source reviewed |
| engine | IN to ERROR plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ERRORR0 | source reviewed |
| engine | ground to ERROR plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ERRORR1 | source reviewed |
| engine | CODE to ERROR minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ERRORR2 | source reviewed |
| engine | ERROR to ERROR minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ERRORR3 | source reviewed |
| front | sBLEND E to ground | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | standard | 1 | sBLENDLamp | source reviewed |
| front | reverse lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | standard | 1 | sBLENDReverse | manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | standard | 1 | sBLEND | lamp |
| front | front_amp1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | front_amp1VCC | source reviewed |
| front | front_amp1 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | front_amp1VEE | source reviewed |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | front_amp1 | source reviewed |
| front | front_amp2 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | front_amp2VCC | source reviewed |
| front | front_amp2 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | front_amp2VEE | source reviewed |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | front_amp2 | source reviewed |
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
| engine | engine_amp6 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp6VCC | source reviewed |
| engine | engine_amp6 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_amp6VEE | source reviewed |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | engine_amp6 | source reviewed |
| engine | engine_cmp1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_cmp1VCC | source reviewed |
| engine | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | standard | 1 | engine_cmp1 | source reviewed |
| engine | engine_cmp2 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_cmp2VCC | source reviewed |
| engine | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | standard | 1 | engine_cmp2 | source reviewed |
| engine | engine_nand1 5V local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_nand15V | source reviewed |
| engine | nand | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | standard | 1 | engine_nand1 | source reviewed |

Proposed fitted total 168

- Separate finish · 2 × Jtung LS10125ZW knob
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
