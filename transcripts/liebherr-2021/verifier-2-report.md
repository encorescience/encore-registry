# Verifier report, round 2: liebherr-2021-01

Cell indices are the notebook's cells counted from 0. I did not re-run the notebook or open the dataset. `docs/protocol.md` is not in my directory, so I worked from your instructions, the claims file and the attempt record.

## 1. Outcomes and assumptions

**I agree with all 25 outcomes.** The claims file has 25 claims. The attempt record gives 24 `reproduced` and 1 `partially_reproduced`, and none is blocked. Each outcome follows from its criterion and the printed output on the deposited data.

**`fig3-walking-task-differences` (partially reproduced, the only `assumed: true`).**
- The assumption is that the accentuated MMN was read at Fz and Cz. It is stated in the notes, deviations, cell 55, Summary and README, along with the reading that would reverse it.
- It is reasonable, because Figure 3 plots waveforms at those two electrodes only. It is not strongly forced: the paper's sentence also describes topography, and the Cz shortfall is only 0.04 to 0.06 µV (cell 54).
- One of the arguments given for it is not supported (see 2.1).

**Outcomes settled by a choice that is not an assumption.** `table3-no-task-effect-on-gait` rests on the raw MAD in the authors' code. This is now stated plainly, and I agree it needs no `assumed` flag.

**Claims file.** I again found no misreading of the paper.

## 2. Sentences against the outputs

The numbers in the "**Result:" cells, Summary, README and notes match the outputs, except for the points below.

1. **Cell 55, the record's note, and the response to my round-1 reason: not supported.**
   - Quote: "Over all 31 electrodes the MMN difference is no larger in Ignore (Field -0.375 against -0.359, Campus -0.326 against -0.331…)".
   - In Field the difference is larger in Ignore, by 0.016 µV. In Campus it is more negative in Ignore at 17 of 31 electrodes (cell 54).
   - The outputs support "about equal, with no consistent direction". The response uses this sentence as evidence for the assumption, so it should be corrected in all three places. The outcome does not change.

2. **Cell 121: slightly overstated.**
   - Quote: "The results agree with Tables 1 to 4 to their printed precision".
   - Some values differ by one in the last printed digit (cell 57). Examples are 799.64 against 799.65, 105.33 against 105.34, and 575055.14 against 575055.15.
   - "To within 0.01" would be exact.

3. **Cell 121, "same" for corrected or unaffected samples: true of the first gait reading only.**
   - *`table3-no-task-effect-on-gait`, unaffected:* five of eight readings have p < 0.05 for one of the two measures, which would be partial (cell 114). For step time these are p = 0.047, 0.034 and 0.041; for variability, 0.0017 and 0.0017. The conclusion gives only p = 0.090.
   - *`table3-step-time-faster-campus`, corrected and unaffected:* four of eight readings in each sample exceed the 22.44 ms limit (23.2 to 24.7 ms, cell 108). Cell 109 gives the corrected range but does not say that part of it is outside tolerance. It does not mention the unaffected sample.
   - The table should say that it uses the first reading.

4. **Cells 91 and 121: incomplete.** Cell 91 says the P3 counting effect is not significant "in any environment" with one mean per participant. This holds for the deposited sample. In the corrected sample it is significant in Lab (p = 0.002) and Campus (p = 0.025) (cell 61). The sentence should name the sample.

5. **Cell 97: incomplete.** Leaving out only the five participants with wrong labels does not reverse the Campus result (0.045 µV, p = 0.158, cell 96). The text mentions only the late participants and sub-30.

6. **Not shown by any output.**
   - The verification entry's "gaps up to 316 in deviance" comes from an earlier run. The current gaps are all below 1e-5, as stated (cell 120).

**My round-1 reasons** are stated in my own words. The numbered problems were correctly attached to the claims they concern, and nothing was changed in meaning. `agrees: false` on `fig3-walking-task-differences` correctly refers to the first version.

## 3. Round-1 points

