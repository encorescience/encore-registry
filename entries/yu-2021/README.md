# Yu, Niu, Krook-Magnuson & He (2021) from FIGSHARE:14150336

Tests the findings of [Yu et al. (2021)](https://doi.org/10.1038/s41467-021-22743-7) that can be tested on
[FIGSHARE:14150336](https://doi.org/10.6084/m9.figshare.14150336.v2), version 2: the sorted spikes of ten rats
under isoflurane, with focused ultrasound at S1 and at the electrode shank (Figure 5).

| Claim | Outcome |
|---|---|
| fig5ab-unit-classes | reproduced |
| fig5a-rsu-prf-effect | reproduced |
| fig5a-rsu-posthoc | reproduced (assumption) |
| fig5b-fsu-no-prf-effect | reproduced |
| fig5c-interaction | reproduced |
| fig5eg-sshk-unit-classes | reproduced (assumption) |
| fig5e-sshk100-rsu-no-effect | reproduced |
| fig5f-sshk100-fsu-no-effect | reproduced |
| fig5gh-sshk43-no-effect | partially reproduced (assumption) |
| supp6ad-firing-only-with-tfus | not reproduced (assumption) |
| fig3a-mua-time-locked | not reproduced (assumption) |
| arf-range | not reproduced |
| safety-low-mi-and-heating | reproduced |
| The other 35 claims (Figures 2, 3b to 4, 6, 7 and supplementary figures) | blocked, data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Two claims (arf-range and safety-low-mi-and-heating) are arithmetic on parameters the paper prints.

Checks made on the data: file MD5, unit counts by condition and label, animals and recordings present, spike
time range and order, units of IP and AHP, sampling rate, trials per unit, response after onset, spikes shared
between units, intervals between spikes, the step and scale of the time axis, and the deposited script against the deposited
table. The spike times before and after onset turned out to be on different scales; results on a restored scale are shown as
variants and decide no outcome. Their absolute size is assumed, not measured. The problems
they found, the reasons for each outcome and the differences from the paper's method are in
[`attempts/yu-2021-01.yaml`](../../attempts/yu-2021-01.yaml).

- `reproduce_yu_2021.ipynb`: the analysis. It takes about two minutes.
- `tfus.py`: loading the deposit, the normalized rate as described and as the script computes it, k-means
  classes, the tests, the comparison of spike trains between units, and the scale of the time axis.
