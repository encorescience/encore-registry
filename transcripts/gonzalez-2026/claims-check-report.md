The claims file for `gonzalez-2026` is fit for an attempt. I set `ready: true` in the new check entry; nothing is committed or pushed.

**Checker:** at the start it gave `37 claims, 37 quotes, 22 statistical values, 0 problems`. After my edits it gives `claims/gonzalez-2026.yaml: 39 claims, 39 quotes, 21 statistical values, 0 problems`.

I compared the file's code citations with the paper's repository (pCCA-Hippocampus, commit ff57929) and the package it installs (partial_CCA 0.1.0). They match: bin width, smoothing kernel, speed cut, which region is conditioned on, the RSC cell rule, ridge, surrogate test, angle computation and the weight-magnitude formula.

**Changes, by claim:**
- **fig1f-gini-decrease:** the sample size said 12 novel-maze sessions, but the Results say only "Neuropixels 2.0 recordings". It now says the number is not given, with the two-maze sessions added as a variant.
- **ed5c-hippocampus-rotates-more:** added the CA3 against CA1 test, which the legend lists.
- **ed6-cca-same-rotation:** the panel does not show the within-subspace angle that part (1) compared against. "Comparable" is now named as open, with two readings.
- **fig1i-rnn-rotation:** the rotation measure and the Pearson coefficient were presented as the paper's. Neither the paper nor the code defines them, so they are now marked as an assumption and a standard choice.
- **fig2c-weights-across-mazes:** removed the p < 0.05 entry. The paper prints only R = 0.46 for this panel.
- **fig2d-cross-maze-generalization:** the criterion required only two of the three region pairs, with no basis in the paper. It now requires all three, with partial reproduction when some hold.
- **ed9-weights-not-spatial:** which sessions to use is now open. The legend title names the two-maze experiments; the file had fixed novel-maze sessions.
- **ed11a-first-dimension-variance:** added the reading "all other dimensions" from the legend's "remaining subspaces".
- **fig4c-members-preserve-manifold:** the alignment score is now named as a standard choice. Alignment must hold for both subspaces, as Extended Data Fig. 20c reports.
- **ed14c-subsampled-members:** added the temporal structure index, since the statement says "spatiotemporal". The quartiles are named as a standard choice.
- **fig4e-peer-prediction:** how position enters the regression is now open, with two readings.
- **fig5b-pre-sleep-near-zero:** the statement used t(9) where the paper prints S(9). It also called the values not different from zero while listing P = 0.001. It now uses the paper's notation and states the inconsistency.
- **fig5d-replay-and-subspace-correlation:** the CA1-RSC pair could pass on either test while CA1-CA3 needed both, with no basis in the paper. Both tests are now required for both pairs.
- **fig5e-population-ccg:** added "all pairs pooled" as a reading, since the panel pools pairs across sessions and names no test.
- **ed3b-weights-across-bins:** the smoothing at the 8 and 40 ms bins is now named as open.
- **fig3d-visual-deep:** the Extended Data Fig. 13 title says deep CA1 cells favour hippocampal but not visual subspaces, so the same test on the CA1-V1 subspace is now reported.
- **New claims:** `ed12-subsampled-weights` (Extended Data Fig. 12) and `ed8c-two-maze-remapping` (Extended Data Fig. 8b,c). Both are findings stated in the Results that had no claim.

**Still open (recorded in the check entry):**
- Several claims record p < 0.05 where the paper says only "significant". I kept these as the bound its stated threshold implies.
- Two claims rest on thresholds the paper does not give, recorded as assumptions: a 10% change in information for `ed8de-rates-and-information-stable`, and a median correlation of 0.5 for `ed8c-two-maze-remapping`.
- `ed10d-odor-specificity` uses an index that neither the paper nor the code defines. The author may block it as methods underspecified.
- Figure 1g's "13 sessions from 6 mice" does not match the 15 sessions the paper describes, and no rule explains the difference.
