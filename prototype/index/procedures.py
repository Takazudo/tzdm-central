"""Public excerpts of the reviewed timing and recovery procedures."""
from typing import NamedTuple


class Procedure(NamedTuple):
    reference: str
    anchor: str
    guide: str


# C05/engineering.md, Command deadline through Timing limits and rejection.
COMMAND = Procedure(
    " See the command deadline in engineering.md.",
    "command-deadline",
    """## Command deadline

**Design hold · Timing tests NOT RUN.** For Core, A and B, measure from a clean input step into the valid range to the last output command write. Reject a delay over 150 µs. The following calculation assumes a 48 MHz clock and an input path taking at most 20 µs. Slow threshold crossings have no guaranteed bound.

1. Prepare the possible decisions for each 100 µs tick from the previous committed state, deadlines and one control snapshot. Publish controls together every 1 ms. Before arming, complete the first bank and seed the previous levels from the actual inputs. An active veto takes effect immediately.
2. Read the GPIO bank once. Use fresh A and B rises and the current veto level to select one prepared row using the version’s index map. Keep the actual input levels even on a veto. Commit only the selected row. Prepare the next bank in the rest of the frame.
3. Budget 96 cycles for capture, 96 for readiness and fault checks, 144 for selection, 224 for stalls and phase, and 400 for the writes. Require the last command at cycle 960 on every branch, including veto. Varying the phase can shorten a pulse or break.
4. Allow a missed sample to cost one whole 4,800-cycle frame. The conditional limit is 20 µs + (4,800 + 960) / 48 MHz = 140 µs. The 10 µs margin depends on receiver delay, clock tolerance and worst-case execution. Check PWM wrap and analog settling separately where applicable.

{case}

An incomplete bank, wrong generation, stale ADC reading, overflow or invalid row detected before selection calls for the independent zero row at the same phase. Invalidate both banks and require fresh startup. Never replay a stale decision. A stall, clock loss or overrun during output has no proven bounded recovery.

Sweep input timing across the frame at full load with coincident expiries, controls and veto. Inject stale control generations and lost readiness. Reject any changed event, short break, missed preparation boundary, unsafe fault output or late command."""
)

CASES = {
    "P021": "Allow 3,680 cycles for preparation, leaving 160 spare. Scan both 16-entry histories once. Match the oldest eligible opposite before expiring unclaimed equalities. With A at 0 and 10 ms and 20 ms windows, a B at 20 ms must claim the first A and suppress its solo. Without B that solo must fire.",
    "P023": "Allow 1,760 cycles for preparation, leaving 2,080 spare. Check a gate opening at tick 0 with LIFE 100 ticks and GAP 10 ticks. A repeat or switch at 100 or 101 must keep both gates low through tick 109. At 110 open the pending winner unless KILL cancels it.",
    "P024": "Allow 1,376 preparation cycles for Core and B, leaving 2,464 spare. A uses ACC in bit 3 and nine alternatives, requiring 1,760 preparation cycles with 2,080 spare. At LIMIT consume coincident symbols and issue one MISS. RESET takes priority, suppressing even that MISS. In B a held RESET triggers CLEAR only on assertion.",
}

# C23/evidence.md, Protection and validity, Acquisition and publication, Processor and controls.
CONVERSION = Procedure(
    " Use the conversion, watchdog and SWD sequence in evidence.md.",
    "conversion-and-recovery",
    """## Conversion and recovery

**Physical hold · Hardware tests NOT RUN.** Core, A and B use the proposed ADS8689IPWR conversion and DAC80502DRXR readout sequence. Keep the outputs isolated until the following checks pass.

1. Hold SAR_RUN, CNV, SCK and ALLOW low at startup. Qualify both supplies. Hold converter reset for at least 10 µs on stable rails, then release with CNV and SCK low. Require RVS high and discard two successful conversions within 250 ms. Check AVCheck before and after each frame and every 2 ms while idle. Accept 4.80–5.20 V only if the rail-referred error is at most 40 mV.
2. Allow a 10 µs switch break and 200 µs dwell. Start each visit with an empty queue and a fresh ID. Raise CNV and require RVS low then high within 10 µs. Lower CNV, confirm RVS low and wait 1 µs. With SDI grounded, clock exactly 32 bits at 4 MHz, sampling on rising edges. Require RVS low throughout, data in the upper 16 bits and zero padding below. Wait at least 1 µs after the transfer. Space samples by at least 300 µs.
3. Require a complete frame for this visit within 300 µs, valid monitors and no overflow or reset. At the reset range, PICK ≈ (word − 32768) × 0.375 mV. Require two-point calibration and less than 10 mV residual before clipping. Never publish a partial bank. A plausible stale word can pass transport checks. Compare against a known changing input before re-priming.
4. At address 0x48 use CONFIG 03h = 0, GAIN 04h = 0103h and SYNC 02h = 0003h. Write both shadows and trigger them together with 05h bit 4. Keep unused DB at zero. At startup check zero, half scale and zero behind the isolator, read back settings and shadows, and require two clear status reads at least 1 ms apart. Check STATUS 07h bit 0 every 2 ms even while idle. Require acknowledgement, status and used output monitors before committing within 2 ms.

**Faults and watchdog.** On a frame error, missed deadline, failed acknowledgement or stuck bus, discard pending changes, suppress WROTE where present, isolate the outputs and repeat the cold checks with all selects low. Never retry half a pair. A healthy panel reset clears musical state and discards a complete in-flight transfer. A truncated transfer requires fault recovery. Check watchdog reset, brownout and supply loss separately because sampled checks can miss short glitches or a stalled processor.

**SWD readback.** Use rack power only and target-referenced SWCLK, GND and SWDIO. Leave USB power disconnected. RUN has a 10 kΩ pull-up and a switched 1 kΩ path to ground. BOOT pulls QSPI_SS low through 1 kΩ during reset. Verify ROM entry, internal flash readback and default-low controls."""
)

PROCEDURES = {study: COMMAND._replace(guide=COMMAND.guide.format(case=case))
              for study, case in CASES.items()}
PROCEDURES.update(dict.fromkeys(("P111", "P112", "P114"), CONVERSION))
