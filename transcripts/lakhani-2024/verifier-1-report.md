# Verifier report, round 1: Lakhani et al. 2024 on DANDI:001171

The claims file holds 52 claims, and the notebook treats all 52 as tested. My outcomes are 19 reproduced, 8 partially_reproduced, 25 not_reproduced and 0 blocked.

## A. Outcomes

All unit-based outcomes rest on a substitute spike sort (B1). Cell numbers are 0-based notebook cell indices.

| Claim | Outcome | Reason |
|---|---|---|
| session-label-link | reproduced | Cell 11: 62 of 62 mice match on trial count, whisker, velocity, onset (0.0 ms) and age. I re-read 5 files from the archive: trial counts, whiskers and onsets were identical. |
| fig1c-rs-fs-boundary | partially_reproduced | Cell 25: the curves cross at 0.719–0.751 ms, within tolerance. Overlap is 25.4–25.6% (unit area) or 12.6–12.8% (weighted), against a limit of 12.5%. The weighted reading misses by only 0.1–0.3 points. |
| overlap-units-robust | partially_reproduced | Cell 27: 3 of 4 comparisons keep their significance. Fig 5H goes from p = 0.0598 to 0.0086. All four keep their direction. |
| fig2a-spontaneous-same-p16 | reproduced | p = 0.082. Fragile: it flips with L5/6 moved 40 µm lower, and see B2. |
| fig2b-overall-vrc-lower-ko-p16 | reproduced | Main effect p = 0.003. KO is lower at all six velocities, under every reading. |
| fig2c-responsive-vrc-same-p16 | not_reproduced | Main effect p = 0.020, KO lower (n = 12 and 18). |
| fig2d-proportion-lower-ko-p16 | reproduced | 71% against 53%, p = 0.23. Power is only 0.16. |
| figs1a-any-whisker-lower-ko-p16 | not_reproduced | 77% against 56%, p = 0.096. Right direction, power 0.50. |
| figs2a-bw-vrc-same-p16 | not_reproduced | Main effect p = 0.021, KO lower. |
| fig3a-wt-spontaneous-decrease-p16 | reproduced | p = 0.008, WD lower, in all variants. See B2. |
| fig3b-wt-overall-vrc-increase-p16 | not_reproduced | Main effect p = 0.64, mean difference −1.25 Hz, no velocity significant. |
| fig3c-wt-responsive-vrc-increase-p16 | not_reproduced | Main effect p = 0.17. The significant velocities (587, 797) go the other way. |
| fig3d-wt-recruitment-p16 | not_reproduced | 71% to 83%, p = 0.31. Power 0.61; the WT baseline is far above the paper's 45%. |
| fig3e-ko-spontaneous-decrease-p16 | not_reproduced | p = 0.16. The KO WD median is lower (0.24 against 0.45 Hz). See B2. |
| fig3f-ko-overall-vrc-increase-p16 | reproduced | Main effect p = 0.013, higher at 195–797 deg/s. Only partial with the all-cells Tukey family. |
| fig3g-ko-responsive-vrc-increase-p16 | partially_reproduced | Main effect p = 0.096. Tukey is significant at 195 and 326. |
| fig3h-ko-recruitment-p16 | partially_reproduced | p = 0.105, but 53% and 76% are outside 34±3.4 and 49±4.9. |
| fig3dh-ko-wd-recruits-less-p16 | not_reproduced | 76% against 83%, p = 0.57. The KO WD share is out of tolerance. |
| fig3bf-ko-increase-smaller-p16 | not_reproduced | (a) p = 0.93. (b) KO +5.9 Hz against WT −1.25 Hz. |
| fig4a-spontaneous-same-p21 | reproduced | p = 0.54. |
| fig4b-overall-vrc-shape-p21 | not_reproduced | Interaction p = 0.054, main effect p = 0.36, no low velocity significant. Close to partial. |
| fig4c-responsive-vrc-low-velocities-p21 | partially_reproduced | Interaction p = 7e-5. KO is lower at 195 and 326, but also at 456 (p = 0.025). It becomes reproduced with per-velocity error (B3). |
| table1-threshold-higher-ko-p21 | not_reproduced | (a) 308 against 408, both within 10%, but U p = 0.17 and t p = 0.30. (b) goes the opposite way. |
| table1-threshold-same-p16 | partially_reproduced | (a) p = 0.16. The WT mean is outside tolerance under both unit readings. |
| table1-threshold-lower-wt-wd-p16 | not_reproduced | p = 0.43 (a) and 0.48 (b). |
| table1-threshold-lower-ko-wd-p21 | not_reproduced | (a) both means are within 10%, but p = 0.53. (b) p = 0.40. |
| fig4d-proportion-same-p21 | reproduced | 23% against 28%, p = 0.61. |
| fig5a-wt-spontaneous-decrease-p21 | not_reproduced | p = 0.49, medians 0.42 and 0.46 Hz. |
| fig5b-wt-overall-vrc-increase-p21 | not_reproduced | Main effect p = 0.18, no velocity significant. Direction is right (+2.05 Hz). |
| fig5c-wt-responsive-vrc-same-p21 | reproduced | Main effect p = 0.65, nothing significant with pooled error. Per-velocity error gives p = 0.0002 at 0 deg/s, which would make it partial. |
| fig5d-wt-recruitment-p21 | not_reproduced | 23% to 36%, p = 0.15, with power 0.81. Only 3 WT WD mice. |
| fig5e-ko-spontaneous-same-p21 | reproduced | p = 0.12. Flips in two variants and with RS above 0.80 ms. See B2. |
| fig5f-ko-overall-vrc-increase-p21 | reproduced | Main effect p = 0.002, higher at 195–797. Holds in every reading and variant. |
| fig5g-ko-responsive-vrc-increase-p21 | partially_reproduced | Main effect p = 0.10. Only 326 is significant (p = 0.031), and that is lost with per-velocity error (p = 0.067). |
| fig5h-ko-recruitment-p21 | reproduced | 28% to 46%, p = 0.0598. Very fragile, since the difference exceeds the paper's own. |
| fig5-ko-wd-weaker-low-velocities-p21 | not_reproduced | Best reading: KO WD is higher at 326 and significantly higher at 587. Partial with responsive units only. |
| fig5bf-ko-increase-smaller-p21 | not_reproduced | (b) KO +4.79 Hz against WT +2.05 Hz. (a) KO WD is not lower. |
| fig6a-fs-overall-vrc-ko-p16 | partially_reproduced | KO is lower at all six velocities, but significantly so (main effect p = 0.013). |
| fig6b-fs-proportion-ko-p16 | reproduced | 65% against 40%, p = 0.058. Borderline; three variants change it. |
| fig6c-fs-wt-overall-vrc-increase-p16 | not_reproduced | WD is lower, by −6.8 Hz. |
| fig6d-fs-wt-recruitment-p16 | not_reproduced | 65% to 58%, p = 0.59. |
| fig6e-fs-ko-overall-vrc-increase-p16 | not_reproduced | p = 0.29, no velocity significant. |
| fig6f-fs-ko-recruitment-p16 | reproduced | 40% to 53%, p = 0.24. |
| figs1b-wt-any-whisker-same-p16 | reproduced | 77% to 83%, p = 0.59. |
| figs1cf-ko-any-whisker-same | not_reproduced | p = 0.011 at P16 and 0.034 at P21. |
| figs1d-any-whisker-same-p21 | reproduced | 36% against 35%, p = 0.91. |
| figs1e-wt-any-whisker-increase-p21 | reproduced | 36% to 55%, p = 0.018, in all variants. |
| figs2b-wt-bw-vrc-increase-p16 | not_reproduced | Main effect p = 0.17, WD lower. |
| figs2c-ko-bw-vrc-same-p16 | reproduced | Main effect p = 0.60, no velocity significant. |
| figs2d-bw-vrc-low-velocities-p21 | not_reproduced | Main effect p = 0.89, interaction p = 0.92. |
| figs2e-wt-bw-vrc-same-p21 | reproduced | Main effect p = 0.33, no velocity significant. |
| figs2f-ko-bw-vrc-increase-p21 | not_reproduced | Main effect p = 0.55, no velocity significant. |

