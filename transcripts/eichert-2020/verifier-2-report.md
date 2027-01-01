# Verifier report, round 2: Eichert et al. 2020, `eichert-2020-01`

Cell numbers are 0-based indices in the notebook as handed over this round. I did not download the data or re-run the notebook.

The claims file has 41 claims, and the attempt record has one outcome for each, in the same order:

| Outcome | Claims |
|---|---|
| reproduced | 28 |
| partially reproduced | 7 |
| not reproduced | 4 |
| blocked | 2 |

The README table and the notebook summary agree with the record on all 41.

## 1. Outcomes and assumptions

**I agree with all 41 outcomes.** None has changed since round 1. These depend most on a choice or a narrow margin:

- **`clean-no-interaction`, not reproduced (cell 135).** The plain patch mean that the Methods and criterion name gives p = 0.023. The authors' table, the central vertex, the Gaussian weights and dropping sub-19 instead of sub-16 all give p > 0.06. The outcome follows the criterion but is fragile.
- **`lda-larynx-accuracy`, reproduced (cell 141).** It passes by one maximum, and only on the fitted data.
- **`fig4c-boundary-more-ventral-right`, partially reproduced (cell 96).** Of the 144 combinations, 45 give not reproduced.
- **`fig1c-breathing-shape`, not reproduced (cell 23).** This relies on reading the criterion's partial rule as needing one difference to hold under both readings. That is the natural reading, and the notes now say so.

**Assumptions.** Six outcomes carry `assumed: true`. Each assumption is stated in the record and in the conclusion cell.

| Claim | Assumption | Reasonable? |
|---|---|---|
| fig2a-vocalization-two-regions | nearest local maximum, O2 (b) | Yes. It favours a match, and the (a) result is given. |
| tables1-vocalization-peaks | same | Yes, same caveat. |
| tables1-vowel-peaks | same | Yes. Reading (a) would be not reproduced, and this is stated. |
| figs1-vowel-gyral-is-breathing | gamma response; "weaker" means lower height | Yes, but the record overstates the effect of the double gamma (section 2, item 3). |
| figs2-cerebellum-larynx | two local maxima in one cluster count as two representations | Yes. |
| fig4c-boundary-more-ventral-right | profile settings | Yes as a stated choice. The 95% width gives a partial outcome most often (22 of 24). |

No other outcome needs the flag. Taking sub-16 as the excluded subject is well supported by cells 18 and 123, and it is listed as a deviation. Two outcomes would change if sub-19 were dropped instead, and no conclusion says so:
- `clean-no-interaction` would have p = 0.064.
- `lda-larynx-accuracy` would be 0.824, 0.794 and 0.809 under the three readings, all below 0.846.

**Claims file.** I found no misreading of the paper that changes an outcome. Two criteria still leave a rule open:
- `figs1-vowel-gyral-is-breathing` does not say how to combine its readings or what "weaker" means.
- `fig1c-breathing-shape` leaves its partial rule implicit.

## 2. Sentences the numbers do not support

Everything not listed here matches the printed outputs, or is a statement about method, code or the paper that no output prints.

**Bearing on how a conclusion is explained**

1. **Cell 136, the record's notes and its response for `clean-no-interaction`.** "No few maxima drive the result".
   - Cell 135 shows that giving 10 of 128 maxima the authors' values moves p from 0.024 to 0.067.
   - Leaving out one maximum (sub-01, left lip) gives p = 0.063.
   - The same sentence in the notebook reports these numbers, and they contradict its opening. It should say that a few maxima are enough to change the result.
2. **Cell 136 and the notes.** "The cause of the difference was traced." The response says "the mismatch is traced".
   - Cell 104 shows that a fitted Gaussian matches better (r 0.998 against 0.993). It does not show how the authors made their values.
   - Cell 105 itself says part of the gap remains. "A likely cause was found" is what the output supports.
3. **Record, `figs1-vowel-gyral-is-breathing`, deviations.** "With the double gamma the outcome would be partially reproduced."
   - In cell 61 this holds only for the counts (7 to 5).
   - In the group map the double gamma is still higher against breathing only (4.33 against 3.81).
   - Cell 62 words it correctly ("by the counts"). The same limit applies to "The choice changes the outcome of figs1-vowel-gyral-is-breathing only" (cell 148 and finding 15).
4. **Cell 91, the notes and the response for `reliability-across-tasks`.** "Displaced maxima drive the two ventral medians."
   - Removing those subjects does lower both medians (cell 90).
   - Starting from the authors' own task 1 maximum, however, raises the right ventral median to 14.1 mm (15.1 with the double gamma). The left falls to 6.1 mm.
   - The statement is supported on the left and doubtful on the right. This variant is printed but not mentioned. The outcome does not change.

**Minor**

