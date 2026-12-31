"""A left cable column or a low patch rail. No scaled copies."""
from importlib import import_module
from prototype.C35.hardware import GATES

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")
# Keep timing or isolated pickups independent of controls outside their branch.
AUX = {
    "oRIM":"iIN iHIT kBASE kTAIL", "oROOT":"iHIT iPITCH kTUNE sBEND kDEC iFORCE",
    "oLAP":"sWALK iRATE", "oSTEP":"iSTRUM kRATE iCLK", "oWRAP":"iSTEP kRATE iRST",
    "oNODE":"iIN iPULSE kSIZE sPATH kWALL iPOS", "oAGE":"iIN iHIT kBASE sWEAR kHEAL iRUST",
    "oBACK":"iHIT iIN kNOTE kSHELL kTAIL", "oFLOW":"iGATE kROOT sAIR kREED iAIRCV",
    "oHIT":"iDROP kBOUNCE", "oSLIP":"iRUB sSPEED kGRIP iRATE",
    "oHELD":"iHIT iIN iFREE kNOTE sCATCH kTIME iLATCH",
}


def layout(c, play, hp):
    ids = [p["id"] for p in c["controls"]]
    ports = [x for x in ids if x[0]=="i"]+[x for x in ids if x[0]=="o"]
    keys = [x for x in ids if x[0] in "kt"]
    slide, = [x for x in ids if x[0]=="s"]
    w = widths.WIDTHS[hp]
    points,offsets = [],[]

    def put(ref,x,y,group):
        points.append(dict(control=ref,x=round(x,3),y=round(y,3),rotation=0,group=group))

    for i,ref in enumerate(ports):
        t=i/(len(ports)-1)
        if play or hp==6:
            put(ref,5.2+(w-10.4)*t,108 if hp>6 or i==1 else 104,"Patch rail")
        else:
            put(ref,5.45,19+90*t,"Cable column")
            if i:
                # TILT has narrow stems. The nominal 6.6 mm shift hit the SLOPE slot.
                shift=5.7 if ref=="iTILT" else 3.4+len(ref[1:])*.8
                offsets.append(dict(control=ref,dx=shift,dy=-6.55))
    if play:
        put(slide,w-6,53,"Moving hand")
        # Separate setup from the partner of the live fader.
        for j,ref in enumerate(keys):
            x,y=[(9.5,20),(w-23,74),(9.5,50),(w-23,34),(9.5,82)][j]
            put(ref,x,y,"Tuning" if not j else "Response")
    else:
        put(slide,6 if hp==6 else w-24.05,50 if hp==6 else 57,"Thumb")
        for j,ref in enumerate(keys):
            y=(19,49,78)[j] if hp==6 else 19+84*j/(len(keys)-1)
            put(ref,20.9 if hp==6 else w-9.3,y,"Finger column")
    pairs = [[slide,keys[0]],[slide,keys[-1]]]
    signal=[]
    for out in (x for x in ports if x[0]=="o"):
        for ref in ids:
            if ref[0]=="o" or out in AUX and ref not in AUX[out].split():
                continue
            direct = ref[0]=="t" or ref[0]=="i" and ref[1:] in GATES
            if not direct or ref=="iHIT" and c["key"] in ("P173-Core","P173-B"):
                signal.append([ref,"path","clock","path",out])
            if direct:
                signal.append([ref,"clock","path",out])
    return hp, points, dict(signal=signal,pairs=pairs,offsets=offsets,faders=adapter.tracks(points))


def plan(c,play):
    ports=sum(x["id"][0] in "io" for x in c["controls"])
    hands=len(c["controls"])-ports-1
    start=max(9,2*ports+1) if play else (6 if ports<=3 and hands<=3 else 8)
    if play:
        start=max(start,plan(c,False)[0]+1)
    for hp in range(start,17):
        h,p,s=layout(c,play,hp)
        d=adapter.diagnose(c,h,p,s)
        if not d.failures() and not d.warnings:
            return h,p,s
    raise ValueError((c["key"],play,d.failures(),d.warnings))
