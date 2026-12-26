"use client";

import { getScope } from "@takazudo/zfb/zudo-react";
import { Hardware, PANELS } from "./panel-viewer";
import { activate } from "../../../software/web/editor.mjs";

function face(model: string, inactive = false) {
  const panel = PANELS.find(p => p.module === model && p.units === 3)!;
  return (
    <div class={inactive ? "pg-template" : "pg-face"} data-model={model} style={`width:${panel.w}em`}>
      <img src={inactive ? undefined : `/panels/${panel.id}.svg`} data-src={inactive ? `/panels/${panel.id}.svg` : undefined} alt={`${model} · 3U · ${panel.hp} HP`} />
      <Hardware panel={panel} />
    </div>
  );
}

export default function Playground() {
  const root = { current: null as HTMLElement | null };
  getScope().onActivate(() => activate(root.current!));
  return (
    <section id="lesson" class="pg" ref={root} aria-label="Playground">
      <div class="pg-faces" hidden>{["tzdm-b-mult", "tzdm-vcf", "tzdm-mix4"].map(model => face(model, true))}</div>
      <div class="pg-layout">
        <div class="pg-transport"></div>
        <div class="pg-stage">
          <div class="pg-scroll" tabindex={0} aria-label="Rack">
            <div class="pg-row">
              {["tzdm-osc", "tzdm-ar", "tzdm-fold"].map(model => face(model))}
            </div>
          </div>
          <div class="pg-tools"></div>
        </div>
        <div class="pg-lesson">
          <strong>OSC TRI → FOLD IN · AR ENV → FOLD CV · monitor FOLD OUT</strong>
          <p>110 Hz · LOOP linear · rise 0.18 s · fall 0.76 s · fold 0.28 · depth +0.38 · bias 0 · level 0.68</p>
          <p>Moving ENV to BIAS CV shifts the wave off centre. Enable JavaScript to edit and start audio.</p>
        </div>
      </div>
      <div class="pg-editor"></div>
      <div id="sheet" class="pg-sheet"></div>
    </section>
  );
}
