"""Check the real C27 front identities and signals, without proposing panel placement."""
from importlib import import_module
from .build import ROOT
from prototype.shared.contract import catalog, decode, require


def main():
    adapter = import_module("prototype.panel-tools.adapter")
    ids = catalog()[1]
    rows = decode((ROOT/"records.json").read_text(encoding="utf-8"))
    count = 0
    for row in rows:
        key = row["key"]
        parts = {control: line["mpn"] for line in row["population"]["lines"]
                 for control in line["controls"]}
        controls = {c["id"]: c for c in row["controls"]}
        require(list(controls) == ids[key]["controls"], key+" register")
        for cid, c in controls.items():
            kind = adapter.KINDS[c["role"]]
            adapter.check_profile(cid, kind, parts[cid], c["centre_zero"])
            require(c["label"] == cid[1:] and not c["states"], key+" print")
            if kind == "window":
                require(c["normal"] == "Up increases" and c["lamp"], key+" travel")
                for rotation, high, low in [(0, 3, 1), (180, 1, 3)]:
                    witness = adapter.tracks([dict(control=cid, rotation=rotation)])
                    require(witness == [dict(control=cid, high=high, low=low, positive="B",
                                             negative="E", dummy="L")], key+" polarity")
            count += 1
        paths = [["iTRIG", "clock", "path", "oOUT"]]
        for cid in controls:
            if cid[0] in "ks" or (cid[0] == "i" and cid not in ("iTRIG", "iDAMP", "iCHOKE")):
                paths.append([cid, "path", "clock", "path", "oOUT"])
            if cid in ("iDAMP", "iCHOKE"):
                paths.append([cid, "clock", "path", "oOUT"])
        adapter.signal_paths(row, controls, paths)
    require(count == 131, "C27 profile count")
    print("PASS · 131 control profiles, both fader rotations and directed signal paths")


if __name__ == "__main__":
    main()
