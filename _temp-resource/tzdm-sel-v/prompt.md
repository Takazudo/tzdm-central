# Build tzdm-sel-v

Implement the selectable voltage module for Eurorack 3U, **8HP, one board**, in https://github.com/Takazudo/tzdm-sel-v. Take it from an empty repository to a finished and merged digital design, then list it in the hub of the series, https://github.com/Takazudo/tzdm-central.

The accepted design is in `brief.md` beside this file: function, circuit, panel positions, parts and first simulation. Read it first. It separates the owner's decisions from choices that you may change with a reason. The folder is on a branch of tzdm-central that is never merged:

- Pull request: https://github.com/Takazudo/tzdm-central/pull/59
- Folder: https://github.com/Takazudo/tzdm-central/tree/a99315101a34cf4d31b56ab772580add9144adfa/_temp-resource/tzdm-sel-v
- To get the files: in a tzdm-central checkout, `git fetch origin pull/59/head`, then read them from commit `a99315101a34cf4d31b56ab772580add9144adfa`.

You need nothing from any earlier conversation. Everything is in that folder and in the public repositories named here.

## Environment

Run in Claude Code Cloud using the Project feature. This is the only allowed environment. All tasks can be finished there: real parts are not needed, because physical checks stay documented holds.

- One manager session owns the queue, the decisions, the review and the merges. The tasks depend on each other, so doing all of them one after the other in one session is fine. Use child sessions only where the Project really offers them, and only for bounded independent work, such as the documentation text while the board is routed. Give a child its base commit, files, acceptance criteria and checks, and review what it returns. Never let two sessions edit the same files.
- Attach these repositories: tzdm-sel-v and tzdm-central for writing, the other tzdm repositories for reading. If a repository cannot be written, name it to the owner and go on with the rest.
- Node 24, pnpm 11.5.2, KiCad 10.0.9. KiCad and the Python packages are pinned with URL and hash in `.github/workflows/kicad.yml` of tzdm-vcf; use `/usr/bin/python3` for `pcbnew`. ngspice 42 and numpy come from the Ubuntu 24.04 archive. Look for an installed Chromium before you download one.
- If a tool cannot be installed, record that check as NOT RUN with the reason, never as passed.

## Series rules and references

Read these pages of tzdm-central before you design. They hold the rules and lessons of the thirteen finished modules, and they win over this text if they are newer:

| Page | For |
| --- | --- |
| https://tzdm.zudolab.dev/docs/project/develop-a-module/ | Steps of a module, traps of the checks, where new knowledge goes |
| https://tzdm.zudolab.dev/docs/architecture/rules/ | Common rules: words for the status, signals, centre click, JLCPCB assembly, names, how to add a module |
| https://tzdm.zudolab.dev/docs/architecture/design-practice/ | Mistakes that must not be repeated |
| https://tzdm.zudolab.dev/docs/architecture/shared-circuits/ | Blocks to copy, with their source module |
| https://tzdm.zudolab.dev/docs/architecture/dimensions/ | Panel, board, jack, slider, toggle and header sizes |
| https://tzdm.zudolab.dev/docs/architecture/panels/ | Panel look, metal, screw holes, names |
| https://tzdm.zudolab.dev/docs/project/catalog/ and /docs/project/hand-parts/ | Shared parts, and parts that are hard to buy |

The sources of these pages are under `doc/src/content/docs/` in tzdm-central. Its `catalog/`, `signals/`, `panels/` and `prints/` folders each have a README with the commands.

Repositories to copy from, at the commits seen on 25 December 2026. Look at `main` first and take newer work.

