import { base, data, details, label, type Choice, type Detail } from "./data";
import { el, fold, link, p, strip } from "./dom";

function facts(values: Record<string, string | null>) {
  const list = el("dl");
  for (const [name, value] of Object.entries(values)) {
    if (!value) continue;
    // Use a fragment on the current report so its version, front and set survive.
    const anchor = name === "procedure" && value.startsWith(location.pathname + "#")
      ? value.slice(location.pathname.length) : "";
    const content = anchor === "#command-deadline" ? link("Command deadline", anchor)
      : anchor === "#conversion-and-recovery" ? link("Conversion, watchdog and SWD", anchor) : value;
    list.append(el("dt", "", name.replaceAll("_", " ")), el("dd", "", content));
  }
  return list;
}

function parts(detail: Detail, query: URLSearchParams) {
  const { lines, extras } = detail.circuit.population;
  const list = el("div");
  const input = el("input");
  input.type = "search";
  input.value = query.get("part") ?? "";
  const count = el("span");
  count.setAttribute("role", "status");
  const sources = new Map(detail.circuit.sources.map(s => [s.id, s]));
  function filter() {
    const term = input.value.toLowerCase().trim();
    const found = lines.filter(line => [line.id, line.mpn, line.description, line.manufacturer,
      line.value_spec, line.package, line.order_code, line.assembly, ...line.instances].some(x => x?.toLowerCase().includes(term)));
    count.textContent = found.length ? found.length + " of " + lines.length + " grouped lines" : "No matching parts";
    list.replaceChildren();
    for (const line of found) {
      const name = line.mpn || line.order_code;
      const item = fold(line.qty + " × " + line.description + " · " + (name || "Identity unresolved") +
        " · " + line.assembly + (line.gaps.length ? " · Open" : ""));
      item.ontoggle = () => {
        if (!item.open || item.children.length > 1) return;
        item.append(p([line.id, line.board_role, line.value_spec, line.tolerance, line.rating].join(" · ")),
          p([line.manufacturer, line.mpn, line.suffix, line.package, line.supplier, line.order_code]
            .map(x => x || "Unresolved").join(" · ")), p(line.rationale), p(line.instances.join(", ")));
        if (name) {
          const search = new URLSearchParams({ component: name });
          if (query.has("set")) search.set("set", query.get("set")!);
          item.append(link("Find versions using " + name, base + "?" + search));
        }
        for (const gap of line.gaps) item.append(p("Open " + gap.field + " · " + gap.consequence + " · " + gap.resolve));
        for (const id of line.evidence) {
          const s = sources.get(id)!;
          item.append(el("p", "", s.url && /^https?:\/\//.test(s.url) ? link(id, s.url) : id,
            " · " + [s.verdict, s.locator, s.date].join(" · ")));
        }
      };
      list.append(item);
    }
  }
  input.oninput = filter;
  filter();
  const box = fold("Parts and evidence", strip(el("label", "", "Filter parts", input), count), list,
    el("h3", "", "Outside the fitted count"),
    ...extras.map(e => p(e.category + " · " + e.qty + " × " + e.description)));
  box.open = !!input.value;
  return box;
}

export async function showDetail(target: HTMLElement, item: Choice, query: URLSearchParams) {
  const {row, layout} = item;
  const prefix = data + row.key;
  const urls = strip(link("Parts CSV", prefix + ".csv"), link("Full JSON", prefix + ".json"),
    link("Print at 100% · 50 mm ruler", prefix + "-" + layout + "-print.svg"));
  target.append(el("h2", "", label(item)), p(row.patch), urls);
  if (row.hold) target.append(el("p", "pt-hold", row.hold));
  try {
    const detail = await details(row);
    const { design, circuit, notes } = detail;
    const front = design.layouts.find(l => l.id === layout)!;
    const { blocks, edges } = circuit.diagram;
    const controls = [...circuit.controls, ...circuit.supplemental];
    // Some guides open with the exact patch and reuse the selection reason.
    const repeatsPatch = row.gesture === row.patch || row.gesture.startsWith(row.patch + " ");
    const gesture = repeatsPatch ? row.gesture.slice(row.patch.length).trim() : row.gesture;
    if (gesture) target.append(p(gesture));
    if (design.selection_reason !== row.recommendation) target.append(p(design.selection_reason));
    // Keep the source procedure intact in JSON. Refer back to the visible
    // patch when the proposed test repeats it before additional instructions.
    const experiment = { ...circuit.experiment };
    const procedure = experiment.procedure;
    if (procedure === row.patch || procedure?.startsWith(row.patch + " ")) {
      experiment.procedure = "Use the patch above." + procedure.slice(row.patch.length);
    }
    const guide = notes.filter(note => !note.endsWith(row.recommendation) && !(repeatsPatch && note === row.gesture));
    target.append(el("p", "", el("strong", "", "When to choose it · "), row.recommendation),
      fold("Playing guide", ...guide.map(p), p("Try to disprove the choice · " + design.reject_test)),
      fold("Reach, cables and narrower trials", p(front.grouping), p(front.reach), p(front.cable_path), p(front.warning),
        ...design.rejections.map(r => p(r.hp + " HP · " + r.why))),
      fold("Controls and ports · " + controls.length, ...controls.map(c => el("p", "",
        el("strong", "", c.label + " · " + c.id), " · " + [c.function, c.range, c.normal, c.block, c.instance].join(" · ")))),
      fold("Architecture and behavior", ...blocks.map(b => el("div", "pt-block",
        el("strong", "", b.id + " · " + b.board + " · " + b.purpose), p(b.behavior), p(b.topology))),
        el("h3", "", "Signal paths"), ...edges.map(e => p(e.output + " → " + e.input + " · " + e.signal)),
        facts(circuit.behavior), el("h3", "", "Proposed test · NOT RUN"), facts(experiment)),
      p(row.fitted + " proposed fitted parts · " + row.open_lines + " lines with open questions"),
      parts(detail, query));
  } catch {
    target.append(el("p", "pt-hold", "Detail unavailable. Reload or use the plain guide and downloads."));
  }
}
