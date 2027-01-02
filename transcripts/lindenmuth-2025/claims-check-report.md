**The claims file is ready for an attempt** (`ready: true`).

**Checker result:** `claims/lindenmuth-2025.yaml: 35 claims, 33 quotes, 99 statistical values, 0 problems`. This is with the supplement's text (`sup001.docx`) added. With the main text alone, as in your command, it reports 21 problems and exits 1. They come from the supplement claims, whose quotes and values are in the docx.

**Changes, by claim**
- **Shared method [T], depression scale:** the printed b now counts as matched if it is within tolerance on either the raw sum or the T-score. Sign, p and intervals are to be given on both.
- **`chronic-indirect-abuse`, `adolescent-indirect-neglect`:** I removed the statement that the depression scale cannot move the interval across 0. The T-score is not a linear function of the raw sum, so it could.
- **`supp-growth-parceled`:** the criterion let either of two readings of "best fit" decide. The Supplement fixes the rule, so acceptable fit and the chi-square difference tests are now both required.
- **`supp-growth-parceled`, `supp-growth-six-times`:** I added the printed chi-square and p of model fit.
- **`table1-abuse-depression-correlations`:** the tolerance for r = .23 is now .05, for the reason the file already gives for similar correlations.
- **`income-covariate-no-change`, `early-abuse-substance`:** the criteria now say which parts are the reader's reading and not the paper's.
- **Shared methods [G], [M]:** I noted that the paper does not say whether 5 mm is a radius or a diameter. I also added the sample size implied by the first abuse model's fit, about 132 to 145.
- **Shared method [K]:** one line was rewrapped, with no change of content.

No statement, quote or printed value needed correcting, and the paper's main findings each have a claim.

**What remains open**
- **Unstated methods:** neither the paper nor the supplement gives these, and no code is linked. The file lists readings for all but the sample size:
  - the depression scale
  - how yearly severity becomes a period score
  - the chronicity cutoff
  - how the neglect factors were identified
  - the path models' sample size
- **Baseline measures:** their instrument and time point are not named, which affects the three `supp-baseline` claims.
- **Reader's choices:** the p < .10 bound for "marginally" and the "partially reproduced" grades are not from the paper.
- **Results without a claim:** three secondary results of the supplement's baseline models have none. They are listed under `checks`.

Nothing was committed or pushed.
