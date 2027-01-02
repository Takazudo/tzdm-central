"""Measured layouts with option-specific patch order, live grip and slot centre."""
from importlib import import_module
from prototype.C51.studies import STUDIES
adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")

TASKS = {
 251: [
  "kRULE",
  39,
  0,
  "Move the active boundary without nudging the rule number."
 ],
 252: [
  "kTEMP",
  58,
  1,
  "Adjust memory while flattening the transition weights."
 ],
 253: [
  "kSCALE",
  71,
  0,
  "Change tolerance and dead band with separate grips."
 ],
 254: [
  "kRATE",
  48,
  1,
  "Push coupling while keeping the clock rate within reach."
 ],
 255: [
  "kCURVE",
  86,
  0,
  "Blend the curve without disturbing the timing stroke."
 ]
}
TAPS = {
 "oEDGE": "iSEED iCLK iRST kLENGTH kRULE sGROW",
 "oSEEN": "iIN iCLK iLEARN iRESET kBINS sMEM kTEMP",
 "oCODE": "iCV iCLK iRST iREC kSCALE kGAP kSIZE",
 "oCV": "iTAP iRST kRATE sLINK kDRAG kSPREAD iPULL kSPLIT",
 "oEND": "iCLK iRST kLEN"
}

# Bring the live grip closer to the thumb while keeping the setup grip clear.
LIVE_HEIGHT = {
 "P251-A": 48,
 "P252-A": 48,
 "P252-B": 26,
 "P252-Core": 48,
 "P253-A": 48,
 "P253-Core": 48
}

# HP, fader height, order of jacks in the left bank.
CHOICES = {
 "P251-Core": [
  8,
  40,
  "0123"
 ],
 "P251-A": [
  8,
  40,
  "012345"
 ],
 "P251-B": [
  8,
  40,
  "0123"
 ],
 "P252-Core": [
  8,
  49,
  "0123"
 ],
 "P252-A": [
  8,
  70,
  "245103"
 ],
 "P252-B": [
  8,
  49,
  "0123"
 ],
 "P253-Core": [
  8,
  55,
  "01234"
 ],
 "P253-A": [
  8,
  49,
  "0123456"
 ],
 "P253-B": [
  8,
  55,
  "01234"
 ],
 "P254-Core": [
  8,
  49,
  "01234"
 ],
 "P254-A": [
  8,
  49,
  "0123456"
 ],
 "P254-B": [
  8,
  49,
  "01234"
 ],
 "P255-Core": [
  8,
  85,
  "01234"
 ],
 "P255-A": [
  8,
  79,
  "0123456"
 ],
 "P255-B": [
  8,
  85,
  "01234"
 ]
}


def plan(c, play, trial=None):
    key=c["key"]
    n=int(key[1:4])
    principal,height,right,_ = TASKS[n]
    spec=STUDIES[n]
    ids=[x["id"] for x in c["controls"]]
    ports=[x for x in ids if x[0]=="i"]+[x for x in ids if x[0]=="o"]
    stroke=next(x for x in ids if x[0]=="s")
    grip=[principal]+[x for x in ids if x[0] in "kt" and x!=principal]
    signal=[]
    for out in (x for x in ids if x[0]=="o"):
        for src in ids:
            if src[0]=="o" or out in TAPS and (out!="oCV" or n==254) and src not in TAPS[out].split():
                continue
            route=[] if src[0]=="t" or src[0]=="i" and src[1:] in spec.events else ["path"]
            signal.append([src,*route,"clock","path",out])
    points,offsets=[],[]

    def put(ref,x,y,g):
        points.append(dict(control=ref,x=round(x,3),y=round(y,3),rotation=0,group=g))

    if play:
        hp=max(10,2*len(ports)+1)
        w=widths.WIDTHS[hp]
        for j,ref in enumerate(ports):
            put(ref,5.55+(w-11.1)*j/(len(ports)-1),107,"Patch rail")
        put(stroke,w/2,40+height%20,"Long stroke")
        for j,ref in enumerate(grip):
            x=w-9.2 if (j%2==0)==right else 9.2
            put(ref,x,(27+height%9,59,78,24,55)[j],"Live pair" if not j else "Setup and variation")
    else:
        hp,centre,order=trial or CHOICES[key]
        w=widths.WIDTHS[hp]
        for j,i in enumerate(order):
            ref=ports[int(i)]
            put(ref,5.45,19+90*j/(len(ports)-1),"Patch column")
            if j:
                offsets.append(dict(control=ref,dx=2.23+adapter.art.text_width(ref[1:],2.4)/2,dy=-6.55))
        put(stroke,{8:16.25,9:20.4,10:24.5}[hp],centre,"Thumb")
        for j,ref in enumerate(grip):
            y={2:[32,88],3:[24,60,96],4:[21,47,73,99],5:[19,39,60,81,102]}[len(grip)][j]
            if not j:
                y=LIVE_HEIGHT.get(key,y)
            put(ref,w-9.25,y,"Live pair" if not j else "Setup and variation")
    return hp,points,dict(signal=signal,pairs=[[stroke,principal]],offsets=offsets,faders=adapter.tracks(points))
