**Report: verifier, round 2, Zheng et al. 2026 on OPENNEURO:ds008610 1.0.0**

I read the notebook outputs and figures, `vpl_fus.py`, the claims file, the attempt record, the README and the paper text. I did not download data or re-run the notebook. Cell numbers count from 0.

The claims file and the record both hold 31 claims, with the same ids. The outcomes are 10 reproduced, 8 partially reproduced, 3 not reproduced and 10 blocked. The Summary and README tables agree with the record.

## 1. Outcomes and assumptions

"Stated" means that the assumption is written in the record and I find it reasonable.

| Claim | Outcome in record | Agree | Assumptions and comments |
|---|---|---|---|
| source-data-trace-link | partially | yes | None flagged. 22 of 41 FUS rows match by the criterion, and 26 once left-out trials are allowed (cell 14). |
| fig2c-tactile-lfp-onset-offset | reproduced | yes | Stated. Holds in sets A to D (cell 30). |
| fig2d-fus-lfp-deflection | reproduced | yes | Stated. Holds in sets A to D and in each subject (cell 33). |
| fig2e-tactile-lfp-larger | not | yes | Stated. Rests on the run set: set A with 0–500 ms would be reproduced (p = 0.036, cell 23). |
| fig2f-tactile-lfp-faster | partially | yes, with a reservation | Stated, but the outcome does not follow from the criterion (see 3a). |
| fig3-low-frequency-power-increase | reproduced | yes | Stated (cell 36). |
| fig3i-beta-gamma-limited | not | yes | Stated. The share of all steps in A, B and D, and percent change in D, would give partial (cell 40). |
| fig3-early-phase-stronger | reproduced | yes | None needed (cell 43). |
| figs4-window-comparison | partially | yes | Stated. Half-open windows also give partial (cell 46). |
| fig3-tactile-fus-temporal-patterns | reproduced | yes | Stated. Holds for evoked power only (cell 49). |
| fig6b-insula-fus-lfp-power | reproduced | yes | Stated. Holds for evoked power and the share of all steps only (cell 52). |
| fig6c-time-to-valley-differs | not | yes | None needed (cell 55). |
| fig6-remote-similar-to-direct | partially (was reproduced) | yes, weakly | The run set is stated. The order of valley and peak is a second assumption, and is not declared (see 3b). |
| discussion-response-latency | partially | yes | Not flagged, correctly, as all sets agree. One deviation still begins "Assumed." (cell 81). |
| fig4-channels-increase-rate | reproduced | yes | Stated (cell 65). |
| fig5ab-sustained-vs-phasic-spiking | reproduced | yes | Stated (cell 69). |
| fig5d-baseline-rate-lower | reproduced | yes | At the edge of the interval, and said so (cell 72). |
| fig5e-maximum-rate-higher | partially | yes | None (cell 75). |
| figs6-no-lasting-effect | reproduced | yes | None (cell 78). |
| fig6j-insula-fus-spiking | partially (was reproduced) | yes | Stated, but the mix of tests decides the outcome (see 3c). |
| fig1d-vpl-stronger-faster-than-insula | partially | yes | None needed (cell 87). |
| The 10 blocked claims | blocked: data_missing | yes | No spikes, images, CT or run values are available. |

**Claims file.** I found no misreading that changes a test. Its header still says "The spreadsheets were not opened", yet the link criterion and the `data: elsewhere` fields rely on them. I noted this in round 1. The record does not mention it.

## 2. Sentences the numbers do not support

**Affects how a conclusion is read**

1. **Record, fig6c:** "All readings have the same direction, so the smaller number of thalamus runs may be the reason."
   - The same measure on all 41 deposited thalamus traces still gives p = 0.0665 and superiority 0.784 (cell 55). Set C gives 0.0625 and 0.798.
   - So the number of runs does not explain the failure. What differs is the latency measured from the trace against the deposited value (p = 0.0297).
   - Cell 56 also leaves out the 0.0665.

2. **Summary (cell 90):** "The other 26 do, 22 of them as averages of all trials at r above 0.9 and four only when some trials are left out". Finding 3 repeats this: "22 as averages of all trials, 4 with some trials left out".
   - Cell 14 shows trials left out in 17 of the 26 FUS rows, so in 13 of the 22.
   - Those 22 correlate above 0.9 with the all-trial average; they are not all averages of all trials. As written, this conflicts with finding 21 (23 of 35 rows).

**Not shown in the outputs**

3. **Finding 8:** "21 files have 96 channels, of which 33 to 96 hold only zeros, and channels.tsv marks them good". The Summary says "64 empty channels in 21 files are marked good". Cell 11 checks one file, and only its first 20 s. Check all 21 or limit the wording.
4. **Record, fig3-low-frequency-power-increase:** "The 4 Hz grid gives the same outcome." Cell 36 prints only step counts for that grid. The outcome also needs the spectral peak below 10 Hz, which is not printed.
5. **Record, fig3-tactile-fus-temporal-patterns:** "The gamma difference at every step comes partly from the baseline". Plausible, but cell 49 prints no FUS–tactile comparison with the shortened baseline.
6. **Cell 64:** "up to 69 of 102 units, from different channels and trials". No output gives the channels of the Figure 5 units.

