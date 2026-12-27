"""Independent circuit dimensions, physical obligations and interface checks."""
from collections import Counter
from prototype.shared.contract import require

def verify(row):
    n=int(row["key"][1:4])
    a,b=row["key"].endswith("-A"),row["key"].endswith("-B")
    pop=row["population"]
    ids={i:l["order_code"] for l in pop["lines"] for i in l["instances"]}
    need={i["id"]:i for i in pop["needs"]}
    used=Counter()
    for ic in pop["channels"]:
        used[ids[ic["instance"]]]+=len(ic["used"])
        for cap in ic["bypass"]:
            require(need[cap]["kind"]=="passive","missing bypass")
    lanes,signals,gates,events,products,switches,ops={
        101:(5,0,8,1+a,0,6+a,0),
        102:(6,7,2,1,1+a,15+2*a,3+a),
        103:(5,6,2,1,1+b,12+a,2),
        104:(4,0,6+b,2,0,3+a,1+a),
        105:(6,7,2,0,1,13,3+b)
    }[n]
    outputs={101:2+a,102:2+a,103:2+b,104:3+a,105:2+b}[n]
    wanted={"C2673384":switches,"C650392":products,"C2869777":gates+5*(n in (101,103))+2*(n>=104),
            "C2057327":1+signals+outputs+ops,"C1880990":int(n>=104)+int(n==104 and a),"C39843328":1}
    for code,count in wanted.items():
        require(used[code]==count,f"{code} expected {count} occupied, got {used[code]}")
    counts=Counter(ids.values())
    for code,count in {"C17590043":lanes,"C56407603":signals+gates+outputs,"C4049550":outputs+2*(n>=104),
                       "C2673384":(switches+3)//4,"C541850":len(pop["links"]),
                       "C41417360":len(pop["links"])+1,"C151161":2,"C7501626":1,
                       "C47546":2*gates+(n==105)}.items():
        require(counts[code]==count,f"{code} expected {count} pieces, got {counts[code]}")
    for c in row["controls"]:
        tag=c["id"]
        require(ids[c["instance"]]==dict(i="C56407603",o="C56407603",s="C17590043",t="C908280",k="C5830005")[tag[0]],tag)
        if tag.startswith("s"):
            require(ids[tag+"LED"]=="C106235" and ids["lampDown"+tag[-1]]=="C14675","lamp circuit")
        if tag.startswith(("iWAIT","iLAND")):
            require(ids[tag[1:]+"Pilot"]=="C105578" and ids[tag[1:]+"Pull"]=="C98220","presence bias")
        if tag.startswith("o"):
            require(ids[tag+".limit"]=="C4049550","output protection")
    require(all("GND" in link["signals"] for link in pop["links"]),"return per mate")
