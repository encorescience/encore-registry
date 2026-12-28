Every seed-0 outcome below uses the first reading listed in the claims file, unless a row names another. All 61 claims are covered: 57 tested and 4 blocked. My outcomes are 43 reproduced, 9 partially reproduced, 5 not reproduced and 4 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1e-trials-per-block | reproduced | 61.74 for blocks ended by a switch (61.9 ± 0.33). Counting all blocks gives 58.66, outside tolerance. |
| fig1f-switches-per-session | reproduced | 6.91 ± 0.29, identical to the paper. |
| fig1g-both-stimuli-influenced | reproduced | SF4 0.680 vs 0.230 and other SFs 0.528 vs 0.438, both p = 0.002. |
| fig1h-decision-boundary-shifts | reproduced | Lower in 10/10 mice, p = 0.002, in all four fits. |
| fig1j-trials-to-reverse | reproduced | 6.43 under S3(a) (6.41 ± 0.42). S3(b) gives 4.21, outside. |
| fig2bc-gamma1-positive | reproduced | p = 0.002 in both periods; smallest value 3.1. |
| fig2bc-alpha1-not-different | reproduced | p = 0.23 and 0.49, as in the paper. |
| fig2bc-alpha2-stable-only | reproduced | Stable +0.212, p = 0.0098; switching p = 0.70. |
| fig2bc-gamma2-positive | reproduced | p = 0.037 and 0.002. |
| fig2bc-beta-switching-only | reproduced | Switching p = 0.002; stable p = 0.49. |
| fig3a-stable-only-gamma1-needed | reproduced | Only model 6 is lower (p = 0.002); the others have p ≥ 0.19. |
| fig3b-switching-beta-gamma1-gamma2-needed | reproduced | Models 5, 6 and 7 are lower: p = 0.0137, 0.002, 0.0371. |
| fig3ab-model4-beats-full | not_reproduced | p = 0.49 (stable) and 0.77 (switching). Neither holds under any seed, scale or fold variant. |
| fig3f-rl-worse-switching | reproduced | p = 0.002 (RL start a) and 0.0195 (b). |
| fig3e-rl-equal-stable | not_reproduced | RL is worse under both starts: p = 0.002 and 0.037. The size under (b) is small, −0.0019 log units per trial. |
| fig3gh-model4-best-most-mice | not_reproduced | Stable: model 5 leads model 4, 4 to 3. Switching: model 2 leads 4 to 3, or ties 3-3-3 under RL (b). |
| fig3s1ef-dc-models-beat-rl-all-trials | reproduced | Both p = 0.002 under every start. |
| fig3s1g-model4-wins-all-trials | not_reproduced | Model 2 is best for 4 mice, model 4 for 3. At best model 4 ties (DC start b, likelihood scale). |
| fig3s2b-simulated-reversal | reproduced | S3(a): model 1 7.49 > actual 6.43; model 4 6.77, p = 0.0645. S3(b) fails, but its fits are invalid (B4). |
| fig3s2d-simulated-boundary | partially_reproduced | Log SF, free asymptotes: three of four comparisons agree; model 4 high-boundary differs (p = 0.0039). All four agree with linear SF, free (B3). |
| fig3s3-performance-asymmetry | reproduced | Actual gap 0.055 (low) vs 0.123 (high). Both models show the stated pattern in every seed and reading. |
| fig3s4to6-parameter-recovery | partially_reproduced | All-trial fits 5/8 (63%), period fits 13/16 (81%). The other four seeds pass 75% on both. |
| fig3ij-model4-gamma2-positive | reproduced | p = 0.0137 and 0.002. |
| fig3s7-history-bias-switching | reproduced | +0.078 vs −0.108, p = 0.002 with the same-period baseline. The sign reverses with the whole-block baseline (B2). |
| fig3k-gamma2-predicts-reversal | reproduced | r = −0.722, p = 0.018. S3(b) gives −0.860, outside tolerance. |
| fig4b-cno-reduces-firing | blocked (data_missing) | No recording around a CNO injection is deposited. |
| fig4d-m2-switching-impaired | partially_reproduced | Correct rate is lower (Sidak p = 0.0315). Latency passes only as the mean of correct trials (p = 0.033); the other three readings give 0.10 to 0.20. |
| fig4c-m2-stable-unaffected | reproduced | Correct rate p = 0.93; mean latency p = 0.17 and 0.43. With median latency p = 0.009 and 0.019, which would be partial. |
| fig4-m2-slower-reversal | partially_reproduced | S3(a): means 5.43 and 6.83 are within tolerance, but p = 0.1055. S3(b): p = 0.0137, but both means are outside. |
| fig4s2b-egfp-performance-unaffected | reproduced | p = 0.95 and 0.34. |
| fig4s3-m2-no-general-deficit | reproduced | All measures and readings have p ≥ 0.16. |
| fig4eg-m2-stable-model-unchanged | reproduced | Parameters p ≥ 0.0645; DC treatment p ≥ 0.13. Model 4 treatment × trial is borderline at 0.0501. |
| fig4ef-m2-gamma1-unchanged | reproduced | p = 0.065, 0.084, 0.56, 0.32. |
| fig4f-m2-gamma2-reduced | reproduced | p = 0.0195 and 0.0137. |
| fig4s4-m2-history-bias-reduced | reproduced | Difference 0.245 → 0.172; smaller with CNO in all four readings. |
| fig4h-m2-slows-dc | partially_reproduced | Model 4 passes on treatment (p = 0.026; change 1.99 → 1.75). Model 1 has p = 0.042, but DC moves slightly more with CNO (1.925 vs 1.891). No interaction is significant. |
| fig4s5-gamma2-change-recovered | reproduced | p = 0.0098 and 0.0273. In two of the other four seeds one model misses (p = 0.0645). |
| fig4s2ef-egfp-model-unchanged | reproduced | All p ≥ 0.094. |
| fig4s6s7-mpfc-ofc-performance-unaffected | reproduced | All p ≥ 0.16 in both regions. |
| fig4s7d-ofc-more-trials-per-block | reproduced | Closed blocks 77.75 → 79.50. This is weak: 3 of 9 mice, p = 1.0, and it vanishes when all blocks are counted (−0.08). |
| fig4s6s7-mpfc-ofc-model-unchanged | partially_reproduced | OFC is unchanged. mPFC switching gamma1 changes (p = 0.006 and 0.011), as does model 4 beta (0.040). |
| fig5s2-recording-mice-strategy | partially_reproduced | gamma1, gamma2 and model 4 > RL all hold (p = 0.001). Model 4 is best for only 1 and 2 of 11 mice. |
| discussion-win-shift-alpha1 | reproduced | −0.209, p = 0.0137; −0.494, p = 0.001. |
| fig5s3-recording-mice-history-bias | reproduced | Both periods p = 0.001 under S8 (a, c). No other reading holds in both periods (B2). |
| fig5s4-hemispheres-equal | blocked (metadata_insufficient) | No hemisphere label is deposited. |
| fig5k-choice-preference-correct-wrong | partially_reproduced | r = 0.272 and 0.209, both p < 0.05, both outside the 10% tolerance. n = 150, not 113. |
| fig5l-choice-history-correlated-correct | reproduced | r = −0.830 and −0.872, both within tolerance. |
| fig5s5-correlation-each-hemisphere | blocked (metadata_insufficient) | No hemisphere label, but see the note below. |
| fig5s6ab-correlation-all-bins | reproduced | 35/35 bins in both periods. |
| fig5s6cd-earlier-trial-not-coupled | not_reproduced | 0/35 bins have p ≥ 0.05 in either period; r runs from −0.30 to −0.90. |
| fig5m-not-correlated-wrong | reproduced | r = 0.05 (p = 0.64) and 0.12 (p = 0.23). |
| fig5s7-ipsi-contra-not-correlated | blocked (metadata_insufficient) | No hemisphere label. |
| fig6a-choice-switching-over-stable | reproduced | 0.701 vs 0.673, p = 6.5e-12. The effect is small (B1). |
| fig6a-choice-correct-over-wrong | reproduced | 0.673 vs 0.559 and 0.701 vs 0.637. |
| fig6b-history-switching-over-stable | reproduced | 0.872 vs 0.804. |
| fig6b-history-correct-over-wrong | reproduced | 0.872 vs 0.765. |
| fig6ce-choice-accuracy-rises | partially_reproduced | Three of four conditions pass. Correct switching has r = 0.19, p = 0.35, and fails in every seed. |
| fig6c-choice-switching-around-onset | reproduced | 2 of 2 bins are in the window, but it rests on only 1 to 3 bins per run. Stable is higher in several bins near Go. |
| fig6fh-history-peaks-at-entry | reproduced | Peaks at −650 to −675 ms in all four conditions. One seed puts correct stable at −25 ms. |
| fig6f-history-switching-entry-and-go | reproduced | 5 of 8 entry bins and 4 of 7 bins after Go. |
| fig6gh-history-correct-over-wrong-late | reproduced | Holds in both periods and both windows. The switching margin to Go is thin (0.089 vs 0.099). |

