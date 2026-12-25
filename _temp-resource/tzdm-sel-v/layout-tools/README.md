# Placer and router used for tzdm-vcf-3u

Not product code. These scripts placed and routed the 149 parts of tzdm-vcf-3u, including the slider version, on two layers of the same 40.0 x 109.8 mm board. Paths, nets, fixed parts and limits are those of tzdm-vcf: `/work/` stands for the folder with the checkouts, `/tmp/w/vcf` for a scratch folder with the compiled programs.

1. `gen_l.py` writes the input for `sa.cpp`, a placer by simulated annealing. `chk.py` checks the result, `draw.py` shows it. Labels on the rear are movable parts too, otherwise no room is left for them.
2. `drive.py` runs `r.cpp`, a grid router with rip-up. `nearp.py` and `qual.py` list the length and the neighbours of sensitive nets.
3. `ground.py` adds stitching vias, `isl.py` finds isolated ground pieces, `tolay.py` writes parts, tracks and vias into `cad/layout.py`, `drc.py` runs KiCad's rules.
4. `silk.py` and `lab.py` find places for labels.

Build: `g++ -O3 -march=native -std=c++17 -o r r.cpp`, the same for `sa`. Results differ from run to run, so start several.
