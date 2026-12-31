"""Two grip sequences, repeated in the same locations for related options."""
from importlib import import_module
from prototype.C47.studies import STUDIES
adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")

# Principal concurrent pairing, compact thumb position and play-hand side.
TASKS = {
    231: ("kBASE", 49, False, "Keep the lowest persistent line under one finger while opening ranks."),
    232: ("kSMOOTH", 70, True, "Lengthen the vowel transition while the other hand changes the blend."),
    233: ("kCOLOR", 55, False, "Match brightness to the length of the next classified grain."),
    234: ("kRANGE", 46, True, "Move the search floor and support threshold together during a dropout."),
    235: ("kDET", 68, False, "Spread the chord as the census lengthens without brushing CAST."),
}

TAPS = {
    "oCOUNT":"iIN iPICK sKEEP iHOLD",
    "oCONF":"iIN",
    "oFLAT":"iIN iHOLD",
    "oLOCK":"iIN iGATE kRANGE sVOTE iHOLD",
    "oFULL":"iIN sAGE iCLEAR",
}


def plan(c, play, trial=None):
    n = int(c["key"][1:4])
    principal, height, right, task = TASKS[n]
    spec = STUDIES[n]
    ids = [x["id"] for x in c["controls"]]
    ports = [x for x in ids if x[0]=="i"]+[x for x in ids if x[0]=="o"]
    stroke = next(x for x in ids if x[0]=="s")
    grip = [principal]+[x for x in ids if x[0] in "kt" and x!=principal]
    signal = []
    for out in (x for x in ids if x[0]=="o"):
        for src in ids:
            if src[0]=="o" or out in TAPS and src not in TAPS[out].split():
                continue
            route = [] if src[0]=="t" or src[1:] in spec.events and src[0]=="i" else ["path"]
            signal.append([src,*route,"clock","path",out])
    hp = trial or (max(10,2*len(ports)+1) if play else 9 if c["key"] in ("P234-A","P235-A") else 8)
    w = widths.WIDTHS[hp]
    points, offsets = [], []

    def put(ref,x,y,g):
        points.append(dict(control=ref,x=round(x,3),y=round(y,3),rotation=0,group=g))

    if play:
        for j,ref in enumerate(ports):
            put(ref,5.6+(w-11.2)*j/(len(ports)-1),107,"Patch rail")
        put(stroke,w/2,{231:43,232:54,233:52,234:46,235:60}[n],"Long stroke")
        for j,ref in enumerate(grip):
            x = w-9.2 if (j%2==0)==right else 9.2
            put(ref,x, (32,60,78,26,55)[j], "Live pair" if not j else "Setup and variation")
    else:
        if c["key"] in ("P235-Core","P235-B","P232-B","P234-Core","P234-B"):
            ports[0],ports[1] = ports[1],ports[0]
        if c["key"]=="P231-A":
            ports[0],ports[2] = ports[2],ports[0]
        height = {
            231:(49,77,49),232:(78,79,34),233:(55,34,55),
            234:(37,40,37),235:(34,86,36)
        }[n][("Core","A","B").index(c["key"].split("-")[1])]
        for j,ref in enumerate(ports):
            y = 19+90*j/(len(ports)-1)
            if c["key"] in ("P235-Core","P235-B","P232-B","P234-Core","P234-B"):
                y = (19,42,80,109)[j]
            if c["key"]=="P234-A":
                y = (19,35,49,68,89,109)[j]
            put(ref,5.45,y,"Patch column")
            if j:
                offsets.append(dict(control=ref,dx=2.23+adapter.art.text_width(ref[1:],2.4)/2,dy=-6.55))
        put(stroke,20.2 if hp==9 else 16.25,height,"Thumb")
        for j,ref in enumerate(grip):
            put(ref,w-9.25,{2:[32,88],3:[24,60,96],4:[21,47,73,99],5:[19,39,60,81,102]}[len(grip)][j],
                "Live pair" if not j else "Setup and variation")
    return hp, points, dict(signal=signal,pairs=[[stroke,principal]],offsets=offsets,faders=adapter.tracks(points))
