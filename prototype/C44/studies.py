"""Five independent drive mechanisms with explicit linear controls."""
COUNT=128
STUDIES={
216:(
"Can I add one knee at a time with an accent while keeping the body of the note?",
"Feed a bipolar ramp to IN and a 0…5 V envelope to ACC. Set GAIN to two and KNEE halfway. Raise STAGE monitoring OUT.",
"Move continuously through three progressively tighter piecewise-linear knees. ACC adds up to one stage. Each knee reduces only the excess over threshold. Subtract the biased zero response then block DC.",
"P040 treats polarities independently. P219 subtracts a fold. This progression changes incremental slope at three distinct breaks.",
"Reject a negative slope, a missing knee break or sustained DC after release.",
("Bias the ramp with ±5 V on BIAS and compare PRE to OUT.","Offset the knee input by .1 per volt. PRE takes the unbiased gain stage with fixed quarter scaling before the ladder.","Reject an asymmetric PRE or unchanged positive breakpoint under bias."),
("Choose EVEN and lower LEVEL.","EVEN adds .15 of the squared post-knee value before DC removal. LEVEL trims the resulting wet path.","Reject even residual on ODD with a symmetric ramp or a changed dry level.")),
217:(
"Can a keyed upper-band grit leave the bottom of a note intact?",
"Send a bass-rich note to IN and a short audio key to KEY. SPLIT 900 Hz, SAG .3. Lift ASH on OUT.",
"Add a keyed residual to a unity full-band reference. Subtract clean high from its saturated counterpart after matched filtering. Key envelope increases curvature. SAG droops only the extra branch.",
"P045 clips slope. P219 folds peaks. This parallel path works only above a complementary split.",
"Reject a nonzero difference at ASH zero, any isolated KEY at OUT or a changed DC bass reference.",
("Sweep ASHCV with a ±5 V envelope and monitor GRIT separately.","Clip ASH + V/5. GRIT takes the sagged difference alone before dry addition.","Reject correlated clean highs on GRIT at minimum depth."),
("Select KEEP and move CLEAN from zero.","KEEP restores high reference by CLEAN while retaining low reference at unity. FULL bypasses that trim.","Reject diminished low reference at CLEAN zero or missing high recovery at unity.")),
218:(
"Can repeated accents damage the same moving spot without recording the note?",
"Pulse IN periodically and patch a 5 V decay envelope to WORN. Set DRIVE two and HEAL one second. Raise WEAR.",
"Advance a circular gain map every millisecond, debit the visited cell by driven input magnitude weighted by WEAR and WORN. Read prior damage before debit. Recover exponentially by elapsed time. Only scalars circulate.",
"P093 stores programme. P220 shares gain across channels. These cells remember the position of a loss only.",
"Reject sound during silence, no periodic loss on the same cell or non-recovering gain after rest.",
("Raise HEALV to +5 V and patch ENV to a meter.","HEALV doubles or halves recovery time across ±5 V. ENV gives the current cell damage before debit.","Reject an ENV waveform copying signed IN or equal recovery at opposite CVs."),
("Switch to WASH and increase GAP.","WASH suppresses debit and quarters recovery time. GAP includes neighbours up to eight cells on either side during recording.","Reject wider damage during WASH or identical footprints at both GAP extremes.")),
219:(
"Can a fold be heard only where a peak actually turns back?",
"Use alternating small and large bursts on IN and a 0…5 V envelope on FOLD. GAIN two and TONE 4 kHz. Raise DEPTH on OUT.",
"Fold the amplified signal at a moving threshold. Subtract the identical oversampled linear leg. Scale the difference, then apply TONE. Wet contains only this shadow.",
"P040 clips excursions. P217 saturates a high band. Here the untouched interval cancels across frequencies.",
"Reject output inside the threshold at wet MIX or any notch before the first fold.",
("Patch DEPCV at ±5 V and compare DIFF to OUT.","Clamp DEPTH + V/5. DIFF is the scaled difference before tone filtering.","Reject matching high-frequency attenuation on DIFF and OUT or a reversed depth command."),
("Choose RECT and increase SOFT.","RECT takes absolute residual before a DC blocker. SOFT rounds only excess above the threshold.","Reject rectification of the untouched region or loss of sign on the RAW branch.")),
220:(
"Can a left attack soften a separate right tone without crossing the audio?",
"Feed unequal isolated bursts to IN and a low steady probe to AUX. DRIVE two and REL 200 ms. Raise SAG. Monitor L and R separately.",
"Rectify both pre-drive inputs. One attack and release envelope of their maximum sets virtual rail. Each channel saturates only its own signal, scaled by rail. An open AUX is silent.",
"P088 detects an external compressor key. P224 moves phase. Here distortion level and recovery depend on shared load.",
"Reject a right waveform when AUX is open, or an unchanged right probe under a strong left attack.",
("Raise SAGCV to +5 V and watch RAIL alongside R.","Offset SAG by V/5 and clamp. RAIL exports five times the remaining virtual supply before MIX.","Reject RAIL moving upwards on overload or a dependence on MIX."),
("Select SOLO and raise BIAS.","SOLO uses independent followers. BIAS increases the left load weighting before either link mode.","Reject right droop from a left hit in SOLO or loss of left sensitivity to BIAS."))}
PARAMS={
216:"ACC=Add one stage;0…5 V|GAIN=Amplify;1…4×|STAGE=Engage knees;0…3|KNEE=Reduce excess slope;1…0.25|BIAS=Offset knees;±5 V|PRE=Quarter pre-knee|EVEN=Add even term;ODD/EVEN|LEVEL=Trim wet;0…1",
217:"KEY=Drive curvature|SPLIT=Separate high;200…3000 Hz|ASH=Increase residual;0…1|SAG=Drop grit;0…70%|ASHCV=Offset ash;±5 V|GRIT=Residual only|KEEP=Choose high reference;FULL/KEEP|CLEAN=Restore high;0…1",
218:"WORN=Reinforce damage;0…5 V|DRIVE=Detector gain;1…4×|WEAR=Damage amount;0…1|HEAL=Recovery time;0.1…2 s|HEALV=Offset recovery;±5 V|ENV=Expose damage;0…5 V|GAP=Widen damage;0…8 cells|WASH=Recover only;WEAR/WASH",
219:"FOLD=Lower threshold;0…5 V|GAIN=Amplify;1…4×|DEPTH=Amount of residual;0…1|TONE=Filter corner;1…12 kHz|DEPCV=Offset depth;±5 V|DIFF=Before TONE|RECT=Rectify residue;RAW/RECT|SOFT=Round excess;0…1",
220:"AUX=Independent right audio|DRIVE=Pre-gain;1…4×|SAG=Max rail loss;0…60%|REL=Rail recovery;20…500 ms|SAGCV=Offset sag;±5 V|RAIL=Supply estimate;2…5 V|LINK=Share supply;LINK/SOLO|BIAS=Increase left load;1…2×"}
RESOURCES={216:(1024,1860),217:(1400,1780),218:(2048,1240),219:(1300,1860),220:(2000,2010)}
RISKS={216:"Bias can move the idle level.",217:"A mismatched subtraction leaks clean high.",218:"A gain memory could accidentally repeat audio.",219:"An unmatched filter destroys the inside null.",220:"Control coupling may become audio leakage."}
