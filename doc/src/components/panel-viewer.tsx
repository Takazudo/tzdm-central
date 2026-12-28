"use client";

import { computed, getScope, signal } from "@takazudo/zfb/zudo-react";
import type { Child, ReadonlySignal, Signal } from "@takazudo/zfb/zudo-react";
import data from "./panels.json";

interface Part {
  rotation?: number;
  ref: string;
  kind: string;
  name: string;
  x: number;
  y: number;
  bore: number;
  centred: boolean;
  red: boolean;
  window: number[];
  sideways?: boolean;
}

interface Panel {
  id: string;
  module: string;
  units: number;
  hp: number;
  w: number;
  h: number;
  screws: number[][];
  parts: Part[];
}

export const PANELS = data as Panel[];
const MODULES = [...new Set(PANELS.map((p) => p.module))];

export const LAYERS = [
  { id: "jack", label: "Jacks", kinds: ["in", "out", "link"] },
  { id: "knob", label: "Knobs", kinds: ["knob", "octave"] },
  { id: "pot", label: "Small pots", kinds: ["trimmer"] },
  { id: "slider", label: "Sliders", kinds: ["slider"] },
  { id: "switch", label: "Switches", kinds: ["toggle"] },
  { id: "button", label: "Buttons", kinds: ["button"] },
  { id: "lamp", label: "Lamps", kinds: ["lamp"] },
  { id: "screen", label: "Screens", kinds: ["screen"] },
  { id: "screw", label: "Screws", kinds: ["post"] },
];

const KIND_LABEL: Record<string, string> = {
  in: "input jack",
  out: "output jack",
  link: "linked jack",
  knob: "knob",
  octave: "octave switch",
  trimmer: "small pot",
  slider: "slider",
  toggle: "switch",
  button: "button",
  lamp: "lamp",
  screen: "screen",
  post: "board screw",
};

// Picture sizes in mm: 6 mm small pot shaft, 8 mm nuts, 6 mm screw heads, 2.05 mm slider lever.
function Jack({ out }: { out: boolean }) {
  return (
    <>
      <circle cx="0.3" cy="0.45" r="4.05" opacity="0.4" />
      <circle r="4" fill={out ? "#8e1019" : "#111113"} />
      <circle r="3.7" fill={out ? "#c8202b" : "#2a2b30"} />
      <circle r="2.75" fill="#cdd0d5" />
      <circle r="2.4" fill="#9a9ea6" />
      <circle r="1.8" fill="#0a0a0b" />
    </>
  );
}

// Jtung LS10125ZW (10 mm) and QL15125ZW (15 mm), drawn after the seller's photos: grooved side, turned top, white line from the centre to the edge.
const KNOBS = {
  small: { radius: 5, teeth: 36, line: 0.7 },
  large: { radius: 7.5, teeth: 48, line: 0.85 },
};

// Light on a turned face makes two bright fans. They stay where they are when the knob turns.
const FANS = [44, 38, 32, 26, 20, 14, 8];

function fan(radius: number, half: number): string {
  const angle = (half * Math.PI) / 180;
  const x = (radius * Math.sin(angle)).toFixed(2);
  const y = (radius * Math.cos(angle)).toFixed(2);
  return `M0 0L-${x} -${y}A${radius} ${radius} 0 0 1 ${x} -${y}zM0 0L${x} ${y}A${radius} ${radius} 0 0 1 -${x} ${y}z`;
}

function Knob({ size, angle }: { size: keyof typeof KNOBS; angle: number }) {
  const { radius, teeth, line } = KNOBS[size];
  const pitch = (2 * Math.PI * (radius - 0.2)) / teeth;
  const top = radius - 0.55;
  const rings = Array.from({ length: Math.floor(top / 0.4) }, (_, i) => (i + 1) * 0.4);
  return (
    <>
      <circle cx="0.6" cy="0.95" r={radius + 0.1} opacity="0.45" />
      <g transform={`rotate(${angle})`}>
        <circle r={radius - 0.25} fill="#060607" />
        <circle r={radius - 0.2} fill="none" stroke="#4a4b51" stroke-width="0.4" stroke-dasharray={`${pitch * 0.6} ${pitch * 0.4}`} />
      </g>
      <circle r={top} fill="#19191c" stroke="#45464c" stroke-width="0.12" />
      <g transform="rotate(-20)" fill="#fff" fill-opacity="0.04">
        {FANS.map((half) => (
          <path d={fan(top, half)} />
        ))}
      </g>
      <g fill="none" stroke="#000" stroke-width="0.1" opacity="0.35">
        {rings.map((r) => (
          <circle r={r.toFixed(1)} />
        ))}
      </g>
      <g transform={`rotate(${angle})`}>
        <path d={`M${-line / 2} ${-radius + 0.12}V0a${line / 2} ${line / 2} 0 0 0 ${line} 0V${-radius + 0.12}z`} fill="#f4f4f1" />
      </g>
    </>
  );
}

