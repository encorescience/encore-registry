**Verifier report, round 2: Yang & Xiao (2026) on DANDI:000020**

The claims file has 21 claims, and the attempt record gives 21 outcomes: 14 reproduced, 5 partially reproduced and 2 not reproduced. Seven of them are marked `assumed: true` (fig1d, fig2a, fig2e, fig3d, fig5a, fig5b, fig5d).

### 1. Outcomes

| Claim | Record | Agree? | Assumption stated and reasonable? |
|---|---|---|---|
| fig1c | partial | Yes. Cell 9 gives ramp 3272 and brief 2166, both within tolerance. Long pulse is out in all three readings run (3276, 1878, 1957). | n/a |
| fig1d | reproduced, assumed | Yes. In cell 12 the 9, 9 and 11 largest lines match, and 8 lines are shared. | Yes. The 3.35–3.5% share rule is stated as an assumption and fitted after the fact. The outcome also rests on the all-families sweep set, which is a reading the claims file names. |
| fig2a | not reproduced, assumed | Yes, under the adopted sweep set (cell 18: 22.4 / 20.1 / 70.1%; 0 of 16 all-family readings). Under the claims file's "under a reading" rule, X4PS alone would pass (16 of 16). The record says this openly. | Stated. Using one sweep set for every long-pulse claim answers my round-1 point B3, and I accept it. See 3 for what still weakens it. |
| fig2b, fig2c | reproduced | Yes (cells 21 and 24). Neither depends on the sweep set. | n/a |
| fig2d | not reproduced | Yes (cell 27: at most 5 of 8 on PC1 and 6 of 8 on PC2). | n/a |
| fig2e | partial, assumed | Yes under the adopted sweep set. Cell 30: Pvalb is highest, Sncg lowest and Vip second lowest. | The sweep-set assumption is stated and reasonable. The spike-detection assumption does not matter here: with all families, Vip is lowest in 0 of 32 readings under either detection. |
| fig3a | partial | **Now agree.** In round 1 I gave not reproduced. Reading (b) meets 2 of 3 values (cell 34), and that is the same standard I accepted for fig1c. | n/a |
| fig3b, fig3e, fig4a, fig4b, fig4c, fig4e, fig4f, disc | reproduced | Yes (cells 37, 43, 46, 49, 52, 55, 58, 61). | n/a |
| fig3d | partial, assumed | Yes (cell 40). | Yes. Using the kept-line cells is what reproduces the fig1c ramp count. |
| fig5a | reproduced, assumed | Yes. Cell 64 gives r = 0.950 (p = 0.0001), within 0.883 ± 0.088. The criterion tests r only; "Vip low" holds only as second lowest, and the record notes this. | The sweep-set assumption is stated. The detection assumption does not matter here: with all families, 5 of 8 dV/dt readings and 6 of 8 0 mV readings match. |
| fig5b | reproduced, assumed | Yes, by the claims file's rule. The main reading gives r = 0.949, above the tolerance. The criterion is met only with PC1 and PC2 and the features without command bins (6 of 8 readings; cell 67). That reading is a different long-pulse feature set from the one fig5a, 5c and 5d use. The record says so. | Stated. |
| fig5c | partial | Yes. Cell 70: all medians are positive, and 7 of 36 are within tolerance. | n/a |
| fig5d | reproduced, assumed | Yes. Cell 74: p ≤ 0.037 for all six pairs; null medians −0.048 to 0.012. Under the X4PS variant it fails for long against brief gain. | Stated. |

### 2. Sentences the outputs do not support

- **README:** "It takes about 18 minutes, 13 of them streaming the files". Cell 2 prints "streamed in 10.7 min", and its own comment says about 12.
- **Summary (cell 77):** "every sweep is identical". Cell 14 compares only sweep 13 sample by sample, plus the baselines of 11 sweeps. Cell 5 compares summary signatures. The finding's own wording is accurate; this sentence overstates it.
- **Record, fig2e notes:** "Vip is lowest … in 6 of 16 with X4PS_SupraThresh alone". Cell 30 shows 6 of 32 X4PS readings, which is 6 of the 16 with 0 mV detection. Cell 32 words this correctly.
- **Record, finding 4 (protocol versions):**
  - "1837 files with C1LSFINEST, C1RP25PR1S and subthreshold_171". In cell 4, C1LSFINEST is in 1803 files and subthreshold_171 in 1599; only C1RP25PR1S is in 1837.
  - "C1RP25PR1S runs at 25 pA/s to 800 pA over 32 s, X7Ramp stops after a few spikes". No output shows this. Cell 4 prints only the pooled ramp slope (median 25 pA/s) and ramp maxima (13 to 4096 pA).
