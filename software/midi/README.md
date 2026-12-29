# One MIDI input

Run `node --test software/midi/*.test.mjs` from the root. These original synthetic
packets exercise a pure receiver. There is no device, browser, editor, audio or
storage dependency. No sound or permission is activated.

## Adapter contract

1. Keep manual controls available. Outside this module check secure context,
   Web MIDI API and permissions policy. Only Connect may call
   `navigator.requestMIDIAccess({sysex:false})`. Handle denial and missing APIs,
   including Safari/iOS. Audio Start is separate. No discovery on load, pairing,
   SysEx, outputs or thru. Select exactly one OS input explicitly, never by name.
   Keep its identity in memory outside the receiver. Watch statechange and
   require fresh selection after loss. A generic controller or OXI ONE MKII
   can send these standard messages. Neither has been physically tested.
2. Bind the note lane to @test.pitch, @test.gate and @test.velocity. Supply
   validated logical targets from the active plan and its numeric targetEpoch.
   Use a fresh positive uint32 generation (1–4294967295) for a new plan or timebase. The receiver copies only
   map fields, has no registry and cannot check whether a target exists.
3. Capture the returned scope object in each callback. Identity protects against
   delayed packets and disconnects even if numeric IDs repeat. On remap call
   select again and apply previous synchronously before scheduling new events.
   A bad map throws before replacing the current one.
4. Send one complete message at a time. Drain each render window even during
   silence. Apply intents in returned order. A clear returned by receive or
   clear is urgent and supersedes the queue. Retire pending downstream receipts,
   release every owner in that scope, silence gate, velocity, run and pulses,
   clear controller offsets and sequence, and cancel learn. Panic additionally
   clears all sources, even when no MIDI scope is active (host responsibility).
   Call clear for disconnect, blur, pagehide, interruption, permission loss,
   reset or logout. Require explicit restart and reselection. Never write
   storage or change a graph per packet.

```js
import { receiver, defaults } from './input.mjs'
const rx = receiver()
const map = defaults() // channel 1 notes and CC1 to @test.cc1
map.notes = [1, 2]
map.source = 'external'
Object.assign(map.lanes[1], {
  channel: 2, cc: 74, mode: 'parameter', target: 'fold1.fold', depth: 0.5
})
const { scope } = rx.select({ session: 1, generation: 1, targetEpoch: 1 },
  { ms: 100, frame: 480, rate: 48000 }, map)
rx.receive(scope, [0x91, 60, 127], 101, 480)
rx.receive(scope, [0xb1, 74, 127], 102, 480)
const events = rx.drain(scope, 607, 480) // frames 528 and 576
const reset = rx.clear(scope, 'disconnect')
```

## Timing and limits

Use calibrated performance milliseconds and an audio sample frame at the
same instant. Requested frame is origin plus rounded elapsed samples. Pass
the earliest feasible frame to receive and the inclusive last and first
writable frames to drain. Windows advance monotonically. Within an epoch the writable floor
is the latest of the calibration frame, the next undrained frame and all
reported feasible frames. Missing or older feasibility hints cannot move it
backward. Accepted frames clamp to that floor. A future event timestamp
does not advance the floor, so earlier timestamps can still sort ahead. Applied frames clamp again to the actual window and
late reports total frames lost. These are simulator application receipts.
A live bridge must compare them with actual render acknowledgements. Equal
frames preserve arrival order. Only adjacent same-frame, same-channel and
same-number continuous CCs coalesce outside learn. Over 128 queued packets
or over 2048 frames ahead causes immediate clear to prevent stuck gates.
Counters include ignored unsupported packets, malformed data and stale scopes.

The existing editor (software/editor/session.mjs) accepts one note per owner
0–15. The current manual allocator (apps/playground/src/notes.mjs) scans from
zero without partitioning. **Before integration** constrain manual contacts
to 0–1 and exclusively lease 2–15 to this input, or coordinate a shared
allocator. Never connect both independent allocators directly. Refused and
duplicate presses do not evict leases. Off identifies the released contact,
while pitch, gate and velocityV describe the resulting last-held voice.
Pitch holds on final release. CC120/123 release one channel, CC121 clears its
mapped targets to zero. Apply controls as absolute offsets until replaced.
Four lanes address distinct logical targets. CV spans 0…5 V or ±5 V times
depth, parameter offsets span 0…1 or ±1 times depth. Clamp final values to
the target range. Arm learn(scope, lane) for a zero-based lane, cancel with
learn(scope). The next eligible CC produces a proposal only. Confirm by
validating and replacing the map.

Internal mode leaves clocking to the host. External F8 estimates 20–300 BPM
from 24 applied intervals even while stopped. FA resets and runs, FB resumes,
FC stops and requests sequenced release. Phase zero is the first tick. Pulse
and reset widths are 2 ms rounded to samples at 5 V, run is 0 or 5 V.
Divide by 6 or 24. At 500 ms without expected ticks, stop and release the
sequence before any coincident packet. Only FA resynchronizes. At 48 kHz,
120/150 BPM gives 48/60 ticks per second and 24000/19200 frames per quarter.
Fixtures add ±1 frame jitter with exact quarter boundaries.
