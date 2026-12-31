"""Measured layouts with option-specific patch order, live grip and slot centre."""
from importlib import import_module
from prototype.C50.studies import STUDIES
adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")

TASKS = {
 246: [
  "kRANGE",
  42,
  1,
  "Hold the rate window while changing confidence."
 ],
 247: [
  "kFORGET",
  66,
  0,
  "Balance decay and learning without brushing the clock lead."
 ],
 248: [
  "kSPAN",
  54,
  1,
  "Vary smoothing while keeping the span reference visible."
 ],
 249: [
  "kHYST",
  74,
  0,
  "Trim hysteresis while moving the flux boundary."
 ],
 250: [
  "kDIV",
  82,
  1,
  "Hold division steady as the groove tightens."
 ]
}
TAPS = {
 "oCONF": "iIN iARM kLOW sTRUST kRANGE iRST",
 "oLAP": "iCLK iREC iCLR kDIV kLOOP",
 "oLOCK": "iIN iREF kTHR iHOLD"
}

# Bring the live grip closer to the thumb while keeping the setup grip clear.
LIVE_HEIGHT = {
 "P246-A": 42,
 "P246-B": 25,
 "P246-Core": 42,
 "P247-A": 42,
 "P247-B": 25,
 "P247-Core": 42,
 "P248-A": 42,
 "P248-Core": 42,
 "P249-Core": 42
}

# HP, fader height, order of jacks in the left bank.
CHOICES = {
 "P246-Core": [
  8,
  43,
  "0123"
 ],
 "P246-A": [
  8,
  43,
  "012345"
 ],
 "P246-B": [
  8,
  43,
  "0123"
 ],
 "P247-Core": [
  8,
  67,
  "0123"
 ],
 "P247-A": [
  8,
  70,
  "012345"
 ],
 "P247-B": [
  8,
  67,
  "0123"
 ],
 "P248-Core": [
  8,
  49,
  "0123"
 ],
 "P248-A": [
  8,
  73,
  "234510"
 ],
 "P248-B": [
  8,
  49,
  "0123"
 ],
 "P249-Core": [
  8,
  55,
  "01234"
 ],
 "P249-A": [
  8,
  49,
  "0123456"
 ],
 "P249-B": [
  8,
  55,
  "01234"
 ],
 "P250-Core": [
  8,
  52,
  "01234"
 ],
 "P250-A": [
  8,
  46,
  "0123456"
 ],
 "P250-B": [
  8,
  52,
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
            allowed = {(247, "oLAP"): "iCLK kSTEPS iCLEAR", (249, "oCONF"): "iIN iSYNC kRATE sEDGE kHYST iRST"}.get((n,out),TAPS.get(out))
            if src[0]=="o" or allowed and src not in allowed.split():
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
