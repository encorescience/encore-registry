**Verifier report, round 2: Belal et al. 2026 on DANDI:001832 (0.260611.2102)**

The claims file has 44 claims and the attempt record has 44 outcomes: 30 reproduced, 1 partially reproduced, 3 not reproduced and 10 blocked (2 `data_missing`, 8 `too_large`). The headers of both notebooks and the README give the same counts. Main notebook cells are "M" and simulation notebook cells are "S".

### 1. Outcomes

I agree with all 26 electrophysiology outcomes, the 2 imaging outcomes, the 3 RNAscope outcomes and the 2 `data_missing` blocks. My round-1 reasons still hold, and the new printouts in M15, M17 and M112 do not change any of them. Two have caveats:

- **disc-fast-slow-decay-order-of-magnitude** (partially reproduced, M33): I agree this is what the port gives. But the dSPN part that passes (8.0 and 11.4) depends on the port's dSPN fast decays, and those differ from the paper's (17.75 against 6.69 ms; 4 of 10 within 10%, M17). With the paper's own fits all four ratios are out of range (M17). The record says this, so the outcome is not evidence for the claim.
- **fig7c-ach-release-elevated-mcipark** (reproduced, M108): I agree with caveats. The model is still lmer in place of rlmer. The per-ROI peaks also match the paper's Figure 7 table in only 7 of 30 and 8 of 26 ROIs (M112), so the port's dF/F differs from the paper's. The port's p is 0.018; the paper's is 0.046; the slice means give 0.15.

The simulation outcomes:

| Claim | Agree? | Why |
|---|---|---|
| figs1-model-rheobase | yes | S14: iSPN brackets 117 to 140 pA, dSPN 141 to 170 pA, both inside tolerance; at 140 pA the iSPN fires and the dSPN does not. |
| fig4cd-fast-gaba-augments-subthreshold (assumed) | yes, with a caveat | S8: P2/P1 falls to 0.971 at Δt −10 ms; P3/P1 never falls below 1 (lowest 0.999996); no dendritic peak above −43.26 mV. The assumption is stated, but it is contestable: the Figure 4d legend plots the "resultant PSP amplitude … normalized to control", which reads as P3/P1, and under P3/P1 the attenuation part fails. Only 7 of the 214 Δt were run. |
| figs2-m1-lowers-spike-threshold (assumed) | yes, under the claims file's criterion | S11: the fast thresholds are 12 and 10 under the −40 mV rule, and slow GABA gives no spike at N = 11 or 9. The −40 mV rule is stated and reasonable. But see §3: the claims file may misread "threshold". |
| fig4cd-m1-enhances-fast-gaba-window, fig5d, fig5ef, figs4, figs4ef, fig6 (`too_large`) | yes | S17: 5 to 19 h on the paper's grids. The coarse grids (10 ms) cannot meet tolerances of 6 to 8 ms, so the block is reasonable. |
| fig4ef-slow-gaba-broad-window (`too_large`) | yes | Its own 30 ms grid would take 35 min (S17), but the claim's ratio part needs the fast window, which is blocked. |
| figs3-gaba-synapse-threshold (`too_large`) | **no** | S17 estimates 40 runs and **0.8 h** with three workers. The reason given is "over what was left of the notebook budget", which is a scheduling choice, not too large. It should be run. |

Assumptions (`assumed: true`): fig11 reading (a) and the figs2 spike rule are stated and reasonable. The fig4cd P2/P1 reading is stated but contestable, as in the table.

### 2. Sentences the outputs do not support

- **Attempt-record notes for the `too_large` blocks**: the run-time estimates do not match S17. They look carried over from an earlier run.

  | Claim | Notes (full grid; coarse grid) | S17 (full grid; coarse grid) |
  |---|---|---|
  | fig4cd-m1 | "6.8 h"; "about 40 min" | 6.3 h; 36.9 min |
  | fig4ef | "5.5 h"; "about 38 min" | 5.1 h; 35.2 min |
  | fig5d | "9.3 h"; "about 63 min" | 8.6 h; 58.4 min |
  | figs3 | "0.9 h" | 0.8 h |
  | fig5ef | "14.5 h"; "about 73 min" | 13.5 h; 67.8 min |
  | figs4 | "20.7 h"; "about 2 h" | 10.1 h; 58.8 min |
  | figs4ef | "14.1 h"; "about 1.6 h" | 6.8 h; 46.5 min |
  | fig6 | "38.8 h"; "about 3.8 h" | 18.9 h; 109.9 min |

  The dSPN estimates in the notes are about twice the printed ones.
