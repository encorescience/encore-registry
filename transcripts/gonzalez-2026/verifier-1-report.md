## A. Outcomes

The claims file has 39 claims. My outcomes are 19 reproduced, 14 partially_reproduced, 3 not_reproduced and 3 blocked. I had no attempt record. `docs/protocol.md` was also not in my materials, so I had no rule for seeds. Where the outcome changes across the notebook's five seeds, I call a claim reproduced only if it holds at the claim's seed and in most seeds.

| Claim | Outcome | Reason |
|---|---|---|
| methods-cell-counts | reproduced | All ten counts are within tolerance under RSC reading (b). Two-maze CA1 is 275 against 272, and the paper's own 91.7 per session × 3 gives 275. |
| fig1e-weight-overlap | reproduced | All six pairs have pooled r of 0.53 to 0.74 with p < 0.05, in all seeds. The two DG pairs rest on one SiNAPS session. |
| fig1f-gini-decrease | reproduced | Page p is 0.002 to 0.008 and medians are in order under every reading and seed. The CA1 > RSC step is weak (4 to 7 of 10 sessions). |
| fig1g-rotation-within-vs-across | partially_reproduced | Only reading (b) passes (p = 0.022), and in 2 of 5 seeds. Under (a) and (c) the within angle is the larger one (76 and 78 against 73 deg). |
| ed5a-min-angle | reproduced | Passes under (b), the reading used in fig1g (p = 0.002), and (a), in all seeds. It fails under (c), p = 0.70. |
| ed5b-ca3-rsc-rotation | not_reproduced | No reading passes in either region or any seed. CA3 is significantly reversed under (a) and (c), p = 0.0098. |
| ed5c-hippocampus-rotates-more | partially_reproduced | CA1 − RSC is positive in all seeds (5.3 to 8.5 deg). It gives p = 0.10 at the claim's seed and p < 0.05 in 3 of 5 seeds. |
| ed6-cca-same-rotation | partially_reproduced | Parts (2) and (3) hold in all seeds. Part (1) holds only under within reading (b), in 1 of 5 seeds. |
| ed7-feedforward-lags | partially_reproduced | CA1→RSC and CA3→RSC lead as stated (p < 1e-5). CA3→CA1 does not, and its asymmetry leans the other way (8 ms steps, p = 0.026). |
| fig1i-rnn-rotation | partially_reproduced | Learnable beats fixed in 10/10 sessions. Loss and rotation are not negatively correlated in most sessions (2/10 and 3/10 at 500 epochs; median r +0.45 and +0.08). |
| fig2c-weights-across-mazes | reproduced | Reading (b) gives R = 0.419, inside 0.46 ± 0.046, but only 3 of 5 seeds are in tolerance. R is positive and significant at the claim's seed. |
| fig2d-cross-maze-generalization | reproduced | With the legend's halves, all three pairs drop (p = 0.0007, 0.004, 0.011) and do not differ from MUA (p ≥ 0.16). The absence test has n = 6. |
| ed8de-rates-and-information-stable | partially_reproduced | Rates are stable (p = 0.65) and correlated (r = 0.81). Median MI change is 40% and 20%, above the assumed 10%. |
| ed8c-two-maze-remapping | reproduced | Peak-normalised medians are 0.42 and 0.41, against 0.81 within a maze. With raw rates they are 0.93 and 0.88, which would fail (B9). |
| ed9-weights-not-spatial | reproduced | 0.22 to 0.37 of dimensions are spatial, under half in both session sets and all seeds. This is well above the 0.05 chance level. |
| ed10-odor-vs-maze | reproduced | All six rank-sum p ≥ 0.30 (≥ 0.10 over seeds). With 4 against 12 sessions the power is low. |
| ed11a-first-dimension-variance | reproduced | Reading (b) passes for both CA1 subspaces in all seeds (p ≤ 0.024). Reading (a) passes at the claim's seed only. |
| ed3b-weights-across-bins | reproduced | Every comparison holds in at least 10 of 12 sessions. |
| ed12-subsampled-weights | reproduced | All pooled correlations are positive with p < 0.05 at the claim's seed and in 4 of 5 seeds. The lowest is r = 0.13, from two sessions. |
| fig3b-members-fire-more | reproduced | p < 1e-8 in CA1, CA3 and RSC. |
| fig3b-members-burst-more | partially_reproduced | CA1 and CA3 members burst more under all readings. RSC members do too (p = 0.013 or lower), so the absence part fails. |
| fig3c-members-deep | partially_reproduced | Holds for CA1 from CA1-CA3 only (p = 0.001). CA3 (p = 0.41) and RSC (p = 0.09) have the stated sign but are not significant. |
| fig3d-deep-spatial-superficial-odor | partially_reproduced | Navigation favours deep CA1 cells in all seeds (p = 0.0005). Odor shows no difference (p = 0.55). |
| fig3d-visual-deep | blocked (too_large) | Not attempted; see B13. |
| ed13-allen-ca1-v1 | blocked (too_large) | Not attempted, but testable by streaming; see B13. |
| ed15-sorting-quality | not_reproduced | Members have significantly more refractory violations in CA1 (p = 0.041, 0.005) and CA3 (p = 0.0005). Presence ratio and RSC are fine. |
| ed16-place-field-stability | reproduced | CA1 entropy does not differ (p = 0.64, 0.68). Members are more stable in 11/11 sessions (p = 0.001), in all seeds. |
| ed10d-odor-specificity | blocked (metadata_insufficient) | The files carry no odor identity; I confirmed this in the archive (B14). |
| fig4c-members-preserve-manifold | reproduced | All six member tests pass in all five seeds, and also with a 500 ms SD. |
| ed14c-subsampled-members | partially_reproduced | Alignment and spatial index hold at every quantile. The temporal index mostly fails, but that measure is unsound here (B1). |
| fig4e-peer-prediction | reproduced | Every comparison holds with position as one regressor (p ≤ 0.0034). CA3→CA1 does not beat binned position (p = 0.30) and fails with contiguous blocks. |
| fig5b-post-sleep-reactivation | partially_reproduced | The NREM increase holds for both pairs, and CA1-CA3 ripples rise. CA1-RSC ripples also rise with the paper's 12 sessions (p = 0.0425). |
| fig5b-pre-sleep-near-zero | partially_reproduced | Under (a), signs and significance pattern match (t = 1.25, 2.09, −3.08, 2.55). Both CA1-CA3 values are out of tolerance. |
| ed17c-weights-stable-ca1-rsc | reproduced | Median r is 0.70 against 0.38, p = 0.005 on CA1 weights. The partner-weight variant gives p = 0.064. |
| ed17d-ca1-ca3-aligns-after-maze | partially_reproduced | CA1 weights fail (p = 0.275; 1 of 5 seeds passes). The partner-weight variant shows the stated pattern (p = 0.027 and 0.37). |
| fig5d-replay-and-subspace-correlation | not_reproduced | No test holds in any of the 8 readings at the claim's seed. The isolated passes in two other seeds and the smoothed variant fit chance across 32 tests. |
| fig5e-population-ccg | reproduced | Whole-epoch reading: CA3→CA1 rises (pairs p ~ 1e-118, sessions p = 0.001) and CA1→RSC falls (p ~ 2e-9, p = 0.009). |
| fig5f-member-ccg | partially_reproduced | Three of four parts hold. The CA1 non-member to RSC member fall gives p = 0.052. |
| ed17g-rsc-rates-stable | reproduced | p = 0.73 for entire epochs and 0.23 for NREM. |

