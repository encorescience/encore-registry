**Checker:** `claims/yu-2021.yaml: 48 claims, 48 quotes, 44 statistical values, 1 problems`. The one problem is a print format. Figure 6b's legend gives p = 9.30 × 10⁻⁵, which matches the recorded 9.3e-05.

**Result:** the file is ready for an attempt (`ready: true`). All expected values and recorded statistics match the paper, and the ten chi-squared values agree with their printed p-values at 4 degrees of freedom. No main finding lacks a claim, and none comes from outside the paper.

**Changes**
- **Shared methods (header)**
  - **M4:** separate clustering per condition is stated only for Figure 4. It is now marked as assumed for Figures 5 and 6.
  - **M5, selection:** the file said no unit selection is stated, but the Methods mention a "single-unit preselection" without criteria. Corrected.
  - **M5, independence:** added the paper's evidence that one unit can appear under several PRFs.
  - **M6:** whether the post hoc p-values are before or after Bonferroni correction is now named as open, with both readings.
- **`fig3cd-example-rsu`:** the paper calls the increase significant, but nothing judged it. I added a confidence-interval comparison, marked as an assumption.
- **`fig4b-rsu-rate-rises-with-prf`, `supp6ad-firing-only-with-tfus`:** one favourable reading was enough to pass. All readings must now agree, with a named tie-breaker.
- **`fig4h-tfus-above-sham`, `fig6c-fsu-no-prf-effect-constant-dc`, `fig6d-interaction-constant-dc`:** added missing dependencies.
- **`fig5gh-sshk43-no-effect`, `fig6ef-sskf-no-effect-constant-dc`:** sources now name the legends their quotes come from.

**Still open**
- **Supplement:** it was not supplied, so the `supp` claims were checked only against main-text sentences. Several are underspecified without it.
- **Normalization code:** it is inside the data deposit and has not been read. The rate formula and baseline window stay open until the author reads it.
- **Figure 6b:** there was no PDF, so the direction of the pairwise differences could not be read.
- **`arf-range`:** the paper's own equation and parameters give values about ten times below the printed ones. Supplementary Table 1 is needed to settle it.
- **`fig7e-camkii-prefer-300hz`:** the paper prints p < 0.01 in the Results and p = 0.016 in the legend. Its groups add up to 42 neurons, not 50.

I did not add a claim for the simulated 81% shank deflection ratio, because the paper uses it only to set the 43% sham level. Nothing was committed or pushed.
