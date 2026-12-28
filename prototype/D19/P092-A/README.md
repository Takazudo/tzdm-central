# Spring Brake · P092-A

**Proposal on physical hold. Hand, print and signal tests remain open.**

Leave IN empty. Set THRU to WET and patch a sparse trigger to KICK. Open BRAKE and lift HIT cautiously. Catch the short internal thump as a wash, then cut every other decay.

KICK supplies an independent excitation even in silence. FIRE alone would admit an empty slice in this patch.

These listening patches depend on a qualified isolated tank and a successful dummy-load check. DRIVE goes only to the tank input. Its pickup goes to PICK. Start with HIT down. Set HPF and OPEN for the strike, then watch WASH while cutting BRAKE. OPEN changes the slice, while BRAKE changes what leaves recovery.

Red shows the manual HIT, WASH and BRAKE settings. A lit HIT does not indicate a trigger or safe coil current. A closed return can hide a ringing spring.

**Curation.** Keep for percussion without a sound source. Prove combined drive limits before trying coincident events.

## Compare both fronts

Choose Compact at 9 HP. It saves 7 HP against Play and 3 HP against the 12 HP sketch. KICK follows FIRE in the left stack. Play trades a wider row for a separate approach to each trigger.

**Reject either front if this fails.** Fit both tank leads and alternate dummy FIRE and KICK leads. Close BRAKE on each downbeat with WASH fixed. Reject a crossed trigger, a stalled stroke or overload when the two strikes coincide in a later qualified test.

### Compact · 9 HP · 45.32 × 128.5 mm

Keep DRIVE and PICK together at the top left. The rightmost throw always closes the gate downward. Stagger HPF and OPEN below the bank to leave room for a pinch. Patch left, top to bottom in this order. DRIVE → PICK → IN → FIRE → KICK → WET → MIX. Drop leads straight down.

Proposed 5.08 × HP less 0.40 mm total relief · verify on strip

[White print](Compact-visual_evidence.svg) · [Cut](Compact-cut.svg) · [Plugged](Compact-plugged.svg) · [1:1 sheet](Compact-print.svg)

### Play · 16 HP · 80.9 × 128.5 mm

Separate HIT from the return pair. Bring both tank leads out at the left end of the lower rail so their bend starts below the brake stroke. Patch bottom, left to right in this order. DRIVE → PICK → IN → FIRE → KICK → WET → MIX. Drop leads straight down.

https://doepfer.de/a100_man/a100m_e.htm · Table 1 actual width

[White print](Play-visual_evidence.svg) · [Cut](Play-cut.svg) · [Plugged](Play-plugged.svg) · [1:1 sheet](Play-print.svg)

## Cross-check

Both fronts retain all 13 C19 roles and legends. HPF, OPEN, THRU (WET up / ADD down), HIT, WASH, BRAKE, IN, FIRE, PICK, DRIVE, WET, MIX, KICK.

[Signal flow](../../C19/P092-A.md) · [Instances](../../C19/P092-A.csv) · [Contour paths, grips and track ends](study.json) · [Review](../review.md)

## Margins in mm

Each cell shows the limiting pair and actual / required allowance. Span reports unused reach inside 105 mm. Feature is the checked threshold. A dash means the screen does not apply. See the [model and limits](../../panel-tools/README.md).

