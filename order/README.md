# Order files

`make.py` turns a committed module board into the files that a maker asks for. **It orders nothing**, and it does not say that a design is ready: read the [holds](https://tzdm.zudolab.dev/docs/verification/holds/) first.

```sh
/usr/bin/python3 order/make.py ../tzdm-p-mult/hardware/tzdm-p-mult-1u --code WQP518MA=C53058333 --marking silkscreen=1 --marking laser=1 --out <new folder>
```

| Output | For |
| --- | --- |
| `pcb/*-gerber.zip` | Board: copper, mask, print, outline and drills, as committed in the module |
| `pcb/*-bom-jlcpcb.csv`, `pcb/*-cpl-jlcpcb.csv` | JLCPCB assembly: parts and placement |
| `panel/*-panel-<marking>-qty<n>.zip` | One order of the panel maker. The same three files lie beside it in a folder of the same name |
| `*.step` | Metal of the panel at its real thickness, front up |
| `*.dxf` | Front view in mm: `OUTLINE`, `HOLES`, and the borders of the marked areas on `PRINT_WHITE` (silkscreen) or `LASER_MARK` (laser) |
| `*.pdf` | One page with the marking and quantity at the top, the look, the sizes and the order text |
| `SHA256SUMS` | Hashes, and the commit of the module |

It stops when the module has uncommitted files, when a part has no order code, when the parts list and the placement file differ, when the STEP file has another size or other holes than the panel, or when the DXF file prints another area. Two runs give the same bytes.

`--code` gives the JLCPCB code of a part that has no adopted code in its module. It goes only into the order file.

`--marking` says how the artwork gets on the metal: `silkscreen` (the default) or `laser`, with the quantity after `=`. Each one gets its own zip.

Tried on tzdm-p-mult and tzdm-ab. tzdm-osc, tzdm-sh and tzdm-ao name their files differently and need a small change here first. mix4 and scopes stop, correctly, because some of their parts have no order code.

Needs KiCad 10.0.9, `ezdxf==1.4.5`, `matplotlib==3.11.2` and the packages in [panels/README.md](../panels/README.md).

## Settings of a board order

| Setting | Value |
| --- | --- |
| Colour of the solder mask | **Black**, for every module. Print: white. [Rule](https://tzdm.zudolab.dev/docs/architecture/rules/#hardware) |
| Finish | HASL, lead-free |
| Thickness, layers | From the `.gbrjob` file of the module |
| Assembly | Economic, one side, when all parts are on one side |
| Placement | Look at every part in the preview. Rotations are KiCad's |
