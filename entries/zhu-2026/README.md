# Zhu et al. (eLife 103255) from Dryad 7m0cfxq94

Tests the findings of [Zhu, Oh, Trepka, Chen and Moore](https://doi.org/10.7554/elife.103255) on
[Dryad 7m0cfxq94](https://doi.org/10.5061/dryad.7m0cfxq94), version id 414567, which holds binned spikes of 621
macaque V1 neurons during border ownership stimulation, their indices, and the significant interlaminar
cross-correlograms (CCGs) during grating (CRF) and border ownership (nCRF) stimulation.

| Claim | Outcome |
|---|---|
| `fig2cd-example-neurons` | Reproduced, on an assumption |
| `fig2e-bown-fraction` | Reproduced |
| `bown-all-compartments` | Reproduced |
| `bown-local-contrast-dependence` | Reproduced |
| `fig2e-unimodal-continuum` | Reproduced, on an assumption |
| `fig2e-shared-side-preference` | Reproduced |
| `fig3d-pl-crf`, `fig3d-pl-ncrf`, `fig3d-asymmetry-pen1` | Reproduced |
| `fig4-interlaminar-pair-counts` | Reproduced |
| `fig4-asymmetry-4c-23`, `-4ab-23`, `-4c-56`, `-4ab-56` | Reproduced |
| `asymmetry-shift-each-recording` | Reproduced |
| `fig4s1a-peak-lag-shift`, `fig4s1cd-stricter-criterion` | Reproduced |
| `fig5a-bown-vs-asymmetry`, `fig5a-bown-vs-asymmetry-sessions` | Reproduced |
| `fig5b-lc-vs-asymmetry`, `fig5b-lc-inconsistent-sessions` | Reproduced |
| `glm-bown-asymmetry`, `glm-lc-asymmetry` | Reproduced |
| `fig1c-crfs-overlap`, `fig1d-orientation-column` | Blocked: data missing |
| `fig3ab-lag-distance-and-order` | Blocked: data missing |
| `significant-ccg-fraction`, `fig4s1b-all-pairs-shift` | Blocked: data missing |

The ownership results are computed from spikes. The CCG results start from the paper's stored raw CCGs of pairs it had
already selected, so they check the measures and statistics, not the computation of the CCGs. The dependence of
ownership on asymmetry within pens 1 and 3 rests on the orientation the authors chose, which the paper does not explain.

Checks made on the data: file digests; counts of neurons, trials and repeats; compartments against depth; indices and
ANOVA p-values against the spikes; smoothing, asymmetry, peak, peak lag and significance against the raw CCGs; each nCRF
pair against the neurons of its layers; the direction of the CCGs against the spikes; units that share spikes.

- `reproduce_zhu_2026.ipynb`: the analysis, under a minute.
- `v1flow.py`: loading, indices, ANOVA, CCG measures and tests. Other notebooks on this dataset can import it.

The attempt record is [`attempts/zhu-2026-01.yaml`](../../attempts/zhu-2026-01.yaml).
