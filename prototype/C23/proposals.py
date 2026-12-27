"""Performance semantics, worked cases and review sheets for one physical option."""
from collections import Counter, defaultdict
from math import exp, log

# Patch, transition, witness expression/result/unit, dominant fault, challenge and criterion.
CASES = {
111:[
("Send four different slow notes to the four inputs. Drop GAIN2 on the second pass while NOW and LAST drive separate filters.",
 "Read old[i] or zero if invalid. Present the new capture on NOW and the read value on LAST. Commit the new value and validity after the pair succeeds.",
 "LAST on second visit to slot 2 = 2 × 1 before replacing with 2 × 0",2,"V",
 "Updating the validity bit too early leaks the new note into both outputs.",
 "Apply 1, 2, 3 and 4 V at unity for one lap, then ground all four for two laps. Reset halfway through another lap.",
 "LAST gives four zeros, then 1/2/3/4 V, then zeros. First four replies after reset are zero. Error ≤50 mV after 2 ms."),
("Play a moving note against a fixed second note. Lift KEEP2 before dropping its gain.",
 "Raised KEEP inhibits only the slot write and valid bit. An empty protected slot still answers zero. Lowering resumes replacement after the next read.",
 "KEEP2 retains 3 through 4 × 0 and 4 × 0.5 visits",3,"V",
 "Contact bounce during a visit replaces a protected reply.",
 "Prime slot 2 at 3 V. Protect for visits at 0 and 2 V, release for 1 V, then revisit at 4 V.",
 "NOW gives 0/2/1/4 and LAST 3/3/3/1 V within 50 mV. No neighboring write is blocked."),
("Send DIFF to a bipolar pan input and repeat a descending interval in a single slot.",
 "Read before replacing every slot. Subtract the two isolated internal monitors continuously, preserving the sign. An empty slot subtracts zero.",
 "DIFF = 1 − 4",-3,"V",
 "Independent DAC changes create a false full-width excursion at the subtractor.",
 "Alternate 4 and 1 V at one address. Repeat with both voices equal at 4 V. Load each tip with 100 kΩ.",
 "After 2 ms DIFF alternates −3/+3 V within 80 mV. Equal voices leave <40 mV. Check simultaneous LDAC and reject excursions >150 mV beyond endpoints lasting >50 µs.")],
112:[
("Set all five faders to 1 V. Arm 2 and 4 for one circuit of the row, then lower the levers and move V2.",
 "Prime all five slots from one complete scan. Up writes PEN on a visit, down preserves. COPY holds the resulting slot. LIVE follows the selected track during the beat.",
 "COPY2 = PEN = 3 while LIVE2 can move to 0",3,"V",
 "Reset can expose a partly refreshed row.",
 "Interrupt the prime after each scan position. Retry at 1 V and arm only 2 and 4 with PEN at 3 V for one lap. Lower both.",
 "COPY repeats 1/3/1/3/1 V within 50 mV. LIVE alone moves with V2. No hybrid row on restart."),
("Use one WIPE edge to restore the next mark without lowering its INK lever.",
 "Coalesce WIPE rises in a single flag. Consume once on the next accepted visit. Sample that fader instead of PEN, even when armed. Held high never repeats.",
 "WIPE at armed slot 4 takes V4 = 1 instead of PEN = 3",1,"V",
 "A level-sensitive clear wipes neighboring cells.",
 "Raise WIPE 2 ms before slot 4 with 4 and 5 armed, keep it high through 5. Use PEN 3 V and both faders 1 V.",
 "COPY4 = 1 V, COPY5 = 3 V within 50 mV. Next lap 4 takes PEN. Retry WIPE on CLK and during reset."),
("Accent every actual PEN capture. Leave two identical notes armed to distinguish a write from a voltage change.",
 "Issue WROTE once for each committed armed sample, even if the new code equals the old. No pulse for priming, skipped cells or failed transfers.",
 "Two successful armed visits × 1 pulse",2,"pulses/lap",
 "An early pulse advertises a failed replacement.",
 "Arm 2 and 4 at constant PEN 3 V for two laps. Interrupt a bus write on the next 2, reset, then repeat with both levers down.",
 "Two 0.95–1.05 ms pulses per successful lap at ≥2.8 V, none on fault, reset or disarmed visits.")],
113:[
("Charge all four taps and stop the clock. Sweep only LOSS4 while a sustained chord is fading.",
 "LOAD high tracks IN in the current cell after the break. Release isolates the source. Each return resistor continues to drain toward its buffered wiper, even when the wheel stops.",
 "4 exp(−0.1 × 1/0.1) at full loss",4/exp(1),"V",
 "Dirt or follower bias dominates the longest tail.",
 "Charge at 4 V for 20 ms per lane. Use LOSS fractions 1, 0.5, 0.25 and 0. Measure from each local release and scan again without LOAD.",
 "At 100 ms, ratios to initial tap ≈0.368/0.607/0.779/1 within 0.05. READ matches its tap within 25 mV after 2 ms."),
("Leave LOAD high, then press all four tails down together with DRY. Release DRY into the still selected step.",
 "DRY overrides LOAD and connects each cell to its own 10 kΩ discharge. Releasing restores its LOSS law immediately. A still-high LOAD recharges only the selected cell.",
 "4 exp(−0.008/(10455 × 105 nF)) upper estimate",4*exp(-.008/(10455*105e-9)),"V",
 "Competing charge and drain leave a pedestal on the selected lane.",
 "Charge at 4 V. Assert DRY for 8 ms with LOAD high, release at stopped slot 2 and lower LOAD 5 ms later.",
 "All taps below 20 mV by 8 ms. Only CELL2 recovers above 3.8 V. Recheck DRY coincident with CLK."),
("Send the four taps to individual voices and MEAN to the master VCA. Change the clock rate without reloading.",
 "Four equal conductances vote on a buffered average regardless of wheel position. LOAD and losses continue independently. Include uncharged cells as zeros.",
 "(4 + 2 + 1 + 0) / 4",1.75,"V",
 "Using the switched bus for the mean imprints the clock on the envelope.",
 "Charge 4/2/1/0 V with losses at minimum. Stop and restart, then increase LOSS1 halfway. Compare simultaneous tap readings.",
 "MEAN within 25 mV of the four measured taps averaged, including through wrap. Check for >25 mV clock steps.")],
114:[
("Set DUB2 halfway and DUB3 to zero. Fade in a 4 V note over three visits and freeze it with HOLD.",
 "Read x before computing y = x + w(IN − x). Drive OLD = x and LOOP = y. HOLD or zero gives y = x exactly, full gives IN. Commit only the accepted result.",
 "4 × (1 − 0.5³)",3.5,"V",
 "Low-weight arithmetic creeps at zero or stalls before the target.",
 "Start from zero at 4 V, use calibrated half weight for three visits, then HOLD. Repeat at zero and full.",
 "LOOP = 2/3/3.5/3.5 and OLD = 0/2/3/3.5 V within 60 mV. Zero weight changes no stored bits."),
("Overdub a complete phrase, regret the second pass halfway through it and pulse UNDO. Listen at the next downbeat.",
 "At lap start save the whole pre-lap row. A pending UNDO at the next boundary reinstates that snapshot once before OLD. Suppress writes for the restored lap, invalidate the snapshot and consume the request. HOLD blocks overdubs but permits recall.",
 "Restore second-lap start = 0 + 0.5 × 4",2,"V",
 "A rolling backup mixes positions from two different passes.",
 "Make five 2 V cells. Replace with 4 V, request UNDO on slot 3 and hold through wrap. Overdub 1 V on the following lap.",
 "All five restored OLD and LOOP readings are 2 V within 60 mV for one full lap. No second recall without a fresh edge and valid history."),
("Raise ODD and hear each overdub twice. Lower it halfway through an answering lap.",
 "Latch ODD only at slot 1. First lap is odd. Up inhibits even-lap writes, down allows every lap. Parity advances on every wrap including HOLD. OLD is still read each visit.",
 "With w = 0.5, visits 1–3 yield 2, 2, 3",3,"V",
 "A live parity switch can split the answer into recorded and protected halves.",
 "Use 4 V at half setting. Lower ODD halfway through lap two then leave it down. Repeat with HOLD throughout lap one.",
 "Laps 1–4 give 2/2/3/3.5 V on every slot within 60 mV. Held first lap plus even second lap leaves zero through lap two.")],
115:[
("Feed a ramp and give H4 a longer window than its beat. Listen to SHUT while the wheel wraps.",
 "After clock blanking start the selected aperture. First threshold crossing latches closure until a new beat. A new CLK drops TRACK first, producing one closure even when the deadline was later. SCAN follows the address throughout.",
 "10 V/s × 0.050 s at an early cut",.5,"V",
 "Propagation through wrap briefly opens two cells or produces a second close.",
 "Start a 10 V/s ramp at clock 4. Use maximum OPEN4 and clock again after 50 ms. Sweep through equality of deadline and next clock.",
 "H4 freezes at 0.50 V ±25 mV. H1 alone moves after blank. Exactly one SHUT at the cut, none for an already closed cell."),
("Turn LAG until short beats disappear, then lengthen a beat to catch the end of the same ramp.",
 "Start a separate delay ramp after blank. Crossing enables the aperture ramp. End of beat clears both latches. If no tracking began, retain the cell and suppress SHUT. SCAN still selects the retained tap.",
 "0.7 ms blank + 100 ln(2) ms lag at midpoint",.7+100*log(2),"ms",
 "A stale delay fires in the next beat or a runt opening escapes closure detection.",
 "Measure delay near midpoint. Alternate 40 and 150 ms intervals at minimum OPEN. Sweep the end through the measured delayed onset.",
 "Short beat gives no capture or SHUT. Long beat opens around 70 ms (±12 ms), closes once 14–24 ms later. Characterize the ±50 µs coincidence band before accepting timing."),
("Patch AIR to another VCA. Compare its gate to motion at each hold tip through early and natural closures.",
 "Derive AIR from the same TRACK that gates the four cells. It falls for the blank interval even if adjacent beats both cut tracking short. SHUT marks each fall.",
 "50 ms beat less a nominal 0.7 ms blank",49.3,"ms",
 "An OR of drifting address signals bridges the boundary and conceals a retrigger.",
 "Apply 50 ms beats with every OPEN at maximum. Load AIR, SHUT and SCAN. Repeat at minimum aperture.",
 "AIR high 49.0–49.5 ms on each cut beat, low between, one SHUT per falling edge. Compare actual switch conduction to AIR within 10 µs.")],
}

