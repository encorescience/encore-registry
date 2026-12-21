**Verifier report, round 2: Braunwarth & Ferdinand (2026) on OSF:qm37x**

**1. Outcomes**

The claims file has 21 claims, and the attempt record gives an outcome for all 21: 10 tested and 11 blocked.

| Claim | Agree? | Assumption (`assumed: true`) stated and reasonable? |
|---|---|---|
| sample (partially reproduced) | Yes. Cell 41: 26/23 hold only by construction; older sex 14/9 against 9/14. | Yes. It is stated in the deviation, and the exact match is unique (cell 22). |
| cognitive-tests (reproduced) | Yes. Cell 44: the available sample gives t = −7.17 / 8.95, both within tolerance. | Not marked, correctly: the result does not rest on the reconstruction. |
| acc-learning-block (reproduced) | Yes. Cell 47: F = 180.51 (III) / 183.28 (II). | Yes. Cell 38: 10 of 15 near-tie samples reproduce. |
| acc-feedback-condition (reproduced) | Yes. Cell 50: 78.34 / 73.73, and the available sample is also within tolerance. | Yes. Cell 38: 9 of 15. |
| acc-age-interactions (partially reproduced) | Yes. Cell 53: three-way F = 4.20, outside 4.63–5.65. | Not marked, correctly: all 15 near ties and the available sample give P. |
| acc-blocks-within-groups (reproduced) | Yes. Cell 56: 8/8 increases significant, 4/4 LB3–LB4 not significant. | Not marked, correctly: all 15 give R. |
| acc-age-by-block (partially reproduced) | Yes. Cell 59: 7/8, with strong LB2 at p = 0.044. | Yes, but it is the weakest outcome: 12 of 15 near ties give *not reproduced* (cell 38). It is clearly disclosed. |
| rt-age (reproduced) | Yes. Cell 62: F = 46.47. | Yes. 12 of 15 reproduce. |
| rt-learning-block (partially reproduced) | Yes. Cell 65: LB3–LB4 p = 0.067. | Yes. 4 of 15 reproduce in full. |
| rt-feedback-condition (partially reproduced) | Yes. Cell 68: Age × Condition F = 13.57; older t = −9.49. | Yes. 1 of 15 reproduces. |
| 11 FRN/P3b claims (blocked, data_missing) | Yes. Cell 20: 0 `.vhdr` and 0 `.vmrk` files. | Not applicable. |

**2. Text against outputs**

Almost every sentence is supported. The exceptions:

- **Cell 63 and the record's rt-age notes:** "3 (those dropping older 357 and 360) give the effect with F above it". Cell 38 never prints the rt-age F for the near-tie samples, so "above" is not shown. The P labels are shown.
- **Cell 71 (Summary):** "the other behavioural outcomes differ on some of them, most of all acc-age-by-block (12 of 15 not reproduced) and rt-learning-block (4 of 15 reproduced)".
  - Cell 38 shows acc-feedback-condition differing on 6 of 15 and acc-learning-block on 5. Both are more than rt-learning-block's 4.
  - The same "most of all … rt-learning-block" wording appears in the record's methods_unavailable finding.
- **Record, sample notes and the first-language finding:** "The older group's languages (23 German) match."
  - Cell 27 prints 21 German for the older group.
  - 23 needs the assumption in cell 28 that questionnaire rows 168 and the second 357 are participants 368 and 375. The notes and the finding leave that caveat out.
- **Cell 19:** "at most 27 … the level that chance coincidences reach". The printed background is 2.09 per bin, far below 27. The only support for "chance" is the median over channels (22).
  - Two channels (30 and 37) peak at the same offset, −202.16 s.
  - This does not change the blocking, which rests on the missing header and marker files, but "chance level" is not quantified.
- **README:** "every analysis is also … re-run on the 15 samples within 0.1 of Table 1". Cell 38 re-runs the 8 behavioural claims, not sample or cognitive-tests. This is a minor overstatement.
- **Record, acc-age-by-block notes:** the sentence "The criterion judges the absence part at uncorrected p" appears twice in a row. This is editorial only.

My round-1 reasons are restated faithfully in the record's `verifications`. Some are trimmed: the frn-age reason drops the wiki detail, and the P3b reasons are generalised. None is distorted.

**3. Round-1 points**

Resolved:
- **Problem 1:** sample robustness is now tested in cell 38.
- **Problem 2:** the circular t is acknowledged in cells 23 and 45.
- **Problem 3:** the reversed sex counts are a new finding, with the swapped-column explanation in cell 25.
- **Problem 4:** the float32 layouts are excluded and explained in cell 16.
- **Problem 5:** cell 59 now judges the nulls at uncorrected p in every row.
- **Problem 6:** the leftover template conditions are removed.
- **Problem 7:** the criteria are followed as written. This is a claims-file matter, not a misreading of the paper.
- **Section C:** the first-language check was added (cells 27–28), and the event-channel check was run on 301.eeg (cell 18).

Remaining points that bear on a conclusion:
- Six behavioural outcomes rest on the exact-match sample. The sharpest case is acc-age-by-block, which is not reproduced on 12 of the 15 near ties.
  - The choice is reasonable: the match is unique, the Welch df agree with the paper's, and 305 is the only participant coded 3 (divers).
  - It is disclosed and marked `assumed`.
  - The first-language check cannot tell the exact match from its near ties (cell 28).
- Only 1 of the 53 EEG files was checked for an event channel. This does not affect the blocked outcome, because the header and marker files are missing either way.

**4. Critical findings**

No finding in the attempt record is rated `critical`. The ratings look right to me:
- Missing EEG header and marker files: major.
- Undocumented exclusions: major.
- Reversed sex counts, questionnaire ID errors, `fbvalence` and first language: minor. All of these are evident from the values, and none feeds a tested claim.
