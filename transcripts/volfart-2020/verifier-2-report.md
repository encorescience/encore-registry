**Round 2 verification: Volfart et al. (2020), DRYAD:m8t391m version 55448**

I took counts from the claims file (39 claims) and the attempt record: 26 reproduced, 4 partially reproduced, 0 not reproduced, 9 blocked. Ten outcomes are marked `assumed: true`. Cell numbers are those of the current notebook. `docs/protocol.md` was not in my materials, so I could not check any rule it sets. I did not download the data or re-run the notebook.

## 1. Outcomes and assumptions

I agree with all 39 stated outcomes. One needs a caveat, `exp2-roi-noise-equal`.

| Claims | View |
|---|---|
| 19 reproduced without an assumption | Agree. Cells 21, 23, 25, 27, 29, 33, 46, 48, 50, 54, 55 and 61 meet the criteria under every reading run. `exp2-unexplained-share` needs only one reading, and the ratio of means meets it (cell 54). |
| `exp2-harmonic-range`, partial | Agree. Oddball harmonic 2 has Z = 1.93 and 1.74 (cell 39). |
| 9 blocked | Agree. `exp2-task-equal` is `metadata_insufficient` (cell 8); the eight SEEG claims are `data_missing` (cells 10, 11, 13). |

| Assumption | Claims | Stated | Reasonable |
|---|---|---|---|
| Amplitude doubled | `exp1-roi-middle-lower`, `exp1-base-roi`, `exp2-scalp-face-name-larger`, `exp2-base-face-only-larger` | Yes, with the partial outcome if undoubled | Yes. All 12 printed means fit it (cells 27, 35, 46, 59). In Letswave 5 the doubling depends on options the user sets, as the claims file says. |
| Z-score bins 2 to 12 | `exp1-individual-significance`, `exp2-scalp-harmonics-by-condition` | Yes, with the other outcome | Yes. The SEEG Methods use these bins, and they return the printed range 2.59 to 11.60 (cell 31). |
| Single left-right pair, uncorrected | `exp2-face-only-right-lateralized` | Yes, with the partial outcome if corrected | Yes. It gives the printed p = 0.028 (cell 50, Bb). |
| 128 channels | `exp2-base-harmonics` | Yes, with the partial outcome for the ROI electrodes | Yes, by the wording of Experiment 1. |
| Codes 8 and 9 | `exp1-task-and-recognition` | Yes | Yes (cell 6). The missing questionnaire alone keeps this partial. |
| Noise around 0.571 Hz alone | `exp2-roi-noise-equal` | Yes | Yes as a reading, but see below. |

**`exp2-roi-noise-equal`.** I keep "partially reproduced" as a judgement.
- The criterion requires all three conditions to have p of at least 0.05 and defines no partial outcome.
- Under the adopted reading, all four versions fail in Face Only and Name Only (cell 52). Applied strictly, that is not reproduced.
- The record says the partial label is its own, and gives the "reproduced" outcome of the other reading. It does not give the strict "not reproduced" outcome.
- The "around the identity-oddball frequency" wording quoted from the S1 Fig legend describes Experiment 1 and the SEEG. For the Experiment 2 scalp data the legend says only "the mean standard deviation of the noise".

**Claims file.** I found no misreading of the paper that changes a test.

## 2. Sentences against the outputs

The numbers in the "Result" conclusions, the Summary, the README and the outcome notes match the printed outputs. These sentences are not supported, or not fully:

1. **Cell 44:** "Most are higher than the paper's printed levels imply."
   - By my count, 13 (Zb) or 14 (Za) of the 29 values with a printed level exceed it, so "many" is right. The rest agree, except one that is lower.
   - My round-1 report made the same overstatement, and the record repeats it under `exp1-scalp-harmonics`.
2. **Cell 56:** the mean of ratios is described as "being driven by participants with a small Face Name response". No participant's ROI values or ratios are printed (cell 54).
3. **Finding 1:** "the headers give zero sequences". Cell 10 takes the sequence count from the `.mat` array. No header count is printed.
4. **Finding 2, cells 12 and 66, README:** P6 holds the "first" 14.9 s of each sequence. Cell 11 shows the length and sampling rate, not where the segment starts.
5. **Finding 4:** "The list is also stored once per averaged epoch, so every event appears several times." The cited cell 8 does not show this. Cell 6 shows it for one Experiment 1 header (64 stored, 8 distinct). Cell 7's "Every list is stored several times over" has the same gap.
6. **Finding 9:** "The header lists a channel selection". No cell prints this. Cell 18 prints only the low-pass step.
7. **Finding 7, cell 19:** "The data do not settle which is right."
   - The notebook does not print the neighbouring contacts on TB' of P1 and TM' of P2, which could show which position fits each electrode.
   - It uses that reasoning for TM4 of P6 (cell 17).
