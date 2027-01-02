## Scope and checks

- All 54 claims are treated as tested and none as blocked. 53 go through `judge`, and the link claim is handled in cell 34.
- `docs/protocol.md` was not among my materials. Where readings disagree, I take the notebook's pre-specified main reading and flag claims that depend on it.
- "Ret." gives reproduced/partial/not over the 128 readings with the retained CompCor set; "five" gives the same for five components.
- I queried the archive: it has 573 files and no derivatives, ROI masks or preprocessed data. Nothing better than the raw images was overlooked.
- I ran these helpers on synthetic data and they behave correctly:
  - `interaction`: the Greenhouse-Geisser epsilon matches the direct formula, and F equals t² for two regions.
  - `split_half_distances` and `pattern_measures`: a planted door code is recovered, and the null is centred on zero.
  - `response_measures`: signs are right.
  - `film`: betas are unbiased, and the null t has s.d. 0.98 to 1.04 with 0 to 100 nuisance regressors.
- I viewed the room 1 movies for codes 2–5 and 7–10. The sides used for codes 2, 3, 4, 5, 7 and 8 are right. The notebook's own frames confirm codes 11 to 14.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| stimulus-code-link | reproduced | All 112 names are on OSF and motion is as stated. Sides match in 8 of 8 rooms, and OPA follows them in turns (t(12) = 4.74). The paper's Figure 2 disagrees for codes 12 and 14. |
| fig3b-affordance-overall-opa | not_reproduced | t(12) = 0.46, p = 0.33. Ret. 0/0/128, but five 88/0/40. |
| fig3b-affordance-overall-ppa | not_reproduced | t(13) = -0.35, p = 0.63. Ret. 0/0/128; five 48/0/80. |
| fig3b-affordance-overall-mpa-absent | reproduced | p = 0.21, and all 256 readings agree. With retained CompCor and onsets aligned to V1 it flips (p = 0.009). |
| fig3b-affordance-overall-regions | not_reproduced | F = 0.47, p = 0.55. No reading fully reproduces it. |
| fig3b-affordance-generalize-opa | not_reproduced | t(12) = 0.16, p = 0.44. Ret. 0/0/128; five 36/0/92. |
| fig3b-affordance-generalize-ppa | not_reproduced | t(13) = 0.05, p = 0.48. Ret. 0/0/128. |
| fig3b-affordance-generalize-mpa-absent | reproduced | p = 0.38 and all 256 readings agree. Aligned onsets flip it (p = 0.037). |
| fig3b-affordance-generalize-regions | not_reproduced | F = 0.22, p = 0.81. Ret. 0/0/128. |
| fig4a-doors-opa | reproduced | t(12) = 4.11, p = 0.0007. All readings and variants agree. |
| fig4a-doors-ppa-mpa-absent | partially_reproduced | PPA is absent (p = 0.16) but MPA is significant (p = 0.004). Ret. 48/80/0. |
| fig4a-doors-regions | partially_reproduced | The three-region test (p = 0.013) and OPA-PPA (p = 0.008) hold; OPA-MPA does not (p = 0.084). Ret. 112/16/0, so the main reading is in the minority. |
| fig3b-affordance-evc-absent | reproduced | p = 0.89 and 0.69. |
| fig3b-affordance-opa-evc-no-difference | reproduced | p = 0.43 and 0.60. Weak evidence, since OPA itself shows no effect. |
| fig4a-doors-evc-absent | reproduced | p = 0.33. |
| fig4a-doors-opa-evc | reproduced | F(1,12) = 7.84, p = 0.016, larger in OPA. |
| fig5b-texture-all-regions | partially_reproduced | EVC and PPA hold; OPA (p = 0.093) and MPA (p = 0.36) do not. |
| fig5b-texture-evc-stronger | reproduced | All three F > 40. |
| fig3b-egomotion-overall-scene-regions | partially_reproduced | OPA (p = 0.002) and MPA (p = 0.040) hold; PPA does not (p = 0.56). |
| fig3b-egomotion-overall-regions-no-difference | reproduced | Marginal, p = 0.055. Ret. 100/0/28; five 36/0/92. Three ROI or pair-counting variants flip it. |
| fig3b-egomotion-generalize-opa-ppa | partially_reproduced | OPA p = 0.038, PPA p = 0.94. Fragile: ret. 0/12/116. |
| fig3b-egomotion-generalize-mpa-absent | reproduced | p = 0.066. |
| fig3b-egomotion-generalize-regions-no-difference | reproduced | p = 0.10. |
| fig4b-forward-scene-regions | not_reproduced | OPA p = 0.065, so "partial" also fails. Very fragile: ret. 0/104/24, and one of five seeds gives partial. |
| fig4b-forward-regions | not_reproduced | Three-region p = 0.093. Fragile: ret. 24/76/28. |
| fig4c-turns-scene-regions | not_reproduced | OPA p = 0.20; PPA is reversed (t = -2.48). No reading reproduces it. |
| fig4c-turns-regions-no-difference | reproduced | p = 0.105, but the contralateral effect itself is missing. |
| fig3b-egomotion-overall-evc | reproduced | t(14) = 2.71, p = 0.008. All readings agree. |
| fig3b-egomotion-generalize-evc-absent | reproduced | Marginal, p = 0.054. One of five seeds flips it. Ret. 78/0/50; five 0/0/128. |
| fig3b-egomotion-opa-evc-no-difference | reproduced | p = 0.36 and 0.80. |
| fig4b-forward-evc | not_reproduced | t = 0.25, p = 0.80. No reading reproduces it. |
| fig4b-forward-opa-evc-no-difference | reproduced | p = 0.10. |
| fig4c-turns-evc-absent | not_reproduced | p = 0.026. It depends on the EVC choice: V1 0/0/128, V1–V3 120/0/8. |
| fig4c-turns-opa-evc | not_reproduced | p = 0.061 with the larger effect in EVC. No reading reproduces it. |
| fig6b-conflict-opa-ppa | partially_reproduced | PPA p = 0.025, OPA p = 0.077. Without self-pairs, neither holds. |
| fig6b-conflict-mpa-evc-absent | reproduced | p = 0.25 and 0.075. |
| fig6b-conflict-regions-no-difference | reproduced | p = 0.35 and 0.71. |
| fig6c-contralateral-opa | reproduced | t(12) = 7.11. All readings agree with the movies' sides; none do with Figure 2's. |
| fig6c-ipsilateral-opa-absent | reproduced | p = 0.32. |
| fig6c-contralateral-ppa-mpa | reproduced | p = 0.0009 and 0.015. Fails with Figure 2's sides. |
| fig6c-ipsilateral-ppa-mpa-absent | reproduced | p = 0.38 and 0.062. |
| fig6c-field-by-region-absent | not_reproduced | F(2,22) = 7.41, p = 0.003. Ret. 60/0/68; reproduced with Figure 2's sides. |
| fig6c-contralateral-evc-reversed | not_reproduced | Right direction, p = 0.12. |
| fig6c-ipsilateral-evc-absent | reproduced | p = 0.26. |
| figs2a-two-doors-absent | reproduced | All p ≥ 0.196, and all readings agree. |
| figs2b-affordance-forward-only-absent | reproduced | All p ≥ 0.31. |
| figs3b-inverted-door-direction | partially_reproduced | EVC (p = 0.006), the OPA-EVC interaction (p = 0.004) and the absences in OPA and MPA hold. PPA does not (p = 0.84). |
| figs3b-generalize-distractor | partially_reproduced | The three absences hold; PPA does not (p = 0.16). All 256 readings agree. |
| figs3b-other-layout | not_reproduced | PPA is absent (p = 0.20) and EVC is significant (p = 0.0015), so two regions differ from the paper. |
| figs4-forward-backward-patterns | partially_reproduced | OPA holds (p = 0.007), PPA and MPA are absent, EVC fails (p = 0.17). |
| figs4-left-right-patterns | not_reproduced | PPA fails and EVC is significant, so only two of four agree. No reading reproduces it. |
| figs4-affordance-forward-vs-backward-absent | reproduced | All p ≥ 0.064. |
| supp-consistent-overall-regions | not_reproduced | Only PPA agrees. OPA and MPA are significant, and EVC is not. |
| supp-consistent-overall-opa-evc | reproduced | F(1,12) = 16.48, p = 0.0016. Fails with Figure 2's sides. |

