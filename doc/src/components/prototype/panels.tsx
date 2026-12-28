"use client";

import { computed, For, getScope, signal, type Signal } from "@takazudo/zfb/zudo-react";
import { Hardware, LAYERS } from "../panel-viewer";
import { base, data, get, type Layout } from "./data";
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
type Card = { row: Proposal; front: Front; id: string; focused: boolean };
const limit = 20;
const action = (text: string, run: () => void) => {
  const node = button(text, run);
  node.className = "pv-action";
  return node;
};

function picture({ row, front, id, focused }: Card, toggle: () => void) {
  const parts = front.points.map(([ref, x, y, rotation]) => {
    const [[kind, bore, red, window], name, centred] = row.controls[ref];
    return { ref, x, y, rotation, kind, bore, red, window, name, centred };
  });
  const study = row.key.slice(0, 4);
  const version = row.key.slice(5);
  const file = id + "-visual_evidence.svg";
  const href = base + study.toLowerCase() + "/?variant=" + version + "&layout=" + front.layout;
  const art = signal<"loading" | "ready" | "failed">("loading");
  const label = computed(() => {
    if (art.value === "failed") return "Retry artwork for " + id;
    if (art.value === "loading") return "Loading artwork for " + id;
    return focused ? "Return to results" : "Enlarge " + id;
  });
  function open(button: HTMLButtonElement) {
    if (art.value === "ready") toggle();
    else if (art.value === "failed") {
      art.value = "loading";
      button.querySelector("img")!.src = data + file;
    }
  }
  return (
    <figure class="pv-panel" data-front={id} style={`--pv-w: ${front.w}; --pv-h: ${front.h}`}>
      <div class="pv-drawing">
        <button type="button" data-art={art} aria-label={label}
          aria-disabled={computed(() => art.value === "loading")}
          on:click={event => open(event.currentTarget)}>
          <img src={data + file} alt={id + " bare panel"}
            on:load={() => { art.value = "ready"; }}
            on:error={() => { art.value = "failed"; }} />
          <Hardware panel={{ ...front, parts }} />
          {computed(() => art.value === "failed" ? "Artwork unavailable. Retry" : "")}
        </button>
      </div>
      <figcaption>
        <strong>{study} · {row.name}</strong>
        {version} · {front.layout} · {front.hp} HP
        <span class="pv-links"><a href={href}>Details</a> · <a href={data + file} download={file}>Bare SVG</a></span>
      </figcaption>
    </figure>
  );
}

