**Basis.** I read the notebook, `mirror.py`, the claims file, the paper and the supplement PDF. I compared the ports line by line with the HOMER sources at the cited commits and queried the OpenNeuro API. Outcomes use the notebook's base reading, meaning all 35 trials and reading (a) of R1 to R7. I note where another reading changes the outcome. "Marks = 1" means only trials whose SNIRF mark is 1.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig4a-exec-right-ifg-pmv | not_reproduced | Corrected p 0.133, +21.5 nM. **Reading-dependent:** 7 of 12 readings give p < 0.05, including all six with marks = 1 (base 0.036). |
| fig4b-exec-bilateral-m1 | partially_reproduced | Left M1 0.035, right M1 0.091. 5 of 12 readings give not_reproduced. With marks = 1 the significant side is the right (0.047), not the left (0.063). |
| fig4c-exec-right-ipl | reproduced | p 0.040, +39 nM, and below 0.05 in all 12 readings. Fragile to R1(b): 831 of 1330 sets of 18 participants lose significance. |
| fig4d-exec-right-mog | not_reproduced | p 0.385, and 0.20 to 0.44 across readings. The mean is in the right direction. One participant at about -407 nM weighs heavily. |
| fig4-exec-left-not-significant | not_reproduced | Left IFG/PMv and left IPL are both 0.035. **Reading-dependent:** 7 of 12 readings give reproduced, including the marks = 1 base. |
| exec-left-ipl-right-sts-uncorrected | partially_reproduced | Right STS fits (p 0.032, corrected 0.091). Left IPL survives correction (0.035). |
| fig5a-obs-control-right-ifg-pmv | not_reproduced | Uncorrected p 0.040, corrected 0.189. **Reading-dependent:** all six marks = 1 readings give 0.030 to 0.045. |
| fig5b-obs-control-right-m1 | not_reproduced | p 0.189, and not significant in any of the 12 readings. |
| fig5c-obs-control-right-ipl | not_reproduced | p 0.251. Only marks = 1 with channel 14 added passes (0.045). |
| fig5-obs-control-left-not-significant | reproduced | Smallest left-hemisphere corrected p is 0.370, and no reading is below 0.05. |
| obs-simple-control-none | reproduced | Smallest corrected p is 0.222. No region is significant in any window or reading. |
| fig6a-obs-complexity-right-ifg-pmv | not_reproduced | p 0.405. No reading or three-participant exclusion passes. |
| fig6b-obs-complexity-bilateral-m1 | partially_reproduced | Left M1 0.005, right M1 0.385. **Reading-dependent:** all six marks = 1 readings give not_reproduced (left 0.073 to 0.331). |
| fig6c-obs-complexity-right-ipl-marginal | not_reproduced | p 0.385, far from the 0.045 to 0.055 band in every reading. |
| fig5d-6d-obs-mog-no-difference | reproduced | The four corrected p values are 0.417 to 0.797. None is below 0.05 in any reading. |
| fig7-group-hbo-peak-times | reproduced | Peaks at 10.16 s and 4.12 s. All 12 readings are inside both intervals. |
| hbo-peaks-earlier-in-execution | reproduced | 6.18 s against 9.04 s, p 0.002, both means within tolerance. 6 of 18 readings lose significance, including the twelve-region mean and simple-plus-complex. |
| hbr-peak-time-no-difference | reproduced | 8.88 s against 7.51 s, p 0.367, both means within tolerance in all 18 readings. The 95% CI is wide (-4.5 to 1.7 s). |
| hbr-lags-hbo-in-execution | partially_reproduced | The lag is 1.32 s in execution and -0.16 s in observation, so the direction holds but not the 3 ± 0.5 s. **Reading-dependent:** the marks = 1 base gives not_reproduced. |
| fig8-11-image-peak-windows | blocked (data_missing) | There are no digitized optode positions. See below. |
| right-handed-only-unchanged | blocked (metadata_insufficient) | Handedness is not given. See below. |
| figs2-obs-simple-against-baseline | partially_reproduced | Channel 53 is significant (0.020), channel 50 is not (0.060), and 1, 2, 4, 48 and 52 are also significant. 2 of 10 readings give not_reproduced. |
| figs3-obs-complex-against-baseline | partially_reproduced | Four of five regions pass; left TPJ is missing. **Reading-dependent:** the marks = 1 base gives reproduced. |
| figs4-exec-simple-against-baseline-none | reproduced | Smallest corrected p is 0.222, with no significant channel in any of 10 readings. |
| figs5-exec-complex-against-baseline | partially_reproduced | Right IPL passes (channel 9, 0.024). In right IFG/PMv, channel 18 is 0.061 and channels 17 and 30 are 0.051. 3 of 10 readings give reproduced. |
| figs6-control-against-baseline-none | not_reproduced | Channel 4 (right MOG) is 0.001. 9 of 10 readings find a significant channel. |

**Totals:** 26 claims: 8 reproduced, 7 partially reproduced, 9 not reproduced, 2 blocked.

