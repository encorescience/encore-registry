The claims file for `holtze-2021` is **ready for an attempt**. I made five corrections, none to a statement, quote, expected value or claim id.

**Checker:** `claims/holtze-2021.yaml: 25 claims, 25 quotes, 16 statistical values, 0 problems` (same result before and after my edits)

I read every claim against the main text, legends, supplement and the authors' code (commit 6f8f897, plus the TBT plugin v2.5.0). The main findings each have a claim, and no claim comes from outside the paper.

**Changes**
- **Header, Wilcoxon tests:**
  - It said all the one-sided Z values fit a 0.5 continuity correction. Recomputed, that holds for Figures 3A, 4 and 7B. Without ties, −2.62 (Figure 7C) fits only without the correction, and 2.58 (Figure 7A) fits neither way. The header now says so.
  - I added how zero differences and ties are handled, following MATLAB's `signrank`. This matters for `fig7a-fewer-names-detected`.
- **`fig3a-no-p3-to-control`:** the criterion let a test against zero, which the paper never makes, help decide a claim of absence. The paper's own test (name against control) now decides, and the test against zero is a reported variant.
- **`fig3a-name-p3`:** channel Pz is now credited to the Figure 3A legend as well as the code.
- **`fig5b-most-participants-increase`:** two possible results had no outcome defined, and now do.

**Still open** (recorded under `checks`)
- `fig3a-no-p3-to-control` rests on the same test as `fig3a-name-p3`, so the two outcomes are not independent.
- "Posterior", "bilateral temporal", "fronto-central" and "no clear temporal profile" have no measure in the paper. The criteria use readings chosen by the file and say that the paper gives none.
- The paper does not say whether the 102 ms delay is already corrected in the deposited events. The file follows the code, which applies no shift, and keeps the shift as a variant.
- The main-text figures were not supplied, so I checked those panels from legends and code only. I did view Supplementary Figure S2.

Nothing was committed or pushed.
