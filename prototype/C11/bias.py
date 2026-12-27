"""BCM857BS identity from the C04 candidate, used as two independent current sources."""

def bias_source():
    fields=dict(manufacturer="Nexperia",mpn="BCM857BS,115",suffix=",115",package="SOT363-3 (SC-88, TSSOP6)",
        value_spec="Matched PNP pair",tolerance="2 mV ΔVBE at −2 mA and −5 V only",
        rating="−45 V VCEO, −100 mA per transistor",supplier="JLCPCB",order_code="C105887",
        assembly="unresolved",rationale="Provide a floating bias current to the timing OTA",
        gaps=[dict(field="collector transfer",consequence="The 2 mA match limit does not bound collector loss at 2 µA",
                   resolve="Measure collector versus servo emitter current at 2–310 µA and 10–16 V over temperature"),
              dict(field="assembly",consequence="Pair cannot be released",resolve="Verify standard JLCPCB process first, then Global Sourcing or consignment")])
    identity=" · ".join(k+"="+fields[k] for k in "manufacturer mpn package suffix value_spec tolerance rating".split())
    sources=[dict(id="pnp-ordering",authority="manufacturer",url="https://www.nexperia.com/chemical-content/BCM857BS.html",
        revision="Live ordering table read 2026-12-27",date="2026-12-27",locator="BCM857BS,115 row, 12NC 934058729115",
        conditions=identity+" · 934058729115 maps the ,115 suffix to SOT363-3 (SC-88). Electrical limits from companion data sheet",
        verdict="PASS - primary-source confirmed"),
        dict(id="pnp",authority="manufacturer",url="https://assets.nexperia.com/documents/data-sheet/BCM857BS.pdf",
        revision="12 August 2026",date="2026-12-27",locator="Tables 1–3, quick reference, pinning and package",
        conditions=identity+" · E/B/C 1/2/6 and 4/5/3. TSSOP6 is SOT363-3. Match at −2 mA, −5 V, 25 °C only. Suffix from 12NC table",
        verdict="PASS - primary-source confirmed"),
        dict(id="order-pnp",authority="supplier",url="https://jlcpcb.com/partdetail/C105887",
        revision="Owner capture 2026-12-23",date="2026-12-23",locator="rec-bcm857bs-115, src-bcm857bs-115-jlcpcb, model and brand",
        conditions=" · ".join(k+"="+fields[k] for k in "manufacturer mpn package supplier order_code".split())+" · Supplier TSSOP-6 corresponds to Nexperia table 3 TSSOP6",
        verdict="CONFIRMED - distributor identity only")]
    return fields, sources
