The claims file is ready for an attempt: I corrected it against the paper and set `ready: true`.

**Checker:** `62 claims, 62 quotes, 37 statistical values, 1 problems`. The one problem is the p-value in `fig1e-ccpa-initial-integral`. The paper prints "p = 00095", and T = 4.62 with df = 10 gives 0.00095, so I kept the value.

I also recomputed all 24 t-test p-values from the printed T and df. All agree as two-sided except `fig1b-adenosine-peak`, which is one-sided, as the file already said.

**Changes, by claim**
- **Header:** it now lists all the results that have no figure panel; it had said there were only two. It also names the exact two-sided Mann-Whitney test, which matches the printed p-value for Figure 3E.
- **`fig1a-gc-epsp-latency`:** the statement now includes "inward currents under voltage clamp", as in the paper.
- **`fig2c-ccpa-mc-no-change`, `fig2e-ccpa-mtc-no-change`:** the tests named in the legends are added as second readings. The paired test stays preferred.
- **`fig2c-apv-mc-reduces`, `fig2e-apv-mtc-reduces`:** the comparison tested was given as if the paper stated it, but the legends do not say. It is now marked as a reading, with control against CCPA + APV as the alternative.
- **`fig3e-landd-ppr`, `fig4-adenosine-amplitude-ns`:** tolerances now use the paper's SEMs (0.123 to 0.065, and 0.12 to 0.09 for the control mean).
- **`fig4d-ccpa-spontaneous-rate`:** it now notes that the Results say "∼50%" where the legend says 43%.
- **`fig5e-glomerular-probability`, `fig6d-axon-length`:** I added the missing legend citation to the first and "within the GCL" to the second.
- **`fig8b-gabazine-block`:** I removed an invented 5% threshold. "Abolishes" now means no IPSC detected, with a partial outcome if some remain.
- **`fig8c-glutamate-block`:** the one-half cutoff is now labelled as the file's own choice.

**Coverage:** each main finding has a claim, and no claim comes from outside this paper.

**Still open (recorded under `checks`)**
- **Figure 6D:** the text does not say which comparison has U = 52 and which has U = 21, or how many tufted cells there were.
- **Figures 7C and 7G:** the legends print paired t tests between different cells, and 7G does not name the two cell types compared.
- **Figure 8H:** the legend gives a 4 to 24 ms window, but the Results give 24 to 200 ms.
- **Methods the paper leaves out:** event detection settings, which sweeps were averaged, the baseline period and what counts as a success. Outcomes that depend on these rest on assumptions.
- **Cutoffs chosen in the file:** a few criteria use cutoffs the paper does not give, and they are labelled as such.
- **Figures not seen:** no PDF was supplied, so values shown only in figures were not checked.

Only `claims/pressler-2025.yaml` was changed, and nothing was committed.