NAMES={111:"Carbon",112:"Stencil",113:"Patina",114:"Palimpsest",115:"Glasshouse"}


def study(n,v):
    patch,state,formula,value,units,risk,procedure,criterion=CASES[n][("Core","A","B").index(v)]
    inputs,route,topology,outputs,gesture,voices={
        111:("input buffers","Select the current attenuated lane","SPST bank, SAR capture, four valid bits and registers","NOW and LAST","Drop one gain without silencing its old reply",["New attenuated sample","Same address before replacement"]),
        112:("PEN","Separate live and stored contours","Independent SPST scan and live banks, SAR and five registers","LIVE and COPY","Disarm a written note while sliding its live reference",["Post-visit register"]),
        113:("IN","Read four continuously fading taps","Switched capacitors with buffered regenerative bleed","CELL1–4 and READ","Change one tail with LOAD patched",[]),
        114:("IN","Interpolate into one addressed memory","Five independent weight channels, SAR and paired monitors","LOOP and OLD","Keep an untouched slot between two moving weights",["After write decision","Before write decision"]),
        115:("IN","Expose one tap for a bounded time","Latched RC aperture, four track switches and separate read bank","H1–4, SCAN and SHUT","Contrast two neighboring apertures",[]),
    }[n]
    if v=="B":
        outputs+={111:", DIFF",112:"",113:", MEAN",114:"",115:", AIR"}[n]
    return dict(patch=patch,state=state,example=(formula,value,units),inputs=inputs,route=route,
                outputs=outputs,gesture=gesture,topology=topology,voices=voices,
                timing="20 ms minimum period, high and low each ≥2 ms. A stopped clock retains the address.",
                experiment=dict(risk=risk,procedure=procedure,criterion=criterion))


