# Kim et al. (2010) from PhysioNet sex-differences-hearing-loss

Tests the findings of [Kim et al. (2010)](https://doi.org/10.3342/ceo.2010.3.1.27) on
[PHYSIONET:sex-differences-hearing-loss](https://physionet.org/content/sex-differences-hearing-loss/1.0.0/),
version 1.0.0, which holds sex, age and pure-tone thresholds of both ears for 910 men and 3,174 women.
The analysis leaves out 140 of them who break the paper's rule on asymmetric hearing.
It is a larger collection that overlaps the paper's 214 men and 902 women, and does not mark which subjects
the paper used.

| Claim | Outcome |
|---|---|
| Thresholds correlate with age at every frequency in both sexes | Reproduced |
| Mean thresholds rise with every decade of age | Reproduced |
| Reference levels for men (Table 1) | Partially reproduced: 23 of 24 means |
| Reference levels for women (Table 1) | Partially reproduced: 21 of 30 means |
| Women hear better at 4 and 8 kHz after adjusting for age (Table 2) | Partially reproduced: the 8 kHz coefficient is outside 10% |
| No sex effect at 0.25 to 2 kHz (Table 2) | Not reproduced, resting on an assumption |
| Age effect at all frequencies (Table 2) | Partially reproduced: 1 and 2 kHz are just outside 10% (reproduced if the 140 are kept) |
| Rates of change at 0.25 and 8 kHz (Figure 3) | Partially reproduced: two of four slopes |
| Thresholds change faster at the higher frequencies | Reproduced |
| Men change faster than women at 4 and 8 kHz | Reproduced, though only 34 to 38% (interaction test) or 18 to 23% (separate slopes) of subsamples of the paper's size show it |
| No difference in rate at 0.25 to 2 kHz | Partially reproduced: two of four frequencies |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The sample is 3.5 times the paper's, so it detects small differences that the paper's sample could miss.
The notebook draws subsamples of the paper's size to show how much each result depends on this.

Checks made on the data: the counts of men and women, the age range, the 5 dB steps, missing values, the order
of the columns (each frequency correlates best between ears with itself), repeated rows, and the rule on
asymmetric hearing. The last one failed: 140 subjects exceed the limit the README gives.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/kim-2010-01.yaml`](../../attempts/kim-2010-01.yaml).

- `reproduce_kim_2010.ipynb`: the analysis. It takes about two minutes.
- `hearing.py`: loading the table, the regressions, the claims' criteria and the subsamples. Other notebooks
  on this dataset can import it.
