"""Independent accounting and ideal operating boundaries. No audio, image or hardware target."""
import csv
import json
import math
from collections import Counter
from copy import deepcopy
from .regression import package_test, release, wire, insert, reject_bypass
from .build import ROOT, API, main, catalog, check_circuit

EXPECTED = {
    76: ((246,252,260),(32,32,33),(12,12,12)),
    77: ((224,231,247),(22,22,24),(11,12,12)),
    78: ((182,189,190),(12,12,12),(10,12,10)),
    79: ((244,259,286),(26,28,30),(10,11,11)),
    80: ((266,282,285),(30,31,31),(10,11,11))
}


def audit(row,i,front):
    key=row["key"]
    s=int(key[1:4])
    v=key.split("-")[1]
    j=["Core","A","B"].index(v)
    check_circuit(row,i)
    p=row["population"]
    channels=p["channels"]
    assert [p["fitted"],len(channels),len(p["links"])]==[x[j] for x in EXPECTED[s]]
    with (ROOT/p["csv"]).open(newline="") as f:
        csv_rows=list(csv.DictReader(f))
    ledger={n["id"]:n for n in p["needs"]}
    assert Counter(a["instance"] for a in csv_rows)==Counter(ledger.keys())
    assert all(a["key"]==key and a["hardware_tests"]=="NOT RUN" for a in csv_rows)
    assert sorted(c["id"] for c in front)==sorted(i["controls"])
    assert len({c["instance"] for c in front})==len(front)
    assert {c["id"]:c["mpn"] for c in front}=={a["control"]:a["mpn"] for a in csv_rows if a["control"]}
    by_id={a["instance"]:a for a in csv_rows}
    for a in channels:
        assert len(a["used"])+len(a["unused"])==a["capacity"]
        if by_id[a["instance"]]["mpn"] in ("SSI2164S-TU","OPA4191IPWR","OPA4197IPWR","LM13700MX/NOPB","TMUX6112PWR"):
            assert len(a["bypass"])==2
            assert all(by_id[x]["order_code"]=="C14663" for x in a["bypass"])
    assert sum(n["kind"]=="mate" for n in ledger.values())==2*len(p["links"])
    count=Counter(a["mpn"] for a in csv_rows)
    assert count["NOISE2"]==count["DS1001-01-08BT1NSF6X-JKB"]==int(s in (76,77,80))
    assert count["RP2354B"]==int(s==78)==int(bool(row["behavior"]["processing"]))
    assert len([a for a in csv_rows if a["role"]=="output limit"])==sum(c.startswith("o") for c in i["controls"])
    assert all(a["gaps"] and a["evidence"] for a in csv_rows)
    assert row["calculations"][-1]["result"]>0
    functions=[u["function"] for a in channels for u in a["used"]]
    package_test(channels,s)
    if s==76:
        release(functions,by_id)
        request=next(u["function"] for a in channels for u in a["used"] if u["function"].startswith("request samples"))
        assert ("on TOE rise" if v=="A" else "on notGATE rise") in request
        assert ("dampCVtop" in ledger)==(v=="B")
    elif s==77:
        wire(functions,by_id,v)
        assert ("SKINsafe" in ledger)==(v=="A")
        assert ("raspenvC" in ledger)==(v=="B")
    elif s==78:
        assert ("SIZEadc" in ledger)==(v=="B")
        assert ("GP5" in row["behavior"]["processing"])==(v=="A")
    elif s==79:
        assert ("settledC" in ledger)==(v=="A")
        assert ("returnSense" in ledger)==(v=="B")
        if v=="B":
            insert(functions,by_id)
    else:
        assert all(n+"peakC" in ledger for n in ("ONE","TWO","THREE","FOUR"))
        assert ("boostfb" in ledger)==(v=="A")
        assert ("Lspillin" in ledger)==("Rspillin" in ledger)==(v=="B")
    reject_bypass(key,functions,by_id)
    print(key,len(front),p["fitted"],len(channels),len(p["links"]),row["calculations"][-1]["result"])


# Each entry pairs the fitted control with its worked examples and prior bad wording.
GUIDANCE={
    "sDAMP":("P076-B",{"Decay time":"FALL full, DAMP full when fitted."}),
    "iSKIN":("P077-A",{"Clipping":"Too much SKIN or ACC flattens the detector or shell.",
                       "Comparator low excursion":"SKIN at −3 V has still more margin",
                       "Tail window":"For SKIN use an external copy of this decay"}),
    "tCUP":("P078-A",{"Third collision energy":"EMPTY halfway, first energy unity. CUP enabled when fitted"}),
    "iSIZE":("P078-B",{"Click duration":"GRAIN quarter, SIZE +2.5 V when fitted."}),
    "iRETURN":("P079-B",{"Clipping":"Use ±3 V maximum on RETURN.",
                         "Delayed weight":"In B a patched return bypasses this weight"}),
    "iFLAM":("P080-A",{"Clipping":"Excess FLAM can violate recovery time.",
                       "Tap spacing":"Mid GAP, full FLAM when fitted"})
}


