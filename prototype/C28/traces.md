# Machine history and design boundary

Read 2026-12-29 UTC. Page citations give printed labels, with zero-based file indices in brackets. The drawings below are new functional reductions. The scans are service references, never BOM evidence or permission to use recorded content.

## P136 · shared source, separate contours

[Roland TR-808 Service Notes](https://el34world.com/charts/Schematics/files/Roland/Roland_tr_808_service_manual.pdf), June 15 1981, first edition. High confidence from p5 [4] figs 10–12 and Sound Generators, p6 [5] CB/CY/OH/CH, p7 [6] lower-right Voicing Board, p13 [12] VG 3116-140 lower left and upper right. The indexed board sheet shows the oscillator returns through the six summing arms and the two filtered paths.

```text
HD14584 × six sections ─┬→ two also feed CB
                        └→ common mix → IC3 low → CY level network
                                      → IC3 high pin 7 ┬→ CY branches
                                                        ├→ Q27 → Q26 → IC7 → OH
                                                        └→ Q30 → Q31 → IC7 → CH
CH event → R173 → Q23 → end OH contour
```

The cymbal uses more than the hat band. Q16 and Q17 split bright and longer components. VR4 balances cymbal spectra. At the hats, the carrier is already running. Q23 intervenes in the open articulation, leaving the source running for CH. VR3 controls OH decay. [Roland's TR-808 list](https://support.roland.com/hc/en-us/articles/201963539-TR-808-Technical-Specifications), web, instrument controls, confirms independent levels, OH decay, CH level only, separate CY tone and decay. No web revision shown. The addition of CHD is deliberate.

P136 keeps the principle of sharing and interrupting. Local phase clocks replace the six RC oscillators, CUT exposes a new variable high band, METAL and SPREAD change tuning together or differentially, and level is replaced by normalized amplitude and local accent. A exports the mix before filtering and adds common pitch CV. B exposes the termination event and its slope. No cowbell or cymbal branch, normalled console output or master volume is required. Local trigger latches, reset, reference and converter mute replace machine services. The 808 reset and muting diagrams do not specify modern processor timing.

## P137 and P138 · two different uses of an address

[Roland TR-909 Service Notes](https://www.polynominal.com/site/studio/gear/drum/roland-tr909/roland-tr909-service-manual.pdf), June 15 1984, [alternate scan](https://notebook.zoeblade.com/Downloads/Documentation/Roland/TR-909_service_notes.pdf). Primary diagram reading from the first scan, alternate retrieved for comparison availability only. High confidence for signal direction from p4 [3] right-hand Hi-Hat and Crash/Ride blocks, p5 [4] ACCENT & TRIG, DIGITAL VOICE GENERATORS and address table, p6 [5] RESET and Analog Voice Generators, p11 [10] Voicing Board VG 73133090 lower row. Component legends in the small ride drawing are less distinct, so use p4 to disambiguate the crash and ride arms.

```text
decoder → IC2…9 accent latches → resistor arrays → held accent
        → IC1 / IC10 triggers → reset and contour start
IC10 pin 7 → IC70/71 reset → IC72 run → oscillator → IC73 timing → count
mode + count → D196…199 decode → IC69 window → IC68 latch → RA9 → Q85 → LP → level
mode → Q72/Q73, VR21 or VR23 → C135 → anti-log + accent → Q85 control

ride clock → address ┬→ IC54 → IC53 → RA12 → Q69 → filter → ride level
                     └→ RA13 → anti-log Q68 + accent → Q69 control
```

The hat oscillator is about 60 kHz before the divide by two. Counter state and effective memory address differ. In p5's 15-bit address diagram the open side starts at zero, the shared dividing address is 0x6000 and the high end is 0x7fff. The closed **counter** stop is 0x2000. Do not infer an extra word at the boundary. The closed charging path uses R451/VR21, the longer R452/VR23 branch governs open. This contour compensates prior compression and is distinct from changing the oscillator. In the cymbal pair the address itself supplies contour information. The p5 prose example IC62, RA11, IC52b, Q70, Q71 describes **crash**. The parallel ride memory IC54 and its separate amplitude path are visible on the board. These identifiers locate a mechanism only. No reads, sample values or ROM content were sought.

[TR-909 Owner’s Manual](https://cdn.roland.com/assets/media/pdf/TR-909_OM.pdf), edition unspecified, Sound Check p7 [5] and Sound Section p8 [6]. Keys 13 and 14 together mean open in manual play. C28 uses separate patch events with **closed priority**. The manual describes hat decay and calls cymbal pitch Tone. [Roland's TR-909 list](https://support.roland.com/hc/en-us/articles/201921899-TR-909-Technical-Specifications), web, sound controls, instead says Tune for hats and cymbals. Treat the hat wording as conflicting, with no factory hat pitch control inferred against the service path. The ride playback rate has a stock tuning precedent. BELL balance, independent high loss, dedicated DEC, isolated TAIL, reverse and pitch CV are proposals. P137 exposes rate, window movement and a variable reconstruction filter, A also exports its gain, B adds adjustable truncation and veto. Neither design requires the machine bus, reset supervisor, tape interface, shared accent mixer or master. Their replacements are local comparator events, ADC capture, qualified startup and bounded gain.

For a kick used as **input**, distinguish a decaying pitch excursion from settled frequency. The 909 board p11 [10] Bass Drum shows TUNE on the control network. [Robin Whittle, TR-909 sound mods](https://www.firstpr.com.au/rwi/tr-909/TR-909-Sound-Mods.pdf), 10 October 2018, p3 [2] Bass Drum modifications and p12 [11] upper drawing, explains factory Tune as sweep time. His added Pitch changes base frequency and Tune Depth changes excursion. This is secondary modification evidence, not a set of stock controls or a recommendation to modify hardware. P139/P140 accept arbitrary mono kicks and synthesize none.

## Rumble reference

[Underdog Electronic Music School, Techno Rumble Mastery](https://www.youtube.com/watch?v=oUbACkekJZ8), 24 May 2021, description and chapter metadata checked through the indexed result on 2026-12-29. Direct page fetch was blocked. Use 1:14 for the parallel foundation, 4:42 for shaping and dynamics and 8:16 for texture as listening-study prompts supplied in the brief. Confidence is high for chapter times, limited for detail beyond that metadata. No playback or media extraction. The switchable nonlinear order, clock logic, complete-return duck, selectable key, insert placement and post-sum compressor below are C28 decisions.

## Scan witnesses

SHA-256 of inspected files, in the same order as the links within each pair. Scans remain outside the checkout.

| Document | SHA-256 |
| --- | --- |
| 808 | d3239b51e2eb5523ff7247528667dc753f9db84a8d29b62cf763cbc51d4aad74 |
| 909 | 13678455091682cfbcf289c529980476710c6983c570cf1b740c6cb1a01373f9 |
| Alternate | a73e6b9cfa1cc73e99d28153a10386ab7177f6781c27d5be2b8f03ea0c55e134 |
| Owner | d786988e4cc0554af3088dd719e8fcdab1b7e624d5e83dd9eacc7d02ae754153 |
| Modification study | 8ef8eb5fc96c09c314d97aba27e406999d38f035cac1f556c73838fbcf30c02d |
