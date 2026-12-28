# Zhu et al. (eLife 103255) from Dryad 7m0cfxq94

Tests the findings of [Zhu, Oh, Trepka, Chen and Moore](https://doi.org/10.7554/elife.103255) on
[Dryad 7m0cfxq94](https://doi.org/10.5061/dryad.7m0cfxq94), version id 414567, which holds binned spikes of 621
macaque V1 neurons during border ownership stimulation, their indices, and the significant interlaminar
cross-correlograms (CCGs) during grating (CRF) and border ownership (nCRF) stimulation.

| Claim | Outcome |
|---|---|
| `fig2cd-example-neurons` | Reproduced, on an assumption |
| `fig2e-bown-fraction` | Reproduced, on an assumption |
| `bown-all-compartments` | Reproduced, on an assumption |
| `bown-local-contrast-dependence` | Reproduced, on an assumption |
| `fig2e-unimodal-continuum` | Partially reproduced, on an assumption |
| `fig2e-shared-side-preference` | Reproduced, on an assumption |
| `fig3d-pl-crf`, `fig3d-pl-ncrf`, `fig3d-asymmetry-pen1` | Reproduced |
| `fig4-interlaminar-pair-counts` | Reproduced |
| `fig4-asymmetry-4c-23`, `-4ab-23`, `-4c-56`, `-4ab-56` | Reproduced |
| `asymmetry-shift-each-recording` | Reproduced |
| `fig4s1a-peak-lag-shift`, `fig4s1cd-stricter-criterion` | Reproduced |
| `fig5a-bown-vs-asymmetry` | Reproduced |
| `fig5a-bown-vs-asymmetry-sessions` | Reproduced, on an assumption |
| `fig5b-lc-vs-asymmetry`, `fig5b-lc-inconsistent-sessions` | Reproduced, on an assumption |
| `glm-bown-asymmetry`, `glm-lc-asymmetry` | Reproduced, on an assumption |
| `fig1c-crfs-overlap`, `fig1d-orientation-column` | Blocked: data missing |
| `fig3ab-lag-distance-and-order` | Blocked: data missing |
| `significant-ccg-fraction`, `fig4s1b-all-pairs-shift` | Blocked: data missing |

The ownership results are computed from spikes. The CCG results start from the paper's stored raw CCGs of pairs it had
already selected, so they check the measures and statistics, not the computation of the CCGs. 
Nine outcomes assume the orientation at which the authors stored the indices, which the paper does not explain. At the
orientation of the largest population response each of them would change; ownership would then depend on compartment, and
the slope on asymmetry within pen 1 would vanish.

The paper and the criteria treat pairs of neurons as independent. The notebook repeats the pair tests with neurons as the unit:
the pooled ownership slope and part of the shifts stay significant, and other shifts and the linear model's coefficient do not.

Eight units share most of their spikes with another unit. Without them the comparisons keep their direction and significance, but
five values leave their tolerance, and `fig3d-asymmetry-pen1`, `fig3d-pl-ncrf`, `fig5b-lc-inconsistent-sessions` and
`glm-lc-asymmetry` would be partially reproduced.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from
the paper's method.

Checks made on the data: file digests; counts of neurons, trials and repeats; compartments against depth; indices and
ANOVA p-values against the spikes; smoothing, asymmetry, peak, peak lag and significance against the raw CCGs; each nCRF
pair against the neurons of its layers; the direction, peak lag and asymmetry of the nCRF CCGs against the spikes; units that share spikes.

- `reproduce_zhu_2026.ipynb`: the analysis, about two minutes.
- `v1flow.py`: loading, indices, ANOVA, CCG measures and tests. Other notebooks on this dataset can import it.

The attempt record is [`attempts/zhu-2026-01.yaml`](../../attempts/zhu-2026-01.yaml).
