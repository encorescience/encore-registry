Round 1 of verification for `majumder-2026-01` is recorded, and the entry re-ran cleanly in 309 s with 0 check errors. Nothing is committed or pushed. After that run I changed only wording in the attempt record, and the check still passes.

Of the 65 claims, 29 are now reproduced, 13 partially reproduced, 10 not reproduced and 13 blocked. Before, the counts were 28, 14, 10 and 13.

**Outcomes changed (the verifier's view accepted in each case)**

| Claim | From | To | Why |
|---|---|---|---|
| `fig4a-predictive-mode` | partial | reproduced | The population modes now use all pyramidal cells. That choice is nearest the paper's counts once IT mouse SM252 is left out, but the margin is small. |
| `fig1e-expert-execution` | not reproduced | partial | The paper does not specify its bootstrap; four of five readings find no change. |
| `fig6f-invariant-mode-reduced` | not reproduced | partial | 10 of 12 readings pass, but the main one just misses (p = 0.018 against 0.0167). |
| `fig3i-slope-days12` | partial | not reproduced | The value is outside the tolerance under every seed. |
| `figs12-two-modes-variance` | partial | not reproduced | The value is 67.4% against 55.1 ± 7.6%. |

**Disagreements kept:** the verifier would call `figs9-baseline-prelick` and `figs9r-proportions-unchanged` not reproduced. I kept both as partial, because separate parts of each criterion hold.

**Corrected**
- **Late licks:** 492 of the 2209 licks in no-cue trials had lost the spikes before them. With this fixed, several p-values moved. The expert intercept in `fig3f-expert-cue-response` now misses its threshold, though the claim stays partial.
- **`figs1gi` note:** it gave the wrong day for a PTupper p-value (day 2; it is day 1).
- **Smaller fixes:** the CV unit label, the meaningless CV means and the by-mouse tables.

**Added**
- **Fig. 3o:** the spread of shuffled coefficients at each stage. The spread does not shrink relative to the shuffle, so much of the reported fall may come from the narrow lick times on day 0.
- **Supp. Fig. 13d–e:** cued and uncued licks compared with equal trial numbers. The predictive-mode result is weak, and the conclusion now says so.
- **Other checks:** results without SM252, results within the engaged window, and checks on the scaling values and angle jumps.
- **Record:** two new findings at the end of the list. Three questions for a reader are in `questions/majumder-2026.yaml`, on `fig1e`, `figs9e` and `fig2e`.

**Not done**
- Mice could not be resampled for `fig1e`, because the workbook does not name them.
- `fig2e` stays blocked as `other`. The registry does not allow `data_missing` for claims whose data are listed as elsewhere.
- `figs14` is not marked seed sensitive, because it is partial under every seed.
- Claims that need days 5–6, the opto-tagged cells or the videography remain blocked or untested, since those data are not in the dandiset.