8. **Cell 66:** "every reading where it does not". Cell 0 says detail A was run only as reading (a).
9. **Cell 66:** "every repeated-measures ANOVA prints both p-values". Two-level effects print one (cells 50, 54, 61). No correction applies to them, so the conclusion stands.
10. **README table:** the fixation-cross row does not say that it rests on an assumption, although the record marks it `assumed: true`.
11. **Record, response on `exp2-task-equal`:** it "prints … the order of the 12 sequences". Cell 8 prints this for 3 of 20 participants.

**My round-1 reasons.** All 39 are stated faithfully. Thirty-three are verbatim. The other six add condensed text from my problem list, marked by problem number, without changing the meaning. My one disagreement is recorded as `agrees: false`.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. P6 Z-scores at the wrong frequencies | Resolved. The table and the statement on TM'2 and TM'3 are gone. Cell 64 uses the right bins, and no conclusion is drawn from it. |
| 2. Noise claim depends on the reading | Resolved in the outcome. The strict outcome is still unstated (section 1). |
| 3. `exp2-scalp-harmonics-by-condition` changes with the bins | Resolved. Stated as an assumption with both outcomes. |
| 4. Whole-scalp Z-scores differ from the paper | Addressed in cells 43 and 44. The cause remains unknown, and "Most" needs correcting. |
| 5. Microvolt claims depend on the scale | Resolved. |
| 6. Header fields not shown | Resolved. Cell 8 compares 761,903 values per condition, and none differ. |
| 7. SEEG low-pass filter | Resolved (cells 18 and 19, finding 10). |
| 8. ICA step in all headers | Resolved (cells 5 and 7, finding 11). |
| 9. Exchanged coordinates | Reported (finding 7). See item 7 in section 2. |
| 10. Mauchly's test at 0.05 | Resolved. Stated in cell 66. |
| 11. Author's statements visible in round 1 | Disclosed in the record. |

**What remains that bears on a conclusion**

1. **`exp2-roi-noise-equal`:** the record should say that the adopted reading, applied strictly, gives "not reproduced".
2. **`seeg-pure-face-name` and `seeg-atl-responsive-contacts`:** the blocked outcomes stand, but the notes omit a relevant result.
   - In cell 63, P'2 to P'5 of P3 meet the paper's definition of a "pure" response. Face Name Z is 3.24 to 4.24, both controls are below 3.1, and the subtraction is 2.05 to 2.77.
   - The notes say only that these contacts pass in Face Name, and that the dataset does not say whether the paper counted them.
   - The paper gives evidence on this. Its Discussion calls the temporal pole "anterior to the ATL in our study", and its Methods list of ventral ATL regions does not include the pole. That would exclude these contacts if P' is a temporal pole electrode.
   - "Temporal pole electrode" is the author's inference from coordinates and should be labelled so.
   - C'14 (-64, -20, -13) remains open. It lies near TM'11 of P5, which the paper counts as ATL. It is not pure (subtraction 1.25).
3. **Whole-scalp harmonics:** no variant recovers all the printed levels. This limits confidence in the two partial outcomes, `exp2-harmonic-range` and `exp2-scalp-harmonics-by-condition`.

## 4. Critical findings

No finding is rated `critical`. Of the 19 findings, 5 are `major`, 6 are `minor`, and 8 concern the paper or its methods and carry no severity. None gives `versions` or `fixed_in`.

I would not raise any to `critical`:
- **Empty SEEG files and cut P6 files (findings 1 and 2):** `major` is right. The empty arrays, and P6's header sampling rate with its sample count, reveal the problem.
- **Exp. 2a event lists without condition (finding 4):** `major` is right. It blocks a claim, and the identical lists are visible on comparison.
- **Exchanged coordinates (finding 7):** `minor` is acceptable. It concerns two contacts in patients with no signal, and the outputs do not show whether the paper or the files are wrong.
