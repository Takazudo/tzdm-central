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
    check_qualification()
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


def qualify(readings):
    """Count edges after two lows, with the same two-sample rule on both sides."""
    armed=False
    prior=None
    accepted=[]
    for j,high in enumerate(readings):
        if high==prior:
            if not high:
                armed=True
            elif armed:
                accepted.append(j)
                armed=False
        prior=high
    return accepted


def check_qualification():
    # µs, every integer phase offset against the 125 µs sampling grid.
    def accepts(duration):
        return {bool(qualify([False,False]+[t<duration for t in range(phase,1250,125)]))
                for phase in range(125)}
    assert accepts(100)=={False} and accepts(200)=={False,True}
    assert accepts(300)==accepts(1000)=={True}
    assert qualify([1,1,0,0,1,1,1,0,1,1,0,0,1,1])==[5,13]
    notes=(Path(__file__).parent/'platform.md').read_text()
    assert "0.30 ms pulse can fire" in notes and "Reject <1 ms" not in notes