| Repository | Commit | Take from it |
| --- | --- | --- |
| [tzdm-central](https://github.com/Takazudo/tzdm-central) | `b46d0cf` | Shared part records, jack footprint and symbol, panel generator, checks |
| [tzdm-vcf](https://github.com/Takazudo/tzdm-vcf) | `2eada7c` | **Main base.** Same panel and board size, three sliders with lamps, small pots with centre click, `cv_depth()`, `lamp()`, power entry, -5 V, documentation, CI, generators, board checks, 3D viewer |
| [tzdm-ar](https://github.com/Takazudo/tzdm-ar) | `1312067` | Toggle 2MS3T with evidence, footprint, height ring, panel names of its three positions, checks of the lever direction |
| [tzdm-sh](https://github.com/Takazudo/tzdm-sh) | `6bd83ac` | UA78L05A supply |
| [tzdm-b-mult](https://github.com/Takazudo/tzdm-b-mult) | `c75aec9` | Output that is exact at the jack and stable with a cable |
| [tzdm-ao](https://github.com/Takazudo/tzdm-ao) | `492d44b` | The behaviour that each channel follows; part record of the OPA4197IDR |

Read those repositories only. Never write to them.

Rules that matter most here:

- **JLCPCB assembles everything.** The placement file lists every soldered part, front and rear.
- Zero in the middle means a centre click, and never a slider. A slider has no click.
- Shrouded power header, black solder mask, black anodised 1.5 mm panel with white print, front of the board 10.0 mm behind the panel.
- Files are generated from code: `hardware/shared/gen/spec.py`, `cad/layout.py`, `panel.py`. Never edit the output by hand. A rebuild gives identical files.
- Nobody invents an order code, a pin map or a value. A missing fact is written down as missing.
- Say for every number whether it is measured, simulated, calculated or from a data sheet. Never call the module validated, qualified or released.
- All repository text is English.
- A fault in one of the owner's packages (`@takazudo/*`) becomes an issue in the repository of that package.

## Boundaries

No orders, payments, quotes, uploads to a maker, contact with suppliers, Cloudflare or DNS changes, or changes of repository settings. Fabrication files may be generated for review only. No Git LFS. Do not store models of Texas Instruments in the repository. No force push and no amend.

Not part of this task: a 1U version, a fourth channel, pitch-exact voltages, gate control of the switch, a second board.

## Start

1. The repository was empty on 25 December 2026. Look again, and reuse what has appeared.
2. A pull request needs a base, so make `main` with one small commit: a README with the name and "work in progress". This is the only direct commit to `main`.
3. Before you write design files, make an epic, "Build tzdm-sel-v, 3U 8HP", with four linked sub-issues S1 to S4. Search for existing ones first. Put scope, decisions, acceptance criteria and dependencies into them, so that each can be understood alone. Creating, updating and closing these issues is part of the task and needs no extra confirmation.
4. Use the issues as notebook. At each milestone and before a pause write down decisions, commands with their results and commits, blockers and the next action. Read an issue again before you edit it.

## S1: foundation and circuit

Start from tzdm-vcf. Rename everything, and remove the filter, the VCA, the 2164 chips, the REF5050, the trimmer and all text about them.

- **Site and CI:** jobs `docs`, `kicad` and `signals`, publication check, 3D viewer. Site https://tzdm-sel-v.zudolab.dev, Worker `tzdm-sel-v`, GitHub environment `tzdm-sel-v-docs-production`, variable `SEL_V_PRODUCTION_ENABLED`. The production job stays off until the owner makes these settings. Write the names into `circuit/WORKFLOW.md`, and say in the docs that the site is not live yet.
- **Agent instructions:** copy `CLAUDE.md` and `AGENTS.md` of tzdm-vcf with the section "Look at tzdm-central first".
- **Part records:** same record name for the same part, shared facts equal to central (`circuit/central-parts.json`). New for all modules is the toggle 2MS3T1B1M1QES-5, C908281. Extend central's record `component-dailywell-2ms-toggles` in a small central pull request first. Prove its lugs, slot size, pin numbers and lever direction from the maker's drawing. If you use the OPA4197IDR, its record moves from tzdm-ao into central too, because two modules then use it.
- **Circuit** as in `brief.md`, one source with sheets for channels, switch and main, lamps, and power.
- **Netlist check** with failing-mutation tests: pin map of every part; clockwise end of each pot (channels at GND, OFFSET at the jack); slider ends and lamp pins (B plus, E minus, L free); order of the three switch positions; signals taken before the 1 k resistors; OFFSET without a way to OUT 1 to 3; both capacitors of each attenuverter; feedback of MAIN taken at the jack; diode directions; supply and header pins; switch contacts of input jacks on GND and of output jacks open; spare amplifier tied off.
- **`circuit/jacks.json`** for the 8 jacks.
- **Simulation.** Use a simple model fitted to the data sheet, and also the TI model if it can be fetched; keep the TI file out of the repository.

| Gate | Pass |
| --- | --- |
| MAIN against the chosen OUT, OFFSET empty, 100 k loads on all outputs | State the difference. Its cause is only the 1 k output resistor of OUT and resistor tolerance |
| Slider at both ends | 0 V within 20 mV, and 5 V within the tolerance of the regulator plus 2 %. Never below -20 mV |
| Attenuverters at -1, 0, +1 | Within the tolerance of resistors and pot; state the worst case. With 0.1 % resistors where the cost is small |
| Attenuverter at the centre, 1 kHz and 10 kHz | State the leak with equal capacitors and with 5 % capacitors |
| Channel not chosen, position 1, 2 and 3 | -60 dB or less at 10 kHz, with 1 pF across an open contact and again with the track capacitance after S2 |
| Loss from IN to MAIN at 10 kHz | 0.5 dB or less |
| Every amplifier, outputs with 0 to 10 nF | Phase margin 45 degrees or more, overshoot 25 % or less. **The first version of MAIN misses this, so change its compensation.** The output cell of tzdm-b-mult is a start |
| One output shorted, or on +/-12 V | The other outputs do not move; parts stay inside their ratings |
| +/-12 V on every input, module on and off | Parts stay inside their ratings |
| IN 5 V + V 5 V + OFFSET 5 V, and the same with 10 V | State where it clips; no change of sign when it clips |
| Switching through the positions, also with an open contact in between | No jump beyond the two levels, except the passing of channel 2 |
| Supply current, all lamps bright | State it for both rails. Expect about 25 to 35 mA |

Do not widen a limit to make the circuit pass. Name as bench items: the click while switching, feel of the slider, contact at tiny currents, lamp brightness, the electrical zero at the click of the pots.

S1 is done when ERC is clean, a rebuild gives no difference, the gates pass or are honestly NOT RUN, `verification/validate.sh` and `verification/kicad.sh` pass, no text of tzdm-vcf is left that does not apply, and CI is green. Merge it.

## S2: board and panel (after S1)

- Panel 40.30 x 128.50, board 40.0 x 109.8 mm, 1.6 mm. Take the panel positions from `brief.md`. **The arrangement is accepted by the owner.** Small shifts up to about 1 mm are yours. A wider panel or another arrangement is the owner's decision: show the collision with its size and ask.
- Two layers first. Go to four when the ground copper on the rear is below half or breaks into pieces. Small parts go on the rear.
- Keep `COM` with the toggle, the 4.7 k and the buffer input short and away from V1 and V3: this node decides how much of the other channels is heard. Keep the attenuverter inputs short as well. Repeat the leak simulation with the track capacitance.
- The toggle needs plated slots for its lugs, and a printed ring of 1.4 mm between body and panel, as in tzdm-ar.
- The panel generator prints the names of toggle positions for a lever that moves up and down. This lever moves left and right, with 1, 2 and 3 around it. Add that to the generator in central first, with its test, without changing any other panel. Then sync the copy.
- Names stand above the jacks. The print shows OUT 1 to 3 running to the switch and to MAIN, and OFFSET through ATTEN to MAIN. `panel/sketch.svg` is the accepted look.
- `layout-tools/` holds the placer and router that made the board of tzdm-vcf. They are optional.

Deliver, in the same form as tzdm-vcf: `cad/layout.py`; board, panel, drawings, Gerbers, drill files, parts list and placement file; rear print with name, functions, polarity, "-12 V RED STRIPE" and test points for VCC, VEE, +5 V, -5 V, GND, V1 to V3 and COM; 3D model with sliders, pots, toggle, jacks and header; and the checks with failing-mutation tests for DRC with schematic parity, bore to axis, turning directions, slider and lever direction, clearances with tolerances, header and cable socket, heights, washers and nuts, plugs, and finger room at the toggle.

Report two things plainly: what the 0.05 mm between front parts becomes with the largest tolerances, and the free space around the toggle lever with plugs of 8 and 10 mm in OUT 3 and MAIN. Make a page or PDF of the panel at 1:1 for printing, so that the owner can try the finger room on paper.

S2 is done when a rebuild gives no difference, all checks pass, you have looked at the front, rear and 3D pictures, and CI is green. Merge it.

## S3: documentation (after S2, text may start earlier)

- Interactive 3D viewer with pinned model, and the generated parts list.
- Overview; how to use it (three fixed voltages, offset for an LFO, switch for audio, OFFSET with its knob, clicks while switching, why the sliders are not for exact notes); architecture with net table, diagram and gain formulas; why 8HP and one board; assembly order; first bring-up; verification, holds, bench tests, decisions and next actions. The Decisions page keeps the owner's decisions apart from choices of the work, and has a table of what changed against `brief.md`, with reasons. It also gives the reason for jacks that are not on the left.
- Stock of every line with its date.
- Look at the site in desktop and mobile width, light and dark.

S3 is done when every check passes on merged `main`.

## S4: hub (after S3)

In tzdm-central, follow "Add a module" in the common rules and the READMEs: `catalog/hub.json`, `catalog/modules.json`, the generated parts list, `signals/jacks/tzdm-sel-v.json`, the adapter and one patch with sel-v (for example an LFO or envelope plus V into the FREQ CV of tzdm-vcf, through MAIN), the panel viewer and its asset lines, the picture of all panels, and every page that gives a count, size, current, hold or bench test of all modules. Correct "no module has it yet" for the selector and the second 22 pF in the shared circuits. Add lessons to the design practice.

Another module, https://github.com/Takazudo/tzdm-minmax, may be built at the same time and changes the same files. Fetch `main` again just before this step. After a merge conflict in a generated file, generate it again instead of merging it by hand.

S4 is done when `scripts/verify.sh` passes and CI is green. Merge it. Then close the draft pull request https://github.com/Takazudo/tzdm-central/pull/59 **without merging it**, with a link to the finished module, and leave its branch alone.

## Merging is requested

The owner asked for the work to be merged after development, not left ready for merging. Merge each pull request with a regular merge commit when its scope is complete, you have reviewed the whole difference, and required CI passes on its newest commit. A merge in tzdm-sel-v publishes nothing while `SEL_V_PRODUCTION_ENABLED` is not set; if it is set by then, it also updates https://tzdm-sel-v.zudolab.dev. **Every merge in tzdm-central updates https://tzdm.zudolab.dev.** Both effects are expected and need no further approval. If a gate stays red, hold that pull request and write down the exact reason. This permission covers tzdm-sel-v and the central changes named here, and no orders or settings.

Close a sub-issue only after its work is merged and its criteria are met, and the epic last. Fit on real parts and bench results are documented holds, not open tasks.

## Cleanup before the final report

Write down the starting branch and `git status` before you edit. At the end list the issues, pull requests, branches, worktrees and differences that this work touched, and check their live state.

- Protect work that is not committed or that you cannot explain. Never use `git reset --hard`, `git clean -fd`, `git restore .`, `git branch -D` or a forced removal of a worktree.
- Remove only your own clean worktrees, and delete only your own branches that are merged and unused, without force. Keep the branch of every open pull request.
- If a child session cannot delete a remote branch, it reports repository, branch, commit, pull request and error to the manager. The manager checks again and tries once if allowed; otherwise the branch stays and is named in the report.
- Return each checkout to its default branch when its work is safe, then check status, branch and worktrees again.

## Final report

In the owner's language, short: what was built, with size, depth and currents; the results that matter; what changed against the brief; the two answers on tolerance and finger room; open holds; links to the pages, the epic and the merge commits; the setting names for the site (Worker, domain, environment, secrets `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_API_TOKEN`, variable), because the site goes live only after the owner makes them; and the cleanup result with what was closed, removed, kept or refused.
