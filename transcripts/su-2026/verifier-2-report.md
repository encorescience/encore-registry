# Round 2 verification report: su-2026

I read the claims file, attempt record, README, helper modules and printed outputs of the three notebooks. I did not download data or re-run anything.

The record has 51 outcomes for 51 claims: 31 reproduced, 14 partially reproduced, 4 not reproduced, 2 blocked. The README table and the notebook summaries match the record on every claim.

## 1. Outcomes and assumptions

**I agree with 50 of 51. I do not agree with `patchseq-ne-identity` as argued.**

### Disagreement: `patchseq-ne-identity` (recorded as partially reproduced)
The conclusion does not describe the output above it (patchseq notebook, cell 21).

| Quantity | Text (cell 22 and record) | Printed (cell 21) |
|---|---|---|
| Dbh found, reading (a) | 60 of 64 (94%) | 64 of 64 (1.000) |
| All four markers, reading (b) | 58 (91%) | 59 (0.922) |
| At least one marker | 63 | 64 |

- **Effect on the outcome:** the criterion says "reproduced when all cells with a transcriptome pass". Reading (a) now gives reproduced and reading (b) gives partially reproduced.
- **What is needed:** partial can stand only if the record says why (b) is preferred over (a). It is marked `assumed: true`, but no reading is named as adopted.
- **The change itself is unexplained:** round 1 printed 60 of 64. The text says one library shows no marker "in 1.47 million reads". The library with 1,470,158 reads now has 94 Dbh reads. The Ensembl gene sequence is unpinned, so either that or the code may have changed. Until this is explained, neither count is safe.

### Agreement, by outcome
- **Reproduced (31):** I agree with all.
- **Partially reproduced (13 besides `patchseq-ne-identity`):** I agree. The criteria for `lc-definition`, `iti-mean`, `fig5d`, `fig6c`, `figs15f`, `figs14`, `ed15c` and `figs16` define no partial outcome. I accept partial there because one part or the direction holds.
- **Not reproduced (4):** I agree with `fig5g`, `fig5h`, `fig6a` and `fig6f-cortex-projecting-rpe-biased`.
- **Blocked (2):** I agree with `axon-density` and `snrnaseq-single-cluster`.

### Round-1 disagreements, now
- **`fig5g-switch-dorsal`:** I now agree with not reproduced. In the converged run p=0.056, and the criterion needs p<0.05 even for partial. The outcome is fragile: leaving out one session gives p=0.047, the code's regressors give p=0.017, and the authors' units give p=0.003.
- **`figs15t-crosscorrelogram-outcome-axis`:** I now agree with reproduced. The named test on the main set gives 0.020 (outcome), 0.14 (ignore), and 0.53 and 0.75 (switch). It is also fragile, and the notes say so.
- **`fig6f` (both claims) and `snrnaseq-single-cluster`:** the author adopted my outcomes.

### Assumptions
The other 16 outcomes marked `assumed: true` state their reading in the notes or deviations, and the readings are reasonable. Two could be clearer:
- `figs15t` should say outright that the assumption is the ISI cut on pairs.
- `figs15q` rests on mixing two lick sources. Neurons with video give r=0.467 and those without give 0.494, both within tolerance (0.441 to 0.539). Only the pooled value, 0.365, falls outside. The text omits the 0.494.

### Claims file
- It omits the Methods' rule that spatial analyses need at least 100 valid samples. The record says this has been asked.
- The `snrnaseq-single-cluster` criterion needs a K=1 silhouette score, which does not exist.
- I found no other misreading. Every quote in the file is in the paper's text.

## 2. Sentences the outputs do not support

**Bearing on a conclusion**

1. **Patchseq cell 22, and the record's notes:**
   - "Reads of Dbh are found in 60 of them (94%), of all four markers in 58 (91%), and of at least one in 63."
   - "One library shows none of the four markers in 1.47 million reads."
   - "not every one by either reading". Every library passes reading (a).
