# Verification report, round 2: Khazaei et al. (2024), multimodal-nback-music 1.0.0

Readings are written as in the notebook. I did not re-run the notebook or download the dataset. I rendered three of the supplement's figure images (Figures S1 and S3) to compare the performance curves.

## 1. Outcomes and assumptions

I agree with all 14 outcomes, judged on the criteria as written.

| Claim | Outcome | Agree | Basis |
|---|---|---|---|
| hai-music-differs | reproduced | yes | Cells 23, 25: 10/10 with impulses (b) and the whole-experiment median. Deconvolution gives 9/10, or 10/10 at both smaller penalties. |
| hai-music-medians-separate | reproduced | yes | Cell 28: 5/5 with (b), 4/5 with (a). |
| hai-load-calming-no-difference | not_reproduced | yes | Cells 23, 31: at least one participant below 0.01 in every row. |
| hai-load-exciting-p3-p4 | partially_reproduced | yes | Cell 34: best match 4/5. |
| hai-lower-exciting-p4-p5 | reproduced | yes | Cell 37: 4/4 negative with (a), (b) and (c), whole-experiment median. |
| hpi-1back-higher-than-3back | reproduced | yes | Cell 43: 10/10 in all four "2s" readings. |
| hpi-3back-higher-exciting | partially_reproduced | yes | Cell 46: 5/5 higher, 3 significant. |
| hpi-1back-music | reproduced | yes | Cell 49: 5/5 pattern in the main reading only. |
| hpi-elevated-exciting-except-p2 | reproduced | yes | Cell 52: criterion met. The exception for participant 2 is not found. |
| hbo-performance-highest-3back | reproduced | yes, fragile | Cell 57: 5 and 4, for decoder b / 2s / alignment a only. |
| hbo-performance-left-pfc | reproduced | yes, fragile | Cell 62: 4 and 4 with alignment (a). |
| hbt-energy-peak-exciting | partially_reproduced | yes, window-dependent | Cell 65: 3 of 4. |
| performance-trial-trends | partially_reproduced | yes | Cell 69: 5/5 partial, 0 full. |
| performance-drop-earlier-calming | not_reproduced | yes, but the measure is doubtful (section 3) | Cell 72: 0 and 1 of 5. |

**Assumptions.** All outcomes carry `assumed: true`. The assumptions are stated and reasonable, with these gaps:

- **Rise-time bound.** With reading (a), the fitted rise time is 1.50 s for subjects 3F, 4F and 6M (cell 20). That is the upper bound of the allowed range, so three of five fits are limited by the bound. The bound is stated, but not that it was reached.
- **Artefacts in participant 3's skin conductance.** The figure in cell 21 shows isolated, very brief spikes in 6M that are not physiological in shape. SCR peaks are marked on them. Cell 4 reports 0 bins interpolated for this subject. This bears on participant 3's HAI results.
- **Participant mapping.** Its support is partly circular. Cell 60 scores the mapping with the HbO reading that was itself the best match under that mapping. The mapping is still the most plausible one.

## 2. Sentences against the outputs

**Not supported**

1. **Cell 44, and the attempt record's notes for hpi-1back-higher-than-3back.**
   - Cell 44: "main reading: p from 1.5e-31 to 4.3e-06". Record: "p is 1.5e-31 to 4.3e-06".
   - Cell 43 prints 1.07e-34 for participant 4, exciting session. The range should be 1.1e-34 to 4.3e-06.
2. **Cell 11, and the answer-key finding.**
   - Cell 11: "The seventh 3-back block of the exciting session (block 15 of 16...)". The finding says the same.
   - Cell 3 prints the order `1313131313313131`. Its 3-back blocks are 2, 4, 6, 8, 10, 11, 13 and 15, so block 15 is the **eighth** and last.
3. **README, cell 76 and finding 1, on deoxygenated haemoglobin.**
   - README: "so the dataset holds no deoxygenated haemoglobin". Cell 76: "no deoxygenated haemoglobin is available". Finding: "so the dataset holds no HbR".
   - The outputs show only that no valid HbR *file* exists. The `tothb` files are present, and HbT = HbO + HbR, so HbR should be recoverable as `tothb` minus `ohb`. This was not tested.
4. **Cell 58: "the shared performance curve that the paper's figures show (the mean over participants)".**
   - The figures show one shared curve. That it is the mean over participants is a guess, which cell 54 words correctly as "probably".
   - The notebook's mean curve is not the paper's curve (section 3).

**Incomplete or loosely worded**

