# Buffolo et al. (2021) from Zenodo record 17805854

Tests the findings of [Buffolo, Petrosino, Albini et al. (2021)](https://doi.org/10.1038/s41419-021-03465-6)
that can be tested on [ZENODO:17805854](https://zenodo.org/records/17805854), one Excel workbook with the
values behind parts of Figures 1, 3 and 6 for cultured mouse cortical neurons.

| Claim | Outcome |
|---|---|
| T cell supernatant raises REST protein in neurons (Figure 1e) | Not reproduced |
| T cell supernatant raises nuclear β-catenin in neurons (Figure 1h) | Reproduced for the deposited values, on an assumption |
| IL-1β lowers excitatory synapse density in ΔCre neurons (Figure 6b) | Not reproduced, on an assumption |
| IL-1β no longer lowers it in REST-knockout neurons (Figure 6b) | Reproduced by the letter of the criterion, on an assumption |
| The other 38 claims | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

REST protein is higher with supernatant, as in the paper, with p = 0.054 by the paper's test. Excitatory
synapse density is lower with IL-1β in ΔCre neurons, as in the paper, and not significantly so by the
paper's test (uncorrected p = 0.157). The assumption is that each deposited value is one data point; the
record does not say what a value is.

Nuclear β-catenin is higher over 26 and 30 deposited values, which may not be independent; with one mean per
normalisation block (2 against 2) p = 0.19. The missing effect of IL-1β in REST-knockout neurons is weak support
for occlusion, because the effect in ΔCre neurons is not significant either (interaction p = 0.754).

Checks made: the file's MD5; the groups, counts and ranges of every measure; that values are relative to
control (the control means are 1, except for VGLUT); that every nonzero VGLUT and β-catenin value is a whole
number divided by the control mean of one block. The attempt record is
[`attempts/buffolo-2021-01.yaml`](../../attempts/buffolo-2021-01.yaml).

- `reproduce_buffolo_2021.ipynb`: the analysis. It takes less than a minute.
- `deposited.py`: loads the workbook by measure and group, and holds the tests.
