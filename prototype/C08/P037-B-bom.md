## P037-B · proposed population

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
| front | threshold upper | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | trigger.top | assembly |
| front | threshold lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | trigger.foot | assembly |
| front | threshold filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | trigger.filter | assembly |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 4 | iIN.panel, iLOCK.panel, iL-CV.panel, iH-CV.panel | assembly, manufacturer evidence, model |
| front | input load | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 3 | iIN.load, iL-CV.load, iH-CV.load | assembly |
| front | input limit | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 3 | iIN.series, iL-CV.series, iH-CV.series | assembly |
| front | low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 3 | iIN.clamp, iL-CV.clamp, iH-CV.clamp | assembly, pinout |
| front | centre click | 10k linear, centre click | 20% | 50 mW 20 V DC | Bourns | PTV09A-4225F-B103 | 9 mm potentiometer, rear mount, 25 mm flat shaft, centre click (THT) | C5440403 | unresolved | 1 | bSHIFT.panel | assembly |
| front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | iLOCK.load | assembly |
| front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | iLOCK.series | assembly |
| front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iLOCK.clamp | assembly, suffix |
| front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | iLOCK.hyst | assembly |
| front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | iLOCK.pull | assembly |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 2 | sLOW.panel, sHIGH.panel | assembly, lamp |
| front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 2 | sLOW.sense, sHIGH.sense | assembly |
| front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 2 | sLOW.reverse, sHIGH.reverse | assembly, manufacturer evidence |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | oBAND.panel, oREST.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 2 | oBAND.limit, oREST.limit | assembly |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 6 | bus1.plug, bus2.plug, bus3.plug, bus4.plug, bus5.plug, bus6.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 6 | bus1.socket, bus2.socket, bus3.socket, bus4.socket, bus5.socket, bus6.socket | assembly, manufacturer evidence |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.engine.amp.1 | assembly |
| engine | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 2 | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE | assembly |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.front.amp.1, pool.front.amp.2 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 5 | pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE, pool.front.cmp.1.VCC | assembly |
| front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.front.cmp.1 | assembly |
| front | VCC to ground at front arrival | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | railVCC | source reviewed |
| front | VEE to ground at front arrival | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | railVEE | source reviewed |
| engine | VCC to regulator input, parallel with five.filter | 100 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100RL | 0603 | C105588 | standard | 1 | feedParallel | source reviewed |
| engine | 5V regulator output to preload midpoint | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | standard | 1 | bleedHigh | source reviewed |
| engine | preload midpoint to ground | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | standard | 1 | bleedLow | source reviewed |
| engine | LOW to sumL minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | sumLR0_0 | source reviewed |
| engine | L-CV to sumL minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | sumLR1_0 | source reviewed |
| engine | sumL to sumL minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | sumLR2_0 | source reviewed |
| engine | sumL to switch source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | standard | 1 | feedL | source reviewed |
| engine | L drain to ground, parallel storage | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | standard | 1 | holdL1 | source reviewed |
| engine | L drain to ground, parallel storage | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | standard | 1 | holdL2 | source reviewed |
| engine | heldL to posL minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | posLR0_0 | source reviewed |
| engine | posL to posL minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | posLR1_0 | source reviewed |
| engine | posL to ECL minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECLR0_0 | source reviewed |
| engine | SHIFT to ECL minus, series 1/1 | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | standard | 1 | ECLR1_0 | source reviewed |
| engine | -REF to ECL minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECLR2_0 | source reviewed |
| engine | neg5 to ECL minus, series 1/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECLR3_0 | source reviewed |
| engine | neg5 to ECL minus, series 2/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECLR3_1 | source reviewed |
| engine | neg5 to ECL minus, series 3/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECLR3_2 | source reviewed |
| engine | neg5 to ECL minus, series 4/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECLR3_3 | source reviewed |
| engine | neg5 to ECL minus, series 5/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECLR3_4 | source reviewed |
| engine | ECL to ECL minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ECLR4_0 | source reviewed |
| engine | HIGH to sumH minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | sumHR0_0 | source reviewed |
| engine | H-CV to sumH minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | sumHR1_0 | source reviewed |
| engine | sumH to sumH minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | sumHR2_0 | source reviewed |
| engine | sumH to switch source | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | standard | 1 | feedH | source reviewed |
| engine | H drain to ground, parallel storage | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | standard | 1 | holdH1 | source reviewed |
| engine | H drain to ground, parallel storage | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | standard | 1 | holdH2 | source reviewed |
| engine | heldH to posH minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | posHR0_0 | source reviewed |
| engine | posH to posH minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | posHR1_0 | source reviewed |
| engine | posH to ECH minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECHR0_0 | source reviewed |
| engine | SHIFT to ECH minus, series 1/1 | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | standard | 1 | ECHR1_0 | source reviewed |
| engine | -REF to ECH minus, series 1/1 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECHR2_0 | source reviewed |
| engine | neg5 to ECH minus, series 1/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECHR3_0 | source reviewed |
| engine | neg5 to ECH minus, series 2/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECHR3_1 | source reviewed |
| engine | neg5 to ECH minus, series 3/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECHR3_2 | source reviewed |
| engine | neg5 to ECH minus, series 4/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECHR3_3 | source reviewed |
| engine | neg5 to ECH minus, series 5/5 | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | ECHR3_4 | source reviewed |
| engine | ECH to ECH minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | ECHR4_0 | source reviewed |
| engine | IN to H1 plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H1R0 | source reviewed |
| engine | ground to H1 plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H1R1 | source reviewed |
| engine | L1 to H1 minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H1R2 | source reviewed |
| engine | H1 to H1 minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H1R3 | source reviewed |
| engine | H1 to N1 minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | N1R0_0 | source reviewed |
| engine | N1 to N1 minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | N1R1_0 | source reviewed |
| engine | N1 to L1 cell input series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | L1In0 | source reviewed |
| engine | L1 current input to stability junction | 499 Ω | 1% | 75 V, 0.1 W | YAGEO | RC0603FR-07499RL | 0603 | C137714 | standard | 1 | L1Stop | source reviewed |
| engine | L1 stability junction to ground | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | standard | 1 | L1Stab | source reviewed |
| engine | L1 to minus, integration | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | standard | 1 | L1Int | source reviewed |
| engine | H1 to H2 plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H2R0 | source reviewed |
| engine | ground to H2 plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H2R1 | source reviewed |
| engine | L2 to H2 minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H2R2 | source reviewed |
| engine | H2 to H2 minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H2R3 | source reviewed |
| engine | H2 to N2 minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | N2R0_0 | source reviewed |
| engine | N2 to N2 minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | N2R1_0 | source reviewed |
| engine | N2 to L2 cell input series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | L2In0 | source reviewed |
| engine | L2 current input to stability junction | 499 Ω | 1% | 75 V, 0.1 W | YAGEO | RC0603FR-07499RL | 0603 | C137714 | standard | 1 | L2Stop | source reviewed |
| engine | L2 stability junction to ground | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | standard | 1 | L2Stab | source reviewed |
| engine | L2 to minus, integration | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | standard | 1 | L2Int | source reviewed |
| engine | L2 to H3 plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H3R0 | source reviewed |
| engine | ground to H3 plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H3R1 | source reviewed |
| engine | L3 to H3 minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H3R2 | source reviewed |
| engine | H3 to H3 minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H3R3 | source reviewed |
| engine | H3 to N3 minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | N3R0_0 | source reviewed |
| engine | N3 to N3 minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | N3R1_0 | source reviewed |
| engine | N3 to L3 cell input series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | L3In0 | source reviewed |
| engine | L3 current input to stability junction | 499 Ω | 1% | 75 V, 0.1 W | YAGEO | RC0603FR-07499RL | 0603 | C137714 | standard | 1 | L3Stop | source reviewed |
| engine | L3 stability junction to ground | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | standard | 1 | L3Stab | source reviewed |
| engine | L3 to minus, integration | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | standard | 1 | L3Int | source reviewed |
| engine | H3 to H4 plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H4R0 | source reviewed |
| engine | ground to H4 plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H4R1 | source reviewed |
| engine | L4 to H4 minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H4R2 | source reviewed |
| engine | H4 to H4 minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | H4R3 | source reviewed |
| engine | H4 to N4 minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | N4R0_0 | source reviewed |
| engine | N4 to N4 minus, series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | N4R1_0 | source reviewed |
| engine | N4 to L4 cell input series 1/1 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | standard | 1 | L4In0 | source reviewed |
| engine | L4 current input to stability junction | 499 Ω | 1% | 75 V, 0.1 W | YAGEO | RC0603FR-07499RL | 0603 | C137714 | standard | 1 | L4Stop | source reviewed |
| engine | L4 stability junction to ground | 560 pF C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN561 | 0603 | C107054 | standard | 1 | L4Stab | source reviewed |
| engine | L4 to minus, integration | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | standard | 1 | L4Int | source reviewed |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | standard | 1 | kSLOPE | source reviewed |
| engine | IN to REST plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | RESTR0 | source reviewed |
| engine | ground to REST plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | RESTR1 | source reviewed |
| engine | SLOPE to REST minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | RESTR2 | source reviewed |
| engine | REST to REST minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | standard | 1 | RESTR3 | source reviewed |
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
| engine | engine_nand1 5V local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_nand15V | source reviewed |
| engine | nand | quad Schmitt NAND | 31 ns max at 4.5 V under owner load | 2–6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | standard | 1 | engine_nand1 | source reviewed |
| front | front_amp1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | front_amp1VCC | source reviewed |
| front | front_amp1 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | front_amp1VEE | source reviewed |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | standard | 1 | front_amp1 | source reviewed |
| engine | engine_mux1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_mux1VCC | source reviewed |
| engine | engine_mux1 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_mux1VEE | source reviewed |
| engine | mux | quad normally open switch | leakage max 20 pA off at 25 °C, ±15 V | ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | standard | 1 | engine_mux1 | source reviewed |
| engine | engine_cell1 VCC local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_cell1VCC | source reviewed |
| engine | engine_cell1 VEE local bypass to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | standard | 1 | engine_cell1VEE | source reviewed |
| engine | cell | four exponential current cells | −33 mV/dB nominal, 0.07 dB matching typical at unity | ±4 to ±18 V | Sound Semiconductor | SSI2164S-TU | 16-lead SOP, 150 mil | 4101 9303 | global | 1 | engine_cell1 | tube qualification |

Proposed fitted total 187

- Separate finish · 2 × Jtung LS10125ZW knob
- Separate finish · 4 × Black M6 fine nut
- Separate finish · 2 × Red M6 fine nut
- Separate finish · 6 × SUS304 jack washer 6 × 9 × 0.5 mm
- Separate mechanical · 1 × Grounded 1.5 mm black aluminium panel
- Separate mechanical · 2 × M3 rack fasteners
- Separate mechanical · 4 × 12 mm insulating threaded standoffs, verify mated gap
- Separate mechanical · 8 × M3 × 6 board screws, two per spacer
- Separate lead · 1 × Keyed 10-to-16 power ribbon
