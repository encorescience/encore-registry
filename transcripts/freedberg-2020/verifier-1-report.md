**Round 1 verification: Freedberg et al. (2020), ds001849 v1.0.2**

## A. Outcomes

All 16 claims were tested. My count is 5 reproduced, 8 partially reproduced and 3 not reproduced. Outcomes use the test as written (M5, summed p) and the claims file's rule on which combinations count.

| Claim | Outcome | Reason |
|---|---|---|
| fig1-active-amplitude | partially_reproduced | Main reading (a) gives 13.0, 12.4 and 25.9 uV against 13.9, 12.9 and 23.0. M1 and PPC are within 10%; DLPFC is too high. No O4/O5 reading gets all three (cell 14). |
| fig1-sham-lower-amplitude | partially_reproduced | Sham is below active at every site in every reading. The main values, 9.4, 10.7 and 15.9 uV, are all below tolerance (cell 16). All three fit only under the pulse-only ICA reading, which does not decide. |
| fig4-topographies-converge | reproduced | Mean map correlation is 0.06, 0.00 and 0.04 at 20, 40 and 60 ms, 0.87 at 80 ms, and 0.92 to 0.93 at 100 to 200 ms. All readings agree (cell 18). The measure is the claims file's assumption. |
| fig5-repeatability-peaks-early | reproduced | Maxima are at 22, 20 and 19 ms. All 8 O3 to O5 readings and all five seeds agree (cell 20). |
| fig5-repeatability-duration | not_reproduced | As written, M1 and DLPFC keep no cluster and PPC starts at 244 ms; 64 of 64 combinations fail (cell 22). The summed-statistic variant starts at 15 ms at all sites, ending at 334, 289 and 425 ms, which would be partial. |
| fig5-repeatability-drop | reproduced | Reading (a) gives 129, 146 and 135 ms, mean 136.7, and holds in all 8 O3 to O5 readings (cell 24). It rests on the claims file's own search window. |
| fig6-common-epochs | partially_reproduced (very weak) | The main combination has no common epoch. One of 64 has one, at 97 to 138 ms, overlapping 126 to 152 (cell 26). |
| fig6-rise-onsets | partially_reproduced (very weak) | The same single combination gives a first onset of 85.3 ms, within 90 ± 14. There is no second epoch (cell 28). |
| fig6-early-similarity-by-comparison | not_reproduced | Significant ms in the main combination are 12, 0, 0, 0, 17, 0. The two named comparisons are absent, but so are two of the other four (cell 30). All five seeds agree on the outcome. |
| fig6-no-common-early-epoch | partially_reproduced | No time point has all six. The maximum is 1 and the mean 0.44 (or 1.0), against 4 and 2 (cell 32). |
| fig6-first-onset-by-comparison-type | partially_reproduced (weak) | 13 of 64 combinations have active-sham earlier than active-active; none has both means in tolerance. The main combination has no onset for two comparisons (cell 34). |
| fig6-similarity-decay | reproduced (weak) | Means are 264 and 266 ms in 2 of 64 combinations (cell 36). The combination shown passes under only one of five seeds, and its ends run from 205 to 324 ms. |
| fig6-m1-ppc-early-similarity | partially_reproduced (weak) | 8 of 64 combinations have a first cluster overlapping 30 to 54 ms, e.g. 48 to 232. The main combination starts at 69 ms (cell 38). |
| fig6-m1-dlpfc-dissimilar-until-112 | reproduced (weak) | 6 of 64 combinations start at 101 to 108 ms, against a lower limit of 100.8 (cell 40). The main combination keeps no cluster. Its pointwise effect starts at 59 ms, and the summed statistic keeps that cluster. |
| hjorth-does-not-change-results | partially_reproduced | 2 of 4 outcomes match with and without the transform, for both O3 readings (cell 42). |
| early-components-site-specific | not_reproduced | The main combination has no point common to all six, early or late (cell 44). The summed-statistic variant would give reproduced (43 late ms, 0 early). |

**Blocked claims:** the notebook treats none as blocked, and I agree. The archive's API lists 366 files (47.8 GB), including 120 `.set` and 120 `.fdt` files. All 240 of their checksums match those printed in cell 5.

**Chance level:** the paper states none for a selection. The notebook's similarity baselines are about 0, as expected.

## B. Problems

