# Verifier report, round 2

**Scope.** I read the claims file, attempt record, README, helper module, executed notebook (outputs and figures), paper and supplement. I did not re-run anything. Cell numbers are 0-based positions in the current notebook. The claims file has 22 claims and the record has 22 outcomes with matching ids: 1 reproduced, 4 partially reproduced, 17 blocked.

## 1. Outcomes and assumptions

I agree with all 22 outcomes.

| Claim | Stated outcome | Agree | Basis |
|---|---|---|---|
| fig2e-hpc-power-onset | reproduced | yes, with the stated caveat | All six pairs are higher on ranks, p ≤ 0.0061. All 32 rank readings and all 16 Tukey settings agree (cell 25). NHP 2 at 1-7 Hz is weak because its mean falls. |
| fig2e-hpc-power-offset | partially_reproduced | yes | The three increases hold and NHP 2 is still raised at 1-7 Hz, p = 0.0013 (cell 28). |
| fig2e-sn-power-onset | partially_reproduced | yes | The increases hold in both animals, and 1-7 Hz changes. All 64 readings are partial (cell 31). |
| fig2e-sn-power-offset | partially_reproduced | yes | On ranks the NHP 2 half holds in 16 of 16 settings. The NHP 1 half holds in 8 of 8 settings with recording normalization and 0 of 8 with extract normalization (cell 34). |
| fig3b-hpc-sn-coherence-onset | partially_reproduced | yes | At 13-25 Hz, NHP 2 rises (p = 1.7e-06) and NHP 1 does not (p = 0.51) (cell 37). |
| seizure-counts and the 16 pattern claims | blocked | yes | Cells 5, 6 and 40 show no marks, labels or locations. |

**Assumptions.** All five tested outcomes carry `assumed: true`. The marks, electrodes, open methods, contact exclusion and animal identity are stated for each, and they are reasonable. There is one gap:

- For fig2e-hpc-power-offset, the deviations omit that NHP 1 seizures are marked on an HPC contact (chan39). The end mark is where that signal drops below threshold.
- The offset rises in NHP 1 are therefore partly built into the marks, as is some of the post-ictal fall. The record says this only for onset, and cell 19 also speaks only of onset.

**Claims file against the paper.** I found no misreading that changes a test. The S1 and S2 Table values entered in cells 21 and 37 match the supplement.

## 2. Sentences against the printed outputs

The p values, means and reading counts I checked in the "Result" cells, Summary, README and record notes match the outputs, except as follows.

**Not supported, or overstated**

1. **Cell 26:** "so the marks are not late by whole seconds in most seizures."
   - This rests on non-significant tests (smallest p = 0.14, with n = 14 in NHP 1), which do not show an absence of lateness.
   - It conflicts with the notebook for NHP 1. Cell 16 gives a median of 1.50 s and a range up to 4.50 s with threshold 2. Cell 19 says early ictal activity lies before some marks, and cell 18 shows it.
   - The sentence is defensible for NHP 2 only.
2. **Cell 41:** "The start marks may be 1 to 2 s late in some seizures of NHP 1." Cell 16 shows up to 4.5 s, so the range is understated.
3. **Cell 14, and the record's response on fig2e-hpc-power-offset:** chan5 is "the one whose signal clearly grows during the seizures."
   - Cell 13 does not show this in every recording. In 001, chan3 grows more (1.47 against 1.37) and chan7 is close (1.32).
   - It holds clearly in 002, 003, 004 and 006.
4. **Record, fig2e-hpc-power-onset:** "14 are partial, because 1-7 Hz in NHP 2 is not significant (p = 0.98)." Cell 25 prints p values on values for the main settings only, so the cause in the other partial readings is not shown. Cell 26 words this more carefully.

**Correct but incomplete**

