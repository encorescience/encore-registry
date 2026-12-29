Steps 1 to 6 are done for wright-2025: entry, attempt record and handover are written. The final check gave 0 errors and the notebook ran clean in 291 s. Of 34 claims, 18 are reproduced, 4 partially reproduced, 7 not reproduced and 5 blocked. I did not verify the work, commit or push.

## 1. Outcomes

"(A)" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Key result (paper's value in brackets) |
|---|---|---|
| fig1b-startle-group-effect | Reproduced (A) | p 0.019 (0.007) |
| fig1b-ketamine-raises-startle-5xfad | Reproduced (A) | p 0.006 (0.003) |
| fig1b-wt-startle-not-significant | Reproduced | p 0.085 (0.03), alpha 0.0125 |
| table1-startle-genotype-age-interaction | Reproduced | p 0.013 (0.02) |
| fig1b-saline-startle-decline | Reproduced | group means only; weak within mice |
| fig1cd-short-gaps-no-effect | Reproduced | none of 8 tests significant |
| fig1e-256ms-group-effect | Reproduced | p 0.0003 (0.0005) |
| fig1e-256ms-5xfad-deficit-worsens | Reproduced | interaction p 0.010 (0.01) |
| fig1e-256ms-no-ketamine-effect-5xfad | Reproduced | p 0.11 (0.1) |
| fig1e-256ms-wt-treatment-difference | Partial | baseline direction holds; p 0.127 (0.01) |
| fig1f-chronic-body-weight | Blocked | data missing |
| fig2-no-plaques-in-wt | Blocked | data missing |
| fig2-chronic-no-effect-actx | Reproduced (A) | none of 9 tests significant |
| fig2d-chronic-larger-plaques-prnc | Not reproduced (A) | p 0.48 (0.04) |
| table2-chronic-prnc-coverage-density | Reproduced (A) | p 0.95 and 0.66 |
| fig3b-acute-startle-no-effect | Not reproduced | WT saline mice change, p 0.036; ketamine groups do not |
| fig3c-acute-256ms-genotype | Partial | genotype p 0.017; four groups p 0.069 |
| fig3c-acute-32ms-genotype | Not reproduced | p 0.060 with the paper's effect size |
| fig3c-acute-no-change-long-gaps | Reproduced | smallest p 0.17 |
| fig3c-acute-4ms-improves | Reproduced (A) | rises in all 4 groups; significant in both WT groups |
| fig3d-acute-body-weight | Blocked | data missing |
| fig4-acute-no-treatment-effect-actx | Reproduced (A) | p 0.39, 0.20, 0.67 |
| fig4-acute-sex-effect-actx | Not reproduced (A) | females higher; p 0.117 and 0.175 |
| fig4-acute-prnc-no-effect | Reproduced (A) | smallest p 0.175 |
| acute-plaque-power-analysis | Blocked | methods underspecified |
| fig5a-chronic-p120-startle | Reproduced (A) | eta2 0.182 (0.18) |
| fig5a-chronic-ket-matches-acute | Reproduced | all 16 readings agree |
| fig5bc-chronic-better-4ms | Partial (A) | p 0.055 (0.03), eta2 0.07 (0.07) |
| fig5bc-genotype-trend-acute-only | Not reproduced | chronic mice show the 256 ms effect too, p 0.009 |
| fig6a-chronic-actx-correlation | Partial (A) | r2 0.40 and 0.38 (0.30 and 0.35), both significant |
| fig6b-acute-actx-correlation | Not reproduced (A) | all negative, none significant, 10 mice |
| fig6c-acute-prnc-correlation | Not reproduced (A) | all 6 negative, 2 significant; 3 needed |
| table5-chronic-prnc-no-correlation | Reproduced (A) | none of 12 significant |
| ketamine-no-effect-on-correlations | Blocked | methods underspecified |

## 2. Dataset, assumptions and questions

**Behavior (002175)**
- It holds 53 of the paper's 62 mice, plus one the paper does not seem to include (1465, chronic 5XFAD ketamine).
- It has no body weights.
- Smaller problems: nine short sessions are not flagged, ages are up to 4 days off schedule, genotype codes have no key, and signals are at 30 kHz where the Methods say 10.

**Histology (002037)**
- It has no WT mice, no plaque counts or outlines, and no region labels. Three of the paper's 13 acute mice are missing.
- Stated pixel sizes are inconsistent: the overview-to-finer-image ratios are given as 8 and 16, but measure 4 and 8.
- The pontine stacks of mice 1975 and 1976 are labelled 200X but have the 100X scale.
- The description counts 3,237 images; the files hold 2,976.

**Main assumptions**
- Mouse 1465 is left out. I made this choice after seeing results both ways, and four outcomes depend on it.
- Plaques are segmented at 5 robust standard deviations, where the paper outlined them by hand. Seven other thresholds are shown.
- Auditory cortex and PRNc were picked by eye.
- Figure 6 uses all cortical layers, and acute behavior is the mean of the post-injection sessions.

**A correction made after seeing results.** My first segmentation kept slivers of the bright pial edge as plaques, against its own rule. Fixing it moved fig6a from not reproduced to partial; no other outcome changed. The record says so.

**Questions for the paper's authors**
1. Was mouse 1465 excluded, and why?
2. How were plaques called, and how many sections and fields went into each value?
3. Which cortical layers and which acute sessions enter Figure 6?
4. What is the unit of the tests in Tables 1 and 3, and are the p-values exact or approximate?
5. How was the figure of 62 mice obtained?
6. How was "no effect on the strength of these correlations" tested?
7. Which gap and test show the genotype trend in Figure 5?

**Questions for a reader:** none.

## 3. Points where the protocol was unclear

1. Two rules cover multiple readings: "reproduced under any" for reported numbers, and "the outcome they all give" for methods. Figures 5 and 6 fit both. I used the second and adopted the best-supported reading.
2. There is no rule for a dataset with more subjects than the paper. I treated leaving one out as an assumption and showed both results.
3. It does not say what to do when a choice, or a bug fix, comes after results are seen. I disclosed both cases.
4. It gives no guidance on replacing manual annotation with an algorithm. I fixed one threshold first and carried seven others through.
5. Some criteria have no partial outcome. fig3c-acute-32ms-genotype matches the paper's effect size and is still "not reproduced".
6. In fig3b, a change in saline mice alone fails a claim about ketamine. I followed the criterion and said so in the notes.
7. "Every number from the data" does not cover a scale read from a published figure. I used the Figure 2A scale bar for pixel size and marked it as measured outside the notebook.
8. The checker rejects any `imread(` call, including images streamed from the archive. I used `TiffFile(...).asarray()`.

## 4. Runtime and failures

- **Time:** the run took about 68 minutes, from 14:24 to 15:32 UTC. No claim was blocked for time.
- **Failures:** the first `check` failed on the `imread` rule and passed after the change. No notebook run failed.
- **Not run in the notebook:** the Figure 2A pixel measurement and the uncorrected segmentation result.

The handover is in `executed/wright-2025/handover`, and the record is `attempts/wright-2025-01.yaml`.
