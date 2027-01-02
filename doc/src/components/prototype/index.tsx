"use client";

import { getScope } from "@takazudo/zfb/zudo-react";
import { base, data, layouts, loadSearch, family, choice, code, hp, label, readSet, study, variant, csv,
  type Choice, type Index, type Layout, type Version } from "./data";
import { button, el, link, p, save, select, strip } from "./dom";
import { candidates } from "./pcb";
import { showDetail } from "./detail";

const human = (value: string) => value[0].toUpperCase() + value.slice(1);
const options = (strings: string[]): [string, string][] => strings.map(s => [s, human(s)]);

// A shared URL owns its explicit set. Plain in-site links carry no set parameter.
// History entries should follow later edits in this tab, including a clear.
const storageKey = "prototype.selected";
// Keep a fallback for tabs where storage is disabled.
let currentSet: string | undefined;
function initialSet(query: URLSearchParams) {
  const link = query.get("set") || "";
  try {
    const revisit = history.state?.prototypeVisited;
    if (!revisit && query.has("set")) return link;
    // Plain links and restored pages retain the latest selection in this tab.
    return sessionStorage.getItem(storageKey) ?? currentSet ?? link;
  } catch {
    return currentSet ?? link;
  }
}

function followPanel(rail: HTMLElement, active: Element) {
  // Center a front that fits. Keep the start of a wider front and its caption visible.
  function align() {
    const panel = active.getBoundingClientRect();
    const clip = rail.getBoundingClientRect();
    rail.scrollLeft += panel.left - clip.left + Math.min(0, (panel.width - clip.width) / 2);
    return rail.scrollLeft;
  }
  let width = rail.clientWidth;
  let offset = align();
  const observer = new ResizeObserver(() => {
    if (rail.clientWidth === width) return;
    width = rail.clientWidth;
    // Widening the rail can clamp scrollLeft. Any other movement belongs to
    // the reader, who may be comparing a neighbour with the selected report.
    const clamped = Math.min(offset, rail.scrollWidth - width);
    if (Math.abs(rail.scrollLeft - clamped) <= 1) offset = align();
  });
  observer.observe(rail);
  return observer;
}

