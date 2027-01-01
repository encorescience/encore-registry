# Verifier report, round 2

Counts come from the claims file and the attempt record. There are 34 claims: 14 reproduced, 7 partially reproduced, 9 not reproduced and 4 blocked. Cell numbers are 0-based and refer to this round's notebook. The outcomes in the record, the Summary and the README agree with each other.

## 1. Outcomes and assumptions

**I agree with all 34 outcomes.** Four of these are changes from my round-1 view:

| Claim | Round 1 | Now | Why |
|---|---|---|---|
| fig2ab-rt-modulation-larger-than-vd | partially | agree, reproduced | It rests on adopting W2, which is stated and marked. The Peer Review File supports W2. With one common window the direction holds (6.99 against 0.52; 2.06 against 0.49, P = 0.11; cell 59). |
| fig2ab-common-boundary | partially | agree, reproduced, very fragile | Under the claim's seed both readings hold for both splits. Easy against hard at the response fails with M2 and for three of four other seeds (cell 62). The outcome depends on the "claim's own seed" rule. I do not have `docs/protocol.md` and cannot confirm that rule. |
| suppfig3a-slopes-weakly-predict-rt | reproduced | agree, partially | The criterion's own readings all miss under the main fit and all five seeds (cells 70, 83). |
| suppfig3b-no-serial-autocorrelation | partially | agree, not reproduced | 0.0226 is above 0.0209, and the criterion has no partial outcome (cell 76). |

**Agreements that need a qualification:**
- **supptable2-model-parameters:** "partially" holds only under M2. The declared main reading, M1, has 1 of 4 means within tolerance, which is not reproduced. The criterion allows M2, but neither the conclusion nor the record says the outcome depends on it.
- **fig1c-centroparietal-cluster:** reproduced under L2 only. The main reading, L1, gives ten electrodes. The record says so.
- **supptable1-other-eeg-clusters:** partial is right (G2 V1: 118 voxels, Z = 3.25, no negative cluster; cell 99). It rests on leaving noisy trials out, which is stated.
- **supptable1-rt-map:** partial by the count, but weak. Chance alone gives 13.8 matches, against 13 needed (cell 128).
- **fig3d-ppi-vmpfc-striatum:** partial is right. The region label rests on 131 of 490 voxels (cell 117).

**Assumptions on outcomes marked `assumed: true`.** All are stated, and I find them reasonable:
- inferred electrode names
- M1, P1 and L1 as the main reading
- W2 for the RT against difficulty comparison
- noisy trials left out of the fMRI regressor
- the 8 mm sphere in place of the pMFC cluster
- atlas regions
- sub-14 as the participant left out

**Two problems with how assumptions are recorded:**
- **sub-14 not marked.** Seven outcomes list "Assumption, sub-14…" but lack `assumed: true`: the three behavioural tests, lost trials, model fit, parameters and BIC. The three behavioural tests are shown to be unaffected. Lost trials cannot plausibly change, as sub-14 has one late response. For model fit, parameters and BIC no variant is shown.
- **sub-14 evidence is one-sided.** Cell 14 cites the mean RT match. It omits that the RT t statistic fits better without sub-13 (-3.99) than without sub-14 (-4.29), against -3.95 printed (cell 13).

**Claims file.** I found no misreading of the paper in the passages I rechecked: noisy trials, lost trials, the control model, pMFC specificity, the coupling, and the pMFC location.

## 2. Sentences the outputs do not support

**Bearing on a conclusion**

1. **Cell 133:** "Where the readings differ, the main reading decides, for every claim alike."
   - This is false. fig1c is decided by L2, supptable2 by M2, and the RT against difficulty claim by W2.
   - Cell 82 has the same fault: "A result that is better only under M2, L2 or another seed is not adopted, for any claim". It names fig1c as an exception but not supptable2.
2. **Record, fig3c, and cell 97: a relevant cluster is not mentioned.**
   - The record says "12 positive clusters survive elsewhere, the largest in the left precentral gyrus". The number is right.
   - One of the 12 is a medial frontal cluster at (-2, -6, 48), with 210 voxels and Z = 3.18 (cell 96). It survives V1 only.
   - Its peak is about 15 mm from the printed peak. By coordinates it lies in or near the supplementary motor area, where the paper's Discussion places its cluster.
   - At Z > 1.96 a cluster of 1198 voxels with the same peak Z (3.18) comes within 8 mm of the printed peak.
   - "Not reproduced" stands under the 8 mm rule. The conclusion, and the Summary's "is not found", should mention this cluster.
   - The record's "its overlap with the juxtapositional lobule and cingulate cortex cannot be given" could be answered for this cluster, since the atlas is loaded.
3. **Record, deviations of nine fMRI claims:** "A variant without them is shown" (late responses).
   - That variant exists only for the EEG map (cells 96, 99).
   - It is not shown for pMFC specificity, the model without VD and RT, short/long RT, boundary, coupling, vmPFC/striatum by VD, or the VD, RT and stimulus maps.
