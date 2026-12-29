## A. Outcomes

The claims file has 35 claims. By my outcomes, 27 are tested (19 reproduced, 7 partially reproduced, 1 not reproduced) and 8 are blocked.

For perception I adopt P2, the code's reading. The notebook's P2 variance inflation factors match SI Fig. 9: a cue peak of about 6.5, a flat probe curve, a scaled peak of about 6.9, and steps near 33% and 49% of the interval. P1 rises at 100% and the figure does not. Seed 1 decides each outcome.

| Claim | Outcome | Reason |
|---|---|---|
| fig1-simulation-unmixing | reproduced | r = 0.996, 0.998 and 0.987. The cue-locked average correlates −0.06 with the scaled wave (cell 17). |
| fig2a-production-intervals | reproduced | Reading (a) gives 0.807, 1.634 and 2.319 s, all within tolerance. Reading (b) passes only for long. One reading is enough. |
| fig2b-perception-judgements | reproduced | All 15 means are within 0.005 points of SI Table 3, and the order holds in all three conditions. |
| sifig3-erp-ramping | reproduced | Short is the most negative and all means are below 0, in both tasks and both windows (cell 23). |
| fig3a-scaled-component-production | reproduced | The P3 cluster spans 39.1–86.7%, is negative, and has p < 0.001. It holds under all five seeds. |
| fig3b-scaled-component-perception | partially_reproduced | P2: the FC1 cluster spans 50.9–100%, so its start is outside 42 ± 4.2. Three of the other four seeds reproduce it. P1: no FC1 cluster at alpha 0.01, but other spatial clusters qualify. |
| fig3ab-scaled-negative-central | reproduced (P2) | The lowest channel is FCz in production and Cz in perception. Under P1 the lowest is F4, which gives partial. |
| fig3ab-topographies-distinct | partially_reproduced (P2) | Both measures hold for one of four fixed maps (the perception cue). Under P1 they hold for none, which gives not_reproduced. |
| fig3-model-fit-production | reproduced | t = −3.27 (mean error) and −3.06 (summed error), against −3.97 in the paper. See B1. |
| fig3-model-fit-perception | reproduced | P1: t = −6.93 and −6.83. P2: −4.16 and −4.31. The paper has −5.09. See B1. |
| sifig5-6-single-subject | reproduced | Negative in 17 of 20 (production) and 16 of 20 (P2) or 14 of 20 (P1). |
| fig3-preprobe-fixed-vs-scaled | reproduced (P2) | Both parts hold under P2 and neither under P1. See B4. |
| fig4a-scaling-index-production | reproduced | Formula (a) t = 5.61, formula (b) t = 3.38. The paper has 2.95. |
| fig4b-scaling-index-perception | reproduced | All four combinations have p between 0.004 and 0.026. |
| fig4-original-is-mixture | reproduced (P2) | The original index lies between the other two under both formulas. P1 with formula (b) fails (0.289 against 0.298), which gives partial. |
| fig5d-pc2-response-time | reproduced | F = 10.18, 8.10 and 5.20, all p ≤ 0.01. Scores fall from early to late in all three electrode readings. |
| fig5-pc1-pc2-shapes | partially_reproduced | PC1 holds in 18 of 18 cases, PC2 in 15 of 18. The failures are in reading (b), medium and long. |
| sitable5-pca-variance-production | not_reproduced | PC1 is 75–81% against about 89%, and PC2 is 9–13% against 4–5%. No value is within tolerance in any reading. |
| sifig4-pc2-shifts-latency | partially_reproduced | It fails for reading (b), P3 rows, own range, medium (−PC2 peak at 1200 ms against 1205 ms). With all PCA rows only, seed 1 reproduces it. |
| sifig9-vif-low | reproduced | All 732 columns have a mean VIF below 10 in every reading. |
| fig2d-decision-time | reproduced | 762.8 ms [712.6, 812.9]. |
| fig3d-scaled-component-decision | reproduced | The Cz cluster spans 37.9–53.6%, is negative, and has pooled p = 0.0038. With the maximum over clusters as null, p = 0.064. |
| fig3-model-fit-decision | reproduced | t = −8.29 and −7.46, against −7.77. See B1. |
| fig4d-scaling-index-decision | reproduced | t = 5.94 and 8.48. |
| fig4d-original-is-mixture-decision | partially_reproduced | Formula (b) holds. Formula (a) fails (original −0.508, fixed-only −0.433). It holds under both only with the original EEG before re-referencing. |
| fig5e-pc2-decision-time | partially_reproduced | Reading (b) gives F = 4.03, p = 0.027, close to the paper. Reading (a), from the Methods, gives p = 0.122. |
| sitable5-pca-variance-decision | reproduced | 80.44 and 10.41%, or 78.48 and 9.70%. Both readings are within tolerance. |
| fig2c, sifig3c, fig3c, fig3-model-fit-prediction, fig4c, sifig9-vif-high-prediction | blocked: data_unreadable | They need the Dryad files. See below. |
| fig3cd-scaled-negative-central, fig3cd-topographies-distinct | blocked: data_unreadable | The prediction half is missing. See B2. |

The criteria of fig4d-original-is-mixture-decision and fig5e define no partial outcome. Read strictly, "not all readings hold" would make both not_reproduced.

