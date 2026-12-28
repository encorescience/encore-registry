# Dominguez-Alvaro et al. (2019) from EBRAINS QDQJ-V0Z

Tests the findings of [Dominguez-Alvaro et al. (2019)](https://doi.org/10.1523/eneuro.0140-19.2019) on
[EBRAINS QDQJ-V0Z](https://doi.org/10.25493/QDQJ-V0Z), version v1: tables of 3477 synapses from 15 FIB/SEM stacks of
Layer II of the human transentorhinal cortex, in five control cases. The paper's five Alzheimer's disease cases are not in it.

| Claim | Outcome |
|---|---|
| table2-control-as-targets | Reproduced |
| table2-control-ss-targets | Reproduced (assumption) |
| table2-1-control-cases | Reproduced |
| table2-2-control-type-target-association | Reproduced |
| control-as-prefer-spine-heads | Reproduced |
| control-ss-prefer-shafts | Reproduced |
| fig4-control-type-by-target | Reproduced |
| fig5-control-single-multiple | Partially reproduced |
| fig6-control-curvature-by-target | Reproduced |
| table3-control-sas-by-target | Reproduced (assumption) |
| table2-ad-as-targets | Blocked: data missing |
| table2-ad-ss-targets | Blocked: data missing |
| ad-as-prefer-spine-heads | Blocked: data missing |
| ad-ss-prefer-shafts | Blocked: data missing |
| fig4-ad-type-by-target | Blocked: data missing |
| fig5-ad-single-multiple | Blocked: data missing |
| fig6-ad-curvature-by-target | Blocked: data missing |
| table3-ad-sas-by-target | Blocked: data missing |
| fig7-ad-fewer-as-on-spine-heads | Blocked: data missing |
| fig7-ad-more-as-on-shafts | Blocked: data missing |
| fig7-spine-necks-no-difference | Blocked: data missing |
| fig7-ss-targets-similar | Blocked: data missing |
| sas-size-by-target-control-vs-ad | Blocked: data missing |
| ad-interindividual-variability | Blocked: data missing |
| table6-cross-species-pattern | Reproduced |
| table4-control-as-shapes | Reproduced |
| table4-control-ss-shapes | Partially reproduced |
| table4-1-control-cases | Reproduced |
| fig1c-control-horseshoe-more-in-ss | Reproduced |
| fig1c-control-type-share-by-shape | Partially reproduced |
| fig8-control-macular-as-smaller | Reproduced |
| table5-control-macular-ss-smaller | Reproduced |
| table5-control-sas-by-shape | Reproduced |
| table4-ad-as-shapes | Blocked: data missing |
| table4-ad-ss-shapes | Blocked: data missing |
| fig1d-ad-type-share-by-shape | Blocked: data missing |
| fig1b-ad-more-fragmented-as | Blocked: data missing |
| fig1b-other-shapes-not-different | Blocked: data missing |
| fig8-ad-macular-as-smaller | Blocked: data missing |
| table5-ad-macular-ss-smaller | Blocked: data missing |
| table5-ad-sas-by-shape | Blocked: data missing |
| fig8-as-size-control-vs-ad | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data: number of cases, stacks and synapses; units and voxel size; whether sizes are corrected for
shrinkage (they are not); repeated synapses (none by size or position); the tags against the paper's counts by case; the counting
frame of each spreadsheet, from the frames' geometry (the orthogonal frame in all 15 stacks, the adaptive one in 14, as the session of
AB1 stack 1 does not store the tissue edges); what the data descriptor says and omits; the archives' records for a deposit of the AD cases; and the types, tags and notes of all 15 EspINA sessions against the spreadsheets.

- `reproduce_dominguez_alvaro_2019.ipynb`: the analysis, about a minute, most of it reading files.
- `tec_synapses.py`: loading, tags, chi-square, Kruskal-Wallis and Dunn's tests, shared spines, counting frames, EspINA sessions, the data descriptor and archive searches.

The record is [`attempts/dominguez-alvaro-2019-01.yaml`](../../attempts/dominguez-alvaro-2019-01.yaml).
