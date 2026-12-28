# Verifier report, round 1: Mantas et al. 2024, DANDI:001828 v0.261203.1528

The claims file has 38 claims; the notebook tests 12 and blocks 26. My outcomes for the 12 tested are 5 reproduced, 6 partially reproduced and 1 not reproduced. I agree that all 26 blocked claims are blocked.

## A. Outcomes

### Tested claims

| Claim | My outcome | Reason |
|---|---|---|
| figs2-evoked-da-dcp-ccp | reproduced | Reading (a) gives dCP 1.38 z against cCP 0.71 z, p ≤ 0.0021 under every window (cell 19). Reading (b) holds at 4 of 5 powers and fails at 2 mW (p about 0.16). There are only two mice per site, but each dCP mouse exceeds each cCP mouse at every power. |
| fig3d-anxa1-ramp-to-touch | not_reproduced | No reading of 8 meets the criterion, and none meets even the Anxa1 half (cell 23). The DAT ANOVA never reaches p < 0.05. The mean traces do peak at the touch, and the second window exceeds the third in 8 of 8 readings, so the direction agrees. |
| fig3e-dlight-dcp-ccp-reward | partially_reproduced | The cCP half is met at 1 s with `correct` touches, under both z-scores. The dCP half fails in all 8 readings (ANOVA p 0.27 to 0.65). |
| fig3fg-auc-change-from-baseline | partially_reproduced | One reading of 8 meets the criterion: 1 s, `correct`, pre-event z, corrected p = 0.0499 over four tests. With the session z the same test gives 0.0602. The claims header says z-score readings are judged under both. Read literally, "under a window reading" would give reproduced, by 0.0001. |
| fig4b-speed-correlation-dcp | partially_reproduced | Anxa1 has mean r = +0.041, positive in 9 of 10 recordings, but the t-test against the shuffle gives p 0.08 to 0.37 in every draw. dLight-dCP passes with the permutation shuffle (p 0.019 to 0.029). |
| fig4b-speed-correlation-ccp-negative | reproduced | r is negative in 7 of 7 recordings, mean −0.116. All t-tests give p ≤ 0.025, and Wilcoxon p = 0.0156 matches the paper. |
| fig5c-tetx-locomotion | reproduced | Linear speed falls 28.5% (p = 0.0036) and angular speed 35.5% (p < 0.0001). Immobility is higher at all four thresholds. |
| fig5e-early-models-locomotion | reproduced | Linear speed, angular speed and immobility are all closer to an early model than to MP-middle, with or without the slowest 6-OHDA mouse. The acceleration density agrees (0.054 to 0.057 against 0.174). |
| fig6c-maze-locomotion | partially_reproduced | Tail base: the group effect holds, F(1,26) = 6.45, p = 0.0174 (paper 6.198, 0.0195). The Sidak difference falls on day 1 (p = 0.0451), not day 4 (p = 0.0817). The six-point reading shows no group effect. |
| fig6d-maze-preference-learning | partially_reproduced | In all 6 variants controls improve, TeTx mice do not, and the groups differ on day 4. The interaction fails in all 6 (p 0.09 to 0.16; paper 0.0166). See problem 1. |
| fig6d-maze-efficiency | reproduced (fragile) | Reading (b) with body point and 90 px meets every part, interaction p = 0.0352. Over the 12 variants the interaction p runs from 0.030 to 0.081, and 5 pass. See problems 1 and 2. |
| fig6j-reaching-accuracy | partially_reproduced | No main reading of 8 meets all parts; the best meets 4 of 5. The TeTx deficit holds. Arch against controls on day 4 fails in 7 of 8 readings, with Arch n of 4 or 5. The variant with mice recorded after the preprint meets all parts at 0.2 cm. |

### Blocked claims

| Claims | My outcome | Reason |
|---|---|---|
| fig1b-anxa1-downregulated-rnaseq | blocked, data_missing | GEO GSE282753 holds only the MitoPark counts and RPKM files, and its overall design describes MitoPark only. The MitoPark half agrees with the paper: log2FC −1.02, FDR 3e-5 (DESeq2) and 1.1e-4 (edgeR). The notebook's reason "other" should be data_missing. |
| fig1c, fig1e, fig1h, fig1j, fig1m, figs1-6ohda, fig1p, figs1-vta, fig2c, fig2f, fig2i, fig2n | blocked, data_missing | The archive lists 525 NWB files and 505 videos. There are no images, cell counts or qPCR data. |
| fig3i, fig3kl, fig3o | blocked, data_missing | The dandiset description names five protocols, and none is ChRmine self-stimulation or FR/PR nosepoking. The 20 optogenetic files are the evoked-release experiment. |
| fig4c, fig4e, fig4f, fig4h, fig5g, fig5h, fig5i, fig5j-tetx, fig5j-shared, fig5m | blocked, data_missing | The description says the VAME model used 42 clusters and that the merge to 37 motifs "is not part of the dataset". Labels run 0 to 41, so motif 42 is absent. The claims file does not accept other labels. No part is testable under the criteria. |

## B. Problems

