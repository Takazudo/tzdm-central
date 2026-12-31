"""Try the narrow cable spine against a two-handed arc above the lower rail."""
from importlib import import_module
from prototype.C41.front import event_input

adapter = import_module("prototype.panel-tools.adapter")
widths = import_module("prototype.panel-tools.widths")


def actions(c):
    n = int(c["key"][1:4])
    ids = [e["id"] for e in c["controls"]]
    ports = [x for p in "io" for x in ids if x.startswith(p)]
    main = next(x for x in ids if x[0]=="s")
    dials = [x for x in ids if x[0] in "kbt" and x!="kMIX"] + ["kMIX"]
    influences = {
        "oLAP": "iIN iCLK kTIME kFB iSTEP kCOUNT iRST",
        "oMASK": "iIN iKEY sWIDTH iSHIFT",
        "oEND": "iIN iTHROW sLIFE iLIFECV kTIME iPUNCH iCLK kLEN iRST",
        "oWET": "iIN iGRAB kTIME sPULL kFB iRATE",
        "oTAP": "iIN iCLK kSPAN kFB iRESET",
    }
    influences.update({
        "oUP":"iIN iRATE bSHIFT kFB",
        "oWRAP":"iCLK kRATE sSTEP iHOME",
        "oTOP":"iIN iRATE kSPLIT sHIGH iXCV",
        "oDIFF":"iIN iSYNC kRATE sDRIFT kSIZE iPUSH",
        "oTURN":"iCLK kRATE sDWELL kBEND iHOLD",
        "oBACK":"iIN iGATE kNEAR kFAR sOPEN iOPENV",
        "oLATE":"iIN iCLK kSIZE sEXIT kDEC iEXITV",
        "oMONO":"iIN iHEIGHT kSIZE sROOF kABS iSWAY",
        "oCUE":"iIN iARM kWAIT sRISE iRST",
        "oWALL":"iIN iSIDE sPOROS iPOR",
    })
    if n==219:
        influences["oDIFF"]="iIN iFOLD kGAIN sDEPTH iDEPCV"
    influences.update({
        "oPRE":"iIN kGAIN",
        "oGRIT":"iIN iKEY kSPLIT sASH kSAG iASHCV",
        "oENV":"iIN iWORN kDRIVE sWEAR kHEAL iHEALV",
        "oRAIL":"iIN iAUX kDRIVE sSAG kREL iSAGCV",
    })
    influences.update({
        "oOPEN":"iKEY kTHR sGAP kFADE iRST",
        "oDIP":"iSC kCENTER sPINCH kREL iFREQ",
        "oQUIET":"iIN iTRIG kFLOOR kHOLD",
        "oPHASE":"iIN iAUX sLOCK",
        "oFIRE":"iIN iSYNC kLOOK kTHR iDUR",
    })
    influences.update({
        "oSTILL":"iBRAKE kDOWN kUP sSTOP iTIME",
        "oBAND":"iIN iTHROW kLO kHI sSEND iMID",
        "oGATE":"iTAKE kDELAY iRET",
        "oSEND":"iIN",
    })
    if n==229:
        influences["oLAP"]="iSTEP kCOUNT iRST"
    if n==226:
        influences["oEND"]="iCLK kLEN iRST"
    signal = []
    for out in (x for x in ids if x[0]=="o"):
        for ref in ids:
            if ref[0]=="o" or out in influences and ref not in influences[out].split():
                continue
            route = ["clock","path"] if ref[0]=="t" or ref[0]=="i" and event_input(n,ref[1:]) else ["path","clock","path"]
            signal.append([ref,*route,out])
    pairs = [[main,dials[0]],[main,dials[1]],[main,"kMIX"]]
    if len(dials)==2:
        pairs.pop()
    for ref in dials[2:-1]:
        pairs.append([ref,main])
    return ports, main, dials, signal, pairs


def plan(c, play):
    ports, main, dials, signal, pairs = actions(c)
    points, offsets = [], []
    n = int(c["key"][1:4])
    if not play and 211<=n<=230:
        ports[0],ports[1]=ports[1],ports[0]
        if len(ports)>=5:
            ports[2:]=ports[3:]+ports[2:3]
    if not play and c["key"]=="P230-A":
        ports[0],ports[2]=ports[2],ports[0]
    if not play and n in {206,208,210}:
        ports[0],ports[1]=ports[1],ports[0]
        if len(ports)==6:
            ports[2:5]=ports[3:5]+ports[2:3]

    hp = max(10,len(ports)*2+1) if play else 8
    w = widths.WIDTHS[hp]
    def put(ref,x,y,group):
        points.append(dict(control=ref,x=round(x,3),y=round(y,3),rotation=0,group=group))
    for j,ref in enumerate(ports):
        u = j/(len(ports)-1)
        if play:
            put(ref,5.3+u*(w-10.6),108,"Patch rail")
        else:
            put(ref,5.45,19+90*u,"Cable column")
            if j:
                offsets.append(dict(control=ref,dx=3.15+len(ref[1:])*.83,dy=-6.55))
    if not play and c["key"] in ("P204-A","P205-A","P207-A"):
        points[0]["control"],points[2]["control"] = points[2]["control"],points[0]["control"]
        offsets[1].update(control="iIN",dx=5)
    pos = int(c["key"][1:4]) % 5
    if play:
        put(main,w/2,45+pos*4,"Gesture")
        spots = [(9.3,21),(w-9.3,24),(9.3,76),(w-9.3,77)]
        if len(dials)==2:
            spots=[spots[0],spots[-1]]
        if len(dials)==5:
            spots.insert(2,(9.3,48))
        for ref, (x,y) in zip(dials,spots,strict=False):
            if ref=="kMIX" and len(dials)==3:
                x=w-9.3
            put(ref,x,y,"Blend" if ref=="kMIX" else "Shape")
    else:
        put(main,16.25, 34 if 211<=n<=230 else (35 if n != 210 else 40) if n in {206,208,210} else (87 if pos==0 else 33 if pos==4 or n==207 else 86) if c["key"].endswith("-A") else [87,43,78,51,62][pos],"Gesture")
        levels = {2:[20,96],3:[20,57,96],4:[19,47,76,102],5:[19,40,61,82,103]}
        for ref,y in zip(dials,levels[len(dials)],strict=True):
            put(ref,31,y,"Blend" if ref=="kMIX" else "Shape")
    return hp,points,dict(signal=signal,pairs=pairs,offsets=offsets,faders=adapter.tracks(points))
