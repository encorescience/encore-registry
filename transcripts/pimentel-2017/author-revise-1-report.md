The round-1 revision of `pimentel-2017-01` is done. `python tools/entry.py all entries/pimentel-2017` passes with 0 errors in about 14 minutes. A repeat run gave the same results apart from timings. Of the 33 claims, 13 are reproduced, 7 partially reproduced and 13 not reproduced. Nothing is committed, and the claims file is unchanged.

## Outcomes that changed

| Claim | Before | Now | Verifier |
|---|---|---|---|
| `bidmc-comparators-mae-64s` | partially | **not reproduced** | same as now |
| `capnobase-proposed-posthoc-32s` | not | **partially reproduced** | did not ask for this change |
| `capnobase-larger-window-trend` | reproduced | **not reproduced** | would give partially |

The two CapnoBase changes come from no longer padding Shelley's spectrum. The paper says its window sizes needed no zero padding. Both outcomes depend on open details, so round 2 should look at them:
- **Post-hoc test:** with Shelley padded, it goes back to not reproduced.
- **Window trend:** 16 of 30 readings give not reproduced, 9 partially and 5 reproduced.

**Disagreement kept:** `bidmc-karlen-retention` stays reproduced (36.4% and 35.8%, against 35 and 34 in the paper). The verifier's "partially" came from my faulty unpadded variant. My outcome holds only if windows without a valid reference count as not kept; the other two denominators fall outside the tolerance.

## Corrected
- **Unpadded Fourier transform:** my first version could not find a peak at the lowest rate in range. This is fixed, and unpadded is now the main reading for Karlen and Shelley.
- **`qppg` beat detector:** I fixed errors in rounding and start-up in my port.
- **Shelley's padding:** I had said it could not change a result, which was wrong. It is now a stated assumption with variants.
- **Assumptions:** five more claims are marked as resting on assumptions.

## Added
- **Combined readings:** the notebook now runs up to 2,880 combinations of the open details. For the BIDMC 32 s "no difference" claim, 252 of them would reproduce the paper, so that outcome depends on how Nilsson's method is automated.
- **Other outputs:** there are now tests with one value per subject, and the readings I had left out.
- **Records:** I added finding 12, on Fourier details the paper does not give, and the round-1 `verifications` block. `questions/pimentel-2017.yaml` holds one question on how the claims file treats padding.

## Not done, or limited
- **Sources not checked again:** the supplement, references 18, 19 and 34, and Figures 2 to 4.
- **Detector comparison is outside the notebook:** I ran the original MATLAB detectors in Octave on 80 windows. `qppg` (80 of 80) and `wabp` (56 of 56) match exactly. The delineator matches on 79 of 80 windows for peaks and 75 of 80 for troughs. The mismatches are in flat stretches of signal, so I left it as it is.
- **Number check:** a script compared the numbers in the text with the outputs. I scanned what it could not match and saw no evident error, but did not trace each one.
