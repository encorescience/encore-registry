**Verifier report, round 2: Ludlow et al. 2026 (eLife 112125), DANDI:001851 version 0.260521.0237**

The claims file has 20 claims, and the attempt record gives 20 outcomes. Four of them carry `assumed: true`: fig2ghi, fig2s1, fig3s2 and fig4kp.

### 1. Outcomes

I agree with all 20 outcomes. Points to note:

- **fig1ij, partially_reproduced: agree.**
  - The upper-wing change is −35.3°, p = 3.1e-05 (cell 19).
  - The lower-wing change is +6.6°, p = 0.25, and its interval includes 0.
  - The new check at each wingbeat from 22 to 40 ms gives p 0.10 to 0.21.
- **fig1lm, reproduced: agree** (cell 22: p = 0.044, 10 of 16 movies, lower-wing amplitude −15.6°).
  - It rests on O2's maximum. The claims file fixes that reading.
  - The back-to-front alternative reverses the result: +2.2°, p = 0.18 (cell 49).
- **fig1n, fig1o, fig1pq and figs1-2, partially_reproduced: agree** (cells 25 and 29). No test is significant, and the b1/b2 cap applies.
- **fig2abc, reproduced: agree** (cell 34). Every test passes under readings A, B and C, also with Bonferroni over five.
- **fig2def, partially_reproduced: agree.** Body pitch has p_bonf 0.276 and 1.0 (cell 37).
- **fig2ghi, reproduced, assumed: agree.**
  - The assumption is stated: the onset-to-40 ms reading.
  - It is reasonable, because the criterion runs both time readings without ranking them.
  - The stim-period reading fails (p_bonf 1.0), and the GtACR1 control also pitches up by +2.3° (cell 40).
- **fig2s1, changed to partially_reproduced, assumed: agree with the change.**
  - The criterion reserves not_reproduced for a difference "under all of them" (all the readings).
  - O1b with O3(b) finds no difference (omnibus 0.093 and 0.063, cell 43), so the outcome rests on the reading. Under that reading both i1 and i2 inhibition show no difference, and the missing b3 activation caps the outcome at partial.
  - The assumption is stated. It is reasonable only on a broad reading of "readings" that counts O1 as one. If only O3 and the control readings are counted, O1a finds a difference under both O3 readings, which by fig1n's rule would be not_reproduced.
- **fig2jk, partially_reproduced: agree** (cell 46).
- **fig3de and fig3f, reproduced: agree.** fig3hj, not_reproduced: agree (cells 52 and 53).
- **fig3s2, reproduced, assumed: agree on the criterion's wording.**
  - It holds only under O5(b), rule (i) and the ellipse area at the model's own scale (0.50 of body weight).
  - It fails under rule (i) when the torques are scaled to carry the weight (cell 53).
  - The assumption is stated. It is weak but allowed.
- **fig4cf, not_reproduced: agree.** fig4gj, reproduced: agree (cells 57 and 58).
- **fig4kp, partially_reproduced, assumed: agree.**
  - The ratio is 4.30 under the ellipse area, O5(b), O6(c) and roll torque, against an upper bound of 4.4.
  - Under O5(a), only 0.24 to 0.37 of movie pairs fall in range (cell 60).
  - The assumption is stated.
- **fig5c and fig5d, blocked as not_runnable: agree.** In round 1 I gave data_missing. The claims file marks these data `data: elsewhere`, so not_runnable is the right reason.

### 2. Sentences the outputs do not support

- **Cell 38:** "Body pitch does not fall significantly … (corrected p 0.32 and 1.0 under reading B)." Cell 37 prints p_bonf 0.276 for `pitch_b_end`; 0.32 is the round-1 value. The attempt record correctly says 0.28.
- **Cell 30:** "median gains near those of Beatus et al. (2015)". No Beatus values are printed.
- **Cell 50:** "The data support O2's reading."
  - The cell only shows that the maximum reading matches the paper and the alternative does not, so the argument is circular.
  - It also leaves out that under the alternative, i2 activation gives a significant increase: +2.28, p_bonf 0.00095 (cell 49).