function activate(root: HTMLElement, index: Index) {
  let comparison: ResizeObserver | undefined;
  const query = new URLSearchParams(location.search);
  const rows = index.versions;
  const versions = rows.filter(r => r.path === location.pathname);
  const isDetail = location.pathname !== base;
  if (isDetail && !versions.length) throw new Error("unknown study");
  const pcb = candidates(rows);
  const selected = readSet(index, initialSet(query));
  const current = () => Array.from(selected.values());
  const filters = ["order", "q", "family", "hp", "component", "assembly", "hold"];
  const set = (key: string, value: string) => value ? query.set(key, value) : query.delete(key);
  function sync() {
    const value = current().map(code).join(",");
    set("set", value);
    const url = new URL(location.href);
    url.search = query.toString();
    history.replaceState({...history.state, prototypeVisited:true}, "", url);
    currentSet = value;
    try {
      sessionStorage.setItem(storageKey, value);
    } catch {
      // Shared URLs remain usable when browser storage is disabled.
    }
  }
  function destination(item?: Choice) {
    const url = new URL(item?.row.path || base, location.origin);
    for (const k of [...filters, "set"]) if (query.has(k)) url.searchParams.set(k, query.get(k)!);
    if (item) {
      for (const k of ["compare", "view", "scale"]) if (query.has(k)) url.searchParams.set(k, query.get(k)!);
      url.searchParams.set("variant", variant(item.row));
      url.searchParams.set("layout", item.layout);
      if (query.has("component")) url.searchParams.set("part", query.get("component")!);
    }
    return url.pathname + url.search;
  }
  function toggle(item: Choice) {
    const key = study(item.row);
    const previous = selected.get(key);
    if (previous && code(previous) === code(item)) selected.delete(key);
    else selected.set(key, item);
    sync();
    updateSet();
    draw();
  }
  function pick(item: Choice) {
    const previous = selected.get(study(item.row));
    const active = previous && code(previous) === code(item);
    const b = button(active ? "Remove" : previous ? "Replace" : "Add to set", () => {
      toggle(item);
      root.querySelector<HTMLButtonElement>('[data-pick="' + code(item) + '"]')?.focus();
    });
    b.dataset.pick = code(item);
    b.setAttribute("aria-label", b.textContent + " · " + label(item));
    return b;
  }

  const basket = el("div", "pt-basket");
  const setStage = el("div");
  function updateSet() {
    const items = current();
    const sum = (fn: (i: Choice) => number) => items.reduce((n, item) => n + fn(item), 0);
    const types = [...new Set(items.flatMap(i => Object.keys(i.row.burden)))].sort();
    const total = el("strong", "", "Selected · " + items.length + " · " + sum(hp) + " HP · " +
      sum(i => i.row.fitted) + " fitted");
    total.setAttribute("role", "status");
    basket.replaceChildren(total);
    setStage.replaceChildren();
    if (!items.length) return;
    const table = [["Version", "Layout", "HP", "Fitted", "Open lines", ...types, "Status"], ...items.map(i =>
      [i.row.key, i.layout, hp(i), i.row.fitted, i.row.open_lines, ...types.map(t => i.row.burden[t] || 0), "Physical hold"])];
    basket.append(strip(...items.map(i => strip(link(label(i), destination(i)),
      button("Remove " + study(i.row), () => {
        toggle(i);
        basket.focus();
      })))),
      p(types.map(t => human(t) + " " + sum(i => i.row.burden[t] || 0)).join(" · ") +
        " · " + sum(i => i.row.open_lines) + " open lines · One version and front per instrument"),
      strip(button("Compare set", () => {
        if (setStage.childElementCount) setStage.replaceChildren();
        else setStage.append(stage(items, "visual_evidence", 3.1));
      }), button("Set CSV", () => save("prototype-set.csv", csv(table))),
      button("Set JSON", () => save("prototype-set.json", JSON.stringify(items.map(i => ({
        key:i.row.key, layout:i.layout, hp:hp(i), fitted:i.row.fitted, assembly:i.row.burden,
        openLines:i.row.open_lines, hold:true, path:destination(i)
      })), null, 2))), button("Clear set", () => {
        selected.clear();
        sync();
        updateSet();
        draw();
        basket.focus();
      })));
  }
  basket.tabIndex = -1;
  function stage(items: Choice[], view: string, scale: number) {
    const rail = el("div", "pt-stage");
    rail.tabIndex = 0;
    rail.setAttribute("role", "region");
    rail.setAttribute("aria-label", "Panel comparison · scroll horizontally");
    for (const item of items) {
      const {row, layout} = item;
      const size = row.panels[layout];
      const image = el("img");
      image.alt = row.name + " · " + label(item) + " · " + view;
      image.loading = "lazy";
      image.style.width = size.width_mm * scale + "px";
      image.style.height = size.height_mm * scale + "px";
      const figure = el("figure");
      figure.style.width = image.style.width;
      image.onerror = () => {
        figure.classList.add("pt-unavailable");
        image.replaceWith(p("Drawing unavailable"));
      };
      image.src = data + code(item) + "-" + view + ".svg";
      const caption = link(label(item), destination(item));
      figure.append(el("figcaption", "", caption, " · " + size.width_mm + " mm"), image);
      rail.append(figure);
    }
    return rail;
  }

  const controls = el("div", "pt-tools");
  const output = el("div");
  const status = el("p", "pt-count");
  status.setAttribute("role", "status");
  function searchForm() {
    const field = (name: string, title: string) => {
      const input = el("input");
      input.size = 14;
      input.type = "search";
      input.value = query.get(name) || "";
      input.oninput = () => change(name, input.value);
      return el("label", "", title, input);
    };
    const menu = (name: string, title: string, values: string[]) => select(title, [["", "All"], ...options(values)],
      query.get(name) || "", value => change(name, value));
    const families = [...new Set(rows.map(family))];
    const widths = [...new Set(rows.flatMap(r => layouts.map(l => r.panels[l].hp)))].sort((a,b) => a-b);
    controls.replaceChildren(field("q", "Name, ID or gesture"), field("component", "Component or code"),
      menu("family", "Family", families), menu("hp", "HP", widths.map(String)),
      menu("assembly", "Assembly", ["standard", "global", "consigned", "hand", "unresolved"]),
      menu("hold", "Hold", ["physical", "open lines", "NEXT timing"]),
      select("Sort", [["", "Study ID"], ["hp", "Least HP"], ["fitted", "Fewest parts"]], query.get("order") || "",
        value => change("order", value)),
      button("Reset filters", () => {
        for (const k of filters) query.delete(k);
        searchForm();
        updateSet();
        controls.querySelector("input")?.focus();
        sync();
        draw();
      }));
  }
  function change(key: string, value: string) {
    // Grouped line IDs are local to one BOM. Keep actual component searches.
    if (key === "variant" && /^L\d+$/i.test(query.get("part")?.trim() ?? "")) query.delete("part");
    set(key, value);
    sync();
    updateSet();
    draw();
  }
  function results() {
    const term = (key: string) => (query.get(key) || "").trim().toLowerCase();
    const q = term("q"), component = term("component"), width = term("hp");
    const cards = new Map<string, HTMLElement>();
    let count = 0;
    const ranks = new Map<string, number>();
    for (const row of rows) {
      if (q && ![row.name, row.key, family(row), row.patch, row.gesture].join(" ").toLowerCase().includes(q)) continue;
      if (component && !row.parts.some(i => index.terms[i].toLowerCase().includes(component))) continue;
      if (term("family") && family(row) !== term("family")) continue;
      if (term("assembly") && !row.burden[term("assembly")]) continue;
      if (term("hold") === "open lines" && !row.open_lines || term("hold") === "next timing" && !row.hold) continue;
      const matches = layouts.filter(l => !width || String(row.panels[l].hp) === width);
      if (!matches.length) continue;
      const item = choice(row, matches.includes(row.selected) ? row.selected : matches[0]);
      const id = study(row);
      const rank = query.get("order") === "hp" ? hp(item) : query.get("order") === "fitted" ? row.fitted : 0;
      ranks.set(id, Math.min(ranks.get(id) ?? Infinity, rank));
      let card = cards.get(id);
      if (!card) {
        card = el("article", "pt-study", el("div", "pt-meta", id + " · " + human(family(row))),
          el("h2", "", link(row.name, destination(item))), p(row.patch));
        if (row.hold) card.append(el("strong", "pt-hold", "NEXT timing unresolved"));
        cards.set(id, card);
      }
      const delta = [...row.delta.add.map(a => "+" + a.slice(1)), ...row.delta.remove.map(a => "−" + a.slice(1))];
      const coverage = el("div", "pt-meta");
      coverage.dataset.pcb = row.key;
      card.append(el("div", "pt-option",
        el("div", "", link(variant(row) + (delta.length ? " · " + delta.join(" ") : ""), destination(item)),
          el("div", "pt-meta", matches.map(l => l + " " + row.panels[l].hp + " HP").join(" · ") +
            " · " + row.fitted + " fitted"), coverage), pick(item)));
      count++;
    }
    status.textContent = count ? cards.size + " instruments · " + count + " versions · Select a version to compare fronts." :
      "No matches. Try another gesture or reset filters.";
    const sorted = [...cards.keys()].sort((a,b) => ranks.get(a)! - ranks.get(b)!);
    output.replaceChildren(el("div", "pt-grid", ...sorted.map(id => cards.get(id)!)));
    pcb.list(output);
  }
  function instrument(initial: boolean) {
    const row = versions.find(r => variant(r) === query.get("variant")) || versions[0];
    const layout = layouts.find(l => l === query.get("layout")) || row.selected;
    const item = choice(row, layout);
    const mode = query.get("compare") || "layouts";
    const view = ["visual_evidence", "cut", "plugged"].find(v => v === query.get("view")) || "visual_evidence";
    const scale = ["2", "3.1", "4", "6"].find(v => v === query.get("scale")) || "3.1";
    const menu = (name: string, title: string, entries: [string, string][], value: string) =>
      select(title, entries, value, next => {
        change(name, next);
        Array.from(controls.querySelectorAll("select")).find(s => s.parentNode?.firstChild?.textContent === title)?.focus();
      });
    controls.replaceChildren(link("All instruments", destination()),
      menu("variant", "Version", options(versions.map(variant)), variant(row)),
      menu("layout", "Front", layouts.map(l => [l, l + " · " + row.panels[l].hp + " HP"]), layout),
      menu("compare", "Compare", [["layouts", "Both fronts"], ["variants", "Core / A / B"], ["one", "Single"]], mode),
      menu("view", "Drawing", [["visual_evidence", "Bare"], ["plugged", "Plugged"], ["cut", "Cutouts"]], view),
      menu("scale", "px / mm", options(["2", "3.1", "4", "6"]), scale), pick(item));
    const items = mode === "variants" ? versions.map(r => choice(r, layout)) :
      mode === "layouts" ? [item, choice(row, layout === "Compact" ? "Play" : "Compact")] : [item];
    status.textContent = human(family(row)) + " · " + label(item) + " · Preferred " + row.selected;
    const report = el("div", "pt-report");
    const rail = stage(items, view, Number(scale));
    const drawings = el("div", "pt-drawings", rail);
    if (view === "plugged") drawings.append(p("Illustrative cable paths can obscure labels. Check the bare drawing before patching."));
    if (items.length > 1) {
      for (const i of items) {
        drawings.append(el("p", "", link(label(i), destination(i)), " · " +
          (mode === "variants" ? i.row.recommendation : i.layout === row.selected ? "Preferred front" : "Alternative front")));
      }
    }
    const inspector = el("div", "pt-pcb");
    pcb.detail(inspector, row);
    output.replaceChildren(inspector, el("div", "pt-split", drawings, report));
    // Only move the horizontal rail. Keep the page and its controls in place.
    const active = rail.children[items.findIndex(i => code(i) === code(item))];
    active.querySelector("a")!.setAttribute("aria-current", "true");
    comparison?.disconnect();
    comparison = followPanel(rail, active);
    const loaded = showDetail(report, item, query);
    // Reload restores a pixel offset from the expanded report. Align the
    // procedure once the new report above it has settled, never on control edits.
    const hash = location.hash;
    if (initial && (hash === "#command-deadline" || hash === "#conversion-and-recovery")) {
      void loaded.then(async () => {
        if (document.readyState !== "complete") {
          await new Promise(resolve => window.addEventListener("load", resolve, { once: true }));
        }
        await document.fonts.ready;
        requestAnimationFrame(() => {
          if (report.isConnected && location.hash === hash) {
            document.querySelector("h2" + hash)?.scrollIntoView({ behavior: "instant" });
          }
        });
      });
    }
  }
  function draw(initial = false) {
    if (isDetail) instrument(initial);
    else results();
  }
  const dispose = () => { pcb.dispose(); comparison?.disconnect(); };
  try {
    // Build links from the pending selection without committing it to the tab.
    set("set", current().map(code).join(","));
    root.replaceChildren(el("p", "pt-notice", "Physical hold · Proposed 3U instruments. Hardware tests have not run."),
      controls, basket, setStage, status, output);
    updateSet();
    if (!isDetail) searchForm();
    draw(true);
    sync();
    return dispose;
  } catch (error) {
    dispose();
    throw error;
  }
}

export default function PrototypeViewer() {
  const root = { current: null as HTMLElement | null };
  getScope().onActivate(() => {
    const target = root.current!;
    let request: AbortController | undefined;
    let stop: (() => void) | undefined;
    const render = async () => {
      request?.abort();
      request = new AbortController();
      const { signal } = request;
      if (!stop) target.replaceChildren(p("Loading proposals…"));
      try {
        const index = await loadSearch(signal);
        if (signal.aborted) return;
        stop?.();
        stop = undefined;
        stop = activate(target, index);
      } catch {
        if (signal.aborted) return;
        stop?.();
        stop = undefined;
        target.replaceChildren(p("Viewer unavailable. Open the plain guide below for all links and downloads."),
          button("Retry loading proposals", () => void render()));
      }
    };
    void render();
    const restore = (event: PageTransitionEvent) => {
      if (event.persisted) void render();
    };
    window.addEventListener("pageshow", restore);
    return () => {
      request?.abort();
      stop?.();
      window.removeEventListener("pageshow", restore);
    };
  });
  return <section class="proto-view" ref={root} aria-label="Prototype viewer"></section>;
}
