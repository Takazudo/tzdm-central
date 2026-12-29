# P085-Core · Queue Mixer

**Proposed front · Physical hold · Hardware and hand tests NOT RUN**

Feed three different pulses to INA–C. Bring A, B and C up, BED down, HOLD short and FADE fast. Hold all three keys in ABC. Release A then B half a second apart. Listen for B then C without fresh edges. Repeat with a slow fade and reverse ORDER mid-claim.

Match B and C by their caps. Keep a finger on BED as you change ORDER, then guard FADE during a second throw. Glance at BUSY on an external gate monitor.

Use 0/5 V requests at least 2 ms long. HOLD extends requests. FADE has two speeds with hysteresis near noon, fast below and slow above. BED raises the losers. Full BED can mask a change in winner. Hotter enclosures remain on hold.

The red lamps follow manual travel only, up to a proposed 2.31 mA. Read the fader position independently of the sound.

**Curation.** Start with Core to hear each policy change immediately. Unlike LOCK it always follows current extended requests, even during a fade.

Try to disprove it. Fill all six inputs and both outputs. Reject a hidden priority marking, any shift in HOLD or FADE or a missing successor. A long release tail can imitate a stuck key.

## Compare at equal scale

Prefer Compact at 10 HP. It saves 2 HP against the first sketch and 10 HP against Play. Read each key half a pitch right of its track. BED and ORDER share the right edge beyond the three competing voices. Read each track beside its key. ORDER sits below BED, beyond the two time controls and well away from all six leads. The 9 HP trial fails reach (sA / sB · -0.9489 / 0.1 mm actual / required).

[Circuit and signal flow](../../C17/P085-Core.md) · [Population](../../C17/P085-Core.csv) · [Paths and track directions](study.json) · [Review method](../README.md)

Use both print sheets at 100%. Check each 50 mm reference before touching the mock-up. Values below are calculated actual / required in mm. Negative values indicate overlap.

### Compact · 10 HP · 50.5 mm

architecture/dimensions.mdx · project panel table

Read each key half a pitch right of its track. BED and ORDER share the right edge beyond the three competing voices.

Drop the leads below the bank to keep the fader paths clear. Fit the lowest sockets first. Follow KEYA → KEYB → KEYC → SUM → INA → INB → INC → BUSY.

Try these pairs through both stops. BED + ORDER · B + C · ORDER + FADE. Fill all six inputs and both outputs. Reject a hidden priority marking, any shift in HOLD or FADE or a missing successor. A long release tail can imitate a stuck key.