def behavior(b):
    n=b.num
    reset={
        111:"Clear all four samples and valid flags. Lamps, selects and monitors idle until visit 1.",
        112:"Cancel pending work. After release scan all five V tracks into a fresh shadow row, then publish all five together. Leave LIVE and COPY zero until visit 1.",
        113:"Inhibit tracking and discharge all four via separate dump resistors. LOAD may resume after first visit.",
        114:"Clear row, lap count and history including pending flags. First accepted visit starts odd lap 1.",
        115:"Abort both tracking and any delayed start. Clear the close timer and drain all four. No intended reset pulse."
    }[n]
    simultaneous="RST above all. "
    if b.cpu:
        simultaneous+="Take qualified gate levels or queued requests before the same timestamp CLK. Require levers stable for 8 ms. A bouncing lever retains its preceding state. "
        if n==112 and b.a: simultaneous+="WIPE overrides INK and coalesces until consumed."
        if n==114 and b.a: simultaneous+="UNDO at slot 1 precedes HOLD and input. Without a previous lap consume and ignore it."
        if n==114 and b.b: simultaneous+="Latch lever at wrap before applying HOLD."
    elif n==113:
        simultaneous+=("DRY before LOAD. " if b.a else "")+"Clock blanks the charge path while changing lanes. Sample the continuing level after blank."
    else:
        simultaneous+="Clock breaks tracking before selection. Natural and forced closing share one falling edge. A deadline within ±50 µs of a new clock is a physical race to test."
    proc=None
    if b.cpu:
        pins={111:"L1–4 GPIO6–9"+(", KEEP1–4 GPIO11–14" if b.a else ""),
              112:"L1–5 GPIO6–10, INK1–5 GPIO11–15, R1–5 GPIO16–20, PENEN GPIO21"+(", WIPE GPIO2" if b.a else ", WROTE GPIO22" if b.b else ""),
              114:"HOLD GPIO2, L1–5 GPIO6–10, WEIGHT1–5 ADC0–4 GPIO40–44"+(", UNDO GPIO3" if b.a else ", ODD GPIO11" if b.b else "")}[n]
        proc=(pins+". CLK/RST GPIO0/1, CNV/SCK/BIT GPIO23/24/25, SDA/SCL GPIO26/27, ALLOW GPIO28, SAR_RUN/RVS GPIO29/30, AVCheck ADC7 GPIO47, DA monitor GPIO45"+
              ("" if n==112 else ", DB monitor GPIO46")+
              ". 48 MHz control proposal, 2 ms update deadline, 16 KiB state budget. Use the conversion, watchdog and SWD sequence in evidence.md. No firmware.")
    return dict(timing=b.details["timing"]+(" Require 2 ms after accepted edge for stable outputs. Hold analog source steady through +0.5 ms." if b.cpu else " Allow 0.5–1 ms blank on every clock and ≥2 ms tracking for a settled DC acquisition."),
                startup=("Isolate, test converters, wait for stable controls. Restart after 250 ms stable rails and 10 ms low clock." if b.cpu else "Disregard outputs during READY ramp. Require stable rails for 250 ms and a low clock for 10 ms. Address 4 parked until 1.")+" Apply reset semantics on power-up.",
                reset="Hold RST high ≥20 ms, wait ≥10 ms with CLK low after release. "+reset,
                simultaneous=simultaneous.strip(),
                clipping=("Saturate calibrated captures at 0 and 5 V. Use unipolar slow CV only. " if b.cpu else "0–5 V operating range. No hard limiter at 5 V. Out-of-range values may propagate and saturate near protected rails. ")+
                         "Exclude 12 V gates. After overload disconnect, reset and re-prime.",
                inactive=("Unaddressed slots retain bits. ALLOW low opens DAC switches into 1 MΩ returns. " if b.cpu else "Unselected track gates open. Individual taps remain live, selection bus returns through 1 MΩ during break. ")+
                         {111:"LAST is zero for an empty slot.",112:"An unarmed slot ignores PEN.",113:"Loss continues with no clock.",114:"HOLD preserves the stored row during visits.",115:"Hold droop continues after SHUT."}[n],
                failure=("Stage only after RVS ready, 32 local clocks and two in-band AVCheck samples within 300 µs. Missing ACK, bad monitor, interrupted frame or queue overflow aborts commit and drops ALLOW and lamp/select outputs. A repeated valid word has no freshness tag and may commit stale data. Dead logic may leave the last value." if b.cpu else "Missing clock stops selection, not analog time. Slow supply dips can miscount or leave retained charge. Ignore outputs on rail loss."),
                recovery=("Require explicit reset and repeat isolated converter checks before accepting another edge." if b.cpu else "Restore both rails then reset with clock low. Verify discharged taps and first address before reconnecting destinations."),
                impedance="Signal source ≤100 Ω into 1 MΩ. Gate shunt 100 kΩ with hysteresis. One load ≥100 kΩ and cable ≤500 pF per jack.",
                depth_with_cable="Front controls and high impedance nodes, rear power and timing. 10 + 1.6 + 12 + 1.6 + 18.1 mm mated estimate plus ≈10 mm bend ≈53 mm. Engagement and cable uncertain.",
                processing=proc)