## B. Problems

1. **[affects a conclusion] CompCor size (`compcor`, `nuisance`; cells 5 and 28).**
   - The retained set takes 14 to 116 regressors from about 235 volumes.
   - It follows the paper's text and claims O5, so it is a fair main reading. The paper never says how many components entered the GLM.
   - The failures for affordance decoding in OPA and PPA depend on it.
   - Five components combined with aligned onsets reproduce the OPA and PPA affordance, forward-motion and conflict claims. These failures should not be presented as robust.
   - The five-component set was added after results were seen, which cell 0 discloses.

2. **[affects a conclusion] Event timing (cell 17; `SHIFTS`, `source="aligned"`).**
   - V1's best lag is about -2 s in all runs of 1002 and in six of eight runs of 1004. It jumps by about 2 s between runs in five participants.
   - The main reading uses the file onsets, which fit V1 poorly in 1002 (r = 0.20 to 0.35 against 0.50 to 0.66 at the best lag).
   - Alignment alone changes the outcome of several claims:
     - It flips both MPA affordance absences, the MPA and EVC generalized ego-motion absences, and the turn × region absence.
     - Generalized ego-motion in OPA and PPA goes from partial to not reproduced, and conflict in OPA and PPA from partial to reproduced.
   - Alignment was run only for two readings, not across the grid.

