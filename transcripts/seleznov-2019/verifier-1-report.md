**A. Outcomes** (26 claims, taken from the claims file; no attempt record was among my materials)

| Claim | My outcome | Reason |
|---|---|---|
| groups-task-performance | reproduced | Cell 16: grouping by the 12 lowest ranks, count taken "as given", gives 12/24, mean 7.16 and SD 3.76 for B, mean 22.84 and SD 7.13 for G. All are within tolerance. The dataset's `Count quality` label gives 10/26, which does not match the paper. |
| dfa-orders-converge | not_reproduced | Cell 25: DFA1/DFA2 = 0.784 and DFA3/DFA2 = 1.494, outside the 10% the criterion allows. White-noise input gives the same pattern (1.49 / 1.95 / 2.97), so the order dependence comes from the 10 s smoothing window, not from the EEG. |
| rest-psd-g-theta | partially_reproduced | Cell 27, rank grouping. Reading (a): G above B at 3 of the 8 named sites. Reading (b): the G part holds (6/8 or 8/8 sites), but B rest is below count at only 6 or 3 of 19 sites in theta2. |
| rest-psd-beta-groups | not_reproduced | Cell 29: G is above B at no more than 7 of 19 sites in beta1 and 4 of 19 in beta2, and the Mann-Whitney test finds no site at p < 0.05. The level part fails under every reading, and the criterion needs it even for a partial outcome. |
| rest-coherence-groups-similar | reproduced | Cell 31: at most 3 of 171 pairs differ per band, in both states, both segment readings, both groupings and all 5 seeds. The limit is 8. |
| rest-dfa-g-near-half | not_reproduced (notebook: blocked) | Cell 23: 0 of 76 site-band medians are in 0.45 to 0.55; group medians run from 1.41 to 2.32. The claims file fixes the method, so I apply it. The failure is one of scale (see B1). |
| rest-dfa-b-theta | not_reproduced (notebook: blocked) | Cell 23: B resting theta medians are 1.67 to 2.05, against 0.75 ± 0.075 and 0.5 ± 0.05. None of the B rest-versus-count tests at T4, T6, P4, F7 or O1 is significant. |
| rest-dfa-b-beta | not_reproduced (notebook: blocked) | Cell 23: all 12 "other" sites are well above 0.77 (beta1 1.74 to 2.29). |
| count-psd-g-theta1 | partially_reproduced | Cell 33: significant increases at 3 of 8 named sites (Fp1, Fp2, F7), or 4 of 11, with no significant decreases. |
| count-psd-g-theta2 | not_reproduced | Cell 35: medians fall at 13 of 19 sites with 7 significant decreases, but Fp1 rises significantly. The literal criterion has no partial outcome for this case (see B4). |
| count-psd-g-beta1 | partially_reproduced | Cell 37: only the rank grouping with 10 s segments on raw power works. There T5 rises significantly while O1 and P3 fall significantly. The other 7 readings give not_reproduced. This meets the header's partial rule literally and is weak (B5). |
| count-coh-g-theta1 | not_reproduced | Cell 39: T3 and O2 are never among the top-3 sites (O1, F3 and C4 lead). |
| count-coh-g-theta2 | partially_reproduced | Cell 41: there are frontal-frontal decreases with no frontal-frontal increases, but no F3-T5 or Fz-T5 decrease. |
| count-coh-g-beta1 | not_reproduced | Cell 43: O2 has no increases, and there is no T5-frontal decrease. Frontal-frontal decreases alone do not make part 2. |
| count-coh-g-beta2 | partially_reproduced | Cell 45: Fp1-Fz falls (p = 0.018), but only at p < 0.05, and 4 to 5 other pairs also change. |
| count-dfa-g-theta | not_reproduced (notebook: blocked) | Cell 23: the ≥ 0.72 bound is met trivially, but Pz, P4, T4 and T6 do not differ from rest in either subband (all p > 0.2). This part does not depend on the level. |
| count-dfa-g-beta | not_reproduced (notebook: blocked) | Cell 23: in beta2, F8 is the highest site and T4 the lowest (1.74). In beta1, none of the reading (a) sites differs from rest. |
| count-psd-b-theta | partially_reproduced | Cell 47: under group B (the main reading), rank grouping, there are no theta1 increases, so not_reproduced. Under the claims file's second reading, group G, the theta1 part holds narrowly (3 of 11 sites against 2 of 8). |
| count-psd-b-beta | not_reproduced | Cell 49: beta1 frontal decreases at only 3 of 7 sites, beta2 rises at no more than 10 of 19 sites, and C3 and T6 are never both in the top 3. This holds in every reading. |
| count-dfa-b-theta | not_reproduced (notebook: blocked) | Cell 23: no significant theta1 increases at Fp2, F8, Cz, P3 or T5, and T3, F7 and Fp1 move up, not down. |
| count-dfa-b-beta | not_reproduced (notebook: blocked) | Cell 23: Fz, Cz, Pz and P4 show no significant increase. In beta2, Fp2 and Fz fall significantly, and all 19 sites are above 0.75 in both states. |
| count-coh-b-theta | partially_reproduced | Cell 51: frontal decreases outnumber increases and are more numerous in theta2. Fp1 leads, but T5 is not among the top 3. |
| count-coh-b-beta | not_reproduced | Cell 53, rank grouping: there are decreases outside the left fronto-temporal sites (Fp1-Fz, Fp2-F8, Fp2-F4) and no beta2 increases. Reading (b) finds nothing. Only the 10/26 label grouping gives a partial outcome. |
| dfa-largest-during-count | not_reproduced | Cell 55, rank grouping: count is above rest in 2 of 4 subbands for G and 3 of 4 for B. The pooled theta-beta map correlation is −0.033. Possibly partial; see C. |
| dfa-g-stronger-theta-right | partially_reproduced | Cell 57: with windows up to a quarter of the series, G is above B at 1 of 4 and 2 of 4 sites, so not_reproduced. With windows up to half (a reading in the header), theta1 gives 3 of 4, so partial. But theta2 then goes the other way (O2 Mann-Whitney p = 0.005, B higher). |
| rest-low-correlation-most-areas | not_reproduced | Cell 59: G rest is below count at more than half the sites in at most 2 of 4 subbands. Reading (b) finds 0 sites in 0.4 to 0.6. |