function SmallPot({ angle }: { angle: number }) {
  return (
    <>
      <circle cx="0.45" cy="0.7" r="3.1" opacity="0.5" />
      <g transform={`rotate(${angle})`}>
        <circle r="2.72" fill="#2b2c30" stroke="#5d5f67" stroke-width="0.55" stroke-dasharray="0.38 0.33" />
        <circle r="2.55" fill="#303136" />
        <path d="M0 -1.2V-2.95" stroke="#fff" stroke-width="0.55" />
      </g>
    </>
  );
}

function Slider({ height }: { height: number }) {
  const y = -height * 0.16;
  return (
    <>
      <rect x="-1.5" y={-height / 2} width="3" height={height} rx="1.5" fill="#08080a" />
      <circle cy={y} r="4.2" fill="#ff3b30" opacity="0.14" />
      <circle cy={y} r="3" fill="#ff3b30" opacity="0.2" />
      <rect x="-1.03" y={y - 3} width="2.05" height="6" rx="0.4" fill="#ff5a4d" />
      <path d={`M-1.03 ${y}h2.05`} stroke="#fff" stroke-width="0.35" />
    </>
  );
}

function Toggle({ sideways }: { sideways: boolean }) {
  return (
    <>
      <circle cx="0.25" cy="0.4" r="4" opacity="0.4" />
      <path d="M4 0 2 3.46H-2L-4 0-2-3.46H2z" fill="#aeb1b7" />
      <circle r="2.7" fill="#d5d7db" />
      <circle r="2.2" fill="#85888f" />
      <g transform={sideways ? "rotate(-90)" : undefined}>
        <path d="M0 0V-3.2" stroke="#000" stroke-width="2.2" stroke-linecap="round" opacity="0.6" />
        <path d="M0 0V-3.2" stroke="#f2f3f4" stroke-width="1.8" stroke-linecap="round" />
      </g>
    </>
  );
}

function Screw() {
  return (
    <>
      <circle cx="0.3" cy="0.4" r="3" opacity="0.4" />
      <circle r="2.95" fill="#33353a" stroke="#5d5f67" stroke-width="0.15" />
      <path d="M1.25 0 0.63 1.08H-0.63L-1.25 0-0.63-1.08H0.63z" fill="#08080a" />
    </>
  );
}

function Lamp({ bore, red }: { bore: number; red: boolean }) {
  const colour = red ? "#ff4433" : "#ffffff";
  return (
    <>
      <circle r={bore * 0.95} fill={colour} opacity="0.2" />
      <circle r={bore / 2} fill={colour} />
    </>
  );
}

function Screen({ size: [w = 0, h = 0, r = 0] }: { size: number[] }) {
  const step = (w - 4) / 4;
  const wave = `M${-w / 2 + 2} 0q${step / 2} ${-h * 0.7} ${step} 0${`t${step} 0`.repeat(3)}`;
  return (
    <>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={r} fill="#0a1216" />
      <path d={wave} fill="none" stroke="#6fe3d4" stroke-width="0.35" />
    </>
  );
}

function picture(part: Part): Child {
  switch (part.kind) {
    case "in":
    case "link":
    case "out":
      return <Jack out={part.kind === "out"} />;
    case "knob":
      return <Knob size="small" angle={part.centred ? 0 : -50} />;
    case "octave":
      return <Knob size="large" angle={60} />;
    case "trimmer":
      return <SmallPot angle={part.centred ? 0 : -50} />;
    case "slider":
      return <Slider height={part.window[1] ?? 0} />;
    case "toggle":
      return <Toggle sideways={part.sideways ?? false} />;
    case "button":
      return (
        <>
          <circle r="1.95" fill="#0c0c0d" />
          <circle r="1.75" fill="#4a4b51" />
        </>
      );
    case "lamp":
      return <Lamp bore={part.bore} red={part.red} />;
    case "screen":
      return <Screen size={part.window} />;
    case "post":
      return <Screw />;
    default:
      throw new Error(`No picture for ${part.kind}`);
  }
}

export function Hardware({ panel }: { panel: Pick<Panel, "w" | "h" | "screws" | "parts"> }) {
  return (
    <svg class="pv-hardware" viewBox={`0 0 ${panel.w} ${panel.h}`} aria-hidden="true">
      <g data-layer="screw">
        {panel.screws.map(([x, y]) => (
          <g transform={`translate(${x} ${y})`}>
            <Screw />
          </g>
        ))}
      </g>
      {LAYERS.map((layer) => (
        <g data-layer={layer.id}>
          {panel.parts
            .filter((part) => layer.kinds.includes(part.kind))
            .map((part) => (
              <g data-part={part.ref} transform={`translate(${part.x} ${part.y})` + (part.rotation ? ` rotate(${part.rotation})` : "")}>
                <title>{[part.name, KIND_LABEL[part.kind], part.ref].filter(Boolean).join(" · ")}</title>
                {picture(part)}
              </g>
            ))}
        </g>
      ))}
    </svg>
  );
}

function Choice({ name, value, model, label }: { name: string; value: string; model: Signal<string | null>; label: string }) {
  return (
    <label class="pv-choice">
      <input type="radio" name={name} value={value} modelValue={model} />
      <span>{label}</span>
    </label>
  );
}

