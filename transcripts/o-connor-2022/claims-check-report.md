**Checker:** `claims/o-connor-2022.yaml: 29 claims, 29 quotes, 2 statistical values, 0 problems`. It was 28 claims before my changes, also with 0 problems.

The file is **ready** for an attempt (`ready: true`). I read it against the full text and compared its code statements with calPrep (a28fb39) and bisweb (b7b5c5a). No claim comes from outside this paper, and no claim id changed.

## Changes
- **Header M1:** the photobleach fit is now described as the code does it. The exponential is fitted to `exp(u)`, with `u` falling linearly from 1 to -1, and not to time.
- **Header M9:** I cited the Discussion's "cortical average" for averaging spectra over regions. I also noted that the 5 Hz filter edge is the Nyquist frequency at 10 Hz.
- **Header O16:** the four runs excluded for motion are mentioned only in the cell-type section, and the paper does not say if they were deposited.
- **`fig4-somatosensory-anesthesia-infraslow`, `fig4-visual-anesthesia`:** the anterior condition now requires the anesthetized map to be negative. The paper likens both to the retrosplenial seed, where it describes greater anticorrelation.
- **`fig4-somatosensory-anesthesia-delta`:** I removed the condition on the seed's own region, which the paper's sentence does not mention. It is now only reported.
- **`fig5-seed-maps-bilateral` (new):** the paper states the bilateral pattern for all neural subtypes, but only the SLC maps had a claim.
- **`fig5-interneurons-differ-alike-infraslow`:** I noted that the figure's differences have the opposite sign to the criterion.
- **`suppfig2-covariance`:** the paper's remark that the mean map patterns are preserved is now reported.
- **`suppfig6-7-threshold-trends`:** I added a rule for the case where nothing is significant at the 60th percentile.
- **`fig7a-wakefulness-delta-biphasic`:** the 0.1 Hz smoothing is now an assumption, with two other widths shown.

## Still open
- **Missing sources:** the supplement and PDF were not supplied. The Figure 6 test statistics are therefore missing, and no figure could be checked by eye.
- **Graph methods:** the paper and code do not fix the unit of observation, the Bonferroni family or the modularity partition. Any of these could decide the Figure 6 claims.
- **Atlas:** the authors' 2D atlas has no stated location, and the four excluded regions are not named.
- **Figure 3 p-values:** the two values printed for T = 26.73 differ by a factor of 97, which the paper does not explain.
- **Seed maps and spectra:** the paper describes these by eye, so the region measures, symmetry test and partial-reproduction counts are the file's own choices.
- **Remarks without a claim:** three vague remarks have none because the paper gives nothing to test them by. They concern between-network differences, interneuron heterogeneity and visual-seed heterogeneity.
