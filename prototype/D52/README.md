# Reading the sound memory fronts

Start with the [circuit proposals](../C52/README.md). Each option's folder compares its two gestures, physical population, eight drawings and narrower trials. [Image log](review.md) records the desk review. Physical development is on hold. Hands, paper, hardware, bench and listening tests NOT RUN.

Compact groups the occupied tips vertically behind offset labels. See the individual width histories for limiting pairs. Play brings the principal finger to a shoulder of the long stroke, with a horizontal patch bank below both wrists. Test Compact first for width, then try Play when replacing a lead in motion. Each integer trial holds hands and controls at real size. Its failure rejects that arrangement only. Check printed scale against the 50 mm bar at 100%.

The engine, part labels and switch states are locked to parsed C52 records. All tracks face upward toward terminal 3 high. Pin 2 is the wiper and 1 ground. Lamp B positive, E negative and L isolated. All dials are continuous without a centre click. Read switch ends from top to bottom, following each circuit’s listed state order. Verify contact continuity separately.

Run `python3 -B -m prototype.D52.build --check`, `python3 -B -m prototype.D52.test`, then `python3 prototype/shared/check.py --design D52` with the [pinned dependencies](../panel-tools/README.md). The first recomputes all bytes without writing. The second reads polygons, hardware, legends and cable clearance back from every SVG.

## Cross-group review

After the six individual group checks, run `python3 -B -m prototype.D52.audit` from the root. This reads only C47–52 and D47–52. The two record hashes use the parsed contract digest. The last hash covers the concatenated 32-byte SHA-256 values in records order, Compact then Play, cut, bare, plugged and scale print. The uniqueness check uses the metal path alone. The panel tests independently reconstruct and check geometry. Width trial counts cover both ladders. Counts of proposed fitted instances sum alternatives once per circuit, never once per drawing. Hardware, paper, assembly, timing, bench and listening remain unverified.

|Group|Controls|Fitted|IC packages|Used channels|Parked|Mating pairs|Failed narrower trials|
|---|---:|---:|---:|---:|---:|---:|---:|
|[47](../D47/README.md)|116|2724|179|282|183|104|191|
|[48](../D48/README.md)|125|2774|182|286|185|105|195|
|[49](../D49/README.md)|125|2753|178|276|185|105|183|
|[50](../D50/README.md)|131|2802|184|313|170|105|199|
|[51](../D51/README.md)|137|2449|159|291|129|106|199|
|[52](review.md)|122|2763|180|292|175|104|193|
|Total|756|16265|1062|1740|1027|629|1160|

The width rule selects Compact. The dated reviews give individual reasons to try Play as well, especially when swapping leads. Keep the marker and cable mock-ups separate from any claim of comfort.