// zudo-react does not bind a signal to a range input, so the slider only sets it.
function SizeField({ size, min, max, hidden }: { size: Signal<string>; min: string; max: string; hidden: ReadonlySignal<boolean> }) {
  return (
    <label class="pv-field" hidden={hidden}>
      <span>Size</span>
      <input
        type="range"
        min={min}
        max={max}
        step="0.1"
        value={size.value}
        autocomplete="off"
        on:input={(event) => {
          size.value = event.currentTarget.value;
        }}
      />
    </label>
  );
}

export default function PanelViewer() {
  const layers = LAYERS.map((layer) => ({ ...layer, on: signal(true) }));
  const module = signal<string | null>("all");
  const units = signal<string | null>("all");
  // Pixels per millimetre, one value for the list and one for a single module.
  const listSize = signal("3.1");
  const singleSize = signal("6");
  const single = computed(() => module.value !== "all");
  const size = computed(() => (single.value ? singleSize.value : listSize.value));
  const off = computed(() => layers.filter((l) => !l.on.value).map((l) => l.id).join(" "));
  const shown = (panel: Panel) =>
    (module.value === "all" || module.value === panel.module) && (units.value === "all" || units.value === String(panel.units));
  const empty = computed(() => !PANELS.some(shown));
  const setAll = (on: boolean) => layers.forEach((l) => (l.on.value = on));

  const scope = getScope();
  scope.onActivate(() => {
    const query = new URLSearchParams(location.search);
    const hidden = (query.get("off") ?? "").split(" ");
    layers.forEach((l) => (l.on.value = !hidden.includes(l.id)));
    const wanted = query.get("module") ?? "";
    if (MODULES.includes(wanted)) module.value = wanted;
    const height = query.get("units") ?? "";
    if (height === "1" || height === "3") units.value = height;
  });
  scope.effect(() => {
    const url = new URL(location.href);
    const put = (key: string, value: string) => (value ? url.searchParams.set(key, value) : url.searchParams.delete(key));
    put("module", single.value ? (module.value ?? "") : "");
    put("units", units.value === "all" ? "" : (units.value ?? ""));
    put("off", off.value);
    if (url.href !== location.href) history.replaceState(history.state, "", url);
  });

  return (
    <section class="pv" aria-label="Panel viewer">
      <div class="pv-tools">
        <fieldset class="pv-group">
          <legend>Parts</legend>
          {layers.map((layer) => (
            <label class="pv-choice">
              <input type="checkbox" name={layer.id} modelChecked={layer.on} />
              <span>{layer.label}</span>
            </label>
          ))}
          <button type="button" class="pv-action" on:click={() => setAll(true)}>
            Show all
          </button>
          <button type="button" class="pv-action" on:click={() => setAll(false)}>
            Bare panels
          </button>
        </fieldset>
        <fieldset class="pv-group">
          <legend>Module</legend>
          <Choice name="pv-module" value="all" model={module} label="All" />
          {MODULES.map((name) => (
            <Choice name="pv-module" value={name} model={module} label={name.replace("tzdm-", "")} />
          ))}
        </fieldset>
        <div class="pv-row">
          <fieldset class="pv-group">
            <legend>Height</legend>
            <Choice name="pv-units" value="all" model={units} label="All" />
            <Choice name="pv-units" value="3" model={units} label="3U" />
            <Choice name="pv-units" value="1" model={units} label="1U" />
          </fieldset>
          <SizeField size={listSize} min="1.5" max="8" hidden={single} />
          <SizeField size={singleSize} min="2" max="14" hidden={computed(() => !single.value)} />
        </div>
      </div>
      <div class="pv-stage" data-off={off} style={computed(() => `--pv-mm: ${size.value}px`)}>
        {[3, 1].map((height) => (
          <div class="pv-panels">
            {PANELS.filter((panel) => panel.units === height).map((panel) => (
              <figure class="pv-panel" hidden={computed(() => !shown(panel))} style={`--pv-w: ${panel.w}; --pv-h: ${panel.h}`}>
                <button
                  type="button"
                  aria-label={computed(() => (single.value ? "Show all modules" : `Show only ${panel.module}`))}
                  on:click={() => {
                    module.value = single.value ? "all" : panel.module;
                  }}
                >
                  <img src={`/panels/${panel.id}.svg`} alt={`${panel.module} ${panel.units}U front panel`} width={Math.round(panel.w * 10)} height={Math.round(panel.h * 10)} />
                  <Hardware panel={panel} />
                </button>
                <figcaption>
                  <strong>{panel.module.replace("tzdm-", "")}</strong> {`${panel.units}U ${panel.hp}HP`}
                  <span class="pv-links" hidden={computed(() => !single.value)}>
                    <a href={`https://${panel.module}.zudolab.dev/docs/project/`}>Module site</a>{" "}
                    <a href={`/panels/${panel.id}.svg`} download={`${panel.id}.svg`}>
                      Drawing (SVG)
                    </a>
                  </span>
                </figcaption>
              </figure>
            ))}
          </div>
        ))}
        <p class="pv-empty" role="status">
          {computed(() => (empty.value ? `${module.value} has no ${units.value}U panel.` : ""))}
        </p>
      </div>
    </section>
  );
}