| Round-1 point | Status |
|---|---|
| 1. Bad labels and late data must accompany three results | Resolved. In the conclusions, Summary, README and notes, with single-change variants (cells 75, 96, 114) |
| 2. MAD readings disagree | Resolved (cells 114, 115) |
| 3. Cz fails for the walking MMN | Resolved. Outcome changed, contrary values printed (cell 54). The new supporting sentence needs correcting (2.1) |
| 4. Field and Campus assignment is inferred | Resolved. 87 of 88 orders are cyclic (cell 10), and the stricter rule changes none of the three results |
| 5. Paper values not shown | Resolved (cells 57, 105) |
| 6. p-values rest on trials | Resolved. Slope model and paired tests added (cell 61) |
| 7. Degrees of freedom | Resolved (cell 36) |
| Window means checked for one participant only | Resolved. All 36 checked, largest difference 5e-13 µV (cell 4) |
| Convergence not printed | Resolved (cell 120) |
| No topographies | Resolved (cell 43) |
| Cause of the late responses | Open, and stated as open. Results with windows read 152 and 200 ms later are shown |
| Upstream preprocessing not repeated | Open, and stated. Allowed by the claims file |

**What remains that bears on a conclusion:** correct the 31-electrode sentence (2.1), and state which gait reading the "same" entries use (2.3). Neither changes an outcome.

## 4. Findings rated `critical`

Four findings are rated `critical`: numbers 1 to 4. None gives a `fixed_in`. The version evidence is in cell 27, which compares files across versions. None of the four findings names that cell.

**Finding 1, environment labels (cell 14): shown. `critical` is right.**
- Cell 14 shows movement of 1 to 2 under Field or Campus labels and 138 to 497 under Lab labels, one seated segment per task, and the sub-25 task swap.
- That the labels carry into the derivatives is not shown in cell 14. The epoch counts in cell 3 are consistent with it for all five participants. The changed ERP results are in cells 75 and 96.
- *Versions:* supported for the labels in 1.0.1 to 1.1.1. The window means and averages match 1.1.1 only from 1.0.2, so the "carried into" sentence is not shown for 1.0.1. The 1.0.0 remark on sub-31, 32 and 41 is supported indirectly, since main-tree events are identical in 44 of 44 files.

**Finding 2, sub-30 markers (cell 16): shown. `critical` is right.**
- No labelled tone is at a raw marker (0.000) and none matches the log, against 1.000 for the raw markers. The SD is 0.14 against 1.19 µV.
- The last sentence, that the deposited epochs and averages "hold no evoked response", is an inference. Cell 16 averages the raw recording at the deposited markers, not the derivatives. Cell 59 is broadly consistent with it.
- *Versions:* supported for the markers in all four. The derivatives part is shown only from 1.0.2.

**Finding 3, late responses in sub-01 to sub-04 (cell 18): shown. `critical` is right.**
- Lags are 136 to 172 ms, against −32 to 40 ms in 30 others. The cause is unknown, but markers offset from the sound by a different amount fit the definition.
- The raw-recording evidence for sub-01 and sub-02 is in cell 19, not in the named cell. The finding should cite it.
- *Versions:* supported from 1.0.2. For 1.0.1 only the raw recordings and markers match, so the lag is shown there for sub-01 and sub-02 only.

**Finding 4, order in `participants.tsv` (cell 21): the 10 of 83 errors are shown. One sentence is not.**
- "The counts per block can be assigned to an environment only through these columns" is not shown and appears wrong. The event labels also give the order of environments within the Count blocks. For sub-21 and sub-23 those labels agree with the movement (cell 8) while `participants.tsv` does not.
- `critical` is acceptable, because counts are filed under the wrong environment and the table does not show it. It is the weakest of the four: for sub-21, 22 and 23 a comparison with the event labels exposes the error, and correcting it changes none of the three count outcomes (cells 33, 36, 39).
- *Versions:* supported. The file is identical in 1.0.2, 1.1.0 and 1.1.1. It differs in 1.0.0 and 1.0.1, whose state is not shown.

**Other findings, briefly**
- *Finding 5 (sub-07, `major`):* the session mismatch is shown in cell 23. That the counts in `participants.tsv` come from the log's day is inferred.
- *Finding 6 (`minor`):* it names only sub-05 as lacking tone labels, but cell 6 lists sub-06 as well. That `sourcedata` holds the sub-31 `.eeg` file is not printed in cell 25.
