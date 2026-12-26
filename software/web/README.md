# Rack audio for the Playground

The [host](rack.mjs) runs one [engine](../engine/README.md) per listening session. The host owns the acknowledged [rack](../contracts/README.md), undo history and audio lifecycle. A single [processor](worklet.mjs) renders all modules and cables into one mono output. No audio context, worklet or engine request is made on mount.

## Build and test

Use the root frozen install, Node 24, pnpm 11.5.2 and the [engine toolchain](../engine/README.md#build-and-verify). Install Playwright Chromium or set `CHROME` to the browser executable.

```sh
pnpm test:web
out=$(mktemp -d)
node software/web/build.mjs "$out"
```

Both commands compile Wasm from source. The second writes exactly `engine.wasm` and `worklet.js` to a fresh output directory. The site integration should serve those files under `/playground-audio/` with `application/wasm` and `text/javascript`, respectively, on HTTPS or localhost. Keep both requests same-origin without redirects and allow Wasm compilation under the site's CSP. Bundle the host and its imports with the island. The worklet has no imports. This step adds no site route or public assets. Recheck MIME, CSP, caching, missing files, publication scope and navigation on the actual site build when connecting the island.

## Island contract

```js
import { lesson } from '../contracts/lesson.mjs'
import { migrateStudy } from '../contracts/patch.mjs'
import { mountRack } from './rack.mjs'

const audio = mountRack(migrateStudy(lesson.patch))
const unsubscribe = audio.subscribe(renderState)
const unwatch = audio.onScope(drawTrace)
renderState(audio.state)

// Call Start directly in the gesture handler. Handle rejected promises in the UI.
const start = () => audio.start().catch(showError)
const stop = () => audio.stop()

// Capture this reference at pointer down. Keep the tether in the view only.
const original = audio.state.active
// On a valid drop, submit the complete change once.
const draft = structuredClone(original)
draft.sound.cables[1].to = 'tone.bias-cv'
await audio.commit(draft, original).catch(showError)

// On route exit or component unmount
unsubscribe()
unwatch()
audio.dispose()
```

- Each example mounts its own handle. A successful gesture to start a new one stops the previous owner immediately, including a pending start. A new start after an error retries from the last acknowledged snapshot. Check `state.phase` for `stopped`, `starting`, `running` or `error`. Subscribe to subsequent changes and read `state` for the initial snapshot. `requestedRate` is null for the device default. `sampleRate` is the running context's actual rate.
- `stop()` disconnects immediately and closes the context. Escape, hiding, pagehide, freeze and history traversal stop playback. Suspend, interruption and processor failures close the session. Returning to the page never restarts it. Call `dispose()` in the component cleanup for same-document route changes. It removes listeners and retires the handle. Pending operations reject on cancellation. A missing start or edit acknowledgement times out after 15 seconds.
- Drive sound settings, print and save from frozen `state.active`. `commit(rackOrRawPatchText, expectedActive)` rejects stale or invalid changes. For a raw import check file size before reading and pass the original text. `undo()` uses the same transaction path. The host keeps up to 32 previous snapshots. Stopped edits validate and compile locally. During playback only one graph can be pending. Coalesce persistent knob changes in the view until the previous promise settles. Read `state.pending` before offering the next edit.
- Keep pointer movement, cancellation, lock and drop feedback local. Never call commit for an invalid drop or a cancelled gesture. A reroute replaces a cable in one candidate. An unplug removes it. The engine confirms the generation only after a successful nonempty render. A refused plan leaves playback unchanged. A render failure mutes playback. Both preserve the previous snapshot and undo list. Stop also discards a pending transaction. Only persist the result of a successful commit.
- `schedule(instanceId, parameterKey, value, offsetFrames)` is transient modulation. Its promise acknowledges queuing. Zero applies before the next frame processed after receipt. The unsigned offset survives render splits, shorter callbacks and live edits for surviving IDs and models. Removal cancels that instance's future controls. A new plan supplies all current parameter values again. Timed modulation has no entries in the saved patch or history. Both the in-flight message limit and the processor queue limit are 128. Handle rejected controls explicitly.
- Scope packets have `frame` (first rendered sample index), `samples` (contiguous float32 monitor data) and `peak` (maximum absolute sample). Each window spans about 1/24 second and may straddle an edit. Only one packet can be outstanding. Detect skipped windows by comparing frame numbers. The monitor stays within ±0.25. Invalid output silences the callback and ends the session.

## Test evidence and limits

[Central validation](../../scripts/verify.sh) runs three separate checks with freshly built assets.

1. The [offline processor](test/processor.mjs) compares samples with a separate single-frame engine at 44.1, 48 and 96 kHz. It checks zero length, tails, a 2048 + 2048 + 3 split, exact event offsets, reordering, unplugging, invalid plans, mute, scope continuity, backpressure and a corrupted final chunk.
2. The [mock host](test/host.mjs) controls loading, replies, failures and lifecycle events. It requests 48 kHz and supplies 44.1 kHz. No device runs here.
3. The [running graph](test/browser.mjs) uses Playwright clicks and a localhost server with a restrictive CSP and no cross-origin isolation. It reports requested and actual rates, exercises a missing asset and retry, compares a real output window with the offline engine, reroutes and unplugs ENV, mutes, undoes and stops with Escape.

These tests make no listening, physical output, mobile-device or analog equivalence claim. The editor still needs route-level tests for pointer, keyboard and touch gestures, cancellation, alignment and saved, printed and audible results.
