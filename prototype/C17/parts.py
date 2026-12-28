"""Local additions to the reviewed quantity-one ledger."""
from functools import cache
import json
from pathlib import Path

from prototype.C07.parts import Voice


ROOT = Path(__file__).resolve().parents[2]
STABILITY = {
    "R499": ("component-yageo-rc-l-resistors", "src-rc0603fr-07499rl-jlcpcb"),
    "C560": ("component-yageo-cc0603-capacitors", "src-cc0603jrnpo9bn561-jlcpcb"),
}


@cache
def listing(code):
    owner, source_id = STABILITY[code]
    selected = json.loads((ROOT / "circuit/publication/selection.json").read_text())
    records = json.loads((ROOT / ".claude/skills" / owner / "sources.json").read_text())
    record, = (s for s in records["sources"] if s["source_id"] == source_id)
    if (source_id not in selected["sourceIds"] or source_id not in selected["linkableSourceIds"]
            or record["authority_class"] != "DISTRIBUTOR_IDENTITY"):
        raise ValueError(f"Check selected supplier evidence for {code}")
    return record


def bind_listing(part, code):
    # Replace only the supplier reference on this fresh local obligation.
    record = listing(code)
    evidence = json.loads(record["evidence_extract"])
    fields = part["selection"]
    keys = ("manufacturer", "mpn", "package", "order_code")
    if tuple(fields[k] for k in keys) != (evidence["componentBrandEn"], evidence["componentModelEn"],
                                         evidence["componentSpecificationEn"], evidence["componentCode"]):
        raise ValueError(f"Stability part mismatch for {code}")
    fields["supplier"] = "JLCPCB"
    order, = (s for s in part["sources"] if s["id"] == "voice-"+code+"order")
    order.update(id=record["source_id"], url=record["authoritative_url"], revision=record["revision"],
                 locator=record["locator"], date=record["retrieval_date"],
                 conditions=" · ".join(k+"="+fields[k] for k in ("manufacturer", "mpn", "package", "supplier", "order_code")))


def low_power():
    mpn="OPA4991IPWR"
    fields=dict(manufacturer="Texas Instruments",mpn=mpn,suffix=mpn,package="TSSOP-14 (PW)",
        value_spec="Quad RRIO amplifier, typical 4.5 MHz",rating="2.7…40 V total",
        tolerance="750 µA/channel maximum over temperature at VCM = V−, no load",
        supplier="LCSC",order_code="C2873620",assembly="unresolved",
        rationale="Reduce current in local stages, check gain error, noise and offset at virtual ground",
        gaps=[dict(field="assembly",consequence="No confirmed assembly process",
            resolve="Check exact PW reel for JLCPCB standard then Global Sourcing and consignment")])
    def source(tag,authority,url,rev,where,keys,verdict):
        return dict(id="field-991-"+tag,authority=authority,url=url,revision=rev,locator=where,
            date="2026-12-27",conditions=" · ".join(k+"="+fields[k] for k in keys.split()),verdict=verdict)
    return fields,[
        source("ti","manufacturer","https://www.ti.com/lit/ds/symlink/opa991.pdf","SBOS969F",
            "Table 5-5, §6.7 pp 11–13, PW package option addendum",
            "manufacturer mpn package suffix value_spec tolerance rating","PASS - primary-source confirmed"),
        source("lcsc","supplier","https://www.lcsc.com/product-detail/C2873620.html","Listing 2026-12-27",
            "Brand, model, PW package and LCSC number","manufacturer mpn package supplier order_code",
            "CONFIRMED - distributor identity only")]


class Local(Voice):
    def part(self,key,block,code,kind,role,terminals,**params):
        if code=="C2057327" and kind=="ic":
            fields,refs=low_power()
            self.plan["local"].append(dict(id=key,reason="Lower local quiescent draw for "+block,
                test="Check "+key+" remainder, slew and stability over cable, temperature and rail corners",
                need=dict(id=key,block=block,kind=kind,role="local quad amplifier",terminals=terminals),
                selection=fields,sources=refs,**params))
        else:
            super().part(key,block,code,kind,role,terminals,**params)
            if code in STABILITY:
                bind_listing(self.plan["local"][-1], code)
