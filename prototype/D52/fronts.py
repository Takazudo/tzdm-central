"""Measured layouts with option-specific patch order, live grip and slot centre."""
from importlib import import_module
from prototype.C52.studies import STUDIES
adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")

TASKS = {
 256: [
  "kTAPER",
  44,
  1,
  "Blend the kernels without changing the capture taper."
 ],
 257: [
  "kORDER",
  62,
  0,
  "Keep the model order readable while opening breath."
 ],
 258: [
  "kSPAN",
  77,
  1,
  "Hold the age limit while aligning the tiles."
 ],
 259: [
  "kSIZE",
  53,
  0,
  "Adjust the similarity cutoff beside the dictionary size."
 ],
 260: [
  "kSMOOTH",
  69,
  1,
  "Fade a captured difference while changing the pole time."
 ]
}
TAPS = {
 "oREADY": "iTAKE iHOLD kSPAN",
 "oERR": "iIN iHOLD kORDER",
 "oWRAP": "iRST kSPAN kRATE sTILE",
 "oID": "iIN iREC iNOTE iCLR kSIZE sMATCH",
 "oCV": "iA iB iTAKE iHOLD kSPAN kFLOOR"
}

# Bring the live grip closer to the thumb while keeping the setup grip clear.
LIVE_HEIGHT = {
 "P256-A": 53,
 "P256-B": 27,
 "P256-Core": 53,
 "P257-A": 53,
 "P259-A": 53,
 "P259-B": 27,
 "P259-Core": 53,
 "P260-A": 53
}

# HP, fader height, order of jacks in the left bank.
CHOICES = {
 "P256-Core": [
  8,
  43,
  "0123"
 ],
 "P256-A": [
  8,
  88,
  "524301"
 ],
 "P256-B": [
  8,
  43,
  "0123"
 ],
 "P257-Core": [
  8,
  79,
  "012"
 ],
 "P257-A": [
  8,
  79,
  "01234"
 ],
 "P257-B": [
  8,
  64,
  "0123"
 ],
 "P258-Core": [
  8,
  82,
  "012"
 ],
 "P258-A": [
  8,
  76,
  "01234"
 ],
 "P258-B": [
  8,
  79,
  "012"
 ],
 "P259-Core": [
  8,
  49,
  "0123"
 ],
 "P259-A": [
  8,
  70,
  "012345"
 ],
 "P259-B": [
  8,
  49,
  "0123"
 ],
 "P260-Core": [
  8,
  82,
  "01234"
 ],
 "P260-A": [
  8,
  79,
  "0123456"
 ],
 "P260-B": [
  8,
  79,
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
            allowed = "iTAKE iNEXT kLEN" if (n,out)==(256,"oREADY") else TAPS.get(out)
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
