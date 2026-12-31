**Round 2 verification: li-2020-01**

**Basis.** I read the notebook with its outputs, `mirror.py`, the README, the claims file, the attempt record and the paper's text. I did not download data or re-run anything. I could not render the supplement PDF this round. The finding that Table S3 prints 0.05 therefore rests on the claims file, not on a fresh reading.

## 1. Outcomes and assumptions

**I agree with all 26 stated outcomes** at the new base, which uses only trials marked 1 and all 21 participants. They are 12 reproduced, 4 partially reproduced, 8 not reproduced and 2 blocked. The record covers every claim in the claims file, and the README table matches it. I found no place where the claims file misreads the paper.

| Claim | Outcome | Base result (corrected p unless noted) |
|---|---|---|
| fig4a-exec-right-ifg-pmv | reproduced, unsettled | 0.036; 0.133 with all 35 trials |
| fig4b-exec-bilateral-m1 | partially_reproduced | right 0.047, left 0.063 |
| fig4c-exec-right-ipl | reproduced | 0.036, and below 0.05 in all 12 readings |
| fig4d-exec-right-mog | not_reproduced | 0.319 |
| fig4-exec-left-not-significant | reproduced, unsettled | 0.063 to 0.129; 0.035 in two regions with all trials |
| exec-left-ipl-right-sts-uncorrected | partially_reproduced | left IPL 0.063 fits; right STS 0.036 survives correction |
| fig5a-obs-control-right-ifg-pmv | reproduced, unsettled | 0.031; 0.189 with all trials |
| fig5b-obs-control-right-m1 | not_reproduced | 0.202 |
| fig5c-obs-control-right-ipl | not_reproduced | 0.067 |
| fig5-obs-control-left-not-significant | reproduced | smallest 0.254 |
| obs-simple-control-none | reproduced | smallest 0.138 |
| fig6a-obs-complexity-right-ifg-pmv | not_reproduced | 0.406 |
| fig6b-obs-complexity-bilateral-m1 | not_reproduced, unsettled | left 0.128, right 0.460; left 0.005 with all trials |
| fig6c-obs-complexity-right-ipl-marginal | not_reproduced | 0.406 |
| fig5d-6d-obs-mog-no-difference | reproduced | smallest 0.254 |
| fig7-group-hbo-peak-times | reproduced | peaks at 10.24 s and 4.24 s |
| hbo-peaks-earlier-in-execution | reproduced | uncorrected p 0.003; both means within tolerance |
| hbr-peak-time-no-difference | reproduced | uncorrected p 0.867; both means within tolerance |
| hbr-lags-hbo-in-execution | not_reproduced, unsettled | lag 0.38 s in execution, -2.12 s in observation |
| fig8-11-image-peak-windows | blocked (data_missing) | no digitized positions |
| right-handed-only-unchanged | blocked (metadata_insufficient) | 6 of 210 pairs leave all 50 tests unchanged |
| figs2-obs-simple-against-baseline | partially_reproduced | channel 50 0.047, channel 53 0.058 |
| figs3-obs-complex-against-baseline | reproduced, unsettled | all five regions; left TPJ missing with all trials |
| figs4-exec-simple-against-baseline-none | reproduced | smallest 0.354 |
| figs5-exec-complex-against-baseline | partially_reproduced | channel 9 0.023; right IFG/PMv 0.074 |
| figs6-control-against-baseline-none | not_reproduced | channel 4 0.009 |

**Assumptions.** 22 outcomes carry `assumed: true`, and each states its assumptions.
- **Trials marked -1 left out:** reasonable.
  - The function the paper names uses only marks equal to 1.
  - The marks go with motion and come in blocks (cells 15 and 18).
  - The paper mentions no trial exclusion, so the choice is not proven.
  - The base was changed with both results known. Four outcomes moved towards the paper and two away. The notebook, README and record all disclose this.
- **All 21 participants, and reading (a) of R4 to R7:** reasonable, and the same as the claims file's base.
- **Region, conditions and interval for the peak times:** reasonable, and stated.
- **The two tested outcomes without `assumed`** (hbr-peak-time, figs4) are correct. No reading and no set of 18 changes them (cells 87 and 101).

## 2. Sentences checked against the outputs

The numbers in all the "**Result:" conclusions and in the outcome notes match the printed outputs. The following wording is not supported or needs repair. None of it changes an outcome.

