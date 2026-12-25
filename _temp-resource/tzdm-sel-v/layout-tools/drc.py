import sys,collections; sys.dont_write_bytecode=True
C='/work/tzdm-vcf/hardware/tzdm-vcf-3u/cad'; sys.path.insert(0,C)
import build as B
B.build()
f=B.T.drc(B.PCB); c=collections.Counter(' '.join(x.split()[:2]) for x in f); print(c)
sys.path.insert(0,'/work/tzdm-vcf/hardware/tzdm-vcf-3u/test'); import copper
print(copper.check(B.PCB,B.T.spec.nets())[:20])
import pcbnew
b=pcbnew.LoadBoard(str(B.PCB)); A=29.7*109.8
for z in b.Zones():
    l=z.GetFirstLayer(); p=z.GetFilledPolysList(l); print(b.GetLayerName(l),round(p.Area()/1e12/A,3),p.OutlineCount(),[round(p.Outline(i).Area()/1e12,1) for i in range(p.OutlineCount())][:30])
for x in f[:int(sys.argv[1]) if len(sys.argv)>1 else 25]: print(x)