**Blocked claims, checked at the archive.** Dryad's API lists version 18939 with its EEG files, `Behavioral data.zip` and `subjects data.xlsx`. Anonymous downloads of the last two both returned HTTP 401, so even the reaction times of fig2c cannot be read.
- **Prediction VIF:** it could be approximated from a synthetic design with 700 and 1,300 ms intervals, but that would not be a test on the data.
- **Joint claims:** the decision-making halves can be tested, and cell 20 of `decision_making.ipynb` does so.

## B. Problems

1. **[does not affect a conclusion]** `glm`, cell 35, and cell 10 of the decision notebook: the model-fit test can hardly fail. The error is in-sample and the full model has 330 (or 153) extra columns.
   - I ran `glm` on synthetic data with no scaled signal. The full model had the lower error in 20 of 20 datasets with white noise and 12 of 12 with autocorrelated noise (|t| about 9).
   - In the autocorrelated case the reduction was 0.12–0.56%, similar to most participants in cell 35.
   - The criterion follows the paper, so the outcomes stand, but they are not evidence for a scaled component. The notebook should say so.

2. **[affects a conclusion]** Decision notebook, cells 19–21: fig3cd-scaled-negative-central is left blocked, although its criterion gives partial when the finding "holds in one task". The decision-making half holds (Cz −1.60 uV, lowest at C1). The author should either report partial or explain why a joint claim stays blocked. For fig3cd-topographies-distinct, measure (b) holds for both decision-making maps, but measure (a) needs the prediction map.

3. **[affects a conclusion]** Cells 29–39 and 43: the choice between P1 and P2 decides four outcomes: fig3ab-scaled-negative-central, fig3ab-topographies-distinct, fig3-preprobe and fig4-original-is-mixture. The materials I was given do not state which is adopted. P2 is well supported, but cell 55 never makes the comparison with SI Fig. 9 that justifies it.

4. **[does not affect a conclusion]** `reaches_end`, cell 39: the scaled part compares production at alpha 0.001 with perception at 0.01. At alpha 0.05 the production cluster also reaches 100% (13.0–100%, cell 27). The contrast therefore depends partly on the thresholds.

5. **[does not affect a conclusion]** Cell 41, formula (a): this formula favours scaled-only data even without scaling. In 12 synthetic datasets with no scaled signal it gave t = 4.6, while formula (b) gave no difference. The support for fig4a and fig4b therefore rests mainly on formula (b), which passes.

6. **[does not affect a conclusion]** Cells 6–7: the notebook calls the share of samples removed "close to" the paper's but does not mention the intervals.
   - Its half-width in production is 5.62, against 1.26 in the paper.
   - The paper's script divides the SD by n, not √n (`figures_f3_sf5_sf6_sf7_rerps.m`, `ciA`). Corrected for that, production (1.26) and decision making (0.60 against 0.57) agree.
   - Perception does not agree (0.57 against 1.36).

7. **[does not affect a conclusion]** Cell 51: the gap in PCA variance is unexplained. The three variants do not close it, while the same function matches the paper in decision making. The cause is therefore probably specific to production. The largest production VIF is also lower than in SI Fig. 9 (7.6 against about 8.5, read by eye), although perception matches. The design matrix depends only on event times, so this is worth tracing.

8. **[does not affect a conclusion]** `clean`, cell 4: ICA training dropped 276 of 360 epochs in sub-11 and 173 of 360 in sub-12, and some runs of sub-03 and sub-11 did not converge. The text mentions only the convergence. No analysis without these participants is shown.

9. **[does not affect a conclusion]** Seed sensitivity: fig3b under P2 is partial in 2 of 5 seeds and reproduced in 3. sifig4 with both row choices is reproduced in 1 of 5. Both should be described as borderline.

10. **[does not affect a conclusion]** Claims file, fig4d-scaling-index-decision ("at C1 (the code)"): the code resizes the 62-channel fixed-only and scaled-only epochs to 64 rows and then takes row 35.
    - That row falls at about channel 34, which is F2, not C1. The original EEG has 64 channels, so its row 35 is C1.
    - The paper's decision-making indices thus seem to compare different channels. This also bears on fig4d-original-is-mixture-decision.
    - Neither the claims file nor the notebook notes it. C1 was clearly the intended channel.

11. **[does not affect a conclusion]** Decision notebook, cell 20: the decision map peaks at NFPz, a channel with no standard position or template neighbours. Measure (b) for that map may reflect one odd channel.

**Checks that passed**
- Synthetic tests of `imresize_matrix`, `design`, `glm`, `vif`, `cluster_test`, `rm_anova`, `runica` and `eegfiltnew` behaved as expected.
- The GLM, penalty, artifact, PCA and cluster code agrees with the paper's MATLAB.
- Cross-validation folds are random samples, so neighbouring samples leak between folds. This follows the paper's code and affects only the penalty.
- I found no other misreading in the claims file.

## C. What I could not check

- **ICA and ICLabel against EEGLAB.** A per-participant list of removed components with their maps and class probabilities would help.
- **The cause of the PCA gap (B7).** Useful outputs would be PC1 variance without sub-11 and sub-12, PC1 variance without ICA, trials per bin, and the production VIF per participant with the response-time outliers left out.
- **Whether the scaled component improves fit beyond overfitting (B1).** Cross-validated error of the full and fixed-only models would show this.
- **The effect of the channel mismatch (B10).** The decision-making scaling index with the fixed-only and scaled-only data taken at F2 would show this.
- **The main figures.** Only their legends were supplied, so I could not compare waveforms or maps with Figures 3 to 5.
- **The author's adopted readings and final outcomes.** They were removed from my copy, and `docs/protocol.md` was not among my files, so I followed the rules quoted in the claims file.