1. **Record, finding 2:** "the marked trials contain more motion than others in the same run (4.06% against 0.64% of samples flagged)". Cell 15 pools those two means over all recordings, so they are not a within-run comparison. The within-run figure is the 0.86 chance printed in the same cell.
2. **Record, response for fig7-group-hbo-peak-times:** "the outcome was rechecked with … a signed-rank test". The claim has no test, and its check function ignores that option (cell 79). The signed-rank column in cell 110 only repeats the base for this claim, and also for hbr-lags-hbo-in-execution. Cell 109's "Each column repeats all claims at the base with one thing changed" is therefore wrong for these two.
3. **Summary, cell 120:** "The mean differences go in the paper's direction in each, but do not pass the correction."
   - This suggests they pass before correction. They do not at the base: uncorrected p is 0.319, 0.168, 0.135 and 0.095 (cells 37, 52, 66 and 72).
   - The direction is printed for the base only, not for each reading.
4. **Record, findings 2, 7 and 8:** "events.tsv gives value 1 for every trial", "events.tsv gives every trial a duration of 5 s" and "Each SNIRF file holds every stimulus group twice". Cells 7, 12 and 13 each show this for one recording only (12 rows in cell 7).
5. **Summary, cell 120, omission:** the bullets do not mention seven claims: fig4b, exec-left-ipl, fig5c, hbo-peaks, figs2, figs5 and figs6. They appear only in the table. hbo-peaks and figs6 deserve a line.
6. **Not shown by any output:** the comparison with the HOMER functions in GNU Octave (cell 16, README, record). The files say it was run outside the notebook. I could not check it.

The README has no sentence that the outputs contradict.

**Round-1 reasons.** All 26 reasons and outcomes in the record are in my own words and match my report. The `reviewed` text is accurate, but it leaves out one point. I asked that the six outcomes be stated as undetermined by the paper, not that the base be switched.

## 3. Round-1 points

| Problem | Status |
|---|---|
| 1. Base for the marked trials | Resolved. The base was changed and disclosed, and the six outcomes are labelled as not settled by the paper. |
| 2. Unidentified 18 participants | Resolved as far as the data allow. Every tested conclusion covers the sets of 18. |
| 3. Label too coarse | Resolved in the notebook, which now gives counts. Not resolved in the README and record. Nine claims on which all readings agree still carry the same "(assumption)" as the split ones; for fig5d-6d it rests on 1 set of 1330. |
| 4. Trials cut off by the end of the run | Resolved. Keeping them moves fig4a, fig5a and hbo-peaks to not reproduced (cell 110), and those conclusions say so. |
| 5. Normality and the MOG outlier | Resolved. The outlier is sub-6107, and fig4d fails with or without them (cell 39). |
| 6. Event times of sub-6101 run-1 | Resolved. The pulse times change no outcome (cell 110). |
| 7. Reading R4c | No change was needed. |
| 8. MATLAB as a ground for blocking | Resolved. |

The round-1 gap on SNIRF metadata is also closed, since cell 3 lists every field.

**What remains and bears on a conclusion**
- **The six unsettled outcomes** are fig4a, fig4-exec-left, fig5a, fig6b, hbr-lags and figs3. Only the authors can say whether the marked trials were used. Four of the 12 "reproduced" depend on this.
- **Who was included.** More than half of the possible sets of 18 give another outcome for fig4a, fig4b, fig5a, figs2, figs3 and figs5. For fig4c it is 641 of 1330.
- **fig5a is the weakest "reproduced".** It also fails with the cut-off trials kept (0.066) and with the signed-rank test (0.061).
- **exec-left-ipl-right-sts-uncorrected** becomes reproduced with the signed-rank test (cell 110). Cell 111 says so, but the claim's conclusion and note do not.

## 4. Findings rated critical

One finding is rated `critical`.

**Finding 1, the duplicate recording of sub-6110: confirmed, and `critical` is the right rating.**
- **Named cell:** `finding-duplicate-run` is cell 6, and it shows what the finding states.
  - run-3 equals run-2 from sample 24 (0.96 s) on, in all 120 columns, with the same event onsets and trial types.
  - The lengths are 8550 and 8501 samples, so the last 25 samples are also missing.
- **"Nothing in the files says so":** cell 6 does not test this. Cell 8 shows there is no README, and in round 1 I found the scans files hold only an empty `acq_time`.
- **Rating:** this is one recording deposited as two, and an analysis that takes all runs counts it twice.
- **Versions:** the finding gives no `versions` or `fixed_in`. Snapshot 1.0.0 is the only one, so there is nothing to compare.

**A rating I would change: finding 3, the event times of sub-6101 run-1, now `major`. I would rate it `critical`.**
- It matches the definition's "signals on different clocks". Cell 11 shows the offset running from +1.04 s to -0.36 s.
- A user who takes `events.tsv` as given would not notice. Only a comparison with `aux1` reveals it.
- The finding should add that using the pulse times changes no outcome here (cell 110).
