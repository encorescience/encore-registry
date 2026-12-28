# Verifier report, round 2: Schoppik et al. 2017

The claims file has 32 claims. The attempt record gives 23 reproduced, 1 not reproduced and 8 blocked, with 7 marked `assumed: true`.

I agree with 31 outcomes. I no longer agree that text-ascending-only is settled.

## 1. Outcomes and assumptions

**Disagree: text-ascending-only (not_reproduced).** The outcome rests on the traces alone, and an image in the notebook suggests that a descending branch was left untraced.
- Fish 126 is image c189 (cell 97), which is traced cell 26 (cell 28, `c189.traces`).
- In that image a thin process meets the axon between the soma and the midline. It runs caudally for roughly 130 µm by my estimate and has side branches.
- The trace of cell 26 ends at x = 58 µm and does not contain it.
- It could belong to another neuron, and it runs lateral to the midline. It is still a direct candidate for one of the two bifurcated axons.
- The dataset README says that the raw stacks used for tracing are deposited. The images and stacks of the traced cells should be examined before this outcome stands. Until then the traces cannot count against the paper.
- In round 1 I accepted not_reproduced with low confidence, before this image was shown.

**Agree: the other 31.**

| Claims | Comment |
|---|---|
| fig2, fig3 | Rest on the authors' own class column, as stated. |
| fig5b, text-postlesion, both fig5d | Well supported (cells 39, 42, 51, 54). |
| Both fig5c | Reproduced only as "no change detected"; weak, as stated. |
| fig7a-scales | Growth holds on `peak_trials` (exact p = 0.017). The 45 degrees/s match is one fish and one filter, as stated. |
| fig7b, fig7c | Supported (cells 71, 78). |
| text-no-vertical | Very weak; see section 3. |
| fig7d-sparse | Agree, but it should be marked `assumed: true`; see below. |
| fig7d-mlf | Marginal: rho 0.406 against a limit of 0.405 (cell 91). |
| fig8c-independent | Holds in every reading (cell 104). |
| text-late-ablation | I see a bladder in all 33 pictures of cell 57. |
| 8 blocked claims | Agree. `data_missing` as the main reason for fig1-labeled-population is acceptable. |

**Assumptions.** All seven are stated.
- **fig7a-activation, text-panneuronal-smaller:** reasonable. Each follows the claims file's main reading, and the record says the other reading gives partially reproduced.
- **fig7a-controls:** reasonable and harmless, since every duration agrees.
- **fig8c-saturates, fig8b, fig8d, text-basal:** reasonable. The time constant and the larger threshold follow the claims file and the authors' code.
- **Missing flag on fig7d-sparse-activation:** with the longest flash the count is 8 of 12, outside the tolerance (cell 87). The outcome therefore depends on choosing the 100 ms flash, as in the claims already flagged.

**Claims file against the paper.**
- MODEL-THRESHOLD gives "the 95th percentile of the summed input, as printed". The paper prints "95% of the cumulative distribution of presynaptic input strength". "Summed" is the reader's interpretation, so "literal" is not an accurate name for that reading.
- The claims file leaves out the paper's sentence that "the specific threshold did not change the relationships we observed". Cell 107 bears on it, because saturation does change with the threshold.
- Neither point changes an outcome.

## 2. Sentences the numbers do not support

**Bearing on a conclusion**
- **Cell 29:** "a branch that was never traced, which the record cannot show". The record's notes say the same. The image of c189 in cell 97 and the deposited stacks contradict it.
- **Cell 76:** "four of the six move down by 0.1 to 1.7 micrometres". Cell 74 shows **five** of six (−0.95, −1.24, −0.15, −0.10, −1.72; only fish 49 is up).
- **Record, text-basal, deviations:** "Other combinations give reproduced or partially reproduced, and one fit not reproduced". Cell 116 prints **three** "not". One is under the code's percentile rule and two are under each neuron's own sum.

**Not bearing on a conclusion**
- **Cell 118:** "The expression type and brightness of fish 120 and 123 are exchanged". Only the brightness is exchanged. The types go from sparse/full to full/empty (cell 85).
- **Cell 18:** "The only identical files are movie frames and images of the ablation series". Cell 12 finds 415 identical sets in the lesion archive and prints one. This matters for finding 5, because a stack filed under two fish would appear there.
- **Cell 22, README, cell 118, finding 1:** "fish 95, 96 and 109 to 126". Fish 125 is not in the table of cell 21.
- **Record, text-no-vertical:** "Fish 50 and 58 have no vestibular neurons seen in the brightness table". No cell prints their type.
- **Cell 98 and the record:** "Nothing marks nIV in these images". In fish 124 and 126, paired cell clusters that look like motor nuclei are visible. The helper names the stack of 126 "islet". The block still holds for the other fish.
- **Cell 29:** "The `.traces` files add nothing". The axon file of cell 1 (`c013 process`) spans 213 µm in another view and was never laid on the trace, whose rostral run is 100 µm.
- **Cell 92:** "rho 0.01 to 0.13". Cell 91 also gives −0.03.
- **Finding 13:** "The printed values are closer to the code's". This is true for fig5b and fig5c, but not overall for the post-lesion gains (cell 42).
- **README:** "about 15 minutes, a third of it streaming". The cell timestamps span about 21.5 minutes, of which 316 s is streaming.

