## A. Outcomes

The claims file has 44 claims. The notebook tests 29 and blocks 15. My outcomes are 16 reproduced, 2 partially reproduced, 11 not reproduced and 15 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| `cohort` | reproduced | All six counts are exact (cell 18). I recomputed the ages from `participants.tsv`: 22.842 and 22.896, both within 0.1. Age p = 0.95. |
| `tables1-cognition-lower` | reproduced | Under Welch, all ten scores are lower (IQ p = 0.0449) and vocabulary has p = 0.84. The four means are within tolerance. The pooled reading fails on IQ (p = 0.056), but one reading is enough. |
| `tables2-symptoms-not-different` | reproduced | The smallest p is 0.055 when the two people without scales count as 0, which gives exactly the paper's presence/absence counts. Leaving them out gives hallucinations p = 0.040, so this rests on the missing-data rule. |
| `tables2-gas-higher-medicated` | reproduced | 51.1 against 43.5, t(72) = 2.48, p = 0.015. |
| `tables3-array-no-effect` | reproduced | Array p = 0.476; 0.40 to 0.86 in the other readings. |
| `tables3-alpha-power-group` | reproduced | Group F = 4.42, p = 0.037; p < 0.05 in every reading. FEP is lower. |
| `figs1-nbs-lower-connectivity` | partially_reproduced | There is a single network with p = 0.044, but it has 75 edges and 44 nodes against 1694 and 68. It is fragile: the plain-mean reading gives p = 0.052. |
| `fig2-static-strength-lower` | not_reproduced | The direction is right, but p = 0.087 (0.077 to 0.108 over readings). |
| `fig2-static-clustering-lower` | not_reproduced | p = 0.083 (0.076 to 0.106 over readings). |
| `fig2-static-edgeni-lower` | reproduced | p = 0.0015. The test is circular: 100% of the 92 shuffles that leave any edge are also significant (cell 38). This is not independent evidence. |
| `static-cpl-no-difference` | reproduced | p = 0.093. The effect (t = +1.65) is as large as for strength (t = −1.73), so this is weak evidence of absence. |
| `figs11-five-states` | reproduced | k = 5 is the maximum in 5 of 8 combinations, and one suffices. The four subsampled seeds give 3, 4, 5 or 6, so the selection is unstable. |
| `fig3-bns-topography` | not_reproduced | No state is led by DMN in any reading or seed. In the main reading one state is led by VIS, three by MOT and one by AUD. "Partially" needs both kinds of state. |
| `fig4-cpl-cv-bns1-lower` | blocked (methods_underspecified) | No BNS 1 can be identified. |
| `dynamic-no-other-group-difference` | reproduced | Nothing is significant in the main reading or any seed. One reading has one marginal hit (`window_spectrum`, duration, p = 0.047). See B1. |
| `static-no-correlation-whole-group` | reproduced | The largest \|r\| is 0.29 in the main reading and 0.31 in any. |
| `fig5a-occurrence-bns1-social-cognition` | blocked (methods_underspecified) | No BNS 1 can be identified. |
| `fig5b-total-ev-pftd` | not_reproduced | r = −0.29, p = 0.072. The windows-deleted reading alone (r = −0.33, p = 0.043) would give "partially". |
| `dynamic-no-other-correlation-whole-group` | reproduced | No correlation counts in any reading or seed; the largest \|r\| is 0.49. See B1. |
| `static-no-subgroup-difference` | reproduced | The smallest p is 0.117. The closest NBS network has p = 0.057. |
| `fig6-medicated-total-ev-lower` | not_reproduced | The direction is right, but p = 0.085. No reading reaches 0.05. |
| `fig6-medicated-cpl-cv-bns2-lower` | blocked (methods_underspecified) | Numbered state; see B3. |
| `fig6-unmedicated-cpl-cv-bns1-lower` | blocked (methods_underspecified) | Numbered state. |
| `unmedicated-lacks-medicated-differences` | blocked (methods_underspecified) | One half does not need a state number; see B4. |
| `dynamic-medicated-unmedicated-no-difference` | not_reproduced | CV of GCP in state 3 has p = 0.015, and every seed has such a hit. Two readings (`iclabel_flags`, `window_spectrum`) have none, so the outcome depends on the reading. |
| `static-no-cognition-correlation-subgroups` | reproduced | The largest \|r\| is 0.31 over all readings. |
| `fig7a-coverage-bns2-social-cognition` | blocked (methods_underspecified) | Numbered state. |
| `fig7b-occurrence-bns5-social-cognition` | blocked (methods_underspecified) | Numbered state. |
| `figs3-gcp-ev-cognition` | blocked (methods_underspecified) | Numbered states. |
| `figs4-static-pftd-medicated` | not_reproduced | r = −0.30, −0.30 and +0.31, p about 0.10. 0 of 3 in every reading. |
| `figs4-static-bizb-unmedicated` | not_reproduced | r = −0.47, −0.47 and +0.46, p = 0.050 to 0.057. None passes \|r\| > 0.5. A near miss: see B5. |
| `figs5-gcp-bizb-unmedicated` | blocked (methods_underspecified) | Numbered states; see B4. |
| `figs6-graph-bizb-unmedicated` | blocked (methods_underspecified) | Numbered states. |
| `figs5-gcp-cv-bns5-hallucinations` | blocked (methods_underspecified) | Numbered state. |
| `figs5-total-ev-pftd-medicated` | not_reproduced | r = −0.33, p = 0.085. |
| `figs7-static-ana-unmedicated` | reproduced | r = −0.64, −0.64 and +0.65, p about 0.001. 3 of 3 in every reading. |
| `figs7-static-ava-unmedicated` | reproduced | r = −0.68, −0.67 and +0.66, p ≤ 0.001. 3 of 3 in every reading. |
| `figs8-gcp-ana-unmedicated` | partially_reproduced | 5 of 6 in the main reading, 3 to 5 in most others. It is 1 of 6 in `window_spectrum`, where GCP reverses sign, and in `centred_windows`. |
| `figs9-gcp-ava-unmedicated` | not_reproduced | 2 of 6 in the main reading, where 3 are needed. Only `iclabel_flags` reaches 3. Total explained variance itself holds (r = −0.65). |
| `figs10-graph-ava-unmedicated` | blocked (methods_underspecified) | Numbered states; see B4. |
| `fig8a-graph-bns5-alogia` | blocked (methods_underspecified) | Numbered state. |
| `fig8b-graph-bns5-attention` | blocked (methods_underspecified) | Numbered state. |
| `fig8b-temporal-bns4-attention` | blocked (methods_underspecified) | Numbered state. |
| `figs2-pca-dimensionality` | not_reproduced | 0 of 3 values are within tolerance in every combination. The main z-scored readings give 78 to 83%, 89 to 93% and a ratio of 4.3 to 5.2. |

