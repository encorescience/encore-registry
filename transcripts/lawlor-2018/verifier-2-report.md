## Verifier report, round 2: Lawlor et al. (2018) on CRCNS pmd-1

The claims file has 21 claims, one of them the author's link claim. The attempt record has 21 outcomes: 17 tested and 4 blocked. Outcomes are taken from reach set (ii), which cell 7 shows is the paper's own 368-reach file, using the Methods widths.

### 1. Outcomes

| Claim | Agree? | Note |
|---|---|---|
| code-reach-set-link: reproduced | Yes | Cell 7: 368/368 reaches, 94/94 units, everything identical. |
| units-after-exclusion: reproduced | Yes | Cell 9: 48 and 38. |
| fig7-single-reach-corrections: reproduced | Yes | Cell 23: 247 of 368 reaches better. Reach 154 shifts +6.3 bins; reach 315 stretches (spread ratio 1.22). |
| fig8-warp-paths: not_reproduced | Yes, as the criterion is written | Cell 25: reach 28 has a diagonal share of 0.033, below 0.067. See point 3 on whether this reflects the paper. |
| fig9-basic-sig-neurons: partially_reproduced | Yes, with a caveat | Cell 16: MM 24 (a) / 25 (b), MT 24. Over seeds MT never exceeds 25, below the 25.2 lower bound. The criterion has no partial clause, so strictly this is not_reproduced. "Partial" is defensible as "effect present at a lower count". |
| tab1-basic-time-warp-median: partially_reproduced | Yes | Cell 19: 0.0060301 and 0.0067330, both outside tolerance and above zero. The criterion's partial clause applies. |
| tab1-shuffle-control: partially_reproduced (seed_sensitive) | Yes | Cell 21: on (ii), MM −0.00862 and never inside over the seeds. On set (i), seed +2000 meets every condition, so flagging seed sensitivity is correct. |
| tab1-comprehensive-time-warp: partially_reproduced | Yes | Cell 34: 0.0033494 and 0.0054887 (both outside, above zero); counts 18 and 23. |
| tab1-spike-history: partially_reproduced | Yes, same caveat as fig9 | Cell 36: three of four values inside; MT count 30 (30–31 over seeds). No partial clause. |
| tab1-directional-tuning: partially_reproduced, `assumed: true` | Yes | Cell 38: model_num 10 gives 0.0102966 (out), 0.0135683 (in), counts 30 and 29 (in). |
| tab1-effect-ordering: reproduced, `assumed: true` | Yes | Cell 40: all three conditions hold with model_num 10 and fail with the claims file's description. |
| prior-selection: reproduced | Yes | Cell 42: reading (b) favours 1:1:1. Reading (a) favours 2:1:1, and there is one fit per prior; both are stated. |
| lambda-insensitivity: not_reproduced | Yes | Cell 44: median 49% and mean 63% of the λ=0.05 value at λ=0.5. |
| figs3-gain: reproduced | Yes | Cells 27 and 32: Monkey T 1.000 / 0.091; pooled 0.098. |
| figs4-speed-threshold: reproduced | Yes | Cell 46: the 6 cm/s median is now 7.7e-4 to 8.5e-4 inside the interval, no longer marginal. |
| figs5-bin-duration: reproduced | Yes | Cell 48: with widths fixed in milliseconds, ratios 0.94–1.49. |
| figs6-convergence: reproduced (changed from partial) | Yes | Cell 29: MM (ii) Methods widths stops at iteration 5 and the training log likelihood never decreases. The claims file's rule on training log likelihood also stops at 5. It is fragile: code widths stop at 4, outside the range, and the first run's 160 ms filter gave a dip. MT (ii) also stops at 5 with a rising training log likelihood, which supports it. |
| figs1 ×3, figs2: blocked (not_runnable) | Yes | `not_runnable` rather than my `data_missing` is correct, because the claims file marks these `data: elsewhere`. |

**Assumptions.** The model_num 10 assumption is stated, in the outcome's deviations and in the findings, and it is reasonable. Cell 14 now prints the code:
- model 10 uses `cov_num_in = [8]` (speed only);
- model 11 uses `[4 5 6 7 8]`;
- main.m:6 labels model 10 "comprehensive without directional tuning".