All other numbers I compared in the conclusions, Summary, README and notes match the outputs.

**My round-1 reasons** are given faithfully, condensed, for all 32 claims. Two omissions:
- Point 10 also said that the start offset matters for the narrow margin of fig7d-mlf. That entry does not carry it.
- Point 1 also named fig7b and fig7d-sparse. Those entries do not carry it.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1 Eye sign | **Resolved.** Picture against tracker r = 0.991; the eye counters the table; the light video turns the same way (cell 10). |
| 2 Threshold | **Resolved.** Both rules were run. My failing result matches the pooled cosine reading (cell 107). |
| 3 Curve not asymptotic | **Resolved** by disclosure. |
| 4 MLF image and margin | **Resolved.** The image of fish 126 is a sum of slices (cell 94); `peak_200ms` no longer counts. The fragility remains. |
| 5 Vertical movement | **Partly.** The new measure is validated (cell 75). Power is still very low. |
| 6 Images of the sparse fish | **Resolved** for the block. |
| 7 Basal activity | **Resolved** by disclosure. |
| 8 Descending axons | **Not resolved.** The measure was tested and the traces drawn, but the images and stacks were not examined. |
| 9 Longest flash | **Run**; it leads to the missing flag above. |
| 10 Trial start | **Mostly.** Fish 117 is unproven, and 124 is weak (0.012 against 0.012 elsewhere, cell 88). |
| 11 to 17 | **Resolved** or disclosed. |

**What remains that bears on a conclusion**
1. **text-ascending-only:** examine the images and stacks of the 27 cells, starting with cell 26.
2. **text-no-vertical-component:** correct "four of the six". Also say that fish 50 and 58 show no turn in the picture (cell 74). That leaves four fish with a visible response, and four fish cannot reach p < 0.05.
3. **fig7d-sparse-activation:** add `assumed: true`.
4. **fig7d-mlf-predicts-response:** list time zero at the trial start as a deviation, since the flash comes later. At 60 ms the result is partially reproduced (rho 0.400).
5. **text-basal-activity:** correct the count of "not reproduced" fits.

**A data problem the notebook misses.** In cell 28 the trace of cell 17 contains detached pieces that match the dendrites and terminal branches of cell 16.
- Both cells have the same x range, −189 to 116 µm.
- The file `c076b.traces` has the same pieces, so the error is in the source.
- No tested outcome changes, but any measure of cell 17's arbor would be wrong.
- It should be added as a finding. I would rate it `critical`, as one unit's data stored inside another's.

## 4. Findings rated critical

Findings 1 and 2 are rated `critical`. Neither gives `versions` or `fixed_in`, and the record has one version.

**Finding 1, light channel off the trial clock.** The named output is cell 21, and it shows the finding.
- **Supported:** onsets are spread up to about 5 s. Two of the three raw files have intervals of 5.47 and 5.91 s against 5.02 s. Fish 114 and 118 turn by 3.05 and 2.46 degrees at the trial start and by −0.04 at the logged light.
- **To correct:** fish 125 is not shown. "The eye follows the trial counter" is shown in cell 21 for two fish only, with support for 126 in cell 88. The third raw file has a normal interval, so a different clock rate is not shown for every recording.
- **Rating:** `critical` is right. Signals are on different clocks, and aligning to the light removes the response.

**Finding 2, somata of cells 12 to 14.** The named output is cell 31, and it shows the finding.
- **Supported:** each soma is 35.7 to 69.7 µm from its own trace and 0.0 to 4.0 µm from another. The largest distance in the other tracings is 7.3 µm.
- **To correct:** "it is open which trace that label belongs to" is too strong. Cell 28 matches traces 12, 13 and 14 to files c065a, b and c through the table's stack names, with no points off. This indicates that the somata are misplaced, not the traces or classes.
- **Rating:** `critical` is right. Data are attached to the wrong cell without any notice, although no tested claim is affected.

**Other findings**
- Finding 5 (lesion folders) is acceptable as `major`, because the file names reveal the conflict.
- Finding 20 names cell 10, but the table positions it describes are printed in cell 7.
