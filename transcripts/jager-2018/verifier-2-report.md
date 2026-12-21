**Verifier report, round 2: Jager et al. (2018), attempt jager-2018-01**

**1. Outcomes**

The claims file has 26 claims, and the attempt record gives 26 outcomes: 11 reproduced, 5 partially reproduced and 10 not reproduced. I agree with all 26.

- **The 18 outcomes that do not rest on a sample-entropy assumption.** Each matches the claims-file criterion applied to the printed outputs:
  - Main notebook: tpehgt-composition (cell 19), labor-split-counts (22), fig5-6 (26), fig7 (30), harmonics (33), the three Table 1 claims (36, 39, 43), fig13-dummy-above (46), fig13-s1 (49), term-above-preterm (52, seed sensitive), fig13-term-labor-drop (55), both fig15 claims (58, 61), table2 (67), table3 (70) and table6 (78).
  - tpehgdb notebook: tpehgdb-se-most-selected (12) and tpehgdb-outperforms (19).
- **The outcomes marked `assumed: true`.** Each states its assumption in `deviations`: r = 0.15 in stored digital units and, where it applies, undefined SE set to the largest finite value.
  - **fig16-se-b1-toco, not reproduced (cell 64).** In round 1 I disagreed. I now agree under the adopted reading, because (i) fails under every treatment of undefined values. The criterion says "both readings of O1" but does not say which one decides. Under r = 0.15 SD this claim would be partially reproduced, and the notes say so.
  - **table4, not reproduced (cell 75).** In round 1 I disagreed. I now agree at the claim's seed: S2 SE_B3 is selected 8 times against 7 for S2 SE_B2. It is fragile, because the other four seeds give partially reproduced under the same reading. It is flagged seed sensitive.
  - **table5ab, reproduced (cell 82).** Seed sensitive, and correctly flagged. **table5cd, reproduced (cell 85).** Both match my round-1 recount.
  - **table7, reproduced (cell 88).**
  - **tpehgdb-pa-top-ranked, reproduced (cell 9).** The largest-finite fill was adopted after round 1. It is still reasonable, because leaving out the 21 records and using r = 0.15 SD give the same result.
- **Is the digital-units assumption reasonable?** Yes. It is stated, and it is the only reading under which the paper's own single-TOCO-SE subsets give Table 7. The exact 99.06% match is weak evidence for it: the record itself notes that this is 105 of 106 intervals.
- **Three tpehgdb outcomes carry `assumed: true` without depending on it.** tpehgdb-se-most-selected and tpehgdb-outperforms fail under every reading at the claim's seed, and tpehgdb-table10 holds under every reading (tpehgdb cells 12, 15 and 19). The README labels them "(assumption)" for the same reason. Their outcomes are unaffected.

**2. Sentences the outputs do not support**

- **README:** "with one tolerance in mV for every record it disappears." Cell 88 shows the Table 6 subsets drop to 54.59–86.26%, but the rerun selection still gives 95.28–99.81%, with 3 or 4 of 8 at or above 98%. In cell 78, with the mV tolerance, a single TOCO SE reaches a CV MCE of about 0.12. The separation shrinks; it does not disappear.
- **Cell 91 (Summary):** "The separation of non-pregnant from pregnant records by sample entropy … thus follows from the stored gain." The same outputs (cells 78 and 88) support "is much reduced", not "follows from".
- **Cell 31 and the fig7 notes:** "24 values lie below 1.08 Hz, most at the band edge of 1.0 Hz." Cell 30 counts 13 edge maxima in all, without saying which edge. Fewer than 13 of the 24 can be at 1.0 Hz unless every edge maximum is at the lower edge, and the count below 1.08 Hz falls by only 9 in the inner-maximum variant.
- **Cell 37:** "The largest departures are S3 term labor … and S2 term labor." S2 term labor is third, whether departures are measured relative to the printed value (TOCO preterm nonlabor is 47% off against 44%) or in absolute terms (S1 and TOCO term nonlabor are larger).
- **Finding 3:** "100% with one TOCO sample entropy." In cell 88, np-t contraction S2+TOCO with the Table 6 subset gives 98.96%. The 100% holds in 3 of 4 tasks.
- **README:** "It takes about 31 minutes." Cell 92 prints 21.7 min.

Every other sentence of the "**Result:**" cells, both Summary sections, the README and the record's notes that I checked agrees with the printed numbers.

The `verifications` block gives my round-1 reasons faithfully and in my own words, including problems 1, 2, 3, 4, 6, 7, 8 and 9 where they bear on a claim. The `agrees` flags are false on exactly the four claims where I disagreed: fig16, table4, table5ab and table5cd.

**3. Round-1 points**

Resolved:
1. **The judge5 bug.** CA and AUC are now counted separately (cells 82 and 85).
2. **The gain artefact.** A variant with one tolerance in mV for every record was added (cells 16, 64, 78 and 88), the artefact is stated in cells 17 and 89 and in finding 3.
3. **The ln(K(K−1)/2) fill.** It is replaced and kept as a variant. Counts are printed, and the ranking without the affected records is shown (tpehgdb cells 3 and 9). This changed tpehgdb-pa-top-ranked, correctly.
4. **O1a on the TPEHG DB.** It now runs, with an exactness check of the faster implementation (tpehgdb cell 6).
5. **The inconsistent statement of the adopted reading.** It is now consistent.
6. **The degenerate inside-fold QDA.** It is explained (tpehgdb cell 16) and recorded as finding 4.
7. **The fig7 band-edge maxima.** An inner-maximum variant was added; the outcome stands.
9. **Ties and margins.** They are now stated in the notes.

Point 8 (Bhattacharyya scale) is unchanged and is put to the authors in finding 5.

Remaining points that bear on a conclusion:
- The outcomes for fig16, table6 and table7 rest on a reading that the attempt itself shows to be an artefact of the stored gain. This is stated, but table7 "reproduced" reproduces that artefact.
- table4 and table5ab are decided by the claim's seed against the other four seeds.
- In the early TPEHG DB task, all preterm records, real and ADASYN, lie in the span of 19 real records, which is rank-deficient in 22 features. The about 100% of tpehgdb-table10 likely reflects that degeneracy, not separability. Finding 4 covers this only in part.
- The non-pregnant interval length (102 s against 92 s) still cannot be checked.

**4. Critical findings**

No finding in the attempt record is rated `critical`. Findings 1 and 2 are `minor`, and findings 3 to 6 are about the paper and carry no severity.

- **Finding 1 (copied non-pregnant interval positions).** Cell 13 shows it: 12 to 22 shared boundaries per record. `minor` is right. The paper says only that non-pregnant interval lengths were set to match contraction intervals, and copying term-record positions is consistent with that. No analysis taking these intervals as given comes out wrong.
- **Finding 2 (102.2 s against 92 s).** Cell 19 shows it. The paper prints 92 (± 37) s. `minor` is right.
