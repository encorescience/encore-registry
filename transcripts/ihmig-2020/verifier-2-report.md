**Verifier report, round 2: Ihmig et al. (2020) on PHYSIONET:ecg-spider-clip 1.0.0**

The claims file lists 25 claims, and the attempt record has 25 outcomes: 3 reproduced, 2 reproduced resting on the assumption, 2 partially reproduced, 5 not reproduced and 13 blocked. Cell numbers below count from 0 in the re-executed notebook. They differ from my round-1 numbers because new cells were added.

### 1. Outcomes and assumptions

I agree with all 25 outcomes.

- **records-57: reproduced.** Cell 22.
- **table1-clip-based-observations and table1-subject-based-observations: reproduced, resting on the assumption.** Cells 25 and 27.
- **table5-hr1-two-level: partially reproduced.** Cell 35. Accuracy is within tolerance in 14 of 24 combinations. Kappa is at most 0.663, below the 0.702 floor.
- **table5-eda2-two-level and table5-hr2-three-level: not reproduced.** Cells 38 and 41.
- **table3-hr1-60s-bagged: reproduced.** Cell 47.
- **table3-hr2-60s-bagged: reproduced, seed-sensitive.** Cell 50. TLR is 76.28 under seed + 3000, below the 77.04 floor.
- **table3-hr1-60s-svm: partially reproduced.** Cells 53 and 54. The caveat on the kernel scale is in section 3.
- **kappa-bands: not reproduced.** Cell 63. EDA2 kappa is at most 0.438 and HR2 kappa at most 0.286, so the band test fails without the SB models.
- **fig6-roc-eda2 and fig7-roc-hr2: not reproduced.** Cells 57 and 60.
- **relevant-features: blocked (data missing).** Cell 66. The criterion is "at least four of six named features, and no RSP feature in more than two of five runs". Three runs give 4 of 6 named features if ties are counted and 3 of 6 if they are broken. BRNmean and BRavNN are each selected in two runs, so the two SB runs could break the RSP condition. The outcome cannot be decided without them, and blocked is right. It replaces my round-1 provisional partially_reproduced.
- **bagged-trees-most-suitable: blocked.** Cell 69. Bagged Trees is highest in 1 or 2 of the 3 runnable settings, so 1 to 3 of 5 is still possible.
- **The remaining SB claims, online-playback and literature-comparison: blocked.**

Assumptions:
- Every outcome marked `assumed: true` rests on taking the BIOFEEDBACK-REST trigger as 'low' and as the baseline. The record states this in full and cites the project page. It is reasonable, because it is the only rest in the files.
- table3-hr1-60s-svm also assumes a kernel scale of 1. This is now stated as an assumption, which is right.
- relevant-features and bagged-trees-most-suitable carry the same rest deviation but no `assumed: true`. Both are blocked, so this changes nothing.

### 2. Text the outputs do not support

1. **"Taking 'low' from part of the rest, or cleaning the beats, changes no outcome"** (Summary, cell 71). Cell 45 says the same ("changes no outcome"), and so do the record's round-1 responses ("no variant changes the outcome"). Cell 44, row 4, contradicts this for EDA2. With 'low' from the last 3 min, accuracy is 79.46, inside the 76.77 floor, while TLR and kappa fall outside. Under the claims-file rule that variant would give partially reproduced. Cell 45 and the eda2 notes report the numbers and call the variant a check, which is fair. The blanket "no outcome" sentence is wrong.
2. **table3-hr1-60s-svm.** Cell 55 says accuracy is within tolerance in 7 combinations, "all but one with standardized features". The record says "six of them with standardized features". In cell 53 all seven (rows 0–3 and 9–11) use scale (a), so both statements are wrong.
3. **Run times.** The README says the notebook "takes about 35 minutes". Cell 72 prints 44.9 min.
4. **Selection time.** The relevant-features deviation and its response say "the six selections took 24 min". Cell 66 prints 1980 s, about 33 min.
5. **online-playback, blocking reason.** The record gives `blocked_by: other`, and its response says not_runnable was changed to other. The notebook summary (cell 71) and the README table still say "not runnable".
6. **Data checks in the summary.** Cell 71 says record lengths and sampling rate "agree with the description". Cell 4 shows VP70's ECG at 92.54 samples/s, VP41's GSR at 91.59, and records up to 67.58 min. The same paragraph does mention VP70 and VP41, so this is overstated, not wrong.
7. **finding-undocumented-triggers.** The finding says OXYGEN-TRAININGS "spans the whole clip series in 38 subjects", and that HRV-TRAININGS starts and ends at 000203 in four subjects. Cell 14 prints the 38-subject count and the four subjects come from cell 4. The span and the 000203 times are shown only for VP02 and VP23.

Every other number I checked in the "**Result:**" cells, the Summary, the README and the record notes matches the outputs. These include the table1-sb three-level counts of 385 and 2305, the 15/56 and 45/56 rest-distance counts, the seed ranges, the AUC and FPR ranges, and the "6 to 10 / 11 to 17 / 19 to 24 points" in the methods_unavailable finding.

My round-1 reasons are restated faithfully but close to verbatim, not in the author's own words. Two small changes: the expected SB counts (392 and 2352) were dropped, and my section B and C points were merged into the per-claim reasons. Neither misstates them.

### 3. Round-1 points

Resolved:
- **Item 2, three-level SB counts.** Now computed in cell 30.
- **Item 3, kappa-bands.** Now decided in cell 63.
- **Item 4, tie rule.** Both rules and a second seed are shown in cell 66, and the outcome is now blocked.
- **Item 6, imputation.** Medians now come from the training fold inside `cv_scores`; I checked this in `spider.py`.
- **Item 7, beat rate and artifacts.** Cell 20 shows per-subject artifact rates and sampling rates, and cell 44 runs a cleaned-beats variant.
- **Item 8, clock check.** The wording now says alignment is supported when pooled and not per subject (cells 7 and 71).
- **Item 9, NaN clip means.** Cell 19 shows no clip mean is NaN.

Remaining, bearing on a conclusion:
- **Item 1, the rest.** This is addressed as far as the data allow: the project-page quote, per-subject distances in cell 19, and within-rest variants in cell 44. The not-reproduced outcomes stay conditional on it. The "changes no outcome" text in section 2, item 1 needs correcting.
- **Item 5, kernel scale.** Cell 54 runs the scale sweep only under beat-to-beat HR and NN50 by successive differences. The best THR is 75.60 at scale 0.5, 0.18 below the 75.78 floor. At scale 1, the resampled-HR and NN50-as-printed readings already raise THR from 71.4 to as much as 73.8 (cell 53). A combination of scale 0.5 with those readings could therefore cross the floor and give reproduced. "The outcome does not depend on the kernel scale" (cell 55 and the record) is not established.

### 4. Critical findings

No finding in the attempt record is rated `critical`. The findings are major, major, minor, minor, minor and minor, plus two without a severity (methods_unavailable and paper_inconsistency).

The closest candidate is finding 2, finding-rest-in-exposure-record, rated major. It argues that a trigger labelled BIOFEEDBACK-REST is not the biofeedback-session rest. Cell 10 shows the files reveal this: the rest is 83 to 235 s after the last clip, with timestamp steps of at most 3 s. It is also unclear whether the label or the paper is wrong. So it is not a case where nothing in the files shows it, and major is right.

Finding 4, finding-file-lengths, includes VP70's ECG at 92.5 samples/s. That could amount to signals on different clocks, but the file lengths show it (cells 4, 12 and 20), so minor is acceptable.
