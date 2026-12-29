## P133-B · proposed population

Physical hold. Hardware tests NOT RUN. One instrument, either front.

| Board | Role | Value | Tolerance | Rating | Manufacturer | MPN | Package | Code | Route | Qty | Instances | Open fields |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| engine | shrouded power | IDC2.54-01-05PZS | See limits, no nominal passive tolerance | 3 A family, key and exact drawing open | XUNPU | IDC2.54-01-05PZS | 2x5 shrouded header, 2.54 mm (THT) | C7501626 | unresolved | 1 | rack.bus | assembly, manufacturer evidence, key |
| engine | series protection | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 2 | rack.VCCD, rack.VEED | assembly |
| engine | PTC | 160mA 30V PTC | See limits, no nominal passive tolerance | 30 V, hold 120 mA at 50 C still air (mirror) | Littelfuse | 1206L016WR | 1206 | C151161 | unresolved | 2 | rack.VCCF, rack.VEEF | assembly, manufacturer evidence |
| engine | bulk | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 2 | rack.VCCC, rack.VEEC | assembly |
| engine | reference | REF5050AIDGKR | 0.1% initial | VIN 5.2 to 18 V, output C 1 to 50 uF, ESR ≤1.5 ohm | Texas Instruments | REF5050AIDGKR | VSSOP-8 (DGK) | C194571 | unresolved | 1 | ref.ic | assembly |
| engine | local bypass | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 4 | ref.ic.VCC, cpu.buck.bulk, cpu.ldo.input, cpu.ldo.output | assembly |
| engine | noise filter | 1u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL10A105KB8NNNC | 0603 | C15849 | unresolved | 1 | ref.noise | assembly |
| engine | output ESR | 1.2 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071R2L | 0603 | C137771 | unresolved | 1 | ref.esr | assembly |
| engine | reference reservoir | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | ref.reservoir | assembly |
| engine | reference input | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.input | assembly |
| engine | reference feedback | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | ref.feedback | assembly |
| engine | inverter compensation | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | ref.comp | assembly |
| engine | bus isolation | 10u 1.95A | 20% | 1.5 A RMS, 1.95 A saturation | Changjiang Microelectronics Tech | FNR4030S100MT | SMD,4x4mm | C167879 | unresolved | 1 | cpu.filter | assembly, manufacturer evidence |
| engine | enable upper | 100k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-07100KL | 0603 | C14675 | unresolved | 1 | cpu.en1 | assembly |
| engine | enable lower | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | cpu.en2 | assembly |
| engine | buck | TPS562208 | See limits, no nominal passive tolerance | VIN 4.5 to 17 V, TJ ≤125 C | Texas Instruments | TPS562208DDCR | SOT-6 | C91301 | unresolved | 1 | cpu.buck | assembly |
| engine | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 3 | cpu.buck.VIN, pool.engine.amp.1.VCC, pool.engine.amp.1.VEE | assembly |
| engine | bootstrap | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | cpu.bootcap | assembly |
| engine | buck energy | 4.7u 2.9A | 20% | 2.0 A RMS, 2.9 A saturation | Changjiang Microelectronics Tech | FNR4030S4R7MT | SMD,4x4mm | C167874 | unresolved | 1 | cpu.coil | assembly, manufacturer evidence |
| engine | buck reservoir | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 3 | cpu.out0, cpu.out1, cpu.out2 | assembly |
| engine | buck upper | 48.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0748K7L | 0603 | C165749 | unresolved | 1 | cpu.fb1 | assembly |
| engine | buck lower | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | cpu.fb2 | assembly |
| engine | reverse feed isolation | SS14 | See limits, no nominal passive tolerance | 40 V VRRM, 1 A average subject to thermal conditions | Vishay | SS14-E3/61T | SMA (DO-214AC) | C47460 | unresolved | 1 | cpu.isolate | assembly |
| engine | ldo | AP7365-ADJ | 2% reference | VIN 2 to 6 V, 600 mA ceiling before thermal limits | Diodes Incorporated | AP7365-WG-7 | SOT-25 | C264087 | unresolved | 1 | cpu.ldo | assembly |
| engine | LDO upper | 3.01k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD073K01L | 0603 | C705772 | unresolved | 1 | cpu.adj1 | assembly |
| engine | LDO lower | 1k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD071KL | 0603 | C110776 | unresolved | 1 | cpu.adj2 | assembly |
| engine | ADC isolation | 10 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710RL | 0603 | C109318 | unresolved | 1 | cpu.adc | assembly |
| engine | ADC reservoir | 22u 25V X5R | 20% | 25 V | Samsung Electro-Mechanics | CL21A226MAQNNNE | 0805 | C45783 | unresolved | 2 | cpu.adc0, cpu.adc1 | assembly |
| engine | processor | RP2354B | See limits, no nominal passive tolerance | IOVDD 3.63 V and DVDD 1.21 V absolute maxima, ADC 0 to ADC_AVDD | Raspberry Pi | RP2354B | QFN-80-EP(10x10) | C39843328 | unresolved | 1 | cpu.processor | assembly, programming |
| engine | local bypass | 100n 16V X7R | 10% | 16 V | YAGEO | CC0402KRX7R7BB104 | 0402 | C60474 | unresolved | 14 | cpu.processor.IO5, cpu.processor.IO15, cpu.processor.IO24, cpu.processor.IO29, cpu.processor.IO41, cpu.processor.IO50, cpu.processor.IO60, cpu.processor.IO76, cpu.processor.DV10, cpu.processor.DV32, cpu.processor.DV51, cpu.processor.ADC59, cpu.processor.USB_OTP68, cpu.processor.QSPI69 | assembly |
| engine | local bypass | 4.7u 10V X5R | 20% | 10 V | Samsung Electro-Mechanics | CL05A475MP5NRNC | 0402 | C23733 | unresolved | 4 | cpu.processor.VIN64, cpu.processor.DVnear, cpu.processor.DVfar, cpu.processor.VREG61 | assembly |
| engine | core converter | 3.3u 2.4A | 20% | 2.1 A RMS, 2.4 A saturation | Abracon | AOTA-B201610S3R3-101-T | 0806 | C42411119 | unresolved | 1 | cpu.core | assembly |
| engine | VREG isolation | 33 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-0733RL | 0402 | C138002 | unresolved | 1 | cpu.vreg | assembly |
| engine | reference crystal | 12MHz 10pF | 30 ppm initial plus 30 ppm stability | 10 pF load, ESR ≤50 ohm, 200 uW max drive | Abracon | ABM8-272-T3 | SMD3225-4P | C20625731 | unresolved | 1 | cpu.clock | assembly |
| engine | crystal drive | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 1 | cpu.drive | assembly |
| engine | crystal load | 15p 50V C0G | 5% | 50 V | YAGEO | CC0402JRNPO9BN150 | 0402 | C106997 | unresolved | 2 | cpu.XIN, cpu.XTAL | assembly |
| engine | reset pull-up | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | cpu.pull | assembly |
| engine | button series | 1k 1% | 1% | 0.0625 W, 50 V ceiling | YAGEO | RC0402FR-071KL | 0402 | C106235 | unresolved | 2 | cpu.RUNR, cpu.BOOTR | assembly |
| engine | RUN service | TS-1187A | See limits, no nominal passive tolerance | 12 V 50 mA mirror | XKB Connection | TS-1187A-B-A-B | SMD-4P,5.1x5.1mm | C318884 | unresolved | 1 | cpu.RUN | assembly, manufacturer evidence |
| engine | BOOT service | TS-1187A | See limits, no nominal passive tolerance | 12 V 50 mA mirror | XKB Connection | TS-1187A-B-A-B | SMD-4P,5.1x5.1mm | C318884 | unresolved | 1 | cpu.BOOT | assembly, manufacturer evidence |
| engine | programming header | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 1 | cpu.swd | assembly, manufacturer evidence |
| engine | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 5 | mate0.plug, mate3.plug, mate10.plug, mate16.plug, mate29.plug | assembly, manufacturer evidence |
| front | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 5 | mate0.socket, mate3.socket, mate10.socket, mate16.socket, mate29.socket | assembly, manufacturer evidence |
| front | plug | 1x3 plug | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | hanxia | HX PZ2.54-1x3P TP-YQ | 1x3 pin header, 2.54 mm, staggered SMD feet, vertical | C41417360 | unresolved | 5 | mate14.plug, mate18.plug, mate21.plug, mate24.plug, mate27.plug | assembly, manufacturer evidence |
| engine | socket | 1x3 socket | See limits, no nominal passive tolerance | 3 A contact (mirror), mating open | XFCN | PM254V-11-03-H85 | 1x3 socket, 2.54 mm, 8.5 mm high (THT) | C541850 | unresolved | 5 | mate14.socket, mate18.socket, mate21.socket, mate24.socket, mate27.socket | assembly, manufacturer evidence |
| front | unipolar fader | 10k linear, red lamp | 20% | 0.1 W track, lamp VF specified at 20 mA only | Bourns | PTL30-10R0-103B2 | 30 mm slide potentiometer, 45 x 9 mm body, 10 mm lever (THT) | C17590043 | unresolved | 1 | track.panel | assembly, lamp |
| front | lamp current | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | track.sense | assembly |
| front | lamp return | BAV99,215 | See limits, no nominal passive tolerance | 100 V reverse (mirror) | Nexperia | BAV99,215 | SOT23 | C2500 | unresolved | 1 | track.reverse | assembly, manufacturer evidence |
| engine | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.engine.amp.1 | assembly |
| front | amp | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | pool.front.amp.1 | assembly |
| front | local bypass | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 2 | pool.front.amp.1.VCC, pool.front.amp.1.VEE | assembly |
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
| engine | VA to GND | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | vaout0 | assembly |
| engine | VA to GND | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | vaout1 | assembly |
| engine | VA to GND | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | vaout2 | assembly |
| engine | VA to GND | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | vaout3 | assembly |
| front | +REF to TRIP | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | tripTop | assembly |
| front | TRIP to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | tripBase | assembly |
| front | TRIP to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | tripFilter | assembly |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 1 | jackTRIG | assembly, manufacturer evidence, model |
| front | TRIGTip to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | TRIGload | assembly |
| front | TRIGTip to TRIGsense | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | TRIGstop | assembly |
| front | TRIGQ to TRIGsense | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | TRIGhyst | assembly |
| front | 3V2 to TRIGQ | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | TRIGpull | assembly |
| front | Gate clamp | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | TRIGguard | assembly, suffix |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 1 | jackACC | assembly, manufacturer evidence, model |
| front | ACCTip to GND | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | ACCload | assembly |
| front | ACCTip to ACCsense | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | ACCstop | assembly |
| front | Low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 1 | ACCguard | assembly, pinout |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | partkTUNE | assembly |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | partkSNAP | assembly |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | partkWIRE | assembly |
| front | output | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 1 | partoOUT | assembly, manufacturer evidence, model |
| front | OUTDrive to OUTTip | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | OUTlimit | assembly |
| front | input | PJ301CM | See limits, no nominal passive tolerance | 30 V DC 0.5 A drawing, model link open | HOAUC | HYCW-PJ301CM-146B | 3.5 mm mono panel jack with switch, threaded bushing, 3 PCB terminals (THT) | C56407603 | unresolved | 1 | jackNOISE | assembly, manufacturer evidence, model |
| front | NOISETip to GND | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | NOISEload | assembly |
| front | NOISETip to NOISEsense | 4.7k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-074K7L | 0603 | C99782 | unresolved | 1 | NOISEstop | assembly |
| front | Low leakage clamp | BAV199 | See limits, no nominal passive tolerance | 85 V reverse, pin numbering open | Diodes Incorporated | BAV199-7-F | SOT23 | C155248 | unresolved | 1 | NOISEguard | assembly, pinout |
| front | NOISEBUS to NOISE TN | 1.5k 1% 0.5W | 1% | 0.5 W, 200 V ceiling | YAGEO | RC1206FR-7W1K5L | 1206 | C4049550 | unresolved | 1 | normalNoise | assembly |
| front | continuous | 100k linear | 20% | 50 mW 20 V DC | Bourns | PTV09A-4025F-B104 | 9 mm potentiometer, rear mount, 25 mm flat shaft (THT) | C5830005 | unresolved | 1 | partkHP | assembly |
| engine | ACC to GPIO40 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ACCfeed | assembly |
| engine | GPIO40 to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | ACClower | assembly |
| engine | GPIO40 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | ACChold | assembly |
| engine | ADC guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | ACCrail | assembly, suffix |
| engine | TUNE to GPIO41 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | TUNEfeed | assembly |
| engine | GPIO41 to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | TUNElower | assembly |
| engine | GPIO41 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | TUNEhold | assembly |
| engine | ADC guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | TUNErail | assembly, suffix |
| engine | TONE to GPIO42 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | TONEfeed | assembly |
| engine | GPIO42 to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | TONElower | assembly |
| engine | GPIO42 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | TONEhold | assembly |
| engine | ADC guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | TONErail | assembly, suffix |
| engine | SNAP to GPIO43 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | SNAPfeed | assembly |
| engine | GPIO43 to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | SNAPlower | assembly |
| engine | GPIO43 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | SNAPhold | assembly |
| engine | ADC guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | SNAPrail | assembly, suffix |
| engine | WIRE to GPIO44 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | WIREfeed | assembly |
| engine | GPIO44 to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | WIRElower | assembly |
| engine | GPIO44 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | WIREhold | assembly |
| engine | ADC guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | WIRErail | assembly, suffix |
| engine | NOISE to AA0pole | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | AA0R | assembly |
| engine | AA0pole to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | AA0C | assembly |
| engine | AA0 to AA1pole | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | AA1R | assembly |
| engine | AA1pole to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | AA1C | assembly |
| engine | AA1 to AA2pole | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | AA2R | assembly |
| engine | AA2pole to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | AA2C | assembly |
| engine | +REF to GPIO45 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | NOISEoffset | assembly |
| engine | AA2 to GPIO45 | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | NOISEfeed | assembly |
| engine | GPIO45 to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | NOISElower | assembly |
| engine | GPIO45 to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | NOISEhold | assembly |
| engine | ADC guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | NOISErail | assembly, suffix |
| engine | HP to GPIO46 | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | HPfeed | assembly |
| engine | GPIO46 to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | HPlower | assembly |
| engine | GPIO46 to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | HPhold | assembly |
| engine | ADC guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | HPrail | assembly, suffix |
| engine | LowY to LowM | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | LowC10 | assembly |
| engine | LowM to LowN | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | LowC20 | assembly |
| engine | LowY to LowN | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | Lowbridge | assembly |
| engine | GPIO8 to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | LowPulseIdle | assembly |
| engine | GPIO8 to LowM | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Lowinject | assembly |
| engine | LowM to LowFoot | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | Lowshunt | assembly |
| engine | LowM to LowFoot | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | Lowrange | assembly |
| engine | GPIO10 to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | LowTuneIdle | assembly |
| engine | LowY to LowJoint | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | LowphaseA | assembly |
| engine | LowJoint to LowNeg | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | LowphaseB | assembly |
| engine | LowAnti to LowNeg | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | LowphaseFB | assembly |
| engine | LowAnti to LowM | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | Lowregen0 | assembly |
| engine | LowAnti to LowM | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | Lowregen1 | assembly |
| engine | LowY to LowTap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Lowpole | assembly |
| engine | LowTap to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | Lowroll | assembly |
| engine | HighY to HighM | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | HighC10 | assembly |
| engine | HighM to HighN | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | HighC20 | assembly |
| engine | HighY to HighN | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | Highbridge | assembly |
| engine | GPIO9 to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | HighPulseIdle | assembly |
| engine | GPIO9 to HighM | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | Highinject | assembly |
| engine | HighM to HighFoot | 2.2k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-072K2L | 0603 | C114662 | unresolved | 1 | Highshunt | assembly |
| engine | HighM to HighFoot | 37.4k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0737K4L | 0603 | C163425 | unresolved | 1 | Highrange | assembly |
| engine | GPIO11 to GND | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | HighTuneIdle | assembly |
| engine | HighY to HighJoint | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | HighphaseA | assembly |
| engine | HighJoint to HighNeg | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | HighphaseB | assembly |
| engine | HighAnti to HighNeg | 51k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD0751KL | 0603 | C861458 | unresolved | 1 | HighphaseFB | assembly |
| engine | HighAnti to HighM | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | Highregen0 | assembly |
| engine | HighAnti to HighM | 1M 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-071ML | 0603 | C105578 | unresolved | 1 | Highregen1 | assembly |
| engine | HighY to HighTap | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | Highpole | assembly |
| engine | HighTap to GND | 10n 50V C0G | 5% | 50 V | Murata | GRM1885C1H103JA01D | 0603 | C85973 | unresolved | 1 | Highroll | assembly |
| engine | LowLP to VINLTap | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | VINLin | assembly |
| engine | VINLTap to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | VINLfoot | assembly |
| engine | VINLTap to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | VINLRF | assembly |
| engine | VINLTap to VINL | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | VINLDC | assembly |
| engine | Codec input guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | VINLguard | assembly, suffix |
| engine | HighLP to VINRTap | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | VINRin | assembly |
| engine | VINRTap to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | VINRfoot | assembly |
| engine | VINRTap to GND | 1n 50V C0G | 5% | 50 V | Samsung Electro-Mechanics | CL10C102JB8NNNC | 0603 | C163508 | unresolved | 1 | VINRRF | assembly |
| engine | VINRTap to VINR | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | VINRDC | assembly |
| engine | Codec input guard | BAT54S | See limits, no nominal passive tolerance | 30 V reverse, suffix open | Nexperia | BAT54S,215 | SOT23 | C47546 | unresolved | 1 | VINRguard | assembly, suffix |
| engine | VA to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | codecdec0 | assembly |
| engine | 3V2 to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | codecdec1 | assembly |
| engine | Stereo 24-bit ADC and DAC | Stereo 24-bit ADC and DAC | Parameter limits in cited tables | Analog 4.5…5.5 V, digital 2.7…3.6 V | Texas Instruments | PCM3060PWR | PW TSSOP-28 reel | 296-38201-2-ND | unresolved | 1 | codec | assembly, application, supplier refresh |
| engine | VA to GND at codec | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | VABulk | assembly |
| engine | 3V2 to GND at codec | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | 3V2Bulk | assembly |
| engine | VCOM to GND at codec | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | VCOMBulk | assembly |
| engine | VCOM to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | biasRF | assembly |
| engine | 3V2 to ma | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | mode0 | assembly |
| engine | ma to mb | 100k 0.1% | 0.1% | 0.1 W, 75 V ceiling | YAGEO | RT0603BRD07100KL | 0603 | C122538 | unresolved | 1 | mode1 | assembly |
| engine | mb to MODE | 20k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0720KL | 0603 | C105575 | unresolved | 1 | mode2 | assembly |
| engine | RESET to GND | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | resetLow | assembly |
| engine | VOUTL+ to OUTHigh | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | OUTac | assembly |
| engine | OUTHigh to OUT virtual ground | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | OUTin0 | assembly |
| engine | OUT to virtual ground | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | OUTfb | assembly |
| engine | OUT across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | OUTcomp | assembly |
| engine | OUT across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | OUTRF0 | assembly |
| engine | OUT across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | OUTRF1 | assembly |
| engine | OUT across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | OUTRF2 | assembly |
| engine | VOUTR+ to NOISEBUSHigh | 10u 50V X5R | 10% | 50 V | Samsung Electro-Mechanics | CL31A106KBHNNNE | 1206 | C13585 | unresolved | 1 | NOISEBUSac | assembly |
| engine | NOISEBUSHigh to NOISEBUS virtual ground | 10k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0710KL | 0603 | C98220 | unresolved | 1 | NOISEBUSin0 | assembly |
| engine | NOISEBUS to virtual ground | 22k 1% | 1% | 0.1 W, 75 V ceiling | YAGEO | RC0603FR-0722KL | 0603 | C114065 | unresolved | 1 | NOISEBUSfb | assembly |
| engine | NOISEBUS across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | NOISEBUScomp | assembly |
| engine | NOISEBUS across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | NOISEBUSRF0 | assembly |
| engine | NOISEBUS across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | NOISEBUSRF1 | assembly |
| engine | NOISEBUS across feedback | 22p 50V C0G | 5% | 50 V | YAGEO | CC0603JRNPO9BN220 | 0603 | C105620 | unresolved | 1 | NOISEBUSRF2 | assembly |
| front | sendlow1 VCC to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | sendlow1VCC | assembly |
| front | sendlow1 VEE to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | sendlow1VEE | assembly |
| front | Signal and control processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | sendlow1 | assembly, loop stability |
| engine | pathlow1 VCC to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow1VCC | assembly |
| engine | pathlow1 VEE to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow1VEE | assembly |
| engine | Signal and control processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | pathlow1 | assembly, loop stability |
| engine | pathlow2 VCC to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow2VCC | assembly |
| engine | pathlow2 VEE to ground | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | pathlow2VEE | assembly |
| engine | Signal and control processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | pathlow2 | assembly, loop stability |
| front | handsslow1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsslow1VCC | assembly |
| front | handsslow1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsslow1VEE | assembly |
| front | Local followers and processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | handsslow1 | assembly, loop stability |
| front | handsslow2 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsslow2VCC | assembly |
| front | handsslow2 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handsslow2VEE | assembly |
| front | Local followers and processing | Quad low-current amplifier | 250 µA/channel maximum unloaded | 4.5…36 V total | Texas Instruments | OPA4191IPWR | TSSOP-14 PW | C5214822 | unresolved | 1 | handsslow2 | assembly, loop stability |
| front | handscmp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | handscmp1VCC | assembly |
| front | cmp sections | LM393BIPWR | See limits, no nominal passive tolerance | 36 V supply limit, common mode ≤ VCC minus 2 V over temperature | Texas Instruments | LM393BIPWR | TSSOP-8 (PW) | C2869777 | unresolved | 1 | handscmp1 | assembly |
| engine | tankamp1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | tankamp1VCC | assembly |
| engine | tankamp1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | tankamp1VEE | assembly |
| engine | amp sections | OPA4197IPWR | See limits, no nominal passive tolerance | dual ±2.25 to ±18 V recommended | Texas Instruments | OPA4197IPWR | TSSOP-14 (PW) | C2057327 | unresolved | 1 | tankamp1 | assembly |
| engine | tankmux1 VCC bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | tankmux1VCC | assembly |
| engine | tankmux1 VEE bypass to GND | 100n 50V X7R | 10% | 50 V | YAGEO | CC0603KRX7R9BB104 | 0603 | C14663 | unresolved | 1 | tankmux1VEE | assembly |
| engine | mux sections | Four active-high SPST | IC limits by parameter | Dual ±5 to ±17 V | Texas Instruments | TMUX6112PWR | TSSOP-16 (PW) | C2673384 | unresolved | 1 | tankmux1 | assembly |

Proposed fitted total 258

- Separate finish · 4 × Jtung LS10125ZW D shaft knobs, verify insert and pointer
- Separate finish · 3 × Black jack nuts
- Separate finish · 1 × Red jack nuts
- Separate finish · 4 × Silver 6 × 9 × 0.5 mm washers
- Separate mechanical · 1 × Grounded 3U panel, selected alternative only
- Separate mechanical · 4 × 12 mm M3 loose stack posts
- Separate mechanical · 8 × M3 stack fasteners
- Separate mechanical · 2 × Rack fasteners, two diagonal
- Separate lead · 1 × Keyed rack power ribbon
- Separate lead · 1 × Removable target-compatible SWD lead
- Separate mechanical · 1 × External grounded 3U host enclosure, fit and rail access open
- Separate lead · 4 × External TS leads for full patch test