3. **[affects a conclusion] Door sides of codes 12 and 14 (cells 30, 31, 34).**
   - Using the movies' sides is right for claims stated by content, and I confirmed the room 1 frames.
   - Eight of the 17 dependent claims change outcome with Figure 2's sides.
   - The claims file's header gives codes 12 and 14 the figure's sides and calls them "figure and script" numbers. The movies contradict that. It should be reported as a discrepancy in the paper's materials.

4. **[affects a conclusion] ROI rule (`scene_cluster`, `search_space`).**
   - The nearest-parcel split and highest-peak cluster are stated assumptions, and reasonable ones.
   - Clusters reach 2,407 voxels (MPA R, 1017), which is unlike a hand-drawn region.
   - "Taken whole" is not accurate. `search_space` cuts everything more than 16 mm from any scene parcel (outside V1–V3), and this is tagged only as a computational limit.
   - The 10 mm cut changes `fig4a-doors-regions` to reproduced and `fig3b-egomotion-overall-regions-no-difference` to not reproduced.

5. **[affects a conclusion] Lower sample size (cell 9).**
   - OPA has 13 participants, PPA 14, MPA 12 and the three-region tests 12. The paper has 15, 15, 15 and 14.
   - One participant is not in the archive; the rest are lost to the 50-voxel rule. 1007 misses OPA by five voxels.
   - Absence claims are easier to "reproduce" with fewer participants. Several pass narrowly (p = 0.054, 0.055, 0.062, 0.064, 0.066).

6. **[affects a conclusion] Main reading in the minority.** For `fig4b-forward-scene-regions`, `fig4b-forward-regions`, `fig4a-doors-regions` and `fig3b-egomotion-generalize-opa-ppa`, most retained-set readings give another outcome. The write-up must say so.

7. **[does not affect a conclusion, as far as the outputs show] Edge rescaling (`process_subject`, `edge`).**
   - Smoothed series are divided by the share of the kernel inside the brain, floored at 0.3. The images were not masked before smoothing.
   - Betas near the brain edge can therefore be inflated up to 3.3 times. This changes ROI means, Euclidean distances and ranking by beta, but not ranking by t.
   - It is not listed as an assumption, and its effect was never tested.

8. **[does not affect a conclusion] Conflict reading (b) run only once (`CONF_B`).**
   - The criterion names two readings, but (b) was run only at the main setting, not across the grid or seeds.
   - In my synthetic test, (b) goes strongly negative (-4.3) from door coding alone, so it is a biased test of conflict.

9. **[does not affect a conclusion] Results the criteria ask to show are missing.**
   - Region interactions: figs2b, figs3b (three-region, and OPA-EVC for the distractor test), both figs4 pattern claims, and supp-consistent.
   - The forward-and-backward two-door variant: `twodoor_fb` is computed but never printed.
   - The two-tailed OPA ipsilateral test and the one-tailed EVC tests for fig6c.

10. **[does not affect a conclusion] Shared events file (cell 19).** Run 4 of 1006 and run 4 of 1014 have byte-identical events, and both runs are used. One may carry the wrong condition labels. No analysis drops them.

11. **[does not affect a conclusion] Wrong labels.**
    - The cell 19 comment says 1003 and 1004 share a stimulus sequence, but the output shows 16 of 130 rows matching.
    - The variant "largest 3D blob" actually takes the blob with the highest t.

12. **[does not affect a conclusion] Slice timing (`regressors`).** The sidecars contain `SliceTiming`, which fMRIPrep uses by default. The paper's text is ambiguous ("when applied"), so "reports none" is an inference. The notebook does not mention the sidecar field.

13. **[does not affect a conclusion] Substituted software.** Realignment, rigid registration in place of bbregister, linear in place of Lanczos interpolation, and a simplified ICA-AROMA are mostly stated as assumptions. None is checked against the original tools.

## C. What I could not check

- **BOLD-to-T1w alignment.** `out["coreg"]` is stored but never plotted; only T1w-to-MNI is shown. An overlay per participant would settle it. It matters most for 1005, 1007, 1011 and 1013, where V1 fits are weak (1013 run 5: r = 0.08).
- **Where the top 50 voxels lie.** Peak coordinates, distance to the parcel, or a map like the paper's Figure 1 would show whether OPA, PPA and MPA are plausible.
- **Effect of the edge rescaling.** The `edge` values in each ROI, or a run without it, would show this.
- **Intensity scaling.** `Bold` reads the NIfTI slope but never applies it. Printing the slope per run would confirm it is constant.
- **Condition labels in the duplicated run 4.** A re-run without run 4 of 1006 and 1014 would show whether it matters.
- **Alignment across all readings.** The aligned variant over the full grid would show which outcomes depend on timing.
- **That the main reading was fixed before results were seen.** Nothing in my materials documents this.
- **The rule for disagreeing readings.** It is in `docs/protocol.md`, which I did not have.
