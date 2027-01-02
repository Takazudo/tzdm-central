# Playground

Use the frozen root install with Node 24 and pnpm 11.5.2. Set `ZIG` to the
absolute path of the SHA-verified Zig 0.14.1 executable from the site workflow.
Install Playwright Chromium or set `CHROME` to a local Chromium executable.

| From the repository root | Result |
| --- | --- |
| `pnpm build:docs` or `pnpm build` | Worker root in `doc/dist` with both the rack and the docs island |
| `pnpm build:playground` | Independent app root in `apps/playground/dist` and SHA-256 inventory |
| `python3 -m http.server 3000 --bind 127.0.0.1 --directory apps/playground/dist` | Local rack at `/playground/` |
| `pnpm --filter @tzdm/playground test` or `pnpm test:packages` | Build boundary, repeat build, synthetic inputs and browser matrix |
| `pnpm test:web` | Editor, host, processor and package tests |

Set `W_CAPTURES` to a private directory outside the checkout to keep the
synthetic browser screenshots. The test driver observes the production
AudioWorklet port and checks raw volts and monitor samples before pointer up
against a fresh Wasm render from the recorded frames. A second render omits
the current gesture to check that the audible signal actually changed.
Both lessons exercise paced drags and a 14 CSS px touch drag over one
second. The second lesson keeps Note 60 held through both edits.
Browser emulation gives no physical multitouch, listening or device proof.

## Entry and controls

A clean visit opens one empty 84 HP 3U row. Add OSC revision 1, then
right-click a free span, hold still for 500 ms on touch, or press Shift+F10
on the stage. Search for FOLD and select it to add at the displayed Left HP.
The + button opens the same picker. Use More actions → Add module for
precise row, neighbour and HP placement. Review any shifts before placing.

Drag OSC TRI to FOLD IN. Choose FOLD OUT in the monitor, or open the OUT
actions and choose Monitor this output. Start with volume low and drag the
FOLD slider. Monitoring leaves the jack free. Switch to Diagram with V.

Try a patch opens Folding a triangle. The patch name opens Lessons, including
the original JSON files and links to `?lesson=01` and `?lesson=02`. A bare
visit restores local work first. Choosing a lesson or New rack preserves a
different saved rack until you explicitly replace it with Save locally.
Use Undo to return to the previous rack. Lesson 01 loops. In lesson 02 hold
60 or 72, or use the separate Press and Release actions. Panic mutes and
requires Resume. Escape, page exit or lost window focus stops playback.

- Drag an outlined knob vertically. Tap or press Enter for numeric entry.
  Press a slider track to set its absolute position or drag its cap relative
  to the starting point. Fine and Shift reduce travel tenfold. Delete or
  double-click a dial to reset. Choose Controls & jacks for large targets.
- Pan on the background or with the middle button. Pinch with two fingers,
  or focus the stage and use arrows, +, − and F. Brackets move between
  modules. Select a part by right-click, Shift+F10 or a stationary hold.
- The menu includes files, print, history, Help and the patch book link.
  Save locally writes the v3 key. Opening a lesson or JSON never autostarts
  or writes that key. An accepted edit can save. The v1 key stays untouched.
  Opening a patch restores its rack view even when the panels match.
  Older patches with one output feeding multiple inputs play read-only.
  Download JSON preserves the original file. Undo returns to the patch
  you were using before the import.
- Inspect an active socket for software volts and sample age. Readings expire
  after 250 ms of wall time or scope lag (12,000 frames at 48 kHz). A lost
  packet can exhaust probe credit until restart. No hard real-time guarantee.

## Explore the jacks

In Lessons, choose **Patch lab** and press Enter on OSC SIN → Choose jack.
All eleven inputs in this patch are free. Try the oscillator’s own pitch input, then Undo.
A monitor tap on TRI takes no plug. Colours suggest typical uses. Each
cable sends the previous sample’s voltage to any implemented input.

- From revision 2, OSC has 1V/OCT and AR is an ASR without the loop. Drive SIG high
  (≥2 V) for rise and low (≤1.2 V) for release. From the classic panel,
  select the unavailable input or open Modules to preview the switch.
  Oscillator phase can restart. Check settings and use Undo to go back.
- The newest revisions add [14 more inputs](../../software/contracts/receivers.md):
  OSC 3 FM, PWM and SYNC, AR 3 RISE CV and FALL CV, VCF 2 RES CV and
  GAIN CV, MIX4 2 IN and CV 2–4 and M CV. Choose **New inputs** to hear some.
  Saved racks keep their revisions. Open Modules to switch one.
