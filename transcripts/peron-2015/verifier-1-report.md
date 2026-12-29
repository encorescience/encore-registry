**Verifier report, round 1: Peron et al. 2015 on CRCNS ssc-1 and ssc-2**

M, L and N are the main, learning and neuropil notebooks; `[n]` is the cell index. The claims file has 51 claims. The notebooks test 16 and treat 35 as blocked. `docs/protocol.md` and `docs/archives/` were not among my materials, so I applied the claims file's criteria directly.

## A. Outcomes

**Claims the notebooks test**

| Claim | My outcome | Reason |
|---|---|---|
| table-s1-roi-counts | reproduced | M[15]: all 8 mice match Table S1 exactly (total 108,374), and the spared whiskers match. |
| table-s1-learning-mice | partially_reproduced | M[17]: neuron counts are exact (6,378). Session counts are 10, 13, 14, 17 against 7, 10, 13, 17, so three of four match. The 13 includes a session without imaging; counting imaged sessions only (10, 12, 14, 17), two match. |
| results-trials-per-session | reproduced | M[19]: 300.0 pooled and 303.3 over mice, inside 245 ± 71. |
| results-imaging-sampling | reproduced | M[21]: 31.9 trials per visit, 4.12 sessions and 124.8 trials per neuron, all within tolerance. |
| discussion-neurons-per-subvolume | not_reproduced | M[23]: 815 or 740 against 1,200 ± 120. A somatic-only count could only be lower. |
| fig1e-days-to-criterion | not_reproduced | M[25]: 17.3 to 19.5 days under the four readings, against 11 ± 4. Only 4 of 8 mice have training records. |
| fig1g-early-stereotypy | reproduced | M[29]: both measures hold for both windows. In the sample-epoch window, (a) holds only for the mean and fails in each of the three mice. |
| results-whisking-amplitude | not_reproduced | M[31]: 73.9, 36.9 and 31.3 degrees under readings a, b and c, all outside 42.2 to 68.8. The 55.0 comes from a variant the claims file does not list. All values exceed 20 degrees. |
| fig6d-psychometric-improves | reproduced | M[27]: response trials give 51.8% on day 2 and 67.2% on the final two days. |
| fig6b-touch-fraction-stable | reproduced, borderline | L[11]: means 0.099, 0.102, 0.097; p = 0.529 and 0.834. The first mean is 0.0988 against a lower bound of 0.10, so it passes only at the paper's two decimals. |
| fig6b-whisking-fraction-early | reproduced | L[13]: means 0.141, 0.197, 0.206; p = 0.009 and 0.529. |
| fig6d-neurometric-flat | reproduced, borderline and weak | L[15]: 72.45, 73.47, 72.98 with no differences. The final mean misses the bound of 73 by 0.02; two of the four other seeds pass strictly. See B1. |
| fig6efg-rfit-vectors-stabilize | reproduced | L[17]: early against late r is 0.168 and 0.236 for touch, 0.392 and 0.486 for whisking, using all neurons. |
| fig6h-days-different | not_reproduced | L[19]: with all neurons, touch from day 1 is 41 to 47%, below the 51% bound. With selected neurons, touch from f-5 is 55 to 65%, above the 50% bound. No reading passes even for touch alone. The fall itself is present for touch. |
| fig8b-direction-tuned | reproduced under one reading, weak | M[36], first reading: outermost bins highest, 64% with \|DI\| > 0.5, 48% with DI > 0. See B2 and B3. |
| figs3d-neuropil-correction | reproduced | N[6]: 0.176 against 0.034 (5th percentile) and 0.180 against 0.051 (median). All seeds agree, and 6 of 7 mice do. |

**Claims the notebooks treat as blocked**

