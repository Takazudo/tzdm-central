## P073-B · proposed population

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
| engine | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | logic.ic.output, reference.ic.VCC | assembly |
| engine | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | reference.ic | assembly |
| engine | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | reference.noise | assembly |
| engine | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | reference.esr | assembly |
| engine | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | reference.reservoir | assembly |
| engine | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | reference.input | assembly |
| engine | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | reference.feedback | assembly |
| engine | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | reference.comp | assembly |
| engine | threshold upper | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | threshold.top | assembly |
| engine | threshold lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | threshold.foot | assembly |
| engine | threshold filter | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | threshold.filter | assembly |
| engine | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 5 | mate0.plug, mate3.plug, mate6.plug, mate12.plug, mate16.plug | assembly, manufacturer evidence |
| front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 5 | mate0.socket, mate3.socket, mate6.socket, mate12.socket, mate16.socket | assembly, manufacturer evidence |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 1 | iTRIG.panel | assembly, manufacturer evidence, model |
| front | gate load | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | iTRIG.load | assembly |
| front | gate limit | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | iTRIG.series | assembly |
| front | gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | iTRIG.clamp | assembly, suffix |
| front | positive feedback | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | iTRIG.hyst | assembly |
| front | collector pull-up | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | iTRIG.pull | assembly |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 2 | oA.panel, oB.panel | assembly, manufacturer evidence, model |
| front | output limit | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 2 | oA.limit, oB.limit | assembly |
| front | remote feedback | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 2 | oA.sense, oB.sense | assembly |
| front | local compensation | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 2 | oA.fast, oB.fast | assembly |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 3 | sPACE.panel, sSPAN.panel, sLAG.panel | assembly, lamp |
| front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 3 | sPACE.sense, sSPAN.sense, sLAG.sense | assembly |
| front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 3 | sPACE.reverse, sSPAN.reverse, sLAG.reverse | assembly, manufacturer evidence |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | kSMOOTH.panel | assembly |
| front | centre click | 10k linear, centre click | 20% | 50 mW 20 V DC | Bourns | PTV09A-4225F-B103 | 9 mm potentiometer, rear mount, 25 mm flat shaft, centre click (THT) | C5440403 | unresolved | 1 | bLINK.panel | assembly |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 4 | mate14.plug, mate19.plug, mate22.plug, mate25.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 4 | mate14.socket, mate19.socket, mate22.socket, mate25.socket | assembly, manufacturer evidence |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.engine.amp.1 | assembly |
| engine | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 2 | pool.engine.amp.1.VCC, pool.engine.amp.1.VEE | assembly |
| front | cmp | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pool.front.cmp.1 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 5 | pool.front.cmp.1.VCC, pool.front.amp.1.VCC, pool.front.amp.1.VEE, pool.front.amp.2.VCC, pool.front.amp.2.VEE | assembly |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 2 | pool.front.amp.1, pool.front.amp.2 | assembly |
| engine | 5V to POR | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | por | assembly |
| engine | POR to ground | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | porC | assembly |
| engine | Replaceable noise source | Machined contact socket | Parameter limits, see cited conditions | 5 V application, contact limit open | CONNFLY | DS1001-01-08BT1NSF6X-JKB | DIP-8 2.54 mm | C72129 | unresolved | 1 | carrier | assembly, manufacturer evidence |
| engine | white pin 3 to WHITEband tap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | WHITEbandseries | assembly |
| engine | WHITEband tap to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | WHITEbandreturn | assembly |
| engine | WHITEband to WHITE tap | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | WHITEseries | assembly |
| engine | WHITE tap to GND | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | WHITEreturn | assembly |
| engine | PACE to loBase tap | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | loBase0 | assembly |
| engine | +REF to loBase tap | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | loBase1 | assembly |
| engine | GND to loBase tap | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | loBase2 | assembly |
| engine | loBase to lo tap | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | lotop | assembly |
| engine | lo tap to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | lofoot | assembly |
| engine | +REF to hi plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | hiplus | assembly |
| engine | hi plus to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | hibase | assembly |
| engine | lo to hi minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | himinus | assembly |
| engine | hi to minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | hifb | assembly |
| engine | lo to threshold low branch | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | thresholdlo | assembly |
| engine | hi to threshold high branch | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | thresholdhi | assembly |
| engine | threshold tap to GND | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | thresholdbias | assembly |
| engine | osc to clock cap | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | clockR | assembly |
| engine | clock cap to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | clockC | assembly |
| engine | 5V to osc | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | oscpull | assembly |
| engine | osc to LOCAL normal | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | internal | assembly |
| engine | done RXCX to 5V | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | doneR | assembly |
| engine | done CX to RXCX | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | doneC | assembly |
| engine | done to doneackRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | doneackR | assembly |
| engine | doneackRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | doneackC | assembly |
| engine | first RXCX to 5V | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | firstR | assembly |
| engine | first CX to RXCX | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | firstC | assembly |
| engine | first to firstackRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | firstackR | assembly |
| engine | firstackRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | firstackC | assembly |
| engine | second RXCX to 5V | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | secondR | assembly |
| engine | second CX to RXCX | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | secondC | assembly |
| engine | second to secondackRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | secondackR | assembly |
| engine | secondackRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | secondackC | assembly |
| engine | WHITE to privatewrite source | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | privatewrite | assembly |
| engine | GND to privateclear source | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | privateclear | assembly |
| engine | Sample memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | privatestore | assembly, warm insulation |
| engine | WHITE to sharedwrite source | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | sharedwrite | assembly |
| engine | GND to sharedclear source | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | sharedclear | assembly |
| engine | Sample memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | sharedstore | assembly, warm insulation |
| engine | LINK to reverse virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | reversein0 | assembly |
| engine | reverse to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | reversefb | assembly |
| engine | reverse across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | reversecomp | assembly |
| engine | LINK to directP | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | directP0 | assembly |
| engine | +REF to directP | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | directP1 | assembly |
| engine | +REF to directP | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | directP2 | assembly |
| engine | GND to directN | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | directN0 | assembly |
| engine | +REF to directN | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | directN1 | assembly |
| engine | +REF to directN | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | directN2 | assembly |
| engine | 5V to direct | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | directpull | assembly |
| engine | reverse to absolute low branch | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | absolutelo | assembly |
| engine | LINK to absolute high branch | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | absolutehi | assembly |
| engine | absolute tap to GND | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | absolutebias | assembly |
| engine | +REF to residual plus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | residualplus | assembly |
| engine | residual plus to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | residualbase | assembly |
| engine | absolute to residual minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | residualminus | assembly |
| engine | residual to minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | residualfb | assembly |
| engine | blend to minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | blendfb | assembly |
| engine | blend minus to ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | blendground | assembly |
| engine | goalA to minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | goalAfb | assembly |
| engine | goalA minus to ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | goalAground | assembly |
| engine | goalB to minus | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | goalBfb | assembly |
| engine | goalB minus to ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | goalBground | assembly |
| engine | save RXCX to 5V | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | saveR | assembly |
| engine | save CX to RXCX | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | saveC | assembly |
| engine | save to saveackRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | saveackR | assembly |
| engine | saveackRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | saveackC | assembly |
| engine | goalB to waitingwrite source | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | waitingwrite | assembly |
| engine | GND to waitingclear source | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | waitingclear | assembly |
| engine | Sample memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | waitingstore | assembly, warm insulation |
| engine | +REF to lag charge | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | lagfeed | assembly |
| engine | lag ramp to lag sink | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | lagdrain | assembly |
| engine | lag ramp to ground | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | lagcap | assembly |
| engine | LAG to laglevel tap | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | laglevel0 | assembly |
| engine | +REF to laglevel tap | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | laglevel1 | assembly |
| engine | GND to laglevel tap | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | laglevel2 | assembly |
| engine | 5V to lagearly | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lagearlypull | assembly |
| engine | +REF to lag threshold | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | lagtop | assembly |
| engine | lag threshold to GND | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | lagbase | assembly |
| engine | 5V to lagempty | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lagemptypull | assembly |
| engine | lagguard RXCX to 5V | 24000 Ω | ±1% | 100 mW, 75 V | YAGEO | RC0603FR-0724KL | 0603 | C137760 | unresolved | 1 | lagguardR | assembly |
| engine | lagguard CX to RXCX | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | lagguardC | assembly |
| engine | lagguard to lagguardackRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | lagguardackR | assembly |
| engine | lagguardackRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | lagguardackC | assembly |
| engine | release RXCX to 5V | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | releaseR | assembly |
| engine | release CX to RXCX | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | releaseC | assembly |
| engine | release to releaseackRC | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | releaseackR | assembly |
| engine | releaseackRC to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | releaseackC | assembly |
| engine | waiting to delayedwrite source | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | delayedwrite | assembly |
| engine | GND to delayedclear source | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | delayedclear | assembly |
| engine | Sample memory | 100 nF C0G | ±5% | 50 VDC | TDK | CGA5L2C0G1H104J160AA | 1206 | C2167479 | unresolved | 1 | delayedstore | assembly, warm insulation |
| engine | SMOOTH to smoothBias virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | smoothBiasin0 | assembly |
| engine | smoothBias to virtual ground | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | smoothBiasfb | assembly |
| engine | smoothBias across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | smoothBiascomp | assembly |
| engine | Asense to A feedback | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Afeedback | assembly |
| engine | Asteer to A feedback | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | Acomp | assembly |
| engine | Asteer to A positive | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Afeed | assembly |
| engine | A positive to GND | 470 Ω | ±1% | 100 mW, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | Apositive | assembly |
| engine | A negative to GND | 470 Ω | ±1% | 100 mW, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | Anegative | assembly |
| engine | smoothBias to A IABC | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | Aabc | assembly |
| engine | A damping to A node | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | Adamp | assembly |
| engine | A node to GND | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | Astate | assembly |
| engine | Bsense to B feedback | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Bfeedback | assembly |
| engine | Bsteer to B feedback | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | Bcomp | assembly |
| engine | Bsteer to B positive | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | Bfeed | assembly |
| engine | B positive to GND | 470 Ω | ±1% | 100 mW, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | Bpositive | assembly |
| engine | B negative to GND | 470 Ω | ±1% | 100 mW, 75 V | YAGEO | RC0603FR-07470RL | 0603 | C114669 | unresolved | 1 | Bnegative | assembly |
| engine | smoothBias to B IABC | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | Babc | assembly |
| engine | B damping to B node | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | Bdamp | assembly |
| engine | B node to GND | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | Bstate | assembly |
| front | handsamp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp1VCC | assembly |
| front | handsamp1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsamp1VEE | assembly |
| front | amp function | Quad 1.1 MHz amplifier | Input offset ±1.75 mV over temperature at VCM = V− | 2.7…40 V supply, −40…125 °C | Texas Instruments | OPA4990IPWR | TSSOP-14 (PW) | OPA4990IPWR | unresolved | 1 | handsamp1 | assembly, dynamic load |
| engine | timenand1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand15V | assembly |
| engine | nand function | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand1 | assembly |
| engine | timenand2 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand25V | assembly |
| engine | nand function | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand2 | assembly |
| engine | timenand3 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand35V | assembly |
| engine | nand function | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand3 | assembly |
| engine | timenand4 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand45V | assembly |
| engine | nand function | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand4 | assembly |
| engine | timenand5 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand55V | assembly |
| engine | nand function | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand5 | assembly |
| engine | timenand6 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand65V | assembly |
| engine | nand function | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand6 | assembly |
| engine | timenand7 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand75V | assembly |
| engine | nand function | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand7 | assembly |
| engine | timenand8 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand85V | assembly |
| engine | nand function | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand8 | assembly |
| engine | timenand9 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand95V | assembly |
| engine | nand function | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand9 | assembly |
| engine | timenand10 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand105V | assembly |
| engine | nand function | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand10 | assembly |
| engine | timenand11 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timenand115V | assembly |
| engine | nand function | Quad Schmitt NAND | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC132PWR | TSSOP-14 (PW) | C132995 | unresolved | 1 | timenand11 | assembly |
| engine | pathnoise1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathnoise15V | assembly |
| engine | noise function | Fixed white and pink generator | Parameter limits, see cited conditions | 5 V application | Electric Druid | NOISE2 | DIP-8 | NOISE2 | unresolved | 1 | pathnoise1 | assembly, supplier suffix |
| engine | pathamp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp1VCC | assembly |
| engine | pathamp1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp1VEE | assembly |
| engine | amp function | Quad 1.1 MHz amplifier | Input offset ±1.75 mV over temperature at VCM = V− | 2.7…40 V supply, −40…125 °C | Texas Instruments | OPA4990IPWR | TSSOP-14 (PW) | OPA4990IPWR | unresolved | 1 | pathamp1 | assembly, dynamic load |
| engine | pathamp2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp2VCC | assembly |
| engine | pathamp2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp2VEE | assembly |
| engine | amp function | Quad 1.1 MHz amplifier | Input offset ±1.75 mV over temperature at VCM = V− | 2.7…40 V supply, −40…125 °C | Texas Instruments | OPA4990IPWR | TSSOP-14 (PW) | OPA4990IPWR | unresolved | 1 | pathamp2 | assembly, dynamic load |
| engine | pathamp3 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp3VCC | assembly |
| engine | pathamp3 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp3VEE | assembly |
| engine | amp function | Quad 1.1 MHz amplifier | Input offset ±1.75 mV over temperature at VCM = V− | 2.7…40 V supply, −40…125 °C | Texas Instruments | OPA4990IPWR | TSSOP-14 (PW) | OPA4990IPWR | unresolved | 1 | pathamp3 | assembly, dynamic load |
| engine | pathamp4 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp4VCC | assembly |
| engine | pathamp4 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp4VEE | assembly |
| engine | amp function | Quad 1.1 MHz amplifier | Input offset ±1.75 mV over temperature at VCM = V− | 2.7…40 V supply, −40…125 °C | Texas Instruments | OPA4990IPWR | TSSOP-14 (PW) | OPA4990IPWR | unresolved | 1 | pathamp4 | assembly, dynamic load |
| engine | pathamp5 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp5VCC | assembly |
| engine | pathamp5 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp5VEE | assembly |
| engine | amp function | Quad 1.1 MHz amplifier | Input offset ±1.75 mV over temperature at VCM = V− | 2.7…40 V supply, −40…125 °C | Texas Instruments | OPA4990IPWR | TSSOP-14 (PW) | OPA4990IPWR | unresolved | 1 | pathamp5 | assembly, dynamic load |
| engine | pathamp6 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp6VCC | assembly |
| engine | pathamp6 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp6VEE | assembly |
| engine | amp function | Quad 1.1 MHz amplifier | Input offset ±1.75 mV over temperature at VCM = V− | 2.7…40 V supply, −40…125 °C | Texas Instruments | OPA4990IPWR | TSSOP-14 (PW) | OPA4990IPWR | unresolved | 1 | pathamp6 | assembly, dynamic load |
| engine | pathamp7 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp7VCC | assembly |
| engine | pathamp7 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathamp7VEE | assembly |
| engine | amp function | Quad 1.1 MHz amplifier | Input offset ±1.75 mV over temperature at VCM = V− | 2.7…40 V supply, −40…125 °C | Texas Instruments | OPA4990IPWR | TSSOP-14 (PW) | OPA4990IPWR | unresolved | 1 | pathamp7 | assembly, dynamic load |
| engine | pathmux1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux1VCC | assembly |
| engine | pathmux1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux1VEE | assembly |
| engine | mux function | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux1 | assembly |
| engine | pathmux2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux2VCC | assembly |
| engine | pathmux2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux2VEE | assembly |
| engine | mux function | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux2 | assembly |
| engine | pathmux3 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux3VCC | assembly |
| engine | pathmux3 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux3VEE | assembly |
| engine | mux function | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux3 | assembly |
| engine | pathmux4 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux4VCC | assembly |
| engine | pathmux4 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmux4VEE | assembly |
| engine | mux function | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | pathmux4 | assembly |
| engine | pathcmp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathcmp1VCC | assembly |
| engine | cmp function | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pathcmp1 | assembly |
| engine | pathcmp2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathcmp2VCC | assembly |
| engine | cmp function | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | pathcmp2 | assembly |
| engine | timeff1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff15V | assembly |
| engine | ff function | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff1 | assembly |
| engine | timeff2 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff25V | assembly |
| engine | ff function | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff2 | assembly |
| engine | timeff3 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff35V | assembly |
| engine | ff function | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff3 | assembly |
| engine | timeff4 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timeff45V | assembly |
| engine | ff function | Dual positive-edge D register | IC limits by parameter | 2 to 6 V | Texas Instruments | SN74HC74PWR | TSSOP-14 (PW) | C6761 | unresolved | 1 | timeff4 | assembly |
| engine | timetime1 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timetime15V | assembly |
| engine | time function | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | timetime1 | assembly |
| engine | timetime2 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timetime25V | assembly |
| engine | time function | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | timetime2 | assembly |
| engine | timetime3 5V bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | timetime35V | assembly |
| engine | time function | CD74HC221M96 | See limits, no nominal passive tolerance | 2 to 6 V supply | Texas Instruments | CD74HC221M96 | SOIC-16 (D) | C133954 | unresolved | 1 | timetime3 | assembly |
| engine | pathmul1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmul1VCC | assembly |
| engine | pathmul1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmul1VEE | assembly |
| engine | mul function | XY/10 V + Z | Parameter limits, see cited conditions | ±8…18 V operating, rated at ±15 V | Analog Devices | AD633ARZ-R7 | SOIC_N-8 R-8 | C77810 | unresolved | 1 | pathmul1 | assembly |
| engine | pathmul2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmul2VCC | assembly |
| engine | pathmul2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmul2VEE | assembly |
| engine | mul function | XY/10 V + Z | Parameter limits, see cited conditions | ±8…18 V operating, rated at ±15 V | Analog Devices | AD633ARZ-R7 | SOIC_N-8 R-8 | C77810 | unresolved | 1 | pathmul2 | assembly |
| engine | pathmul3 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmul3VCC | assembly |
| engine | pathmul3 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmul3VEE | assembly |
| engine | mul function | XY/10 V + Z | Parameter limits, see cited conditions | ±8…18 V operating, rated at ±15 V | Analog Devices | AD633ARZ-R7 | SOIC_N-8 R-8 | C77810 | unresolved | 1 | pathmul3 | assembly |
| engine | pathmul4 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmul4VCC | assembly |
| engine | pathmul4 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathmul4VEE | assembly |
| engine | mul function | XY/10 V + Z | Parameter limits, see cited conditions | ±8…18 V operating, rated at ±15 V | Analog Devices | AD633ARZ-R7 | SOIC_N-8 R-8 | C77810 | unresolved | 1 | pathmul4 | assembly |
| engine | pathota1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathota1VCC | assembly |
| engine | pathota1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathota1VEE | assembly |
| engine | ota function | Dual OTA | IC limits by parameter | Dual ±4.75 to ±16 V, 0 to 70 °C | Texas Instruments | LM13700MX/NOPB | SOIC-16 (D) | C174050 | unresolved | 1 | pathota1 | assembly |

Proposed fitted total 280

- Separate finish · 2 × Jtung LS10125ZW D shaft knobs, verify insert and pointer
- Separate finish · 1 × Black jack nuts
- Separate finish · 2 × Red jack nuts
- Separate finish · 3 × Silver 6 × 9 × 0.5 mm washers
- Separate mechanical · 1 × Grounded 3U panel, selected alternative only
- Separate mechanical · 4 × 12 mm M3 loose stack posts
- Separate mechanical · 8 × M3 stack fasteners
- Separate mechanical · 2 × Rack fasteners, two diagonal
- Separate lead · 1 × Keyed rack power ribbon
