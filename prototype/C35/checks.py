from copy import deepcopy
import json
from pathlib import Path
from prototype.shared.circuits import check_circuit
from prototype.shared.contract import catalog, digest
from .hardware import API


def reject(fn,*args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("mutation escaped")


def run(path, model):
    model.check()
    root=Path(path).parent
    rows=json.loads((root/"records.json").read_text())
    plans=json.loads((root/"recipes.json").read_text())
    _,ids=catalog()
    assert len(rows)==15
    for row in rows:
        k=row["key"]
        check_circuit(row,ids[k])
        API["reconcile"](row,plans[k])
        assert row["calculations"][-1]["result"]>0
        bad=deepcopy(row)
        bad["population"]["needs"].pop()
        reject(check_circuit,bad,ids[k])
        bad=deepcopy(row)
        bad["controls"][-1]["id"]="iFAKE"
        reject(check_circuit,bad,ids[k])
        bad=deepcopy(row)
        bad["diagram"]["edges"][0]["destination"]="absent"
        reject(check_circuit,bad,ids[k])
    print(root.name,"15 reconciled, 45 rejected mutations and dynamics PASS")
