# Peng et al. (2018) from OpenNeuro ds005777

Tests the findings of [Peng et al. (2018)](https://doi.org/10.3389/fnhum.2018.00394) on
[OPENNEURO:ds005777](https://openneuro.org/datasets/ds005777/versions/1.0.1), snapshot 1.0.1, the raw
fNIRS recordings of 14 men who received painful and mild electrical stimuli before and after oral
morphine or placebo.

| Claim | Outcome |
|---|---|
| table1-trial-counts | Reproduced |
| fig3a-noxious-ba10-decrease | Partially reproduced |
| fig3a-innocuous-weaker | Reproduced |
| fig3b-lateral-pfc-no-response | Reproduced |
| fig4c-morphine-60min-attenuation | Reproduced |
| fig4a-inverted-u | Reproduced |
| fig4b-placebo-decreases | Reproduced |
| fig4c-placebo-no-change | Reproduced |
| fig4c-morphine-vs-placebo-60min | Reproduced |
| fig4c-weaker-at-all-post-scans | Reproduced |
| fig4c-pre-scans-equal | Reproduced |
| fig4-post-hoc-power | Not reproduced |
| fig5a-morphine-maps | Reproduced |
| fig5b-placebo-maps | Partially reproduced |
| fig5c-min-t-within-morphine | Partially reproduced |
| fig5c-min-t-morphine-vs-placebo | Not reproduced |
| fig6-innocuous-no-modulation | Not reproduced |
| fig6-innocuous-larger-at-30min | Reproduced |
| s1-responders | Partially reproduced |
| fig7-s1-channels | Reproduced |
| fig8c-s1-morphine-attenuation | Not reproduced |
| fig8c-s1-placebo-no-change | Reproduced |
| fig9-s1-maps | Partially reproduced |
| recovery-90min | Reproduced |
| figs1-vas-lower-after-morphine | Blocked |
| figs1-vas-not-significant | Blocked |
| figs15-rating-no-effect | Blocked |
| figs3-s5-hbt-ba10 | Reproduced |
| figs4-hbr-ba10 | Partially reproduced |
| figs10-hbr-s1 | Partially reproduced |
| figs11-hbt-s1 | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The paper does not give its artifact thresholds, the subjects it left out, the channel numbers of
the files, or how responses were normalized in detail, and one
stimulus of sub-010 has a time that is most likely mistyped (36 s for 360 s). The files also mark eight stimuli -1 without saying
what that means; the BA 10 analysis drops them and the S1 analysis does not. Each is an assumption here, and the notebook shows the
results under the other readings. The attempt record, with the reasons and the differences from the paper's
method, is [`attempts/peng-2018-01.yaml`](../../attempts/peng-2018-01.yaml).

Checks made on the data: counts of subjects, visits, scans, channels and stimuli; wavelengths, distances, sampling
and intensity range; recordings deposited twice (none); the visit key and subject order against the
paper's Table 1; and the timing of the group responses, which is consistent with a shared clock but does not
prove it for each recording.

- `reproduce_peng_2018.ipynb`: the analysis. It takes between 4 and 5 minutes.
- `nirs_morphine.py`: reading the files, the pre-processing, HRF and GLM, and the group maps. Other
  notebooks on this dataset can import it.
