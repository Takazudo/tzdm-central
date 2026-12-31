# Player evidence

Read 2026-12-31 UTC, interface scope only. [Panharmonium, Rossum Electro-Music](https://www.rossum-electro.com/blogs/news/panharmonium-mutating-spectral-resynthesizer) announcement introduction connects measured audio to new oscillators. P248 instead makes a calibrated comparison and P249 switches routes, so a sustained tone can give a static voltage or a single gate. P246 exchanges spectral tracking for time-lag evidence so an expected silent beat can still issue a clock.

[Make Noise, Morphagene](https://www.makenoisemusic.com/modules/morphagene/), basic uses, describes recording and reorganizing splices. P247 retains one strength at each step. P250 retains each onset’s sub-step time. Neither can play recorded words back. No inference on the circuitry or analysis in either product.

For the component chain see [local historical receipts](receipts.json), including the blocked C28 supplier request. Retain explicit identity, assembly and thermal gaps from each choice. Revalidate the suffix and exact package before approving any route.

## Tightest deadline

P248 uses the 120 MHz reference model. At each block the lag worker must retire up to ceil(805000/128) = 6290 scalar operations. Across both 63-tap symmetric filters a quartet of input frames needs 2 × (31 pair sums + 32 products + 31 accumulation adds) = 188 operations. Another 36 per quartet covers phase, stores and boundary handling. The earlier 100-operation frame allowance gave 43,560 cycles against 40,960. With symmetry and four-frame scheduling, 12,000 + 4 × (6,290 + 16 × 56) = 40,744 cycles. Only 216 cycles (1.8 µs) remain beyond the stated reserves. Four cycles per operation is an unmeasured hypothesis. Reject the schedule if a search including every normalization, SRAM conflict, ISR, decimation, clipping and new-control latch misses the block. Stop and clear lock on an overrun. The 63-tap filter adds 31 raw frames of group delay and needs 62 prior samples. Prime its history before accepting a period. No change of part is qualified.