5. **Cell 85 and the notes.** "the left hand is largest (11.2 mm) and the left ventral larynx third (9.6 mm)". It is third within the left hemisphere only. Over all ROIs and hemispheres, which the criterion uses, it is fourth, behind the right lip at 9.7 mm (cell 84).
6. **Cell 88 and the notes.** "No lip or tongue maximum is below threshold with the gamma response". This is true for the authors' sulcal labels. With Destrieux, the version named in the sentence before, one right lip and one right tongue maximum are below (cell 87).
7. **Cell 139 and the notes.** "without R2* the order is the same". The ventral larynx stays first, but lip and tongue swap places (cell 138: 1.159 and 1.155 with R2*, 0.118 and 0.124 without).
8. **Cell 105.** "The difference is spread over whole maxima, in all four maps at once". I correlated the differences listed in cell 104. MT, R1 and T1w/T2w move together (r 0.52 to 0.60), but R2* hardly follows them (r 0.10 to 0.38).
9. **README.** "it is weaker for the two cerebellar larynx representations and for the vowel count map". This leaves out `fig2a-vocalization-two-regions`, which is partial with the double gamma under the adopted reading (cell 147). Cell 148 does list it.
10. **README.** "about 9 GB of memory". The notebook prints only 2.92 GB for the main process (cell 1). The 9 GB figure comes from a comment in `larynx.py`.
11. **Record, response for `fig2a-vocalization-two-regions`.** "The conclusion and notes now ... say that reading (b) favours a match." The conclusion (cell 29) says it. The notes do not.
12. **Record, notes for `figs1-vowel-gyral-is-breathing`.** "The question is put to the authors in the findings." The findings ask about the response function (15). The contradiction between Results and Discussion is recorded as an inconsistency (10), not put as a question.

**My round-1 reasons.** All 41 are in the record in my own words; I compared them with `round-1-report.md` by script. The record's summary of my round-1 review is accurate.

## 3. Round-1 points

| # | Point | Status |
|---|---|---|
| 1 | z-score mismatch | Largely resolved: full table, fitted weighting and a question to the authors. The wording needs items 1 and 2 above. |
| 2 | Deposited maps decide | Resolved: cells 0, 146 to 148 and each conclusion. README gap in item 9. |
| 3 | O2 reading | Resolved: both readings given and the assumption flagged. |
| 4 | SMA masked before clustering | Resolved: the single voxel is its own cluster in the unmasked map (cell 64). |
| 5 | SMA hemisphere | Resolved: left and midline maxima added. |
| 6 | Central vertex | Resolved, apart from the rank in item 5. |
| 7 | Sulcal ROI | Resolved: deviation stated, Destrieux counts given. |
| 8 | Boundary settings | Resolved: labelled as assumptions and varied. This corrects my round-1 view that the outcome was stable, and my remark that T1w/T2w goes the other way "throughout". |
| 9 | FSL replaced | Stays as a stated limit. The z = 3.49 caveat is added. |
| 10 | Count-map resampling | Stays as a stated limit. |
| 11 | `regions_of` output | Resolved: cell 81 now prints size 0 and "separate: None". |
| 12 | Clock check | Resolved: 40 of 40 runs favour the stated origin on condition differences. Sub-14 and sub-18 rest on the volume counts and README, as stated. |

**Other requests from round 1**
- The registration figure and per-run contrasts (cell 7) show no gross misalignment in any subject or run.
- The list of distant maxima is in cell 8.
- lmerTest and emmeans were still not run. The model gives F values within 3% of all six printed ones on the authors' z-scores (cell 106), which is adequate support.

**What remains that bears on a conclusion**
- `clean-no-interaction`: correct items 1 and 2, and say that the excluded-subject choice also changes the result.
- `figs1-vowel-gyral-is-breathing`: limit the double-gamma statement to the counts.
- `reliability-across-tasks`: report the variant that starts from the deposited maximum.
- `lda-larynx-accuracy`: say that the excluded-subject choice matters.

None of these changes an outcome.

## 4. Critical findings

**No finding is rated `critical`.** Eight findings carry a severity: 1 to 4 are `major` and 5 to 8 are `minor`. None gives `versions` or `fixed_in`.

I would not raise any of them to critical:
- **Finding 1 (event clock): `major` is right.** Cell 10 shows what it states: 625 and 775 volumes against 600 and 750, and 35 of 40 and 40 of 40 runs. The README's instruction to discard 25 volumes and the volume counts both reveal the offset, so the files do show it.
- **Finding 3 (sub-16's maps): `major` is right.** Cell 18 shows that sub-16 has no rows in the value table and that its maps are deposited without a flag. It does not show the blur itself, which rests on the paper.
- **Finding 4 (no subject column): `major` is right.** Cell 18 shows r = 0.991 when matched against 0.311 in numerical order. The missing column is evident to a user.

Findings 12, 13 and 14 (paper and code) name no cell. For finding 13, cells 12 and 23 show the sub-06 block order and its small effect, and could be cited.
