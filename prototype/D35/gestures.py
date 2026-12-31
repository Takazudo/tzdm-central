"""Finger plans for the two versions of each resonator. See handling.md."""
# Each line chooses a working partner, thumb position and finger spacing for
# Core, A and B respectively. The two physical plans use different hand maps.
# A..I left and J..R right. Within each hand, three stroke centres, each
# with three response positions. Keep related functions in the same grip.
INTENT = {
    171: ("LOSS:E LOSS:J SOFT:P", "Count beats against the remaining tail or close it by hand."),
    172: ("TIME:A SIZE:M TIME:K", "Move the footprint without losing the plate reference."),
    173: ("TIP:A DEC:P SAG:E", "Balance the attack against the falling pitch."),
    174: ("TILT:E WAVE:O TILT:K", "Rock the walls and track the return of the liquid."),
    175: ("RING:J RING:H ANGLE:D", "Compare the two petal lifetimes at fixed pitch."),
    176: ("LEAK:F LEAK:M GAP:G", "Follow successive arrivals through a change of bore."),
    177: ("LOSS:P LOSS:A TRIM:C", "Shorten the tube and check when its return disappears."),
    178: ("DIFF:N DIFF:D FAR:A", "Cross unison while watching the remote cavity."),
    179: ("REED:I REED:N VENT:J", "Keep the trip point accessible on either breath."),
    180: ("WALL:D WALL:R MOUTH:O", "Change radiation without retuning the tube."),
    181: ("LOSS:P LOSS:C FELT:K", "Keep both lengths ringing while the bridge moves."),
    182: ("FRET:K FRET:G SOFT:P", "Find the fret contact boundary and withdraw from it."),
    183: ("TIME:B TIME:P PICK:F", "Check the stretched upper partial before the tail dies."),
    184: ("RATE:D RATE:F DIR:R", "Move the pedal in time for the next string."),
    185: ("BREAK:O BREAK:B MASS:N", "Set grazing onset independently of the curvature."),
    186: ("ROUND:B ROUND:I DIR:C", "Follow the moving pair through a complete lap."),
    187: ("SPLIT:B SPLIT:Q TWIST:G", "Balance two axes as the pickup rotates."),
    188: ("SPAN:M SPAN:E SKEW:F", "Match the two positions before breaking the null."),
    189: ("SHELL:H SHELL:A VENT:D", "Compare underside arrival against head depth."),
    190: ("SHAPE:Q SHAPE:L TURN:H", "Locate the two crossings in one sweep."),
    191: ("RATE:F RATE:I DIR:K", "Step the felt only after choosing the occupied width."),
    192: ("LOSS:N LOSS:E BASS:L", "Check the top transition with the bass reference in reach."),
    193: ("HEAL:H HEAL:P SKEW:A", "Balance local fatigue against recovery between notes."),
    194: ("STEP:J STEP:C LAG:R", "Choose the next destination before transferring the motion."),
    195: ("BLUR:C BLUR:H FADE:M", "Set the island width before catching or releasing a note."),
    196: ("BOUNCE:P BOUNCE:J FELT:B", "Adjust the return speed between changes of rail."),
    197: ("GRIP:G GRIP:R WET:Q", "Keep slide speed and slip threshold under separate fingers."),
    198: ("DRAG:R DRAG:O SEED:I", "Space the collisions while preserving a repeatable comparison."),
    199: ("PAPER:L PAPER:M FLEX:J", "Check the tap threshold against the moving sheet."),
    200: ("TIME:M TIME:F BLEED:H", "Hold the clapper while setting the loss before release."),
}


def hands(key):
    name,variant=key.split("-")
    plan,reason=INTENT[int(name[1:])]
    focus,position=plan.split()[("Core","A","B").index(variant)].split(":")
    side,row=divmod(ord(position)-ord("A"),9)
    level,spread=divmod(row,3)
    return focus,side,level,spread,reason
