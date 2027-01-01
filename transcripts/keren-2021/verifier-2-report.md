# Verifier report, round 2: doi:10.7554/elife.62051 on ds003709 v1.0.0

"Beh [n]" and "Brain [n]" are cell indices in the notebooks handed over this round. I re-ran nothing. `docs/protocol.md` is not in the directory, so I worked from your instructions.

## 1. Outcomes and assumptions

The claims file and the record both hold 32 claims: 12 reproduced, 12 partially reproduced, 5 not reproduced, 3 blocked. **I agree with all 32 outcomes**, including `depressed-primacy-beats-recency`, now partially reproduced.

| Group | Claims | Basis |
|---|---|---|
| Sample and baseline | adolescent-sample (partial); baseline-mood-mfq and baseline-mood-healthy-vs-depressed (reproduced) | Beh [25], [29], [32] |
| Mood over time | random (not); structured (partial); adaptive (reproduced); largest change (partial) | Beh [37], [40], [43], [47] |
| Group differences | age and diagnosis (reproduced) | Beh [50], [53]. Diagnosis fails with M0 as baseline (p = 0.011), as stated. |
| Primacy against Recency | structured, adaptive, adolescent (reproduced); random, depressed (partial) | Beh [57], [63], [69], [75], [81] |
| Recency variants | adolescent (reproduced); the other four (partial) | Beh [60], [66], [72], [78], [84] |
| Other model claims | decay, gamble distinction, model recovery (partial); weight comparison (reproduced, at the margin) | Beh [88], [94], [97], [91] |
| Brain | fig4b (both), fig4c, fig4s2 (not); Recency absence and negative mood encoding (reproduced) | Brain [19], [22], [28], [31], [25], [34] |
| Blocked | manipulation-unnoticed, baseline-mood-cesd, high-risk adults | Recording `other` for the two CESD claims, where I wrote data_missing, is acceptable. The claims file marks those data as held elsewhere. |

**Assumptions (`assumed: true`, seven claims).** All are stated.
- **Lab scale (x-72)/880** (two adolescent and two depressed claims): reasonable. Equation 14 and the online targets support it (Beh [9]).
- **All 51 in the adolescent row:** reasonable, but the consequence of the alternative is misstated (section 2, item 1).
- **A pair is a participant** (two adaptive claims): reasonable, and directed by the claims file.
- **S(i) for the gamble distinction:** reasonable. S(ii) would give not reproduced, and the record says so.

**Claims file.** All its quotes are in the paper's text. I found no misreading that changes an outcome. It still omits the paper's exclusion of three online adults for unevenly spread ratings.

## 2. Sentences the outputs do not support

**Bears on a conclusion**

1. **Healthy-only reading with x/1000.**
   - Beh [76]: "Under it the test fails here (p = 0.32) and this claim would be partially reproduced." The record's notes for `adolescent-primacy-beats-recency` say the same.
   - The criterion says "Not reproduced when the test does not hold". In Beh [75] the healthy-only test fails under every S, W and scale, so the outcome would be **not reproduced**.
   - Beh [82] repeats the error: "the two on the adolescent sample partially reproduced, whether that sample is all adolescents or the healthy ones".
   - For the variants claim, the healthy-only x/1000 rows hold 0 to 3 of 4 (Beh [78]). That gives partial or not reproduced, depending on the reading.

2. **Repeats that were not run.**
   - Beh [99], on the three uneven adults: "each test is repeated without them". They are not left out in Beh [47], [88] or [94].
   - Beh [99]: "the claims are repeated with one file per number", and Beh [8]: "the claims on the structured task are repeated". This was done in Beh [40], [63] and [66] only. It was not done in Beh [47], [88], [91], [94] or [97], which also use the structured sample.
   - Beh [4]: "each test on adolescents is also run without them". It was not done in Beh [88], [91] or [94].

**Minor**