**B. Problems**

1. [affects a conclusion] Cells 21 and 22 block seven DFA claims as methods_underspecified, although the claims file fixes the DFA method and each criterion can be applied to it.
   - Four of the seven (count-dfa-g-theta, count-dfa-g-beta, count-dfa-b-theta, count-dfa-b-beta) fail on parts that do not depend on the level: Wilcoxon significance, the site ranking, and direction. The notebook's own policy in cell 21 tests between-state comparisons on this pipeline, and these parts are exactly that.
   - The other three fail on level. Whatever the cause, the outcome under the criterion is not_reproduced.
   - The archive is not the obstacle: the API lists 75 files, and all 72 EDFs were read.
2. [affects a conclusion] The DFA handling is inconsistent. Cells 20 and 21 show the pipeline gives about 1.8 to 2.1 on white noise, which is the same range as the EEG, so the exponents mostly reflect the 10 s window. Yet dfa-orders-converge, dfa-largest-during-count, dfa-g-stronger-theta-right and rest-low-correlation-most-areas are tested on it "as an assumption". Their outcomes say little about the EEG either way.
   - My own synthetic test agrees: a 100-point moving average of white noise gives DFA1/2/3 exponents of 0.82 / 2.15 / 1.38, while DFA2 on plain white noise gives 0.40 to 0.51.
   - The claims file header calls reading (a) "workable" without checking what it returns for uncorrelated input. That is a gap in the claims file, reported here and not corrected.
3. [affects a conclusion] Cell 55 pools 16 correlations across both groups and states. The criterion asks for a positive correlation per group and state, and a partial outcome needs it within the qualifying group. Under the rank grouping B meets 3 of 4, so a positive B-only correlation would make the claim partial.
4. [does not affect a conclusion] There is a gap in the claims file criterion for count-psd-g-theta2. "Partially" requires no significant site, so a stronger result (7 significant decreases plus 1 significant increase) falls through to not_reproduced. The notebook applies the criterion correctly; I report the gap without changing the outcome.
5. [affects a conclusion] Cells 37, 47 and 57, and coh_claim in cell 18, report the best of many readings, including the label grouping and seeds. This inflates partial outcomes:
   - count-psd-g-beta1 is partial in 1 of 8 readings, with two named sites changing significantly the wrong way.
   - count-psd-b-theta is partial only under the second-reading group G, and the margin is 3 against 2 sites.
   - dfa-g-stronger-theta-right is partial only with half-length windows.
6. [does not affect a conclusion] `E.site_rule` returns partially_reproduced when more than half the sites show the effect but an opposite change exists; the header says not reproduced. I found no claim where this case occurs.
7. [does not affect a conclusion] The validity test in `coherence_with_surrogates` (the header's one-sample t-test, "observed higher") passes almost any observed value above the surrogate mean. My independent synthetic pair passed in beta2, and 97% of real values are valid. So the "drop" and "zero" readings barely differ. This is the claims file's reading, not the author's error.
8. [does not affect a conclusion] Cell 8 reads `subject-info.csv` a second time without the SHA-256 check.
9. [does not affect a conclusion] Cell 5 shows the count files are not continuous with the rest files (correlation −0.17 to 0.12), and Subject31's rest file is only 80 s. That the "first minute of the task" and the "last minute of 3 min rest" are the intended segments is assumed, not verified.

Checks I ran that passed:
- `coherence_with_surrogates` matches `scipy.signal.coherence` to 1e-12.
- DFA2 on white noise gives about 0.5.
- The Wilcoxon direction is correct.
- With 256-sample segments, the theta bands contain no frequency bins, as the notebook says.
- Band masks, the spectrogram step (501 frames) and the window sizes are as documented.

**C. What I could not check**

- Values for the blocked DFA claims are printed only for the rank grouping with quarter-length windows. The half-length variant and the label grouping, which could change the T4 ranking in count-dfa-g-beta, are missing. Cell 23 repeated for `o2_half` and `label` would settle this, as would cell 23 with the reading (b) Mann-Whitney test of B rest against G rest for rest-dfa-b-theta.
- dfa-largest-during-count: the mean theta-beta correlation per group and state is not printed. Printing it in cell 55 would decide not_reproduced against partial.
- count-coh-b-beta: which part gives the label grouping its partial outcome is not printed (verbose output is shown for the rank grouping only).
- Whether the count EDF starts at task onset: the files carry no events, so the data cannot answer this.
