**Round 2 verification: Barzó et al. 2025 (doi:10.7554/elife.100390) on DANDI:001281 0.251110.1752**

The claims file has 37 claims. The attempt record gives 14 reproduced, 7 partially reproduced, 3 not reproduced and 13 blocked. Four outcomes are marked `assumed: true`: sag-increase-with-age, fig4d-adaptation, pathology-control-passive and burst-firing-fraction.

**1. Outcomes**

I agree with all 37 stated outcomes.

- **Blocked (13).** All are justified by cells 15, 20 and 23. The fig1b-cohort criterion itself expects a dandiset that holds only the analysed recordings.
- **fig4c-first-ap-latency (partially reproduced).** In round 1 I said not reproduced. I now accept partial. The criterion has no partial band, and two of its three conditions hold on the deciding set (cell 78). The condition that fails, "infant highest", fails on one group. That group's mean comes from two patients recorded with 10 pA steps and large onset jumps (cell 78). All three conditions hold on each of the three variant sets.
- **pathology-control-passive (partially reproduced).** In round 1 I said reproduced under O3 (b). I now accept partial. Table 4's "0-63%" points to a crossing reading, and all four crossing readings (tau_a, tau_a100, tau_c, tau_c100) give partial; only the fitted readings give reproduced (cell 84). The assumption is stated. tau_c is a correction made in this attempt, not a claims-file reading, and the record says so.
- **sag-increase-with-age (reproduced, assumed).** The assumption is stated and reasonable. The claim also passes under O4 (a) as stored and under sag_bc, and fails under sag_b and sag_c (cell 48).
- **fig4d-adaptation (partially reproduced, assumed on O8 a).** Stated and reasonable. Under O8 (b), p = 0.14 (cell 81).
- **burst-firing-fraction (reproduced, assumed).** Stated and reasonable. Both readings fall within 10 ± 5 % (cell 96).
- **Assumptions not marked.** fig4b and fig4c are not marked `assumed`, yet their outcomes depend on letting all 457 cells decide. That choice is the author's: O10 says the all-cells result is reported "as a variant". On the variants, fig4b under O7 (a) reverses to p ≥ 0.05 on two of three sets (cell 75), and fig4c holds in full on all three (cell 78). Both notes state the reversal; the `assumed` flag should be set too.

**2. Sentences not supported by the outputs**

- **Cell 99 (Summary):** "resting potential, half-width, amplitude, rheobase and latency means agree closely with Tables 1 and 2". Late childhood latency is 170.3 against 115.29 ms (cell 78), and late childhood rheobase 222.9 against 252.8 pA is outside tolerance (cell 60).
- **Cell 99:** "a few files use 10 pA increments or 1000 ms steps". Cell 16 shows 61 of 457 files with 10 pA steps, including 38 of the 72 infant cells. The sentence also leaves out the 37 files that carry a holding current.
- **Cell 85:** tau_c "matches the Table 1 means best (5 of 7)". tau_b100 also gives 5 of 7 (cell 42), so it is a tie. The README's "input resistance, tau and sag ratio match Table 1 best with the onset jump taken out" overstates tau in the same way.
- **Attempt record, fig2b notes and the table1-sample-sizes response:** "per-cell SDs … 36.6 to 186.7 against 37.5 to 188.06 MOhm". Cell 12 gives a late childhood SD of 33.6 (Table 1: 34.29), so the ranges are 33.6 to 186.7 against 34.29 to 188.06. The SDs still match; only the quoted range is wrong.
- **Attempt record, fig4b response:** "all cells (O10) decide, as the claims file provides". O10 calls the all-cells result a variant. This is the same point as in section 1.

I checked every other "**Result:**" sentence, the rest of the Summary, the README, and the notes and findings statements against cells 4 to 96, and the printed numbers support them. The round-1 reasons in `verifications` match my report faithfully, condensed, with the problem numbers attached to the right claims.

**3. Round-1 points**

Resolved:
- Point 1, which set decides: the notebook now states it and shows three variants (cells 17 and 18).
- Point 2, bridge balance: Rs-corrected readings were added (rin_d, tau_c, sag_ac, sag_bc), shown in cells 12, 42 and 45.
- Point 3, rin_b drift: it is now fitted per deflection; minimum 18.1 MOhm (cell 4).
- Point 4, tau crossing delay: the running mean is now centred (barzo.py, lines 291–294).
- Point 5, reading (b) region counts: now compared (cell 23).
- Points 6 and 7: patient-mean tests and UMAP patient counts are printed (cells 30, 57 and 72).
- Point 8: no rin_b test is significant any more (cell 84).
- Section C requests, all now printed: free-text fields (cell 15), sub-0 mV events (cell 60), latency drivers (cell 78), protocol cross-tab (cell 16), rs_est behaviour (cell 12).

Remaining, bearing on conclusions:
- The cell-set choice for fig4b, fig4c and fig4d, as described in section 1. fig4b and fig4c should carry `assumed: true`.
- Adopted readings differ between claims without changing any outcome. fig2d reports sag_a as measured while sag-increase adopts sag_ac. fig2c reports tau_a while pathology-control-passive adopts tau_c.

I still find no place where the claims file misreads the paper.

**4. Critical findings**

No finding in the attempt record is rated `critical`, and I agree none should be. The Vm conversion factor (cell 10), the flat sweeps (cell 11), the 98 patients against the paper's 99 (cell 14) and the protocol variants (cell 16) are all evident from the values and are rightly rated minor. The missing series resistance and the missing morphology block main analyses and are rightly rated major (cells 12 and 15).
