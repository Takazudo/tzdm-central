"""Local additions to the reviewed quantity-one ledger."""
from prototype.C07.parts import Voice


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