5. **Cell 32, the record notes and the response on fig2e-sn-power-onset:** the list of cases where the NHP 1 rise fails omits the largest one. With a threshold of 6, 8-12 Hz has p = 0.41. With all contacts kept, 8-12 Hz has p = 0.1 (cell 31). The response names only "a lower marking threshold", but a higher one fails too.
6. **Cell 35 and the record, fig2e-sn-power-offset:** the NHP 2 half is said to hold "on ranks". Neither says that on values the 13-25 Hz rise in NHP 2 is not significant in any of the 16 settings (p = 0.38 to 0.9, cell 34). "One half of the claim holds" therefore depends on the rank test.
7. **Cell 29 and the record, fig2e-hpc-power-offset:** two results in cell 28 are not mentioned.
   - The main settings on values give not reproduced (NHP 2 at 13-25 Hz, p = 0.86).
   - Exchanging the electrodes in NHP 1 gives not reproduced. This matters little, because that assignment is supported in 14 of 14 seizures.
8. **Cell 38, "Other differences from S2 Table":** it omits NHP 2 at 1-7 Hz at offset. The paper has a fall marked p < 0.001 (0.60 to 0.51), and here p = 0.91 (cell 37).
9. **README and Summary, fig3b:** "not reproduced if" all contacts are kept is true with the 12-contact electrode. The 8 settings with chan5 are partial, as cell 38 and the record say.

**My round-1 reasons.** They are stated faithfully for all 22 claims, including the one disagreement (fig2e-sn-power-offset). Their cell numbers (15, 22, 24, 26, 28, 30) refer to the first notebook. The same outputs are now in cells 16, 25, 28, 31, 34 and 37, and a note saying so would help readers.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 contact exclusion reverses fig3b | Resolved. It is reported with the outcome, with full tables and 16 settings. |
| B2 main reading decides fig2e-sn-power-offset | Resolved. The outcome is changed and the unverifiable statement removed. |
| B3 mean against rank at 1-7 Hz, NHP 2 | Resolved by disclosure. |
| B4 chan5 as chronic lead | Resolved by disclosure. Its identity remains unknown. |
| B5 late marks | Mostly resolved by the gallery and the shifted starts. The sentences in items 1 and 2 above remain. |
| B6 weak NHP 2 electrode assignment | Resolved. |
| B7 coherence floor | Resolved. |
| B8 differences from S2 Table | Resolved for the points I raised. Item 8 above is new. |
| B9 post-ictal HPC power, NHP 1 | Disclosed and tested without the post-ictal period. The cause is unknown. |
| B10 missing NHP 2 seizures | Resolved. |
| B11 samples at the ADC limit | Resolved. None of 212 periods has one (cell 16). |
| B12 Tukey's test | Resolved. |
| B13 one contact per ring, NHP 1 | Was already stated. |

**What remains that bears on a conclusion**

- **fig2e-hpc-power-onset** depends on the start marks. Threshold 2 gives partial, and starts 2 s or more earlier give not reproduced. This is disclosed, but the reassurance in cell 26 should be limited to NHP 2 or removed.
- **fig2e-hpc-power-offset** should state that the NHP 1 rises are partly built into the marks.
- **fig2e-sn-power-offset** should state that the NHP 2 half depends on the rank test.
- **fig3b-hpc-sn-coherence-onset** depends on the contact exclusion. This is disclosed, and only the authors can settle it.

None of these changes an outcome.

## 4. Critical findings

No finding is rated `critical`. The record has nine findings: three `major`, three `minor`, and three about the paper with no severity. None gives `versions` or `fixed_in`. I saw nothing in the outputs that should be raised to `critical`.

I also checked the cells named by the six rated findings, and I agree with all six ratings.

| No. | Rating | Shown by the named cell? |
|---|---|---|
| 1 | major | Yes, cell 5 |
| 2 | major | Yes, cell 6 |
| 3 | major | Yes, cell 16. That about 19 seizures were not deposited is an inference, and is worded as one. |
| 4 | minor | Yes, cell 6 |
| 5 | minor | Yes, cell 10. The channel lists match. |
| 6 | minor | In part. Cell 8 shows the empty `relatedResource`. The empty session descriptions are in cell 5. |
