# Two ways to edit one instrument

[Plan](README.md) · [Current behavior](evidence.md) · [Data and engine](architecture.md)

Everything below is proposed acceptance criteria. Start with a loaded lesson, change one sound, follow one cable, then switch views while it plays. A new player should be able to explain where the voltage goes and recover the previous sound.

## One screen

At `/playground/`, fill the visual viewport including safe-area adjustments. The only permanent chrome is a single narrow header. Show audio state and Start/Stop, Panic, patch name, Rack / Diagram, Undo and **+**. Move file, print, redo, fit, lock, Help and less frequent actions into an overflow menu as width shrinks. Keep the view switch, transport, Panic and menu reachable at 320 px. Allow a collapsible notes strip, scope, searchable module browser and contextual sheet. Keep the canvas usable without scrolling the document. Provide a return link to the relevant docs lesson.

The following sketches show the same saved connection. Actual views must use the project panels or accessible original node controls. The example values are software settings, never measurements.

```text
Stop   Panic   02 One envelope, two jobs    [Rack] Diagram    Undo   +   ⋯
┌────────────────────────────────────────────────────────────────────────┐
│  Notes  60   72     Pitch   Gate              Monitor   mix.out   ▿   │
│  ┌ OSC ┐ ┌ AR  ┐ ┌ B-MULT ┐ ┌ FOLD ┐ ┌ VCF ┐ ┌ MIX4 ┐               │
│  │     │ │ ASR │ │ A      │ │      │ │     │ │      │               │
│  │     │ │ ENV ●─● IN  J2 ●──────────● FREQ│ │      │               │
│  │     │ │     │ │     J3 ●─────────────────▶● CV 1 │               │
│  └─────┘ └─────┘ └────────┘ └──────┘ └─────┘ └──────┘               │
└────────────────────────────────────────────────────────────────────────┘

Stop   Panic   02 One envelope, two jobs     Rack [Diagram]    Undo   +   ⋯
┌ AR · motion ──────┐    ┌ B-MULT · split ┐    ┌ VCF · filter ─────────┐
│ MODE    ASR fixed │    │                │    │ Depth        +0.30   │
│ Rise       40 ms  │    │       A OUT 1 ●───▶● FREQ CV   J2   … V   │
│ Fall      100 ms  │    │                │    └──────────────────────┘
│ ENV  J6      … V ●───▶● A IN  A OUT 2 ●───▶● MIX4 · mix · CV 1 J6 │
└───────────────────┘    │ B IN  ← normal │    │ Depth        +0.625  │
                         └────────────────┘    └──────────────────────┘
```

Only the envelope branch is sketched. The full voice has eight cables. Selecting J3 highlights the same cable and destination in either view. Show actual signed volts with sample age where available, otherwise “stopped”, “stale” or “unavailable”. Never convert a nominal range or a value from the monitor into a live jack reading.

- **Rack** uses the actual approved front view, proportions, cutouts, lever positions, button state, indicators, plug ends and cable slack. Fixed and unavailable items explain their status on focus or tap. A visual screw, inactive switch or inactive jack cannot change sound.
- **Diagram** uses one node per instance plus the test strip and a distinct monitor tap. Header shows family, instance name, variant and revision details on demand. Put IN at left, OUT at right. Each row shows part reference, label, stable key on inspection, direction, connected peer or normal, nominal role and range. Give every active parameter an editable value, unit, bounds, default, fine adjustment and reset. Show live value separately from the saved setting when modulated. Use text, arrows, endpoint shapes and focus highlighting alongside color. Mark cycles and normal links. Cable paths should avoid controls. Follow source or destination, reveal, focus and centre its counterpart in either view.
- Switching projects the **same acknowledged patch**, selection, bindings, monitor, notes and history into the other layout. Preserve independent pan and zoom, restore focus by identity, centre on first visit, do not issue a sound command. Cancel an unfinished edit first, restoring an audition if needed. Keep a submitted edit pending once and show its result in whichever view is visible. Do not remount the audio owner. A held note retains its independent release listener.
- Context actions depend on target. Background opens Add, lessons, fit or files. Module offers move, duplicate, delete, lock and show in other view. Parameter offers edit, reset, binding and help. Plug offers move this end, follow, unplug and inspect. Right-click, keyboard menu key or Shift+F10, an explicit ⋯ button and stationary long press on non-momentary targets reach the same commands. Restore focus on dismissal. Cancel native context behavior only over a handled target. Keep native text editing.

## Gesture rules

Use one interaction controller in both views. Hit test in screen space after transforms. Resolve in order of open overlays, dedicated controls and jack centres, the nearest eligible plug shoulder, module background, then empty canvas. A cable body can highlight a route but cannot steal a control. Exclude occupied target centres from other hit areas. Under crowding present a labelled disambiguation list or magnified target with 44 × 44 CSS px choices. Never choose a different jack silently. Aim for 44 pt touch targets on native UI. Show focus, lock and the next legal action.