| Claim | My outcome | Reason |
|---|---|---|
| figs7-direction-stable | not_reproduced | L[21]: the claim's own rule ran and gave 1 neuron against 118 ± 12. At looser cutoffs, 0 to 14% of neurons fall below the shuffled 5th percentile, against 97.8%. |
| discussion-correlation-more-touch | reproduced if all ROIs may stand in for L2/3 excitatory neurons, otherwise blocked | M[38]: the touch-trace correlation gives 0.148 against 0.110 for the model, in all 8 mice. The curvature correlation gives 0.094. |
| discussion-no-position-tuning | not_reproduced on the same stand-in, otherwise blocked | M[38]: the angle norm is below the null (0.37 against 1.44), but so is the curvature norm (1.56 against 2.27), which the criterion requires to be above. The positive control fails, so this is not evidence of position tuning. |
| fig2-core-counts, results-gaba-fraction, fig3a, fig3b, fig3c, fig3d (principal-equal, surround-dominates, population-encoding, touch-uniform), discussion-principal-exclusive-classes, fig4d (both), fig6c, fig7 (touch-declines, whisking-uniform, salt-and-pepper), fig8de, results-di-magnitude-similar | blocked, metadata_insufficient | The archive has no layer, class or column labels. Parts were testable; see B4 and B5. |
| fig4-neuropil-sample-principal | blocked, metadata_insufficient | There are no column labels. The neuropil signal itself can be extracted from raw frames, as N does. |
| fig2e-fraction-imaged | blocked, data_missing | No high-resolution stacks are in either listing. |
| supp-trim-all-chance | blocked, data_missing | No session is labelled as trimmed. One candidate exists; see B6. |
| figs4 (dendrite-soma, manual-event-match), figs4d | blocked, data_missing | No L5-L3 pair mice are in either archive. |
| fig4cd, figs5, fig8e | blocked, data_missing | No L4 axon mice. |
| fig8h, fig8i, fig8jk, fig8j | blocked, data_missing | No anesthetized mice. |
| methods-event-detection | blocked, data_missing | The recordings belong to another data set. |

I listed both buckets. ssc-1 holds five sessions with raw imaging. ssc-2 holds 137 MATLAB files, 137 NWB files and raw data for 8 sessions, all from the eight volume mice.

## B. Problems

1. **[affects a conclusion] Neurometric values are inflated by selection and leakage, and no chance level is shown** (`neurometric`, `_discriminate`; L[15]).
   - Neurons are chosen on all trials, the decision variable uses templates that include the test trials, and the best of 100 groups is reported.
   - I ran the function on random events with no trial information (two seeds per trial count). Best-of-100 was 74 to 76% with 135 trials, 63 to 65% with 270 and 60 to 62% with 350.
   - an194181 day 1 has 135 trials and gives 85.1%. The discriminative fraction in the first days is 0.06, against a chance level of 0.05.
   - "Exceeds behaviour early" (52%) would therefore hold for noise. The paper's description shares much of this design, but the notebook should say so and show a shuffled-label control.
   - Leaving the trial out of the template gives 69.7, 70.3 and 68.8, all below tolerance.

2. **[affects a conclusion] The direction-tuning result is not specific to touch neurons** (M[36]).
   - ROIs that are not touch show |DI| > 0.5 in 87% of cases, against 64% for touch ROIs.
   - For touch ROIs with Rfit > 0.1, the share falls to 51% and the outermost bins (0.092, 0.098) barely exceed the next (0.086).
   - Both two-variable readings give under half with |DI| > 0.5. The markdown does not discuss any of this.
   - In the fitted-range reading, an229717 has 0% of DI > 0 and 100% of |DI| > 0.5, which looks like an artefact of its knot range.

3. **[affects a conclusion] The stand-in for L2/3 excitatory neurons is overstated and applied unevenly** (M[32], M[37], N[0]).
   - The notebook says these neurons are 92% of ROIs, using the 89,784 that Figure 3 classifies. The sampled pool is all 108,374 ROIs, of which 82,732 is 76%.
   - The stand-in is accepted for fig8b and figs3d but refused for the two Discussion claims, whose criteria need the same class and no column.
   - The reason given is the dependency rule, which I could not check.

4. **[affects a conclusion] The data check missed class information in the archive** (M[11]).
   - It searched MATLAB key names only and never mentions the NWB files.
   - In the four NWB files whose image list I read, each plane has a red-channel mean image. I viewed three mice, and labelled nuclei are plainly visible. In an171923, which has no marker, red is a copy of green.
   - The raw tiffs also carry the red channel, which `tiff_green` discards.
   - Red nuclei could identify excitatory ROIs in the six Emx1 mice and GABAergic ROIs in an194181. That would support or replace the stand-in.
   - The NWB files also give a depth per plane, but it looks nominal: 15 µm steps from the plane number, and 0, 15, 30 for learning planes that were 120 µm apart. It does not give layers. "Centered on spared whisker column" gives no outline either, so the column claims stay blocked.

5. **[does not affect a conclusion] Testable parts of blocked claims are not reported as such** (M[33]).
   - On the stand-in, 27.9% of ROIs encode touch or whisking, inside the 25 ± 5 of fig3d-population-encoding.
   - The active fraction is 83.9%, outside the 67 ± 5.4 of fig3a.
   - The overall task-related fraction of fig3b (40%) needs no labels and was not computed.

6. **[does not affect a conclusion] A possible all-whiskers-trimmed session is not followed up** (M[11]).
   - an171923_2012_06_16 is that mouse's last session, with 385 trials, no touches and d-prime 0.08. This fits supp-trim-all-chance for one mouse of four.
   - It is also kept in the trial counts, the whisking amplitude and the pooled fits.