**Archive check for the blocked claims.** Both 1.0.1 snapshots hold raw EEG, sidecars and phenotype tables. They hold no derivatives, state maps or electrode positions, so nothing there can supply the paper's state numbering. The block comes from the state matching, not from missing data.

## B. Problems

1. **[affects a conclusion]** `states.state_metrics`, cells 57, 63, 65, 74, 81: reading O7(b), explained variance averaged over a state's windows, is computed as `EV_mean` but never tested or printed.
   - The per-state Pearson form (`EV_centred`) is also never used. Appendix 3 writes "Corr" and "average", so both are readings the paper allows.
   - The absence claims `dynamic-no-other-group-difference` and `dynamic-no-other-correlation-whole-group` are therefore not shown under every reading. A hit would flip them.
   - The PCA is affected in principle, but it is far from tolerance.

2. **[does not affect a conclusion]** Cells 57, 77, 79: the main explained variance uses uncentred similarity, not the Pearson correlation in the paper's formula.
   - The reason is given only in a docstring. It was chosen after seeing that the Pearson total is 0.02 against 0.78 uncentred.
   - The argument from the residual ranges in Figures S3 and S8 is reasonable, but it should be stated as an assumption in the notebook.
   - Cells 67, 70 and 72 show both forms. Cells 77 and 79 show only the uncentred total, and the group scans omit the Pearson total. At worst `figs8` falls from 5 to 4 of 6 and stays partial.

3. **[affects a conclusion, if an approximate match is accepted]** Cells 61, 82, 83: "No state found here fits the descriptions" is slightly too strong.
   - State 1 is VIS-prevalent with laterality −0.007, which is how the paper describes BNS 2. States 4 and 5 are the left- and right-leaning pair (+0.028 and −0.032), but MOT leads both.
   - The criterion asks for every assignment the descriptions allow, and this one is not discussed.
   - With state 1 as BNS 2, cell 83 gives failures for `fig6-medicated-cpl-cv-bns2-lower` (t = −0.68, p = 0.93) and `fig7a` (r = −0.23, p = 0.72). I keep them blocked because the criterion's own matching rule needs three VIS states and two DMN states.

4. **[does not affect a conclusion]** Cells 82 to 84: parts of the blocked claims can be settled without a numbering.
   - The total explained variance half of `unmedicated-lacks-medicated-differences` holds (p = 0.31, cell 67). CV of CPL differs in no state either, so the claim would hold under any numbering in the main reading.
   - `figs5-gcp-bizb` meets its criterion in 5 of 5 states in the main reading, but only 0 to 5 in the others.
   - `figs10` would be at least partial under any numbering: 5, 5 and 4 of 5 states.
   - `fig4`, `fig5a`, `figs5-gcp-cv-bns5`, `fig8a` and both `fig8b` claims meet their criterion in no state in any reading.