def counts(r):
    pop=r["population"]
    channels=pop["channels"]
    mpns=Counter()
    for line in pop["lines"]:
        mpns[line["mpn"]]+=line["qty"]
    return mpns, [len(channels)]+[sum(len(a[k]) for a in channels) for k in ("used","unused","bypass")]


def budgets(row,b):
    mpns,_=counts(row)
    amps=mpns["OPA4197IPWR"]
    mux=mpns["TMUX6112PWR"]
    compare=mpns["LM393BIPWR"]
    overhead=20+30*int(b.cpu)+2*int(b.num==112)
    plus=6*amps+.025*mux+compare+overhead+5
    minus=6*amps+.025*mux+5
    calculations=[]
    def add(subject, formula, value, unit, basis):
        calculations.append(dict(subject=subject,formula=formula,result=round(value,7),units=unit,assumptions=basis))
    add("Worked visit",*b.details["example"],"Ideal values for the patch below")
    add("Positive rail",f"6×{amps} + 0.025×{mux} + {compare} + "+("20 + 30 + 2" if b.num==112 else "20 + 30" if b.cpu else "20")+" + 5",plus,"mA","Allocated ceilings in evidence.md, no continuous faults")
    add("Negative magnitude",f"6×{amps} + 0.025×{mux} + 5",minus,"mA","Includes unused sections and load allowance")
    add("Hot positive reserve", "96 − positive demand − 12/1.485",96-plus-12/1.485,"mA","One grounded short, excludes inrush and capacitive peaks")
    add("One output fault","24²/1485",24**2/1485,"W","Opposing rail fault, check 0.5 W derating")
    add("Cable pole","1515 × 500 pF",.7575,"µs","Fast path, verify full loop stability separately")
    if b.cpu:
        add("Input scale","6 × 4096 / 65536",6*4096/65536,"mV/code","Bipolar default, subtract 32768 codes before calibration")
        add("Input fault margin","15 − 12",3,"V","Protected input, even with reference at zero. Verify transients and return continuity")
        add("Acquisition time","12 × 1.515 kΩ × 1.05 nF",12*1.515*1.05,"µs","External RC only. Qualify internal settling within 200 µs")
        add("AVDD monitor pole","25.5255 kΩ × 1.05 nF",25.5255*1.05,"µs","Fast dips may escape sampled supervision")
        add("DAC ideal scale","5000 / 65536",5000/65536,"mV/code","Twofold buffer, before offset and loading")
        add("Paired bus reserve","2000 − 300 − 153/0.4 − 250",1067.5,"µs","300 µs sample, three writes and one status read, 250 µs guards, monitors and compute")
        if b.num==111:
            add("Maximum wiper attenuation","5000 × 3355/(990000+3355)",5000*3355/993355,"mV","3 kΩ source plus assumed 355 Ω switch")
            if b.b:add("Difference ratio error","5 × (1.001/0.999 − 1) × 1000",5*(1.001/.999-1)*1000,"mV","One subtractor arm ratio, test both arms and offsets")
        if b.num==112:
            add("Prime reservation","5 × 300",1500,"µs","Five independent conversions, publish only after slot five")
            add("Double wiper loading","5000 × 3000/(495000+3000)",5000*3000/498000,"mV","During WIPE or concurrent reads, two 990 kΩ returns")
        if b.num==114:
            add("Weight settling","12 × 4.30 kΩ × 10.5 nF",541.8,"µs","13.01 kΩ total track chain, 1.01 kΩ isolation, require 1 ms stable")
            add("Protected endpoint","4095 × 0.01",40.95,"codes","Calibrated 1% dead bands at both ends")
    else:
        add("Break pulse","0.7 × 100 kΩ × 10 nF",700,"µs","Typical coefficient. Check 500–1000 µs and wrap before release")
        add("Acquisition","(1515 + 355) × 105 nF",196.35,"µs","355 Ω provisional switch bound. At least 2 ms on-time")
        add("Discharge","(10100 + 355) × 105 nF",1.097775,"ms","Worst modeled reset pole. RST high ≥20 ms")
        if b.num==113:
            add("Half loss","1 MΩ × 100 nF / 0.5",200,"ms","Ideal exponential. End resistance and leakage limit minimum loss")
            add("Long tail error","2 nA / 95 nF",21.05263,"mV/s","Leakage scenario, separate from intended bleed")
        else:
            add("Aperture limits","−100 ln(1 − 5/6)",100*log(6),"ms","Upper ideal. Low end 18.23 ms. Each ramp restarts from discharge")
            add("Close pulse","0.7 × 37.4 kΩ × 10 nF",261.8,"µs","Expect 210–330 µs, verify loaded")
            add("Drift over one example beat","2 nA × 0.25 s / 95 nF",5.263158,"mV","250 ms example. Longer periods increase droop")
    return calculations