- Raise the LEVEL of each MIX4 channel you use. Use B-MULT to fan out a signal.
  Its B bank follows A until a B plug arrives, even a silent one.
  A slashed jack has no active binding. There is no dedicated trigger
  or clock input. See [#104](https://github.com/Takazudo/tzdm-central/issues/104).
- Choose **One oscillator, several jobs** to hear TRI through FOLD.
  B-MULT sends SIN to FOLD CV and AR SIG. Inspect ENV in Diagram
  or move its plug from BIAS CV. Only Start requests sound.
- Lift either end and move it to a free jack of that direction. To
  change an occupied input from another free output, select it in the
  occupied list and review both routes. Confirm to keep the cable ID.
  Use Move destination on a connected output to leave its source fixed.
- Patch test pitch, gate or velocity and hold 60 or 72. For CC1,
  choose More actions → Set CC1 and send 0–127 (0–5 V) or reset to 0.
  Manual values are transient. No MIDI permission is needed.

## Handoff

The shell owns a single editor session with the Web audio port. The checked
panel manifest is filtered to the six approved faces at build time. The
output includes HTML, CSS, one bundled browser module, original pinned SVGs,
one worklet and its two engines: `wide.wasm` for version 3 racks and
`engine.wasm` for older patches. Only Start requests audio. The build
rejects unexpected output files and symlinks. Use an empty directory for
the first new build if a previous static receipt is still present.

Rack placement uses integer HP at 5.08 mm pitch. The panel art keeps its
original width and height. Each camera stores pan in world mm from the
centre and zoom relative to 4.5 CSS px/mm. Fit centres the occupied extent.
Older lessons without a rack camera start in Fit. Fit follows resizing while
the document is open, including after Undo or Redo. Actual size sets exactly
100% and keeps the current pan. Save and Download JSON store the measured
pan and zoom. Opening a v3 file restores those numbers, including a centred
100% view. Choose Fit again to adapt the rack to a different window.
The wire layer draws the current endpoints and never intercepts controls.
J owns interactive plugs, R owns placement and V owns Diagram. T owns route
composition and the docs links. The rack opens at `/playground/`. The original guided experience remains at `/docs/playground/`.

## Editing a project

Choose **Split** to work in both projections. Drag empty space to pan, pinch
to zoom and continue with either finger. Drag a diagram node by its heading.
Zoom and Fit target the last active pane. On narrow screens the two panes
stack. A short landscape viewport places them side by side.

Use **Add** for a playable revision. **Module library** also describes
non-playing panels. The reference catalogue covers 17 definitions, 28 panels
and 108 callouts. Its internal routing is explanatory. Only enabled ports from
the pinned manifest can carry a signal. For example OSC J6 (TRI) connects to
FOLD J1 (IN). The 1U B-MULT is layout only and cannot replace the playable
two-bank module. Keep the bank B cables on the 3U instance.

Choose **Row pattern & guides** and enter `3 3 1` for a repeating 7U layout.
Set the origin row and add guides, then drag the HP handle or enter a number.
A guide can repeat or snap either edge without becoming a width limit.
Open a library panel to add a labeled layout-only instance. For playable
instances, the panel tab under **Details** accepts virtual row and HP
coordinates separately from the engine slot. A virtual move keeps the
original v3 placement for JSON compatibility. Resolve overlap and height
conflicts before applying. Project coordinates accept −10000 through 10000.
The original layout still has a maximum of 32 rows and 512 HP per row.

Right-click a module, hold it still or press Shift+F10 on a node heading.
Open **Details** for properties, reference paths and localized notes. Notes
support headings and bold with literal HTML. In the inspector drag the grip
or use arrow keys on it, with Shift for resizing. Use the dock button for a
side or bottom panel, or switch between full and half height on a phone.
The language button also switches appearance. English is the fallback.
Some technical controls and messages currently remain in English.

**Mute outputs** temporarily disconnects the selected instance's outgoing
audio paths and monitor. Normalled inputs may become active. Unmute restores
the original connections. **Cables** edits a single lead or all existing
leads. Set the default for new leads separately. A cable may also be selected
by its stroke. Cancel or Escape rolls back previews. Apply records one edit.
Rack sag and opacity do not change the diagram or sound.

Use **Download project** and **Open project** for the full project. Original
JSON actions retain their previous format. The local companion at
`tzdm.playground.project.v1` is restored only with a matching v3 document
on bare launch or return via Back. Explicit lesson links still load that lesson.
When another document owns the saved rack, use **Save locally** and confirm
replacement even if the playable JSON is identical. Camera positions beyond
the v3 camera range last only while the document is open. Use Fit after reload. Export before
leaving if storage is unavailable, full, or protected by a conflicting copy.
No new output paths or audio processors are published.

Run the app tests from the package directory with the verified toolchain.
`project.test.mjs` checks identity, layout and history. The workspace browser
test includes the compact Split interaction sequence in `test/split.mjs`.
Device emulation does not establish physical Safari behavior.

The Rounded glyphs in `src/icons.mjs` are from Zudo Icons under the MIT
license reproduced there. The [authoring guide](../../doc/src/content/docs/playground/module-authoring.mdx)
and [日本語版](../../doc/src/content/docs/playground/module-authoring-ja.mdx) describe
how the build discovers each module and joins its reviewed drawing by panel ID.
The inspector resolves panel routing first, including a deliberately empty graph.
Library jacks are descriptive. A placed, playable part still requires the exact
manifest tuple and a matching target. Production art remains limited to the
six approved SVGs.
