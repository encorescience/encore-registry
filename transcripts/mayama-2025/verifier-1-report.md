**A. Outcomes** (25 claims in the claims file)

| Claim | My outcome | Reason |
|---|---|---|
| sourcedata-link | reproduced | Under reading (b) of M2, all 27 pairs are one to one, with experiment number equal to Source Data number. IQR and Bayesian surprise (BS) agree within 1% in 100/100 sessions for all 27; the largest relative error is 3e-5 (cell 22). Under reading (a) only 4/27 agree, so the paper's numbers used the code's rule (b). |
| fig2b-psth-peak | reproduced | The late maxima of (1,0) and (0,1) are at 96 and 112 ms, inside 90–220 ms, under every reading, and each is above the 10–100 ms minimum. The all-electrode curve matches the Source Data curve (r = 1.0, cell 24). |
| preferring-electrode-counts | reproduced | Reading (b), with the electrode-table denominator: 352.0 / 353.1 / 287.7, the same as the paper. That denominator gives the sum of about 993 that the criterion names (cell 26). With units alone, non-preferring is 255.7, outside tolerance. Under reading (a) all three counts fail (470.7 / 489.9 / 0.3). |
| fig2c-kld-increase | reproduced | n = 7,613 electrodes, the same as the paper. Median change +0.0605; Wilcoxon p = 2.66e-144 (paper 2.7e-144). The mean-change curve equals Source Data Fig2c (cell 28). |
| fig2d-s1-selective-growth | reproduced | The s(1) = 1 change is larger in 22 of 27 experiments. p = 0.00125 under (a) and 0.00247 under (b) (paper 2.5e-3). The session-100 means under (b) equal Source Data (cell 30). |
| fig3bcd-vfe-down-bs-acc-up | reproduced | Under both readings, variational free energy (VFE) falls (p = 0.0014 under b), BS rises (p = 6.0e-4) and accuracy rises (p = 1.5e-8). These are the paper's p-values, and accuracy rises more than BS (93.7 against 29.5) (cell 32). |
| fig3e-source-specific-surprise | reproduced (reading b) | Reading (b): k = 1,712 (p = 1.6e-44) and k = 1,487 (p = 1.5e-7), exactly the paper's values, against a chance level of 0.5 as the paper states. Reading (a), which the claims file names as main: the (0,1) test gives p = 0.63, so the result depends on the unpublished filter (cell 34). |
| fig3fg-iqr-tracks-surprise | reproduced | Reading (b): pooled ρ 0.777 [0.679, 0.848], p = 4.4e-22, Q = 626.8, I² = 95.9, τ² = 0.298, all the paper's values. Reading (a): 0.766, also inside the CI (cell 36). |
| fig4b-phi-final-increase | blocked (too_large) | Needs the pairwise PhiR matrices and the HPC.m hierarchical min-cut search, the complexes step, for 18,900 graphs of up to 972 vertices. Timed at about 14 h for PhiR alone, and about 3.6 h per graph for HPC by extrapolation (cell 38). The archive holds only the raw spikes, so the data is present; only the compute blocks it. |
| figs4-phi-hill-shaped | blocked (too_large) | Same as fig4b. |
| fig4c-hill-at-each-tau | blocked (too_large) | Same as fig4b. |
| fig4d-main-complex-size-hill | blocked (too_large) | Same as fig4b. |
| fig4ef-phi-scales-with-size | blocked (too_large) | Same as fig4b. |
| fig4gh-iqr-tracks-coreness | blocked (too_large) | Same as fig4b. |
| fig4i-iqr-inside-main-complex | blocked (too_large) | Same as fig4b. |
| fig5ab-phi-vfe-weak-positive | blocked (too_large) | Same as fig4b. |
| fig5cd-phi-bayesian-surprise | blocked (too_large) | Same as fig4b. |
| fig5ef-phi-accuracy-weak-positive | blocked (too_large) | Same as fig4b. |
| fig5-surprise-strongest | blocked (too_large) | Depends on fig5ab, fig5cd and fig5ef. |
| tables1-regressions | blocked (too_large) | Same as fig4b. |
| figs2-surprise-coefficients-positive | blocked (too_large) | Same as fig4b. |
| figs3-accuracy-coefficients-weaker | blocked (too_large) | Same as fig4b. |
| fig5gh-coreness-contrast-tracks-surprise-contrast | blocked (too_large) | Same as fig4b. |
| theory-shared-critical-mode | reproduced (numerical check of the derivation, no data) | Cell 41: the mode sums for χ, B, C and Φ_atom match the direct forms to about 1e-12. As λ* → 0.998, (1−λ*)B → A*/2 (5.80e-5 against 5.72e-5), (1−λ*)Φ → 0.255 (limit 0.25), and B/(2A*Φ) → 0.993. This agrees with Supplementary Note pp. 40–41. |
| theory-hill-shaped-eigenvalue | reproduced (numerical check, no data) | Cell 43: λ rises up to J = 1 (λ max 0.9992) and falls at every step on the ordered branch. The analytic dλ/dJ agrees with finite differences to 2e-4. |

