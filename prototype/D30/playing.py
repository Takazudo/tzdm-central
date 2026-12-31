"""What the hands do on each front, and how to prove an arrangement wrong."""

# study: (grouping Compact, grouping Play, reach Compact, reach Play)
HANDS = {
    "P146": (
        "SCALE B sits above the fader and SCALE A below it, so the fader travels from one name to the other. ROOT is beside it, jacks down the left edge.",
        "SCALE A left, SCALE B right, the fader high between them. Two hands choose the scales while a thumb rides the fader. Jacks along the bottom.",
        "One hand: thumb on BLEND, then up or down to a scale dial.",
        "Two hands: left on SCALE A, right on SCALE B, either thumb on BLEND."),
    "P147": (
        "The left column teaches, the right column plays, KEEP stands between them. Cables of the two jobs never mix.",
        "The teaching jacks stay high at the left. The playing jacks run along the bottom and KEEP has the right edge to itself, free of cables.",
        "One finger on KEEP between the plugs. The fader is short of space only when both columns are full.",
        "The right thumb rides KEEP from outside, no cable in the way."),
    "P148": (
        "Two columns of tuning dials read in scale order from the top left. AMOUNT runs beside them, so thumb and finger work at once.",
        "The dials stand like piano keys in a zigzag from left to right, low note left. AMOUNT is at the far right for the other hand.",
        "One hand: finger on a dial, thumb on AMOUNT.",
        "Two hands: left tunes, right fades AMOUNT."),
    "P149": (
        "Five faders side by side under four fingers, setting dials in one row below. Every second fader is turned round to save width.",
        "The faders are 14.5 mm apart, every second one 6 mm higher, so each finger finds its own without looking. Settings stand in a column at the right.",
        "Four fingers of one hand push neighbouring faders together.",
        "Fingers rest between the faders, and the other hand works the settings."),
    "P150": (
        "SPLIT and KEEP stand together at the top for two fingers of one hand. KEEP is turned round, which lets them stand close. ROOT and the switches are below, jacks down the left edge.",
        "SPLIT at the left edge and KEEP at the right edge, one for each thumb. ROOT and the switches rest in the middle.",
        "Two fingers of one hand, 11.6 mm apart.",
        "One thumb at each edge."),
}
# version: (gesture that is special here, how to reject the arrangement)
TASKS = {
    "P146-Core": ("Set both scales first, then move only BLEND for the rest of the piece.",
                  "Turn SCALE B with BLEND at the top. Reject if the fader moves or a mark is hidden by the finger."),
    "P146-A": ("SWAP gets a clock, so the cable next to the output cables is live all the time.",
               "Plug all five cables and ride BLEND ten times over its full way. Reject if a cable is touched."),
    "P146-B": ("DIFFER is patched with a short cable to an envelope beside the module.",
               "Read DIFFER with a plug in every jack. Reject if the name is not legible from 60 cm."),
    "P147-Core": ("Play the teaching line with one hand on the keyboard and pull KEEP down with the other.",
                  "Patch all seven jacks, then set KEEP to 3 without looking at the scale twice. Reject if the marks are covered."),
    "P147-A": ("FREEZE is the last jack of the teaching group, so a hand can pull it in the dark.",
               "Pull and replug FREEZE with all others in. Reject if CLEAR comes loose."),
    "P147-B": ("FADE is set once per piece. KEEP stays the control under the finger.",
               "Turn FADE from stop to stop with all cables in. Reject if a knuckle moves KEEP."),
    "P148-Core": ("Bend one note against a drone, then fade the whole tuning in and out.",
                  "Turn 3RD by 5 degrees while AMOUNT is held in the middle. Reject if AMOUNT moves or a second dial turns."),
    "P148-A": ("With an envelope at A-CV, AMOUNT becomes the starting point and the free hand tunes.",
               "Feel for the click of all five dials with eyes closed. Reject if one is mistaken for its neighbour."),
    "P148-B": ("Seven dials follow the scale from 1ST to 7TH. SEVEN is thrown before the piece.",
               "Name each dial from its place alone. Reject if 4TH and 5TH are mixed up more than once in ten tries."),
    "P149-Core": ("Push ONE and FIVE up together, then let the others creep in.",
                  "Raise only THREE with the middle finger, others at half. Reject if TWO or FIVE moves by more than 1 mm."),
    "P149-A": ("PULL is played by a voltage. The hand only sets how much is left for the other notes.",
               "Hold SEVEN at 3 % while all jacks are patched. Reject if the lamp foot is hidden or the fader creeps."),
    "P149-B": ("Slow line at IN: open HYST until chatter stops, then forget it.",
               "Turn HYST with SEVEN at the bottom. Reject if a finger touches the fader or the MINOR lever."),
    "P150-Core": ("Set SPLIT where the correction starts to work, then play KEEP like a vibrato pedal.",
                  "Move SPLIT and KEEP against each other. Reject if the fingers meet at any height."),
    "P150-A": ("K-CV does the slow swell, so one finger stays on KEEP as the floor.",
               "Patch five cables and pull KEEP to the bottom quickly. Reject if the hand hits a plug."),
    "P150-B": ("SLIDE is thrown between phrases. It stands next to MINOR, so its two words must be read apart.",
               "Throw SLIDE ten times in a row in dim light. Reject if MINOR is thrown once."),
}
CHOICE = {
    "P146": ("Compact", "The fader pointing from A below to B above explains the module without a word. Play is easier for two hands and costs 1 HP."),
    "P147": ("Compact", "Teaching left, playing right is the clearest picture of the patch. Play keeps cables away from KEEP for 2 HP more."),
    "P148": ("Compact", "Tuning is slow work and one hand can reach all of it. Play is worth 7 HP only if the bends are played live."),
    "P149": ("Compact", "It is the narrow one and all five faders fit under one hand. But their pitch is only 11.65 mm. If one finger moves two faders in the paper test, take Play for 6 HP more, because this module is nothing but its faders."),
    "P150": ("Compact", "SPLIT and KEEP are set against each other, so two fingers of one hand are right. Play suits a player with both thumbs free."),
}
