# Verifier report, round 2: Kennedy, Kunwar, Li et al. 2020, on DANDI:001182 v0.240827.1656

The claims file and the attempt record both list the same 39 claims. The record's outcomes are 1 partially_reproduced, 20 blocked (data_missing) and 18 blocked (metadata_insufficient). I agree with all 39. No remaining point changes an outcome, but one dataset finding (the M5 rate) should be corrected.

## 1. Outcomes and assumptions

| Claims | Stated outcome | Agree | Reason |
|---|---|---|---|
| `imaging-cell-counts` | partially_reproduced | Yes | The daily totals are 203, 183 and 176. That gives a mean of 187.33 and SEM of 8.09, against 187.3 ± 8.1 (cell 31). The 78 tracked cells cannot be measured, and the criterion needs both counts. |
| 9 photometry claims: fig1de-rat-persistent, fig1de-toy-weaker, fig1fgh-headfixed-rat-strongest, ed1-urine-looming, ed3c-openfield-photometry, ed3de-openfield-vs-headfixed, ed3fi-kinetics-track-thigmotaxis, fig1r-tettox-faster-decay, fig1q-tettox-peak-unchanged | blocked, data_missing | Yes | The files hold only imaging traces and one baseline channel (cells 8, 10). |
| 8 behaviour and optogenetics claims: fig1km-thigmotaxis, ed2abc-no-lingering-odor, ed2e-chr2-thigmotaxis, fig1j-silencing-reduces-avoidance, fig1lmn-silencing-before, fig1lmn-silencing-after, ed3b-velocity-unchanged, ed3j-eyfp-control | blocked, data_missing | Yes | Same. |
| ed4d-glutamatergic-connectivity, ed4g-follower-cells, ed6-ephys-heterogeneous | blocked, data_missing | Yes | Same. |
| 10 imaging claims: fig2cd-population-persistent, fig3ab-uss-persistent, fig2jo-diverse-peak-times, fig2hi-rat-mouse-overlap, fig3gj-uss-intermingled, fig3k-few-stimuli-per-cell, fig3l-mostly-excited, ed7b-habituation, fig4cd-autocorrelation, fig4g-rat-uss-specificity | blocked, metadata_insufficient | Yes | There are no stimulus times or names. The string values now printed (cell 13) hold none either. |
| 5 tracked-cell claims: fig3n-pca, fig3m-decoder, ed9-persistent-decoding, ed7cd-identity-across-days, ed7e-strong-cells-stable | blocked, metadata_insufficient | Yes | Same, and there is no cross-day registration. |
| fig4e-models-dynamics, fig4h-models-specificity, fig4ijk-two-models | blocked, metadata_insufficient | Yes | The criteria score the models against mouse curves that cannot be computed. In round 1 I classed these as "other (depends on blocked claims)". The inherited category is reasonable, and the notes state the dependency. |

**Assumptions.** No outcome is marked `assumed: true`. The cell count rests on two readings, both stated and reasonable:
- **SEM over days.** The ± is read as the SEM over the three days (claims file). The match of 8.09 to 8.1 supports it.
- **Screened cells.** The deposited columns are taken to be the manually screened cells. The record lists this under deviations as supported by the match and "not shown otherwise", which is the right strength.

**Claims file against the paper.** I found no misreading that affects an outcome. The summed-over-mice reading of 187.3 is sound. The file's `checks` log does not record the reader's amendment of this claim, though the notebook, README and attempt record all cite it. The questions file they point to is not in my materials, so I could not confirm the exchange.

## 2. Sentences checked against the outputs

The "**Result:**" paragraph (cell 32) is fully supported. The README's numbers and claim counts are also supported. The following are not supported, or not fully.

