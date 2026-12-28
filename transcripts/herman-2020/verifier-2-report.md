# Verifier report, round 2: herman-2020-01

Counts are taken from the claims file and the attempt record: 25 claims and 25 outcomes. There are 10 reproduced, 5 partially reproduced, 2 not reproduced and 8 blocked. Cell indices are those of the current notebook, counted from 0.

## 1. Outcomes and assumptions

**I agree with all 25 stated outcomes.**

| claim | outcome | basis |
|---|---|---|
| fig1d | reproduced (assumed) | 13/13 fall, 12 significant (cell 15) |
| fig1e | reproduced (assumed) | 11/13 rise, mean +0.095 (cell 18) |
| fig1f | reproduced (assumed) | exactly 5 significant rises, mean +0.12 (cell 21) |
| fig1g | reproduced (assumed) | 1/13 significant, 0.058 < 0.098 (cell 24) |
| methods-unit-counts | partial | 281 matches; the isolated counts are not deposited (cell 27) |
| fig2abcd | partial | 8/9 (cell 30) |
| fig2efgh | partial | before pattern holds; epochs 2 and 5 only during (cell 33) |
| fig3s1 | partial | two of the four regressions run, no epoch effect; the ANOVA cannot be run (cell 36) |
| fig4-independent-proportions | reproduced | 8/8 (cell 39) |
| fig4-logistic-same-side | reproduced | equals the printed tStats; both readings agree (cell 42) |
| fig4-logistic-opposite-side | reproduced (assumed) | reading (b) equals the printed tStats, no term p < 0.05 (cell 45) |
| fig4i | not reproduced | skewness intervals overlap under 5/5 seeds (cell 48) |
| methods-opposite-side-mean-skew | not reproduced | mean intervals overlap under 5/5 seeds (cell 51) |
| fig5-same-side | partial | significant narrowing; both widths out of tolerance (cell 54) |
| fig5-opposite-side | reproduced | width p 0.27–0.33; skewness intervals separate (cell 57) |
| fig6-same-side | reproduced (assumed) | 69.8% to 46.5%, state p = 0.0017 (cell 60) |
| fig6-opposite-side | reproduced (assumed) | 71.2% to 72.2%, smallest p 0.908 (cell 63) |
| methods-behavior-stable-within-phase, fig3ab, fig3s2, fig3cd, fig4s3, fig3s1gh, fig3s1ip, methods-bdt-best-classifier | blocked, data_missing | variables listed in cell 3 |

**Assumptions**

- **Behaviour labels (fig1d to fig1g): stated and reasonable.** Two further points support the assumed reading, and the notebook uses neither:
  - Cell 6 prints median hit rates per reading. Before inactivation, only `phase_swapped` gives similar rates on the two cue sides (0.684 and 0.618). `response_swapped` gives 0.608 and 0.264, and `as_labelled` gives 0.392 and 0.736.
  - Methods paragraph 13 gives 1515 and 2015 classified vectors before, and 2643 and 3086 during. At five epochs per trial that is roughly 300 to 400 trials before and 530 to 620 during, so fewer trials before.
- **Reading (b) as the paper's model (fig4-logistic-opposite-side): stated and well supported.** It gives the paper's statistics for both sides.
- **One-trial binomial size (fig6, both claims): reasonable, but stated only in the record and the helper.**
  - The conclusions (cells 61 and 64), the Summary (cell 65) and the README do not mention it. The Summary marks the other five assumed outcomes but not these two.
  - It could matter most for the opposite-side null result. The real binomial sizes are in the thousands, and no variant with them is shown.

**Claims file.** I found no misreading of the paper that changes an outcome. Two limits remain:
- The fig6-same-side criterion does not judge the last part of its own statement. The record now says so.
- The fig5 criterion offers two readings of the pair counts and misses a third that fits (see section 3).

## 2. Sentences the outputs do not support

**Wrong or overstated**

1. **Record, finding 4:** "Nine of the paper's 25 claimed findings cannot be tested." The record has **eight** blocked claims. Cell 12, the cell the finding names, prints no count.
2. **Cell 37:** "no epoch term and no epoch by state interaction of the logistic regression has p < 0.05 under either reading". Reading (a) has no epoch-by-state term (cell 36), so the interaction is tested under (b) only. The record's fig3s1 note says the same ("under either model reading").
3. **Cell 16:** "some during phases fall below 544". Under the assumed reading, 12 of 13 do; only session 13 (648) does not (cell 6).
4. **Record, fig4i note:** "under the other four seeds (before lower bound -0.0909 to -0.0981 …". The other four give -0.0949 to -0.0981. The value -0.0909 belongs to the claim's seed (cell 48). Cell 49 words this correctly.
5. **README:** "that the significance flags agree with the ROC signs". This holds for column 2 only. Every column 3 (cue-ipsi) flag sits on a ROC area above 0.5 (cell 7).
6. **Record, finding 8:** the statement covers "The figure2 readmes" but describes only the ABCD file.
   - For `figure2_panelsEFGH.mat`, the documented order gives no lower bound above its upper bound, and 9 of 10 ROC areas fall inside the intervals (cell 9).
   - The error is therefore nearly silent in that file, and the finding should say so.
