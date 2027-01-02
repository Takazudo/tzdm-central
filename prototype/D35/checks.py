from pathlib import Path
from copy import deepcopy
import json
from prototype.C35.checks import reject
from prototype.shared.designs import check_design
from .fronts import adapter
from .diversity import normalized, compare, distance


def run(path):
    root=Path(path).parent
    rows=json.loads((root/"records.json").read_text())
    circuits=json.loads((root.parent/("C"+root.name[1:])/"records.json").read_text())
    assert len(rows)==len(circuits)==15
    physical=[(r['key']+l['id'],normalized(l['parts'])) for r in rows for l in r['layouts']]
    assert compare(physical)[0]>=4
    test=rows[0]['layouts'][0]['parts']
    renamed=[dict(p,control=f"renamed{j}",x=3*p['x']+6,y=2*p['y']+1)
             for j,p in enumerate(reversed(test))]
    assert distance(normalized(test),normalized(renamed))<1e-10
    for r,c in zip(rows,circuits,strict=True):
        check_design(r,c)
        reject(check_design,dict(r,circuit_sha256="0"*64),c)
        data=json.loads((root/r["width_history"]).read_text())
        for layout in r["layouts"]:
            hp,p=layout["hp"],layout["parts"]
            s=data[layout["id"]]
            assert not adapter.diagnose(c,hp,p,s).failures()
            wrong=deepcopy(s)
            wrong["faders"][0]["high"]=1
            reject(adapter.build,c,hp,p,wrong)
            backward=deepcopy(s)
            backward["signal"][0].reverse()
            reject(adapter.build,c,hp,p,backward)
            collision=deepcopy(p)
            j,k,*_= [a for a in collision if a["control"][0] in "io"]
            k.update(x=j["x"],y=j["y"])
            assert any(f["check"]=="plug" for f in adapter.diagnose(c,hp,collision,s).failures())
    print(root.name,"30 fronts, 105 rejected mutations PASS")