**Blocked claims, checked against the archive.** The Dryad API lists one file for version 74099, `Shared_data.zip`. Its SHA-256 is the one hard-coded in the helper module. The usage notes describe only "Behavior" and "Recording" and mention neither hemisphere nor CNO recordings.
- **fig4b:** nothing can be tested.
- **fig5s5:** partly testable without labels. The result holds in 99.9% of 955 hemisphere assignments, assuming one hemisphere per mouse. I would call it blocked but strongly supported.
- **fig5s4 and fig5s7:** these depend on the assignment (0.435 and 0.159 of assignments), so they stay blocked.

## B. Problems

1. **[affects a conclusion]** Decoding p-values, cells 133–141.
   - They treat resamples of the same neurons as independent, as the paper and the criterion do.
   - I ran `_decode` on 12 simulated populations of 100 neurons with no signal. Mean accuracy ranged from 0.44 to 0.59 between populations.
   - The 0.028 gap in fig6a-choice-switching-over-stable is therefore within neuron-sampling noise. Its leave-one-mouse-out range is +0.009 to +0.063.
   - The outcome stands under the criterion, but it is not evidence at the population level. No shuffled baseline is shown.
2. **[affects a conclusion]** S8 baseline, cells 64 and 117.
   - The Methods wording, "all reversing-stimulus trials in the low-boundary (high-boundary) block", literally favors reading (b), which gives the opposite sign in the switching period.
   - I simulated choices with recovery after the switch but no history effect. Reading (b, c) gave −0.16/+0.15 in switching and +0.08/−0.07 in stable. Reading (a, c) gave about 0 in both.
   - Reading (a, c) is therefore the sound one, and the failures under (b) are artifacts. The outcomes of fig3s7 and fig5s3 depend on this choice.
