I checked the analysis rather than taking it on trust. I tested the helper functions on synthetic inputs and queried the archive's API (asset list, file sizes, per-asset metadata). I could not check the duplicate-free female BLA–mPFC numbers or anything inside the NWB files, because I did not open any of them.

**A. Outcomes (61 claims in the claims file; the notebook tests 26 and treats 35 as blocked)**

| Claim | My outcome | Reason |
|---|---|---|
| fig1c, fig1-threeway, fig1d, fig1e, ed1c, ed1d, ed1e, ed1g, ed1i, ed1l, ed1n, ed1r (12) | blocked, data_missing | The asset list has only cued-2BC imaging, social imaging, patch clamp and mp4 files (cell 2). There are no home-cage 2BC licks, rank tables or blood alcohol values, so no part is testable. |
| fig2c-male-blampfc-excitability-up | partially_reproduced | With all 66 cells, the interaction holds and Sidak tests are significant at 120–180 pA (cell 28). The paper's n (21 cells / 7 mice) is exactly the 2022 group-housed subset (cell 24). On that subset there is no significant Sidak step and, at −20 mV, isolated cells fire more at only 13 of 26 steps. |
| fig2d-female-blampfc-excitability-down | blocked, data_missing (provisional) | Only 3 of 14 isolated female cells give a usable voltage trace (cells 22, 24). The block may be partly wrong; see B3. |
| fig2e-female-higher-baseline-excitability | partially_reproduced | The interaction p is about 1e-90. But the curves cross: females fire up to 7 fewer spikes at 400–500 pA, and under the −20 mV reading females fire more at only 12 of 26 steps (cell 32). The criterion needs "most steps" under both spike readings. |
| fig2-threeway-sex-current-housing | blocked, data_missing | Needs the isolated female cells (same issue as fig2d). |
| supt1-male-input-resistance-up | partially_reproduced | p = 0.002 with all cells, but p = 0.0502 / 0.0505 on the 2022 subset that matches the paper's sample (cell 36). |
| supt1-female-input-resistance-threshold | blocked, data_missing | Same as fig2d. |
| ed2e-nonspecific-bla-excitability | not_reproduced | Interaction p = 0.02 at 0 mV but p = 0.88 at −20 mV (cell 34). The criterion requires both spike readings. |
| ed2bcd-nonspecific-bla-no-rank | reproduced | No rank effect, interaction or housing effect reaches p < 0.05 (smallest p = 0.083; cell 38). |
| ed3c-male-rank-blampfc-excitability | partially_reproduced | Interaction p < 1e-12 and rank 1 has the lowest mean. Tukey shows rank 1 below rank 3 at 360–500 pA but never below rank 2 (cell 40). |
| ed3d-female-rank-blampfc-none | reproduced | All p ≥ 0.53 (cell 42). The sample is 16 cells, against 18 in the paper. |
| ed4ef, ed4gm, ed4kl | blocked, data_missing | There is no optogenetic behaviour cohort or pose file. All mp4s belong to imaging sessions. |
| ed5c-grin-no-effect-licks | blocked, data_missing | There are no baseline home-cage licks for unimplanted mice. |
| ed5d-cue-response-modest | not_reproduced | The peak is below 0.5 but comes at 2.9 s, and the mean over the last 0.5 s of the cue is 0.316 against a peak of 0.363 (BLA–mPFC: 0.112 against 0.129), with both baselines (cell 46). The response rises through the cue and never falls back. |
| fig3f-blampfc-distinct-clusters | partially_reproduced | The chi-square has p < 0.05 under all readings and both spans (cell 48). But the cut always gives only 2 clusters, so the statement's "several functional clusters" fails. The difference rests on 19–46 nonspecific neurons in a cluster that holds no BLA–mPFC neurons, which is plausibly a cohort 9 trace artefact (B1). |
| ed5ef-alcohol-water-nonoverlapping | reproduced | The overlap is 0–0.33 of the smaller excited set in every reading (cell 50). The BLA–mPFC excited sets are only 4–8 neurons. |
| fig3h-nonspecific-decoding-85, fig3h-blampfc-decodes-better, ed6b-decoding-above-chance | blocked, other | Under the notebook's reading of decoding-eligible bouts, only 1–2 mice per population have 5 or more eligible bouts of each liquid (cell 52). The block is reasonable, but no alternative bout reading was tried and `decode` was never run (B7). |
| fig3k-blampfc-response-predicts-bouts | not_reproduced | r is negative in every reading (−0.43 to −0.60, r² 0.18–0.36, p ≥ 0.16; cell 55). With all 11 mice, r = −0.13. |
| fig3ijl-no-other-correlations | reproduced | All corrected p ≥ 0.31 (cell 57). Power is low (7–9 mice). |
| ed6ij-cue-responses-no-correlation | reproduced | p = 0.11–0.56 (cell 59). For BLA–mPFC, r = 0.66 with n = 7, so this absence is weak evidence. |
| ed6k-bout-duration-not-number | reproduced | r² = 0.019, p = 0.68 over 11 mice (cell 61). |
| ed6cd-rank-stratified-correlation | blocked, data_missing (unverified) | The notebook reads `subject/description` for imaging files but never prints it (B9). |
| fig4e, fig4cd, fig4hi, fig4g | blocked, data_missing | There are no ChR2/eYFP 2BC licks in the dataset. |
| fig5b-isolation-increases-mpfc-alcohol | not_reproduced | Isolated is above group-housed in all readings. One-sided p is 0.017–0.024 with first-bout matching but 0.08–0.33 with random matching, and 0.24–0.51 over the extra seeds (cell 65). The required readings disagree. |
| fig5c-isolation-no-water-change | reproduced | Two-sided p ≥ 0.35 in all readings (cell 67). |
| fig5d-isolation-decreases-mpfc-sucrose | not_reproduced | The only pass is nonstimulated trials, gap/random, with the claim's seed (p = 0.008). First-bout matching gives p = 0.35, all-trials gives p ≥ 0.15, and the four extra seeds give p = 0.10–0.47 (cell 69). |
| ed7-mpfc-responses-stable | blocked, data_missing | The asset list has no repeated group-housed sessions 2–3 weeks apart. The 13b sessions are alcohol, sucrose, then isolation; the social sessions span isolation. |
| fig6c-stim-increases-mpfc-alcohol-gh | not_reproduced | One-sided p is 0.13–0.37 (cell 72). Extra seeds give 0.04–0.37, so the random reading is unstable. |
| fig6de-stim-fewer-alcohol-inhibited | not_reproduced | The inhibited percentage does not fall (two-sided p ≥ 0.51, one-sided ≥ 0.25; cell 74). Only 5 of 6 mice enter. |
| fig6f-stim-decreases-mpfc-alcohol-si | not_reproduced | Stimulated responses are higher than nonstimulated, the wrong direction (one-sided p ≥ 0.77; cell 76). |
| fig6gj-stim-no-water-effect | reproduced | All two-sided p ≥ 0.06 (cell 78). |
| fig6k-stim-decreases-mpfc-sucrose-gh | not_reproduced | One-sided p is 0.22–0.63 (cell 80). |
| fig6lm-stim-fewer-sucrose-excited | reproduced | Under both gap readings (M2's main), excited % falls (p = 0.006 / 0.0006) and inhibited % is unchanged (p ≥ 0.155). Onset/random fails (p = 0.46), but the claims file names the onset reading as a variant only (cell 82). |
| fig6n-isolation-occludes-sucrose-effect | reproduced | p ≥ 0.086 in all readings (cell 84). One extra seed gives 0.048. |
| ed8n-stim-fewer-sucrose-inhibited-si | not_reproduced | The criterion is two-sided: p = 0.09 and 0.18 under the gap readings (cell 86). |
| ed8op-stim-no-alcohol-proportions-si | reproduced | All p ≥ 0.19 (cell 88). Only 4 of 5 mice enter. |
| fig6q-nphr-decreases-alcohol-bouts | blocked, data_missing | There is no NpHR behaviour cohort in the dataset. |
| ed9c-coregistered-fraction | not tested; should not count as blocked | The social files hold ImageSegmentation footprints (cell 3). Co-registration can be run; "not run" is not a block reason. |
| ed9e, ed9fg, ed9hi, ed9k-o, ed9q | blocked, other | There is no interaction annotation or pose data. The 24 behaviour videos exist, but the SLEAP model and UMAP pipeline are not shared. |

**B. Problems**

1. **[affects a conclusion]** Cohort 9 traces (cells 12, 18, 44, `zscore_snippets`). The Methods state that CNMF-E was run "without non-negative constraints", but cohort 9 traces have a minimum of exactly 0. With the same z-score, cohort 9 shows 70.6% "responsive" neurons at bout onset against 0.9% in cohort 10 (cell 18). Even with the 1% floor, which is the author's own rule, 20% of nonspecific windows have no defined z and the largest |z| is still 387. All nonspecific-BLA results (fig3f, ed5d, ed5ef, fig3ijl, ed6ij) mix two trace types, and no variant excluding cohort 9 was run.
2. **[affects a conclusion]** Cell selection for the patch-clamp claims (cells 24, 25, 28, 36). The paper's Fig. 2c sample (21 cells / 7 mice) is exactly the 2022 subset, yet the author made "all cells" the main reading. On the paper-matched subset, fig2c loses its post hoc result and supt1-male gets p = 0.0502. The 2024 cells fit Extended Data Fig. 3c, the rank experiment, instead.
3. **[affects a conclusion]** Female cells read as "no voltage" (`read_cell`, cell 22). The loader takes the first acquisition series with data. From the API: the flat files of M2.2, M4.2 and M4.3 (females) are about 62 MB, the same size as the usable 2024 male files, and about twice the 31.6-MB files. That suggests they hold a second series, possibly the primary Vm. The notebook never lists all acquisition series per file, so the fig2d / threeway / supt1-female blocks may be partly avoidable (up to 3 more isolated cells from 2 more mice).
4. **[affects a conclusion]** Neuron curation was ignored (cells 11, 14). The files hold 2 to 3 times the paper's neurons (mPFC group-housed alcohol: 748 against 240; BLA: 1113 against 540). The Methods say neurons were visually curated. The notebook never checks PlaneSegmentation for an accepted/rejected column and does not state how it handles the mismatch, so every imaging claim uses an uncurated population.
5. **[affects a conclusion]** Random bout matching uses a single draw (`matched`, cells 65, 69, 72). Outcomes flip with the seed (fig6c one-sided p from 0.04 to 0.37; fig5d passes only with the claim's seed). Averaging over many draws would give a stable estimate of this reading. Under my grading this does not change any outcome, because the "first" reading fails for fig5d and fig6c anyway.
6. **[affects a conclusion]** Sidak post hoc tests (cell 26, `excitability`) use separate unpaired t-tests, not Prism's pooled-error test, which is more powerful. This is the author's choice and is stated. On the paper-matched fig2c sample, whether any step is significant could depend on it.
7. **[affects a conclusion]** Decoding (cells 51 and 52). The eligibility count requires `has_window`, which needs 5 s before and 10 s after each bout and is not needed for decoding. It also requires a 2-s gap both before and after each bout, and the bout-duration measure is a reading. No other bout reading was tried and `decode` was never run, not even on the mice that qualify. I checked `decode` on synthetic data: about 0.98 accuracy with a signal, about 0.55 without, and shuffled controls behave correctly.
8. **[affects a conclusion]** fig3f cluster cut (cell 48). Read literally, the claims-file rule picks k = 1, because the whole set is already nonresponsive. The notebook starts at k = 2, which is a stated deviation, and every reading stops at 2 clusters. This is a defect in the claims file's criterion, which I am reporting without correcting.
9. **[affects a conclusion]** Imaging-file rank (`read_session` reads `subject/description` into `cage_mouse`). It is never printed, so the ed6cd block ("no ranks of imaged mice") is unverified.
10. **[does not affect a conclusion]** The 50-lick exclusion (cell 14) applied to the session's licks gives 9 nonspecific mice against the paper's 10. The paper's BLA counts (10 and 11) match the file counts with no exclusion, so the rule may not apply to session licks. The fig3k variant with all 11 mice still gives a negative r.
11. **[does not affect a conclusion]** Two sessions are exactly 65,535 frames long, the uint16 maximum (13b-M1-2 isolated sucrose is used). The shifted-onset alignment check (cell 18) covers only 4 sessions, and `t0` is read but never printed or subtracted in `snippets`.
12. **[does not affect a conclusion]** That trial code 4 means stimulation is taken from the series comment. Cell 17 shows that the comment's meaning for code 1 is wrong in about half the mice, and cohort 16 (BLA imaging, no stimulation in the paper) also has code-4 trials. This was never checked against the data.
13. **[does not affect a conclusion]** The intro table (cell 0) says 8 of the 10 patch claims were tested; the count is 7. The z-score floor and the spike hysteresis are author choices, both stated. `mixed_anova` matches pingouin for the between-group and interaction F tests in a synthetic check; its level main effect differs, but that effect is not used.

**C. Could not check, and the output that would settle it**

- Whether the flat female files hold a usable voltage series: print every `acquisition` key and its unit and range for those 13 files.
- Whether curated-neuron flags exist: print the PlaneSegmentation column names, and any accepted/iscell counts, per session.
- Which neurons make up the fig3f responsive cluster: crosstab of cluster by cohort, and the outcome with cohort 9 excluded.
- Rank in imaging files: print `cage_mouse` for the 11 cohort 16 mice.
- Random-matching stability: report the mean response over, say, 200 draws per neuron for fig5b, fig5d and fig6c.
- Paper-matched patch analysis: Prism-style pooled-error Sidak tests on the 2022 subset for fig2c, and Supplementary Table 1 values (not in the text read).
- Decoding feasibility: eligible-bout counts without the `has_window` requirement and with a before-only 2-s gap, and a `decode` run on the mice that qualify, for information.
- Clock alignment: `t0` and the shifted-onset contrast for the two 65,535-frame sessions.
