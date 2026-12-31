"use client";

import { computed, For, getScope, signal, type Signal } from "@takazudo/zfb/zudo-react";
import { Hardware, LAYERS } from "../panel-viewer";
import { base, data, get, layouts, type Layout } from "./data";
import { button, el } from "./dom";

type Profile = [kind: string, bore: number, red: boolean, window: number[]];
type Front = {
  layout: Layout; hp: number; w: number; h: number; screws: number[][];
  points: [ref: string, x: number, y: number, rotation: number][];
};
type Proposal = {
  key: string; family: string; name: string; selected: Layout;
  controls: Record<string, [Profile, string, boolean]>;
  layouts: Front[];
};
type Card = { row: Proposal; front: Front; id: string; focused: boolean; live: Signal<number[]> };
const limit = 20;
const studies = 260;
const versions = ["Core", "A", "B"];
type Packed = Omit<Proposal, "controls"> & { controls: Record<string, [number, string, boolean]> };
// fronts.json lists each part profile once and refers to it by position.
function legacy({ profiles, proposals }: { profiles: Profile[]; proposals: Packed[] }): Proposal[] {
  return proposals.map(row => ({ ...row, controls: Object.fromEntries(
    Object.entries(row.controls).map(([ref, [profile, name, centred]]) => {
      if (!Object.hasOwn(profiles, profile)) throw Error("Unknown profile");
      return [ref, [profiles[profile], name, centred]];
    })) }));
}
type CompactFront = [Layout, number, [number, number][]];
type CompactWire = {
  v: number;
  profiles: Profile[];
  labels: [string, number, string, boolean][];
  positions: [number, number, number][];
  sizes: [number, number, number, number[][]][];
  proposals: [string, string, string, Layout, number[], CompactFront[]][];
};
function at<T>(table: T[], index: number): T {
  if (!Number.isInteger(index) || !Object.hasOwn(table, index)) throw Error("Unknown front reference");
  return table[index];
}
function unpack(wire: CompactWire | Parameters<typeof legacy>[0]): Proposal[] {
  if (!("v" in wire)) return legacy(wire);
  if (wire.v !== 2) throw Error("Unknown front format");
  return wire.proposals.map(([key, name, family, selected, ids, pair]) => {
    const labels = ids.map(i => at(wire.labels, i));
    const controls: Proposal["controls"] = {};
    for (const [ref, profile, label, centre] of labels) {
      if (Object.hasOwn(controls, ref)) throw Error("Duplicate control");
      controls[ref] = [at(wire.profiles, profile), label, centre];
    }
    const layouts = pair.map(([layout, size, points]): Front => {
      const [hp, w, h, screws] = at(wire.sizes, size);
      return { layout, hp, w, h, screws, points: points.map(([i, p]) =>
        [at(labels, i)[0], ...at(wire.positions, p)]) };
    });
    return { key, name, family, selected, controls, layouts };
  });
}
function validate(rows: Proposal[]) {
  if (!Array.isArray(rows) || rows.length !== studies * versions.length) throw Error("Incomplete collection");
  for (const [i, row] of rows.entries()) {
    const study = String(Math.floor(i / versions.length) + 1).padStart(3, "0");
    if (row.key !== `P${study}-${versions[i % versions.length]}` || !layouts.includes(row.selected) ||
        ![row.name, row.family].every(v => typeof v === "string" && v.trim()) ||
        !Array.isArray(row.layouts) || row.layouts.length !== layouts.length ||
        !layouts.every((id, j) => row.layouts[j].layout === id)) throw Error("Invalid pair");
    const controls = Object.entries(row.controls);
    if (!controls.length || controls.some(([, [[kind, bore, red, window], name, centred]]) =>
      !LAYERS.some(layer => layer.kinds.includes(kind)) || !Number.isFinite(bore) || bore <= 0 ||
      typeof red !== "boolean" || !Array.isArray(window) || window.length !== (kind === "slider" ? 3 : 0) ||
      !window.every(v => Number.isFinite(v) && v > 0) ||
      typeof name !== "string" || typeof centred !== "boolean")) throw Error("Invalid controls");
    for (const f of row.layouts) {
      // Match the 3U design contract and the adapter's slider-only half turn.
      if (!Number.isSafeInteger(f.hp) || f.hp <= 0 || f.h !== 128.5 ||
          !Number.isFinite(f.w) || f.w <= (f.hp - 1) * 5.08 || f.w > f.hp * 5.08 ||
          !Array.isArray(f.screws) || !f.screws.length || f.screws.some(p =>
            !Array.isArray(p) || p.length !== 2 || !p.every(Number.isFinite) ||
            p[0] <= 0 || p[0] >= f.w || p[1] <= 0 || p[1] >= f.h) ||
          !Array.isArray(f.points) || f.points.length !== controls.length) throw Error("Invalid geometry");
      const refs = new Set(controls.map(([ref]) => ref));
      for (const p of f.points) {
        if (!Array.isArray(p) || p.length !== 4 || !refs.delete(p[0])) throw Error("Invalid placement");
        const [ref, x, y, rotation] = p;
        const [[kind, bore, , window]] = row.controls[ref];
        if (!Number.isFinite(x) || !Number.isFinite(y) ||
            Math.min(x, f.w - x) < Math.max(bore, window[0] ?? 0) / 2 ||
            Math.min(y, f.h - y) < Math.max(bore, window[1] ?? 0) / 2 ||
            !(rotation === 0 || kind === "slider" && rotation === 180)) throw Error("Invalid geometry");
      }
    }
  }
}