- **The same notes**: "one iSPN run … takes about 200 s" is not printed anywhere. S5 gives 0.381 s per simulated ms, which is about 230 to 316 s for a 600 to 830 ms run. "NEURON threading does not help" is not shown either; S3 prints only "Threads active: 1".
- **README**: "the other eight need hundreds of runs of about 200 s each". figs3 needs 40 runs (S17), and the run time is as in the previous point. Also, "It ran in 56 minutes" is not printed in M; M11 gives 2335 s for the fits only.
- **S0**: "about a quarter of a second of CPU per simulated millisecond". S5 gives 0.381 (0.283 to 0.477).
- **S12**: "the two statements of the paper cannot both hold for this simulation". **S18**: "they cannot give both no spike (Figure 4) and a threshold of 11 (Figure S2)". The numbers support this only under the claims file's definition of threshold (see §3). Under the other reading the paper is consistent with S11.
- **Deviations, all three simulation outcomes**: "PyPI has no Python 3.13 wheel of 8.2.6" is true, but S1 prints that 8.2.7 has a cp313 wheel. The choice of 9.0.1 over 8.2.7 is not explained, and it matters because the figs2 result is one synapse from the expected value.
- **fig9g notes**: "the code's table gives 0.052 for iSPN fast too" is not printed in M74.
- All other "**Result:**" sentences (M22 to M127, S9 and S15), the M134 and S18 summaries, and the remaining notes match the printed outputs. That includes the 33 seed-variable cells (M13), the 7/30 and 8/26 ROI matches (M112), and the frame values around the stimulus (M112).
- **My round-1 reasons**: the record states them faithfully in my words. Cell prefixes are dropped, and some B6 and B2 points are merged into the claim rows. Nothing is misrepresented.

### 3. Round-1 points

Resolved:
- B4: claim counts corrected and simulation block reasons fixed; 3 simulation claims run.
- B7: frame-rate finding added (finding 5).
- C, Figure 2 per-cell fits: now printed in M17.
- C, Figure 7 per-ROI table and frames around the stimulus: now printed in M112.

Unresolved and acknowledged:
- B1 (port's fast decays differ from the paper's).
- B2 (rlmer not run; the reason given is now the locked Python environment).
- B3 (`lmm_reml` optimizer). B3 is unlikely to flip an outcome.

Remaining points that bear on a conclusion:
1. **disc-fast-slow-decay-order-of-magnitude**: the outcome rests on fits known to differ from the paper's (B1).
2. **fig7c**: rlmer not run (B2), and the per-ROI dF/F matches the paper's in only 15 of 56 ROIs (M112). The bootstrap p is 0.018 against the paper's 0.046, so the robust fit and the paper's dF/F could matter.
3. **figs2, possible misreading by the claims file (reported, not corrected)**: the claims file takes "threshold N = 11" to be the smallest N that spikes. Results (Figure 4) say 11 synapses gave no dendritic spike at any interval in control, and S11 shows that 11 at +10 ms is the same simulation. So the paper's "threshold" more likely means the last N before the jump. The model fits that reading exactly for fast GABA: 11 to 12 in control and 9 to 10 with M1, a shift of two (S11). Slow GABA was not run at N = 12 or 10, so that reading is untested there. Finding 10 (paper_inconsistency) depends on the same reading.
4. **fig4cd**: the P2/P1 against P3/P1 reading (§1), and 7 of 214 Δt.
5. **figs3**: blocked although S17 estimates 0.8 h.
6. **fig7b**: the frame before the stimulus is already at 0.171 and 0.224 (M112), so the stimulus-artifact question is still open. It does not affect the decay-within-5-s outcome.

### 4. Critical findings

The record has 10 findings. None is rated `critical`: one is `major` (finding 1, TH and cylinder data missing), five are `minor` (findings 2 to 6), and four carry no severity (findings 7 to 10, about the paper or the code). Nothing in the outputs shows data that are wrong without any sign in the files. M7 finds no identical traces in different files, and M5 shows the stimulus clock is consistent. So nothing calls for a `critical` rating.
