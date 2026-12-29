**Verification report, round 2: doi:10.1523/jneurosci.6798-10.2011 on CRCNS pfc-3**

I did not download the recordings or re-run the notebook. I recomputed the count and range statements for the grid claims I list in section 2 from the full grid printed in cell 132. `docs/protocol.md` was again not in the directory, so I worked from the instructions in the request.

## 1. Outcomes and assumptions

The claims file and the attempt record both have 52 claims, with the same ids in the same order. The record gives 17 reproduced, 11 partially reproduced, 1 not reproduced and 23 blocked (14 data missing, 8 metadata insufficient, 1 methods underspecified). **I agree with all 52 outcomes.**

**Reproduced (17)**

| Claims | Basis |
|---|---|
| `fig4-example-neuron`, `integrative-neurons-all-monkeys`, `fig5c-shape-si-no-difference-post` | Hold without an assumption (cells 61, 64, 103) |
| `fig8-stimulus-rate-post` (83/96), `fig8-baseline-erodes-contrast` (96/192), `fig9a-both-selective-dorsal-decrease` (19/24), `fig5c-si-decrease-post` (79/96), `fig5c-spatial-si-region-post` (36/48) | Hold under the main reading too |
| `spatial-incidence-pre` (4/48), `fig5a-spatial-si-pre` (4/48), `fig5a-shape-si-pre` (23/48), `fig3c-visual-incidence-post` (3/12), `fig9-selective-proportions-decline` (14/48), `spatial-incidence-post` (6/48), `fig8-delay-rate-post` (18/96), `delay-shape-incidence-post` (8/48), `recruitment-ventral-delay` (7/96) | Hold only under readings other than the main one |

**Partially reproduced (11)**
- `fig3a-visual-incidence-pre`
- `shape-si-pre-spatially-selective`
- `shape-si-pre-fovea`
- `fig3a-delay-incidence-pre`
- `delay-spatial-incidence-pre`
- `delay-spatial-si-pre`
- `delay-shape-incidence-pre`
- `delay-incidence-post`
- `delay-spatial-selectivity-post`
- `delay-both-selective-pre-post`
- `shape-no-region-difference-trained`

**Not reproduced (1):** `shape-incidence-no-difference-pre`. The main reading alone decides (p = 0.0014, cell 49).

**Blocked (23):** all are justified. Eleven are the claims in cell 145. The others are:
- `si-decrease-multiunit-snr`
- `behavioral-performance`
- `response-bias`
- `latency-no-difference-pre`
- `hemisphere-control`
- `selective-proportions-multiunit-snr`
- the two Figure 10 claims
- the four claims on parts of dorsal cortex

**Assumptions.** Twenty outcomes carry `assumed: true`, and each states its assumption. For 19, it is a reading the claims file names, so it is admissible. For `shape-no-region-difference-trained` it is the block size. That is reasonable, and the record says the outcome fails with double blocks (p = 0.036, cell 121). Two points need correcting:

- **`measured` does not match the adopted reading in four outcomes.** The values given are the main reading's, which does not meet the criterion:

| Claim | `measured` | Value under the adopted reading |
|---|---|---|
| `fig3a-delay-incidence-pre` | 47.0, 43.6 | 33.1, 24.7 |
| `delay-spatial-si-pre` | 0.524, 0.492 | e.g. 0.491, 0.431 (pooled, all trials) |
| `shape-si-pre-spatially-selective` | 32.7 | 35 to 73 |
| `shape-si-pre-fovea` | 14.6 | 15.4 to 18.2 |

- **`shape-si-pre-spatially-selective` leaves out part of its assumption.** All 18 significant combinations use Student's test; none uses Welch (cell 132). With 2 or 3 ventral neurons this matters. The deviation names only "resp-any, base-set", and 6 of the 18 are resp-best.

## 2. Sentences against the outputs

The attempt record's notes repeat the notebook's conclusions word for word, apart from added questions to the authors. Problems in a conclusion therefore apply to both. I checked the numbers in the conclusions against the outputs and found no wrong number. These sentences are not supported as written:

1. **Cell 185 (Summary):** "The outcomes of spatial-incidence-pre, fig5a-spatial-si-pre, fig8-delay-rate-post, recruitment-ventral-delay and fig9-selective-proportions-decline are the weakest in this sense."
   - "This sense" is the number of matching combinations, and the Summary's own table contradicts the list.
   - `spatial-incidence-post` (6/48, 12.5%) and `delay-shape-incidence-post` (8/48, 17%) are weaker than `fig8-delay-rate-post` (19%) and `fig9-selective-proportions-decline` (29%). `fig3c-visual-incidence-post` (25%) is weaker than the latter.
   - `delay-shape-incidence-post` is also "not reproduced" under the main reading.