const action = (text: string, run: () => void) => {
  const node = button(text, run);
  node.className = "pv-action";
  return node;
};

function hardware(row: Proposal, front: Front) {
  const parts = front.points.map(([ref, x, y, rotation]) => {
    const [[kind, bore, red, window], name, centred] = row.controls[ref];
    return { ref, x, y, rotation, kind, bore, red, window, name, centred };
  });
  return <Hardware panel={{ ...front, parts }} />;
}

function picture({ row, front, id, focused, live }: Card, toggle: () => void) {
  const study = row.key.slice(0, 4);
  const version = row.key.slice(5);
  const file = id + "-visual_evidence.svg";
  const href = base + study.toLowerCase() + "/?variant=" + version + "&layout=" + front.layout;
  const result = signal<"loading" | "ready" | "failed">("loading");
  const art = computed(() => live.value.length ? result.value : "idle");
  const label = computed(() => {
    if (art.value === "failed") return "Retry artwork for " + id;
    if (art.value === "loading") return "Loading artwork for " + id;
    return focused ? "Return to results" : "Enlarge " + id;
  });
  function open() {
    if (art.value === "ready" || art.value === "idle") toggle();
    else if (art.value === "failed") {
      result.value = "loading";
      live.value = [-live.value[0]];
    }
  }
  return (
    <figure class="pv-panel" data-front={id} style={`--pv-w: ${front.w}; --pv-h: ${front.h}`}>
      <div class="pv-drawing">
        <button type="button" data-art={art} aria-label={label}
          aria-disabled={computed(() => art.value === "loading")}
          on:click={open}>
          <For each={live} by={key => key}>
            {key => {
              const attempt = key.value;
              result.value = "loading";
              return <>
                <img src={data + file} alt={id + " bare panel"}
                  on:load={() => { if (live.value[0] === attempt) result.value = "ready"; }}
                  on:error={() => { if (live.value[0] === attempt) result.value = "failed"; }} />
                {hardware(row, front)}
              </>;
            }}
          </For>
          <span class="pv-retry">Artwork unavailable. Retry</span>
        </button>
      </div>
      <figcaption>
        <strong>{study} · {row.name}</strong>
        {version} · {front.layout} · {front.hp} HP
        <span class="pv-links"><a data-control="details" href={href}>Details</a> · <a data-control="download" href={data + file} download={file}>Bare SVG</a></span>
      </figcaption>
    </figure>
  );
}