## B. Problems

1. **[affects a conclusion] The units are not the paper's (cells 19–21, `wd.sort_session`, `_split`, `_merge`).**
   - An automatic sort replaces Kilosort 2.5 plus Phy curation. This is disclosed.
   - It yields 125 L5/6 RS units at P16 against the paper's 381, and 317 at P21 against 497.
   - The unit mix also differs. P16 KO in a barrel has 34 RS and 50 FS units, against the paper's 119 and 37.
   - P16 WT responsiveness is 71%, against 47%, which leaves little room for the claimed increase.
   - "Not reproduced" at P16, and for the FS claims, therefore cannot separate a failed finding from a different unit sample. Conclusions should say so.

2. **[affects a conclusion] The spontaneous rate uses the wrong trials (`unit_table`, `spont=pre.mean()`; cell 19).**
   - The criterion and `spont_firing_rate.m` use the 1 s before every deflection of the recording. The notebook uses step 3 only.
   - From the label file, step 3 is a median 66% of a day's deflections.
   - Mouse 230301 is measured on step 1 and step 2 instead, so mice are not treated alike.
   - The departure is not flagged. It bears on fig2a, 3a, 3e, 4a, 5a and 5e, most of all on fig2a (p = 0.08) and fig5e (p = 0.12).

3. **[affects a conclusion] The error term of Tukey's comparison is the author's choice (`vrc_test`, `p_two`).**
   - Error is pooled over all velocities. The paper does not specify this, and the docstring gives no source and does not mark it as an assumption.
   - The spread is strongly unequal: SEM is about 0.3 Hz at 0 deg/s and about 3 Hz at 797.
   - In my null simulation with similar inequality, pooled error gave 13–14% false positives at the fastest velocities and about 0% at the slowest. Per-velocity error gave 5% throughout.
   - The per-velocity version was run as a variant. It changes fig4c (partial to reproduced), fig5c (reproduced to partial) and fig5g (partial to not reproduced). It should be treated as an open reading.

