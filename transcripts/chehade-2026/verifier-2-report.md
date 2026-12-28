# Round-2 verification report: chehade-2026-01

The claims file has 32 claims and the attempt record has 32 outcomes, one per claim, 10 of them `assumed: true`. Cell indices below are positions in the notebook (0-based).

## 1. Outcomes

I agree with 30 of the 32 outcomes. I disagree with two.

**fig7a-reach-decoding-accurate (recorded `partially_reproduced`, assumed).** I disagree. The partial rule needs every group mean above 0.5. Cell 76 (claim seed, `off == 0`) shows otherwise:
- Adopted non-reach reading (b), exclusion by session: MitoPark at 18 weeks is 0.493.
- Reading (b), exclusion by mouse: MitoPark at 16 weeks is 0.491.
- Reading (a): 0.492 (by session) and 0.465 (by mouse).

No reading keeps every mean above 0.5, so the printed outputs make this `not_reproduced`.

**fig2n-nonreach-event-frequency (recorded `not_reproduced`, assumed).** I would rate it `partially_reproduced`, assumed.
- The claims file's second reading of a percentage is "the model-estimated means". The criterion takes the group effect from the additive model `group + age`.
- Under the adopted trace SD at 3 MADs, the group effect holds (p = 0.0024). The additive model's means give 10.0 and 10.2%, which are within tolerance at 16 and 18 weeks (2 of 4) (cell 31).
- The record treats the group-by-age model as "the model's means" and the additive model as a variant. That choice decides the outcome, and the record does not state it as an assumption.
- The trace SD with the 2.5-MAD cut-off is also partial.

**fig6-seven-functional-clusters (reproduced, seed_sensitive).** I now agree. The criterion reads "Reproduced when the silhouette maximum is at K = 7". Under the claim's seed it is: 0.3590 against 0.3582 at K = 5 (cell 69). `seed_sensitive` records that three of the five seeds peak at K = 5.

**fig7a-accuracy-no-group-difference (reproduced).** I now agree. No contrast has BH p < 0.05 under any reading (cell 78).

**fig7c-cluster-weights-diverge (not_reproduced, assumed).** I agree with the outcome. With non-reach reading (b), cell 85 prints "criterion met: False" under both (i) and (ii) and with both weightings. The stated basis for adopting reading (i) is wrong, though (see section 2). The outcome rests on the substitute model and on non-reach reading (b). Under reading (a) with normalised weights, reading (ii) is met ("True").

**The other assumed outcomes:**
- fig2o, fig3cg, fig3d, fig3h: the assumptions are stated and reasonable. All of them hold under both SD readings.
- supp2bc, supp2dg: the trace-SD choice is stated and argued from the Methods ("applied to the denoised traces"). This is reasonable.
- supp3: rests on reading (b) and the two-stage substitute for qgam. Both are stated, as the criterion requires.

**Blocked outcomes.** fig1 (two claims), fig5 (two claims), supp1i and supp1df: agree. The claims file marks supp1i and supp1df "data: elsewhere", and `not_runnable` with the stated reason is consistent with that.

## 2. Text against the printed outputs

**Logistic-regression cells.** The numbers in cells 77, 79, 83 and 86, and in the matching record notes and finding 7, are not the ones the notebook printed.

- **Cell 77** (and the fig7a notes):
  - It says: "0.618, 0.566, 0.604 and 0.639 (control) and 0.577, 0.535, 0.550 and 0.573 (MitoPark) … all above 0.5". Cell 76 prints 0.622, 0.558, 0.594, 0.644 and 0.565, 0.505, 0.493, 0.571.
  - It says: "Mouse exclusion gives 0.516 to 0.639". Cell 76 prints 0.491 to 0.644.
  - It says: "the means include 0.477 (control, 20 weeks) and 0.490 (MitoPark, 18 weeks)". Cell 76 prints 0.503 and 0.492.
- **Cell 79** says: "smallest BH p 0.40, reading b with mouse exclusion; reading a with session exclusion 0.71 to 0.76". Cell 78 prints 0.26, and 0.766 to 0.849. The conclusion of no significant contrast still holds.
- **Cell 83** says: "smallest BH p 0.45 … 0.11". Cell 82 prints 0.4436 and 0.1048. This is minor.
- **Cell 86** (and the fig7c notes):
  - It says: "with raw weights (b) clusters 1, 2, 3, 5 and 6 differ at 18 weeks". Cell 85 prints [4, 5, 6].
  - It says: "Reading (ii) … meets the criterion with normalised weights (7 … against 5)". Cell 85 prints 18 weeks [1, 2, 7] and 20 weeks [1, 5, 6]: 6 against 9, "criterion met: False".
  - The record note "they mark clusters 3 and 7 at 14 weeks" is wrong: cell 85 prints [3, 5, 6, 7].
  - It says: "Non-reach reading (a) gives … no cluster under (i) with normalised weights". Cell 85 prints cluster 3 at 14 weeks.
