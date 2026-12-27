"""Operating hypotheses for a single option. Voltages are at the receiving amplifier."""
from math import pi, log10, sqrt

def study(key):
    n=int(key[1:4])
    version=key.split('-')[1]
    a,b=version=='A',version=='B'
    calc=[]
    def number(label,formula,value,unit,conditions):
        calc.append(dict(subject=label,formula=formula,result=round(value,6),units=unit,assumptions=conditions))

    if n==36:
        patch='Patch EVEN and ODD into separate monitor channels. Send a 200 Hz cosine at 5 V peak, isolate H3 in OUT and move DRIVE below centre without disturbing H2.'
        note=('With X empty at unity, ' if b else 'At unity, ')+'S = 1.25(1 + cos 2ωt). Subtract its DC and double with opposite sign. Z on the second product cancels 3x/16 only for the calibrated amplitude. The root coefficient at O is 1.875A − 0.075A³, with third coefficient −0.025A³. Tap a single product and the 200 Hz term remains, hence the separate cancel divider. No input gives +2.5 V at E, a deliberate DC consequence. Keep DC out of a loudspeaker path.'
        number('Odd third','−10 × 5³ / 400',-3.125,'V peak','ideal 5 V cosine')
        number('Leakage at reduced drive','1.875×4 − 0.075×4³',2.7,'V peak','4 V after drive')
        number('Cancellation sensitivity','abs(1.875 − 0.225×25) × 0.05',.1875,'V peak','first order root leak for 1% amplitude error')
        number('Multiplier offset exposure','10 × 0.02 × 10',2,'V','single product error at rated ±15 V, not a lower rail guarantee')
        timing='Continuous products. Use 50–1000 Hz sine trials after 1 s for bias. 1 MHz typical multiplier bandwidth is not cancellation bandwidth.'
        simultaneous='DRIVE and D-CV add in dB. Drawbars change only OUT, so the direct spectrum stays audible.'
        inactive='Silencing ROOT cannot null leakage in O. Silence at IN still produces even DC.'
        clipping='Constrain |x| and |y| to 5 V for isolation. At 7 V equal peaks O reaches −21.175 V ideal and the output saturates.'
        recovery='Centre DRIVE, reduce input to 4 V and verify both products recover before recalibrating.'
        exp=('Two-percent full-scale product error can swamp a quiet partial.','Sweep 4–5 V at 200 Hz with DRIVE calibrated, record DC and FFT independently at E and O.','At 5 V the 400 and 600 Hz lines respectively exceed the root by 12 dB. At 4 V expect the O root above the third.')
        if a:
            patch+=' Start FREE, switch to AUTO and lower the sine to 4 V peak for a sustained note.'
            note+=' AUTO uses the square before offset removal as a mean-square sensor. The loop adds 0.2(mean S − 1.25) to EC, scaled by 1 MΩ/(1 MΩ + 4.7 kΩ) at the switch. The two equal sensor poles predict underdamped settling. Keep FREE for fast articulation. At silence the correction approaches +5 V and gain about 2.4×, so a sudden new note may clip until both sensors catch up.'
            number('Local loop gain','ln(10) × 0.2 × 2 × 1.25 / 0.66',1.74438,'ratio','at target with ideal closed throw, two 1 s lags')
            number('Residual amplitude variation','1/(1+1.74438)',1/2.74438,'fraction','small slow changes, DC only')
            timing+=' Budget 6 s to approach the new mean. X5R bias changes both time constants.'
            simultaneous+=' AUTO counteracts slow DRIVE changes too. The sensor continues tracking in FREE.'
            recovery+=' Discard the first 6 s of reacquisition.'
            exp=('The first loud note after silence overloads the polynomial.','Step 5→4 V, then silence for 8 s and reapply 5 V. Compare FREE with AUTO.','At 6 s AUTO cuts root leakage by at least 30% relative to FREE after the down step. No persistent rail sticking after the restart.')
        if b:
            patch=('Leave X empty. With D-CV at zero and DRIVE at unity, feed a 200 Hz cosine at 5 V peak. Check 400 Hz on EVEN and 600 Hz on ODD. '
                   'Keep both taps wired, ROOT and H3 down and H2 up. Reduce the driven 200 Hz voice to 2 V peak before connecting X. '
                   'Patch a 310 Hz cosine at 4 V peak to X. Listen for 110 and 510 Hz on EVEN, then swap H2 for H3 and turn DRIVE down. '
                   'Unplug X before restoring the first voice to 5 V peak.')
            note+=(' A 1.5 kΩ normal limits plug overlap and loads x by about 0.15% into 1 MΩ. '
                   'With X patched, x is the driven IN signal and y from X replaces one factor. E = 2.5 − 0.2xy and O = 1.875x − 0.1x²y in volts. '
                   'Opposite peaks make the terms in O add. At 50 ms the two cosines reach their opposite peaks. '
                   'The separate 5 V × 4 V calibration predicts 2 V per sideband on EVEN only. ODD can clip internally even with H3 down. '
                   'Exclude ODD and OUT from that measurement and check EVEN for coupled distortion. Use the reduced level for playing.')
            number('EVEN-only calibration','2 × 5 × 4 / (2 × 10)',2,'V peak','each 110 and 510 Hz line, ideal bench calculation only')
            number('Overload demand','1.875 × 5 + 0.1 × 5² × 4',19.375,'V','ideal O at 50 ms in the EVEN-only case, beyond either rail')
            number('Cross sideband','2 × 2 × 4 / (2 × 10)',.8,'V peak','each 110 and 510 Hz line on E at playing levels')
            number('Cross ODD bound','1.875 × 2 + 0.1 × 2² × 4',5.35,'V peak','ideal worst case over all phases at playing levels')
            number('X grounded','1.875 × 2',3.75,'V peak','linear feedthrough at O at playing level')
            simultaneous+=' Keep D-CV at zero or compensate DRIVE to hold the driven first voice at or below 2 V peak with X patched.'
            inactive+=' A grounded X gives +2.5 V at E and 1.875x at O. Removing the plug restores y = x.'
            clipping='For play, limit x to 2 V peak and X to 4 V peak. E spans 0.9 to 4.1 V and O reaches ±5.35 V ideally. A 5 V first voice with X driven can saturate ODD.'
            recovery='Mute, reduce x to 2 V peak, remove X and check recovery at both taps before recalibrating with X empty.'
            exp=('The cross term reinforces the linear correction and can saturate ODD.',
                 'At unity with X empty, reduce the 200 Hz voice to 2 V peak before connecting the 4 V peak 310 Hz voice to X. Record both taps, then ground X and unplug it at unchanged drive.',
                 'Each 110 and 510 Hz line on EVEN exceeds the 400 Hz spur by 10 dB. ODD stays unclipped at playing levels. Grounding X leaves the 200 Hz root on ODD and unplugging restores 400 Hz on EVEN.')
    elif n==37:
        patch='Use a busy loop and patch both edge CVs. Raise LOW past HIGH with two fingers, then reopen while monitoring BAND. Mix REST back in at equal gain.'
        note='Let g = 10^(−EC/0.66), k = g/(20 kΩ × 1 nF), f = k/2π. Each pass W = s/(s+kL) × kH/(s+kH). SLOPE blends W and W² as complex voltages. The intermediate settings can cancel by phase. A shared shift multiplies both edges. Crossing the edges gives finite rejection, never a hard mute. REST uses the selected instantaneous voltage, avoiding the phase error of separately tuned reject filters.'
        number('Unity-cell corner','1/(2π × 20000 × 1 nF)',1/(2*pi*2e-5),'Hz','1 nF C0G nominal')
        number('Open centre','1/(1+100/1600)',16/17,'V/V','100 Hz lower and 1600 Hz upper at 400 Hz')
        number('Reversed steep','(1/17)²',1/289,'V/V','same tone and swapped edges')
        number('Worst slow decay','1/(2π × 7958 × 10^(−1.4/0.66))',1/(2*pi*7958*10**(-1.4/.66)),'s','one pole at maximum EC')
        timing='Allow 40 ms after a sweep at the slow end. Use 0–5 V faders and ±0.5 V modulation. The extreme control interval is 0–1.4 V.'
        simultaneous='Low and high set independent real poles. They never exchange identities. SHIFT remains common.'
        inactive='Dry silence discharges the integrators. Closing the window leaves most of the source in REST.'
        clipping='Limit to 4 V peak sines. The triangle bound for dry minus band is 8 V. Fast steps can exceed the sine bound.'
        recovery='Back off CV, allow five slow time constants and verify unity residual reconstruction.'
        exp=('Phase rotation lifts REST above its expected peak.','Use a 400 Hz sine with edges at 100 and 1600 Hz. Swap, repeat at both SLOPE stops, then sweep 40 Hz–10 kHz.','Swapping costs at least 16 dB at shallow slope and 32 dB at steep. Matched 100 kΩ loads reconstruct dry within 4% below 2 kHz.')
        if a:
            patch+=' Select OUT to listen to both excluded regions, then PASS to return to the window.'
            note+=' OUT takes raw low from pole 1 and independent high from pole 5. A passive average avoids doubling gain when the edges reverse. Both sources are isolated from the switch by 4.7 kΩ. The empty interval pulls toward zero and may click.'
            number('Outer split centre','0.5 × (1/(1+4j) + 1/(1−4j))',1/17,'V/V','400 Hz, 100/1600 Hz, before contact loading')
            simultaneous+=' OUT ignores SLOPE but both series sections continue running.'
            exp=('Reusing the series high tap would suppress the wrong outer band.','Set 100/1600 Hz. Compare OUT at 20, 400 and 8000 Hz while sweeping SLOPE.','Each outer tone exceeds centre by 12 dB or more. SLOPE changes OUT by under 1 dB.')
        if b:
            patch+=' Raise LOCK on a narrow opening, move both sliders, then transpose the frozen window with SHIFT.'
            note+=' TRACK is the inverted gate. Both source resistors feed the switches, both drains see 20 nF each and a local guarded follower. The post-hold shift is deliberately outside the memories. Require a low interval after power-on, because a high gate on insertion can trap arbitrary charge.'
            number('Acquisition to 0.1%','ln(1000) × (1 kΩ + 250 Ω) × 21 nF',181.33,'µs','250 Ω assumed switch bound, confirm at low rails')
            number('Hold error','(20 + 20 + 60) pA × 0.1 s / 19 nF',.526316,'mV','room-temperature switch, input and board allocations')
            number('Hot input alone','15 nA × 0.1 s / 19 nF',78.947,'mV','full-temperature amplifier bound, fails precision hold')
            timing+=' Acquire low for ≥1 ms, hold ≤100 ms at room temperature. A 1 pC kick on 19 nF adds 53 µV. Longer holds may drift.'
            simultaneous+=' A moving edge at closure stores the instantaneous value, with skew to measure.'
            recovery+=' Drop LOCK for 1 ms or longer to refresh both capacitors.'
            exp=('Leakage destroys interval agreement when warm.','Step both edge sources after LOCK and sweep SHIFT during a 100 ms hold. Repeat at 25 and 50 °C.','At 25 °C hold drift below 5 cents per channel and relative shift error below 10 cents. Record the first hot failure.')
    elif n==38:
        patch='Feed a 4 V peak saw. Move BREATH toward air, tune the three bands, then move SIZE through its click with SCALE patched and F3 untouched.'
        note='Each B/source = 0.1ks/(s² + dks + k²) with k = 10^(−EC/0.66)/(20 kΩ × 1 nF). EC bases 1, 0.8 and 0.6 V come from −5, −4 and −3 V. Damping d = 10^(−(0.5 − 0.05 WIDTH)/0.66). The three frequency pairs share their own silicon with their damping cell. The fourth section is grounded. A shared damping bus sets bandwidth, so WIDTH also changes peak level. Separate dry and noise positions remain continuous on the fixed generator.'
        number('F1 at centre','7957.75 × 10^(−0.75/0.66)',7957.75*10**(-.75/.66),'Hz','all three faders 2.5 V, SIZE and SCALE zero')
        number('Peak ratio','10^(0.2/0.66)',10**(.2/.66),'ratio','equal fader voltages')
        number('Aligned peak ceiling','4 × 0.1 × 10^(0.5/0.66)',.4*10**(.5/.66),'V peak','three equal peaks averaged, sine only')
        number('Decay to 1%','ln(100) × 5.723 / (π × 121)',.06934,'s','slowest 121 Hz, narrowest band')
        timing='White pulses near 100 kHz, 4.7 kΩ × 1 nF low pass at 33.9 kHz and 1 MΩ × 100 nF high pass at 1.59 Hz. Allow 1 s after power or source changes.'
        simultaneous='Colliding peaks add coherently, making the 1/3 mix essential. HIGH always follows B3.'
        inactive='BREATH down with IN empty removes excitation. Noise still runs, so check feedthrough and free oscillation.'
        clipping='Keep excitation near 4 V peak. Upper F3 at simultaneous positive limits reaches EC −0.1 V, about 11.3 kHz. Loop delay there can reduce damping.'
        recovery='Broaden WIDTH and lower SIZE. Fully power cycle after a noise-source brownout.'
        exp=('The narrow loop self-excites at the high end.','Measure each peak in noise, step SCALE by +0.5 V and remove both inputs using BREATH dry and grounded IN.','Peak ratios remain within 5% of their previous values and all tails fall 40 dB within 150 ms.')
        if key=='P038-Core':
            patch=('Feed a 4 V peak saw. Add air with BREATH and space the three peaks. With SCALE patched, narrow WIDTH while turning SIZE through zero. '
                   'Compare the three bands in VOICE with F3 alone on HIGH. Then hold SIZE and SCALE at zero. '
                   'With F3 down, raise F2 from bottom to top and listen for the pitch on HIGH to stay put.')
            note+=' HIGH is wired to B3. Its frequency follows F3 even when another band is tuned above it.'
            number('Crossed F2','7957.75 × 10^(−(0.8 − 0.1 × 5)/0.66)',7957.75*10**(-.3/.66),'Hz','F2 fully up, SIZE and SCALE zero')
            number('Crossed F3 on HIGH','7957.75 × 10^(−0.6/0.66)',7957.75*10**(-.6/.66),'Hz','F3 fully down, SIZE and SCALE zero')
            exp=(exp[0],
                 'With SIZE and SCALE at zero and F1 and F3 down, sweep F2 fully up in noise. Compare HIGH and VOICE. '+exp[1],
                 'HIGH stays near 981 Hz while F2 reaches about 2794 Hz in VOICE. '+exp[2])
        if a:
            patch+=' Hold SIZE, SCALE and F3 steady. Raise NASAL as F2 crosses 1.59 kHz. Listen for the F3 band on HIGH to stay unchanged even when F2 is higher.'
            note+=' The balanced twin T precedes B2 alone. Its active return coefficient 200/210 lifts Q from 0.25 to 5.25. Ratio errors can fill the notch or create a peak. Screen the two 10 kΩ arms against the parallel pair and the two 10 nF arms against the parallel pair for 0.5% ratio agreement, with yield open.'
            number('Nasal null','1/(2π × 10 kΩ × 10 nF)',1591.55,'Hz','ideal matched twin T')
            number('Notch bandwidth','1591.55 / 5.25',303.15,'Hz','unity buffer, matched bridge')
            simultaneous+=' NASAL leaves F1, F3 and their sources alone. Its fixed notch does not track SIZE.'
            exp=('Unmatched bridge ratios turn a null into a resonant boost.','Isolate the B2 response analytically, then sweep a sine 1–2 kHz with NASAL down and up and observe HIGH.','B2 falls at least 12 dB at the local null and HIGH changes less than 0.5 dB. Reject any sustained tone.')
        if b:
            patch+=' Hold WHISP during a sustained vowel. Release it to bring the previous BREATH mix back.'
            note+=' The open collector charges through 4.7 kΩ plus 10 kΩ and discharges through 10 kΩ. The nominal rise and fall constants are 14.7 and 10 ms. A buffered ramp drives one signed product. The source equals BREATH + 2(air − BREATH)g/10. Here g is volts at the ramp, so the arithmetic reaches full air at 5 V. A ±5% gate rail leaves up to 5% dry leakage or overshoot even before product error.'
            number('Fade to 99%','ln(100) × 14.7 kΩ × 1 µF',67.696,'ms','nominal capacitance, fully charged gate')
            number('Product headroom','(4 + 2.5) × 5.25/10',3.4125,'V','opposing peaks at high gate, steady white bias')
            timing+=' Let WHISP settle for at least 100 ms. Short gates produce partial fades.'
            simultaneous+=' Gate wins over BREATH at full scale, never over tuning or WIDTH.'
            exp=('Multiplier feedthrough leaves a pitched whistle over the breath.','Place a sine under F1, compare its coherent line before and 100 ms after WHISP. Check all three noise peaks.','At least 18 dB coherent suppression and under 3% peak movement on a held gate.')
    elif n==39:
        patch='Patch all three outputs and S-CV. Set DRIVE fully up. Run a ±2 V slow triangle, move BIAS through zero with STEP low, then widen the gaps.'
        note='X = DRIVE wiper + 0.2 BIAS. At span V the thresholds are −V, −V/3, V/3 and V. Average both sides separately with +REF to stay between about 0.4 and 4.6 V over the intended input range. Each collector is high above threshold. Schmitt inversion gives N = 1 below. For 5 V logic the DAC returns 2 − sum(N) volts. No analog hysteresis at the four decision points, so hovering inputs can chatter even with clean logic transitions. A single mixed comparator would lose intermediate steps.'
        number('Plateau count','1 + crossings of four distinct thresholds',5,'levels','2 V peak, STEP and S-CV zero, DRIVE full')
        number('Wide-step count','1 + crossings at ±1 V only',3,'levels','same signal, STEP 5 V, span 3 V')
        note+=' The shared midpoint follower supplies four LM393B plus pins. Count all four currents against one shared source and a fifth at each individual threshold comparison. Use voltages measured at the buffered controls. See the full error chain in engineering.md.'
        number('Shared comparator load','4 × (50 + 25)',300,'nA','Hot bias plus full offset-current allowance per pin, intentionally conservative')
        number('Comparator load referred to X','2 × (4+1) × 75 nA × 50.05 kΩ',37.5375,'mV','Conservative source-resistance ceiling even with the five followers')
        number('Comparison allowance','2 × (9 + 1.51 + 1 + 18.76875 + 4)',68.5575,'mV','Two midpoint ratios, follower bias and offset, five pin loads, comparator offset')
        number('Wall uncertainty','22 + 76 + 68.5575',166.5575,'mV','Input and wall synthesis plus comparison. Use a rounded ±180 mV static guard at measured settings.')
        number('Supply gain error','4 × 0.2 × 0.25',.2,'V','all four bits high at ±5% logic rail error before logic output drops')
        timing='Use ≤1 kHz triangles and allow 10 µs between threshold changes. Each 4.7 kΩ pull-up at 50 pF takes 0.52 µs for 10–90%. Comparator overdrive and bounce need verification.'
        simultaneous='STEP and S-CV alter crossings, not heights. BIAS moves X alone. ERROR always subtracts from the original dry input.'
        inactive='No input with zero BIAS selects the middle code apart from offsets. BLEND down leaves MIX dry regardless of the code.'
        clipping='Keep X within ±4 V and span 0.6–3.4 V. Faster or larger signals can produce missing codes or common-mode violation.'
        recovery='Return BIAS to centre and lower amplitude. Check a five-level slow ramp in both directions.'
        exp=('Near a wall, comparator dispersion creates repeated transitions.','At 10 Hz count plateaux at STEP 0 and 5 V, sum ERROR and STAIR with equal loads, then dwell just off a wall.','Obtain five then three levels and under 4% full-scale sum error. No extra edges outside a ±180 mV input-referred guard.')
        if a:
            patch+=' Toggle CODE to FOLD and trace the sign of successive levels.'
            note+=' FOLD gives the two outer bits triple conductance and inverts the two inner voltages. Thus 2 − 3N0 + N1 + N2 − 3N3 yields −2, +1, 0, −1, +2 V. The switch selects two complete converters, each driven continuously. The 4.7 kΩ throw and 1 MΩ pull reduce magnitude by 0.47%.'
            number('Fold jump','1 − (−2)',3,'V','first transition before lever loading')
            simultaneous+=' During a CODE break the pull-down takes precedence, so expect a click.'
            exp=('The first signed transition overshoots and contaminates the error tap.','Measure the five plateaux in each switch state on a 10 Hz triangle.','FOLD visits −2, +1, 0, −1, +2 V within 0.35 V. UP remains monotonic and ERROR remains complementary.')
        if b:
            patch+=' Clock at 100 Hz, stop on a nonzero level and move STEP. The held code survives until the next edge.'
            note+=' Four flip-flops share the re-squared positive clock. The 100 kΩ × 100 nF start delay through two Schmitt gates sets N = 0011 with asynchronous clear on the first pair and preset on the second. The discharge path speeds removal on power loss. Reset depends on a clean ramp, with no manual clear. Near-coincident transitions may capture a non-thermometer word. Each bit still contributes only one level.'
            number('Bit capture propagation','2 × 31 + 44',106,'ns','4.5 V owner timing after gate comparator, before DAC settling')
            number('Nominal reset release','−10 ln(1−3.15/4.5)',12.04,'ms','upper rising threshold at 4.5 V, fast rail ramp')
            timing+=' Hold CLOCK low for 50 ms at startup, ≥20 µs each phase, ≤10 kHz. Keep X and boundaries stable for ±10 µs around capture.'
            simultaneous+=' A crossing in the aperture may return either code or a transient. No arbitration is implied.'
            inactive='Without a rising edge the register holds its startup or last word. ERROR and dry MIX continue moving.'
            recovery+=' Capture again after settling. Fully discharge before restarting after a supply dip.'
            exp=('Clock skew or an uncertain power-up word defeats the hold.','Boot with clock low, capture a positive level and sweep all controls without a clock, then issue a single rising edge.','Centre within 0.3 V at startup, drift under 20 mV over 100 ms at steady rails and only one change after a valid edge.')
    else:
        patch='Patch CLIP and CUT. Send a 3 V peak sine. Put BOTTOM at its deepest limit and TOP halfway, then raise DRIVE while leaving KNEE hard and OFFSET centred.'
        note='At 1.5× drive the raw sine reaches ±4.5 V. The upper stop is +3 V and the lower is −5 V, so only the positive lobe loses 1.5 V. Hard limiting first computes min(u, ceiling) and then max(result, floor). Standby diodes keep the losing amplifiers near conduction. Turning KNEE clockwise blends in a 20 kΩ feedback path shunted by two series junctions and 10 kΩ, one string per polarity. For 1.2 V total forward drop the compressed magnitude above onset is approximately (|u| + 2.4)/3. This is a curved input transfer ahead of the independent hard limits.'
        number('Positive turn-on angle','asin(3/4.5)',41.8103,'degrees','hard branch, unbiased')
        number('Peak cut','4.5 − 3',1.5,'V','same instant as positive peak')
        number('Highest driven magnitude','3 × 10^(0.24/0.66) + 1',3*10**(.24/.66)+1,'V','maximum positive offset, drive and CV')
        note+=' The upper MIN bus can follow the entire negative drive before the lower stop acts. Its positive pull and the losing ceiling feedback both enter the winning sink. The lower MAX winner sources its pull and the standby path. Bounds include ±9 V knee and 5.1 V stop envelopes.'
        number('MIN pull to +12','(12 + 9) / 21.78',21/21.78,'mA','MIN follows −9 V at the worst pull corner')
        number('MAX pull to −12','(12 + 5.1) / 21.78',17.1/21.78,'mA','MAX can reach the high stop at +5.1 V')
        number('Standby per bus','(9 + 5.1) / 21.78',14.1/21.78,'mA','One losing branch per bus, active feedback error included in reserve')
        number('MIN winner sink','(21 + 14.1) / 21.78',35.1/21.78,'mA','Upper pull plus standby')
        number('MAX winner source','(17.1 + 14.1) / 21.78',31.2/21.78,'mA','Independent extrema deliberately summed')
        number('Clamp supply reserve','round up (35.1 + 31.2) / 21.78',3.10,'mA','Added to each rail beyond the ordinary 10 mA drive reserve')
        timing='Continuous, initially test 200 Hz then 10 kHz. Local 22 kΩ × 47 pF gives a 154 kHz scale, not a settling guarantee.'
        simultaneous='OFFSET follows gain. The hard floor and ceiling cannot cross. Increasing KNEE may prevent either stop being reached.'
        inactive='At zero OFFSET, silence should give nearly zero CUT. With positive bias a DC output is intentional.'
        clipping='CUT includes rounding. Below junction conduction and inside both stops, expect approximately zero. Stay below 9 V driven to preserve recovery margin.'
        recovery='Remove the transient, lower DRIVE and inspect standby recovery near each limit. Reject oscillation or persistent DC.'
        exp=('Inactive clamp saturation delays handover.','Sweep 200 Hz amplitude through both limits, apply a 1 ms overdrive burst, then a 0.5 V tone.','Independent knees within 0.15 V, then under 50 mV residual within 100 µs of return at hard setting.')
        if a:
            patch+=' Engage LINK. Lower BOTTOM to remove makeup without moving either threshold.'
            number('LINK high floor','4.75 × 9.90 / 10.901 − 0.005',4.75*9.9/10.901-.005,'V','Logic-powered throw, minimum pull-down and 5 mV leakage budget')
            number('LINK open ceiling','2 µA × (10.10 + 1.001) kΩ',.022202,'V','Both Schmitt inputs counted, compare with 0.9 V low threshold')
            note+=' LINK derives only from the local logic supply. Independent ±REF arrival cannot drive the Schmitt inputs. The mechanical throw is re-squared to complementary enables. Two pairs of analog switches choose floor and finish. Series 1 kΩ limits contention during overlap. 1 MΩ bleeds define both breaks. With LINK, gain = 10^(0.02 BOTTOM/0.66), after CUT. A falling contact can briefly select SPLIT. Keeping the makeup cell warm avoids a second settling interval.'
            number('Largest linked output','5 × 10^(0.1/0.66)',5*10**(.1/.66),'V peak','neglect switch loss')
            simultaneous+=' LINK overrides floor first. A switch bounce can momentarily restore the old floor and bypass makeup.'
            exp=('Bottom motion still moves the negative onset in LINK.','Fix TOP at centre and sweep BOTTOM on a ±4.5 V driven sine. Measure both onsets from CUT and compare CLIP peaks.','Onsets stay within 0.1 V of ±3 V and final gain rises by 2.5–3.6 dB.')
        if b:
            patch+=' Patch a treated CUT into RETURN and fade it back with ADD. Try a straight cable as the first treatment.'
            note+=' The additive path sits after subtraction, so changing ADD cannot regenerate CUT. A direct return approximately restores the driven signal. Returning CLIP itself creates external positive feedback and is excluded. At unity a dry patch through 1.5 kΩ into 1 MΩ loses about 0.15% before mix error.'
            number('Returned peak','3 + 1.5 × 1000/1001.5',3+1.5*1000/1001.5,'V','direct CUT return at the worked peak')
            number('Post-sum headroom','11.3 − (5+3)',3.3,'V','limit and treated return aligned')
            simultaneous+=' The treatment may add unrelated material even with CUT silent.'
            inactive+=' Empty RETURN grounds the add track, leaving CLIP unchanged.'
            exp=('A misplaced residual sense turns the return into feedback.','Patch CUT straight back, sweep ADD, then inject an unrelated 1 kHz tone at RETURN while monitoring CUT.','Unity ADD restores the raw 200 Hz peak within 5%. Return bleed at CUT below −40 dB.')
    behavior=dict(timing=timing,startup='Check both rails and bias, start muted for 1 s. Respect any longer acquisition below.',
        reset='No external reset. Reapply both rails from discharge and repeat acquisition. '+('Register initializes to centre on a clean ramp.' if n==39 and b else 'No retained user state.'),
        simultaneous=simultaneous,clipping=clipping,inactive=inactive,failure=exp[0]+' On rail loss, unplug or overload discard output until requalified.',
        recovery=recovery,impedance='Local buffers before crossings. Keep summing, lamp sense, timing and hold nodes local. Ground sleeves and conductive panel.',
        depth_with_cable='Front and engine. 10 mm shoulder + two 1.6 mm boards + 12 mm gap + 18.1 mm connector allowance + about 10 mm bend = 53.3 mm. Check socket height, post compression and actual ribbon.',
        processing='Purchased noise generator, internal timing near 100 kHz. No host converter, schedule, memory, programming or external reset. Check brownout.' if n==38 else None)
    if key=='P040-A':
        behavior['startup']+=' Keep LINK in SPLIT through rail ramps. Allow ± rails to settle before enabling logic and remove logic first. Enforce the sequence in the test fixture or retain the sequencing hold.'
        behavior['failure']+=' Rapid collapse, lost ground or logic retained after analog shutdown can backfeed the analog switches. No operation outside rail assumptions.'
        behavior['recovery']+=' Discharge all rails and check both LINK levels before restoring a patch.'
    return patch,note,behavior,calc,dict(zip(('risk','procedure','criterion'),exp))