**Incomplete**

7. **Finding 1:** "Nothing in the files says so". The identical start times in the NWB files reveal it, and cell 7 finds the pairs that way. "No file states it" would be accurate.
8. **Cells 28 and 29:** The amplitude panel shows set A with the 0–50 ms window (tactile 8.2 to 20.5). The adopted reading is set C with 0–500 ms. Neither the figure nor the text says so.
9. **Cell 70:** It explains the 20 lowered tactile bins as a bias of the unpaired test. The paired test also lowers 15 of the 20 (cell 69), which is not mentioned. The claim is unaffected.

I found no other unsupported sentence in the "Result" conclusions, Summary, README or notes.

**My round-1 reasons.** The record states them faithfully, though condensed. Three remarks:
- **figs4:** My statement that alpha early fails (p = 0.12) was wrong. The failing comparison is theta late (p = 0.118), and alpha early is p = 0.027 (cell 46). The author's correction is right.
- **fig6-remote:** `agrees: true` refers to the earlier outcome, "reproduced". The response says that it changed.
- **Omitted:** My two remarks on the claims file are missing: the unopened spreadsheets, and Figure 1b called group-level in the Results but one subject in the legend.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 direction in `bin_tests` | Resolved. Direction now comes from ranks, with paired, pooled and shuffled checks (cells 69, 84). |
| B2 tactile window | Resolved for fig2e. For fig2f both windows are shown, but see (a). |
| B3 run-set rule | Resolved for fig2e. One rule is stated in cell 0, which also says set C was added after round 1. For fig2f see (a). |
| B4 normalisation | Resolved (table in cell 18). |
| B5 evoked power | Resolved. Stated in the conclusions. |
| B6 window edges | Resolved. No outcome changes (cells 46, 52). |
| B7 units with 5 trials, shared timing | Resolved (cells 70, 76, finding 15). |
| B8 chance levels | Resolved (cells 36, 49). |
| B9 confounds | Resolved for fig2e and fig6c. Open for fig6-remote, see (b). |
| B10 channel selection | Resolved by disclosure (cell 34). |
| B11 order of tactile rows | Resolved (cells 14, 15). |
| B12 Figure 4 | Resolved as far as the data allow. The pressure cannot be known. |
| B13 claims file | Open. Does not affect a conclusion. |
| Double-gamma fit | Resolved. The first fit was a poor solution (cells 87, 88). |
| Unmatched rows | Resolved. Five more rows are identified and 15 remain unmatched (cell 14). |
| Duplicate files | Resolved by whole-array hashes (cell 7). |

**What remains and bears on a conclusion**

- **(a) fig2f.**
  - Under the criterion, the declared reading (set C, 0–50 ms) gives "reproduced": all four means are in tolerance and both p = 0.0005 (cell 26).
  - The 0–500 ms window fails the test on time to peak (p = 0.957). Because the criterion's "partially" needs both tests to hold, that window gives "not reproduced".
  - "Partially" is therefore a judgement between two readings, and it departs from the rule that set C is adopted. I find it fair, because the short window nearly forces the peak result.
  - The record should say that it departs from the criterion, and that 0–500 ms alone would be "not reproduced".

- **(b) fig6-remote.**
  - The outcome rests on the difference in time to peak (p = 0.024), which vanishes when the peak may come before the valley (p = 0.58, cell 58). The note says this, but the deviations do not list the reading as an assumption.
  - All insula runs come from sub-02 on one day. FUS time to peak in set A averages 289 ms in sub-02 and 426 ms in sub-01 (cell 26).
  - The difference is therefore confounded with subject and day, as in fig6c. Neither the conclusion nor the note says so. A comparison with the sub-02 or same-day runs should be printed.

- **(c) fig6j.**
  - The unpaired test for both parts gives "not reproduced", and the record says this.
  - The paired test for both parts gives two raised bins with the 250 ms baseline, which would be "reproduced" (cell 84). With the 500 ms baseline it gives one bin, so "partially".
  - The record should add the paired reading. "Partially" remains the best summary.

- **(d) Set C was adopted after the results of sets A and B were known.** This is disclosed. Compared with set B, it changes the outcome of fig6-remote only.

## 4. Findings rated `critical`

One finding is rated `critical`.

**Finding 1 (duplicate sessions).**
- **Shown by the outputs:** Yes, in cell 7, which carries the named tag `finding-duplicate-sessions`.
  - It lists 23 recordings present in both ses-ieeg01 and ses-ieeg02. All 23 have the same start time and an identical MD5 of the whole array.
  - Seven have different run numbers.
  - Cell 3 confirms 31 distinct FUS recordings on the VPL (17 and 14).
- **Rating:** `critical` is right. It is the case of one recording deposited as two, and pooling the sessions silently counts 23 runs twice. Reword "Nothing in the files says so", as in section 2, item 7.
- **Versions:** It gives no `versions` or `fixed_in`. 1.0.0 is the only snapshot, so there is nothing to compare.

I would not raise any other finding to `critical`. The artefact run (finding 4, cell 21) is evident from the values, and `major` is fair because it moves the spectral peak of set A.