3. **[affects a conclusion]** Boundary fit, `BOUNDARY_READINGS` and cell 72.
   - The asymptote ranges (0–0.5 and 0–0.05) are the author's assumption, and they are stated as such.
   - fig3s2d changes from partial to fully reproduced with linear SF and free asymptotes.
   - The four extra seeds were run only for "log, free", so the stability of that match is unknown. Under "log, free", seed + 2000 also matches fully.
4. **[affects a conclusion]** `trials_to_reverse`, cells 70 and 84.
   - It accepts crossings before trial 1 or far outside the data. Examples are simulated means of −1.48 and −4.09, a saline mouse at −6.6 and a CNO mouse at 48.46.
   - "No crossing 0" counts only NaN, so it hides these cases.
   - Reading (b) is not usable for fig3s2b, and its means are not usable for fig4-m2-slower-reversal.
5. **[affects a conclusion]** Latency and the Sidak error term, cells 78–82.
   - The fig4d latency result needs both correct-only means and the residual error term. With that latency, pooled error gives p = 0.068 and paired tests 0.12.
   - The correct rate also fails with paired tests (0.113).
   - The omnibus effects are not significant (treatment p = 0.093, interaction p = 0.098).
6. **[affects a conclusion]** Neuron selection, cell 12.
   - The stated rule gives 150 and 96 neurons, not 113 and 72, and the cause is not found.
   - fig5k is sensitive to it: stable r is 0.27 at 10 trials, 0.31 at 12 and 0.40 at 15. The partial outcome may reflect a different neuron set.