3. Brain [32]: "under either group test, with or without the two participants with an unclear clock". Only the one-sample test was run without them (Brain [37]). Accumbens t is then 4.03, outside the stated "about 4.3 to 4.5".
4. Record, `age-no-group-difference-in-mood`: "participants minus 2 degrees of freedom as in the paper". The paper prints F(152,1) for 80 + 72 = 152 people, so this is not minus 2. It does hold for the diagnosis test (70).
5. Record, `random-primacy-beats-recency`: "The medians are 0.0061 and 0.0060 … to 0.0100 and 0.0099". The lowest are 0.0053 and 0.0053 (S(ii), W(a), Beh [57]). The notes also do not say that the Recency median is slightly the lower one under every reading.
6. Brain [40]: "a few at the edge of the brain by several mm". The maximum is 11.65 mm, and no output shows where those points are (Brain [41]).
7. Brain [16] and finding 10: "fewer sub-bricks (up to 35)". No output shows this.
8. Beh [70] and the record: positions after the 34th "which only two participants have". With 38 and 44 ratings, positions 39 to 44 belong to one person (Beh [5]).
9. README:
   - Run times are given as "about five minutes" and "about 55 minutes". The outputs say 2.7 and 43.7.
   - "what it does not find is weak evidence" is too broad. For a mood effect of the printed size, detection is 93% (Brain [38]).

Every other "**Result:" sentence, Summary entry, README statement and record note that I checked agrees with the outputs.

**My round-1 reasons.** They are given in my words or close condensations, with the problem numbers attached. There are three small gaps:
- Problem 4 (the brain nulls carry little weight) is not attached to `fig4b-primacy-cluster-values`, `fig4c-primacy-vs-recency-contrast` or `fig4s2-mood-encoding-nacc`.
- The part of Problem 4 about 51 against 56 participants is left out.
- "See B4" and "below" point to text that is not in the record.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Lab scale | Resolved: one scale throughout, depressed claim changed. The healthy-only consequence is wrong (section 2, item 1). |
| 2. Matches only with W(b) | Resolved: stated beside each outcome. |
| 3. Deposited samples | Mostly resolved. Repeats by participant number are missing for the pooled and model claims. |
| 4. Weight of the brain nulls | Resolved by the simulations (Brain [38]): 56% and 58% for the expectation weight, 93% for mood. |
| 5. Seed dependence | Resolved. |
| 6. Knife edge | Disclosed; still fragile (below). |
| 7. Healthy-only reading | Disclosed, with the wrong outcome label. |
| 8. Three uneven adults | Resolved for the main claims. |
| 9. 3dMVM input | Resolved as far as the files allow (Brain [15]). |
| 10. Code penalty | Resolved: the 140-voxel gamma cluster is stated. |
| 11. AFNI steps and clock | Resolved: group tests without the two participants, and registration pictures. In the pictures the outlines fit. |
| 12. Three of five decay models | Resolved. |

The check of fitted weights against the authors' was also added, and it is strong: r is 0.98 or more with the package's penalty (Beh [20]).

**What remains that bears on a conclusion**

- **`primacy-expectation-weight-exceeds-rpe-weight`.**
  - The 0.00803 against a bound of 0.008 was not tested with one file per structured participant number.
  - The structured sample drives the difference (0.0160 alone, Beh [91]). If its mean stayed the same with 64 files instead of 78, I calculate a pooled difference of about 0.0075, which would be partially reproduced. This should be run.
  - In the other direction, three adaptive files have no ratings at all (83 files, 80 used, Beh [5]). They may be the paper's three exclusions, which would favor keeping all 80.
- **`adolescent-primacy-beats-recency`.** Healthy-only with x/1000 is the only single scale that matches the medians of both this row and the depressed row. Under it this claim is not reproduced. Finding 14 should mention this reading.
- **`structured-primacy-beats-recency`.** It depends on which file is kept for repeated numbers. This is disclosed.
- **Brain claims.** The paper's 56 participants and their weights are unknown, so the failures cannot be assigned to the paper or to this attempt.

## 4. Findings

**No finding is rated `critical`, and I would not raise any to critical.** No finding gives `versions` or `fixed_in`.

Comments on the other ratings and on the cells they name:
- **Finding 1 (major):** agree. Beh [11] shows the counts.
- **Finding 2 (`trial_type`, major):** I would rate it **minor**. No main analysis needs the column, and the mismatch is evident from the values. Beh [12] shows the numbers but not the missing definition.
- **Finding 3 (`rpe`, minor):** agree. Beh [13] shows the factor of 2 and the 1342 trials, and the amounts in the same file expose it.
- **Finding 4 (minor):** agree. The empty `response` field does mark these trials (Beh [14]).
- **Finding 5 (minor):** agree with the rating. Beh [9] shows the slider range but not the empty `multiplier` description or the missing scale text.
- **Finding 6 (minor):** agree. "Two sidecars" means two participants' run-1 sidecars; Brain [6] and [8] read no others.
- **Finding 7 (minor):** agree. Beh [11] shows it.
- **Finding 11 (unrated):** the named cell, Beh [7], shows only the repeated numbers. The sample sizes are in Beh [5].