| Check | Compact | Play |
| --- | --- | --- |
| adjacent | sBRAKE / neighbour · 0.07 / 0.05 | oDRIVE / neighbour · 0.9 / 0.05 |
| body | iFIRE / support · 0.6 / 0.05 | oDRIVE / support · 1.05 / 0.05 |
| column | iFIRE / iIN · 15 / 13.68 | — |
| drape | iIN / sHIT · 4 / 0.1 | iIN / kOPEN · 16.1736 / 0.1 |
| feature | white / thin · 0.15 / 0.15 | white / thin · 0.15 / 0.15 |
| label | tTHRU WET / tTHRU THRU · 0.65675 / 0.05 | tTHRU WET / tTHRU THRU · 0.65675 / 0.05 |
| legend | tTHRU WET / tTHRU · 0.10485 / 0.05 | tTHRU WET / tTHRU · 0.10485 / 0.05 |
| motion | sBRAKE / sWASH · 4.7 / 0.1 | kHPF / kOPEN · 9 / 0.1 |
| pitch | sBRAKE / sWASH · 11.4 / 9.7 | sBRAKE / sWASH · 19 / 9.7 |
| plug | iIN / sHIT · 3.15 / 0.1 | iIN / iPICK · 1.516 / 0.1 |
| print | white / edge · 0.6 / 0.6 | white / edge · 0.6 / 0.6 |
| reach | sBRAKE / sWASH · 0.4 / 0.1 | iIN / iPICK · 1.516 / 0.1 |
| screw | oMIX / M3-2 · 8.5 / 0.05 | oDRIVE / M3-2 · 8.5 / 0.05 |
| span | sHIT / sBRAKE · 66.92 / 0 | sHIT / sBRAKE · 36.8894 / 0 |
| strip | M3 / rail · 2.475 / 0 | M3 / rail · 2.485 / 0 |
| support | jack shoulders · 90 / 12 | jack shoulders · 69.1 / 12 |
| web | M3-1 / edge · 0.905 / 0.8 | M3-1 / edge · 0.905 / 0.8 |

## Width search

Rear area alone excludes widths below 5 HP. A left plug beside three swept fingers needs at least 5.05 + 10.6 + 22.2 + 5.55 = 43.4 mm across the active row. Even seven sockets fit vertically at 15 mm pitch.
Each trial keeps full-size controls and y positions while compressing x coordinates. A failure rejects only that arrangement.

| HP | Screen | Actual / required mm |
| --- | --- | --- |
| 5 | same bank at reduced pitch, 25.0 mm (architecture/dimensions.mdx · project panel table). iKICK KICK / kHPF fails legend. | iKICK KICK / kHPF · -5.2784 / 0.05 |
| 6 | same bank at reduced pitch, 30.0 mm (architecture/dimensions.mdx · project panel table). iKICK KICK / kHPF fails legend. | iKICK KICK / kHPF · -4.25628 / 0.05 |
| 7 | same bank at reduced pitch, 35.16 mm (Proposed 5.08 × HP less 0.40 mm total relief · verify on strip). iKICK KICK / kHPF fails legend. | iKICK KICK / kHPF · -2.3871 / 0.05 |
| 8 | same bank at reduced pitch, 40.3 mm (architecture/dimensions.mdx · project panel table). sHIT / sWASH fails reach. | sHIT / sWASH · -0.8628 / 0.1 |

### Play at reduced pitch

Same compression and width sources as Compact. The wider drawing keeps the reach and cable separation described above. A clear screen here still needs full print review. None beats the selected width.

| HP | Width in mm | First limiting test or screen result |
| --- | --- | --- |
| 5 | 25.0 | column · iFIRE / iIN · 0 / 13.68 |
| 6 | 30.0 | column · iFIRE / iIN · 0 / 13.68 |
| 7 | 35.16 | column · iFIRE / iIN · 0 / 13.68 |
| 8 | 40.3 | column · iFIRE / iIN · 0 / 13.68 |
| 9 | 45.32 | column · iFIRE / iIN · 0 / 13.68 |
| 10 | 50.5 | column · iFIRE / iIN · 0 / 13.68 |
| 11 | 55.48 | column · iFIRE / iIN · 0 / 13.68 |
| 12 | 60.6 | column · iFIRE / iIN · 0 / 13.68 |
| 13 | 65.64 | column · iFIRE / iIN · 0 / 13.68 |
| 14 | 70.8 | plug · iIN / iPICK · 0.0782 / 0.1 |
| 15 | 75.8 | Clear at this screen only |
