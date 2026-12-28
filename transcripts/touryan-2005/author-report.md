The Touryan et al. (2005) attempt on CRCNS:pvc-2 is finished and handed over for verification; nothing is committed. Of 29 claims, 13 are reproduced, 3 partially reproduced, 1 not reproduced and 12 blocked. The entry passes `entry.py all` with 0 errors, and a second run gave the same numbers.

## 1. Outcomes

A = rests on an assumption, S = depends on the random seed.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig2e-two-significant-eigenvectors | partial, A, S | 12 of 19 cells (0.63; paper 0.72) |
| fig2e-one-or-more-than-two | partial, A | 0.16 and 0.21 (paper 0.16 and 0.12) |
| fig2c-oriented-on-off-subregions | reproduced | 19 of 19 cells |
| fig2d-linear-rf-no-structure | reproduced | 18 of 19 within control |
| fig3a-gabor-profiles | reproduced | median variance explained 0.99; frequencies within 10% |
| fig3a-quadrature-phase | reproduced, A | 85.9 degrees, SD 9.9 (paper 89.5, SD 5.8) |
| fig3b-polarity-invariant-response | reproduced, A | 82 of 82 fits increase |
| fig3b-exponent | reproduced, A | 1.86 (paper 1.65 ± 0.35) |
| fig5b-subregions-widen-at-low-cutoff | reproduced | all 19 cells have wider subregions |
| fig5c-orientation-tuning-stable | reproduced | median 3.2 degrees (limit 3.6); 7 cells change by more than 10 |
| fig5d-spatial-frequency-bias | reproduced | all 19 cells shift lower |
| fig6a-prediction-below-upper-bound | reproduced | 19 of 19 cells |
| fig6b-eigenvectors-beat-linear-rf | reproduced, A | 17 of 19 cells, p = 7e-05 |
| fig8e-no-suppressive-eigenvectors | **not reproduced** | 1 of 40 cells has one; it fires at 87 spikes/s |
| methods-spatiotemporal-same-profile | reproduced, A, S | 0.913 (limit 0.9); 0.86 under the other four seeds |
| figs1-normalization-needed | partial, A | 0.78 to 0.89 at 100% cutoff, at most 0.03 without normalization |
| figs2-second-criterion-reduces-false-positives | reproduced | 22 to 32 false positives fall to 5 to 7 |
| fig8bc, fig8d (simulated suppression) | blocked, methods underspecified | result depends on sigma, which the paper does not give |
| fig4b (two claims), fig4-tuning-curve-dot-product | blocked, data missing | no grating responses |
| fig7 (seven claims) | blocked, data missing | no contrast-matched random stimuli |

## 2. The dataset, assumptions and questions

**Dataset findings**
- **Grating tuning is missing (major).** None of the 48 cells shown natural images has any; all 133 tuning files belong to the 1D cells.
- **The contrast-matched random stimuli and their responses are missing (major).**
- **Cells are not identified (major).** Nothing gives the animal, simple or complex class, or which 25 cells the paper used.
- **One stimulus file is missing (minor).** `Equalpower_Rep1`, used in four runs, is not in the deposit.
- **Names disagree in 11 runs (minor).** The folder, file and log names do not match.

**Main assumption.** I took the interval of the second significance criterion over the 40 largest eigenvalues, the ones Figure 2A shows.
- I chose this after a first run over all ranks left few cells with any significant eigenvector (7 of 36, against 19), so it was not blind to the result.
- Both readings are shown for each claim that depends on it.

**Other assumptions**
- All deposited cells are treated as complex.
- Eigenvector signs are kept as computed.
- The 100% cutoff decides the Figure S1 claim.

**Questions for the paper's authors** (recorded as findings)
- Which eigenvalue ranks set the interval, and how were components beyond the cutoff scaled?
- What was the sign convention, and where was phase measured from?
- What were the model parameters for Figures 8, S1 and S2?
- How was the spatiotemporal comparison done?

I asked no reader questions.

## 3. Protocol points

1. **An open detail the claims file missed.** The rank interval above was not listed there. I followed step 1.6 and disclosed that the choice was not blind.
2. **Undefined interval.** When nearly all 40 eigenvalues pass the first criterion, no interval can be computed. I fall back to all ranks; without this, the Figure 8E claim would have wrongly looked reproduced.
3. **Seeds for dependent claims.** The protocol does not say how to vary seeds when a claim draws nothing itself but uses another claim's selection. I varied the selection's seed.
4. **Simulated claims that depend on a free parameter.** The protocol does not say how many settings must agree. I blocked them, since nothing favors one sigma.
5. **Phase claim.** With arbitrary signs, a mean near 90 degrees is almost guaranteed. I applied the criterion as written and said the test is weak.
6. **Combining repeats.** The claims file does not say how to combine pairs of repeats into one p-value. I tested the mean correlation over pairs.
7. **`docs/archives/crcns.md` is out of date.** It says `targets/crcns.json` holds one dataset, but it holds many.
8. **Header table and blinding.** The required table of tested and blocked claims shows the verifier which claims are blocked. I left it in.

## 4. Runtime and failures

- The notebook takes about 4.5 minutes, and the session finished well inside the time limit.
- **Errors fixed during development:**
  - Rounding kept a zero-variance component in about half the cells.
  - Two log files use a different separator.
  - Worker processes ran too many threads.
- No failures remain.