The record states plainly that the effect so measured includes the loss of velocity and acceleration.

### 2. Sentences the numbers do not support

**Attempt record, every outcome's deviations:** "8 of 35652 fits warned of slow convergence". Cell 50 prints `{'fits': 35652, 'warned': 9}`.

**README:**
- "It takes about twenty-five minutes": cell 50 prints 29.5 min.
- "fits about 37,000 GLMs": cell 50 prints 35,652.

**README and Summary (cell 51):** "rebuilds the processed file exactly" / "are rebuilt exactly from the raw file". Cell 48 shows identical spike counts but kinematics that differ by up to 4.2e-6. The record's figs5 note states this correctly.

**Attempt record, shuffle notes, and cell 22:** "Under significance reading (b) 27 to 37 neurons count as significant on reach set (ii)". This holds for the claim's seed only. Over the seeds the code grouping gives MT 26 (cell 21). This is minor.

**Round-1 reasons.** Every other "**Result:**", Summary and notes sentence matches its cell output. The record's `verifications.results` restate my round-1 reasons faithfully, close to verbatim, with my problem numbers attached to the right claims.

### 3. Round-1 points

**Resolved:**
- **Problem 1, verification part.** Cell 14 shows that model_num 10 drops velocity and acceleration.
- **Problem 3.** Medians are now printed to 7 digits. After the width fix none is marginal: basic MM is 3.1e-4 outside, comprehensive MT 3.2e-4 outside, figs4 7.7e-4 inside. The MT comprehensive count still straddles 22 over the seeds (21–23), but the MM count (18–19) fails anyway.
- **Problem 5.** Methods widths are now exact in milliseconds at every bin width.
- **Problem 6.** The 150 ms width is now exact. The full-support reading was not run, which is acceptable.
- **Problem 7.** Training log likelihood is printed, and both rules stop at 5.
- **Problem 8.** A direct minimisation of the objective matches glum to 8 digits on three neurons (cell 13).
- **Problems 9 and 10.** Resolved.
- **Section C.** Everything I asked for is done, except the per-neuron Fig. 9 comparison. The reason given, that the paper publishes those values only as plotted points, is acceptable.

**Remaining points that bear on a conclusion:**
1. **The untuned model (claims-file contradiction).** tab1-directional-tuning and tab1-effect-ordering rest on model_num 10. Under the claims file's own description the tuning effect is 0.0012 / 0.0019 and the ordering fails. This is correctly referred to a reader.
2. **fig8 proxy.** Cell 25 contradicts my round-1 visual reading. Reach 28 is the 10th closest of 368 reaches to the diagonal (mean |τ−t| 1.56 bins; median over reaches 3.12). I withdraw "not relatively diagonal". The not_reproduced outcome therefore comes from the claims file's diagonal-step-share test, not from the paper's description, which the data appear to support. The two other tests discriminate little: every reach passes the stretch test and 0.40 pass the shift test. This is correctly referred to a reader.
3. **No partial clause.** fig9 and tab1-spike-history are recorded as partially_reproduced although their criteria define no partial outcome.
4. **figs6 is fragile.** The outcome depends on the width reading (code widths stop at 4) and flipped between runs.
5. **Mixed match across readings.** tab1-directional-tuning is fully within tolerance under the code-widths variant with reading (b) (cell 38). tab1-shuffle-control is fully within tolerance on set (i) at seed +2000. Neither changes the main-reading outcome.

### 4. Critical findings

No finding in the attempt record's `findings` is rated `critical`. Three are rated `minor`:
- finding 2, the duplicate units;
- finding 3, `reach_st`;
- finding 4, the undocumented raw fields.

The four `code_mismatch` and `methods_unavailable` findings are about the paper and carry no severity.

Finding 2 comes closest to "a spike train that holds another unit's spikes", and I agree with `minor`. The deposit ships `processing/remove_duplicate_neurons.m`, and the paper's Methods describe the crosstalk exclusion, so the files do show it. Cells 9–10 support the statement. The finding leaves out the most extreme pair, MT_S1 units 38 and 39 (r 0.43): unit 39's 2687 spikes fall in 2604 bins shared with unit 38.
