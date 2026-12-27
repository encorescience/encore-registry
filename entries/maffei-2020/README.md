# Maffei et al. (2020) from Zenodo record 4575702

Tests the findings of [Maffei et al. (2020)](https://doi.org/10.1371/journal.pone.0234695) on
[Zenodo record 4575702](https://zenodo.org/records/4575702), which holds the paper's group-level SPM12
analyses for three contrasts: language (Italian or Arabic), rendering mode (Forward or Backward) and their
interaction, over 12 time bins in 20 participants. The record has no behaviour, clips, participants' images or
analysis of all stimuli against rest.

| Claim | Outcome |
|---|---|
| Table 1, whole-brain clusters (eight claims) | Reproduced |
| Table 1, regions of interest (PMvs/PMd for language, PMvi for rendering mode) | Reproduced |
| FGa and FGb clusters share no voxel | Reproduced |
| Smallest effect size of Table 1 | Reproduced |
| No language effect in PMvi, MT+/V5, TVSA; no interaction in posterior regions or PMvs/PMd | Reproduced |
| Language effect in left FFA and right pITS | Reproduced, with an assumption |
| No rendering-mode effect in posterior regions or PMvs/PMd | Not reproduced; would be reproduced in the variant that allows for dependent time bins (below) |
| Interaction in PMvi | Not reproduced |
| Time courses of OTS and IOG, PMvs/PMd, left IPS | Reproduced, with an assumption |
| Time courses of FGa, right IPS and FGb, IFG-triang, lingual gyrus | Partially reproduced, with an assumption |
| Time courses of the precuneus and PMvi | Not reproduced, with an assumption |
| All stimuli against rest, IFG-triang peaks, error trials | Blocked: data missing |
| Behaviour (twelve claims) and motion energy of the clips | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and
the differences from the paper's method.

Every peak and cluster size of Table 1 comes out of the record as printed. The maps are the authors' own group
results, so this checks the table and its inference, not the analysis from participants' data. The tests per time
bin rest on the pooled error of the group model, since a test across participants needs images that are not in the
record. With an approximation of that test, the time courses of OTS and IOG, PMvs/PMd and left IPS would match less
well. The deposited model treats the time bins as independent, which its residuals contradict. In a variant that
allows for this, three of the eight whole-brain clusters (precuneus, left FGb, right IPS) are not significant.
Neither are the two rendering-mode effects (left FFA, TVSA) that count against the absence in posterior regions, at the
peak level or for the cluster inside the sphere.

Checks made: the design, degrees of freedom, contrasts and grid against the Methods; the deposited F-maps
against the deposited estimates; the covariance the model assumes against its residuals; and the direction of the
contrasts against the paper's figures as the text describes them.

- `reproduce_maffei_2020.ipynb`: the analysis. It takes about two minutes, much of it reading from Zenodo.
- `visspeech.py`: loading, SPM's random field inference for F-maps, clusters, regions of interest and tests per
  time bin.

The attempt record is [`attempts/maffei-2020-01.yaml`](../../attempts/maffei-2020-01.yaml).