7. **[affects a conclusion]** Choice and history are confounded by block type, cells 118–127.
   - In correct trials, 78–92% of the history labels agree with the choice.
   - My simulated neurons that code only choice gave r ≈ −0.9 for both the last stimulus and the one before last.
   - So the fig5l correlation does not show separate history coding, and the fig5s6cd failure is what the task structure predicts.
   - Restricting to trials preceded by SF4 gives 14/35 (stable) and 24/35 (switching) non-significant bins. That would be partial, but it is not the paper's stated method.
8. **[affects a conclusion]** Seed dependence.
   - fig3s4to6 is partial under the deciding seed and reproduced under the other four.
   - fig4s5 is reproduced under the deciding seed and partial under two others.
9. **[does not affect a conclusion]** Model ranking, cell 55. Some best-versus-second margins are as small as 3e-5 log units, so the counts are fragile. Model 4 still never leads in both periods.
10. **[does not affect a conclusion]** Deposited data differ from the Methods.
    - 28.7% of Figure 1 switches came below 7 of 10 correct (cell 9).
    - Seven of 13 EGFP mice saw the other SF set (cell 10).
    - The frequent-stimulus share is about 85%, not 90%, in the recorded, mPFC and OFC groups (cell 11).
    - The fixed starting DC (70% / 30% or 20% correct) is therefore only approximate.
11. **[does not affect a conclusion]** Seven unit pairs still meet the paper's duplicate rule, one with both units selected for choice (cell 14). They are reported but not removed, contrary to S9.
12. **[does not affect a conclusion]** Warm-started folds use the full-data optimum, including held-out blocks, as the starting point. Cell 7 shows a change of at most 2.4e-5 in CV log likelihood.
13. **[does not affect a conclusion]** M2 saline switching gamma1 has an outlier mouse at 29.77 (cell 94), so the group mean of 6.27 is misleading. The signed rank test is unaffected.

**Helper checks.** These passed on synthetic input:
- trial codes, periods, and previous and two-back stimuli
- DC and RL likelihoods and gradients against independent code
- starting DC values and block-balanced folds
- exponential and psychometric fits
- repeated-measures ANOVA against statsmodels
- SVM against scikit-learn (0 of 300 predictions differ)

**Claims file.** Every quote is in the paper's text, and I found no misreading that changes a test. The choice of S8 baseline deserves the note in B2.

## C. What I could not check

- **Loading and raw values.** I did not open the zip. A printed sample of raw codes, latencies and file names beside the parsed table would help.
- **The cause of 150 vs 113 neurons.** A per-neuron table of the smallest group size, peak rate and sessions tracked would help.
- **fig4h.** Only the start-to-end change is printed. DC at each of the 15 trials by treatment would show whether model 1 is slower midway.
- **fig3s2d.** All four boundary fits under all five seeds would settle its stability.
- **Fits at a bound.** Counts are given per group only. A breakdown by mouse, model and parameter would show whether any median sits at a limit.
- **Decoding.** Accuracy with shuffled labels and a bootstrap over neurons or mice would test the small differences.
- **Figure-only results.** No figures or eLife source data were supplied, so the paper's per-mouse values and marked time bins could not be compared.
- **Protocol documents.** `docs/protocol.md` and `docs/archives/` were not in the directory. I worked from your instructions and the claims file.
