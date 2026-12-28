**`claims/gomez-2023.yaml` is ready for an attempt (`ready: true`).** Checker result after my edits: `38 claims, 38 quotes, 21 statistical values, 0 problems`.

I read every claim against the paper text and against the authors' code at the archived commit. I also recomputed the p-values and most effect sizes from the printed statistics. No expected value, tolerance, recorded statistic, quote or source needed changing. Each main finding has a claim, and none comes from outside this paper. I did not look at the dataset's data.

**Changes**
- **Header:**
  - The post-injection recording starts at least 10 min after the injection.
  - The paper does not say whether the 50 stimulations count in the pre- and post-injection periods. They are now left out, as a stated assumption.
- **`fig3c-spindle-state`:** the paper does not define how spindle-burst onset is placed. The first threshold crossing is now a stated assumption, needed only if bursts must be detected again.
- **`fig6b-activation-similar-p8`:** the criterion said all three passages support responsive units as the denominator, but the Methods say "recorded units". Reworded.
- **All four activation-rate claims (`fig6b-*`, `fig6c-*`):** the Results say "at least 30%", while the Methods and legend say more than 30%. The Methods are followed, with the other as a variant.
- **`fig5c-m1-most-responsive-p12`, `fig5-response-after-event`, `fig6c-activation-similar-p12`, `fig6c-mpfc-lower-p12`:** added the missing dependency on `fig5c-responsive-declines-p12`.
- **`urethane-movement-decrease`:** the statement now says the decrease is significant, as the paper does.
- **`saline-movement-unchanged`:** two tests were listed with no rule for which decides. The paired test now does, because the printed mean and SEM give t = 1.86 for a one-sample test, not the printed 1.00.
- **`fig7-burst-suppression`:** the criterion now says its measure is the file's own choice, as the paper names none.

**Still open (recorded under `checks`)**
- **Figures:** no PDF or images were available, so significance marks could not be read. This leaves three points as named readings or noted as unnamed by the paper:
  - which planned comparison failed;
  - which P8 M1 ANOVA has the interaction;
  - whether all six tests in Figure 5B, and in 5C, are significant.
- **No method in the paper:** `continuity-p8-p12`, `no-shared-input` and `urethane-abolishes-states` have no measure or test to apply.
- **Movement test:** the paper does not name the test behind t(5) = 11.90 and t(5) = 1.00, and the printed means and SEMs do not give those values in a one-sample test.
- **ISI tests:** the paper prints t(5), but its p and Cohen's D fit 10 degrees of freedom. The file already used 10, and I kept it.

Nothing was committed or pushed.
