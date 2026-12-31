"""Run inexpensive envelope and text screens before contour rendering."""
from pathlib import Path
import json
from .fronts import adapter, plan


def screen(group):
    for c in json.loads((Path(__file__).parents[1]/group/"records.json").read_text()):
        for play in (False,True):
            hp,points,study=plan(c,play)
            r=adapter.diagnose(c,hp,points,study)
            if r.failures() or r.warnings:
                print(c['key'],play, [(m['check'],m['pair'],m['actual_mm']) for m in r.failures()],r.warnings)


if __name__=="__main__":
    import sys
    screen(sys.argv[1])
