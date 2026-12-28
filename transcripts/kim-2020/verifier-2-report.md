# Verifier report, round 2: Kim, Atencio & Schreiner 2020 on CRCNS ac-5

The claims file holds 45 claims. The attempt record gives 45 outcomes: 15 reproduced, 5 partially reproduced, 22 not reproduced, 3 blocked. Cell numbers below refer to the round-2 notebook.

## 1. Outcomes and assumptions

**I agree with 43 of the 45 outcomes.** For the other two, the grade follows the letter of the criterion but rests on a fault in the main group (point A below):
- **tab1-fsi-spikes-higher-than-large (reproduced).** It passes only in the 37-neuron group. Spikes are not above large PSPs in the 29-neuron group (p = 0.24) or the 15-neuron group (p = 0.395). The spike FSIs in the main group run up to 1.00 (s.d. 0.22, against 0.02 for large PSPs; cell 91). The 37 include neurons with 1 and 3 spikes (cells 6 and 41, "min 1"), and an FSI from one or three events is noise. I would hold this outcome until it is re-run without the neurons that have very few spikes.
- **fig6d-spike-threshold-transition-covary (partially reproduced).** The same concern applies, less strongly: spike thresholds reach 12.44 s.d. (cell 94).

Changes since round 1 that I now accept:
- **fig4c and fig5df: not reproduced.** In the main group they fail; their round-1 passes came from the 15-neuron group, which rests on the attempt's own cluster test.
- **tab1-total-bandwidth-no-difference and tab1-event-rate-no-difference: not reproduced.** In the 37 neurons a pair differs (cells 82 and 88).
- **fig6bc-no-correlation-psp-spike-nonlinearity: reproduced.** The 37- and 29-neuron groups agree; only the attempt's own 15-neuron variant disagrees.
- **fig7e, tab2-event-rate and tab2-fsi: reproduced.** Each holds under one reading, as their criteria allow. They hold in only 1 of 6, 1 of 4 and 1 of 3 combinations of the readings run, but all three use the same event set (pre-stimulus s.d., 20 pA), which lessens the multiplicity concern.
- **tab2-latency-duration-ei-no-difference: not reproduced.** The claims file's D10 itself ties reading (a) to the paper's "peak latency", so adopting (a) is justified.

**Assumptions.** Every `assumed: true` outcome states its assumption in the deviations, and each assumption is reasonable:
- pooled baseline s.d. for tones;
- TRF region (a);
- D3 (b) for current clamp, supported by the printed pre-stimulus s.d. (cell 6);
- a cluster test for bands, justified by the printed 36 to 40 double peaks of 40 without it;
- the sign of the voltage-clamp events;
- D10 (a).

Two gaps:
- **fig1fgh carries no `assumed` flag.** It rests on the pooled s.d. just as fig1d and fig1e do, which are flagged. The per-tone s.d. gives a PSP bandwidth of 3.02 octaves and a ratio of 0.50 (cell 33).
- **D3 is read opposite ways in the two clamp modes.** D3 (b) is adopted for current clamp, while three voltage-clamp outcomes pass only under D3 (a). Each is stated, but the record never says the two choices run opposite ways.

**New problem A, which affects conclusions: the main group does not select significant STRFs.** `strf_from_events` thresholds every pixel at the 95th percentile of the pooled shifted-STRF pixels. So about 5% of the 2560 pixels pass in any STRF that has at least one event, and `sig_any` (and in practice `sig_sub`) is true for any non-empty event train. In effect the 37-neuron group is "neurons with at least one detected spike":
- The 3 "PSP but not spike" neurons are exactly the 3 with no spike under D1 (a): 17527018, 18219002 and 18920003 (cell 6).
- The group includes 171101003 (1 spike) and 17725003 (3 spikes).

This bears on fig2-strf-significance-groups (37/3 is set by spike counts, not by STRF significance). It also bears on every spike-STRF measure in Table 1 and on the spike comparisons in tab2. The spike FSI against log event rate, r = −0.98 (cell 106), fits an FSI that tracks event count.

**Claims file (report, not correction).** Under the claims file's own D6 (p < 0.05 per pixel against shifted trains), its D7 readings (a) and (b) cannot tell a significant STRF from an empty one. So they cannot express the paper's "lacked significant spike STRF subfields". This is a weakness of the claims' readings of the paper.

## 2. Sentences not supported by the outputs

- **README, outcome table:** fig4b-bsmf-btmf-correlation (not reproduced) is missing. The rows cover 44 of the 45 claims.
- **README:** "The current-clamp STRF claims are graded on the 37 neurons…". This does not hold for the claims that use bands: BF, bandwidth and latency need a subfield kept by the cluster test. fig5b uses 15 of the 37, and its output is identical to the cluster-test group's (cell 73).
- **Cell 149 (Summary):** "The tone and cohort findings use the paper's definitions and reproduce under the readings named." fig1fgh is only partially reproduced (cell 34). fig1d and fig1e reproduce only under the attempt's adopted readings, not the paper's definitions (cells 27 and 30).
- **Cell 149:** "largest differences 0.3 to 24 mV per recording". 38 of the 68 recordings listed are voltage clamp, in pA (cell 6). The record's finding already says "or pA".
- **Cell 149:** "Every recording the paper counts is present". The Supplementary Fig. 2 and 3 neurons (2 and 5) are not; the summary itself says so two sentences later.

Every other sentence of the "**Result:**" cells, the Summary and the record's notes matches the printed numbers. That includes the counts of combinations (1 of 12, 1 of 6, 1 of 4, 1 of 3), the tolerance calls and the "5 of the other 10" in tab2-nonlinearity.

**My round-1 reasons in the record.** The `verifications` section states my round-1 reasons faithfully, close to my wording, with the right problem numbers attached. The `agrees` flags (37 of 45) match the record as it then stood.

## 3. Round-1 points

**Resolved:**
- 2: the analytic group is now carried as a variant.
- 3: counts are compared as proportions.
- 5: D11 (b) and D12 (b) are run for voltage clamp.
- 6: the pre-stimulus s.d. is run, and 40 pA now has a nonlinearity and an FSI.
- 8: the CF problem is diagnosed. The CF does not track the best frequency at loud levels (r = −0.02), so fig5a's failure most likely lies in this attempt's CF.
- 9, 10, 11, 12, 13 and 15.
- Point 14 is passed to a reader, which is appropriate.
- Everything under "What I could not check": the archive listing, the Matlab lines ported (the `ringach_malone` port matches `ringach_malone_func.m`, including the `sqrt(2)`), the TRF matrix, the spike-cut table and the missing outputs.

**Partly resolved:**
- **1: the cluster test.** It no longer selects the group, but it still decides bands, BF, bandwidth, latency and double peaks. It is now a stated and justified assumption.
- **4: D8 (a).** It is kept as the claims file's reading. Main-band and in-range variants are now printed.
- **7: multiplicity.** The notes now give the number of combinations tried for each pass.

**Remaining, bearing on a conclusion:**
1. **Problem A, the main group.** tab1-fsi (reproduced) and fig6d (partial) may depend on 1- and 3-spike neurons. fig6b, fig6efg, tab2-fsi and tab2-btmf compare against the same spike values. These need a re-run with a minimum spike count, or per-neuron spike FSIs printed with their spike counts.
2. **fig3f (reproduced).** It still rests on the cluster test plus D8 (a), and matches in 1 of 12 combinations, with groups of 9 and 26 rather than 20 and 20.
3. **fig1fgh.** It needs the `assumed` flag and the pooled-s.d. deviation.
4. **README.** It should list fig4b and say that BF and band claims use the cluster-test subfields.
