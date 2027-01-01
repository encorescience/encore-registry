# Verifier report, round 2: Nwakamma et al. (2024), OPENNEURO:ds003522 v1.1.0

Cell indices count from 0 in the re-executed notebook. The attempt record and the claims file hold the same 25 claims. The record has 17 reproduced, 3 partially reproduced, 5 not reproduced and 0 blocked.

**Overall:** I agree with all 25 outcomes. Four statements need correcting: two sentences on intervals (cells 40 and 43), one p-value (cell 63 and the record), and the statement about two participants (cell 63, the record and the README). None changes an outcome.

## 1. Outcomes and assumptions

| Claim | Stated outcome | Agree | Basis |
|---|---|---|---|
| table1-cohort-matched | reproduced | yes | Cell 25: p 0.997 and 0.375, all values within tolerance |
| table1-education-differs | reproduced | yes | Cell 30: p 0.023 |
| supptable1-preprocessing-quality | reproduced | yes | Cell 33: p 0.338, 0.169, 0.169 |
| suppfig1-model-fit | reproduced (assumed) | yes | Cell 36: means within 0.005, lowest 0.9576 |
| aperiodic-whole-brain-no-difference | reproduced | yes | Cell 39: p 0.334, 0.304 |
| aperiodic-fp-no-difference | reproduced | yes | Cell 42: p 0.477, 0.591 |
| peak-counts | not reproduced (assumed) | yes | Cell 45: one of four within tolerance |
| group-peaks-alpha-beta1 | reproduced | yes | Cell 48: reading (a) holds in both groups |
| table2-whole-brain-periodic-no-difference | not reproduced (assumed) | yes, weak evidence | Cell 51: beta bandwidth p 0.022 |
| fig2-fp-alpha-frequency-slower | reproduced (assumed) | yes | Cell 55: log odds 0.699, p 0.023 |
| table2-fp-other-periodic-no-difference | reproduced | yes | Cell 58: smallest p 0.518 |
| suppfig3-frontal-electrodes-drive | not reproduced (assumed) | yes, not firm | Cell 61: frontal p 0.161, parietal p 0.044 |
| alpha-slowing-outside-canonical-band | reproduced | yes | Cell 65: three in FP, four in frontal |
| supp-theta-power-increased | reproduced | yes | Cell 70: p 0.023 in both regions |
| supp-fp-beta1-power-decreased | partially reproduced | yes | Cell 73: log odds 4.344, p 0.480 |
| supp-other-relative-power-no-difference | reproduced | yes | Cell 76: smallest p 0.295 |
| supp-canonical-alpha-peak-slower | not reproduced (assumed) | yes, close to the line | Cell 79: p 0.081, 0.143 |
| whole-brain-alpha-difference-disappears | not reproduced (assumed) | yes, close to the line | Cell 82: p 0.081, 0.062 |
| fp-alpha-slowing-more-pronounced | reproduced | yes | Cell 85: 0.640 against 0.322 or 0.201 Hz |
| fig3-composite-lower | reproduced | yes | Cell 90: p 0.040 |
| fig3-fluency-lower | reproduced | yes | Cell 93: p 0.037 |
| table3-control-memory-no-difference | reproduced | yes | Cell 96: p 0.234, 0.292 |
| fig4-alpha-by-time-composite | partially reproduced (assumed) | yes | Cell 102: b 0.023, p 0.436 |
| fig4-simple-slopes | partially reproduced (assumed) | yes | Cell 105: -1 SD also significant, p 0.034 |
| fluency-no-interaction | reproduced | yes | Cell 108: p 0.957 |

**Assumptions.** Nine outcomes carry `assumed: true`. Each states its assumptions, and they are reasonable:
- **Welch over joined segments:** a 50% overlap has no effect inside a 2 s segment.
- **Both rest periods joined:** supported by the file length of about 120 s in the paper.
- **1 Hz grid:** the Methods state it, and the claims file makes it the main reading.
- **Influential participants kept:** the paper says only that they were "checked".

**Gap (minor).** One fit per channel also changes two of these outcomes, and the `deviations` do not list that choice. It makes suppfig1 not reproduced and fig4-simple-slopes reproduced (cell 111). The notes do mention both effects. The claims file names one fit per region as the main reading, so the choice itself is sound.

**Claims file.** I found no misreading of the paper.

## 2. Statements the numbers do not support

**Wrong**

1. **Cell 40, whole-brain aperiodic:** "The log odds are 0.90 and 1.46, of the opposite sign to the paper's -0.83 and -0.93, with intervals that include both."
   - Cell 39 gives the offset interval as -0.610 to 3.017, which excludes -0.832. Only the exponent interval includes the paper's value.
2. **Cell 43, FP aperiodic:** "The log odds are positive (0.59 and 0.83) where the paper's are negative, with intervals that include both."
   - Cell 42 gives the offset interval as -0.883 to 2.509, which excludes -1.045. Again only the exponent holds.
   - The record's notes do not repeat either sentence.
3. **Cell 63, suppfig3:** "With single segments the pattern is the paper's (frontal p = 0.017, parietal p = 0.180)".
   - Cell 61 prints a parietal p of **0.160**.
   - The record repeats 0.180 in its note. Its response says "Corrected the parietal p with single segments, given as 0.160, to 0.180", which replaced a right number with a wrong one.
   - **The error came from my round-1 report**, which gave 0.180. All three places should read 0.160. The outcome under that reading is unchanged.
