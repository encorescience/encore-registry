# Round 2 verification, atanas-2023-01

I checked the executed notebooks, helpers, README, claims file and attempt record. I also read the authors' notebooks at the pinned commit for three numbers they print. I did not download recordings or re-run anything.

## 1. Outcomes

The claims file and the attempt record both hold 99 claims: 58 reproduced, 21 partially reproduced, 11 not reproduced, 9 blocked. The README and both summary tables match the record on every claim.

**I agree with all 99 outcomes under the record's rule that the claim's own seed decides.** These need a comment:

| Claim | Comment |
|---|---|
| fig7-heat-encoding-change | Agree with partially reproduced. The criterion does not cover "percentages match, test fails" (p = 0.12), so the grade is the author's reading. The notes say so, but `assumed: true` is missing. The authors' own notebook prints 34.7% against 24.4%, p = 0.021. |
| fig4bc-head-steering-antagonism | Agree. The criterion defines no partial case, and this is flagged as assumed. |
| fig4a-long-timescale-classes | Agree, narrowly. AVK is at 11.1 s over all fits and 9.8 s over encoding fits. |
| figs6d-cell-types | Agree by the seed rule only. Three of five seeds give not reproduced. |
| fig6b-changing-interconnected, fig6i-co-change-connected | Agree by the seed rule only. Three and four of the five seeds, respectively, give reproduced. |
| fig6-encoding-change-neuropal | Agree. The pooled 26.3% is at the edge; the mean of animals, 25.5%, is safer. |
| fig7de-transient-responses, fig7f-persistent-activity | Agree as the criteria are written. Neither rule separates the stimulus from chance at class level, and the text says so. |
| figs2a-calibration | Agree with blocked. The stated reason is that Julia is not installed, which could be changed, so this is a choice of effort more than a hard block. |

**Assumptions.** The 20 outcomes marked `assumed: true` state their assumptions, and I find them reasonable. These outcomes also rest on a bound or measure the paper does not give, but are not marked:
- figs2f-nonencoding-active: "more than half". The same bound is marked in fig1f.
- fig4a-variability-index: the median as cut.
- figs5e-generalization: correlation as the score.
- fig5h-variable-interconnected and fig6b: the 95th percentile.
- fig6fg-synchronous-changes: "most" animals.
- fig7-stereotyped-changes: the quarter-of-fits rule.
- figs7e-sharp-at-stimulus: the 200-point rise as sharpness.
- fig7j-uncoupled-from-feeding: the definition of a bout.
- fig7-heat-encoding-change: as above.

## 2. Sentences the outputs do not support

**Numbers that differ from the printed output.** They involve the UMAP embedding or the hierarchical fits, so they probably come from an earlier execution. None changes an outcome.

| Where | Text | Output |
|---|---|---|
| SWF415 cell 101 and record, fig3b | "R2 0.53", "lies 10 degrees from it" | Cell 100: 0.54 and 12 degrees |
| Record, fig3b | "10 to 12 degrees, and 29 to 31 degrees" | Cell 100: 9 to 12, and 28 to 33 |
| NeuroPAL cell 80 and record, fig4a-variability-index | "AIM has percentile 24, 24, 51, 21 and 25" | Cell 79: 24, 24, 52, 21, 27 |
| Record, same claim, deviation | "4 of 95 class fits reach the limit" | Cells 22 and 24: 2 |
| Record, response on same claim | "4 of 95 fits still reach it"; "more than 0.1 in 10 classes" | Cell 24: 2 fits and 9 classes |
| NeuroPAL cell 121 and record, fig6a | "Spearman rho = 0.33, p = 0.008"; third seed "0.30", "0.015" | Cell 120: 0.32, 0.0089; 0.31, 0.0141 |
| NeuroPAL cell 178 and record, figs7h | "Pearson r = 0.61, Spearman rho = 0.58" | Cell 177: 0.60 and 0.57 |
| Record, figs7h | "0.52 to 0.61 and Spearman rho 0.51 to 0.58" | Cell 177: 0.52 to 0.60 and 0.51 to 0.57 |

**Statements that are too broad or incomplete.**
- Cell 0 of both notebooks says "Every fit is repeated under five seeds". This is not so for:
  - the SWF415 heat fits (SWF415 cell 7), on which figs7e rests;
  - the NeuroPAL cross-validation (cell 35 says so);
  - the control variants with seed +1000 only (SWF415 cell 36, NeuroPAL cell 189).
- The README sentence "Each outcome that depends on the fits is tested under five seeds" has the same problem for figs7e, where only the unstimulated animals are reseeded.
- fig6fg and figs6e: animal 2022-04-05-01 has identical values at every seed (NeuroPAL cells 129 and 132), because its fit is run once in cell 34. Only seven of the eight animals are reseeded.
- NeuroPAL cell 0: "The posterior half-decays agree with those the authors deposited (r = 0.95 for encoding fits)". That number is printed for the SWF415 animals only (SWF415 cell 7).
- README: "the neuron labels name the same classes as the deposit". NeuroPAL cell 6 gives 3,318 of 3,321.
- Record, fig6-encoding-change-neuropal: "The fifth pooled value is above the bound of 26.4%". The fourth is too, by a hair (407 of 1,541 = 26.41%, cell 117).
- SWF415 cell 117: "c_v and c_h were at 13 and 15%". Round 1 gave 13.6 and 15.2, so 14 and 15.

