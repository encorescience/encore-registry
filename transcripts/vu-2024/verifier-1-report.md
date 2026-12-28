## A. Outcomes

The claims file has 26 claims. My outcomes are 16 reproduced, 9 partially_reproduced, 1 not_reproduced and 0 fully blocked. "Main" is `reproduce_vu_2024.ipynb`, "zenodo" is `zenodo_vu_2024.ipynb` and "jaw" is `jaw_vu_2024.ipynb`; numbers in brackets are cell indices.

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-isosbestic-control | reproduced | Median SD ratio 3.01, above 1 in 100% of 61 fibers (main [14]). The other session gives 2.84. |
| figs2d-correlation-distance | reproduced | rho = -0.238, p = 5e-25, median pairwise r 0.192 (main [16]). The paper prints -0.24. |
| figs2ef-no-bundle-crosstalk | reproduced | Bundle-distance coefficient p = 0.41, the printed value; variant session p = 0.77 (main [18]). |
| fig1d-chronic-reward-stability | reproduced | Weekly medians are 0.903 to 1.254 over weeks 5 to 12 (main [20]). Week 13 is 1.385, outside the band but not deciding (B1). |
| fig4-link-published-results | reproduced | Raw averages differ by 0 (DL18 tone excepted, as the criterion allows). Pooled r is 0.996 and 0.993, and significance agrees for 97% of pairs (zenodo [5]). DL29 alone is below 0.99. |
| fig4e-light-increases-widespread | reproduced | 240 of 280 fibers increase and 43 decrease. The measured chance rate is 2.3% (main [23]). |
| fig4e-light-anterior-posterior-gradient | partially_reproduced | (a) rho +0.165, p = 0.006 and (c) p = 0.002 hold. (b) fails: 83% against 86%, p = 0.38, at every seed and tail boundary (main [25]). |
| fig4f-tone-tail-increase-anterior-decrease | reproduced | Tail median +0.0092, 10 of the top 10 in the tail. Anterior: 103 decreases against 59 increases, p = 0.0003 (main [28]). |
| fig4f-decreases-lateral-ventral | partially_reproduced | Ventral holds (p = 0.001); lateral does not (p = 0.63). Light increase with tone decrease in 33% of anterior fibers, so "many" holds (main [30]). |
| figs4ac-patterns-consistent-across-mice | partially_reproduced | Tone correlation is negative in 7 of 7 mice, light positive in only 4 of 7 (main [32]). |
| figs4eh-patterns-not-movement | partially_reproduced | Light splits correlate at r = 0.84. Tone r is 0.24, and the anterior median is positive (+0.0046) in the deceleration split (main [34]). |
| figs5-isosbestic-no-pattern | not_reproduced | The 415/470 ratios are 0.55 and 0.72, neither below half (main [36]). Fewer fibers are significant at 415 nm (1 and 0, against 34 and 15), but the criterion needs both. See B2. |
| fig5ab-response-latencies | partially_reproduced | Means are 187, 276 and 392 ms. The order holds, but light is 15.5% low (main [38]). The code's one-frame-later count gives 220.5, 308.8 and 425.4 ms, all within tolerance. |
| fig5g-light-latency-gradient | reproduced | rho = -0.265, p = 3e-5, stable over seeds and after removing mouse means (main [40]). |
| fig5h-tone-latency-gradient | reproduced | rho = +0.236, p = 0.0009, same robustness (main [42]). |
| figs6cd-gradients-individual-mice | reproduced | Light is negative in 5 of 7 mice, tone positive in 6 of 7 (main [44]). The light count depends on DL21 at rho = -0.02. |
| fig6-inclusion-counts | partially_reproduced | 22 locations and 20 responding are within tolerance; 14 effective stimulated sites (18 ± 1.8) are not (main [48]). |
| fig6gh-release-decays-with-distance | reproduced | b = -1.06 per mm (CI -1.28 to -0.86). Spearman is negative on all three axes, p ≤ 9e-5 (main [50]). |
| fig6g-dorsal-spread | partially_reproduced | b is -0.97 dorsal and -1.41 ventral. The CI of the difference, -0.09 to +1.00, includes 0 (main [52]). |
| fig6-tdtomato-control-no-response | reproduced | 0 increases in 505 tests, and 0 in 507 with the largest-artefact fiber (main [54]). |
| figs7a-photoswitch-confined | reproduced | The stimulated fiber increases in 3 of 3 sessions, with no other increase at any seed (main [56]). |
| figs1-no-tissue-damage | reproduced (weak) | By the paper's test, 41 of 41 depths lie in the band; between fibers p = 0.76 (zenodo [13]). That test cannot show a reduction (B4). |
| figs3-targeting-errors | reproduced | (a) p = 1e-37; (b) 7 of 7 mice; (c) 7 of 7 mice (zenodo [15]). |
| fig3-freely-moving-signals | partially_reproduced | Dopamine part: 4 of 4 approaches exceed chance in all 3 example fibers (zenodo [17]). The GCaMP7f locomotion part is blocked (data_missing). |
| fig7d-ventral-not-dorsal-jaw | reproduced | Interaction p = 1e-6, ventral p = 2.8e-6, dorsal p = 0.45 (jaw [5]). The printed ventral p is 0.0002. |
| fig7ef-single-ventral-fiber | partially_reproduced | OptoD1_6 and OptoD1_8 have exactly one fiber each. OptoD1_10 fiber 13 has p = 0.0096 to 0.0107 and passes at 2 of 5 seeds (jaw [7]). See B3. |

