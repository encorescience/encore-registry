I've done steps 1 to 6 for millman-2020: both notebooks pass `python tools/entry.py all entries/millman-2020`, the record is `attempts/millman-2020-01.yaml`, and the handover package is built. Nothing is committed. The four Figure 4 claims are blocked because their notebook did not fit in the run's time.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| manifest-sessions (link) | reproduced |
| fig2a-majority-responsive | reproduced |
| fig2b-vip-low-contrast-front-to-back | not reproduced (0.71 counted; partial needs 0.75) |
| fig2c-vip-greatest-bias | not reproduced (Vip has the largest bias, but it points −26° to −43°; the criterion allows 22.5°) |
| fig2s1a-vip-bias-consistent | not reproduced (3 of 6 sessions within 45°) |
| fig2s1b-running-not-direction-selective | reproduced |
| fig2d-vip-suppressed-by-contrast | reproduced, rests on an assumption |
| fig2s2-vip-fluorescence-suppression | reproduced (63 cells) |
| fig2e-vip-low-sst-high | reproduced |
| fig2e-pyramidal-layer-progression | partially reproduced (Rbp4 and Ntsr1 reach 0.70 to 0.86, not 0.90) |
| fig2e-layer4-both-preferences | reproduced |
| fig2c-l23-bias-low-contrast | partially reproduced; changes with the seed (one of five seeds gives reproduced) |
| fig2-sst-weak-selectivity | partially reproduced |
| fig2-pyramidal-selective-tile-directions | partially reproduced |
| fig2-transition-near-20-percent | reproduced |
| fig3-running-increases-activity | reproduced |
| fig3-vip-running-front-to-back | reproduced |
| fig3-sst-running-high-contrast | partially reproduced (weakest direction 0.49 of the peak; criterion needs 0.5) |
| fig3-cux2-low-over-high | reproduced |
| fig3-rorb-comparable-across-contrast | partially reproduced |
| fig3-low-contrast-enhancement-specific | reproduced |
| fig4 (4 claims) | blocked, `too_large` |
| fig5c, fig5e | reproduced |
| fig5d, fig5i | partially reproduced |
| fig5g, fig5jl | partially reproduced, rest on an assumption |

## 2. Dataset, assumptions, questions

**Dataset.** Both published versions hold the same 100 assets, so I pinned the newer one, 0.230223.1216. All 35 VISp sessions in the code's session list are in the dandiset with matching IDs, genotype and depth. Findings:
- **Trial times:** the trial table's times are frame indices labelled as seconds (minor).
- **Re-imaged cells:** cells imaged in an earlier session are not marked anywhere in the files. Without the code's `duplicate_rois.csv`, Vip has 80 cells, not the paper's 63 (major).
- **Labels:** one mouse's genotype says Camk2a-CreERT2 where its donor name says Camk2a-tTA, and session 795892214 is VISp in its file but VISpm in the paper's session list (major).
- **Trial counts:** repeats and blank trials differ from the Methods (minor).

The clock check passed in every session.

**Assumptions:**
- fig2d: the legend's "family-wise" error is taken over the cells of a Cre line.
- Fig 5: the code never computes the E-E stability, so I implemented two readings of the Methods formula. Neither gives the paper's transition near 50: one gives inputs 3 to 5, the other never crosses.
- Fig 5: "above the critical weight" and "bifurcation" are detected with numeric rules I fixed, since the code has none.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- How was the Figure 5g stability computed?
- Which test, and which family for the error correction, is behind Figure 2d?

**Questions to a reader:** none.

## 3. Protocol points
1. Running the Methods' 200,000-shuffle responsiveness test under five seeds was too slow. I used 10,000 shuffles, recorded it as a deviation, and printed the cells near the threshold (41 of 1495).
2. The protocol does not say how to apply the seed rule to a selection that many claims share. I seeded responsiveness from fig2a and evaluated downstream claims under all five selections where that was cheap.
3. `entry.py run` cannot run a single notebook, and any edit (even the README) invalidates the executed copies. That cost one full re-run. A per-notebook option, or leaving the README out of the hash, would help.
4. The protocol does not say how to handle a pinned code input that breaks on current numpy (`np.float`). I added a one-line shim and recorded it.
5. Not reading the attempts of other papers was fine; the protocol and the format example were enough.

## 4. Runtime and failures
The run took 00:10 to 04:07 UTC. The main notebook takes about 21 to 24 min and the SSN notebook about 15 min.

The GLM notebook ran to completion in 49 min in a development run, which left no time to include it in the entry, so it was left out. Its results are not used.

The model's `PV_SST_ratio` sweep was run at input steps of 0.1 instead of the code's 0.01, which would have taken over two hours; this is recorded as a deviation.