## B. Problems

1. **[affects a conclusion] ed14c and the temporal structure index (notebook 3 cells 4 and 8; `umap_embed`, `structure_index`).**
   - The index is inflated when cells are nearly silent. Many time bins are then identical, and UMAP appears to resolve the ties by row order, which is time order.
   - I ran the helpers on 20 Poisson cells with no trial structure, at every tenth bin. The temporal index was 0.68 at 0.02 Hz, 0.41 at 0.05 Hz and 0.16 at 0.1 Hz.
   - Shuffling the rows before UMAP brought all of these to about 0.
   - This favours low-rate non-members. It can explain their higher index at quantile 25, and the 0.64 for M02_ses-20240312 in fig4c.
   - fig4c passes despite this bias. The temporal failure in ed14c is not evidence against the paper.

2. **[affects a conclusion] Decimation before UMAP (notebook 3 cells 4 and 8).**
   - ed14c uses every tenth bin, the author's own shortcut.
   - In cell 6, going from all bins to every fifth lowers the member temporal index from 0.40 and 0.47 to 0.20 and 0.12.
   - ed14c was not checked on all bins or with the 500 ms SD variant.

3. **[affects a conclusion] Within-angle reading (b) (notebook 1 cell 23, `within_angles`).**
   - It compares a half-session fit with the whole-session fit, which contains that half. This biases the within angle low.
   - It is the only reading that supports fig1g and ed6 part (1). The control named in the Results, first against second half, does not support either.
   - The half-window fits also use the full session's number of dimensions, which is not stated as an assumption.

4. **[affects a conclusion] The RNN test (notebook 4 cell 4).**
   - The learnable networks' median test loss is 0.96 and 0.95, about the variance of the standardised targets. They learned almost nothing.
   - The fixed networks' loss of about 8 mostly reflects a U(−1, 1) readout that cannot shrink. Part (1) therefore says little about rotation.
   - Rotation starts at about 85 deg, so it has little room to grow. The paper's "partially aligned" initialisation, which would leave room, was not tried.
   - Training used 400 windows (40,000 bins) out of 0.7 to 1.3 million running bins, and the learning-rate schedule watches the test loss.
   - The legend's "200 steps" was run as 200 epochs, which is 800 updates.

5. **[affects a conclusion] ed17d partner weights (notebook 2 cell 28).** The partner-weight variant meets the stated pattern at the claim's seed, but `ev` judges CA1 weights only. Its result over the other seeds is not shown.

