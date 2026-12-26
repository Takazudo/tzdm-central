"use client";

import { getScope } from "@takazudo/zfb/zudo-react";
import { registry } from "../../../software/contracts/registry-v2.mjs";
import panels from "./panels.json";

const roles: Record<string, string> = {
  ao: "Attenuverter and offset", "p-mult": "Passive multiple", "b-mult": "Buffered multiple",
  osc: "Oscillator", ab: "A/B switch", noise: "Four noise colours", mix5: "Five-input mixer",
  sh: "Sample and hold with slew", fold: "Wavefolder", mix4: "Mixer with voltage control",
  ar: "Attack and release envelope", vcf: "Filter and VCA", scopes: "Oscilloscopes",
  "sel-v": "Voltage selector", minmax: "Minimum and maximum",
};

const families = [...new Set(panels.map(p => p.module))];
const totals = `${families.length} families · ${panels.length} panels · ${panels.filter(p => p.units === 1).length} with a 1U alternative`;
const playableIds = new Set(registry.map(({ variant }: { variant: { id: string } }) => variant.id));

export default function ModuleIndex() {
  const root = { current: null as HTMLElement | null };
  getScope().onActivate(() => {
    const section = root.current!;
    const search = section.querySelector<HTMLInputElement>('[type="search"]')!;
    const one = section.querySelector<HTMLInputElement>('[type="checkbox"]')!;
    const status = section.querySelector('[role="status"]')!;
    const rows = Array.from(section.querySelectorAll("li"));
    function update() {
      const term = search.value.trim().toLowerCase();
      let count = 0;
      for (const row of rows) {
        row.hidden = (one.checked && !row.hasAttribute("data-one")) ||
          !row.textContent?.toLowerCase().includes(term);
        if (!row.hidden) count++;
      }
      status.textContent = count ? `Showing ${count} of ${families.length} families` :
        "No matches. Clear the search or turn off the 1U filter.";
    }
    section.querySelector("div")!.hidden = false;
    search.oninput = one.onchange = update;
    update();
  });
  return (
    <section class="pg-index" ref={root} aria-label="Module index">
      <p>{totals}</p>
      <div hidden>
        <label>Find a module or function <input type="search" /></label>
        <label><input type="checkbox" /> Has a 1U design</label>
      </div>
      <p role="status" aria-live="polite"></p>
      <ul>
        {families.map(id => {
          const name = id.slice(5);
          const sizes = panels.filter(p => p.module === id);
          return (
            <li data-one={sizes.some(p => p.units === 1) ? "yes" : undefined}>
              <a href={`/docs/project/#${id}`}>{name.toUpperCase()}</a>
              <span>{roles[name]}</span>
              {sizes.map(p => (
                <span>{p.units}U · {p.hp} HP · {playableIds.has(p.id) ? "Playable here" : "Reference"}</span>
              ))}
            </li>
          );
        })}
      </ul>
    </section>
  );
}
