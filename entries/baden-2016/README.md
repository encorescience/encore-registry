# Baden et al. (2016) from Dryad d9v38

Tests the findings of [Baden et al. (2016)](https://doi.org/10.1038/nature16468), "The functional diversity of retinal ganglion
cells in the mouse", on [DRYAD:d9v38](https://doi.org/10.5061/dryad.d9v38) (version id 615): calcium responses of 11,210 cells of the
mouse ganglion cell layer, with the paper's clusters, groups, stains and genetic labels.

| Claim | Outcome |
|---|---|
| dataset-size | Reproduced |
| cells-per-field | Reproduced |
| ventral-chromatic-preference | Reproduced, on an assumption |
| immunolabel-counts | Reproduced |
| spikes-predict-calcium | Blocked: data missing |
| cluster-numbers-bic | Not reproduced, on an assumption |
| clustering-consistency | Reproduced, on an assumption |
| joint-clustering-misses-ds-types | Reproduced, on an assumption |
| gad-staining-separates-clusters | Partially reproduced |
| groups-46-rgc-32-dac-14 | Reproduced |
| dac-fraction | Reproduced |
| ds-and-nonds-groups | Partially reproduced |
| known-types-accounted-for | Partially reproduced |
| fingerprint-group-sizes | Reproduced |
| groups-uniform-in-space | Blocked: methods underspecified |
| broad-types-consistent-across-experiments | Blocked: methods underspecified |
| coverage-factor-mean | Reproduced, on an assumption |
| high-cf-groups-hold-several-types | Reproduced |
| more-than-32-types | Reproduced |
| alpha-large-somata | Reproduced |
| mini-alpha-smaller-rf | Reproduced |
| alpha-smi32-positive-mini-not | Reproduced |
| sustained-off-alpha-moderate-smi32 | Reproduced |
| on-alpha-pv-positive-mini-not | Reproduced |
| alpha-mini-independent-mosaics | Blocked: methods underspecified |
| mini-alpha-smaller-arbours | Blocked: data missing |
| g10-local-edge-detector | Reproduced |
| g11-reduced-leading-edge | Reproduced |
| g28-contrast-suppressed-on | Reproduced |
| g2-new-off-ds | Reproduced |
| ds-cells-share | Reproduced |
| dsi-does-not-separate-ds | Reproduced, on an assumption |
| ds-groups-single-direction | Blocked: data missing |
| ds-groups-several-directions | Blocked: data missing |
| os-cells-share | Reproduced |
| os-enriched-groups | Partially reproduced |
| os-preferred-orientations | Blocked: data missing |
| g17-diverse-to-other-bars | Blocked: data missing |
| pv-line-many-types | Reproduced |
| pcp2-line-types | Reproduced |
| ipl-map-polarity-kinetics | Blocked: data missing |
| ipl-map-jamb-exception | Blocked: data missing |
| groups-span-polarity-and-locality | Partially reproduced |
| few-groups-prefer-high-frequency | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: file digests; counts by retina and field; no recording deposited twice; quality indices, selection,
mean traces, tuning p-values and the ON-OFF index recomputed from the repeats; receptive field maps recovered from the noise
traces and stimuli; somata and receptive field centres on the same axes, for placing fields. Those that failed are the findings of the attempt record,
[`attempts/baden-2016-01.yaml`](../../attempts/baden-2016-01.yaml).

- `reproduce_baden_2016.ipynb`: the analysis. It takes about 18 minutes, nearly all of it the clustering.
- `rgc.py`: loading the file, and the paper's measures: tuning, sparse PCA features, mixture model, soma positions. Other notebooks on this
  dataset can import it. Dryad files need a token, so it reads them where the registry stages them (`docs/archives/dryad.md`).