4. **Record, results-vmpfc-striatum-modulated-by-vd, deviations:** "M2 and L2 are shown". Cell 120 shows neither.

**Wording or detail**

5. **README:** "It takes about 55 minutes on 4 CPUs". The run printed 62.1 min (cell 131).
6. **Cell 118:** "as it extends into white matter", and the record's response "the white matter beside it". Cell 117 prints only "no label 351". No tissue map was used.
7. **Cell 104:** "The RT coefficient is the higher one as built (t(20) = -2.05)". P = 0.054 is omitted, so the difference is not significant (cell 103).
8. **Record, supptable2:** "The likelihood is noisy and flat along k and sigma." No output shows the likelihood surface.
9. **Cell 133:** "the size of the cluster is uncertain by one". Cell 42 gives 8 to 11 across readings and placements.
10. **Cell 133:** "The behavioural, model and EEG claims are shown for five seeds". The behavioural tests use no seed.
11. **Cell 93:** the two templates "differ by a few mm". This is not measured in the notebook.
12. **Record, finding 4:** "Names can be read from the correlations between channels for 62 of them". The first 20 names were assumed, not read. Channels 1 to 20 alone give a correlation with distance of -0.01 (cell 8), which cell 9 does not discuss.
13. **Record, finding 7:** "only the qform is right". Cell 90 tests the sform only.
14. **Record, finding 9:** "3 of 4 means within 10% against 1" holds for the claim's seed. The other four seeds give 2 (cell 33).
15. **README, "Problems found":** omits the sform fault, which the record rates major.

All other numbers I checked in the conclusions, Summary, README and notes match the outputs.

**My round-1 reasons in the record.** They are given in my words, shortened fairly, and all four round-1 disagreements are recorded. Two small points:
- For supptable1-other-eeg-clusters my "(weak)" is dropped.
- For the same claim, `agrees: true` refers to the present outcome. In round 1 the author had "not reproduced". The response does say the outcome changed.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 montage circular | Resolved in the text. The names remain an assumption (see item 12). |
| B2 channel 64 | Resolved. Its best site is tested and the count is called fragile. |
| B3 sphere for pMFC | Resolved as disclosure. The limit remains. |
| B4 striatum box | Resolved. Atlas labels are used and each cluster counts once. |
| B5 seed and reading flips | Mostly resolved by the table in cell 83. The rule as worded is wrong (item 1). |
| B6 slope window | Resolved. |
| B7 noisy trials in fMRI | Resolved. It changed one outcome and raised the pMFC Z from 1.20 to 2.08. |
| B8 late responses | Partly resolved. There are no variants for nine fMRI claims, nor for the cluster and electrode correlation claims. |
| B9 sub-13 or sub-14 | Resolved for the cluster and the EEG map. The RT t statistic is not discussed. |
| B10 M2 and L2 | Resolved, except in cell 120. |
| B11, B12, B13 | Resolved. |
| B14 wavelet cycles | No change needed. |

From my round-1 section C, registration at pMFC is now shown (cell 92) and looks adequate.

**What remains that bears on a conclusion:**
- The unreported medial frontal cluster (item 2).
- The dependence of supptable2 on M2, and the wrong "main reading decides" sentence.
- The false statement that late-response variants are shown for nine fMRI claims.
- The pMFC region claims and the coupling test a sphere, not the paper's region. In 13 of 21 participants the coupling seed is the whole sphere. This is disclosed and cannot be fixed without a cluster.
- The vmPFC cluster is one of seven surviving negative clusters in model (b)(c), several of them posterior (cell 117). The conclusion does not say so.

## 4. Findings rated critical

Two findings are rated `critical`. Neither gives `versions` or `fixed_in`; only version 1.0.2 was read.

**Finding 1, sub-05 run 1 holds sub-04 run 1.** Named output `finding-sub05-run1-copy`, cell 89.
- **Shown:**
  - median voxel correlation 0.9978 over 72,579 voxels
  - equal affines
  - R² of 0.138 with sub-04's events against 0.007 with sub-05's
  - largest correlation between any other two runs 0.388
- **Missing detail:** bitwise equal values are 0.0%, so this is the same recording processed or saved differently, not an identical file. The finding should say so, because a checksum comparison will not reveal it.
- **Rating:** `critical` is right. One recording is deposited under two subjects and nothing in the files shows it.

**Finding 2, sub-14 BOLD out of step with its events.** Named output `finding-sub14-clock`, cell 88.
- **Shown in cell 88:** R² is 0.074 and 0.045 at 12 volumes, against 0.008 and 0.005 at 10. The finer grid peaks at 30.5 and 30.0 s, where the files imply 25 s.
- **Shown elsewhere:** "40 of the other 41 runs" comes from cell 87, which the finding does not name.
- **Slightly too broad:** "gives no response in this participant" was tested only in visual and motor voxels.
- **Rating:** `critical` is right. The signals are on different clocks and nothing in the files shows it.

I would not raise any other finding to `critical`.