7. **[affects a conclusion] The rebuilt event detector is noisy, and everything in M5 rests on it** (`detect`; M[4], L[6]).
   - On sign-inverted traces it finds a median of 0.0205 events per second (up to 0.086), twice the paper's 0.01 Hz. Real event rates in the learning sessions are 0.007 to 0.030.
   - Many events may therefore be noise. The notebook prints the number without drawing the consequence.
   - On synthetic data, recall was 0.72 to 0.79, but 1.2 to 1.5 events were found per true event.
   - The largest touch Rfit per session is 0.11 to 0.34, while the Figure 6E colour scale runs to 0.75. This likely drives the figs7 failure and may contribute to fig6h.

8. **[affects a conclusion] figs7 is labelled blocked although it was run** (L[21], L[22]).
   - The number of neurons is one of the claim's expected values, and it failed because of this pipeline's low Rfit, not because data are missing.
   - Only one null was run. The reading with random pairs on the same day pairs is absent.
   - Neither the 1.5 sigma events nor the per-neuron penalty was tried here.

9. **[does not affect a conclusion] The penalty scan does not bracket the optimum for curvature** (L[3]).
   - Mean touch Rfit is negative at every scale and best at the grid edge (0.1). The chosen value of 10 is driven by angle.
   - With a per-neuron penalty, the touch middle-against-final test gives p = 0.031, which would fail fig6b touch.

10. **[does not affect a conclusion] Seed robustness of fig6b is shown only on 100 neurons per session** (L[11], L[13]).
    - On that subset, whisking first-against-final gives p = 0.052 to 0.115 in all five seeds.
    - The all-neuron p = 0.009 rests on one seed. The realigned session does not drive it.

11. **[does not affect a conclusion] The early-against-late comparison is confounded with time lag** (L[17]).
    - Early days are averaged over many more distant days. For neighbouring days the gap shrinks to 0.253 against 0.282 for touch and 0.502 against 0.522 for whisking.

12. **[does not affect a conclusion] Whisking reading (a) is inflated by tracking outliers** (M[31]).
    - Angles reach ±90 degrees in some sessions (L[6]). The notebook's 1st to 99th percentile variant removes them and lands on the paper's value, but it is the author's own measure. The 6 to 60 Hz band is assumed and stated.

13. **[does not affect a conclusion] The corrected neuropil trace is at chance** (N[6]).
    - The corrected touch fraction is 0.034 to 0.051 against a chance level of 0.05, from one session of 23 to 46 trials per plane.
    - The direction is supported. "The corrected result is the one consistent with electrophysiology" is not tested.
    - The ssc-1 raw frames (129 planes, five sessions) were not used or mentioned.

14. **[does not affect a conclusion] Small documentation errors.**
    - `peron.py` says the ssc-1 files are byte-identical in size to the ssc-2 copies. M[13] shows one differs by 197 bytes, though its values are equal.
    - M[0] gives methods_underspecified for methods-event-detection, while the claims file says the data are elsewhere.

15. **[does not affect a conclusion] Claims file misreading.**
    - It assigns doi:10.6080/K0TB14TN, the deposit the paper names, to ssc-1. That DOI resolves to ssc-2, as the notebooks state. The five claims listed for ssc-1 only as "the archive the paper names" should be re-scoped. Neither archive holds their mice.

**Checks that found no error:**
- `design` and `Fitter` recovered protraction, retraction and two-sided tuning on synthetic data.
- The trial-type coding, d-prime and percent-correct formulas agree with the data descriptor.
- The realignment of an194672_2013_01_31 is well supported by both the correlation windows and the file-number jump (L[7]).

## C. What I could not check

- **Protocol rules.** I could not confirm the rule that blocks a claim with its dependency, or whether borderline values are judged after rounding. This decides the two Discussion claims, fig6b touch and fig6d neurometric. Printing group means to four decimals, including the "mean over folds" reading, would help.
- **Neurometric chance level.** A shuffled-label run of the whole procedure per session would settle B1.
- **Whether low Rfit comes from the detector.** Rfit distributions and the figs7 neuron count for 1.5 sigma events and for raw dF/F would show it.
- **Whether fig8b holds for excitatory neurons.** The DI histogram and touch fractions restricted to ROIs with red nuclei would show it.
- **Whether an171923_2012_06_16 is a trimmed session.** Its whisker labels and share of tracked frames would help.
- **Seed stability of the all-neuron fig6b tests.** The other four seeds on all neurons would show it.
- **The figures.** Image outputs were not inspected; I relied on the printed values.