2. **README:** "five outcomes (…) depend on the reading".
   - Nine of the 17 reproduced outcomes fail under the main reading. Cell 130 names three more than the README; `fig5a-shape-si-pre` is the ninth.

3. **Cell 50** (`shape-incidence-no-difference-pre`): "The disagreement therefore comes from which neurons count as responsive".
   - This is too strong. The own lists still show 30.5 against 20.4%, and p = 0.13 rests partly on fewer neurons (272 and 54, against 340 and 130).
   - By my calculation, the same shares with the main reading's counts give p of about 0.03.
   - "At least in part" would be supported. The Summary's "the one 'not reproduced' among them" needs the same caution.

4. **Cell 89** (`fig9-selective-proportions-decline`): "close to Figure 9 except for shape in ventral cortex before training".
   - The own lists give 8.7% for ventral "both" before training, against about 13% in the figure. That is a larger relative gap than for shape (28.6 against 37%).

5. **Cell 116** (`delay-shape-incidence-post`): "With the data set's own list … 16.5 and 10.9% match".
   - True for 4 of 16 combinations only, and the row shown keeps all trials. Under stable-cut the own lists give 17.3 and 11.8% (cell 127), which do not match. The sentence should say so.

6. **Cell 12:** "one belongs to session SCR001". No output shows this.

7. **README:** "Seven claims … would be reproduced with them".
   - Correct, but it omits that two claims would no longer be met: `fig5a-spatial-si-pre` and `shape-si-pre-spatially-selective` (cell 129). The Summary does say this.

8. **Cell 172** (`behavioral-performance`): "so the paper's values are not of that kind".
   - The second reading is only approximated from the last trial number, so "probably not" is what the output supports.

**Round-1 reasons.** The record states my reasons faithfully. Many are verbatim; the rest are expanded from my own problem list or from "Same". The one disagreement (`shape-no-region-difference-trained`) is recorded correctly.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, `shape-no-region-difference-trained` | Resolved. Now partially reproduced, with its own section (cells 120–122). |
| B2, count-both left out | Resolved. Added to the grids. No combination raises the four delay claims (cell 132). |
| B3, false-positive rate | Resolved. Simulated in cell 13: resp-any selects 16 to 22% (stimulus) and 31 to 38% (delay). |
| B4, own lists | Resolved, except for items 3 and 7 above. |
| B5, reading-dependent outcomes | Partly resolved. My five are labelled, but the wording now ranks them wrongly (items 1 and 2). |
| B6, delayed-response variant | Resolved. Only half of AD's spatial trials match (cell 32), so AD's files do not fit the variant. |
| B7, second performance reading | Resolved (cell 171), apart from item 8. |
| B8, correct trials only | Resolved. Stated as an assumption; dropping trials without a reward time changes no outcome (cells 7, 129). |
| B9, block size | Resolved. Double blocks change one outcome (cell 129). |
| B10, conjunction layout | Resolved. 260 of 265 files share a pattern, five are excluded, and the text says this is not proof (cells 20, 159). |
| B11, first of two sets | Resolved. Using the last set changes no outcome (cell 129). |
| C1 to C6 | Answered by the new outputs, except that the conjunction layout stays unproved. |
| C7 | Stands. The numbers rest on the saved outputs. |

**What remains that bears on a conclusion**
- Items 1 to 3 above, which affect how strongly the results are described.
- The four `measured` values and the unstated dependence on Student's test.

None of these changes an outcome. I found no misreading of the paper in the claims file.

## 4. Critical findings

**No finding is rated `critical`.** The record has 8 major findings, 3 minor findings and 5 without a severity. No finding gives `versions` or `fixed_in`.

I would rate one differently. **Finding 4 (duplicate units, rated major): I would rate it `critical`.**
- **Evidence:** cell 22, the cell it names, shows 186 pairs of files in 23 sessions with identical spike times in over 90% of trials. Neither file is in the sheets for 156 pairs, one is for 30, and both are for none. The note "Duplicates Removed" is printed in cell 32, not cell 22.
- **Reason:** one unit deposited as two is the definition's own example. Nothing identifies the 156 unlisted pairs, so an analysis of all files counts those units twice without warning.
- **Limit:** an analysis restricted to the sheets, like this one, is not affected.

The other major ratings are reasonable. That includes finding 5 (18 neurons listed in both areas, cell 25), because the conflict is visible in the sheet itself.
