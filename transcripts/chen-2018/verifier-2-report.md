**Verifier report, round 2: Chen et al. 2018 (eLife 7:e34789) on EBRAINS R6ZZ-400 v1**

The claims file lists 39 claims and the attempt record gives 39 outcomes: 11 reproduced, 5 partially reproduced, 6 not reproduced and 17 blocked (data_missing).

### 1. Outcomes

- **Agreed, no assumption at issue.** I agree with these as stated and checked against the cells:
  - **Blocked (17):** all 17. OSF LFP printed in cell 19.
  - **Counts:** ca1-cell-counts (cell 24), dmec-cell-counts (cell 27) and speed-cell-counts (cell 30) are not reproduced.
  - **Place cells:** fig3c, fig3d and fig3e are reproduced (cells 38, 41 and 44, seeds in cell 97).
  - **Head-direction and speed:** fig5 and figs4-1e are reproduced (cells 83 and 85); figs5-1d (cell 88) and figs7-1 (cell 94) are not reproduced.
- **Agreed, resting on an assumption (`assumed: true`), stated and reasonable:**
  - **speed-60-vs-90-vr:** reproduced on reading (b) only; both unit readings pass (cell 33).
  - **fig3f:** partially reproduced. The test holds only under the area reading, with factor 1.69 (cell 47).
  - **place-expansion-60-vs-90:** not reproduced under the size units and proportion (p < 0.001, cell 50). See point 2 for a sentence in its notes.
  - **figs4-1ab:** partially reproduced, 5 of 6 tests (cell 53).
  - **fig4e** (cell 63) and **grid-expansion** (cells 66 and 68): reproduced under the size units. The evidence cell (cell 68) now supports that reading.
  - **fig4gh** (cell 74) and **figs4-1cd** (cell 77): reproduced on the stored grid classification. Cell 80 shows that fig4gh fails on own-gridness cells; this is stated.
  - **fig7-rate-speed:** partially reproduced, 1 of 4 classes differs (cell 91). Under the raw units 2 classes differ, so `assumed` is right.
- **fig4-grid-rates-gridness-similar:** I now agree with reproduced (assumed).
  - Cell 5 shows the stored gridness is the score the authors classified with.
  - Cell 80 shows that claims-file reading (a) used throughout gives rate p = 0.062 and gridness p = 0.062. Both are ≥ 0.05, but on 36 cells.
  - It holds under a named reading, so this assumption is reasonable.
- **figs3-1-directionality-near-walls:** I now accept partially reproduced. The claim has two parts and the away-from-wall part holds under every variant (cell 56). The criterion itself defines no "partial", so this rests on the protocol's general meaning.
- **fig4f-grid-spatial-info-lower-vr:** I still disagree, and the disagreement is recorded.
  - The criterion has one condition, "p < 0.001 with R higher", and defines no partial. The result is p = 0.0017 (cell 71).
  - I would rate it not reproduced.
- **An assumption not flagged:** fig4f does not carry `assumed`, although it also rests on the stored grid classification. Own-gridness cells give p = 0.033 and 0.0059 (cell 80); the outcome would not improve either way.

### 2. Sentences the outputs do not support

- **Cell 20 (markdown) is stale.** It says "Own grid-cell shuffles were not run … beyond the notebook limit" and "own gridness values are used for the comparisons". Cell 27 prints own-shuffle counts for five seeds, and the grid comparisons use stored gridness and the stored classification (cells 58 and 60).
- **Cell 51**, "the contiguous field and the raw VR units also give p <= 0.001": the size-units contiguous proportion gives p = 0.0015 (cell 50). The attempt record's notes give 0.0015 correctly.
- **place-expansion notes** (and the round-1 response), "under area the outcome would not change":
  - True only for all bins (p = 0.0096).
  - With the contiguous field as area, p = 0.289 (cell 50, row 3). The test of absence passes there, with factors 1.92 (60 cm, outside tolerance) and 1.43 (90 cm, within).
  - The outcome would still not be reproduced, but the sentence overstates.
- **figs5-1d** (cell 89 and the notes), "Reading b gives the same": the outcome is the same, but the numbers are not.
  - Under reading (b) only 2 mice (1015 and 1060) stay within 45°.
  - The best matching misses by 7.4, 1.7 and 64.5° (cell 88), not 21, 12 and 78°.
- **README, "It takes about 27 minutes"**: cell 102 prints 2264 s, about 38 minutes.
- **README and Summary (cell 103), own-gridness classification "shown as a variant for every grid claim"**: cell 80 covers the fig4 claims and figs4-1cd. It does not cover the grid class of fig7-rate-speed (cell 91) or the grid part of figs7-1 (cell 94).
- **Everything else holds.** All other "**Result:**" sentences, the rest of the Summary, the README table and the other notes match the printed outputs.
- **My round-1 reasons** are stated faithfully in my own words, though the "(Problem n)" parts are condensed. One reason I wrote was wrong: for figs5-1d I said "No mouse keeps its cells within 45°", but cell 88 shows 1015, 1060 and 1061 do. The outcome is unaffected.

### 3. Round-1 points

**Resolved:**
- **2 (stored grid classification):** the cell 5 crosstab gives `isspatial` = stored value > threshold, with the threshold at the 99.0th percentile of the stored shuffles. Own shuffles now run for five seeds (cell 27), and cell 80 is the variant.
- **4 (VR units):** cell 68 now weighs the evidence.
- **5 (mouse 864):** cells 15 and 16 now flag it, with variants.
  - Cell 15's occupancy grid shows hard edges at about 52 units, which favours a different scale over avoidance.
  - Rescaling 864 gives a grid ratio near the other mice's.
- **6 (region reading b puts dmEC cells in 9 mice):** stated in cells 27 and 28.
- **7 (own gridness against stored):** handled as a stated assumption, which I accept (point 1).
- **9 (walls):** the walls-at-extremes variant is added (cell 56).
- **10 (boxcar and clipping):** cells 10 and 11 show a 21-sample boxcar, speed equal to displacement, and no clipped spikes.
- **Section C items:** the stored classification, own grid counts, mouse 864's occupancy, the OSF LFP (cell 19), field size split by VR size with the ratio distribution, and the reading-b region set for place cells (cell 99) are all now printed.

**Remaining, bearing on a conclusion:**
- **Problem 1:** the cell sets do not match the paper's (183, 70 and 25 against 154, 61 and 12). This cannot be fixed from the data. It is stated, but fig3c, fig4f and fig5 rest on it.
- **Problem 3:** the claims file's "proportion of the environment" is ambiguous for the 90 cm VR. It decides fig3f, place-expansion and figs4-1ab. It is referred to a reader. Separately, the place-expansion sentence about area needs correcting (point 2).
- **fig4f rating:** this disagreement remains (point 1).

**Not bearing on a conclusion:** problem 8 (unsmoothed polar plots) was not addressed. The 0.2 recompute window for later grid-shuffle seeds lets thresholds move by up to 0.18 (cell 27); the counts are far from tolerance anyway. The stale cell 20 text and the README run time are wording fixes.

### 4. Critical findings

No finding in the attempt record's `findings` is rated `critical`. Of the 12 findings, 5 are major, 3 are minor and 4 are questions for the authors with no severity. None describes data that are wrong without anything in the files showing it.

- **Finding 7 (`finding-osf-duplicate`)** comes closest: the same session is deposited twice, in two archives. Cell 19 shows identical spike counts per tetrode and identical positions. It is evident on comparison and harms only someone who pools the two deposits, so `minor` is right.
