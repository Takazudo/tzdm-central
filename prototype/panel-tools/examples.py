"""Synthetic layout exercises using real functional IDs and the shared fixture.
Do not publish as proposed designs or use these artificial circuits for wiring.
"""
from prototype.shared.contract import catalog
from prototype.shared.fixtures import fixture
from .adapter import tracks


def example(key="P061-Core", play=False):
    c, d = fixture(catalog()[1][key])
    controls = c["controls"]
    for ctl in controls:
        ctl["label"] = ctl["id"][1:]
        if ctl["id"].startswith("t"):
            ctl["states"] = ["ON", "OFF"]
    c["supplemental"][0]["label"] = "LED"
    bank = key[:4]
    version = key.split("-")[1]
    parts = []

    def place(control, x, y, group, angle=0):
        parts.append(dict(control=control, x=x, y=y, rotation=angle, group=group))

    jacks = [v["id"] for v in controls if v["id"][0] in "io"]
    if bank == "P061":
        hp = 16 if play else 10
        for i, name in enumerate(("sPLAY", "sDECAY")):
            place(name, [29, 53][i] if play else 22+19*i, 42, "stroke", 180*i)
        place("kSENSE", 68 if play else 22, 32 if play else 80, "response")
        place("bBIAS", 68 if play else 41, 56 if play else 80, "response")
        if version == "B":
            place("kDWELL", 68 if play else 41, 80 if play else 104, "response")
        signal = [["sPLAY", "oPOS"], ["sPLAY", "kSENSE", "oUP"], ["sDECAY", "oDOWN"]]
        pairs = [["sPLAY", "kSENSE"]]
    elif bank == "P001":
        hp = 19 if play else 18
        for i in range(4):
            x = 25+(20 if play else 18.5)*i
            place(f"sLV{i+1}", x, 73 if play else 41, "step", 180*(i%2))
            place(f"kLEN{i+1}", x, 29 if play else 79, "length")
            if version == "A":
                place(f"tTIE{i+1}", x, 107 if play else 103, "tie")
        if version == "B":
            place("tONCE", 48, 107, "transport")
        pairs = [["sLV2", "kLEN2"]]
        signal = [["iCLK", "kLEN1", "oENTER"], ["sLV1", "oCV"]]
    elif bank == "P106":
        hp = 25 if play else 21
        for i in range(6):
            x = 25+(18 if play else 14)*i
            place(f"sR{i+1}", x, 42, "rank", 180*(i%2))
            for kind, y in (("iIN", 86), ("oG", 106)):
                name = kind+str(i+1)
                place(name, x, 192-y if play else y, "lane")
                jacks.remove(name)
        signal = [["iIN1", "oBUS"], ["iCLK", "sR1", "oG1"]]
        pairs = [["sR1", "sR6"]]
    else:
        assert bank == "P130"
        hp = 30 if play else 26
        for i in range(8):
            step = 16 if play else 14
            x = 25+step*i
            place(f"sV{i+1}", x, 68 if play else 41, "note", 180*(i%2))
            if i < 7:
                place(f"tCUT{i+1}", x+step/2, 25 if play else 82, "boundary")
        if version == "B":
            place("tREV", 51, 108, "transport")
        signal = [["iCLK", "tCUT1", "oLAST"], ["sV1", "oCV"]]
        pairs = [["sV4", "tCUT4"]]
    for i, name in enumerate(jacks):
        y = (31 if bank == "P106" else 20)+15*i
        place(name, 9, 90 if name == "iCLEAR" else y, "patch")
    if bank == "P106":
        place("extra-status", 9, 16, "status")
    else:
        place("extra-status", 25 if bank != "P001" else 35, 109, "status")
    return c, d, hp, parts, dict(signal=signal, pairs=pairs, offsets=[], faders=tracks(parts))
