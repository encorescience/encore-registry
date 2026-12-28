**Verifier report: zhu-2026, round 2**

I checked the conclusions, Summary, README and record against the printed outputs. I also ran the new neuron-level shift test on simulated data. With shared-neuron effects, its false-positive rate at 0.05 was about 7% (clustered) and 3% (bootstrap) for 500 pairs, against 33% with pairs as the unit. With 24 pairs the clustered version gave 9%. I did not simulate the neuron-level slope and model tests.

## 1. Outcomes and assumptions

The claims file holds 28 claims. The record has 22 reproduced, 1 partially reproduced and 5 blocked, with 11 marked `assumed: true`. **I agree with all 28 outcomes.**

| Claims | Agree | Comment |
|---|---|---|
| fig1c-crfs-overlap, fig1d-orientation-column, significant-ccg-fraction, fig4s1b-all-pairs-shift | yes, blocked | The needed spikes or pairs are not deposited [13]. |
| fig3ab-lag-distance-and-order | yes, blocked | Read literally, the criterion gives partially reproduced. The record says so and gives its reason. |
| fig2cd-example-neurons | yes, reproduced | Existence only. The assumption is stated and reasonable. |
| fig2e-bown-fraction | yes, reproduced | Pen 4 matches under reading (b) only [26]. |
| bown-all-compartments | yes, reproduced | At the other orientation the test gives p = 2.4e-04 [29]. See below. |
| bown-local-contrast-dependence, fig2e-shared-side-preference | yes, reproduced | Both rest on the stored orientation [32, 38]. |
| fig2e-unimodal-continuum | yes, partially reproduced | The peak definition is stated. The outcome is the same under both versions [35]. |
| fig3d-pl-crf, fig3d-pl-ncrf, fig3d-asymmetry-pen1 | yes, reproduced | [46, 49, 52] |
| fig4-interlaminar-pair-counts | yes, reproduced | Reading (a) only [55]. |
| Four fig4-asymmetry claims | yes, reproduced | By the criterion's pair-level test. With neurons as the unit, 4A/B-2/3 and 4C-5/6 are not significant [43]. |
| asymmetry-shift-each-recording | yes, reproduced | Reading (b) only [72]. The criterion allows it, so no `assumed` flag is needed. |
| fig4s1a-peak-lag-shift, fig4s1cd-stricter-criterion | yes, reproduced | Both have a median tie decided by mean rank [75, 78]. |
| fig5a-bown-vs-asymmetry | yes, reproduced | Correctly not marked assumed: the other orientation also gives -0.3155 [84]. |
| fig5a-bown-vs-asymmetry-sessions, fig5b-lc-vs-asymmetry, fig5b-lc-inconsistent-sessions, glm-bown-asymmetry, glm-lc-asymmetry | yes, reproduced | All rest on the stored orientation [84, 87, 90, 93, 96, 99]. |

**The orientation assumption (nine outcomes) is stated and reasonable.** The stored indices match the spikes at exactly one code per pen [6], so this is the authors' own choice. The record asked me to weigh `bown-all-compartments`. I keep it reproduced, because the claim concerns the authors' analysis. The dependence on an unexplained choice is stated prominently, as it should be.

**Claims file.** I found no misreading that changes an outcome. The "16 comparisons" can be at most 14, and the record notes this.

## 2. Sentences the numbers do not support

1. **Cell 39:** "the shift from zero does not [depend on the orientation used]". This holds only for the two readings compared. The "Every orientation" table [21] gives p ≥ 0.05 in 7 of 16 cases: pen 1 code 4, pen 2 codes 1 and 3, pen 3 codes 2 and 3, and pen 4 codes 2 and 3.
2. **Cell 94:** "The significant slopes are marginal once neurons are the unit". Clustered p is 0.032, 0.31 and 0.10 [82]. Pens 3 and 4 are not significant, and only pen 2 stays below 0.05.
3. **Cell 103 (Summary):** "Without the 8 smaller units every comparison keeps its direction and p < 0.05, and the ownership slopes and model coefficient stay within tolerance."
   - The tabulated combination tests support the first half. The pooled per-pen comparisons in [44] print medians only, with no p-values.
   - The second half is true but selective. Four values leave their tolerance and are not mentioned:
     - the pen 1 contrast slope, -0.253 [82]
     - the pen 3 contrast slope, 0.269 [82]
     - the contrast model coefficient, -0.033 [82]
     - the pen 1 4C-2/3 nCRF median, -0.0053 against -0.004 ± 0.0005 [44]
   - On that subset, `fig5b-lc-inconsistent-sessions`, `glm-lc-asymmetry` and `fig3d-asymmetry-pen1` would be partially reproduced.