**B. Problems**

1. [does not affect a conclusion] The claims file M2 calls reading (a), the Methods 5.3 rule, the "main" reading. Under (a), preferring-electrode-counts fails and fig3e's (0,1) test is not significant (p = 0.63). The link claim shows the paper's numbers come from the code's unreported filter (b), so this is a place where Methods 5.3 misdescribes the analysis. Cells 26 and 34 print both readings, but the notebook should say this outright.
2. [does not affect a conclusion] The claims file (preferring-electrode-counts) calls about 993 "the number recorded". The paper says at most 992 recording channels, excluding the 32 stimulation electrodes (lines 182 and 887 of the text). The dandiset's recorded units average 960.9. The paper's 287.7 is matched only by counting the 32 stimulation electrodes as non-preferring or inactive (cell 26). This is a misreading in the claims file; I report it rather than correct it. The outcome holds under the denominator the criterion names.
3. [does not affect a conclusion] The cell 38 timing of the blocked claims rests on extrapolation:
   - one igraph min cut on one graph (EXP4, session 1, τ = 64);
   - the assumption that each HPC cut splits off one vertex;
   - an unsupported "one hour per notebook" limit (cell 39).

   HPC itself is not implemented anywhere. Even a 100× faster min cut leaves hundreds of hours, so the blocked outcome stands.
4. [does not affect a conclusion] Open detail C (negative PhiR) was checked on one graph only (cell 38: 0 negative PhiR at all 7 scales). My synthetic tests also gave PhiR ≥ 0 to rounding. Reading (b) of C was not run, but this matters only if the blocked claims are run.
5. [does not affect a conclusion] The paper's SDs are population SDs (ddof = 0): 366.1/359.3 ≈ √(27/26), and the same for DIV 7.09/6.96. The notebook uses ddof = 1 and does not say so. No criterion uses the SDs.
6. [does not affect a conclusion] The theory-shared-critical-mode check (cell 41) takes B = ½ δhᵀχδh as given. It does not test the second-order KL expansion that the criterion lists, so it checks the mode algebra and the limits, not the full derivation.
7. [does not affect a conclusion] Smaller points:
   - Cell 9 checks the age (P0D) of only 3 experiments.
   - `read_session` has a dangling comment ("spikes 0 to 10 ms…") with no field behind it.
   - Cell 24's `late_max` does not print the "late maximum above minimum" condition as a boolean; the printed values satisfy it.

Helper checks I ran on synthetic data, all passing:
- `phi_r_matrix` against `phi_r_pair_loop`: largest difference 3e-18 over 132 pairs × 7 scales, including a silent electrode.
- `meta_rho` against an independent DerSimonian–Laird implementation: identical.
- `preferring` (a) and (b) and `kld` exclusions: behave as M2 and the fig2c criterion say.

I queried the archive myself: 2,700 assets, all `sub-*/sub-*_ses-*_ecephys.nwb`, 39.9 GB, with no derivative files. The 15 blocked claims are therefore computable in principle from the deposited spikes; only the compute stands in the way.

**C. What I could not check**

- Whether HPC's cost really scales as the cell 38 extrapolation assumes. Running HPC (or an equivalent) end to end on the smallest experiments (EXP26, n = 30; EXP9, n = 81; EXP16, n = 108) for all 100 sessions would have settled this. Comparing their per-experiment values with Source Data sheets Fig5d, Fig4f and FigS4 would also have let part of the Φ pipeline be verified.
- The real runtime limit behind "one hour per notebook". The notebook should state its source.
- The share of negative PhiR across experiments and τ. A per-experiment table of negative-PhiR fractions over a sample of sessions would answer it.
- The exact Ising KL divergence against its second-order form near λ = 1. This would need a small-N enumeration in cell 41.