All other sentences I checked in the conclusions, summaries, README and notes match the outputs. The statement that the authors' notebook prints 30.7% for SWF415 is correct (CePNEM-auxiliary cell 22), as is 24.4% for NeuroPAL (CePNEM-plots cell 39).

**My round-1 reasons.** They are stated in my words for all 99 claims, with the numbered problems merged in. For six blocked claims the reason reads only "As above", which has lost its reference. It should read "Behavioral assay, not deposited".

## 3. Round-1 points

| Problem | Status |
|---|---|
| 1, change denominator | Resolved. Headlines now use the authors' denominator, with counts per animal. |
| 2, SMB circularity | Resolved. SMB is excluded and a non-circular test by label shows no opposition. |
| 3, GFP control | Resolved. |
| 4 and 5, non-specific rules | Resolved. A pretended-stimulus control was added for problem 4, and the limits are stated for both. |
| 6, animals in Fig. 2B | Resolved. |
| 7, ROI match score | Resolved. Stated as untested, with the reason. |
| 8, sampler calibration | Resolved for the behavior coefficients and s (9.5 to 10.3%). The residual size is still too narrow (13.6%), and this is disclosed. |
| 9, wrong-behavior control | Resolved. |
| 10, hierarchical convergence | Resolved. Two fits remain unconverged, and the spread collapse in ALA is disclosed. |
| 11, slope definition | Mostly resolved. Forwardness correlates at 0.995 with the authors' values but has a median ratio of 0.12 (NeuroPAL cell 26). No text mentions this. Signs are unaffected. |
| 12 to 15, 17, 18 | Resolved. |
| 16, number of seeds | Partly resolved. See the first point below. |
| 19, claims file | Open. The claims file is unchanged, and the record says the points are with a reader. |

**What remains that bears on a conclusion**

1. **The four further seeds are not like-for-like with the claim's seed.**
   - They use 150 kept steps per chain against 500, and they differ from it in one direction. The claim's seed is the lowest of the five on each count below.

   | Count | Claim's seed | Further seeds |
   |---|---|---|
   | SWF415 encoding neurons | 1,151 | 1,169 to 1,181 |
   | NeuroPAL encoding neurons | 1,499 | 1,525 to 1,541 |
   | NeuroPAL changing neurons | 394 | 403 to 408 |
   | Heat change | 33.1% | 35.1 to 37.0% |

   - Fewer samples may make the tests more permissive. I have not shown that this is the cause.
   - Sentences such as "The four further seeds would give reproduced" may therefore reflect chain length as well as seed noise. The record lists the shorter chains as a deviation but does not note the shift. The comment in `worms.py` (`short`) speaks only of a larger spread.
   - This matters most for fig7-heat, fig6i, fig6b and figs6d. One further seed at full chain length would settle it.
2. **`assumed: true` is missing** on fig7-heat-encoding-change and the others listed in section 1.
3. **The stale numbers in section 2** should be updated from the current outputs.
4. **Claims file.** fig2b-conjunctive and fig2b-encoding-fraction still omit the Methods' exclusion of animals without feeding variance for Fig. 2B. fig6-encoding-change-swf415 still does not say which correction defines "encode in at least one half". fig7-heat-encoding-change does not say how to grade matching percentages with a failed test.

## 4. Findings rated critical

Two findings are rated critical. Neither gives `versions` or `fixed_in`.

**Finding 1, pumping stored as integers. Critical is right.**
- The named cell (`finding-pumping-integers`, NeuroPAL cell 9) shows int64 storage in the five files and only zeros in two of them.
- The match to the integer part of the deposit and the 187 to 611 changed frames are in cell 11 (`pumping-truncated`), which the finding does not name. The 33 files with fractional rates are confirmed in cell 6.
- An all-zero trace reads as an animal that does not feed. The integer type is the only hint in the file.

**Finding 2, heat stimulus on another clock. Critical is right, because of the 10 s offset.**
- The named cell (`finding-heat-clock`, NeuroPAL cell 13) shows start times of 471 and 472 s over 18 files. It also shows series clocks starting at 244,633 s or later in the three files printed, and velocity turning sharply negative at 482 s. Cell 6 has the first timestamp of every file.
- The clock mismatch alone would be major, since the stimulus visibly falls outside the recording. After the obvious correction the stimulus is still about 10 s early, and nothing in the file says so.
- Two parts are not shown. The range "480.6 to 481.9 s" from the authors' fit ranges is printed nowhere; cell 144 gives only volume numbers. The interval's stop time is not printed either, so a reader cannot see whether the interval reaches the true stimulus.

**A rating I would change: finding 15, forwardness, dorsalness and feedingness stored as integers. I would rate it critical, not major.** Cell 17 supports its counts (17, 28 and 34 files; all zero in 16 and 21). It is the same defect as finding 1, and the finding itself says a user would read the zeros as neurons without tuning.

**Unsupported detail in a non-critical finding.** Finding 5 says "In 37 of the 38 files the sign is opposite to the deposit's raw values". The named cell (`sanity`, cell 6) does not print this count.
