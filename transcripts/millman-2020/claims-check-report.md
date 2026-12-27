I checked the file and it is ready for an attempt. I made fixes to 10 claims plus the header; none changed what a claim says.

**Checker result:** `claims/millman-2020.yaml: 31 claims, 30 quotes, 0 statistical values, 0 problems` (the same before and after my edits).

I read the paper's text and the analysis code at both commits, c7ddda1 (the archived copy) and 2994d41. I did not look at the dataset. Most of what the criteria cite from the code is accurate.

**Changes, by claim:**
- **fig2d-vip-suppressed-by-contrast:** the file chose the direction with the largest 80% response. The code (`test_SbC`) uses the direction with the largest blank-subtracted percentile at 80%. Corrected to match the code.
- **fig4-glm-sparse-weights:** a value of 13.5 ± 3.0 covers 10.5 to 16.5, but the criterion says 10.8 to 16.5 (the paper's 12 to 15, widened by 10%). Set it to 13.65 ± 2.85.
- **fig5c-model-reproduces-tuning:** the file said c7ddda1 holds the same model code. It holds only an earlier version (inputs 0 to 40, no stability analysis or parameter sweeps). I corrected the `where` field and added a note to the header. I also marked the "below the SST peak" reading as the reader's own choice. The SST and CUX2 parts of the statement are now shown but not scored, since the paper gives no measure for them.
- **fig5d-vip-sst-ablation-gain:** the window "within one input step" was 0.1 a.u. in the code, much tighter than the paper's "~10". I widened it to 1 a.u. and marked it as the reader's choice.
- **fig2s2, fig2-sst-weak-selectivity, fig2-pyramidal-selective-tile-directions, fig3-cux2-low-over-high, fig5e:** each used a rule the paper doesn't give without saying so. Each now states that the reader fixed it.

**Open:**
- With no PDF, values shown only inside figures can't be read: the fractions in Figure 2a, 2d and 2e, the p-values on Figure 2e, and the counts in Figure 1, source data 1. No claim takes an expected value from them.
- The GLM fit differs between sources. The Methods describe squared error plus an L1 penalty; the code fits a Poisson likelihood with an L1 penalty. The criterion follows the code, and the two could select different terms.
- Many outcomes depend on thresholds the reader chose for unquantified words like "virtually all", "nearly all", "substantial", "rare" and "comparable". Each criterion says so.

The `checks` entry is appended with `ready: true`. Only `claims/millman-2020.yaml` was modified, and nothing is committed. The clone of the code is in `$TMPDIR`.
