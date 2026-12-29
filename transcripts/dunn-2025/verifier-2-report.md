**Round 2 verifier report, dunn-2025-02**

Counts from the claims file and the attempt record: 30 claims and 30 outcomes. There are 16 reproduced, 4 partially reproduced, 9 not reproduced and 1 blocked. The Summary and README tables match the record. Cell numbers are those of the current notebook. I did not re-run the notebook. I did run `sine_fit` on synthetic data.

## 1. Outcomes

**I agree with 29 of 30.**

| Claim | View | Reason |
|---|---|---|
| fig2f-headswing-complex | **Disagree: not_reproduced** | The criterion has no partial branch. Its only expected quantity, 6 ± 1 classes, fails with 3 in every reading (cell 37). The record applies partial branches strictly for fig4jk, but not here. |
| fig3ef-awa-shifts-rev-timing | Agree, partially reproduced (I withdraw my round-1 "reproduced") | The one passing D (0.317) has 252 trials, outside the expected 213 ± 21.3 (cell 52). This criterion has no partial branch either, so the record should say the outcome is a judgement. |
| fig5cg-stimulation-terminates-rev | Agree, reproduced by the letter, weak | All four D values and p-values pass with the code's list and timing (cell 97). The criterion's reading without the list fails. |
| fig5i-termination-loading | Agree, reproduced on assumptions | r 0.508, p 0.002 (cell 109). See below. |
| fig4bc-fwd-rev-amplitude-frequency | Agree, partially reproduced | One correlation passes per reading (cell 79). |
| fig4d, fig4jk, fig6c | Agree, not reproduced | All three now match my round-1 outcomes (cells 82, 89, 121). |
| fig1b-directed-turns | Agree, blocked | No freely crawling recordings are deposited. |
| The other 21 | Agree | The printed outputs meet, or fail, the criteria as stated. |

**Assumptions (`assumed: true`)**
- **fig5l (manual turn labels):** stated and reasonable, because the stored FC121 directions are unusable (cell 10).
  - The conclusion gives p 0.020 for listed RIA stimulations with stored states. It omits p 0.028 for every RIA stimulation in a REV (cell 104).
- **fig5i (size of the standardized loading):** stated and well supported. It equals the deposited loadings (r 1.00, AVA 0.159 in both).
- **fig5i (at least 20 trials):** stated, but weaker.
  - It gives 34 classes against the expected 23 ± 2.3, and the record does not say this quantity misses.
  - A 40-trial minimum satisfies both quantities (24 classes, r 0.558).
  - The paper's own neurons give 0.60, above tolerance, which is stated.

**Claims file against the paper**
- **fig5k:** the file quotes only the Results. The Figure 5K legend says "The **rise constant** of the REV command state correlates with the reversal duration". This supports fitting from REV onset, and neither the file nor the notebook mentions it.
- **fig2f:** the criterion fixes "correlation magnitude" as |mean r| without marking it as a choice. The mean of |r| is also plausible.
- **Headswing projection:** the Methods also allow filtering neurons by normalized covariance to SMDV (0.3 to 0.5) "in some cases". The file does not list this as a reading. It resembles the third projection that was not run for Figure 5M.
- I found no other misreading.

## 2. Sentences checked

Every number I checked in the conclusions and notes matches the outputs, apart from the points below. The notes repeat the conclusions word for word, some with an added seed sentence.

**Not supported, or overstated**
1. **Cell 119 and the fig5k notes:** "Fits to the plateau alone, where the projection ramps or decays slowly".
   - Median tau is 3.7 s and 3.2 s from the high state, and 4.6 s for dF/F from 5 s later (cell 118). Those are as fast as the onset fits. Only one of the four variants is slow (555.9 s).
   - Tau exceeds the REV's duration in 14 to 61% of these fits, and sits at a bound that scales with duration in 5 to 19%. The text gives this caution only for the growing exponential.
   - "The paper may have fitted the slow part" also runs against the legend's "rise constant".
2. **fig5k response:** "none singles out the 167". Cell 118 prints 180 REVs over 30 s, inside the claims file's 167 ± 16.7. No correlation is printed for that subset.
3. **Cell 59 and the fig3h notes:** "The null log-likelihood … equals the paper's, so the trials and turns are the same". That value depends only on the counts (36 dorsal of 132), so it does not show that the trials are the same.
   - The text also omits a close match. The box-smoothed, integrated Methods projection gives log-likelihood -74.55 and p 0.018, both equal to the paper's, with beta -1.013 against -0.724 (cell 58).