- **Finding 7** says: "two group means fall below 0.5 … under the second all means are 0.53 to 0.64". Cell 76 shows one mean below 0.5 under (a) by session exclusion, and 0.491 to 0.644 under (b).
- **Summary and README:** the fig7a row ("Partially reproduced (assumed)") follows the stale numbers.

**Other text the outputs do not support:**
- **Finding 1** says "24,000 to 29,000 frames". Cell 14 prints session lengths of 903 to 1443 s at 20.02 Hz, which is about 18,100 to 28,900 frames. The statement that the dandiset links the deposit only through record 23734033 is not shown in any output.
- **README** says the notebook "takes about 25 minutes". Cell 88 prints 16.3 min.
- **README and cell 0** say the REML fits are "checked against statsmodels MixedLM". No output shows this check.
- **fig2n and supp2bc responses** say GetSn "returns 1.99 for white noise of SD 2". No output shows this.
- **Finding 4:** "Source Data lists 144 and 140 reaches …" is not in any output. Finding 3: the claim that record 23734033 replaces the placeholder files is not shown (cell 9 shows this for 24798336 only).
- **supp3 notes** say "48 IT sessions". That is true for non-reach epochs; reach epochs have 47 (cell 46). This is minor.

All other "**Result:" cells (22 to 74), the rest of the Summary, the README checks paragraph, and the remaining notes match the printed numbers.

**My round-1 reasons in the record.** The record's `verifications` restate my round-1 reasons faithfully, mostly close to verbatim, with the problem numbers attached. Two of my points are missing:
- Problem 4 (silent LMM fallbacks), which affected conclusions, does not appear in any reason.
- Problem 11 does not appear either; it did not affect a conclusion.

## 3. Round-1 points

**Resolved:**
- 1: model-estimated reductions are now in cells 31, 33 and 39.
- 2: classification now follows the IDEAS source. It agrees with reading (b) for 97.3% of cells (cell 49), and the version match is stated as an assumption.
- 4: there are no fallbacks now; cell 88 counts 27 singular fits, which are kept.
- 5: non-reach segments now avoid every reach window; the dropped sessions are listed in cell 76.
- 6: per-cell noise SD is 0.99 across cohorts, groups and years (cell 17), and noise-SD-unit variants are given.
- 7: the noise estimator is now GetSn, and the SD choice is argued.
- 8: supp3 and fig7c are tested with stated substitutes.
- 9: fig1 reach counts are modelled.
- 10: fig2o is read from the age contrasts when the interaction is significant.
- 11 and 12: stated as before.

**Partly resolved:**
- 3: Satterthwaite df replace Wald z, but Kenward-Roger was not computed. fig4f at 16 weeks (BH p 0.026) and the noise-SD supp2bc contrast (0.038) remain borderline.

From my round-1 list of what I could not check, the open items are settled except Kenward-Roger.

**Remaining, bearing on a conclusion:**
- a. The fig7a conclusion and outcome contradict cell 76. Under the printed outputs it is `not_reproduced`.
- b. The fig7c text and notes, and the stated reason for adopting reading (i), contradict cell 85. The outcome survives.
- c. fig2n depends on which model's means count as "the model-estimated means". The additive model, the one that gives the group effect, makes it `partially_reproduced` under the adopted trace SD. This is not stated as an assumption.
- d. Finding 7's numbers are wrong (see section 2).
- e. The fig4f 16-week contrast and the supp2bc noise-SD contrast depend on Satterthwaite in place of Kenward-Roger df.

## 4. Critical findings

No finding in the record is rated `critical`. Findings 1 and 2 are rated major and minor; findings 3 to 7 carry no severity.

- **Finding 1 (major), cell 6:** cell 6 shows only the OnePhotonSeries, and cell 5 covers all 103 assets. `major` is right. The frame range in the statement is wrong (see section 2).
- **Finding 2 (minor), cell 15:** cell 15 shows the four labels. The 25,068 frames match the 16w_ncb2696 traces. The subject and age fields are correct, so `minor` is right.
- **Finding 3 (no severity), cell 9:** cell 9 shows 50 of 96 files are one identical 10-reach list. In each file, those reach times would be taken as that session's reaches, and nothing in the file itself shows they are not. If the finding is rated, I would rate it `critical`.
- **Finding 4 (no severity), cell 10:** cell 10 supports it (46 of 46 sessions; 3 of 46 meet the 2-s rule). I would rate it `major`: total reaches, success rate and isolation in the IT cohort are blocked or changed, and the user would notice.