1. **[affects a conclusion]** `maze_counts`, cells 47 and 49. The rebuilt rewarded transitions are less than half of the paper's.
   - Figure S6A, which the author read, shows control medians of roughly 8 on day 1 and 14 on day 4, with one mouse near 38 (my reading of the axis). The notebook's control means are 3.1 and 6.6.
   - Session length does not explain it: distance over speed gives about 10 min.
   - Cell 47 quotes S6A's F and p values but not this mismatch, so the paper's transition definition or zones differ from the rebuilt ones. A longer path or both directions counted are possibilities.
   - The failed interaction in fig6d-preference and the borderline one in fig6d-efficiency may come from the reconstruction. They should not be put down to the data without that caveat.

2. **[affects a conclusion]** Cell 49. Distance uses the `Body` point only. The claims header gives the tail base or the mean of six points, and the paper's six tracked points do not include a body point. Efficiency sits at p = 0.0508 (a) and 0.0352 (b), so this choice could change the outcome.

3. **[affects a conclusion]** `touch_auc`, `norm="pre"`. The 6 to 4 s baseline is the author's own choice. It is stated, but no other baseline is run. The only reading that meets fig3fg depends on it, at p = 0.0499.

4. **[affects a conclusion]** Cells 6 and 14. Clock alignment between photometry and video is checked only as a group average.
   - Video and photometry lengths differ by up to 5% in sessions called fine, and by up to 5.7 times in others.
   - Drift within a session is never tested. A drift of a second would flatten the 1 s windows of Figure 3 and the small r values of Figure 4B (about 0.04).
   - The sharp dLight-cCP peak argues against a gross error in that group only.

5. **[affects a conclusion]** Module docstring. It says the 0.9 confidence cut, the 3-frame smoothing and the 1500 px/s cap "do not change a result". No output supports this, and fig6c turns on Sidak p values of 0.045 and 0.082.

6. **[affects a conclusion]** Cell 52. The criterion asks for each single exclusion as a variant, but it is run for one reading of 8. In that reading, leaving out Arch mouse 828027 meets all 5 parts. That mouse has 9 reaches on day 1, and it was also recorded for dLight on the three days before its first test session. The conclusion should say that the Arch half turns on one mouse.

7. **[does not affect a conclusion]** Cell 45. The mean of six points gives day 4 speeds of 98 and 125 px/s, against 61 and 47 for the tail base. This looks like paw-tracking noise, but it is not examined.

8. **[does not affect a conclusion]** Cell 16. All 17 `test1` Arch sessions are labelled as laser on after the first reach, while the paper has the laser off on day 1. The notebook reports this. It weakens the Arch day 1 baseline and belongs in the conclusion.

9. **[does not affect a conclusion]** Cell 19. Peak minus mean baseline is positive even for noise, so "above baseline in 10 of 10" is a weak test. Responses of about 1.4 z over 144 or more trains make it safe here. Sessions from two mice per site are not independent.

10. **[does not affect a conclusion]** Cell 38. The deposited labels are called "a different fit". The dandiset describes them as the 42-cluster model before a merging step. Both explain the block, but the archive's statement should be quoted.

11. **[does not affect a conclusion]** Cell 54. The library-as-sample variant that the criterion mentions is not shown.

12. **[does not affect a conclusion]** Claims file, reported and not corrected.
    - It says the supplement was not in the text read, but the supplied paper text includes the legends of S1 to S6.
    - fig5i expects no PC4 correlation, while Figure S5H prints R = 0.347, p < 0.05. The paper contradicts itself, and the criterion inherits that.
    - The S1I legend reports significant side-by-subtype effects (p = 0.0002) that seem to concern the VTA, which bears on figs1-vta-no-effect.
    - Figures S2L and S2O give the powers (0.2 to 2 mW) and four animals that figs2 lists as open.

**Checks that passed**
- `mixed_anova` matches independent F tests for interaction, group and day.
- `rm_anova` matches statsmodels on F.
- `touch_auc` and `maze_counts` return the expected values on synthetic input.
- Speed and angular units are handled correctly, and group sizes match the legends except where the notebook says so.
- No analysis involves training and test data or a stated chance level.

## C. What I could not check

1. **Why the maze counts are low.** Needed: per-mouse rewarded and error counts beside S6A, with other definitions (both directions, any arrival at the left end, zones further down the corridor).
2. **Efficiency with the listed speed points.** Needed: cell 49 repeated with tail-base and six-point distance.
3. **Clock drift.** Needed: per-session lag of the dLight or GCaMP response for early and late touches, and per-session speed lag in the open field.
4. **Sensitivity of fig3fg.** Needed: the same table with two or three other pre-event baselines.
5. **Effect of recording selection in Figures 3 and 4B.** The files hold 16, 7, 21 and 15 water recordings against 10, 4, 13 and 11 in the legends, and nothing marks which were used. Needed: outcomes over random subsets of the legend's size.
6. **Which reaching mice the paper used.** Figure S6C plots the left-paw fraction for 8, 4 and 6 mice on both days. Needed: the same fraction per mouse, to match mice and the preferred limb. The files hold 5 pre-preprint Arch mice, not 6.
7. **Figure 3D window edges and the main-figure panels.** They were not in my materials. The Zenodo record also still returns 404.