6. **[affects a conclusion] Session selection for CA1-CA3 (notebook 2 cells 8, 22, 24; claims file).**
   - The claims file says the rule that drops two sessions is not stated. The supplementary PDF gives n = 10 for CA1-CA3 and 12 for CA1-RSC, with 240 CA1 and 159 CA3 member cells.
   - By my count, dropping M01_ses-20240312 and M02_ses-20240312 gives 239 and 159, the closest match among all pairs of sessions.
   - From the notebook's printed table, those 10 sessions give t(9) = 0.69 and −3.24 for CA1-CA3. This is closer to the paper but still outside tolerance, so the partial outcome stands.
   - It also means CA1-RSC should use all 12 sessions, where the ripple increase is significant.

7. **[affects a conclusion] Clock correction of M05_ses-20240731 (`CLOCK`, notebook 1 cell 7).**
   - The −5.75 s shift is well supported by decoding and by theta, and is stated.
   - The paper mentions no such shift. Only dimensions, first correlations and weights are compared as deposited.
   - Borderline results (fig5f p = 0.052, fig5b CA1-RSC ripples p = 0.0425, fig1g, fig2d) need the as-deposited run beside them where they use this session.

8. **[does not affect a conclusion] Alternate-trial halves in fig2d (`halves`).** Trial parity equals running direction in `trials`, which I confirmed on a synthetic track. The split therefore fits on one direction and tests on the other. This probably explains why it gives lower correlations than first against second half. The outcome rests on the legend's halves.

9. **[does not affect a conclusion] ed8c decision rule (notebook 1 cell 41).** `ev` judges only the peak-normalised vectors. The raw-rate reading is printed but would fail the 0.5 threshold. The legend does not say which was used.

10. **[does not affect a conclusion, as far as the outputs show] Readings not run.** The claims file names these, and the notebooks do not run them:
    - SiNAPS conditioning on one other region (relevant to fig1e and fig1g)
    - the 10 ms smoothing variant outside ed3b
    - pooling cells across sessions before the member cut

11. **[does not affect a conclusion] ed15 measure (`hill`).** The estimate is coarse for low-rate, bursty cells. For 8,400 spikes in 12,000 s, five violations already give the ceiling of 0.5. The share of units passing the legend's quality thresholds is not reported, although the paper's argument rests on it.

12. **[does not affect a conclusion] ed12 surrogates (`thinned_fits`).** Seeds 1 to 4 reuse the first seed's surrogates. This is stated only in the docstring.

13. **[affects a conclusion] The two Allen claims (notebook 1 cell 0).**
    - DANDI:000022 holds 26 session files totalling 64.5 GB, plus separate probe files (375 GB in all).
    - ed13 needs only units and stimulus times, so it could be tested by streaming the session files.
    - fig3d-visual-deep needs the ripple CSD for its depth split, but its CA1-CA3 fits could be run.
    - The supplement reports n = 44 sessions from 44 mice. The 26 functional connectivity sessions cannot supply that, so DANDI:000021 (32 session files) is probably also needed. The claims file restricts the claims to functional connectivity sessions.

14. **[does not affect a conclusion] ed10d.** I read the odor table's columns in all four odor files. They hold only id, start_time, stop_time and stimulus, and the presentation group is empty in each. The block is correct, and no part can be tested.

15. **[does not affect a conclusion] Claims file gaps.**
    - It does not use the supplementary PDF, which also states that its tests are two-sided.
    - ed14c cites Extended Data Fig. 14c,d but tests only first-dimension members, not panel d's members over all significant subspaces.
    - The files ship a `burstIndex_Mizuseki2012` column, a candidate for the undefined burst index of Fig. 3b. Neither the claims file nor the notebook mentions it.

**Helper checks that passed on synthetic input:**
- `pcca` matches a direct eigenvector solution.
- `null_first` with `bank` matches explicit circular shifts.
- The sign of `lag_curves` is correct.
- `structure_index` gives 0.99 for ordered data and 0 for random data.
- `seq_scores` recovers an injected trajectory (r = 0.99, z = 3.3).

## C. What I could not check

- **Whether the temporal index in ed14c survives a fix.** Needed: rows shuffled before UMAP, or silent bins removed, and the share of all-silent bins per session and quantile.
- **Whether borderline outcomes depend on the clock correction.** Needed: fig1g, fig2d, fig5b and fig5f with M05_ses-20240731 as deposited.
- **CA1-CA3 claims on the paper's 10 sessions.** Needed: fig3b, fig3c, fig4c and ed15 without M01_ses-20240312 and M02_ses-20240312.
- **fig1g without the overlap bias.** Needed: angles between non-overlapping windows, with dimensions tested in each window, and the SiNAPS fits conditioned on one region.
- **RNN learning.** Needed: test R² per session, a run on all windows, and a partially aligned start.
- **Dimensions of M03_ses-20240624 maze 2 for CA1-RSC and CA3-RSC.** My own extraction cut that table short. I did not reopen the cell, so this is a limit of my reading and not a fault in the notebook.
- **Figures.** I did not inspect the notebook's plots, and the paper's text has no figure images. Panel values and p-values printed only in figures were not compared.
