import pcbnew
b=pcbnew.LoadBoard('/work/tzdm-vcf/hardware/tzdm-vcf-3u/cad/tzdm-vcf-3u.kicad_pcb')
for z in b.Zones():
    p=z.GetFilledPolysList(z.GetFirstLayer())
    if z.GetFirstLayer()==pcbnew.In2_Cu:
        for i in range(p.OutlineCount()):
            x=p.Outline(i).BBox(); print([round(v/1e6-100,2) for v in(x.GetLeft(),x.GetTop(),x.GetRight(),x.GetBottom())])
for f in b.GetFootprints():
    for r,q in(('J6','S'),('J1','S'),('C57','2')):
        if f.GetReference()==r:
            for d in f.Pads():
                if d.GetNumber()==q: print(r,q,round(d.GetPosition().x/1e6-100,2),round(d.GetPosition().y/1e6-100,2),d.GetSize(pcbnew.B_Cu))
b=0
