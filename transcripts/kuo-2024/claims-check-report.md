`claims/kuo-2024.yaml` is corrected and **ready for an attempt** (`ready: true`). No claim ids, expected values, tolerances or recorded statistics changed.

**Checker result**
- `22 claims, 21 quotes, 53 statistical values, 13 problems`, the same before and after my edits. No quote or schema problems.
- The 13 are values printed only in the supplement. With the supplement's text added, the checker gives **0 problems**.
- The PDF could not be rendered here, so I read the supplement as extracted text, not page images.

**Changes to the shared header**
- **Z-transform:** it now divides by n, not n - 1, because the standard errors in Table S2 fit n better. This moves the expertise estimates by about 1%.
- **New open readings:**
  - O6: whether the 25% rejection limit applies per participant or per condition.
  - O7: how the 100 uV change at Cz is measured.
- **Evidence for the artifact readings:** I added the 3.8% rejection rate the paper gives for two participants.
- **Smaller corrections:**
  - Removed a weak argument for using mean amplitude.
  - Removed the unsupported placement of the Python test in Session 1.
  - Corrected which table notes state the alpha.
  - Added a mismatch between text and Table S2 in one standard error (2.70 against 2.69).
  - Named two results deliberately left without a claim: the model intercepts, and the main effect of expertise in the N400 window.
- **Recomputation:** the R2 and BIC values rebuilt from the printed variance components support the file's method. The BIC match is within 0.3, not 0.2.

**Changes by claim**
- `python-test-scores`: "span a wide range" is now "vary".
- `artifact-rejection-rates`: "similar rates" is replaced by the four printed rates. The criterion now covers O6, O7 and results that had no outcome.
- `fig2-acceptability-syntax-by-expertise`: the criterion now defines the slope and the outcome when only the slope fails.
- `fig2-acceptability-semantics-by-expertise`: the criterion now also tests the stated direction, that acceptance of implausible code rises with expertise.
- `fig3b-n400-syntax`: the statement now follows the paper's wording, "likely driven by the later P600 effect".
- `english-proficiency-no-better-fit`: the BIC agreement figure is corrected.

**Still open**
- The paper does not define "approached significance". The p < 0.10 bound is the registry's choice and is labelled so.
- The text and Table S8 give opposite electrode orders for the P600. Table S8 looks likelier, but both readings are kept.
- The paper does not say how BIC is computed, or why the expertise estimates in Tables S15 and S18 are on another scale.
- O1 to O7 are not fixed by the paper. The readings are named for the author to run.

The paper's main findings each have a claim, and every claim comes from this paper. Nothing was committed, and I did not look at the dataset.