**Archive check.** No claim is marked blocked. The pinned version has 181 assets, including 12 NWB sessions for Opto9 and no OptoD1 or GCaMP7f miniscope data. `Fig03.zip` on Zenodo holds only folder C, so the Figure 3B part cannot be tested.

## B. Problems

1. **[affects a conclusion] fig1d, main [19]–[20] and claims file.** The tested range was fixed to weeks 5 to 12 after the attempt had reported week 13 outside the band.
   - The notebook discloses this, and the figure legend and axis support the range.
   - The Results text says "at least 12 weeks following stable expression", which could extend past week 12 after implantation. On that reading, week 13 fails the criterion.
   - The write-up should say so next to the outcome.

2. **[affects a conclusion] figs5, main [36].** The deciding measure sits near its noise floor.
   - The 415 nm medians (0.0024 and 0.0022) are close to the notebook's own no-event value (0.0023). The 470 nm floor is 0.0027 to 0.0028, against 0.0030 for tone.
   - A ratio below 0.5 is therefore nearly unreachable for tone. The paper's own estimates also fail, at 0.50 and 0.66 (zenodo [10]–[11]).
   - Not_reproduced reflects the criterion more than evidence against the paper. The significance counts and the missing AP pattern at 415 nm support the paper.
   - Some 470 nm presentations are also one frame off the published alignment. The size of that effect on the outcome is not shown.

3. **[affects a conclusion] fig7ef, jaw [7].** The result for OptoD1_10 is decided by Monte Carlo error.
   - The five p values average 0.0101. More iterations are needed, or the result should be stated as undecided at 0.01.
   - The one-sided 99th percentile is the paper's code (I read `barJawMov_singleFib*.m`). A two-sided 99% interval, a possible reading of the Methods, would fail this fiber. That reading was not run.
   - The location part of the statement (posterior medial) is not evaluated. OptoD1_10 has no coordinates in the notebook.

4. **[affects a conclusion] figs1, zenodo [13].** The reference band runs from 0 to 3600 neurons per mm², so no reduction could fall below it.
   - The notebook's stricter test finds 12 of 41 depths below the null and a mean 26% lower (p = 0.027).
   - "Reproduced" should be limited to the paper's test. The counts are the paper's own, not recounted from images.

5. **[affects a conclusion] fig3, zenodo [16]–[17].** The pass rule is the author's own, stated as an assumption, and is reasonable. It covers three example fibers, four events and one mouse. The main notebook's "No claim is blocked" ([0]) should mention the untested half.