function activate(root: HTMLElement, rows: Proposal[], visible: Signal<Card[]>) {
  const tools = root.querySelector<HTMLElement>(".pv-tools")!;
  const stage = root.querySelector<HTMLElement>(".pv-stage")!;
  const cards = rows.flatMap(row => row.layouts.map(front =>
    ({ row, front, id: row.key + "-" + front.layout, focused: false, live: signal<number[]>([]) })));
  const kinds = new Set(rows.flatMap(row => Object.values(row.controls).map(([profile]) => profile[0])));
  const families = [...new Set(rows.map(row => row.family))];
  const parts = el("fieldset", "pv-group", el("legend", "", "Parts"));
  const layers = LAYERS.map(({ id, label, kinds: types }) => {
    const input = el("input");
    input.type = "checkbox";
    input.name = id;
    input.disabled = id !== "screw" && !types.some(type => kinds.has(type));
    input.onchange = () => updateLayers();
    parts.append(el("label", "pv-choice", input, el("span", "", label)));
    return input;
  });
  function updateLayers(all?: boolean) {
    if (all !== undefined) layers.forEach(input => input.checked = all && !input.disabled);
    change({ off: layers.filter(i => !i.disabled && !i.checked).map(i => i.name).join(" ") }, true);
  }
  parts.append(action("Show all", () => updateLayers(true)), action("Bare panels", () => updateLayers(false)));
  const filters = el("div", "pv-group");
  const menus = new Map<string, HTMLSelectElement>();
  for (const [key, label, values] of [
    ["versions", "Version", [...versions, "All"]],
    ["layouts", "Layout", ["Recommended", "Compact", "Play", "Both"]],
    ["group", "Family", ["All", ...families]],
  ] as const) {
    const menu = el("select");
    for (const value of values) menu.add(new Option(value.replaceAll("-", " "), value));
    menu.onchange = () => filter({ [key]: menu.value });
    menus.set(key, menu);
    filters.append(el("label", "pv-field", el("span", "", label), menu));
  }
  const search = el("input");
  search.type = "search";
  search.placeholder = "Name or ID";
  search.oninput = () => filter({ q: search.value }, true);
  filters.append(el("label", "pv-field", el("span", "", "Search"), search),
    action(`All ${cards.length} layouts`, () => filter({ versions: "All", layouts: "Both", group: "", q: "" })),
    action("Reset", () => change({}, false, true)));
  const size = el("input");
  size.type = "range";
  size.step = "0.1";
  size.oninput = () => change({ [focus ? "zoom" : "size"]: size.value }, true);
  const status = el("span");
  status.setAttribute("role", "status");
  const more = action("Load more", append);
  const bottom = el("div", "pv-group", more);
  root.append(bottom);
  const back = action("Return to results", () => toggle(focus));
  tools.replaceChildren(parts, filters, el("div", "pv-group",
    el("label", "pv-field", el("span", "", "Size"), size), status, back));

  type Position = { count: number; id?: string; top?: number; pans: Record<string, number>; active?: string; control?: string };
  let matches: Card[] = [], count = 0, focus = "", frame = 0, attempt = 0, timer = 0;
  let stopped = false;
  const grid = stage.querySelector<HTMLElement>(".pv-panels")!;
  const oldRestoration = history.scrollRestoration;
  history.scrollRestoration = "manual";
  function position(): Position {
    const panels = [...grid.querySelectorAll<HTMLElement>("[data-front]")];
    const active = panels.find(p => p.contains(document.activeElement));
    const anchor = focus ? panels[0] : panels.find(p => p.getBoundingClientRect().bottom > 0);
    const pans: Record<string, number> = {};
    for (const p of panels) {
      const x = p.firstElementChild!.scrollLeft;
      if (x) pans[p.dataset.front!] = x;
    }
    return { count, id: anchor?.dataset.front, top: anchor?.getBoundingClientRect().top,
      active: active?.dataset.front, control: active?.querySelector<HTMLElement>(":focus")?.dataset.control, pans };
  }
  function save() {
    // An enlarged history entry needs both its own view and the list to return to.
    if (!stopped) history.replaceState({ ...history.state, [focus ? "enlarged" : "panels"]: position() }, "");
  }
  function change(values: Record<string, string>, replace = false, reset = false) {
    clearTimeout(timer);
    save();
    const url = new URL(location.href);
    if (reset) url.search = "";
    for (const [key, value] of Object.entries(values)) {
      if (value) url.searchParams.set(key, value);
      else url.searchParams.delete(key);
    }
    const membership = reset || "page" in values;
    const state = { ...history.state, panels: membership ? undefined : history.state?.panels,
      enlarged: membership || "front" in values ? undefined : history.state?.enlarged };
    history[replace || url.href === location.href ? "replaceState" : "pushState"](state, "", url);
    if (membership) grid.querySelectorAll(".pv-drawing").forEach(d => d.scrollLeft = 0);
    draw(!membership && "front" in values);
  }
  function filter(values: Record<string, string>, replace = false) {
    change({ ...values, page: "", front: "" }, replace);
  }
  function toggle(id: string) {
    if (focus) {
      // A direct URL has no list entry. Keep enough slots to centre its card.
      if (!history.state?.panels) history.replaceState({ ...history.state,
        panels: { count, id, active: id, pans: {} } }, "");
      const values: Record<string, string> = { front: "" };
      // A direct link can imply a version or front absent from the default list.
      // Keep those filters when the user returns to the card.
      const params = new URLSearchParams(location.search);
      for (const name of ["versions", "layouts"]) {
        const menu = menus.get(name)!;
        if (!params.has(name) && menu.selectedIndex > 0) values[name] = menu.value;
      }
      return change(values);
    }
    const listSize = Number(size.value);
    const zoom = Number(new URLSearchParams(location.search).get("zoom") ?? 6);
    // A previous manual zoom can be smaller than the current list.
    const initial = zoom > listSize ? zoom : Math.max(6, listSize * 1.25);
    change({ front: id, zoom: initial.toFixed(1) });
  }
  function render(selected?: Card) {
    bottom.hidden = !!focus || count >= matches.length;
    back.hidden = !focus;
    status.textContent = focus || (matches.length ?
      `${count} of ${matches.length} layouts loaded${bottom.hidden ? " · End of results" : ""}` :
      "No layouts found. Try Reset.");
    const shown = selected ? [{ ...selected, focused: true, live: signal<number[]>([]) }] : matches.slice(0, count);
    const kept = new Set(shown);
    for (const card of visible.value) if (!kept.has(card)) card.live.value = [];
    visible.value = shown;
  }
  function append() {
    if (stopped || focus || count >= matches.length) return;
    count = Math.min(count + limit, matches.length);
    render();
    checkAfterLayout = true;
    schedule();
  }
  function checkEnd() {
    if (!bottom.hidden && bottom.getBoundingClientRect().top <= innerHeight + 600) append();
  }
  function measure() {
    frame = 0;
    const figures = grid.querySelectorAll<HTMLElement>("[data-front]");
    const near = Array.from(figures, p => {
      const box = p.getBoundingClientRect();
      return p.contains(document.activeElement) || (box.bottom >= -400 && box.top <= innerHeight + 400);
    });
    visible.value.forEach(({ live }, i) => {
      if (near[i] && !live.value.length) live.value = [++attempt];
      else if (!near[i] && live.value.length) live.value = [];
    });
    // The drawing can exceed both the pan viewport and the screen. Keep the
    // retry label over the visible area without changing the button or scroll.
    for (const button of grid.querySelectorAll<HTMLElement>('[data-art="failed"]')) {
      const box = button.getBoundingClientRect();
      const pan = button.parentElement!;
      const left = pan.scrollLeft + Math.min(button.clientWidth, pan.clientWidth) / 2;
      const top = (Math.max(box.top, 80) + Math.min(box.bottom, innerHeight)) / 2 - box.top;
      button.style.setProperty("--retry-x", left + "px");
      button.style.setProperty("--retry-y", top + "px");
    }
    if (!observer || checkAfterLayout) {
      checkAfterLayout = false;
      checkEnd();
    }
  }
  let checkAfterLayout = true;
  function schedule() {
    if (!stopped && !frame) frame = requestAnimationFrame(measure);
  }
  function moved() {
    schedule();
    clearTimeout(timer);
    timer = window.setTimeout(save, 160);
  }
  const observer = typeof IntersectionObserver === "function" ?
    new IntersectionObserver(() => { checkAfterLayout = true; schedule(); }, { rootMargin: "600px" }) : undefined;
  observer?.observe(bottom);

  function draw(restore = true) {
    cancelAnimationFrame(frame);
    frame = 0;
    clearTimeout(timer);
    const params = new URLSearchParams(location.search);
    const linked = cards.find(card => card.id === params.get("front"));
    if (linked) {
      if (!params.has("versions")) params.set("versions", linked.row.key.slice(5));
      if (!params.has("layouts") && linked.front.layout !== linked.row.selected)
        params.set("layouts", linked.front.layout);
    }
    function read(key: string) {
      const menu = menus.get(key)!;
      menu.value = params.get(key) ?? "";
      if (menu.selectedIndex < 0) menu.selectedIndex = 0;
      return menu.value;
    }
    const version = read("versions"), layout = read("layouts"), family = read("group");
    const q = params.get("q") ?? "";
    if (search.value !== q) search.value = q;
    matches = cards.filter(({ row, front, id }) =>
      (version === "All" || row.key.slice(5) === version) &&
      (layout === "Both" || front.layout === (layout === "Recommended" ? row.selected : layout)) &&
      (family === "All" || row.family === family) &&
      (id + " " + row.name).toLowerCase().includes(q.trim().toLowerCase()));
    const index = matches.findIndex(item => item.id === params.get("front"));
    const selected = matches[index];
    const list: Position | undefined = history.state?.panels;
    const legacy = params.get("page") ?? "";
    const start = index < 0 && /^[1-9]\d*$/.test(legacy) ? Math.min(Number(legacy) - 1,
      Math.max(0, Math.ceil(matches.length / limit) - 1)) * limit : 0;
    const old = focus;
    focus = selected?.id ?? "";
    count = Math.min(matches.length, Math.max(list?.count ?? (start + limit),
      (Math.floor(index / limit) + 1) * limit));
    const off = params.get("off") ?? "";
    for (const input of layers) input.checked = !input.disabled && !off.split(" ").includes(input.name);
    stage.dataset.off = off;
    size.min = focus ? "2" : "1.5";
    size.max = focus ? "14" : "8";
    size.value = focus ? params.get("zoom") ?? "6" : params.get("size") ?? "3.1";
    stage.style.setProperty("--pv-mm", size.value + "px");
    if (!focus || old !== focus) render(selected);
    frame = requestAnimationFrame(() => {
      if (restore) {
        const enlarged: Position | undefined = history.state?.enlarged;
        const saved = focus ? (enlarged?.id === focus ? enlarged : undefined) : list;
        const id = focus || saved?.id || old || (start ? matches[start]?.id : "");
        const panel = grid.querySelector<HTMLElement>(`[data-front="${CSS.escape(id || "")}"]`);
        const target = focus || saved?.active || old || (!saved && start ? id : "");
        const control = saved?.control ? `[data-control="${CSS.escape(saved.control)}"]` : "button";
        if (focus && !saved) stage.scrollIntoView({ block: "start" });
        else {
          for (const d of grid.querySelectorAll<HTMLElement>(".pv-drawing")) {
            d.scrollLeft = saved?.pans[d.parentElement!.dataset.front!] ?? 0;
          }
          if (panel && saved?.top !== undefined) window.scrollBy(0, panel.getBoundingClientRect().top - saved.top);
          else panel?.scrollIntoView({ block: "center" });
        }
        // Focusing a link saves its position synchronously. Restore geometry first.
        if (target) grid.querySelector<HTMLElement>(`[data-front="${CSS.escape(target)}"] ${control}`)?.focus({ preventScroll: true });
      }
      checkAfterLayout = true;
      measure();
    });
  }
  const resize = () => { checkAfterLayout = true; schedule(); };
  const navigate = () => draw();
  const resume = (event: PageTransitionEvent) => { if (event.persisted) navigate(); };
  draw();
  window.addEventListener("popstate", navigate);
  window.addEventListener("pageshow", resume);
  window.addEventListener("pagehide", save);
  window.addEventListener("scroll", moved, true);
  window.addEventListener("resize", resize);
  // Link navigation can finish before the pending debounced scroll save.
  function rememberLink(event: Event) {
    if (event.target instanceof HTMLAnchorElement) save();
  }
  grid.addEventListener("focusin", schedule);
  grid.addEventListener("focusin", rememberLink);
  grid.addEventListener("click", rememberLink, true);
  grid.addEventListener("error", schedule, true);
  return { toggle, stop() {
    stopped = true;
    clearTimeout(timer);
    cancelAnimationFrame(frame);
    observer?.disconnect();
    window.removeEventListener("popstate", navigate);
    window.removeEventListener("pageshow", resume);
    window.removeEventListener("pagehide", save);
    window.removeEventListener("scroll", moved, true);
    window.removeEventListener("resize", resize);
    grid.removeEventListener("focusin", schedule);
    grid.removeEventListener("focusin", rememberLink);
    grid.removeEventListener("click", rememberLink, true);
    grid.removeEventListener("error", schedule, true);
    history.scrollRestoration = oldRestoration;
    bottom.remove();
    visible.value = [];
  } };
}

export default function PrototypePanels() {
  const root = { current: null as HTMLElement | null };
  const visible = signal<Card[]>([]);
  let viewer: ReturnType<typeof activate> | undefined;
  getScope().onActivate(() => {
    let disposed = false;
    const tools = root.current!.querySelector<HTMLElement>(".pv-tools")!;
    async function load() {
      tools.textContent = "Loading layouts…";
      try {
        const rows = unpack(await get(data + "fronts.json"));
        validate(rows);
        if (!disposed) viewer = activate(root.current!, rows, visible);
      } catch {
        if (!disposed) tools.replaceChildren("Could not load layouts.", action("Retry", load));
      }
    }
    void load();
    return () => { disposed = true; viewer?.stop(); };
  });
  return (
    <section class="pv pv-fronts" ref={root} aria-label="Prototype panel viewer">
      <div class="pv-tools">Loading layouts…</div>
      <div class="pv-stage">
        <div class="pv-panels">
          <For each={visible} by={card => card.id + String(card.focused)}>
            {item => picture(item.value, () => viewer?.toggle(item.value.id))}
          </For>
        </div>
      </div>
    </section>
  );
}
