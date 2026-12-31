import type { Version } from "./data";
import { button, el, link, p, strip } from "./dom";

// Review with prototype.pcb.check. A mixed deployment must fail closed.
const manifestHash = "f55abadb4abf9c7856c3a3c69ddc46683503cb515d3ed73c50a5b787c7b381ae";
const base = "/prototype-pcb/v1/";
interface Entry {
  key: string;
  availability: string;
  modeled: number;
  fitted: number;
  omitted: number;
  tiles?: [id:string, parts:number, points:number][];
  artifact: null | { key:string; frame:string; sha256:string };
}

async function verified(path: string, expected: string, signal: AbortSignal) {
  const response = await fetch(path, { signal, redirect:"error", cache:"no-cache" });
  if (!response.ok) throw Error();
  const bytes = await response.arrayBuffer();
  const hash = new Uint8Array(await crypto.subtle.digest("SHA-256", bytes));
  if (Array.from(hash, n => n.toString(16).padStart(2, "0")).join("") !== expected) throw Error();
  signal.throwIfAborted();
  return new TextDecoder("utf-8", {fatal:true}).decode(bytes);
}

async function readManifest(rows: Version[], signal: AbortSignal) {
  const {version, options} = JSON.parse(await verified(base + "index.json", manifestHash, signal));
  if (version !== 1 || options.length !== 510 || rows.length !== 780) throw Error();
  const entries = new Map<string, Entry>();
  for (const [i, row] of rows.slice(0, options.length).entries()) {
    const entry: Entry = options[i];
    if (entry.key !== row.key || entry.fitted !== row.fitted || entries.has(row.key)) throw Error();
    const asset = entry.artifact;
    if (asset && (asset.key !== row.key || entry.availability !== "pcb-partial" ||
        !/^\/prototype-pcb\/v1\/[0-9a-f]{64}\/$/.test(asset.frame))) throw Error();
    entries.set(row.key, entry);
  }
  return entries;
}

const labels: Record<string, string> = {
  "not-yet-evaluated":"Awaiting review", "missing-source":"Source missing",
  "schematic-only":"Schematic only", unsupported:"Unsupported", invalid:"Invalid snapshot",
};
function label(entry: Entry) {
  return entry.artifact ? "Partial PCB · " + entry.modeled + " of " + entry.fitted + " parts" :
    "PCB · " + (labels[entry.availability] || "Unavailable");
}

function limits(entry: Entry) {
  if (!entry.tiles) return "Unverified, unrouted output passives on synthetic pads. " + entry.omitted +
    " parts omitted. Drivers, jacks, controls and other circuits are outside this fragment.";
  const points = entry.tiles.reduce((sum, tile) => sum + tile[2], 0);
  return entry.tiles.length + " unverified routed tiles with resistors and capacitors on synthetic pads. " + entry.omitted +
    " parts omitted. " + points + " test points stand for pins of chips, jacks and controls that are not drawn. " +
    "This is not a complete board. Choose a tile in the list at the top right of the viewer.";
}

// One controller per island. Only an explicit action creates a browsing context.
export function candidates(rows: Version[]) {
  let request: AbortController;
  let entries: Map<string, Entry> | undefined;
  let failed = false;
  let refresh = () => {};
  let close = () => {};
  function load() {
    request?.abort();
    const controller = request = new AbortController();
    failed = false;
    refresh();
    void readManifest(rows, controller.signal).then(value => {
      if (controller.signal.aborted) return;
      entries = value;
      refresh();
    }, () => {
      if (controller.signal.aborted) return;
      failed = true;
      refresh();
    });
  }
  load();
  function list(root: HTMLElement) {
    refresh = () => {
      for (const node of root.querySelectorAll<HTMLElement>("[data-pcb]")) {
        const entry = entries?.get(node.dataset.pcb!);
        node.textContent = entry ? label(entry) : entries ? "PCB · No evidence" : failed ? "PCB · Coverage unavailable" : "Checking PCB coverage…";
      }
    };
    refresh();
  }
  function detail(root: HTMLElement, row: Version) {
    close();
    refresh = () => {
      const entry = entries?.get(row.key);
      const status = el("span", "pt-meta");
      status.setAttribute("role", "status");
      if (!entry) {
        status.textContent = entries ? "PCB · No evidence" : failed ? "PCB coverage unavailable" : "Checking PCB coverage…";
        root.replaceChildren(status);
        if (failed) root.append(button("Retry coverage", load));
        return;
      }
      const asset = entry.artifact;
      root.replaceChildren(el("strong", "", row.key + " · " + label(entry)));
      if (!asset) return;
      const loadButton = button("Inspect PCB", open);
      const actions = strip(loadButton, status);
      const note = el("p", "pt-hold", limits(entry));
      root.append(note, actions);
      function open() {
        if (!asset || !root.isConnected) return;
        const frame = el("iframe");
        frame.title = row.key + (entry!.tiles ? " routed PCB tiles" : " unrouted PCB candidate");
        frame.style.visibility = "hidden";
        const pending = new AbortController();
        const address = new URL(asset.frame, location.origin).href;
        const cancel = button("Close PCB", () => {
          close();
          loadButton.focus();
        });
        const focus = document.activeElement === loadButton;
        status.textContent = "Loading candidate…";
        actions.replaceChildren(cancel, status);
        if (focus) cancel.focus({preventScroll:true});
        const timeout = window.setTimeout(error, 20000);
        function detach() {
          pending.abort();
          clearTimeout(timeout);
          window.removeEventListener("message", receive);
        }
        close = () => {
          detach();
          try {
            (frame.contentWindow as (Window & {disposeCandidate?:()=>void}) | null)?.disposeCandidate?.();
          } finally {
            frame.remove();
            actions.replaceChildren(loadButton, status);
            status.textContent = "";
            close = () => {};
          }
        };
        function error() {
          const restore = document.activeElement === cancel;
          close();
          loadButton.textContent = "Retry PCB";
          status.textContent = "Candidate unavailable or out of date.";
          if (restore) loadButton.focus();
        }
        function receive(event: MessageEvent) {
          if (!asset || event.origin !== location.origin || !frame.isConnected ||
              event.source !== frame.contentWindow || !event.data?.state) return;
          if (event.data.state !== "ready" || event.data.key !== row.key ||
              event.data.hash !== asset.sha256 || frame.contentDocument?.baseURI !== address) {
            error();
            return;
          }
          detach();
          loadButton.textContent = "Inspect PCB";
          status.textContent = "Candidate ready";
          const full = link("Open full page", asset.frame);
          full.target = "_blank";
          full.rel = "noopener";
          actions.append(full);
          frame.style.visibility = "visible";
        }
        window.addEventListener("message", receive);
        // Execute only the bytes just checked. Navigating again could load a different response.
        void verified(asset.frame, asset.frame.slice(base.length, -1), pending.signal).then(html => {
          if (pending.signal.aborted || !root.isConnected) return;
          frame.srcdoc = html.replace("<head>", `<head><base href="${address}">`);
          root.append(frame);
        }).catch(() => {
          if (!pending.signal.aborted) error();
        });
      }
    };
    refresh();
  }
  return {list, detail, dispose() { request.abort(); close(); }};
}