1. **[affects a conclusion] The review by eye was only partly applied (`by_eye`, cell 3).**
   - 44 of its 185 entries (24%) were "not found again", so those components kept their rule label. The prose in cell 4 does not mention this.
   - At the first seed, every combination giving "partial" for fig6-common-epochs, fig6-rise-onsets and fig6-m1-ppc-early-similarity uses this reading. Without it, all three would be not_reproduced.

2. **[affects a conclusion] The summed-p test cannot keep strong clusters (`cluster_test`, M5).**
   - M1 repeatability from 15 to 277 ms has a smallest p of 7e-22 and is dropped. My synthetic strong effect was also dropped by summed p and kept by the summed statistic.
   - The notebook follows the claims file and discloses this. The "not reproduced" results for fig5-repeatability-duration and early-components-site-specific therefore reflect the wording of the Methods, not absent effects.

3. **[affects a conclusion] The claims file's O5 omits a reading the paper supports.**
   - The Methods say round 1 removed "large pulse-related artifacts" and round 2 the small ones left. I checked TESA's example script at the cited commit: only the TMS-muscle rule is on in round 1, and all rules are on in round 2.
   - The main reading instead rejects 1650 of 3466 round-1 components, against 122 by the pulse rule alone.
   - Cell 46 shows that 5 claims change. Sham amplitude, early similarity and no common early epoch become reproduced. The drop and M1-DLPFC become partial.
   - Not letting it decide is defensible, because it was proposed after the sham amplitudes were known. The write-up should say these five outcomes depend on it.
   - It does not uniformly help the paper. With the summed statistic, 30 of 32 combinations then have a point before 80 ms common to all six.

4. **[affects a conclusion] Best-of-64 selection has no allowance for multiplicity (`show`, "any").**
   - The criteria call for it, so the outcomes stand. However, similarity-decay (2 of 64), M1-DLPFC (6), common-epochs (1) and rise-onsets (1) rest on a few combinations.
   - Which combination passes also changes with the seed. These outcomes need the counts beside them.

5. **[does not affect a conclusion] `judge.m1_dlpfc` gives "partial" when there is no cluster at all.** The criterion's partial case presumes a start outside tolerance. This inflates the 45 "partial" combinations and labels the main one partial.

6. **[does not affect a conclusion] `drop` takes its "end of significance" from the non-deciding summed statistic (cell 24).** This is disclosed, and the paper's own ends give the same outcomes.

7. **[does not affect a conclusion] Cell 11's text is stale.** It says 0.091 against 0.35 needed; cells 10 and 22 print 0.097 against 0.32.

8. **[does not affect a conclusion] The kurtosis rule is an assumption.** The z score removes 1.12 channels on average, 0 to 4, against the paper's 1, 0 to 3. It is stated and reasonable, since raw kurtosis removes up to 22. Similarity was not run under raw kurtosis.

9. **[does not affect a conclusion] The `tep.py` docstring says a zero difference counts as a decrease, while the claims file says 0.** None occurred in the draws checked.

**Checks that passed**
- The four pointwise tests match SciPy, and the cosine matches direct calculation.
- FastICA recovers known sources, and the split-half draws do not overlap.
- Spline interpolation recovers a smooth field.
- On null data, the summed-p test kept an above-baseline cluster in 2 of 60 runs.
- The `judge.py` functions I ran on the epochs read off Figures 5 and 6 return "reproduced". I did not run `rises`, `drop`, `peak` or the Figure 1 and 4 functions this way.
- The TESA thresholds, component rules and filter order match the cited commit.
- I found no train/test leakage issue, and the units are consistent.

## C. What I could not check

- **Whether the review by eye was done before any similarity was computed**, and whether its choices are sound. Maps, time courses and spectra of the reviewed components, plus a list of the 44 lost entries by recording, would allow this.
- **How far the lost entries matter.** Rerunning the "eye" combinations with all 185 applied would settle problem 1.
- **Whether the saturated electrodes were removed** (sub-05, sub-10, sub-18, sub-19). The notebook does not print the removed channel names per recording.
- **Whether M1 and PPC, or active and sham, are correctly labelled.** The artifact check supports only the hemisphere. Artifact size per electrode and condition would help.
- **Cleaning quality for single participants.** Per-participant average waveforms before and after each ICA round would show it.
- **The authors' choices.** Their rejected components, pointwise test, Hjorth neighbours and true cluster statistic are not in the paper or the archive, so no notebook output could supply them.

I did not download the dataset or re-run the notebook, and I judged the figures from their printed values, not the images.