**Blocked claims, checked against the archive (430 files, only snapshot 1.0.0)**
- **right-handed-only-unchanged:**
  - `participants.tsv` holds only `participant_id`. There is no `participants.json` or README, and the sessions and scans files have only an empty `acq_time`.
  - The notebook's sweep over all 210 pairs is the most that can be tested. In the base, 4 pairs leave all 50 tests unchanged and 206 do not. The claim is therefore undecided, though it would fail for most pairs.
- **fig8-11-image-peak-windows:**
  - The notebook shows that all 21 `optodes.tsv` files are one flat template with z = 0, and the coordinate file has no landmarks. The criterion's registration to digitized optodes is impossible.
  - A group-level approximation from Table S1 mean positions and the Colin atlas is conceivable, but it is not the criterion's method.

## B. Problems

1. **[affects a conclusion] The base for R8 is the weaker-supported choice (cell 0; `PIPELINES`, `design`).**
   - The base uses all 35 trials. M5 names `hmrDeconvHRF_DriftSS`, which keeps only `s==1`. The deposited SNIRF files carry -1 on 197 of 2240 trials, and `enStimRejection` uses -1 as an exclusion code.
   - Cell 15 shows those trials hold about six times more flagged motion (4.06% against 0.64%).
   - For the base: the paper mentions no trial exclusion, `events.tsv` gives 1 for every trial, and the notebook says the choice was fixed before results. Both readings are shown.
   - Switching the base changes six outcomes:
     - fig4a, fig4-exec-left, fig5a and figs3 become reproduced.
     - fig6b and hbr-lags become not_reproduced.
   - These six should be stated as undetermined by the paper, not as firm results.

2. **[affects a conclusion] The unidentified 18-participant reading (R1b) is not harmless (cells 17, 29, 33).** For fig4c, 62% of possible sets lose significance. For fig4-exec-left, 55% reverse the base outcome. The notebook reports this, but any conclusion should carry it.

3. **[does not affect a conclusion] The "rests on the base readings" label is too coarse (`settle`, cell 17).** It fires if any one of the 1330 sets differs. Claims stable in all 12 readings (fig4d, fig5b, fig5d-6d) get the same label as claims that split 6 to 6.

4. **[does not affect a conclusion] Trials near the end of a run are dropped unevenly (`design`, cell 15).** Simple conditions keep 392 and 399 of 441 trials, against 421 and 441 for complex. This follows the HOMER function. The dropped trials' responses stay in the data unmodelled.

5. **[does not affect a conclusion] Normality fails for some decisive tests (cell 22).** Shapiro-Francia p is 0.000 for left M1 and 0.008 for right MOG in the execution contrast. The right MOG result contains the -407 nM outlier. The claims file prescribes no alternative test, and the notebook does not discuss the outlier.

6. **[does not affect a conclusion] sub-6101 run-1 has event times that drift by up to about 1 s (cells 11, 19).** Using the trigger pulses moves no region test across 0.05. The peak-time and channel claims were not rechecked.

7. **[does not affect a conclusion] R4c is the author's own added reading.** It is declared and is a fair reading of "six-order". It is never the base.

8. **[does not affect a conclusion] The need for MATLAB is not a valid ground for blocking (cell 83).** The missing digitization is enough by itself.

**Checks that passed**
- **Synthetic tests:**
  - `csaps` matches SciPy's smoothing spline to 1e-12.
  - `fdr12` and `paired` match SciPy.
  - `glm` matches a direct joint least-squares fit to 1e-14 and recovers known responses.
  - `concentration` returns the input values, and filter gains are about 0.5 at both cut-offs.
- **Channel numbering:** a linear fit of the archive's channel midpoints to the Table S2 coordinates gives R² of 0.92 to 0.99, which supports the numbering beyond the notebook's short-channel check.
- **Regions, windows and verdict rules** match the claims file and Table S2.
- **Duplicate run:** excluding sub-6110 run-3 is justified (cell 6).
- **Claims file:** I found no misreading of the paper. The paper states no chance level, and there is no train/test split.

## C. What I could not check

- **The full pipeline on real data.** I did not download recordings or re-run it. I checked the motion-correction ports (`shifts`, `spline_correct`) by reading only. A comparison with HOMER output on one run would settle this.
- **Whether the authors excluded the -1 trials.** Nothing in the archive or paper says. No notebook output could settle it; only the authors could.
- **SNIRF metadata.** The notebook prints only the measurement date. Listing every `metaDataTags` field would confirm that no handedness or digitization information is there.
- **The effect of the right MOG outlier.** Output for fig4d with that participant left out, plus their identity and signal quality, would show whether one recording drives the result.
- **Easy/Difficult as simple/complex.** This mapping rests on the names alone, as the notebook says.
- **Main-text Figures 4 to 11.** They are not in the supplied paper folder, so I could not check the region of Figure 7 or the six-channel icon behind R7.
