# Implementation prompts

These are future assignments. A plan, draft or open issue alone authorizes no implementation, merge, deployment, external contact or device work.

## Dispatch

Use one session for one named card. Send the following **assignment header**, **common prompt** and **one card** together. Each card includes its own deliverable, prerequisites, path boundary and checks. All references are in Takazudo/tzdm-central. No external packet or private reference is needed. Attach the accepted roadmap tree if it is newer than the branch. Reject unknown keys. Do not dispatch by number alone.

```text
Assignment ID and requested effort =
Epic and scoped child URL =
Accepted plan commit and tree =
Verified main SHA and prerequisite PR / merge / run evidence =
Target branch, exact starting SHA and existing draft if any =
Specific slice or tuple if applicable =
Permitted environment and expected handoff =
```

### Common prompt

> Work only in https://github.com/Takazudo/tzdm-central on the supplied card. The common R02 reference is 389f820833fd564cf1533c048870e36f4fd7e48a, tree f9cd0c6272ce6a62bbe52ed90bb1b11a3a7543ce. Verify it and fetch current main. Use the assigned verified main or confirmed pushed predecessor, never an unreviewed local change. If main advanced, reconcile with the integration owner before writing shared files. Verify each prerequisite, issue, draft, branch and exact SHA. Inventory branches, worktrees, staged, unstaged, untracked and ignored files. Preserve existing work.
>
> Read AGENTS.md, circuit/WORKFLOW.md, README.md, the project brief, next actions, relevant inventory and integration rules, DEPLOY.md, .github/workflows/site.yml, software/roadmap and the affected source, tests and issue history. Use Node 24, pnpm 11.5.2, Python 3.10+, C++17, Chromium and the SHA-verified Zig 0.14.1 specified by CI. Set ZIG to its absolute executable. Run pnpm install --frozen-lockfile, pnpm circuit:doctor, pnpm circuit:check and sha256sum -c circuit/r01.sha256 before edits. Record baseline failures. Re-run circuit:check after edits. Preserve all generated evidence and branding.
>
> Own only the listed paths and their focused tests. Use a single writer per branch. Acquire a coordinated handoff before a shared change. Preserve R01/R02 IDs, timing, lessons, old files and URLs. Use original project materials. No copy of host code, traced art, unrelated repo changes, hardware, CAD, fabrication, purchases, shop work, license decisions, telemetry collection, signing, release, credentials, settings or manual deploy. Do not publish private inputs, absolute paths, SDK bundles, personal data or test captures containing them.
>
> Run the card checks and relevant G rows in software/roadmap/acceptance.md. For each PR verify a clean committed checkout with bash scripts/verify.sh and node scripts/synthetic.mjs as configured in CI, including the local Worker and both lessons. Add new checks to the appropriate suite without weakening existing ones. Local dry-run is the only deploy command permitted. Report actual skips and test gaps. If a required SDK is missing, finish independent tests and leave that proof held.
>
> Push fast-forward only to the assigned branch. Open or update a draft against main with neutral Refs links. Do not mark ready, approve, merge, close issues or start another assignment. Return the full base, head and tree, changed paths, dirty-state audit, test commands and observations, real user-entry evidence for UI changes, known limits and next dependency. Preserve unfinished work. No destructive cleanup. The integration owner uses Review, Integration and Observe below before counting a result.

## R03 foundations

### A · Physical patch contract · XHigh

**After** the accepted plan and fresh baseline. **Own** `software/contracts/` excluding the B geometry export. Write the v3 codec, independent placement records, stable cable and instance identities, one-plug validator, migration, deterministic bytes and typed diagnostics specified in [architecture](architecture.md). Include raw positive and negative cross-language vectors and an occupancy-valid R01/R02 projection. Implement explicit legacy fan-out detection, original recovery and conversion preview. Preserve frozen v1/v2 readers and host holes. No engine or UI changes. **Prove** G1 and G2 at contract level with `pnpm test:contracts`, old fixtures, all role pairs, duplicate keys, capacity and unchanged failure snapshots. Give B/C/N the exact descriptor, diagnostics and fixture hashes.