4. **Cell 63:** "Two participants with two alpha peaks of nearly equal height decide it." The record says they "decide the outcome", and the README says the result "rests on two participants".
   - This is true of sub-041 only. Without sub-041 the frontal p is 0.025 (cell 62) and the frontal difference is the larger (0.56 against 0.46 Hz, computed from cell 62's table). The outcome is then no longer "not reproduced".
   - Without sub-009 the parietal p becomes 0.088, but the parietal difference is still the larger (0.42 against 0.38 Hz). Cell 111 prints N for "no sub-009".
   - sub-009 decides the parietal significance, not the outcome.

**Incomplete or loosely worded**

5. **Record, theta note:** "here they add to 1 (summed) or about 0.85 (integrals)". Cell 68 also gives 0.929 and 0.935 for summed power on the 0.5 Hz grid. These are the values nearest the paper's 0.962 and 0.941. Cell 71 has the same omission.
6. **Cell 112, wavelet step:** it names only the effects on fig2 and suppfig3. Cell 111 shows three more:
   - With no wavelet step, suppfig1 becomes not reproduced.
   - With no wavelet step, group-peaks becomes partially reproduced.
   - With the higher threshold and without sub-024, table2-fp-other becomes not reproduced.
   - The Summary's "changes two outcomes" is correct for the higher threshold alone.
7. **Cell 49:** it says reading (b) fails in the mTBI group. In the main reading it also gives a single peak in controls (cell 48). The record's note says this correctly.
8. **Cell 116:** "Its 56 mTBI participants are the sheet's 58 without 3116 and 3120." This is inferred from matching means (cell 28). The record's "match" is the right word.
9. **README:** "the notebook applies each criterion under every reading". Cell 111 does this for the EEG claims only, with summed power and the 8 to 12 Hz peak.

I found no other unsupported sentence in the "**Result:" conclusions, the Summary, the README or the record's notes.

**My round-1 reasons.** The record gives them in my words, shortened, with the problem numbers attached to the right claims. No reason is distorted. My report's 0.180 appears only in the author's response, not in the reason quoted from me.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Welch reading not justified | Resolved: reason in cell 22, dependence in cell 111 |
| 2. suppfig3 unstable | Resolved in substance: table and leave-one-out in cell 62. Corrections 3 and 4 above remain |
| 3. Table 2 beta bandwidth is weak evidence | Resolved: corrected p 0.133, leave-one-out p 0.010 to 0.042 (cell 52) |
| 4. sub-009 in the longitudinal models | Resolved: stated in cells 103 and 106 |
| 5. Uneven exclusion, and participant 3034 | Resolved: stated-criteria and 3034 runs added |
| 6. Singular fits | Resolved: intercept-only fit beside every reading |
| 7. Missing canonical variants | Resolved: cells 79, 82 and 85 |
| 8. Relative power definition | Resolved as "not recovered", with the omission in item 5 above |
| 9. VEOG as a 64th channel | Resolved: stated as a deviation, variants shown |
| 10. Wavelet replacement | Partly resolved: sensitivity shown, no MATLAB comparison |
| 11. sub-024 | Resolved: left out across all EEG claims (cell 111) |
| 12. Low power wording | Resolved: "not confirmed, and not contradicted" |
| Satterthwaite degrees of freedom | Resolved as far as possible: match an exact test on non-singular made-up data (cell 100). The real fits are singular, but normal-approximation p-values are nearly the same |

I was wrong to mark point 10 as not affecting a conclusion. The author showed that it can.

**What remains that bears on a conclusion**
- **Wavelet step and sub-024.** With a higher threshold, fig2 has p 0.097 and would be partially reproduced. Without sub-024 it holds under all three treatments (p 0.023, 0.045, 0.046). Only a comparison with MATLAB or HAPPE output would settle it. The notebook, record and README disclose this.
- **sub-024 and the canonical alpha claims.** Leaving it out moves one to partially reproduced and the other to reproduced. This is disclosed.
- **Fidelity to HAPPE as a whole.** It is still untested, and this is disclosed.
- **The four corrections in section 2.**

## 4. Findings rated `critical`

Two of the 16 findings are rated `critical`, numbers 1 and 2. No finding gives `versions` or `fixed_in`, so there is no version claim to check.

**Finding 1: sub-027 and sub-028 are one recording.**
- **Cell:** it names `finding-duplicate-recording`, which is cell 6.
- **Shown:** the two files have the same size and checksum, and 10 s of samples are identical. Both rows have Original_ID 3013, the same sex, age and group, and URSI M87138342 and M87138432. The sheet has 38432.
- **Not shown:** that sub-028 "also holds sessions 2 and 3". No cell prints this. Print it or drop the clause.
- **Rating:** `critical` is right. It is one recording deposited as two, and an analysis by participant_id silently counts a control twice. The shared Original_ID is a clue in `participants.tsv`, but nothing flags it as an error. The finding mentions it.
- **Versions:** cell 1 shows that 1.0.0 differs only in `CHANGES` and `dataset_description.json`, so the problem is in both snapshots. The finding could say so.

**Finding 2: participants 3020 and 3023 have identical EXAMINER scores.**
- **Cell:** it names `finding-duplicate-scores`, which is cell 8.
- **Shown:** all eight values are identical at session 1, one participant is mTBI and the other control, and four other tests of that visit differ.
- **Not shown in that cell:** the mapping to sub-032 and sub-031.
- **Inferred:** that one person's scores were entered for the other. The finding words this properly as "appear to have been".
- **Rating:** `critical` is right. Scores filed under the wrong person, in opposite groups, with no note in the files, fit the definition. The effect here is small: without both, fig3 composite has p 0.029 and fluency p 0.031, and no cognition outcome changes.
