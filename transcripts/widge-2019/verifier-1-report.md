**Verifier report, round 1: Widge et al. 2019, ds001784 v1.1.2**

The claims file has 39 claims: 32 tested and 7 blocked. My outcomes for the tested claims are 16 reproduced, 6 partially reproduced and 10 not reproduced. "Main" means the power normalization of the Methods, and "code variant" means the authors' normalization.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-interference-slows-rt | reproduced | Coefficient 223.9 ms, t 54.6; difference of means 229.1 ms (cell 19). Both are within 224 ± 22.4. |
| fig1d-dbs-speeds-rt | reproduced | Coefficient −36.9 ms, t −9.48, within 34 ± 3.4 (cell 21). The difference of means, −41.0 ms, is outside. |
| figs1d-no-dbs-interference-interaction | reproduced | t −1.68, p 0.092, interval −0.030 to 0.002 (cell 23). The paper prints t −1.68, p 0.093. |
| results-error-rate-unchanged | reproduced | Wrong responses 1.74% and 1.69%, one-sided p 0.477 (cell 25). Counting misses gives p 0.0007, but the criterion needs only one reading. |
| figs1a-valence-effect | blocked: data_missing | No self-reported ratings are deposited. |
| figs1b-arousal-effect | blocked: data_missing | Same reason. |
| figs1c-model-selection | blocked: data_missing | Same reason. The terms without ratings can be examined, but the criterion cannot be completed. |
| fig2b-eefrt-press-rate-unchanged | blocked: data_missing | No EEfRT file in the snapshot. |
| fig2c-eefrt-choice-rt-slower | blocked: data_missing | Same reason. |
| fig2d-eefrt-every-subject-slower | blocked: data_missing | Same reason. |
| figs2a-no-practice-effect | blocked: data_missing | No epilepsy cohort in the snapshot. |
| fig3ab-task-theta-peak-fz | partially_reproduced | Fz is above baseline (2.44 and 2.37 dB) but ranks 3 of 46 in both windows. The maxima, AF1 and AFz, are next to Fz (cell 34). |
| fig3cd-task-theta-aifg | reproduced | With all trials, power is above baseline at 100% of samples. OFF alone dips to −0.07 dB at 8 to 27 ms (cell 36). This rests on reading (a), which the claims file favors. |
| fig3c-dbs-theta-aifg-stim | partially_reproduced | One cluster, 365 to 664 ms, covers 41% of the period under all five seeds. The code variant covers 82%. Both are below 90% (cell 38). |
| fig3d-dbs-theta-aifg-resp | reproduced (fragile) | Cluster −179 to 91 ms, q 0.036, limits within 50 ms. It passes in 4 of 5 own seeds and 3 of 5 seeds of the sibling claim (cell 40). |
| fig3ef-dbs-specific-to-theta | partially_reproduced | Theta 13 labels, alpha 4, beta 5. Alpha plus beta exceeds three under every seed (cell 42). |
| figs3-dbs-theta-left-favored | not_reproduced | Left share 0.454. It is below one half in 4 of 5 seeds (cell 44). |
| discussion-dbs-theta-medial-lateral | reproduced | Cingulate, left pMFG 1 and IFG clusters under every seed with reading (a). There is none in SFG, so reading (b) is partial (cell 46). |
| results-aifg-largest-theta-effects | partially_reproduced | Left aIFG ranks 1 for the DBS effect and 12 of 20 for the task effect (cell 48). |
| fig3g-theta-cluster-timing | reproduced | Mass shares 86.9% and 89.6%, within tolerance under all five seeds (cell 50). The stimulus-locked share is near the upper limit of 87.92%. |
| figs2b-source-oscillations | reproduced | Both curves take both signs, with 15 and 13 zero crossings (cell 52). |
| figs2cd-theta-non-phase-locked | reproduced | Non-phase-locked +1.12 dB, phase-locked +0.10 dB (cell 54). |
| figs4a-dbs-theta-fz | partially_reproduced | Positive theta clusters at −12 to 268 ms and −720 to −286 ms. The 529 to 674 ms cluster fails (q 0.108) and there is an extra alpha cluster (cell 56). |
| figs4a-no-interference-theta-fz | not_reproduced | Response-locked theta cluster, −1000 to −836 ms, q 0.023 to 0.037 under all five seeds (cell 58). The code variant has none. |
| figs4b-resting-theta-unchanged | reproduced | U 7, one-sided p 0.148 (cell 63). Pooled epochs give p 4e-5, but the criterion uses one value per subject. |
| figs4c-resting-theta-per-subject | not_reproduced | Under the Methods epochs and reading (a), OFF is higher in 4 and lower in 1 (cell 65). The code's epochs give 3 and 0, which would be partial. |
| fig3g-dbs-separate-from-interference | not_reproduced | DBS has evoked potential clusters in 7 labels and interference has none (cell 78). |
| figs1-no-eeg-dbs-interference-interaction | reproduced (fragile) | No power cluster under any seed. Right aMFG 1 has an evoked potential cluster in 2 of 5 seeds, and the first seed gives q 0.063 (cell 80). |
| fig4c-dacc-erp-interference | not_reproduced | No significant interference cluster in left dACC. The nearest, 300 to 352 ms, has q 0.220 (cell 68). |
| fig4ef-no-dbs-effect-on-erp | not_reproduced | 9 to 16 significant DBS clusters across seeds, and 7 and 10 in the two model variants (cell 70). |
| fig4g-interference-arousal-only | not_reproduced | No interference cluster in dACC, mCC or SFG in 4 of 5 seeds. DBS and valence have clusters (cell 72). |
| figs5ab-interference-erp-fcz | reproduced | Clusters −708 to −572 and −462 to −226 ms, with no stimulus-locked cluster, under all five seeds (cell 74). |
| figs5cd-dbs-erp-fcz | reproduced | 364 to 468 ms and 6 to 92 ms, p 0.022 each, ON more positive (cell 76). |
| figs7-interference-alpha-beta-timing | partially_reproduced | 12 of 14 clusters lie inside 0.5 to 1.1 s. The other two start at 1128 and 1437 ms (cell 82). See B5. |
| figs6-theta-rt-correlation | not_reproduced | 10 of 10 labels exceed 0.25, and all r are positive in aMFG 2 and aIFG (cell 85). |
| fig5c-theta-madrs-correlation | not_reproduced | r −0.24, p 0.586. The code variant gives r +0.58, p 0.138 (cell 87). |
| fig5d-theta-response-auc | not_reproduced | Area 0.60 against 0.87 ± 0.087. The code variant gives 0.867 (cell 89). |
| fig5ab-rt-change-not-clinical | reproduced | r 0.10, p 0.736, n 14; all trials with a response give p 0.811 (cell 91). |
| fig5eh-hypomania-weak-association | reproduced | Response time r −0.52, p 0.070; theta r −0.08, p 0.879 (cell 93). |