### D · Isolated workspace · Medium

**After** the accepted plan and fresh baseline, independent of A. **Own** root package scripts, workspace list and lock, new package manifests, `apps/playground/` build scaffold and package boundary tests. Introduce the [workspace](architecture.md#packages-and-ownership) and separate clean app and docs build targets. Expose existing source through exports. Keep the current composed default, production paths and CI behavior. No public app route yet. Prove no docs DOM import, dev-only source leak or implicit runtime fetch. **Prove** frozen reinstall, separate builds, `pnpm check`, `pnpm build`, `pnpm check:site`, `node scripts/publication.mjs` and the existing Playground suite. Return import graph, exact commands, build file inventories and unchanged entry behavior. Hand shared root wiring to T.

### B · Geometry and capability manifest · Medium

**After** A. **Own** `software/panels/` and a focused binding check under `software/contracts/test/`. Read the real hub, panel, SVG, jack, tuple and slot records. Build deterministic joins and a classified inventory of all 15 families/20 faces. Describe part type and motion, position, physical revision, normal and enabled state per tuple. Keep fixed modes labelled. Generate no new hardware or docs output. **Prove** G3 on synthetic movement and direction faults, `python3 panels/export.py --check`, `pnpm test:contracts` and both adapter art scripts. Return the unsupported-part list and exact refresh workflow. Coordinate package registration with D.

### C · Runtime validation, audition and probes · XHigh

**After** A. **Own** `software/engine/` and audio-facing `software/web/{rack,worklet}.mjs` plus their tests. Do two sequential handoffs if needed. First add checked physical compilation and native validation, with v1/v2 replay isolated. Then add bounded audition, cancellation and read-only voltage probes without altering the monitor or event priority. Preserve stable plan images and stage/reset behavior. No editor changes. **Prove** G2, G4 preview acknowledgements and G8 with `pnpm test:contracts`, `pnpm test:dsp`, `pnpm test:engine`, `pnpm test:web`. Inject refusal, full queues, lost replies and stale generation. Measure queue and memory bounds, selected delayed IN vs OUT frames and no-probe parity. Return a tested C/API capability table for N.

### E · One editing session · XHigh

**After** B, C and D. **Own** `software/editor/` and the coordinated web-host facade. Extract the authoritative state, immutable command reducer, layout logic, selection, preview cancellation, transaction acknowledgement, import/export, compatibility playback, storage and bounded undo/redo. Keep the old island working through a facade. Produce replay vectors for both renderers and native. No parallel history inside UI. **Prove** G1–G2, G4–G8 headlessly with commands, fake storage failures and real worklet acceptance. Run contracts, engine and web suites plus package tests. Include stale edits, panic while pending, failed conversion and two instances with the same model. Return typed ports and command/state traces.

## R04 standalone Web

### W · Shell and playable controls · XHigh

**After** E. **Own** `apps/playground/` shell, browser adapters, panel and controls, plus isolated browser tests. Build full-height UI, thin responsive header, Start/Stop, always accessible Panic, compact notes, fit, pan, zoom, lesson selection, context menus, long press and keyboard. Implement [gesture rules](interaction.md#gesture-rules) for the actual enabled parts, including live audition, value entry, fine movement, reset and focus. Exercise unavailable latches and momentaries through synthetic fixtures only until supported. **Prove** G3–G4, G8–G9 in both themes with matched panel measurements and actual pre-release audio samples. Run app build/tests and `pnpm test:web`. Keep public docs unchanged.

### J · Both plug ends · XHigh

**After** W. **Own** app cable renderer, hit testing, endpoint picker and their tests. Use E's commands and the [plug state machine](interaction.md#plug-state-machine). Support occupied-IN shoulder pickup, OUT lift, reverse initiation, cancellation and unplug. Add explicit MULT guidance and non-drag alternatives. Keep a single stable preview even across scroll. No modifier or import bypass. **Prove** G2, G3, G5 and G8 with real pointer paths, touch, keyboard, an audio-to-gate trace, a held note and one forced refusal. Compare before/during/after document, generation, history and write counts. Run app and web tests.

### R · Module placement · Medium

**After** J. **Own** app rack module placement, browser picker, layout commands and tests. Implement HP insertion ghosts, neighbour displacement, row constraints and lock. Add, duplicate, move and remove multiple instances. Keep controls and cable ends above drag surfaces. Provide equivalent keyboard/menu movement. **Prove** G3, G5–G6 and G11 using different-width modules, edge scroll, both cameras in state, a removed target with monitor and automation, Undo and a continuing note. Run app and editor tests. Report geometry errors and verify zero new audio plans during reorder.

### V · Editable diagram · XHigh

**After** R. **Own** app node renderer, view switch, routing overlay, inspectors and paired end-to-end tests. Build [the second projection](interaction.md#one-screen) with actual part references, prop/value controls, signal directions, normals, cycle hints, volts and sample age. Support the same patch operations, selection, focus, shortcuts, undo, file and print. Never remount the session. **Prove** G4–G9 and G11 across both views with a held note, pending reroute, refusal and 100 switches. Run app, editor and web suites. Return matched images of the same patch and trace comparisons.

### T · Public entry and migration · XHigh

**After** reviewed W through V. **Own** launch links, old MDX route, chrome bindings, island retirement and scoped styles, docs/app build composition, publication allowlist and browser tests, root test wiring and deployment documentation. Follow the [route table](architecture.md#route-cutover). Keep app and docs independently buildable. Remove duplicate runtime ownership. Maintain old anchors, static catalogue, lesson links, sheet, print, search, protected 404s and same-origin storage. No account, Worker setting, deploy permission or manual production change. **Prove** G1–G11, both isolated builds and the composed Worker through home, old deep links and direct cold app URLs. Run full CI-equivalent verification and return a rollback checklist. Hold the draft until independent review. Observe handles actual main after a later authorized merge.

## Parallel platform work

### N · Native contract and host mock · XHigh

**After** B and C. **Own** `software/native/` and native fixtures. Build a native control-side codec, C boundary test client and host mock against the verified C API. Reuse the contract corpus and generated descriptors. Test two independent engines and stereo dual-mono presentation. Define eight stable normalized macro addresses, ramp scheduling across buffers, safe orphan behavior and full document restore without UI. No Apple signing or device dependency. **Prove** G1–G2 and G8 by differential JS/native bytes, diagnostics and renders, queued key-up traffic, variable blocks, rate rebuild and view teardown. Run native tests plus engine and contract suites. Hand I/U an ABI and reproducible replay report.

### I · iPad standalone · XHigh

**After** N with an approved Apple toolchain. **Own** `software/adapters/apple/Standalone/`, shared Swift presentation layer and simulator tests. Bind native Rack and Diagram to N, including touch, menus, keyboard, undo, import and print/share where supported. Own audio session lifecycle, endpoint selection and reconnect only in standalone. Keep renderer independent of scene lifetime. **Prove** G3–G9 with native UI tests, two matched layouts, pinch vs control arbitration, sample-rate/interruption mocks and headless replay. Record Xcode, SDK, chosen scheme and exact unsigned `xcodebuild` build/test commands. Missing toolchain holds this target only. No actual rig claim.

### U · Stereo AUv3 engine · XHigh

**After** N with an approved Apple toolchain. **Own** `software/adapters/apple/AudioUnit/` and host harness. Implement one editable rack per instrument, host-rendered stereo, sample offsets, eight stable automation addresses, ramps and self-contained fullStateForDocument. Use host MIDI and time exactly once. Keep render and restore independent of a view. **Prove** G1 and G8 with two dissimilar instances, split buffers, queued automation, deletion, corrupt restore, repeated open/close, UI-free restore and rebuilt sample rates. Run the native harness and unsigned Xcode tests. Report exact schemes and unsupported combinations. No signing, hosting other plugins or multibus scope.

### X · AU presentation · Medium

**After** I and U. **Own** `software/adapters/apple/AudioUnitUI/`, presentation integration and size tests. Provide a compact locked performance surface with explicit access to both editable projections within supported host sizes. Keep playback alive while closing the view. **Prove** G4–G9 using two independently restored sessions, host resize, voice hold, macro changes, view closure and matched standalone/expanded images. Run native and Xcode harnesses. Identify any UI capability missing from a constrained host. Actual AUM recall remains a separate evidence row.

### K · Rack adapter · Medium for FOLD, XHigh for new processors

**After** B and the selected model's kernel. **Own** `software/adapters/rack/` only. Begin with FOLD. Compare panel and host slots to B, audit state, sample-rate handling, reset, bypass, connected 0 V and channel policy. Reuse one pinned processor per instance and host cable ownership. For later tuples take one model per session. **Prove** G3 and DSP parity with `node software/adapters/rack/art.mjs`, the pinned SDK build, linked probe and render commands in [Rack README](../adapters/rack/README.md). Report SDK hash, panel deviations and unsupported features. Separate build and projected art from a real host load. Preserve manifest rights and keep binaries outside the repository.

### H · MetaModule adapter · XHigh

**After** K for the same tuple. **Own** `software/adapters/metamodule/` only. Use [pinned firmware, SDK and ARM instructions](../adapters/metamodule/README.md). Preserve static PNG layers, mapped knobs, jack directions, reset overloads and version checks. Keep host scheduling separate. **Prove** G3, art script, CMake cross-build, proof.py member/ELF checks and supported headless simulate.py traces including load-state reset. Report exact missing tools, member hashes and projected sizes. An archive is separate from a device load. No firmware update, installation or package publication.

## R05 and optional study

### L · Wider plan budget · XHigh

**After** C and exclusive engine ownership. **Own** `software/engine/` and versioned compiler checks. Inventory actual slot needs, passive components, observer channels and worst-case memory before defining a negotiated new ABI. Keep old sizes and semantics. Provide checked length/version, sparse membership, delayed edges through passive groups, bounded topology analysis, reset and probe tables. **Prove** G2, G8 and G11 on synthetic maximum and overflow cases, malformed images, rates and block sizes, old native/Wasm parity and a documented RAM/CPU budget. Run engine, DSP and web suites. Reject a wider plan on unsupported targets. No new public modules here.

### M1–M4 · One named capability slice · XHigh then Medium

**After** T and L, following the [module sequence](README.md#r05-module-sequence). Supply one family, variant, feature and exact pins in the assignment header. For each slice use sequential writers on one draft. First own `software/contracts/` and data joins in `software/panels/`, then `software/dsp/` and `software/engine/`, then the two view bindings, lesson and tests. Keep existing tuples. Declare exact enables and omissions, nominal volts and normalization, update revision and host slots, implement one kernel and carry it through native/Wasm and both interfaces. No unrelated models. **Prove** G1–G11 on changed capabilities, both old lessons and the following specific oracle. Run contracts, DSP, engine, web, package and adapter art suites before integrated review.

- **M1** Start with AR latch, shape and EOC. Verify every detent, pulse timing and release. Repeat by feature for OSC, AR, FOLD, B-MULT, VCF and MIX4 gaps. Check 1U bank count, LP vs dry path and per-channel/master isolation.
- **M2** Verify seeded NOISE streams, SH edge vs held input and button release, slew and AO signed offset. Promote lesson 03 only when the whole EOC → SH → AO → pitch route passes and is printable.
- **M3** Exercise MINMAX with a missing input, AB independent banks, MIX5 inverted and clipped signals, SEL-V selection and offset. Repeat same-model tests for applicable 1U faces.
- **M4** Test one-driver passive banks, floating jacks, chains, latency and rejected driver conflicts. Test SCOPES thru with the display frozen, actual frame timing and four-channel independence. Finish with a 15-family/20-face matrix, preserving measured-vs-modeled status.

### Z · Optional exchange study · Medium

**After** V and separate assignment. **Own** a design note and synthetic conformance cases under `software/compat/` only. Compare the public Zudo Web Synth interaction and a permitted schema with the [exchange policy](architecture.md#other-players-and-hosts). Prove round-trip of each explicitly supported field, list untranslatable events or modules and fail closed on fan-out. If no stable public schema exists return a link-only decision with evidence. No imported code, other repo edits, actual user patches or claim of general compatibility.

## Review and integration

### Review · fresh XHigh session for every final PR head

> Read-only review of the supplied PR at the exact base and head. Check changed and untracked scope, tests, pinned inputs, behavior against its card and G rows, license boundaries, publication and existing history. Reproduce relevant checks from a clean checkout. For UI exercise the built user route, keyboard and touch, inspect both matched states and verify actual processor receipts. Return blocking defects with reproduction, path and line, unverified claims and a scoped recommendation. Never approve your own edits. Re-review every fix, base refresh or head change. A reviewer report is distinct from a required GitHub review.

### Integration · coordinator only

> Only for a separately authorized implementation PR. Refresh the remote head, base, diff, checks, rules, unresolved discussions, actual approvals and independent review. Require a green current Central site validation, all applicable checks and the card evidence. Keep failures draft. Recheck any checks triggered by marking ready. Use a normal protected merge on the reviewed head only. No force, bypass, settings change or manual deploy. Serialize merges and wait for Observe before advancing the queue. Never treat this planning draft as implementation authorization.

### Observe · fresh Medium session after each authorized merge

> Record merge SHA, tree, push run, validation, actual automatic deployment conclusion and artifact identity. Follow DEPLOY.md read-only. Before T smoke the current /docs/playground/ route. After T use home, both old and canonical URLs, G9–G10, and compare the served audio hashes with the reviewed build. Report integrated, deployed and live-verified as separate states. If deployment was skipped or failed, state why, preserve the previous healthy version and hold affected dependencies. No retries of deployment, credential access or manual publish. Give the coordinator exact results for neutral tracker updates and a cleanup audit. Close nothing yourself.

For small deterministic evidence indexing or link maintenance, use Low with one named Markdown path and link verification. Do not assign design, audio, compatibility or release decisions to that role.

## Conditional observations outside software delivery

These are scoped trial prompts only if separately authorized. No automatic dispatch, recruitment, purchases, distribution or changes to other repositories. Return a dated report for the exact build and record unsupported tests. Use the [evidence matrix](acceptance.md#separate-evidence).

- **Players · Medium.** Use the unchanged lesson and print. Run the five-person slow, reroute, explain and identify tasks, then the diagram comparison. Record time and first hesitation without personal data. Separate real mobile interruption/rotation and print observations from automation.
- **iPad rig · XHigh.** After I/U/X, record iPad, OS, build, AUM and OXI model, firmware and connection. Test original ONE and MKII separately. Try direct standalone MIDI and AUM channel 1 without duplicate subscription. Exercise 60/72, velocity, CC to FOLD, MIDI learn, panic, one clock master at a time, transport, compensation, disconnect under hold, two instances, ramps, quit and headless recall. Record timing and dropouts at 44.1/48 kHz and 64/128/256 frames where supported.
- **Host rig · XHigh.** After K/H, use actual Rack FOLD with known external sources. Compare CV and BIAS at matched levels, inspect the widgets and reopen .vcv. Separately inspect 4ms Hub mappings for FOLD, BIAS, depth and I/O, .yml and compatible plugin identity. On an authorized device test preload, cold start, polarity, both panel sizes, sweep, reload and both core loads at named rates. Never update firmware.
- **Bench · XHigh.** Only after independent clearance of the exact revision. Follow the existing bench workflow and the scoped measurements in acceptance.md. Separate fit, passive loading and DSP differences. Recommend calibration as a new profile only for tested conditions. No physical decision follows automatically.