[Bare](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [Print](Compact-print.svg)

| Check | Limiting pair and mm | Basis |
| --- | --- | --- |
| adjacent | iINA / neighbour · 0.4 / 0.05 | continuous obstacle flush to either module seam |
| body | iINA / support · 0.55 / 0.05 | 109.8 high support inset 0.1 per side |
| column | iINA / iKEYA · 21 / 13.68 | jack column pitch |
| drape | iINC / kFADE · 12.105 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | tORDER ABC / tORDER ORDER · 0.6559 / 0.05 | separate label boxes |
| legend | tORDER ABC / tORDER · 0.1461 / 0.05 | legend vs swept silhouette |
| motion | sA / sB · 4.5 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sA / sB · 11.2 / 9.7 | no zero-room MIX4 exception |
| plug | iINA / iINB · 1.2 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | sA / sB · 0.2 / 0.1 | simultaneous grip across both strokes |
| screw | sBED / M3-1 · 7.25 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sBED / tORDER · 53.55 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.525 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 44.4707 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

### Play · 20 HP · 101.3 mm

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

Read each track beside its key. ORDER sits below BED, beyond the two time controls and well away from all six leads.

Dress the patch down the left, keeping the stroke side free. Fit the lowest sockets first. Follow SUM → BUSY → INC → KEYC → INB → KEYB → INA → KEYA.

Try these pairs through both stops. BED + ORDER · B + C · ORDER + FADE. Fill all six inputs and both outputs. Reject a hidden priority marking, any shift in HOLD or FADE or a missing successor. A long release tail can imitate a stuck key.

[Bare](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [Print](Play-print.svg)

| Check | Limiting pair and mm | Basis |
| --- | --- | --- |
| adjacent | iINA / neighbour · 1 / 0.05 | continuous obstacle flush to either module seam |
| body | iINA / support · 1.15 / 0.05 | 109.8 high support inset 0.1 per side |
| column | iINA / iINB · 22 / 13.68 | jack column pitch |
| drape | iKEYA / sA · 8.5 / 0.1 | hanging Ø4 cable vs hand, lever or indicator |
| feature | white / thin · 0.15 / 0.15 | certified lower threshold of generator thin test |
| label | tORDER ABC / tORDER ORDER · 0.6559 / 0.05 | separate label boxes |
| legend | tORDER ABC / tORDER · 0.1461 / 0.05 | legend vs swept silhouette |
| motion | kFADE / kHOLD · 8 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| pitch | sA / sB · 15 / 9.7 | no zero-room MIX4 exception |
| plug | iKEYB / sA · 7.65 / 0.1 | swept envelopes incl Ø10 plugs and Ø12 knobs |
| print | white / edge · 0.6 / 0.6 | draw bounds |
| reach | kFADE / kHOLD · 2 / 0.1 | simultaneous grip across both strokes |
| screw | sBED / M3-1 · 15.25 / 0.05 | full Ø6 head sweep vs hand or hardware |
| span | sBED / tORDER · 34.5429 / 0 | remaining two-finger span at opposite stops |
| strip | M3 / rail · 2.525 / 0 | 5.08 threaded strip play |
| support | jack shoulders · 68.9638 / 12 | minimum proposed support span at 10 mm |
| web | M3-1 / edge · 0.905 / 0.8 | metal from opening to edge |

## Front audit

15 mapped controls among 263 proposed fitted items in either layout. Switch states read up / down. Each identifier retains its literal legend after the initial kind letter.

| ID | Action | State or role | Instance | Compact group | Play group |
| --- | --- | --- | --- | --- | --- |
| sA | Fader for lane A | unipolar fader | partsA | A | A |
| sB | Fader for lane B | unipolar fader | partsB | B | B |
| sC | Fader for lane C | unipolar fader | partsC | C | C |
| sBED | Raise non-winning tracks toward unity | unipolar fader | partsBED | BED | BED |
| kHOLD | Extend each request after release | continuous | partkHOLD | tail | tail |
| kFADE | Select a longer suppression and recovery time | continuous | partkFADE | tail | tail |
| tORDER | Choose priority direction | ABC / CBA | parttORDER | priority | priority |
| iINA | Track A | input | iINA.panel | programme and status | patch 1 |
| iINB | Track B | input | iINB.panel | programme and status | patch 2 |
| iINC | Track C | input | iINC.panel | programme and status | patch 3 |
| iKEYA | Request priority for A | input | iKEYA.panel | requests and mix | patch 1 |
| iKEYB | Request priority for B | input | iKEYB.panel | requests and mix | patch 2 |
| iKEYC | Request priority for C | input | iKEYC.panel | requests and mix | patch 3 |
| oSUM | Sum of audible portions | output | partoSUM | requests and mix | patch 4 |
| oBUSY | High while any request owns the mix | output | partoBUSY | programme and status | patch 4 |

## Narrower trials

The starting sketch was 12 HP. Even gapless body rectangles require at least 6 HP. These trials reduce horizontal pitch while preserving body dimensions, strokes, type and grip sizes.

| HP | Trial | Limiting pair and mm |
| --- | --- | --- |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iINA / iINB fails column. | iINA / iINB · 0 / 13.68 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iINA / iINB fails column. | iINA / iINB · 0 / 13.68 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). iINA / iINB fails column. | iINA / iINB · 0 / 13.68 |
| 9 | same bank at reduced pitch, 45.32 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). sA / sB fails reach. | sA / sB · -0.9489 / 0.1 |
