# Round 2 verifier report: Sollai et al. (2017), PHYSIONET:unicaprop 1.0.0

The claims file has 28 claims, and the attempt record gives an outcome for each: 20 blocked, 4 not_reproduced, 2 reproduced and 2 partially_reproduced. Only `fig5a-amplitude-by-taster` is marked `assumed: true`.

## 1. Outcomes

I agree with all 28 outcomes.

- **Blocked (20 claims):** I agree. Cell 5 shows the deposit holds only 39 .dat files, 39 .hea files and RECORDS. The headers hold only Gender and Prop Taster Category. `subject-groups` is now blocked, which is what I asked for in round 1.
- **fig3-negative-monophasic, reproduced:** I agree (cell 21). It holds under every reading, so it needs no assumption.
- **fig3-amplitude-range, not reproduced:** I agree (cells 24 and 25). No reading gives a smallest value near 5.8 mV or puts it in a non-taster. Neither T record is ever the smallest or largest value.
- **fig3c-representative-derivatives, not reproduced:** I agree (cell 28). No super-taster reaches 130 ± 13 mV/s under either O2 reading.
- **fig5a-amplitude-by-taster, reproduced, assumed:** I agree. The assumption (time zero at the detected onset, O2b) is stated in the deviations and is reasonable, because cell 12 shows 38 of 39 onsets before 6 s. The margin is very thin:
  - F = 11.607 against a lower bound of 11.552.
  - The result holds only under O2b with O3a or O3b.
  - Assigning d8 to NT and d9 to ST gives F = 8.13 (cell 32), outside tolerance.

  The record states all of this.
- **fig5b-derivative-by-taster, not reproduced:** I agree (cells 35 to 37). Every variant, including the measure that uses no fit, gives F of 2.85 or less.
- **fig6a-amplitude-time-taster-parallel, not reproduced:** I agree (cells 42 and 44). The interaction is significant in every reading and every T-record variant.
- **fig6b-rate-time-taster, partially reproduced:** I agree (cell 47). The interaction is significant in 30 of 30 rows, but F is in tolerance in 0 of them. Because F fails, the outcome cannot be "reproduced" whatever the post hoc pattern does.
- **rate-2p5s-twice, partially reproduced:** I agree (cell 52). The ST/NT ratio is within tolerance in 15 of 15 readings, and the genotype half cannot be tested. This is the change I asked for in round 1.

The claims file does not misread the paper on anything I checked:
- "homozygous for PAV" comes from Results paragraph 2, where the paper says "homozygous for the tasting variant of TAS2R38".
- The interaction reading of F(2.5, 50) matches the degrees of freedom for 43 subjects.
- The "twice" claim matches the Discussion.

## 2. Text against outputs

Nearly every sentence is supported by the printed outputs. These are the exceptions, all minor:

- **Cell 33:** "P = 0.00014 and 0.00013". The 0.00013 for O2b O3b is not printed at that precision; cell 31 shows 0.0001.
- **Cell 45, and the fig6a notes in the record:** "With the `T` records assigned to groups in any of five ways, the interaction stays significant under all 24 combinations". Cell 44's 24 rows include the 4 rows where the T records are left out. The five assignments give 20 combinations. All 24 are significant, so the conclusion stands.
- **fig5a notes in the record, and cell 33:** "F = 10.28 under (O3c)" is given only as an O2a value. Cell 31 shows that O2b O3c also gives 10.276, outside tolerance. So the outcome rests on O2b together with O3a or O3b, not on O2b alone.
- **Cell 29:** "the fit flattens the initial fall (fig5b section)". The evidence is in cells 14 and 16, not in the fig5b section. Also, the fit-free measure used to argue "the failure may come from the fit" gives values far above any fit, such as ST d38 at 261.8 mV/s and MT d15 at 177.1 mV/s (cells 16 and 37). It may be picking up fast transients, so d33's 136.4 mV/s is weak support. The wording is hedged and the outcome is unaffected.
- **Cell 50, and the fig6b notes in the record:** "The outcome is the same under every reading" is true of the readings of O2, O3 and O4. With d8 as NT and d9 as ST, the O4a interaction is not significant (GG p = 0.0548, HF p = 0.0514; cell 49), which the same paragraph reports.
- **README:** "about 40 s of it reading the files". Cell 1 prints 28 s.

The Summary (cell 54) matches the outputs, including 139.2 mV, F = 11.61, F = 2.21 with P = 0.13, GG P = 0.011, F = 4.77, ratio 2.04, 19 of 28 claims blocked by missing data, onsets before 6 s in 38 of 39 records and more than 1 s before in 5, and the transient of about 34 mV.

The README's outcome table matches the attempt record. The finding statements match cells 5 to 9 and 12.

The `verifications` block states my round-1 reasons accurately and in my own words, and it marks disagreement on `subject-groups` and `rate-2p5s-twice`.

## 3. Round-1 points

**Resolved:**
1. `subject-groups` is now blocked.
2. `rate-2p5s-twice` is now tested in part, with the ratio shown under all 15 readings (cell 52).
3. The onset text is corrected, and O2a is flagged as the biased reading (cells 12 and 14).
4. The O4b rate at 2.5 s now starts from the amplitude at time zero. The O2a O3a O4b F is now 3.97, the same as O3b (cell 47).
5. Partly resolved. The step-down rule is now applied in `posthoc` and in `rm_posthoc` under span "within". It is still not applied under span "all", which the record states. This does not bear on an outcome, because the F tolerance fails in every row.
6. The docstring now matches the code.
7. T-record variants are now run for the amplitude range and both repeated measures ANOVAs (cells 25, 44 and 49).
8. The concern about degenerate fits from section C is addressed. Cell 16 shows per-subject fit parameters, three near-degenerate fits, and a measure that uses no fit. Cell 37 shows the fit is not the sole cause of the fig5b failure.

**Remaining, and bearing on a conclusion:**
- fig5a's "reproduced" depends on one reading: O2b with O3a or O3b, with T records excluded. F clears the lower bound by only 0.055. This is stated in the record. The record and cell 33 should also say that O2b O3c fails.
- How the paper's post hoc span was set cannot be settled from the paper. It is recorded as a question for the authors and does not change the fig6b outcome.

## 4. Critical findings

No finding in the attempt record is rated `critical`. Findings 1 and 2 are `major`, findings 3 to 6 are `minor`, and findings 7 to 9 are questions for the authors with no severity.

I agree with these ratings. Finding 2 (the stimulus time is not marked, and onsets fall before the nominal 6 s in 38 of 39 records, cell 12) changes a main analysis in a way the user would notice. Nothing in it shows a recording filed under the wrong subject, session or label, or signals on different clocks, so `major` is right.
