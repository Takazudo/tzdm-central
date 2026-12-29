"""Hand sequences and rejection criteria for the independent C28 proposals."""

# What the added controls change, followed by a practical attempt to disprove the arrangement.
TASKS = {
    "P136-Core": (
        "Transpose all six free sources with METAL while narrowing their log intervals with SPREAD. "
        "Open CUT only after the interval settles.",
        "Strike OH, then CH and finally both together. Reject if changing SPREAD bumps CUT or CH fails to retire OH."),
    "P136-A": (
        "Hold the spread of the six sources. Follow the pitch voltage at METAL and compare the free RAW sum with OUT.",
        "Leave both outputs patched. Reject if reaching METAL tugs METALCV or RAW follows the shared filter."),
    "P136-B": (
        "Set OHD long enough to expose takeover. Compare a CH interruption with an external kill at either SOFT stop.",
        "With CHOKE held, reach from OHD to SOFT. Reject if CHD moves or a new trigger escapes the veto."),
    "P137-Core": (
        "Move START to skip attack samples. Change RATE without retouching either envelope. TONE opens reconstruction.",
        "Alternate the two slices, then strike both. Reject if the onset sweep moves RATE, OH wins or a restart reads past its slice."),
    "P137-A": (
        "Listen for a changed first sample as the increment follows RATECV. Compare ENV with the accent and taper of each head.",
        "Patch all six ports and repeat START at maximum rate. Reject a snag on ENV, an out-of-range restart or an aliased attack."),
    "P137-B": (
        "Pin the start with one finger and shorten END with the other. Early exhaustion can truncate a long OHD setting.",
        "At maximum START and minimum END, retrigger CH then assert CHOKE. Reject if the hand turns RATE or the head crosses its clamp."),
    "P138-Core": (
        "Raise BELL toward bow, then return to bell. Keep the whole decay fixed and vary only high-band loss.",
        "Retrigger through a loud tail. Reject if DAMP cannot turn during the blend without moving DEC or a release clicks."),
    "P138-A": (
        "Sweep the blend during overlapping strikes. Compare OUT against the isolated tail that fades in from 30 to 40 ms.",
        "With both outputs occupied, kill at onset and again in the wash. Reject a hidden CHOKE name, a caught plug or a click."),
    "P138-B": (
        "Set FWD or REV before the next attack, then ride the balance as RATECV moves the increment. Direction latches on strike.",
        "Reach from RATE to REV mid-tail. Reject an accidental blend change, instant in-flight reversal, bad last address or sound after reset."),
    "P139-Core": (
        "Follow DIV and FB into ROOM, then ride MIX with DUCK. The converted dry copy and attenuated return meet in DSP.",
        "Swap D>R and R>D with all leads present. Reject if a finger flips KEY or if DUCK spares the late wash."),
    "P139-A": (
        "Hold FB as DRIVE changes between the effects. Check WET after reduction at dry MIX, independently of master COMP.",
        "Take OUT and WET together. Reject a crossed lead at DRIVE, a hidden ORDER state or a tap that follows MIX."),
    "P139-B": (
        "Leave KICK silent and raise SEND on TEXT. The extra input excites only the field. Select SC to key it separately.",
        "Hold SEND through a MIX sweep. Reject a nudge to REL, texture in the dry copy or self-triggered reduction from TEXT."),
    "P140-Core": (
        "Hold the analog dry leg against the returning digital field. Separate return loss from the analog master threshold.",
        "With wet DSP muted, move DUCK at dry MIX. Reject a lost dry hit or a grip that catches COMP."),
    "P140-A": (
        "Observe the positive pre-depth key at ENV. Offset recovery with RELCV on SC, then change to direct CV.",
        "Patch all seven sockets. Reject a confused CV and RELCV pair, inverted ENV or a direct CV response that follows REL."),
    "P140-B": (
        "Trace the filtered SEND to the empty RET normal, then substitute a mono return. TRIM controls either source before DUCK.",
        "Compare empty and patched RET, then plan a protected hot-return check. Reject broken normal continuity, "
        "a bypass of DUCK or a hand pulling SEND while turning TRIM."),
}

HATS = ("CH and OH take adjacent jacks. CH must win coincident strikes and close an open tail. "
        "Read CHD and OHD as decay controls. ACC latches strength.")
RUMBLE = ("Start with KICK only, KEY up at KICK, EXT up at SC, D>R and 35% MIX. Increase DUCK from zero. "
          "Repeat with every socket occupied. KEY down enables EXT. Its upper SC uses the follower and REL, "
          "lower CV requests positive loss directly and bypasses REL. Flip ORDER between phrases. "
          "DUCK acts on the entire wet return before MIX. At full key and half depth expect 12 dB loss "
          "from 24 × 1 × 0.5, or about 0.251 gain. Dry bypasses this stage. COMP acts on their sum.")
GROUPS = {
    "P136": ("Catch SPREAD high beside METAL and CUT, then descend to the two decay knobs.",
             "Bracket SPREAD with pitch and filter. Split the two decays across the lower row."),
    "P137": ("Start at the stacked decays. Drop to RATE and move START independently of TONE.",
             "Reserve the left lane for START. Read pitch and tone across the top, both decays across the bottom."),
    "P138": ("Work down the right column from RATE to DEC and DAMP. Keep a finger on BELL to the left.",
             "Follow a triangle from RATE through DAMP to DEC. Keep the whole right edge for BELL."),
    "P139": ("Set ORDER beside the delay and room cluster. Move across REL and DUCK into MIX, then down to COMP.",
             "Trace the effects across the top. Slide from REL down to DUCK beside MIX, with the key switches low left."),
    "P140": ("Read the effects above a horizontal REL and DUCK pair. Cross to MIX and land on the analog master below.",
             "Leave the lower left for detector choice. Follow REL, DUCK and COMP vertically alongside the crossfade."),
}