5. **Cell 67 and the hbt notes and response.** They say energy (a) would meet the full criterion "from 5 s after the first letter". Cell 66 shows it is already met from the first letter with the centred average, which is the main average (4 of 4, participant 3 calming).
6. **Cell 44: "So the finding stands without these problems, a little weaker."** With the first n trials left out, 9 of 10 is only "partially reproduced" by the criterion. The sentence should say so.
7. **README table: "HPI elevated in the exciting session except participant 2 | Reproduced under one reading".** Participant 2 is also elevated (+0.12, cell 52). Cell 53 says this, but the README does not.
8. **Targets "20 to 23%" (cell 5, cell 76, finding).** The 19.9% for exciting 3-back counts only code 4. It misses the five targets coded 1 in the miscoded block. Counting them gives 40/176, or 22.7%. The gap from 30% remains.
9. **README: "about 25 to 40 minutes".** The run printed 25.5 minutes. Nothing printed supports 40.

I found no other unsupported sentence in the Result conclusions, the Summary, the README or the notes. Statements about the content of Wickramasuriya and Faghih (2020a) could not be checked, because that paper was not supplied. `questions/khazaei-2024.yaml` was not supplied either.

**Round-1 reasons.** The attempt record gives all 14 in my own words, with `agrees: true` correct throughout. For the two HbO claims, my outcome qualifier was moved to the start of the reason, which is fair. The cell numbers in those reasons refer to the round-1 notebook and no longer match. The record should say so.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 shared performance curve | Partly resolved. A mean curve was run as a variant and a question raised. See below. |
| B2 HbT window edge | Resolved by cell 66, apart from the wording in item 5. |
| B3 missed responses | Resolved by cells 10, 69 and 72. My guess that misses cluster at trial 22 was wrong; they fall in the first n trials. |
| B4 deconvolution method | Resolved. Sparse deconvolution, a simulation and penalty variants were added. The rise-time bound remains. |
| B5 no single reading supports all results | Resolved by cell 75, the Summary and the README. |
| B6 printed r values | Resolved in the notebook (cell 57). The claims file header still says they were not read. |
| B7 participant mapping | Resolved by cell 60, with the circularity noted above. |
| B8 weak decoder fits | Resolved. They are flagged in cells 20 and 40, and participant 1's negative gamma1 is stated. |
| B9 autocorrelation | Resolved for HAI in the conclusion. For HPI, 0.85 to 0.92 is printed in cell 41 but not mentioned in the HPI conclusions. |
| B10 dataset discrepancies | Resolved. |
| C4 region map | Resolved by the label-distance check in cell 55. |
| C5 impulse plot | Resolved by cell 21, which exposes the 6M artefacts. |

**What remains that bears on a conclusion**

1. **The notebook's shared curve does not match the paper's, and this is not reported.**
   - Paper, read by eye from Figure S1, calming 3-back: starts near -0.2, minimum about -0.44 at trial 3, then rises to about +0.1.
   - Notebook mean (cell 69): starts at -1.30, minimum -1.53 at trial 2, then a plateau near -0.35.
   - Paper, calming 1-back: about 0.27 to 0.99 to 0.56. Notebook: -0.45 to 1.01 to -0.13.
   - The shared-curve variant therefore does not test the paper's actual correlation. Digitising the printed curve and correlating it with the HbO epochs would.
2. **The paper's own curve has the early 3-back dip.** This suggests the authors also counted the unanswerable first trials as wrong, or something close to it. It supports the main scoring over "first n", and the notebook should say so where it calls the HbO result fragile.
3. **The criterion for performance-drop-earlier-calming probably fails on the paper's own curves.**
   - By eye, the largest one-trial fall in the printed 1-back curves is at or near trial 22 in both sessions.
   - What comes earlier with calming music is the onset of the decline: after about trial 10, against about trial 18.
   - "Not reproduced" is correct on the criterion, but it is weak evidence against the paper.
4. **The claims file misreads or omits the following** (reported, not corrected):
   - It assumes one performance curve per participant, and counts participants for trends the paper shows on one shared curve.
   - It says the supplement's figures could not be rendered.
   - Its criterion for hpi-elevated-exciting-except-p2 does not test the stated exception.
5. **The 6M skin conductance artefacts** and the rise-time bound, as in section 1.

## 4. Findings rated critical

One finding is rated `critical`.

**Finding 1 (`dohb` files identical to `ohb` files).**

- **Shown by the named cell:** yes for the main statement. Cell 14 (`finding-dohb-equals-ohb`) prints matching hash prefixes and `identical: True` for all five subjects.
- **Not shown by the named cell:** the `ohb`–`tothb` correlations of 0.947 to 0.964. They are correct, but they are printed in cell 55. The finding should cite that cell too.
- **Overstated:** "so the dataset holds no HbR" (section 2, item 3).
- **Rating:** I agree with `critical`. The files hold one signal under another's label, and anyone loading only `dohb` would analyse HbO as HbR without warning. The likely workaround, `tothb` minus `ohb`, should be mentioned.
- **Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to check.

**A related rating to reconsider.** The answer-key finding is rated `major`. For the miscoded block that is defensible, because codes 1 and 2 are visible. The 26 other wrong keys per subject use the normal codes 3 and 4, and nothing in the files flags them (cell 9). By the definition given, that part is closer to `critical`, and I would split it into its own finding. The block number in this finding also needs correcting from seventh to eighth.
