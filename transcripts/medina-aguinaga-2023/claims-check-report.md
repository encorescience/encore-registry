The claims file is corrected and **ready for an attempt**.

**Checker, final run:** `claims/medina-aguinaga-2023.yaml: 28 claims, 25 quotes, 2 statistical values, 0 problems`. It started at 23 claims, 22 quotes and 3 statistical values, also with 0 problems. No claim id changed.

**Claims added**
- `discussion-ici-parameter-dependent`: the Discussion says the ICI increase depends on intensity and frequency.
- `fig3cd-sham-high-parameters-reduce`: the Figure 3 legend says high settings reduce burst duration and void efficiency.
- `fig7-overflow-immediate-voids`: 300 uA triggers immediate voids in the overflow rats.
- `supptable2-partial-burst-5hz-150ua` and `supptable2-dsd-5hz-300ua`: these table values had no claim.

**Corrections**
- **`fig6b-8b-dsd-void-volume`**: removed "p < 0.05". The paper prints no p-value there; the entry was the Methods threshold.
- **Header**: it said the SEM was over rats, which the paper does not say. The averaging unit is now open, with two readings.
- **`baseline-dsd-values`, `baseline-overflow-values`, `fig8c-overflow-void-volume`**:
  - The statements now include all their expected values.
  - "Similar to sham" is now "similar", as the paper names no comparison group.
  - A circular definition of a void is gone.
  - `fig8c-overflow-void-volume` also gains the opening pressure and loses a wrong Figure 7B pointer.
- **`baseline-sham-phasic-eus`, `sci-filling-phase`, `baseline-partial-burst-values`**: statements, quote or criteria were completed or clarified to match the paper.
- **`baseline-sham-cystometry`, `fig5-partial-burst-immediate-voids`, `fig6-dsd-eus-follows-trains`**: method details not in the paper were removed or marked as readings or registry defaults.
- **`fig3a-sham-void-volume`, `fig3b-sham-ici`, `supptable2-sham-5hz-300ua`, `discussion-frequency-dependent-increase`**: small source and criterion clarifications.

**Still open (recorded under `checks`)**
- The paper does not say whether p = 0.0283 and p = 0.0488 are Šídák comparisons or overall effects, or which comparisons were corrected together.
- The Figure 6 legend calls the DSD volume decrease significant; the Results say it is not.
- The Discussion says burst duration and in-out ratio rise with frequency; the Figure 3 legend says high settings reduce them. Each has its own claim.
- The figure images were not supplied, so bar heights and significance marks in Figures 3 and 8 are unchecked.