def table(headers,rows):
    def line(values):
        return "| "+" | ".join(str(s).replace("|","∣") for s in values)+" |"
    return "\n".join([line(headers),line(["---"]*len(headers)),*(line(values) for values in rows)])


def event_flow(b):
    """Show the decision points within the mixed-signal block independently of the board graph."""
    detail={
        111:[
            'I["IN1–4 · buffers"] --> F["GAIN1–4 dividers"] --> M["One active switch"]',
            'M --> S["SAR sample"] --> A["New word"] --> N["DAC A ×2 · NOW"]',
            'R["Four slots and valid flags"] -->|read first| P["Old or zero"] --> L["DAC B ×2 · LAST"]',
            'A --> W["Commit after paired output"] --> R',
            'T["CLK and RST · scheduler"] --> M',
            'T --> R'],
        112:[
            'V["V1–5 tracks"] --> L["Live switches"] --> Y["LIVE"]',
            'V --> S["Independent reset and write bank"]',
            'P["PEN buffer"] --> S --> Q["SAR"]',
            'Q --> B["Five-word prime"] -->|all or none| M["Five cells"]',
            'Q --> W["Write decision"] --> M --> D["DAC A ×2 · COPY"]',
            'I["INK1–5"] --> W',
            'T["CLK and RST"] --> L',
            'T --> S'],
        113:[
            'I["IN buffer"] --> S["Four gated 1.5 kΩ feeds"] --> C["Four 100 nF cells"]',
            'C --> F["Four local followers"] --> O["CELL1–4"]',
            'F --> B["LOSS1–4 tracks and followers"] -->|1 MΩ each| C',
            'F --> M["Read switches"] --> R["READ"]',
            'T["CLK and RST · wheel"] --> M',
            'T --> G["One-hot after blank"] --> S',
            'L["LOAD"] --> G',
            'T --> Z["Four 10 kΩ dumps"] --> C'],
        114:[
            'I["IN buffer and SAR"] --> X["Interpolate or bypass"]',
            'V["DUB1–5 · ADC0–4"] --> X',
            'H["HOLD"] --> X',
            'T["CLK and RST · lap state"] --> R["Read slot before replacing"]',
            'R --> D["DAC B ×2 · OLD"]',
            'R --> X --> A["DAC A ×2 · LOOP"]',
            'X -->|commit on success| R'],
        115:[
            'T["CLK and RST"] --> B["Break and select"] --> M["Read bank"] --> Y["SCAN"]',
            'O["OPEN1–4"] --> P["Threshold selector"] --> R["RC crossing and done latch"]',
            'B --> P',
            'R --> G["TRACK during valid aperture"]',
            'G --> S["One selected charge gate"]',
            'I["IN follower"] --> S --> C["Four 100 nF cells and followers"] --> H["H1–4"]',
            'C --> M',
            'G -->|fall| Q["Timer and startup mask"] --> Z["SHUT"]'],
    }[b.num]
    if b.num==115 and not b.a:
        detail.append('B -->|after blank| R')
    changes={
        "P111-A":['K["KEEP1–4"] -->|inhibit write only| W'],
        "P111-B":['N -->|plus| X["Difference amplifier"]','L -->|minus| X --> U["DIFF"]'],
        "P112-A":['C["WIPE latch"] -->|choose current track| S','C -->|priority| W'],
        "P112-B":['W -->|successful PEN commit| E["WROTE"]'],
        "P113-A":['A["DRY"] -->|veto| G','A -->|force| Z'],
        "P113-B":['F -->|four 51 kΩ arms| A["MEAN follower"]'],
        "P114-A":['U["UNDO"] --> B["Boundary snapshot restore"] --> R','B -->|protect restored pass| X'],
        "P114-B":['E["ODD"] --> T','T -->|even lap veto| X'],
        "P115-A":['B -->|after blank| L["LAG threshold and delay latch"] -->|if beat remains| R'],
        "P115-B":['G --> A["AIR buffer"]'],
    }
    return "\n".join(["```mermaid","flowchart LR",*("  "+x for x in detail+changes.get(b.key,[])),"```"])