4. **Cells 19 and 103, and finding 4:** the response begins "90 to 100 ms" after onset "in every penetration" or session. In [14] the 90 to 100 ms bin is 1.1 in pen 2 and 0.8 in pen 4, within the range of earlier bins. Their rise shows from 100 to 110 ms. "About 90 to 110 ms" would fit.
5. **Cell 4 (minor):** the neuron without a p-value "does not fire at the orientation used". No output prints this.
6. **Record, responses to eight claims:** "without the units that share spikes; the notes and the conclusion give the results". The notes and conclusions give only the neuron-level results. The claims are `fig3d-asymmetry-pen1`, the four `fig4-asymmetry` claims, `asymmetry-shift-each-recording`, `fig4s1a-peak-lag-shift` and `fig4s1cd-stricter-criterion`.

**Omissions, not errors**
- **Cell 36** says the extra peaks depend on bin width. They also depend on bin position: with edges moved by 0.05, pen 2 gains a second peak and only pen 3 has one [35]. The outcome stays partial.
- **Cell 88 and its notes** leave out that the bootstrap interval for pen 1 includes zero (-1.04 to 0.03) [82], although the clustered and shuffle tests are significant.

The other conclusions, the README and the remaining notes match the outputs. The README's table agrees with the record.

**My round-1 reasons** are given faithfully, in my words with light trimming. Points B6, B7, B8 and C1, C3, C4 do not appear in the record, because it is organised by claim.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, unimodality | Resolved. The outcome was changed, and the dip test is now a variant with its power shown. |
| B2, fig3ab | Resolved. |
| B3, orientation | Resolved. Nine outcomes are flagged and the variants are printed. |
| B4, pooled "consistent" | Resolved [73]. |
| B5, pairs not independent | Resolved. The CRF variance inflation is an assumption, and it is stated. |
| B6, shared spikes | Analysis done [44, 82]; reporting incomplete (section 2, items 3 and 6). |
| B7, trials entering the CCGs | Resolved [11]. |
| B8, `layer_depth` | Resolved. All 621 labels are reproduced [5]. |
| B9, 14 comparisons | Resolved. |
| C1, README text | Resolved. It is printed with a matching digest [5]. |
| C2, CRF pair labels and counts | Cannot be resolved from the deposit; stated. |
| C3, CCGs against spikes | Resolved for the 1974 identified pairs [10]. |
| C4, robustness to shared neurons | Resolved [43, 82]. |
| C5, supplementary files and figures | Still unavailable. |
| C6, conclusions and summary | Now checked. |

**What remains that bears on a conclusion**
- State the four values that leave tolerance without the shared-spike units.
- Correct cells 39 and 94.

Neither changes an outcome.

## 4. Critical findings

**No finding is rated `critical`.** The ratings are two major and three minor; the other nine findings carry none. No finding gives `versions` or `fixed_in`.

- **Finding 2 (shared spikes, major)** is the only candidate.
  - Cell [17] shows the ten pairs, the 53 to 95% range, the distances and the chance level (at most 2.3%). The effects of leaving units out are in [18] and [44], not in the named cell.
  - One unit deposited as two would be `critical` if confirmed. The finding says it is not proved, and the main results keep their direction and significance. I would keep `major`.
  - The finding should add that the Methods removed only spikes within 0.167 ms of each other. Coincidence within a 1 ms bin therefore does not show that the cleaning failed.
- **Finding 1 (missing data, major):** the rating is right, and [13] shows it.
- **Findings 3, 4 and 5 (minor):** the ratings are right.
  - Finding 3 is shown by [15].
  - Finding 4 needs the timing correction in section 2, item 4.
  - Finding 5's named cell [16] shows the label mismatch and the missing description. How the script reads `layer_depth` is shown in [5].