7. **Record, finding 5:** "the files do not explain the difference" in pair counts. The recovered layout does explain most of it (section 3).

**Incomplete**

- **Cells 16 and 65:** these describe the assumption as swapped phase labels only. It also re-reads `x` as correct responses, which decides the direction of fig1e together with the phase swap. The record states both parts.
- **Record finding 5, the fig5 response and the README:** they report the exact match to 85 and 72 opposite-side neurons. They omit that the same-side layouts hold 193 and 188 neurons against 196 and 191 (cell 11).
- **Cell 65 and README:** "every neuronal claim is tested on the paper's own intermediate results". Several neuronal claims are blocked and not tested.
- **README:** it places all data checks in the `sanity` cell (cell 4). The digests are in cell 1, the readmes in cell 3, the G/L panel differences in cell 10 and the correlation order in cell 11.

The other numbers in the conclusions, Summary, README and notes match the outputs, apart from last-digit rounding.

**Round-1 reasons.** The record gives them faithfully, in my words or close condensations, for all 25 claims. Their cell numbers refer to the round-1 notebook and no longer match this one; the record should say so.

## 3. Round-1 points

| point | status |
|---|---|
| B1, behaviour reading | Resolved. The fourth reading is run and the trial-total check is stated. |
| B2, example units' own codes | Resolved. For Figure 2E–H, panel H flags epochs 2 and 5 only, which confirms the outcome. For Figure 2A–D, the codes cannot settle epoch 2, and the reason is shown. |
| B3, pair counts | Resolved. My inference of 5 values per pair was wrong: cell 11 supports 10. Pooling does not explain the width gap (cell 54). |
| B4, narrow failures | Resolved as far as the deposit allows. The cause of the paper's narrower skewness intervals stays open. |
| B5, reading (b) identification | Resolved (cells 42 and 45). |
| B6, estimator and convergence | Resolved. All refits use maximum likelihood, and none failed to converge. |
| B7, fig6 interaction | Resolved. It is flagged in cell 61, the notes and finding 9. |
| B8, helper checks | No action was needed. |
| B9, two boosted-tree sessions | Resolved (cell 60). |

**An addition to B3.** The paper's pair counts are close to twice the recovered pairs, as if each pair were counted once per cue side. I computed this from the cell 11 layouts, taking monkey P's sessions first. Four of the eight per-monkey counts in the Figure 5 supplements match exactly:

| group | recovered pairs × 2 | paper |
|---|---|---|
| same-side before, monkey R | 1506 | 1506 |
| same-side during, monkey P | 2536 | 2536 |
| opposite-side before, monkey R | 296 | 296 |
| opposite-side during, monkey R | 252 | 252 |
| same-side during, monkey R | 1506 | 1506 (needs a label swap, see below) |
| same-side before, monkey P | 2834 | 2774 |
| opposite-side before, monkey P | 2020 | 2006 |
| opposite-side during, monkey P | 1250 | 1216 |

- The monkey R legend prints 1506 for opposite-side before and 296 for same-side during. The totals (4042 and 2302) show that these two are exchanged.
- This confirms the 10-per-pair layout. The remaining mismatch is confined to three monkey P groups.

**What remains that bears on a conclusion**

- **fig6-opposite-side:** the null result rests on the one-trial assumption, which the notebook does not state or vary.
- **fig5-same-side:** the widths are about 4 to 5% below the paper's, unexplained. The outcome is correctly partial.
- **fig4-independent-proportions and the other opposite-side ROC claims:** the direction relative to the recorded caudate depends on whether all opposite-side neurons are mirrored (finding 11). The notes on fig4-independent-proportions say this. The notes on fig4-logistic-opposite-side and methods-opposite-side-mean-skew do not.

## 4. Critical findings

One finding is rated `critical`: **number 1**, the behaviour labels in `figure1_panelsCD.mat`.

- **Does the named cell show it?** Mostly. `finding-behavior-labels` is cell 6. It prints:
  - the rise in 13 of 13 sessions as labelled;
  - foil-change rates of 0.483 to 1.0;
  - more trials in the phase labelled "before" in 11 of 13 sessions;
  - 648 trials in session 13.

  The count of 12 significant sessions and the fall in all 13 under the assumed reading are printed in cell 15, not cell 6.
- **What is inferred.** The outputs show that the documented labels contradict the paper and the Methods' trial limits. That column 5 is the inverted one is an inference. It is well supported, and the finding words it as such ("The data fit…").
- **Is `critical` right?** Yes, for the phase label. An analysis that takes column 5 as documented gets the main behavioural effect reversed, and nothing in the file marks the error.
- **Qualification.** "Nothing in the file shows the inversion" is true of the phase label only. The error in the meaning of `x` is evident from the implausible foil-change rates, and alone I would rate it `minor`.
- **Versions.** The finding gives no `versions` or `fixed_in`. Only one version exists, so there is nothing to check.

**Other ratings.** I would not raise any other finding to `critical` on present evidence. Finding 11 (`major`) comes closest: cell 13 shows one neuron stored with opposite cue preferences in two files. It would merit `critical` if all opposite-side neurons in panels C, D, G and H proved to be mirrored without notice, which the outputs cannot decide.
