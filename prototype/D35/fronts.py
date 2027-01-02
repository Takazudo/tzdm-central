"""A left cable column or a low patch rail. No scaled copies."""
from importlib import import_module
from prototype.C35.hardware import GATES
from .gestures import hands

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

    focus,side,level,spread,_=hands(c["key"])
    partner,=[k for k in keys if k[1:]==focus]
    anchor=keys[0]
    spare=[k for k in keys if k not in (partner,anchor)]
    # The performer can choose a low or high thumb rest. Keep the live
    # response inside that reach, never a register-derived offset.
    rail=play or hp==6
    # Isolate the main return from four source leads. Lift that jack on the
    # Play rail. Give it extra cable clearance on the one-handed front.
    solo=sum(x.startswith("i") for x in ports)==4 and ports.count("oOUT")==1
    for i,ref in enumerate(ports):
        t=i/(len(ports)-1)
        if rail:
            y=108 if hp>6 or i==1 else 104
            put(ref,5.2+(w-10.4)*t,100 if solo and ref=="oOUT" else y,"Patch rail")
        else:
            y=19+18*i if solo and ref!="oOUT" else 19+90*t
            put(ref,w-5.45 if side else 5.45,y,"Cable column")
            if i:
                shift=5.7 if ref in ("iTILT","iFREE") else 3.4+len(ref[1:])*.8
                offsets.append(dict(control=ref,dx=-shift if side else shift,dy=-6.55))
    if play:
        # Open the pinch into a triangle. Alternate the response and setup
        # positions vertically across a diagonal so the hands can pass.
        def hand(x):
            return w-x if side else x
        put(slide,hand(w-6),(64,51,38)[level],"Moving hand")
        put(anchor,hand(9.5),20,"Reference")
        pos=[[(w-23,36),(9.5,53),(w-23,70),(9.5,86)],
             [(w-23,52),(9.5,82),(9.5,42),(w-23,73)],
             [(w-23,75),(9.5,45),(w-23,34),(9.5,61)]][spread]
        # Five physical controls require wider alternate-row spacing.
        if len(keys)==5:
            pos=[[(w-23,37),(9.5,53),(w-23,69),(9.5,85)],
                 [(w-23,53),(9.5,38.5),(9.5,77),(w-23,84)],
                 [(w-23,82),(9.5,45),(w-23,32),(9.5,64)]][spread]
        for ref,(x,y) in zip([partner,*spare],pos):
            put(ref,hand(x),y,"Under hand" if ref==partner else "Setup")
    else:
        # Pinch with the live partner closest to the resting thumb. Reserve
        # the top stop for tuning and put the cable bank outside the pinch.
        x=6 if rail else w-24.05
        y=((36,51,66) if rail else (37,59,81))[level]
        put(slide,w-x if side else x,y,"Thumb")
        finger=20.9 if rail else w-9.3
        if side:
            finger=w-finger
        slots={
            2:[19,((45,61,78) if rail else (48,75,102))[spread]],
            3:[19,((39,49,60) if rail else (41,61,81))[spread],81 if rail else 103],
            4:([19,40,61,103],[19,46,75,103],[19,61,82,103])[spread],
            5:([19,38,57,76,95],[19,40,61,82,103],[27,46,65,84,103])[spread]
        }[len(keys)]
        put(anchor,finger,slots.pop(0),"Reference")
        live=min(slots,key=lambda yy:abs(yy-y))
        slots.remove(live)
        put(partner,finger,live,"Under hand")
        for ref,yy in zip(spare,slots,strict=True):
            put(ref,finger,yy,"Setup")
    pairs = [[slide,anchor],[slide,partner]]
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