1. **M5's sampling rate (cell 19, and the last `metadata_error` finding in the record).**
   - Cell 19: "so there is no sign that its time axis is stretched by a misstated rate". The record: "Its slow timescale and its 92.5 s step spacing give no sign of a stretched time axis." My round-1 response repeats this.
   - The printed numbers do give such a sign. M5's step spacing is 1016 to 1018 frames on all three days (cell 24). At 10 Hz that is 101.6 to 101.8 s, against 101.2 to 101.9 s in M3 and M4.
   - At 10 Hz, M5's files last 1654 to 1681 s, against 1626 to 1666 s in M3 and M4. At the stated 11 Hz they last 1503 to 1528 s.
   - Both agree with a 20 Hz recording halved to 10 Hz and labelled 11 Hz, which would misstate the times by 10%. The notebook tests only a factor of 1.8 and two resamplings to 11 Hz.
   - This is my inference from printed values. Two-frame averaging was not tested against M5's noise structure.
   - "Brought to 11 Hz" (cells 19 and 33, the finding and the response) should therefore not be given as the likely account.

2. **Segments "outside the baselines" (record).**
   - The finding says: "Outside the baselines a day holds room for 16.0 to 18.6 segments of the regular spacing". The responses on the 10 stimulus claims say the same.
   - This holds only for M1 and M2 (18.1 to 18.6). For M3 to M5, `baseline_s` is 0.0 because nothing is annotated, so 16.0 to 16.5 is the whole file (cell 24).
   - If those mice had baselines as long as M1 and M2's (185 to 201 s), the figure would be about 14.0 to 14.6. Cell 25 states the caveat, but the record omits it.
   - The conclusion that there are more segments than the 10 presentations stands.

3. **Screening (cell 33).**
   - "the paper counts the cells kept after CNMF-E and manual screening, which is what the files describe holding."
   - The files say only "Preprocessed calcium imaging data (motion correction + CNMFE)" (cell 8). They do not mention screening. The record's deviation has this right.

4. **Recurring steps (cells 23 and 33, and the finding).**
   - "Steps shared by many cells recur about every 100 s (median 101.8 s) in 14 of 15 files" is stronger than the output.
   - The median is taken only over gaps already selected to lie between 90 and 115 s. Some files have few of these: 2 of 14 gaps in M4 day 3 and 3 of 18 in M4 day 1 (cell 22).
   - The sentence should give those counts or say that the gaps were preselected.

5. **Statements no cell prints.**
   - "or elsewhere on DANDI" (cell 33 and the record) has no search output in the notebook. My own round-1 search agrees with it for other dandisets of this paper.
   - The `expt(...).annot.stim` field names and the contents of the code repository are also not printed. I could not check them here.

6. **Helper module docstring.** It says "per mouse and day, as the claims file's unit has it". The unit is now summed over the five mice, so this is out of date.

**My round-1 reasons in the record.** They are stated faithfully, close to my wording, with all 39 marked as agreeing. Two small points:
- The cell numbers quoted (5, 7, 17, 20) refer to the round-1 notebook and no longer match. For example, the index-matching test is now cell 28 and the count is cell 31. The record should say so.
- For the three model claims, the response "No change of outcome" does not mention that I gave the blocking category as "other".

## 3. Round-1 points

| Round-1 point | Status |
|---|---|
| B1, no outcome in the header table | Resolved (cell 0). |
| B2, dataset identity and the 20 Hz mouse | Partly resolved. The new test singles out M5 convincingly, but the conclusion about its rate needs correcting (item 1 above). The metadata mismatches are reported. |
| B3, segments against the protocol | Resolved for the outcomes (cells 24 and 25). The record's wording needs the M3 to M5 caveat (item 2). |
| B4, string values not printed | Resolved (cell 13). No stimulus order or note is present. |
| B5, bound of 158 tracked cells | No action was needed. It is still described as a bound. |
| B6, claims-file reading | No action was needed. |
| Helpers not tested on synthetic inputs | Resolved for the five helpers in cell 3, which return the expected values. `mean_step` is exercised only through `step_times`. |

**What remains that bears on a conclusion**
- **Claim outcomes:** nothing.
- **Dataset findings:** the M5 rate statement should be corrected, or tested at 10 Hz. It matters to anyone who uses M5's time axis. The "outside the baselines" range should be limited to M1 and M2 or carry the caveat.
- **Wording only:** items 3 to 6 above, and the stale cell numbers.

**Limits of this check.** I did not re-run the notebook or open the NWB files. I checked the text against the printed outputs, and I did the 10 Hz and baseline arithmetic from the printed frame counts, durations and spacings. I did not inspect the figure in cell 26.
