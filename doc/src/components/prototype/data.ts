export const base = "/docs/prototype/";
export const data = "/prototype-data/";
export const layouts = ["Compact", "Play"] as const;
export type Layout = typeof layouts[number];
export type Choice = { row: Version; layout: Layout };
export interface Version {
  key: string;
  path: string;
  name: string;
  family: string;
  selected: Layout;
  panels: Record<Layout, { hp: number; width_mm: number; height_mm: number }>;
  delta: { add: string[]; remove: string[] };
  fitted: number;
  open_lines: number;
  burden: Record<string, number>;
  parts: number[];
  gesture: string;
  patch: string;
  recommendation: string;
  hold: string;
}
export type Index = { versions: Version[]; terms: string[] };
type SearchWire = { v: number; terms: string[]; versions: (Omit<Version, "parts"> & {
  parts: (number | [number, number])[];
})[] };

// Only the disposable pilot server identifies the uncompressed groups 01 and 22.
const pilotStudies = [1, 2, 3, 4, 5, 106, 107, 108, 109, 110];

export async function loadSearch(signal: AbortSignal): Promise<Index> {
  const response = await fetch(data + "index.json", { cache: "reload", signal });
  if (!response.ok) throw Error("Search unavailable");
  const pilot = response.headers.get("X-Prototype-Pilot") === "01,22" &&
    location.hostname === "127.0.0.1";
  return searchIndex(await response.json(), pilot);
}

export function searchIndex(wire: Index | SearchWire, pilot = false): Index {
  if (!Array.isArray(wire.versions) || wire.versions.length !== (pilot ? pilotStudies.length * 3 : 780) ||
      (pilot ? "v" in wire : !("v" in wire) || wire.v !== 2) ||
      !Array.isArray(wire.terms) || !wire.terms.length || !wire.terms.every(t => typeof t === "string" && t.length))
    throw Error("Unknown search format");
  const versions: Version[] = [];
  const { terms } = wire;
  for (const [i, row] of wire.versions.entries()) {
    const position = Math.floor(i / 3);
    const id = "P" + String(pilot ? pilotStudies[position] : position + 1).padStart(3, "0");
    const key = id + "-" + ["Core", "A", "B"][i % 3];
    if (key !== row.key || row.path !== base + id.toLowerCase() + "/" ||
        ![row.name, row.family, row.patch, row.gesture, row.recommendation].every(s => typeof s === "string" && s) ||
        typeof row.hold !== "string" || !Number.isInteger(row.fitted) || !Number.isInteger(row.open_lines) ||
        !row.burden || typeof row.burden !== "object" || Array.isArray(row.burden) ||
        !Array.isArray(row.delta?.add) || !Array.isArray(row.delta?.remove) ||
        !layouts.includes(row.selected) || !layouts.every(l => row.panels[l]?.hp > 0 &&
          row.panels[l].width_mm > 0 && row.panels[l].height_mm === 128.5) ||
        !Array.isArray(row.parts) || !row.parts.length) throw Error("Unexpected search row");
    const core = !pilot && i % 3 ? versions[i - i % 3].parts : [];
    const parts: number[] = [];
    for (const run of row.parts) {
      if (Array.isArray(run) && (pilot || run.length !== 2)) throw Error("Invalid term run");
      const [start, length] = Array.isArray(run) ? run : [run, 1];
      if (!Number.isInteger(start) || !Number.isInteger(length) || start < 0 || length < 1 ||
          start + length > core.length + terms.length || parts.length + length > terms.length)
        throw Error("Invalid term range");
      for (let j = start; j < start + length; j++) parts.push(j < core.length ? core[j] : j - core.length);
    }
    versions.push({ ...row, parts });
  }
  return { versions, terms };
}

type Gap = { field: string; consequence: string; resolve: string };
export interface Line {
  id: string;
  board_role: string;
  description: string;
  value_spec: string;
  manufacturer: string | null;
  mpn: string | null;
  package: string | null;
  order_code: string | null;
  supplier: string | null;
  suffix: string | null;
  tolerance: string;
  rating: string;
  assembly: string;
  instances: string[];
  qty: number;
  evidence: string[];
  gaps: Gap[];
  rationale: string;
}
export interface Detail {
  notes: string[];
  design: {
    selection_reason: string;
    reject_test: string;
    rejections: { hp: number; why: string }[];
    layouts: { id: Layout; grouping: string; cable_path: string; reach: string; warning: string }[];
  };
  circuit: {
    behavior: Record<string, string | null>;
    controls: Control[];
    supplemental: Control[];
    experiment: Record<string, string>;
    diagram: {
      blocks: { id: string; board: string; purpose: string; behavior: string; topology: string }[];
      edges: { output: string; input: string; signal: string }[];
    };
    sources: { id: string; verdict: string; url: string | null; locator: string; date: string }[];
    population: {
      lines: Line[];
      extras: { qty: number; description: string; category: string }[];
    };
  };
}
interface Control { id: string; label: string; function: string; block: string; instance: string; range: string; normal: string }

export const study = (row: Version) => row.key.slice(0, 4);
export const variant = (row: Version) => row.key.slice(5);
export const family = (row: Version) => row.family.replaceAll("-", " ");
export const choice = (row: Version, layout = row.selected): Choice => ({ row, layout });
export const code = ({row, layout}: Choice) => row.key + "-" + layout;
export const hp = ({row, layout}: Choice) => row.panels[layout].hp;
export const label = (item: Choice) => item.row.key + " · " + item.layout + " · " + hp(item) + " HP";

export function readSet(index: Index, value: string) {
  const options = new Map(index.versions.flatMap(row => layouts.map(l => choice(row, l))).map(i => [code(i), i]));
  const result = new Map<string, Choice>();
  for (const id of value.split(",")) {
    const item = options.get(id);
    if (item) result.set(study(item.row), item);
  }
  return result;
}

export async function get<T>(url: string): Promise<T> {
  const response = await fetch(url);
  if (!response.ok) throw new Error(url);
  return response.json();
}

export async function details(row: Version) {
  return get<Detail>(data + row.key + ".json");
}

export function csv(rows: (string | number)[][]) {
  return rows.map(row => row.map(value => '"' + String(value).replaceAll('"', '""') + '"').join(",")).join("\r\n") + "\r\n";
}