def report(r,b):
    key=r["key"]
    r["behavior"]=behavior(b)
    r["calculations"]=budgets(r,b)
    d=r["diagram"]
    p=r["population"]
    e=r["experiment"]
    out=[f"# {key} · {NAMES[b.num]}", "**Proposal on physical hold. Hardware tests NOT RUN.** One population for Compact and Play.",
         r["patch"],"## Playing states",b.details["gesture"]+". "+b.details["state"],
         table(["Event","Response"],((k.replace("_"," ").capitalize(),v) for k,v in r["behavior"].items() if v)),
         "## Signal flow",event_flow(b),"### Board interfaces"]
    mermaid=["```mermaid","flowchart LR"]
    for block in d["blocks"]:
        mermaid.append(f'  {block["id"]}["{block["board"]} · {block["purpose"]}"]')
    buses=defaultdict(list)
    for edge in d["edges"]:
        pair=(edge["source"],edge["destination"])
        if edge["signal"] not in buses[pair]:
            buses[pair].append(edge["signal"])
    for (src,dst),signals in buses.items():
        mermaid.append(f'  {src} -->|"{", ".join(signals)}"| {dst}')
    out.append("\n".join(mermaid+["```"]))
    out.append(table(["Block","Board","Domain","Purpose","Behavior","Topology"],([x[k] for k in ("id","board","domain","purpose","behavior","topology")] for x in d["blocks"])))
    out+=["## Front contract",table(["Stable ID","Print","Role","Function","Range","Normal or inactive","Load","Up / down or lamp"],
          ([c["id"],c["label"],c["role"],c["function"],c["range"],c["normal"],c["load"]," / ".join(c["states"]) or c["lamp"] or "—"] for c in r["controls"]))]
    out+=["## Calculated limits",f"[Circuit derivation and component decisions](evidence.md#{NAMES[b.num].lower()}) · [Common limits](evidence.md#interfaces) · [Timing](evidence.md#{'sampled-controls' if b.cpu else 'analog-time'})",
          table(["Check","Expression","Calculated","Assumptions"],([x["subject"],x["formula"],f'{x["result"]:.5g} {x["units"]}',x["assumptions"]] for x in r["calculations"])),
          "## Falsifying experiment",f'**Largest risk** · {e["risk"]}',e["procedure"],f'**Pass condition** · {e["criterion"]}',
          "## Interconnect and allocation",
          table(["From","To","Signal","Type","Pair"],([x["source"],x["destination"],x["signal"],x["kind"],x["link"] or "local"] for x in d["edges"])),
          table(["Package","Occupied terminals and functions","Parked","Bypass"],([x["instance"],*( " · ".join(c["slot"]+" "+c["function"] for c in x[k]) or "—" for k in ("used","unused")),", ".join(x["bypass"])] for x in p["channels"])),
          "## Separate hardware",table(["Category","Item","Qty"],([x["category"],x["description"],x["qty"]] for x in p["extras"])),
          "## Proposed population", f'{p["fitted"]} physical instances. [Expanded CSV with terminals, order evidence and gaps]({key}.csv) · [Full records](records.json). Count each CSV instance once.']
    return "\n\n".join(out)+"\n"