| Target | Pointer or touch | Keyboard and non-drag alternative | Mutation |
| --- | --- | --- | --- |
| Rotary | Vertical relative drag, up increases. Shift or explicit Fine gives 1/10 travel. Double click resets. Tap for value editor. | Arrows ±1% travel, Shift ±0.1%, Home/End limits, enter numeric value with unit or Reset. | Respect taper and bipolar centre. Preview sound as it moves. One undo at end. |
| Slider | Press track for absolute position or drag cap without an initial jump. Clamp to actual stroke and axis. | Same value operations. Announce current value and unit. | Use the same law in the node row. Cancel restores both sound and geometry. |
| Latching switch or stepped control | Select a labelled detent or drag to it. A short activation cycles only defined states. | Space cycles, arrows select adjacent states, labelled list chooses directly. | One discrete edit. Show software label when mechanical orientation is unknown. |
| Momentary button or note | Down immediately, release on up anywhere or loss of ownership. No delayed long press. | Space/Enter down and up, ignore repeat, separate accessible press/release actions. | Transient event only. Hold two keys, release either first. No held state in saves or undo. |
| Module or node | Drag title or blank face. A ghost and insertion mark show placement and all affected neighbours. | Move command, arrows, Enter to commit. Also place before/after named neighbour or choose row. | One layout edit. Keep sound order, identity, phase and edges. |
| Canvas | Pan on background or middle drag. Two-finger pan/pinch and zoom buttons zoom about centroid. Fit all or selection. Edge-scroll during cable and module drag. | Focus canvas, arrows pan, +/− zoom, Fit, focus next node and jump along cable. | Camera only. Keep viewports separate. No patch history spam. |

Suggested starting thresholds are 4 CSS px for mouse drag, 8 for touch, 500 ms stationary long press. Cancel the timer on movement, second touch or release. Capture each pointer by ID. A second touch before commitment to a control selects navigation with zero edits. Once dragging a control or plug, ignore extra navigation touches until release. Independent performance fingers remain usable. Pointer cancellation, capture loss, orientation change during a drag or explicit Cancel restores the starting edit. Suppress any trailing synthetic click. Escape also stops audio as today. Blur releases gesture and note owners. Hidden page, interruption or uncertain release ends or panics the session with explicit restart. Panic must stay operable during menus, full queues and a pending edit.

Rack placement uses integer HP slots in compatible 3U or 1U rows. Snap to nearest boundary, resolving ties to the left. Insertion shifts overlapping neighbours to the right in their old order. Show every shift before commit. Reject an incompatible row, a displaced locked neighbour or overflow. Never shrink panels to fit a slot. Diagram moves use independent world coordinates. Duplicate creates a new stable ID with copied parameter values and new positions, no cables, automation, live state or monitor selection. Removal previews incident edges and bindings, then deletes both positions and incident edges, silences a removed monitor, deactivates its bindings and releases affected notes. Undo restores topology without replaying a held key.

## Plug state machine

1. **Idle → armed.** Capture pointer, starting document revision, jack ID and any cable ID. A tap, click, Enter or Space selects. Dragging a visible plug or the first short section of cable next to its socket must work. At 1× test centre and 8 CSS px along the lead. The socket and lead name the same end.
2. **Armed → preview.** Empty jack holds the first endpoint. A plugged IN lifts only the destination, retaining the OUT. A plugged OUT lifts only the origin, retaining the IN. Render the moving end, dim the replaced edge and highlight eligible targets with reason text for invalid ones. Sound, history and storage stay unchanged. Lock refuses all cable edits including shortcuts.
3. **Preview → proposed.** Choose an opposite free endpoint when starting empty or the same direction as the lifted end when moving. Normalize to OUT → IN regardless of start. Release on the original end is a no-op. Occupied target, same-direction pair, capacity, stale revision, background or cancellation restores the old route. Only an explicit Unplug target, menu command or Delete on a selected plug removes it. No silent replacement.
4. **Proposed → acknowledged or restored.** Validate the whole candidate with the old edge removed exactly once. Reroute keeps the cable ID. One accepted change adds one undo snapshot. Refusal restores both projections and the old audio. Report the reason and keep focus. Undo/redo use the same validation and acknowledgement path. Allow tap-tap, connected-jack list and keyboard equivalents, including choosing an end on the diagram.

All active voltage outputs can drive all free active voltage inputs, including self-feedback, audio into SIG, gate into signal, CV into pitch or audio, and test sources. No semantic type filter or hidden adapter. A receiver applies its own law. One cable per jack, including each test-strip OUT. Suggest inserting B-MULT to split, P-MULT when supported or a mixer to combine. The suggestion never wires anything silently. [Topology and legacy policy](architecture.md#one-plug-per-jack) also bind imports and programmatic edits.
