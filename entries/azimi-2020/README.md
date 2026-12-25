# Azimi et al. (2020) from Dryad dataset 931zcrjgk

Tests the findings of [Azimi et al. (2020)](https://doi.org/10.7554/eLife.53552) on
[DRYAD:931zcrjgk](https://doi.org/10.5061/dryad.931zcrjgk) (version id 56799), which holds the traces behind Figures 3 to 9: RCaMP
imaging and multi-unit activity in mouse visual cortex with and without photostimulation of the dorsal raphe nucleus.

Of 49 claims, 31 are reproduced, 10 partially reproduced, 5 not reproduced and 3 blocked because their data are not in the dataset.

| Claim | Outcome |
|---|---|
| fig1s1-drn-activation | blocked, data missing |
| fig2-suppression-beyond-v1 | blocked, data missing |
| fig3a-spontaneous-ca-whole-window | reproduced |
| fig3a-suppression-onset-ca | not reproduced |
| fig3a-spontaneous-ca-early-window | reproduced |
| fig3b-suppression-onset-mua | not reproduced |
| fig3b-spontaneous-mua-early | partially reproduced, on an assumption |
| fig3b-spontaneous-mua-sustained | reproduced |
| fig4-spontaneous-divisive | reproduced |
| fig5bi-amplitude-suppressed | reproduced |
| fig5bi-early-amplitude-below-component | reproduced |
| fig5bii-baseline-follows-spontaneous | reproduced, on an assumption |
| fig5biii-magnitude-suppressed | reproduced |
| fig5biii-magnitude-equals-component | not reproduced |
| fig5ci-amplitude-reduction-ca | partially reproduced, on an assumption |
| fig5ci-amplitude-reduction-mua | partially reproduced |
| fig5cii-magnitude-reduction-ca | partially reproduced |
| fig5cii-magnitude-reduction-mua | reproduced, on an assumption |
| fig5s1-mua-baseline-explained | reproduced |
| fig5s2-evoked-divisive | reproduced, on an assumption |
| fig5s3-sham-no-effect | blocked, data missing |
| fig6b-mdl-magnitude-restored | reproduced, on an assumption |
| fig6b-mdl-baseline-still-suppressed | partially reproduced, on an assumption |
| fig6b-mdl-late-rise-reduced | not reproduced |
| fig6d-way-spontaneous-suppression-abolished | reproduced, on an assumption |
| fig6d-way-magnitude-still-suppressed | reproduced, on an assumption |
| fig7a-mdl-reduces-magnitude-suppression | reproduced |
| fig7a-way-leaves-magnitude-suppression | reproduced |
| fig7b-way-abolishes-spontaneous-suppression | reproduced, on an assumption |
| fig7b-mdl-leaves-spontaneous-suppression | reproduced, on an assumption |
| fig8-contrast-tuning-shifted-down | reproduced |
| fig8bi-low-contrast-suppression | partially reproduced |
| fig8bii-spontaneous-suppression-18 | reproduced |
| fig8d-normalization-needs-spontaneous | reproduced |
| fig8dii-mua-same-normalization | reproduced |
| fig8s1-duration-shorter | partially reproduced, on an assumption |
| fig8s1-latency-longer | reproduced |
| fig9-awake-suppression-weaker | reproduced, on an assumption |
| fig9bi-awake-component-equals-response | not reproduced, on an assumption |
| fig9c-awake-normalization-by-gain | reproduced |
| fig9bii-spontaneous-suppressed-both-states | partially reproduced, on an assumption |
| fig9s2-baseline-weight-larger-anesthetized | reproduced, on an assumption |
| fig9s2-low-contrast-weights-anesthetized | partially reproduced |
| fig9s2-awake-biased-to-evoked | reproduced |
| fig9s2-equal-spontaneous-simulation | partially reproduced |
| fig9s2-gain-smaller-awake | reproduced |
| awake-remaining-magnitude-higher | reproduced |
| awake-earlier-peak | reproduced, on an assumption |
| awake-spontaneous-at-peak-smaller | reproduced, on an assumption |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"On an assumption" marks outcomes that rest on a method detail the paper leaves open. The attempt record,
[`attempts/azimi-2020-01.yaml`](../../attempts/azimi-2020-01.yaml), gives each assumption, the numbers and the findings about the data.

Checks made on the data: counts of mice and units, the sampling rate from the ripple of the 20 Hz light, the times
of the gratings from the response latencies (in the awake table these do not confirm the onset used, which is borrowed from its anesthetized counterpart), the presence of the light from the first sample of the two anesthetized imaging contrast tables, the evoked component against Vph minus Sph, and traces that appear in more than one table.
The notebook prints the file's SHA-256. It does not compare it with the one Dryad lists; the registry does that when it downloads the file.

- `reproduce_azimi_2020.ipynb`: the analysis. It takes about two minutes.
- `azimi.py`: reads the MATLAB `table` objects without MATLAB, and holds the windows, tests and fits. Other notebooks on this dataset can import it.