6. **[does not affect a conclusion] Claims file, fig7ef.** It says eight ventral fibers per mouse and p < 0.01, following the main text.
   - The Figure S7B legend says p < 0.05, and its trial counts imply 10 and 5 single fibers.
   - The notebook tests 12 and 8 fibers in those mice, including two outside the striatum in OptoD1_8. At p < 0.05, exactly one fiber per mouse holds at every seed.

7. **[does not affect a conclusion] Claims file, fig6-tdtomato.** It says 13 sessions each, but Opto9 has 12 on the archive. The notebook reports 25 sessions and 41 sites against the paper's 26 and 48.

8. **[does not affect a conclusion] fig6-inclusion-counts, `sites`, main [48].** Two readings were not run.
   - Two Caudoputamen fibers not flagged included (rows 15 and 33, main [8]) would bring the locations to exactly 24. Effective sites could then reach at most 16, still below 16.2.
   - The paper's code counts a recording fiber's response to its own stimulation (self-removal is commented out in `avg_stimRespByDistance_withControl.m`). The notebook excludes it. The count of 20 could only rise, to at most 22.

9. **[does not affect a conclusion, as far as shown] fig6gh and fig6g, main [50], [52].** The paper's code drops fibers 8, 9 and 21 from the distance analysis. The notebook runs that variant only for the counts. For fig6g, whose interval only just includes 0, it could matter.

10. **[does not affect a conclusion] tdTomato, main [54].** This is a claim of absence with no detection limit given. Non-significant responses reach +0.0185, above the Opto2 mean of +0.0025, with 5 or 6 stimulations per session.

11. **[does not affect a conclusion] figs3, zenodo [15].** `ORIGIN` and `PITCH` are typed in from a reading done outside the notebook. I repeated it from the PDF's vector graphics: the per-mouse fiber counts match (541 in total), the pitch is 0.22 mm, and the planned ranges agree within a uniform 0.04 mm label-centring offset.

12. **[does not affect a conclusion] figs4eh, main [34].** The tone splits are very uneven (DL21 17 to 1, DL23 16 to 2). Without those mice r is 0.79, but the anterior medians are positive in both splits. Raw DF/F over an 8th-percentile baseline is biased upward, which works against finding decreases.

13. **[does not affect a conclusion] Null test, main [23].** The paper gives p < 1e-6 for three consecutive frames. The measured false-positive rate is 2.3% for increases and 2.4% for decreases per fiber, about 6 of 280 each.

**Code checks that passed on synthetic data**
- The tabulated GLM refit equals least squares to 2e-14.
- Injected increases, decreases and half-maximum latencies are recovered.
- `exponential_fit` returns -1.215 for a true -1.2.
- `laser_epochs`, `stimulation_response` and `jaw.change_index` behave as described.

The half-maximum, reward-selection, stimulation and jaw-bootstrap rules match the deposited MATLAB code, apart from the self-response difference in item 8 and a 0.5 rather than 0.4 laser threshold in its null. I found no train/test leakage or unit errors.

## C. What I could not check

- **fig6g and fig6gh without fibers 8, 9 and 21:** needs those fits and intervals printed.
- **fig6-inclusion-counts with rows 15 and 33, and with self-responses:** needs the three counts under each reading.
- **fig7ef for OptoD1_10:** needs p from at least 100,000 iterations, a two-sided version, and tip coordinates or the in-striatum list.
- **tdTomato sensitivity:** needs the null band width per session, or the smallest detectable increase.
- **figs5 alignment:** needs the 470 nm medians and counts recomputed with the per-presentation shifts from zenodo [10].
- **DL18 with its 14 tones of 12 kHz:** used only in the link claim. The tone claims of Figures 4 and 5 rerun with those 14 would show whether the other 30 matter.
- **Spline-basis and low-pass equivalence to MATLAB:** not tested against MATLAB directly. I rely on the agreement with the published estimates (r ≥ 0.9996 with the code's lags and DL18's 14 tones).