4. **[affects a conclusion] The missed-spike criterion decides the sample (`missed_spikes`, cell 20).**
   - Only 1606 of 5164 clusters pass it, and 1074 pass all four criteria.
   - The code's version passes nearly everything. It changes fig3h, 4b, 5c, 5e, 5g, 5h, 6b, 6d, 6e, S2F and three Table 1 claims.
   - On synthetic amplitudes the function is accurate well away from the 20% limit, but noisy near it for small clusters.

5. **[affects a conclusion] Sorter settings were never varied.**
   - The detection threshold, channel radius, merge cosine and splitting rule have no variants.
   - The statement that they were fixed on six sessions before any comparison has no supporting output.
   - In one synthetic test, `_split` left two units with the same spatial profile and amplitudes of 70 and 55 µV as one cluster. Merged cells are therefore possible.

6. **[affects a conclusion] Layer limits are rule-based (`layer_boundaries`, `source_density`).**
   - The CSD source radius is 500 µm, against 21.65 µm in the paper's `csd.m`. This is stated as an assumption, but no variant uses the paper's value.
   - A 40 µm shift alone changes fig2a, 4b, 5g, 6b, S1C/F and the P16 Table 1 claim.

7. **[affects a conclusion] Several "reproduced" absence claims have little power.** Using the paper's shares, power is 0.09–0.16 for fig2d, 4d, 5h, 6f, S1B and S1D. They meet the criterion but are weak evidence.

8. **[does not affect a conclusion] Few mice carry some comparisons.** P21 WT WD in a barrel has 3 mice, and P16 KO WD has 3, with 11 of its 17 units from mouse 230823. Units are treated as independent, as in the paper. The by-mouse lines disclose this.

9. **[does not affect a conclusion] The mixture fit has two solutions depending on the seed (`mixture`, cell 25).** The one with the higher likelihood is not identified. All seeds give the same outcome.

10. **[does not affect a conclusion] `rule_differ` and `rule_all_six` add a condition.** They require the ANOVA difference to lie in the claimed direction, which the criterion does not say. It is sensible and changes no best-reading outcome, but is noted only in a code comment.

11. **[does not affect a conclusion] Three mice were re-timed (cells 13–15).** The evidence is convincing: the response ratio rises from about 1.3 to 18–41. The label file has the same wrong times, so the paper's own analysis may have used them. The variant without these mice changes fig5g, 6b, 6e and S1C/F.

**Checks that passed**
- `vrc_test` F values and per-velocity p-values, and `proportion_test`, match independent implementations.
- The RESPONDER, best-whisker and threshold rules match the criteria, and the windows and units are right.
- The notebook's filter gives the same trough-to-peak times as the paper's snippet filter, so filtering does not explain the extra FS units.
- The best-whisker and columnar-whisker indices agree for every day on which both name the same whisker.
- There is no train/test step, so leakage does not arise. The claims checked here state no chance level for a selection.

**Claims file**
- Every quoted passage is in the paper's text, and I found no misreading.
- It does not list the Tukey error term as open (see B3).

**Blocked claims**
- There are none. The archive has 63 files (911 GB) for 62 mice.
- Participant metadata gives only age, sex, species and identifier, so genotype and deprivation come only from the code repository.
- The five files I opened have no units table.
- Day 230718 (P16 WT WD) is in the label file but not in the dandiset.

## C. What I could not check

- **Protocol documents.** `docs/protocol.md` and `docs/archives/` were not in my directory. I followed the instructions in the task message.
- **Spontaneous rate over all blocks.** Needed: the six tests recomputed from every deflection.
- **Sort quality.** Needed: yields and isolation for the six tuning sessions, example units with autocorrelograms, a check for duplicate units on neighbouring channels, and outcomes at a second detection threshold and merge setting.
- **Why there are so many FS units at P16.** Needed: trough-to-peak histograms by age and condition, for all clusters and for those passing.
- **Layer limits.** Needed: outcomes with the paper's CSD radius and with each recording's own sign change (`own`).
- **Genotype, deprivation and columnar whisker labels.** Nothing in the dandiset can confirm them. The link shows only that the recordings match.
- **Significance marks and unit counts read from the figures.** I did not re-read them on the PDF pages.
