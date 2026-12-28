`claims/soda-2019.yaml` is ready for an attempt (`ready: true`). I checked signs and values against the PDF pages, and looked at all nine figures.

**Checker:** `38 claims, 37 quotes, 51 statistical values, 1 problems`. The one problem is p = 8 × 10⁻⁶ in `fig9c-ltp-magnitude`. The paper prints it across a line break, and the recorded value is correct.

**Coverage:** every main finding has a claim, and no claim comes from outside the paper. No claim id or statement changed.

## Changes
- **Header:**
  - The excitation area and NMDA core p-values fit pooled and Welch tests about equally, not only pooled.
  - It now lists the printed p-values for changes after high-frequency stimulation (HFS) that a one-sample test does not give.
- **`fig1b-higher-discharge-frequency`:** the tolerance on the WT mean at 12 pA is now 0.41 Hz (10%), not the printed SEM of 0.1 Hz. That SEM is finer than one spike in one of six cells, and Figure 1B shows an error bar of about 4 to 5 Hz. This is the only expected value or tolerance I changed.
- **`fig1b-ko-blockers-normalize`:** added the missing intercept and slope tests (p = 0.4 and 0.15).
- **`fig3c-excitation-area`:** added the missing inhibition area result (p < 0.05).
- **`fig5d-larger-ltp`:** added the within-genotype tests (p = 0.012 and 0.05), which the paper prints only for the paired-pulse recordings.
- **`fig3c-core-diameter`:** the KO width at zero read from Figure 3B is about 38 or 48 um, not simply 38.
- **`fig9-ltp-area`:** the one-sided p is 0.043 (pooled) or 0.049 (Welch), not "about 0.04".
- **`fig8b-quantal-plot`:** cells whose EPSC did not grow are now listed apart, because the Methods' rule does not cover them. The legend and the Results also disagree on where the KO points fall.
- **`fig2b-nmda-ratio-larger`:** the figure's bars fit only the AMPA EPSC as denominator.
- **`fig3ab-wt-center-surround`:** added the passage that gives the sign of the inhibition map.
- **Mismatches within the paper, now noted:** `fig1b-leftward-shift`, `fig7c-gabaa-prevents-ltp`, `fig8a-ppr`, `fig8d-mepsc` and `fig9c-ltp-core-diameter`.

## Still open
- **Imaging definitions:** the paper does not define the core edge, surround extent, granular layer outline, profile direction, peak window or LTP/LTD limit. The criteria name the readings to run or the assumption made. The 5, 10 and 20% limits in `fig9-ltp-area` are not the paper's.
- **Test after HFS:** the paper does not name the test for changes within a genotype, and the printed p-values do not point to one.
- **Inconsistent p-values:** those in `fig6b-frequency-increase-smaller`, `fig9-ltp-area` and `fig9c-ltd-magnitude` do not follow from the printed means, SEMs and n. Only the paper's authors can settle this.

Nothing was committed or pushed.