def summary(rows):
    lines=[]
    for row in rows:
        p=row["population"]
        mpns,channels=counts(row)
        key=row["key"]
        issues=sorted({l["order_code"] for l in p["lines"] if any(g["field"] not in ("application","assembly","warm insulation") for g in l["gaps"])})
        rails=[str(round(item["result"],3)) for item in row["calculations"][1:3]]
        highlights=", ".join(f"{name} ×{mpns[name]}" for name in ("OPA4197IPWR","TMUX6112PWR","SN74HC132PWR","ADS8689IPWR","DAC80502DRXR") if mpns[name])
        lines.append([f"[{key}]({key}.md)",len(row["controls"]),p["fitted"],len(p["lines"]),len(p["links"]),"/".join(map(str,channels)),highlights,", ".join(issues)," / ".join(rails)])
    return """# Five ways to remember a voltage

Choose a version to read its patch, simultaneous events, calculations, failure test, channel assignments and proposed parts. Carbon remembers an earlier lap. Stencil puts a live row beside a written one. Patina loses voltage continuously. Palimpsest stores a weighted replacement. Glasshouse closes a window on a moving input.

**Physical hold · hardware tests NOT RUN.** Every option is a separate quantity-one design shared by both proposed fronts. Each line still requires assembly review. The identity column flags additional source or terminal gaps. No stock or performance claim.

"""+table(["Version","Front","Fitted","Open lines","Pairs","ICs/used/parked/bypass","Selected packages","Evidence to revisit","± rail magnitudes mA"],lines)+"""

[Design and sourcing decisions](evidence.md) · [D23 interface table](interfaces.csv) · [Complete records](records.json) · [Recipe plans](recipes.json)

Keep the source ID if shortening a legend. Up and down are physical switch positions. Swap track terminals 1 and 3 on inverted faders to retain the upward action. Lamps show the selected stage, including the parked fourth address on the analog instruments. No separate indicators, rods, optional fittings, alternates, sockets or DNP items are assumed.

Regenerate with `python3 -B prototype/C23/build.py` from the project root. This calls the shared recipe API and reuses the reviewed C01 storage identity and C22 part, interface and wiring helpers. The event cases and circuit obligations live here. With the [panel dependencies](../panel-tools/README.md) installed, pass `--panel` to test.py to check part profiles and directed signal paths for D23. Run these checks on generated files.

```sh
python3 -B prototype/C23/build.py --check
python3 -B prototype/C23/test.py
python3 prototype/circuit-tools/test.py
python3 prototype/shared/check.py --circuit C23
```
"""