**Blocked claims, checked against the archive.** I queried the file list (368 files) and read the sidecars.
- The tasks are afmsit and rest only.
- The sidecar describes valence and arousal as "Validated" IAPS values. The authors' preprocessing code (cell 1) keeps objective and subjective ratings in separate columns, so the self-reports exist but were not deposited.
- For figs1c, the interference, DBS and trial number terms, and DBS x Interference, do not involve ratings. Cell 27 shows them behaving as claimed, but in models that also contain the norms.
- The other blocked claims have no testable part.

## B. Problems

1. **[affects a conclusion]** Normalization decides several outcomes (`power`; cells 42, 44, 58, 85, 89).
   - The Methods and the authors' code disagree. The notebook takes the Methods as main, as the criterion says, and shows the code as a variant.
   - Under the code variant, five claims change to reproduced: fig3ef, figs3, figs4a-no-interference, figs6 and fig5d.
   - I checked the helper against the authors' Primary notebook, cells 3 and 11, and the variant follows them. The conclusions for these claims should give both results.

2. **[affects a conclusion]** The substitute head models are only weakly tested (`head_surfaces`, `coregister`, `forward`; cells 30 and 38).
   - The substitution is stated and reasonable, because the originals are not deposited.
   - The "coarse" variant changes only the mesh. Skull thickness, scalp threshold and registration were never varied.
   - Failures on source evoked potentials (fig4c, fig4ef, fig4g, fig3g-separate) cannot be assigned to the paper. The same regressions at FCz, which need no head model, reproduce closely.