- **Record, fig3a notes:** "X7Ramp (stops after a few spikes)" and "C1RP25PR1S (runs to 800 pA)". Neither is shown, for the same reason.
- **Record, fig2e and fig5a deviations:** both outcomes are said to rest on dV/dt detection "as assumptions". Under the adopted sweep set, the outcomes are the same with 0 mV detection (cells 30 and 64).
- **Cell 15:** "Three things in the paper point to…" is followed by a list of four.

Every other sentence I checked in the Result cells, the Summary, the README and the record's notes matches the printed outputs.

**Round-1 reasons in the record:** they restate my round-1 reasons faithfully and in substance my own words, with the agrees/disagrees flags correct (fig2e, fig3a and fig5d were disagreements). One gap: my round-1 point on cell-set overlap (the "limited overlap" of Methods 5) is not recorded; the response mentions only the overlap table that was added.

### 3. Round-1 points

**Resolved:**
- **B1, in its stated form.** One sweep set (all long families) now serves every long-pulse claim, and the X4PS + C1LSCOARSE reading has been run.
- **B2.** The all-cells variant is now labelled as this attempt's own and decides no outcome; fig3d is partial.
- **B3, for the sweep set.**
- **B4.** A voltage bound was added; 18 such sweeps had passed QC before. The QC-passed range is −148.5 to 97.9 mV. In the main reading the PC2 means hold without the outlier cells (Pvalb 2.24 → 2.06).
- **B5.** The fast-response window was run at +1, +2 and +5 ms, and the outcomes hold.
- **B7.** Now finding 1, and both files are excluded.
- **B9.** p is now (k+1)/(n+1).
- **B6 and B8.** Unchanged; they were stated choices and needed no fix.
- **Outlier and overlap outputs** that I asked for have been added.
- **fig3a disagreement.** Withdrawn (see 1).

**Remaining, bearing on a conclusion:**
1. **The suprathreshold reading leaves out C1LSFINEST.** The C1-era counterpart of X4PS was taken to be C1LSCOARSE, which only 87 files hold. C1LSFINEST, the C1-era long-step family in 1803 files, was never tried as a suprathreshold reading. Cell 8's statement that C1LSCOARSE "steps past rheobase … as X4PS does" is not shown in any output. An X4PS + C1LSFINEST reading could change fig2a, 2d, 2e and 5a–5d.
2. **Mixed protocol versions in the long-pulse set.** The all-families set mixes two versions (cell 9: 1881 X-era and 1395 C1-era kept cells) with different step families. Sncg cells exist only in X-era files (cells 4 and 43). No per-version long-pulse PCA or line ranking on PC2 is shown, though one is shown for the ramp (cell 34). So it is not ruled out that PC2's low end (Sncg) and the fig2a variance come from the protocol version. This bears on fig2a, fig2e and fig5a–5d.
3. **The overlap argument is used selectively.** Cell 9 shows that every brief-pulse cell is in the all-families long set (2595 of 2595), and 2589 are in the ramp set. That contradicts Methods 5, which says the brief set had "limited overlap" with the long-pulse and ramp sets, under every reading. The record cites only the "greatest overlap" sentence in support of the adopted sweep set. The paper's cell sets evidently differ from the notebook's, and the long-pulse count (2270) is still not reached.
4. **Figure-read lists still unconfirmed by me.** The PDF still cannot be rendered here, so I cannot confirm the Figure 2D lists or the Figure 2E scale that the record now cites as having been checked against the PDF.

### 4. Critical findings

The record has one finding rated `critical`: **finding 1**, one recording deposited twice. Cell 14 (`finding-duplicate-recording`) shows what the finding states:
- sweep 13 is identical in all 1,204,000 samples (max |difference| 0.0);
- both files have the start time 2018-03-28T17:17:30.137Z;
- the subject and session IDs differ (673135516 / 680897463 against 673135474 / 680563483);
- the genotypes differ (Ndnf-IRES2-dgCre;Slc32a1-IRES2-FlpO against Vip-IRES-Cre);
- the baselines of all 11 sweeps read are the same.

Cell 5 supports "no other pair": the only non-zero shared signatures are in these two files. That check uses summary statistics, not sample-by-sample comparison. The finding gives no `versions` or `fixed_in`.

`critical` is the right rating. This is one recording deposited as two cells, under two subjects and two driver labels, and nothing in the files marks it. An analysis by driver line counts the cell twice, once under a wrong label.
