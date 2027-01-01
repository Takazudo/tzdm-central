# One editing session

Mount one session per open document. Rack, Diagram, keyboard actions, the file menu and print all read the same frozen `session.state.active`. The [typed session](session.d.mts) takes a synchronous storage port and an audio port. The [commands](commands.d.mts) operate on stable IDs. Neither editor entry imports a browser API, engine, renderer or SDK.

```js
import { createSession } from '@tzdm/editor/session'
import { createAudioPort } from '@tzdm/web-audio/session'

const session = createSession({
  audio: createAudioPort(),
  storage: {
    getItem: key => localStorage.getItem(key),
    setItem: (key, value) => localStorage.setItem(key, value),
  },
  now: () => performance.now(),
})
render(session.state)
const unsubscribe = session.subscribe(render)
// Invoke session.start() inside the explicit Start handler.
// On unmount, unsubscribe() and session.dispose().
```

The [web port](../web/session.mjs) uses the [existing host](../web/rack.mjs) with history disabled. It exposes transport and receipts, keeping the audio plan private. The old docs island continues to use the original mountRack facade and its R02 history. No routes switch here. The standalone app must declare its editor workspace dependency when it starts consuming these entries.

## Gestures and transactions

- For immediate commands call `await session.dispatch({ type: 'set', id: 'source', key: 'hz', value: 220 })`. For deferred work capture a ticket **before** starting, then pass it as the second argument. The ticket is single-use and tied to the session, document revision and snapshot. For a file, check its size against the contract byte limit before loading and pass unmodified bytes to `{ type: 'open', input }`.
- Capture `const ticket = session.begin({ kind: 'plug', address: 'tone.fold-cv' }, pointerId)` at either a jack or its lead. Both hit regions must resolve to the same address. Pass the ticket, pointer ID and proposed endpoint to `preview` or `drop`. A null endpoint cancels. Only the literal `'unplug'` removes a cable. For a move, pass a row and fractional left HP. Preview returns the complete candidate with every shifted neighbour. Diagram positions use independent world coordinates. Check the reviewed panel manifest with `panelParts` and offer only enabled addresses.
- For a parameter, preview a value in its own units. The host coalesces motion and acknowledges the audible value after render. Use `adjust` for relative travel, including 0.01 keyboard steps and optional fine adjustment. Await one final drop. On loss of capture use `cancel(ticket, pointerId)`. Handle rejected promises, including superseded gestures. A view change restores unfinished auditions and leaves submitted transactions alone. Route independent key-ups to `noteOff(owner)` even during a swap. Panic and Stop bypass the edit lock.
- Only acknowledged sound edits enter history and storage. Stopped sound edits compile locally. Layout and mapping edits never submit a plan. Cameras persist on explicit save or the next accepted edit and stay independent of undo. Up to 32 undo snapshots are retained. New edits discard redo. Opening resets the note path, with no storage write or automatic playback. Undo and redo across a file boundary also reset the path.
- `observe(ids)` selects up to eight sockets for the current generation. Re-select after a graph change. Read `voltage(id)` on the display clock even if no new packet arrives. The last window expires after 250 ms by arrival time or scope-frame lag. A lost outstanding packet can exhaust probe credit until the next session. Report unavailable and keep audio running. The timing threshold is a display choice. No hard real-time guarantee is implied.

## Files and recovery

A fresh session tries the v3 key, then the untouched v1 key, then lesson 01. An explicit input takes precedence. Invalid or unreadable v3 data stays protected. `state.recovery` identifies the key and diagnostic. On quota failure or a changed local copy, offer `exportText()` for download. Storage checks for changes before each write. This is a best-effort conflict check across tabs.

Old branches open in read-only legacy mode with conflict destinations and original text. Present the full report from `session.conversion({ split, remove, hp })` before calling its single-use `confirm()`. Switching between legacy and physical playback retires the processor and requires explicit Start. `exportOriginal()` preserves exact original bytes for unchanged documents and gives a LOSSY diagnostic with differences for changed documents. The original follows its undo snapshot. Neither host handles nor note owners enter the file.

## Replaying the fixtures

[Version 1 traces](test/replay.json) use each named source's text in [the codec corpus](../contracts/test/vectors-v3/cases.json). Begin stopped with empty storage and revision zero. Execute steps serially in either projection. The harness maps `select` to selection, `switch` to the other view and `convert` to preview followed by explicit confirmation. All other steps are dispatched commands. Compare the diagnostic code, selection, revision, depths, cumulative audio submissions and writes after every step. The SHA-256 covers the UTF-8 bytes of `exportText()`, including the final LF for physical racks and exact original text for legacy playback. Initial loading is excluded from the counters. Native consumers can replay these data without executing JS.

```sh
pnpm --filter @tzdm/editor test
doc/node_modules/.bin/tsc --noEmit --strict --target es2023 --module nodenext software/editor/test/ports.mts
pnpm test:web
```

The web suite includes the editor fixtures, deterministic delivery to the production processor and Chromium playback with the CI Zig toolchain. It compares the held-note audio during 100 switches to the unmodified voice in a separate Wasm instance. The headless fixtures cover projection behavior. Screen geometry, actual standalone renderer gestures, native replay and loaded hosts need their own checks.

## Explicit revision changes

Capture a ticket when opening the preview. After confirmation, dispatch
`{ type: 'upgrade', id, revision: 2 }` with that ticket. Only revision 1
OSC and loop AR can change. The command requires an editable rack, an
unlocked placement and unlocked cables. It creates the destination tuple
from the registry and carries common controls through v3 validation.
The instance ID, connections, layout, monitor and bindings stay in place.
An accepted audio edit commits once and invalidates old probes. Undo and
Redo use normal history. Opening an older file never runs this command.
