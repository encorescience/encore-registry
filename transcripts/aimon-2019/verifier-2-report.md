**Verifier report, round 2: aimon-2019-01 (CRCNS fly-1)**

The counts come from the claims file and the attempt record: 27 claims, 27 outcomes. Of these, 4 are reproduced (2 resting on assumptions), 1 is blocked as too large, 14 are blocked for insufficient metadata, 7 are blocked for missing data and 1 is blocked as other.

## 1. Outcomes

**I agree with these outcomes:**
- **s2-psf-resolution, reproduced:** cell 28.
- **walk-global-r2, reproduced:** cells 33 and 35. Reading (a) gives 0.379 at zero shift and 0.434 at each fly's best shift.
- **All 14 metadata_insufficient blocks:** cells 14, 15, 17 and 21. The GOL8 archive and the AvROI file are now shown to add nothing.
- **All 7 data_missing blocks:** cells 12 and 25. fig6b is now data_missing.
- **s27, blocked (other).**
- **s28 kept as metadata_insufficient:** the stated reason is acceptable.

**fig5-turning-components-r, reproduced, `assumed: true`: I agree.**
- The assumption is stated. The shapes come from the colours the paper's code gives in index order: Python 2 integer division, in checkpoint copies whose file names do not match the fly they load. That is weak evidence about shape.
- The outcome does not depend on it, though. Every selection lands inside both wide tolerances:
  - the pooled 0.85-rule readings: 0.567–0.629 (cell 40);
  - reading (a): 0.622 / 0.610;
  - reading (b): 0.622 / 0.649 (cell 42).
- One discrepancy: the recorded `measured` values (0.633, 0.649) are taken over "all labelled" components. That set is neither criterion reading, because it includes components that only the code's 0.8 rule takes. Reading (a) or (b) should be reported instead.

**fig5-v-precedes-lag, reproduced, `assumed: true`: I agree only with reservations.**
- Both assumptions are stated: the shape labels and the sample interval (0.01 s for GSB4, 1/98 s for GSB7). The sample interval is reasonable (cells 8 and 23).
- The result depends entirely on the label assumption. In both GCaMP6f pairs the "V" is simply the lower-index component of the code's colour order. If the labels were swapped, the V component would lag in every pair.
- The evidence is thin:
  - there are 2 of the paper's 6 pairs, with lags of 100 and 51 ms and SEM 24.5 ms;
  - the cross-correlation peaks are flat, with 10–18 samples within 1% of the maximum (cell 47);
  - the 57–79 ms window is the paper's SEM, applied to a mean of only 2 pairs.
- I would rate this partially_reproduced. If reproduced is kept, it should go with the explicit "2 of 6 pairs, labels by code colour order" qualifier that the README already gives.

**methods-photobleaching, blocked (too_large): I do not fully agree.**
- The record's own notes say that development runs of the whole set "took 20 and 49 minutes", inside the 60-minute limit. The only failed run, the 3600 s timeout, appears in no printed output.
- The kept run read 32 GB in 3.0 min, at 179 MB/s (photobleaching.ipynb cell 5). At that rate the 197 GB GCaMP6 half would take about 18 minutes.
- The 20x GCaMP6 reading (about 71 GB) is one of the claims file's readings and was not tried.
- So "too large" is not shown. ArcLight passes only under reading a_1s (11.7%; cell 7), so the outcome is open.

## 2. Sentences the outputs do not support

- **Attempt record, finding 8:** "Six claims are blocked for this." The record has 7 data_missing outcomes (norpa, cha, s18, th-walk, thddc, fig6b, s26), and the README says "seven".
- **fig2c notes and finding 4:** "background volume (34 to 37 layers)". Cell 14 prints only two flies, with 35 (GSB2) and 34 (AOL1) layers; 36–37 are never shown.
- **Main notebook, cell 15:** "preprocessed volumes and component maps have 9 to 11" layers. Cell 5 shows GOL1 with 12, and the record itself says 9 to 12.
- **methods-photobleaching notes and photobleaching.ipynb cell 0:**
  - "A run of the whole … timed out at 3600 s" is not shown in any output.
  - "development runs … took 20 and 49 minutes" contradicts the too_large conclusion, as set out in section 1.
- **README:** "It takes about fifteen minutes". Cell 51 prints 9.6 min.
- **Finding 14:** "frames of zero intensity … for at least its first second". Photobleaching.ipynb cell 6 shows 2 zero frames in the first second. The first-second mean is −0.012 and no frame in that second is lit, so the substance holds but "zero" applies to only 2 frames.
- **fig5-turning-components-r:** the use of the "all labelled" values as `measured` is the discrepancy noted in section 1.

Everything else checks against the outputs, in:
- the "**Result:" cells: 29, 37, 45 and 49, and photobleaching cell 8;
- the Summary (cell 52);
- the other notes, the other findings and the README table.

My round-1 reasons are restated faithfully and in my own terms in `verifications.results`. For fig5-v-precedes-lag it records my round-1 outcome as blocked (other), which is correct.

## 3. Round-1 points

**Resolved:**
- **4:** the GOL8 tar and the AvROI file are now listed (cell 17).
- **5:** the all-voxel R² is removed and the voxel fraction is printed.
- **6:** fig6b is now data_missing; s28 is kept with an acceptable reason.
- **7:** a best-shift reading is added and the GSB7 offset is stated.
- **8:** the variant now runs four thresholds.
- **C, sampling rate:** the interpolation is now explained from the Methods and Interpolate2vid.m and logged as finding 6. It is still not shown from the files.

**Partly resolved, still bearing on conclusions:**
- **1 and 2, shapes and lag:**
  - GCaMP6f pairs are now tested and the shape split covers 4 flies.
  - The shapes are still not judged from the maps. For fig5-v-precedes-lag the outcome hinges on that and rests on N = 2 (GSB5 is unlabelled).
- **3, photobleaching:**
  - The ArcLight half is measured.
  - The GCaMP6 half and the 20x reading are unrun, and the evidence for too_large is contradicted, as above.

## 4. Critical findings

No finding in the attempt record is rated `critical`.

Finding 1 (descriptor's column order, cell 10) is the nearest to critical: a signal filed under the wrong label. I keep it at major because:
- the evidence is only co-occurrence;
- the order cannot be told in GSB1;
- the correlations are mixed, for example corr(1,3) = −0.34 in GSB7.

If the authors confirm it, it would meet the critical definition.