2. **Task cell 115:** "The regressor matters most for the size of the gradients: on the same 241 units R2 goes from ... 0.118 to 0.168 for switch responses."
   - The two regressions differ in more than spike amplitude. The 0.118 comes from switch alone (`headline` uses `T_sw_a`). By the claims file, the authors' regression also has choice side and its interaction with switch.
   - On the main set those two regressors alone raise R2 from 0.084 to 0.115 (cell 56). The switch increase cannot be credited to amplitude alone.
   - The same cell's "The gap ... therefore has two parts" has the same flaw.
3. **Task cell 57, and the record:** "it is not found with the units that the files alone identify." With the code's regressors, the same units give a dorsal gradient at p=0.017 and 0.029. The sentence holds only for the Methods' regression. The text gives those p-values but does not say they would be a partial result.

**Not bearing on a conclusion**

4. **Record, deviations of `fig5k`, `figs17i`, `fig6f-cortex-projecting-rpe-biased` and `fig6j`:** "11 are in the files and 8 pass the criteria." Task cell 10 shows all 13 are in the files. Eleven pass the optotagging columns (cell 5).
5. **Record, deviation of `figs15t`:** "1 s (main) and 1.5 s are both run." Cell 108 runs only the Methods' 1 s windows and the code's windows.
6. **Record, finding on `reward_delay`:** the session name (ZS061 of 2021-04-26) and "5 of 434 trials" are not printed. Cell 6 prints only five distinct negative delays in one session.
7. **Task cell 115:** "Switching one session ... changes two results." This is true of that table only. Cell 108 shows a third: without 785956, switch (b) in `figs15t` goes to p=0.0085.
8. **Anatomy cell 19:** "none of 50 shuffles comes near its values" is correct. It omits that 18% of shuffles have both of the data's signs, which is what the criterion looks at. The mean shuffled values (+0.002, +0.005) still do not.
9. **Task cell 43:** "so noise in neurons with few ignored cues explains part of the gap" is an inference that was not tested.

The remaining "Result" sentences, summaries, README and notes agree with the outputs.

### Are my round-1 reasons in my own words?
Yes. All 51 table reasons are verbatim and the recorded outcomes match mine. Two gaps remain:
- **`axon-density`:** the reason reads only "See "Blocked claims" below", and nothing follows. My text from that section should be added.
- **B7 and B15 are missing from the record.** B7 was marked as affecting a conclusion. It should be recorded with a response.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 drift regressor | Resolved as disclosure. The unit-table columns are printed and the effect is measured, apart from item 2 above. |
| B2 fewer than 100 samples | Resolved: stated throughout and asked. |
| B3 missing sweep values | Resolved: 31 of 1,801 sweeps, now kept; outcomes unchanged. |
| B4 video licks | Resolved: used in 43 sessions. |
| B5 baseline subtraction and 0.2 s bins | Resolved: code quoted, variants run, outcome changed to partial. |
| B6 smaller unit sample | Resolved: table of excluded units by first failed criterion. |
| B7 text from another run (task) | Resolved in the task notebook, but not recorded. The same fault now appears in patchseq cell 22. |
| B8 convergence | Resolved: 99th percentile 1.034, group maximum 1.046. |
| B9 diverging per-mouse fit | Resolved. |
| B10 single cluster | Resolved: now blocked. |
| B11 Markov step | Resolved: 10 µm is now the main run and the signs hold. |
| B12 near-circular test | Resolved: stated. |
| B13 identity, reading (c) and CPM | The two explanations are given, but the claim is reopened by the stale numbers. |
| B14 tetrode ISI rule | Resolved: stated. |
| B15 author files | Resolved: unit table used as a variant, the other file named. Not recorded. |

Three items from my round-1 "could not check" list are also settled: probe type (43 of 44 sessions), sessions with mixed reward delays (12), and median segment length (8.09 µm).

### What remains that bears on a conclusion
1. **`patchseq-ne-identity`:** rewrite the conclusion, notes and response from the printed output. Explain why Dbh went from 60 to 64 libraries. Then name the adopted reading and set the outcome by it.
2. **Cells 57 and 115 (`fig5g`):** separate the effect of spike amplitude from that of choice side and interaction, or drop the attribution. Limit "not found" to the Methods' regression.
3. **Record:** add the B7 entry and the missing `axon-density` reason.

`fig5g` and `figs15t` each depend on one session at the side-bias cut. This is disclosed and needs no further change.
