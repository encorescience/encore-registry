**Checker:** `claims/schwab-2020.yaml: 47 claims, 47 quotes, 59 statistical values, 0 problems`, both before and after my edits.

I read the full text, the reviewer response and the paper's deposited MATLAB scripts (the `.m` files from Zenodo 4000719). I opened no data files. The printed statistics and expected values match the paper. The chi-squared p-values I recomputed from the printed counts agree, except that two very small ones (1.2e-17 and 2.8e-12) match only approximately.

**Changes, by claim**
- **`fig5-vla-decrease-after-gpi-bursts`**: one surrogate reading, events placed at random times, is not in the paper. I replaced it with the trial shuffle the Methods describe, and noted why the 20 ms jitter fits a slow decrease poorly.
- **`figs8ac-preferred-direction-latencies`**: added that the script groups units by the sign of the rate difference in the window, not by the detected change.
- **`figs8df-ten-percent-latencies`**: added the script's slope reset, which had been left out.
- **`figs7-no-latency-bias`**: named the difference between the Methods (trapezoid passed through the algorithm) and the script (noise-free ramp). The script is judged and the Methods version is a variant.
- **`figs5-detection-bias`**: corrected the reason for running the script. The Methods' 500 ms response is shorter than the 700 ms test window. I also said which function the step applies to.
- **`hold-period-ramps`**: the share of positive slopes can be over unit-directions or over units, and both readings are now named.
- **`behavior-error-rates`**: averaging over sessions is now marked as a reading, because the paper does not say.
- **`table2-noise-corr-fraction`**: defined partial reproduction.
- **`fig1-vla-localization`**: the statement now says "in most cases" and "<0.5 mm", as the paper does.
- **Header**: says which units are used if `unit-link` fails, and lists the secondary statements that have no claim.

Each main finding has a claim, and every claim comes from this paper except `unit-link`, which is the registry's own check.

**Still open** (recorded under `checks`)
- **Methods not given:** neither the paper nor the scripts fully specify these:
  - the Fig 5 surrogates
  - the EMG onset rule
  - the action potential width measure
  - the hold-period fit window
  - the time course of the imposed correlations in the sensitivity simulation
- **Contradictions in the paper:** it gives two values each for the VLa unit count, the responsive fraction and some median onsets. The claims accept either printed value.
- **Decision rules set by this file:** the paper gives no test for `fig2c-population-increase`, `figs5-detection-bias`, `fig5d-pauses-follow-bursts` or `fig6-simulation`.
- **`unit-link` thresholds:** they were set by an author who had seen the data check.
- **Figures:** no figure images were available to check.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.
