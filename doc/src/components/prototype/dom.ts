// The island owns only the contents of its ref. Never interpret proposal prose as markup.
export function el<K extends keyof HTMLElementTagNameMap>(tag: K, cls = "", ...children: (string | Node)[]) {
  const node = document.createElement(tag);
  if (cls) node.className = cls;
  node.append(...children);
  return node;
}
export const p = (value: string) => el("p", "", value);
export const strip = (...items: (Node | string)[]) => el("div", "pt-row", ...items);
export function link(title: string, href: string) {
  const a = el("a", "", title);
  a.href = href;
  return a;
}
export function button(title: string, action: () => void) {
  const b = el("button", "", title);
  b.type = "button";
  b.onclick = action;
  return b;
}
export function select(title: string, entries: [string, string][], current: string, change: (v: string) => void) {
  const input = el("select");
  for (const [value, name] of entries) input.add(new Option(name, value));
  input.value = current;
  input.onchange = () => change(input.value);
  return el("label", "", title, input);
}
export function fold(title: string, ...children: Node[]) {
  return el("details", "", el("summary", "", title), ...children);
}
export function save(name: string, value: string) {
  const a = link(name, URL.createObjectURL(new Blob([value], { type: "text/plain;charset=UTF-8" })));
  a.download = name;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