def check_guidance(key,controls,notes,page):
    for control,(owner,examples) in GUIDANCE.items():
        label=control[1:]
        fitted=control in controls
        assert fitted==(key==owner)
        for field,text in notes.items():
            # A feedback return is legitimate. A patched return requires the jack.
            if not fitted and (label in text or (label=="RETURN" and "patched return" in text.lower())):
                raise ValueError((key,field,label))
        if fitted:
            assert controls[control]=={"s":"unipolar fader","t":"two-state toggle","i":"input"}[control[0]]
            assert all(label in notes[field] for field in examples)
        assert (label in page)==fitted,(key,label)
    assert all(text in page for text in notes.values())


def guidance(rows):
    # Inject each obsolete instruction separately into both affected versions.
    rejected=Counter()
    for row in rows:
        key=row["key"]
        controls={c["id"]:c["role"] for c in row["controls"]}
        page=(ROOT/row["analysis"]).read_text()
        notes={c["subject"]:c["assumptions"] for c in row["calculations"]}
        notes["Clipping"]=row["behavior"]["clipping"]
        check_guidance(key,controls,notes,page)
        for control,(owner,examples) in GUIDANCE.items():
            if key[:4]!=owner[:4] or control in controls:
                continue
            for field,old in examples.items():
                wrong={**notes,field:old}
                try:
                    check_guidance(key,controls,wrong,page.replace(notes[field],old))
                except ValueError as error:
                    assert error.args[0]==(key,field,control[1:])
                    rejected[control]+=1
                    continue
                raise AssertionError((key,field,"accepted absent control"))
    assert rejected=={"iSKIN":6,"iRETURN":4,"iFLAM":4,"sDAMP":2,"tCUP":2,"iSIZE":2}
    print("PASS · six optional controls, twenty stray control references rejected")


def arithmetic():
    # Nominal event counts only. Reject accidental interaction between duration and scheduling.
    for load in (1,8):
        for cup in (False,True):
            times=Counter()
            for j in range(load):
                frame=0
                for n in range(64):
                    energy=(1-.04*j)*(1-(.20+.01*j)*(.75 if cup else 1))**n
                    if frame>=62500 or energy<1/128:
                        break
                    times[frame]+=1
                    frame+=220+31*j+45*n
                assert n<63
            assert times[0]==load and max(times)<62500
    assert 56<220*.6 and 96_000_000/31250-8*240-640==512
    for dial in range(101):
        r=1+dial/100
        k=100/104.7-10/51*10**(-5/6/.66)
        assert (1+(1-k)*(r+2))*(1+2*r*(1-k))>r/2
        delay=[.7+10*(50*(5-p/10+dial/20)+5)/101 for p in range(51)]
        assert all(x>y for x,y in zip(delay,delay[1:])) and min(delay)>1
        gap=(dial/20+5*22/122)/2
        spans=[-50*math.log(1-gap/(5+v/2)) for v in (0,2.5,5)]
        assert spans[0]>spans[1]>spans[2]>1.54
    print("PASS · six duplicate drivers and seven path faults rejected, prior-note and aperture history, bipolar crests, full normal decay and cutoff, grain bounds, tee stability, spacing and compression")


def mutations(r,i,plan):
    for label,mutate in (
        ("missing",lambda p:p["needs"].pop()),
        ("duplicate",lambda p:p["lines"][0]["instances"].append(p["needs"][0]["id"])),
        ("channel",lambda p:p["channels"][0].update(capacity=99)),
        ("mate",lambda p:p["links"].pop()),
        ("role",lambda p:next(a for a in p["needs"] if a["kind"]=="front").update(role="output")),
        ("unallocated",lambda p:p["channels"].pop()),
        ("terminal",lambda p:p["needs"][0].update(terminals="wrong contact"))):
        wrong=deepcopy(r)
        mutate(wrong["population"])
        try:
            check_circuit(wrong,i)
            API["reconcile"](wrong,plan)
        except ValueError:
            continue
        raise AssertionError(label+" mutation accepted")
    print("PASS · seven independent population and connection mutations rejected")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main(True)
    rows=json.loads((ROOT/"records.json").read_text())
    fronts=json.loads((ROOT/"interfaces.json").read_text())
    plans=json.loads((ROOT/"recipes.json").read_text())
    ids=catalog()[1]
    assert len(rows)==len(fronts)==len(plans)==15 and sum(map(len,fronts.values()))==158
    for r in rows:
        audit(r,ids[r["key"]],fronts[r["key"]])
    guidance(rows)
    arithmetic()
    mutations(rows[0],ids[rows[0]["key"]],plans[rows[0]["key"]])