- **Summary (cell 62) and README:** "Two outcomes rest on one reading each". The attempt record has four outcomes with `assumed: true`. fig2ghi rests on the time reading (cell 40) and fig2s1 on O1b with O3(b) (cell 43).
- **README row:** "Partially reproduced (i1 only; no b3 activation data)". The partial outcome rests on the O1b with O3(b) reading, where i2 inhibition also shows no difference (cell 43). "i1 only" misstates the basis; the Summary row is accurate.
- **README:** "866 free-flight movies". These are 866 files of 797 distinct recordings (cell 3: 797 subjects; cell 5: 69 recordings deposited twice).
- **Cell 61:** "in range on the average wingbeats only for roll torque at x = 1 (4.30)". This is true for the ellipse area only. With the code's area the same reading gives 3.94, also in range, but there the b3 pattern fails (cells 58 and 60).
- **Findings text in the attempt record:**
  - finding-labels says Expr_97 is "between Expr_99 and Expr_100". 97 is not between them (cell 13). The cell also does not print the strain string "SS01062>UAS-UAS-GtACR1".
  - finding-optogenetic-metadata says the stimulus site's location is "TBD". This is not printed in cell 7.
  - finding-no-perturbation-marker says the median excursion is "2 to 9 in free flight". In cell 10, the CsChrimson free-flight experiment Expr_45 has 20.9.

Every number in the attempt record's notes matches the outputs: cells 19, 22, 25, 29, 34, 37, 40, 43, 46, 52, 53, 57, 58 and 60.

The attempt record states my round-1 reasons faithfully and in my own words. It folds my problem points into the matching claim rows: B4 into fig1ij, B9 into fig1lm, B10 into fig1n, B7 and B8 into figs1-2, B6 and B11 into fig2abc, B1 into fig3s2, and B2 into fig4kp. B12 and part of B11 are left out; neither bears on a conclusion.

### 3. Round-1 points

**Resolved:**
- B4, as far as the data allow: no hidden lower-wing increase within 40 ms (cell 19).
- B5: recorded as a finding.
- B6: Bonferroni over five is printed.
- B7: per-group fractions of positive gains are printed (cell 29).
- B8: no effect on any conclusion.
- B9: disclosed, with a new cell and a finding (cells 12 and 49).
- B10: the Expr_213 movie is dropped as a check (cell 25).
- B11: the endpoint is now the sample at 40 ms; roll has no wrapping (cell 12).
- B12.
- Every request in my list C is met: the force vector per wing, the convention cell, the MP4 durations, the per-movie Figure 4 tables, the pair-ratio distribution, the lower wing at each wingbeat, and the gain-sign fractions.

**Remaining, bearing on a conclusion:**
- **fig3s2:** reproduced only under O5(b), rule (i) and the ellipse area, at a model scale that carries half the weight. It fails when the torques are scaled to carry the weight (B1).
- **fig4kp:** rests on one combination, at 4.30 against a bound of 4.4, and fails over movies by the majority (B2).
- **fig2ghi:** body pitch is significant only at the onset-to-40 ms reading (B3).
- **fig2s1:** now rests on the O1b with O3(b) reading.
- **Wing-pitch conventions:** fig1lm, fig1pq and the wing-pitch parts of fig2abc, fig2def and fig4 depend on O2's maximum and the undocumented stroke convention. The alternative reverses fig1lm and the i1 activation wing-pitch result (cell 49).
- **Time window:** the 40 to 50 ms window cannot be tested.

### 4. Critical findings

Findings 1 and 2 are rated critical. Neither gives `versions` or `fixed_in`.

**Finding 1** (69 recordings deposited twice; output finding-duplicate-recordings, cell 5). Cell 5 shows what the finding states:
- 47 CsChrimson recordings shared between the control and i2.
- 21 i1/i2 GtACR1 perturbation recordings, across six experiments.
- 1 i2/b3 recording (08042025/Expr_213).

Two caveats:
- Full identity of all nine series is printed for one example pair only (difference 0.0). The others are matched by a key built from the first 40 samples of roll and left stroke (`roll._trace_key`). That is strong evidence, but not a full comparison.
- The statement's 69 includes the 47 of finding 2 but lists only 22, so the two findings overlap.

The shared subject ids (797 subjects in 866 files) hint at the duplication, but nothing shows which genotype is right. Critical is the right rating: one recording is deposited as two, under the wrong label.

**Finding 2** (i2 activation filed as the CsChrimson control; output finding-i2-activation-filed-as-control, cell 6). Cell 6 shows control experiment 25072018/Expr_13 at a median of −28.5° (32 measured), against −4.0 to +1.7 in the other control experiments, and i1 activation at −29.9 and −23.0. The count of 47 comes from cell 5, not cell 6. Critical is the right rating: the data are filed under the wrong label and contaminate the control set, and nothing in the files shows which label is right.
