# Racz et al. (2025) from Zenodo 14808296

Tests the findings of [Racz et al. (2025)](https://doi.org/10.1038/s41537-025-00568-3) on the raw EEG and clinical
data they deposited as [ZENODO:14808296](https://zenodo.org/records/14808296), 38 patients with schizophrenia (SZ) and
39 healthy controls (HC).

| Claim | From the raw EEG | From the authors' preprocessed EEG |
|---|---|---|
| The groups match in age, sex and education | Reproduced | Not applicable |
| Clinical characteristics of the patients | Reproduced | Not applicable |
| MARA removes about 27 components, no group difference | Partially reproduced | Partially reproduced (27.59, HC 26.68, SZ 28.53) |
| Low and high slopes equal at F5, not at P3 | Not reproduced | Reproduced |
| High range steeper at 36 of 55 channels, HC | Not reproduced | Reproduced (36) |
| High range steeper at 35 of 55 channels, SZ | Not reproduced | Reproduced (35) |
| Bimodality strongest over parieto-occipital and central regions | Not reproduced | Reproduced |
| Mean slopes do not differ between groups | Reproduced | Reproduced |
| Broadband slope does not differ | Reproduced | Reproduced |
| Variability of the high-range slope lower in SZ, dorsal attention network | Partially reproduced | Reproduced |
| Same tendency in the visual network | Reproduced | Reproduced |
| Same tendency in the somatomotor network | Not reproduced | Reproduced |
| Lower but not significant in the other three networks | Partially reproduced | Reproduced |
| Reduction clearest over parieto-occipital and left frontal channels | Partially reproduced | Reproduced |
| Variability of the low-range slope does not differ | Reproduced | Reproduced |
| Variability correlates negatively with positive PANSS | Not reproduced | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The outcomes are those of the raw EEG, preprocessed as the Methods say. The authors' preprocessed EEG, from their code
repository, gives the paper's statistics to the printed digits, except the number of removed components. It did not go through the filter the Methods describe.
That filter makes even noise with a single slope look bimodal at every channel, so the outcomes for the bimodality (Figures 1
and 3) are failures of the described preprocessing and do not contradict the paper's finding. With the filter's gain taken out, the
raw EEG shows the paper's pattern, at more channels. The significance in the dorsal attention network after correction and the correlation with
PANSS depend on which ICA components are removed, and three outcomes of Figure 4 depend on the random seed of the ICA.

Two pairs of participants share one recording (`sch_002` and `sch_021`, `sch_108` and `sch_110`). Use one of each.

Checks made and passed: header values against file sizes in all 77 recordings, sampling rate and units, epochs inside their
recordings, each raw epoch against the authors' preprocessed epoch, PANSS sums against their items, and the counts of enrolled and
analyzed participants.

- `reproduce_racz_2025.ipynb`: the analysis. It takes about 53 minutes, most of it ICA under ten combinations of filter reading and seed.
- `preprocessing_controls.ipynb`: controls that decide no outcome. Filtering the whole recording before the epoch is cut, and
  the authors' filters with more ICA seeds and steps. It takes about 42 minutes.
- `ei_slopes.py`: reading the recordings in place, preprocessing with ICA and MARA, IRASA and the statistics. Other
  notebooks on this dataset can import it.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/racz-2025-01.yaml`](../../attempts/racz-2025-01.yaml).
