"""Measured layouts with option-specific patch order, live grip and slot centre."""
from importlib import import_module
from prototype.C49.studies import STUDIES
adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")

TASKS = {
 241: [
  "kGLIDE",
  45,
  0,
  "Move BRAID and GLIDE together without bumping SPREAD."
 ],
 242: [
  "kECC",
  73,
  1,
  "Pinch ECC as the SHAPE fader reaches the tight bend."
 ],
 243: [
  "kRATE",
  51,
  0,
  "Reduce RATE while raising the number of partials."
 ],
 244: [
  "kLAG",
  65,
  1,
  "Listen across equal weights while extending loop time."
 ],
 245: [
  "kRATIO",
  56,
  0,
  "Increase depth while moving the inner multiple one step."
 ]
}
TAPS = {
 "oLAP": "iSYNC iVOCT kFREQ",
 "oCARRY": "iSEED iCLK kRATE sBITS",
 "oERROR": "iA iB kROOT sLOCK kRATIO kLAG iRST",
 "oMOD": "iVOCT kROOT kRATIO"
}

# HP, fader height, order of jacks in the left bank.
CHOICES = {
 "P241-Core": [
  8,
  46,
  "012"
 ],
 "P241-A": [
  8,
  34,
  "01234"
 ],
 "P241-B": [
  8,
  46,
  "012"
 ],
 "P242-Core": [
  8,
  73,
  "0123"
 ],
 "P242-A": [
  8,
  73,
  "012345"
 ],
 "P242-B": [
  8,
  73,
  "0123"
 ],
 "P243-Core": [
  8,
  34,
  "012"
 ],
 "P243-A": [
  8,
  55,
  "01234"
 ],
 "P243-B": [
  8,
  34,
  "012"
 ],
 "P244-Core": [
  8,
  64,
  "012"
 ],
 "P244-A": [
  8,
  64,
  "01234"
 ],
 "P244-B": [
  8,
  64,
  "012"
 ],
 "P245-Core": [
  8,
  34,
  "012"
 ],
 "P245-A": [
  8,
  55,
  "01234"
 ],
 "P245-B": [
  8,
  34,
  "012"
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
            if src[0]=="o" or out in TAPS and src not in TAPS[out].split():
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
            put(ref,w-9.25,y,"Live pair" if not j else "Setup and variation")
    return hp,points,dict(signal=signal,pairs=[[stroke,principal]],offsets=offsets,faders=adapter.tracks(points))