3. **[affects a conclusion]** The registration of sub-01 is unverified (cell 10).
   - Its digitized fiducials are unusable: the nasion is 25 mm from the ear line, and after fitting the ears land at y 69 to 79, z 47 to 50 mm.
   - The only check is point-to-scalp distance, which cannot detect a rotation over a rounded head.
   - This subject has the largest left aIFG theta change (2.72 dB). Leaving it out does not rescue fig5c (r −0.12), but no cluster result was run without it.

4. **[affects a conclusion]** Two outcomes depend on the permutation seed (cells 40 and 80).
   - fig3d crosses 0.05 with q from 0.024 to 0.068 over ten seeds, and figs1-no-eeg fails in 2 of 5 seeds.
   - figs3 and fig4g each change in one seed. More permutations would settle all four.

5. **[affects a conclusion]** The partial outcome for figs7 is the author's own (cell 82, `judge`).
   - The criterion defines only "reproduced", and the notebook does not state that it added a rule. Read strictly, the claim is not reproduced.
   - The 1.1 s limit is the end of the figure's axis, so the paper's figure could not show the two later clusters.

6. **[does not affect a conclusion]** The EEG regressions use the published norms in place of the subjects' own ratings (`eeg_design`), and section 4 does not say so.
   - Cell 8 reports the missing ratings and cell 19 gives a no-ratings variant for the main response-time model only. There is none for figs1d or the EEG.
   - In the retained trials of the EEG subjects, the norms are uncorrelated with DBS and interference (|r| at most 0.005), so the effect should be small. It could still matter for the borderline results in B4.
   - The valence and arousal terms in cells 31 and 72 do not test the paper's regressors.

7. **[does not affect a conclusion]** The resting-state deviations are not all stated (`rest_epochs`, cell 61).
   - The authors' code applies a projection file where one exists. The snapshot has none, the helper uses the average reference, and the notebook does not mention it.
   - Five of the ten recordings give 54 to 58 epochs, not 60. Recordings last 61 to 106 s where the paper says at least 2 min.
   - This may contribute to figs4c, where small shifts change the counts.

8. **[does not affect a conclusion]** Label and source tests add one to the permutation p-value and sensor tests do not (`cluster_test`, cell 30). This matches the authors' code but is not explained.

9. **[does not affect a conclusion]** The notebook keeps 3821 trials where the paper keeps 3785, and the gap of 36 is unexplained. The outlier variants in cells 19 and 21 keep more trials, not fewer.

10. **[does not affect a conclusion]** `behavior` carries the post-error flag from the last OFF trial to the first ON trial. This marks 2 trials and matches the authors' code.

11. **[does not affect a conclusion]** Two criteria are weak tests.
    - figs2b passes for almost any signed source estimate.
    - figs6 counts correlations above 0.25, which arise by chance in 55% of tests with 8 subjects (cell 85).

**Claims file.** I found no misreading of the paper in the text, or in Supplementary Figures 4, 6 and 7, which I opened.

**Helper tests on synthetic data**
- `gamma_glmm` recovered known coefficients to within about two standard errors.
- `label_courses` matched a direct pca_flip calculation to 5e-7.
- `power` returned 5.8 dB for a 6 dB step.
- `cluster_test` found an injected DBS effect and gave 1 false positive for the DBS term in 40 null runs.

## C. What I could not check

- **Head models and registration.** I did not run the source pipeline. Useful outputs: MRI positions of Fz, Cz and Oz per subject, an overlay of electrodes on the scalp, and cluster tables with sub-01 left out and with a different skull thickness.
- **Borderline cluster tests.** A run with 10,000 permutations for fig3d, figs1-no-eeg, figs3 and fig4g would settle them.
- **Effect of the missing ratings.** Cluster tables for the EEG regressions and the figs1d model without valence and arousal would show it.
- **Trial counts.** A table of exclusions by subject and rule would help locate the 36-trial difference, although the paper gives only the total.
- **Main-text figures.** They are not under `paper/`, so I did not confirm values read only from Figures 3 to 5, including the printed numbers of Figure 5a, 5b and 5e to 5h.
- **Data access.** I did not download the EEG or MRI or re-run the notebook. I did read the small behavior and participants tables through the helper module, to confirm the 4032 and 3821 trial counts and the correlations in B6.