4. **Cell 53 and the fig3ef notes:** "The shift is present". This is shown for curated trials. With all trials and every onset against the AWA control, D is 0.062 (p 0.055), with 0.15 against 0.16 within 5 s (cell 52). The conclusion does not say so.
5. **Cell 99 and the fig5cg notes:** SMDD and nrV differ "without more early ends". For nrV there are half as many early ends, 0.10 against 0.21 (cell 98). That is the opposite of the claim and should be stated.
6. **Cell 87 and the fig4fgh notes:** the rotation test "cannot show that phase is kept". This holds for its p-value. But the paper's r of 0.52 exceeds the random-pairing 95th percentile of 0.48 at n 57 (cell 86). Finding 9 gives both numbers without drawing this out.
7. **Link deviation:** "Pixels were compared at 40 samples per neuron, two neurons in four recordings and one neuron in each of the 95". The code uses fewer time points for the 95-recording check (cell 1: `n_times` 12, or 4 for half-brain). With the chunk size implied by cell 8, that is about 24 samples, or 8 time points for half-brain files.
8. **Cell 67 and the fig3j notes:** "all within tolerance" includes set 5 minus set 2, which has no tolerance.
9. **README:** "AVA is higher in reversal than in forward states" holds in 91 of 92 recordings (cell 4).

**Omissions**
- **Cell 116 (fig5m):** with halts labelled by timing, SMDV is at chance (0.49), while the headswing projection rises to 0.85 (cell 115).
- **Cell 64 (fig3i):** AVA is given as 0.004 (p 0.193). The four other seeds give 0.011 to 0.016, all p ≤ 0.010 (cell 63).
- **Cell 81 (fig4bc):** "Amplitude thus correlates in every setting" holds only with the trial filters. Without them the table settings give r 0.038 and 0.066 (cell 79).
- **Cell 83 (fig4d):** without smoothing, the unfiltered correlation is still significant (r 0.123, p 0.012; cell 82).
- **figs1 notes:** the 1279 turns are not compared with the paper's 945 ± 94.5, although the worm counts nearly match (85 against 84).

**My round-1 reasons** are stated faithfully, slightly condensed, with two gaps:
- B12 (undeclared detrending) is cited in the fig2h response, but its text appears nowhere.
- The second half of B13 (table settings asserted without showing how they were recovered) is not recorded, though it was fixed.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 frozen frequency | Resolved: 0% of fits stay at 0.18 (cell 76). A local-optimum problem remains, see below. |
| B2 standardized PCA | Resolved (cell 109) |
| B3 frame-rate rounding | Resolved (cell 97). Rounding and the 1 s rule are only tested together. |
| B4 mean of \|r\| | Resolved as a variant: 4 and 5 classes (cell 37). The outcome is still disputed. |
| B5 weak fig3ef reading | Resolved |
| B6 halts after REV end | Resolved, except the nrV wording |
| B7 fig5k readings | Partly resolved. Plateau fits were added but are described wrongly. |
| B8 +0.5 in the plotted histogram | Resolved (cell 121) |
| B9, B10, B11 | Resolved; stated in the conclusions |
| B12, B13 | Resolved in the analysis (cell 75 shows the recovered settings) |
| Section C checks | Fit agreement, empty curation columns, SMDD rounding, fig5i loadings, fig2f count and the 95-recording pixel check are all done. The projection scale behind the 0.05 prominence cannot be settled. |

**What remains that bears on a conclusion**
1. The fig2f outcome.
2. **Sine fits from the paper's start values often stop short of the best fit.**
   - In my noisy synthetic test (80 cases, one window length), their cost was over 5% above the best-start fit in 42 cases (table 1215), 36 (criterion) and 18 (table 0131).
   - Against the deposited fits, only 30% and 45% of the table 1215 frequencies agree within 1% (cell 77).
   - The Figure 4 outcomes therefore depend on the optimizer. The record says so for fig4bc and fig4d.
3. The fig5k plateau description, the missing legend wording and the untested subset of 180 REVs.
4. The fig5cg support for SMDD, nrV and nrD rests on the manual list. This is stated, apart from the nrV reversal.
5. The fig5i class count, 34 against 23 ± 2.3.

## 4. Critical findings

One finding is rated `critical`: **number 2** (`metadata_error`, z axis holds time). It names cell 8 (`finding-z-axis-holds-time`), which is the right cell.

**Shown by cell 8**
- Time points × 12 equal the Zenodo volumes in 27 of 27 half-brain files. The other 68 files match directly.
- The six files printed have 250 or 375 time points at 3.125 Hz, so 80 or 120 s against 960 or 1440 s.
- Median r is 0.998 with z read as time and 0.159 as labelled.

**Not fully shown**
- "Brightness at one neuron's position in each of the 27 follows the deposited dF/F" is too strong. The lowest r is 0.348, and reading z as time is better in only 25 of 27. The finding should give both numbers.
- The 0.159 rests on very few time points per file (about 8, by the code).
- The cell prints array shapes, not the file's own axis label.

**Rating:** I agree with `critical`. By the printed metadata the files look valid, and an analysis that takes them as given gets wrong planes and a time base 12 times too short. The case for `major` is that 80 to 120 s recordings look implausible beside the paper's 16 to 24 minutes, and the fix is a simple reshape once known.

The finding gives no `versions` or `fixed_in`, so there is nothing to check there.
