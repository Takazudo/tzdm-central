# Playground roadmap · from the first patch to a dual-view instrument

**Planning proposal after R02.** Nothing in this directory activates implementation, modifies the deployed site or clears a hardware hold. The software can be completed independently of fabrication. The product goal is a player who can move a cable on a physical-looking panel, switch to a readable signal diagram while the note continues, edit a value there and return to exactly the same rack.

| Read this | For |
| --- | --- |
| [Evidence and gaps](evidence.md) | Public entry-point checks, completed scope and pinned upstream references |
| [Interaction specification](interaction.md) | Paired sketches, plug and control semantics, touch, keyboard and error recovery |
| [Architecture and migration](architecture.md) | Package ownership, patch v3, ABI, geometry updates, routes and host limits |
| [Acceptance matrix](acceptance.md) | Reproducible checks G1–G11 and independent evidence gates |
| [Implementation prompts](prompts.md) | Dispatchable assignments, review, merge and post-merge observation |

**Baseline.** [R01](https://github.com/Takazudo/tzdm-central/issues/68) and [R02](https://github.com/Takazudo/tzdm-central/issues/85) are completed history. Preserve the [verified merge](https://github.com/Takazudo/tzdm-central/pull/92) at `389f820833fd564cf1533c048870e36f4fd7e48a`, [its deployment evidence](https://github.com/Takazudo/tzdm-central/actions/runs/51976087654), the [20 HP and 40 HP lessons](https://tzdm.zudolab.dev/docs/playground/), original IDs, legacy files, catalogue, print and engineering links. Six families are playable in partial software models. The other nine and remaining controls require explicit implementation. Hardware and release-data work including [#1](https://github.com/Takazudo/tzdm-central/issues/1) and [#3](https://github.com/Takazudo/tzdm-central/issues/3) stays separate.

## Decisions to review

1. Stay in tzdm-central. Build a private pnpm application at `apps/playground`. Make `/playground/` the full-viewport app and keep the old documentation page as a static entry with its anchors.
2. Have one authoritative versioned patch, one command history and one audio owner. Rack and Diagram both edit it. Use independent layouts and cameras. Keep the native route free of browser dependencies.
3. Every active output is a voltage source for every free input. One physical cable per jack. Split with actual B-MULT or modeled P-MULT contacts. Keep legacy playback and explicitly convert old branches. Do not silently change their sound.
4. Pin machine-readable geometry separately from electrical behavior, DSP, calibration and host bindings. Preserve historical files and stable labels for automation even as designs change.
5. Build toward all fifteen software families and twenty variants. Completion requires reviewed capability coverage and actual software tests per target. No shop registration, sales, inventory or distribution round. Existing historical links and completion records remain intact.

## Dependency map

```mermaid
flowchart LR
  A["A · contract"] --> B["B · geometry"]
  A --> C["C · runtime"]
  D["D · workspace"] --> E["E · session"]
  B --> E
  C --> E
  E --> W["W · shell + controls"]
  W --> J["J · plugs"]
  J --> R["R · placement"]
  R --> V["V · diagram"]
  V --> T["T · cutover"]
  C --> N["N · native codec"]
  B --> N
  N --> I["I · iPad"]
  N --> U["U · AUv3 core"]
  I --> X["X · AU editor"]
  U --> X
  B --> K["K · Rack"]
  K --> H["H · 4ms"]
  C --> L["L · wider plan"]
  L --> M["M · module slices"]
  T --> M
  V --> Z["Z · optional exchange study"]
```

An arrow requires a verified predecessor. D and A can start from the same verified main after separate dispatch. D owns manifests and root wiring. A owns schema and fixtures. B and C can then progress independently. Serialize writers on shared files. A native or SDK backlog never delays Web. L can begin after C once its shared engine files are free. Keep wider behavior disabled until the owning module passes its vertical tests.

| Round | Outcome and boundaries | Exit |
| --- | --- | --- |
| R03 · A, D, B, C, E | Contract and legacy behavior, isolated package builds, generated geometry joins, checked plan path, live preview events and bounded probes, then one editor session. Land green foundations behind the existing entry. | G1–G3 and G8 plus headless transaction and parity tests. Production still runs R02. |
| R04 · W, J, R, V, T | Build the full-screen app privately in slices. Audition controls, move either cable end, drag modules, edit a prop/value graph and switch without a restart. T alone transitions the public routes after an integrated review. | G1–G11 for the six-family scope, both lessons, old links and the actual deployment check. No partially functional public editor. |
| Parallel native · N, I, U, X | N tests a platform-neutral reader, plan builder and mock renderer. I and U can proceed independently with a suitable Apple toolchain. X connects the native projections to compact and expanded AU. | Headless replay, simulator/native build and two-instance restore recorded separately. Device claims require a later run. |
| Parallel hosts · K, H | Extend the existing FOLD proof with registry-based conformance. Port one supported tuple at a time after its model lands. Keep native host constraints visible. | Each adapter has separate build, projection and simulation receipts. A missing SDK blocks only its own proof. |
| R05 · L, M | Expand model support in the order below. Newly enabled parts must work in both projections. Carry each verified tuple into the platform queues independently. | Full capability ledger per family and variant, no unexplained decorative or unsupported controls. G1–G11 rerun for each changed surface. |
| Optional Z | Evaluate exchange with Zudo Web Synth using synthetic fixtures in central after the diagram works. | Written compatibility table or a documented decision to remain link-only. No external changes. |

### R05 module sequence

Track a row per model revision, physical variant and target. Record declared controls and jacks, enablement, model coverage, known approximations, native/Wasm parity, both editable views, host proof, loaded host, real device and physical calibration in separate columns. Never count a panel drawing as playable or a green common test as host coverage.

1. **M1 · Finish the six.** Audit every part against the actual register. First deliver a real latching control, AR modes/shape and EOC with explicit signal behavior. Then complete remaining AR ports, OSC modulation, duty and sync, FOLD and B-MULT coverage, VCF outputs and dry gain, remaining MIX4 channels and master CV. Keep the original pinned lesson tuples available. Each change needs its own model evidence. Deliver B-MULT 1U with a single bank.
2. **M2 · Catch a voltage.** Seeded NOISE colors, SH sampling, momentary button and slew, AO attenuation/inversion and offset. Implement in that order. Use AR EOC to clock SH sampling WHITE and drive OSC pitch through AO. Test the threshold, manual press/release, bounded pitch and repeatable trace before making lesson 03 playable.
3. **M3 · Compare and perform.** MINMAX normal behavior, AB switching, MIX5 signed levels and clipping, SEL-V offsets and selection. Land one family per reviewed slice with reference signals and one playable example. Include remaining 1U variants of NOISE, AO and AB using their own pins.
4. **M4 · Passive and visual.** P-MULT 1U/3U bank tests and four SCOPES channels with transparent thru and independent time/voltage displays. Pin timing and bus rules. Keep electrical loading and real display fidelity explicitly open. Audit all 15 families and 20 panels including each signal path and each visible control. Unsupported targets stay listed with a reason.

## What changed in the sequence

| Prior milestone | Current disposition |
| --- | --- |
| 11 · First players | Preserve the five-player task and print check as an optional [observation](acceptance.md#separate-evidence). No contact or user study in software CI. |
| 12 · Six-module note | Completed as R02. Keep its frame, release and normal tests. No second implementation ticket. |
| 13 · Native touch and stereo AU | Split into N, I, U and X. Mock first, independent of Web completion. |
| 14 · OXI and AUM | Separate authorized device session after native software. Record exact versions, routing, rates and interruption evidence. |
| 15 · Rack and 4ms rig | Distinguish SDK work K/H from loaded-host and physical rig trials. |
| 16 · Calibration | Optional revision-specific comparison only after applicable holds clear. No dependency back into software completion. |
| 17 · Product registration | Removed from the forward plan. No assignment, issue, acceptance dependency or implied sale. |

## Next decision

Review the proposed URL, explicit conversion of legacy branches, file bounds and host capability scope together. They have working defaults in this plan. Wider plan memory budgets, passive-net timing, unsupported host controls and the first cross-player format subset need measurements in their owning sessions. None justifies changing the live editor now. After review and a new implementation dispatch, start A and D. Use the [prompt handoff](prompts.md) to refresh main, the tracker and actual prerequisites first.