function activate(root: HTMLElement, rows: Proposal[], visible: Signal<Card[]>) {
  const tools = root.querySelector<HTMLElement>(".pv-tools")!;
  const stage = root.querySelector<HTMLElement>(".pv-stage")!;
  const cards = rows.flatMap(row => row.layouts.map(front =>
    ({ row, front, id: row.key + "-" + front.layout, focused: false })));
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
    ["versions", "Version", ["Core", "A", "B", "All"]],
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
    action("All 780 layouts", () => filter({ versions: "All", layouts: "Both", group: "", q: "" })),
    action("Reset", () => change({}, false, true)));
  const size = el("input");
  size.type = "range";
  size.step = "0.1";
  size.oninput = () => change({ [focus ? "zoom" : "size"]: size.value }, true);
  const status = el("span");
  status.setAttribute("role", "status");
  const previous = action("Previous", () => move(-1));
  const next = action("Next", () => move(1));
  const prevPage = action("Previous page", () => move(-1));
  const nextPage = action("Next page", () => move(1));
  const bottom = el("div", "pv-group", prevPage, nextPage);
  root.append(bottom);
  const back = action("Return to results", () => toggle(focus));
  tools.replaceChildren(parts, filters, el("div", "pv-group",
    el("label", "pv-field", el("span", "", "Size"), size), status, previous, next, back));
  let page = 1;
  let focus = "";
  let scroll: number | undefined;
  const pans = new Map<string, number>();
  function change(values: Record<string, string>, replace = false, reset = false) {
    const url = new URL(location.href);
    if (reset) url.search = "";
    for (const [key, value] of Object.entries(values)) {
      if (value) url.searchParams.set(key, value);
      else url.searchParams.delete(key);
    }
    if (url.href !== location.href) history[replace ? "replaceState" : "pushState"](history.state, "", url);
    draw();
  }
  function filter(values: Record<string, string>, replace = false) {
    change({ ...values, page: "", front: "" }, replace);
  }
  function move(delta: number) {
    change({ page: String(page + delta) });
    requestAnimationFrame(() => {
      stage.querySelector("button")?.focus({ preventScroll: true });
      stage.scrollIntoView({ block: "start" });
    });
  }
  function toggle(id: string) {
    if (focus) return change({ front: "" });
    const listSize = Number(size.value);
    const zoom = Number(new URLSearchParams(location.search).get("zoom") ?? 6);
    // A previous manual zoom can be smaller than the current list.
    const initial = zoom > listSize ? zoom : Math.max(6, listSize * 1.25);
    change({ front: id, zoom: initial.toFixed(1) });
  }
  function draw() {
    const params = new URLSearchParams(location.search);
    function read(key: string) {
      const menu = menus.get(key)!;
      menu.value = params.get(key) ?? "";
      if (menu.selectedIndex < 0) menu.selectedIndex = 0;
      return menu.value;
    }
    const version = read("versions"), layout = read("layouts"), family = read("group");
    const q = params.get("q") ?? "";
    if (search.value !== q) search.value = q;
    const matches = cards.filter(({ row, front, id }) =>
      (version === "All" || row.key.slice(5) === version) &&
      (layout === "Both" || front.layout === (layout === "Recommended" ? row.selected : layout)) &&
      (family === "All" || row.family === family) &&
      (id + " " + row.name).toLowerCase().includes(q.trim().toLowerCase()));
    const pages = Math.max(1, Math.ceil(matches.length / limit));
    page = Math.min(pages, Math.max(1, Math.floor(Number(params.get("page"))) || 1));
    const start = (page - 1) * limit;
    const list = matches.slice(start, start + limit);
    const selected = list.find(item => item.id === params.get("front"));
    const old = focus;
    if (!old && selected) {
      // A direct link or reload has no list position to restore. Centre the card on return.
      scroll = stage.querySelector(`[data-front="${selected.id}"]`) ? window.scrollY : undefined;
      pans.clear();
      for (const drawing of stage.querySelectorAll<HTMLElement>(".pv-drawing")) {
        if (drawing.scrollLeft) pans.set(drawing.parentElement!.dataset.front!, drawing.scrollLeft);
      }
    }
    focus = selected?.id ?? "";
    bottom.hidden = previous.hidden = next.hidden = !!focus || pages === 1;
    prevPage.disabled = previous.disabled = page === 1;
    nextPage.disabled = next.disabled = page === pages;
    back.hidden = !focus;
    status.textContent = focus ? focus : matches.length ?
      `${start + 1}–${start + list.length} of ${matches.length} layouts` : "No layouts found. Try Reset.";
    const off = params.get("off") ?? "";
    for (const input of layers) input.checked = !input.disabled && !off.split(" ").includes(input.name);
    stage.dataset.off = off;
    size.min = focus ? "2" : "1.5";
    size.max = focus ? "14" : "8";
    size.value = focus ? params.get("zoom") ?? "6" : params.get("size") ?? "3.1";
    stage.style.setProperty("--pv-mm", size.value + "px");
    const shown = selected ? [{ ...selected, focused: true }] : list;
    if (shown.length !== visible.value.length || shown.some((item, i) => item.id !== visible.value[i].id || item.focused !== visible.value[i].focused)) {
      visible.value = shown;
    }
    if (old !== focus && (focus || !filters.contains(document.activeElement))) requestAnimationFrame(() => {
      if (!focus) {
        for (const drawing of stage.querySelectorAll<HTMLElement>(".pv-drawing")) {
          drawing.scrollLeft = pans.get(drawing.parentElement!.dataset.front!) ?? 0;
        }
      }
      const target = stage.querySelector<HTMLButtonElement>(`[data-front="${focus || old}"] button`);
      target?.focus({ preventScroll: true });
      if (focus) stage.scrollIntoView({ block: "start" });
      else if (target && scroll !== undefined) window.scrollTo(0, scroll);
      else target?.scrollIntoView({ block: "center" });
    });
  }
  draw();
  window.addEventListener("popstate", draw);
  return { toggle, stop: () => window.removeEventListener("popstate", draw) };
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
        const rows = await get<Proposal[]>(data + "fronts.json");
        if (rows.length !== 390) throw new Error("Incomplete collection");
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