5. **[does not affect a conclusion]** Cell 51: the paper prints r = −0.5 to one digit, and −0.47 rounds to that. In the windows-deleted reading all three p are below 0.05, with \|r\| of 0.48 to 0.49. "Not reproduced" follows the strict criterion, but the effect is close to the paper's and this should be said.

6. **[does not affect a conclusion]** `states.kmeans`, `states.backfit`, `centred_windows` in cell 57: the k-means ignores polarity, so the sign of a centred centroid is arbitrary. My synthetic test returned both signs across seeds.
   - The backfit then uses signed correlation, and cell 61 ranks networks by signed strength. "3 VIS states" in that variant may therefore mean strongest or weakest.
   - Its laterality is undefined (nan). This variant should not be used as evidence on topography. Raw and GCP-normalised inputs are non-negative and unaffected.

7. **[does not affect a conclusion]** Single-window wPLI is close to its noise level, and the notebook does not say so.
   - White noise through `wpli_hilbert` gives mean 0.524 and SD 0.298. The data give about 0.573 (strength 38.4/67) and SD 0.306.
   - This helps explain why the states explain so little centred variance (0.02) and why their topography is weak. A noise reference belongs in the notebook.

8. **[does not affect a conclusion]** Cell 11: three recordings have 11 to 21 s of exact zeros, two of them in the main sample (`sub-2124`, `sub-2135`). Their windows enter the clustering and metrics, and no variant excludes them.

9. **[does not affect a conclusion]** Cell 5: "Try calibrating ASR with cleaner data" appears 11 times and is never discussed. `ica_reject` discards the PICARD iteration count and gradient, so convergence is never checked.

10. **[does not affect a conclusion]** `states.cluster`: the 200 restarts run on every tenth window and only the best five continue on all windows (two in the k scan). This is stated as a deviation. The five final residuals agree to five decimals, yet the metrics still vary by seed (`figs8` ranges from 3 to 5 of 6).

11. **[does not affect a conclusion]** `prep.process`: in the windows-deleted reading, windows are removed after ICA and source estimation. The joined signal is then filtered across the cuts. `clean_rawdata` would delete them before ICA.

12. **[does not affect a conclusion]** Cell 59: the ranks combinations give an infinite meta-criterion because the IQR is 0. The finite scaled-value combinations with low-is-good reversed (1.51 and 2.01 at k = 5) are the better support.

13. **[does not affect a conclusion]** Claims file and paper: I found no misreading in what I checked, which was the Methods, the tables, and Figures S1, S3, S8, S11 and S12.
    - One paper discrepancy is missing from the file. Most coloured edges in the Figure S1B heatmap look nearer t = 2 than the stated threshold of 2.5.
    - The notebook's own threshold of 1.5 gives 1033 edges over 68 nodes, much closer to 1694. The size mismatch may come from the paper's threshold.

**Checks that passed**
- wPLI matches a brute-force calculation to 3e-8.
- Strength, clustering and CPL match networkx.
- k-means recovers planted states, and backfitting leaves no short segments.
- False-positive rates on null data are 4.7% (t-test), 5.0% (correlation) and 1.7% (NBS, 60 runs).
- The network table matches Figure S12.
- The one header I read per dataset confirms the data layout, sample format and microvolt units.
- There is no train/test split, so no leakage beyond the edge-wise index.

## C. What I could not check

- **Claims under O7(b) and Pearson explained variance:** add the group scans and correlation grids with `EV_mean`, `EV_centred` and `totc`.
- **Total explained variance with ANA and AVA under Pearson:** add `totc` to `gcp_corr`.
- **ICA convergence:** print the iterations and final gradient for each recording.
- **Effect of ASR warnings and zero stretches:** name the 11 recordings and rerun the main tests without them and without the zero windows.
- **Source model quality:** nothing shows that the inverse operator localises correctly. A map of regional alpha power, or a simulated-source test, would.
- **Combined readings:** open details were changed one at a time. Outcomes near threshold (`figs1`, `fig5b`, `figs4-static-bizb`, `figs9`, `dynamic-medicated-unmedicated`) could move under combinations.
- **k selection in other readings:** the scan ran only on the main reading, and the other seeds used a tenth of the windows.
- **Main Figures 2 to 8:** these were not supplied, so I could not compare the states with the paper's maps or read the metrics in Figure 8.
- **The EEG itself:** I did not download it or rerun the notebook, so the signal-level results rest on the printed outputs.
- **`docs/protocol.md` and the archive page:** neither was in the directory, so I followed the rules as given in the task.
