# Rocha et al. (2020) from PhysioNet maternal-visceral-adipose 1.0.0

Tests the findings of [Rocha et al. (2020)](https://doi.org/10.1371/journal.pone.0232155) on
[PhysioNet maternal-visceral-adipose 1.0.0](https://physionet.org/content/maternal-visceral-adipose/1.0.0/)
(doi:10.13026/p729-7p53, the version the paper cites), a table of the 133 pregnant women of the
paper's final sample with their visceral adipose tissue (VAT) depth, pre-gravid BMI, other
measures at inclusion, and delivery outcomes including gestational diabetes (GDM).

| Claim | Outcome |
|---|---|
| Cohort of 133 women, 18 with GDM (13.5%), 55.6% of them obese | Reproduced |
| BMI groups of 53, 36 and 44 women, and the sample description | Reproduced |
| Age, ethnicity and gestational age similar across BMI groups | Reproduced |
| Past pregnancies differ across BMI groups (2, 1, 2), middle group apart | Partially reproduced |
| Fasting glucose higher with BMI | Reproduced |
| C-sections more common in obese women | Not reproduced |
| Birth weight and GDM incidence do not differ significantly across BMI groups | Reproduced |
| VAT rises across BMI groups, each pair differing | Partially reproduced |
| VAT larger in obese women | Reproduced |
| VAT larger in women with GDM (55.4 and 42.5 mm, SD 11.4 each) | Partially reproduced |
| ROC optimum at 45 mm | Reproduced |
| Odds ratios and screening performance of VAT at 45 and 47 mm, total, non-obese and obese (9 claims) | Reproduced |
| Odds ratio and performance of pre-gravid obesity | Reproduced |
| VAT at 45 mm better than BMI as a screen, with similar accuracy | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The 2 by 2 counts at 45 mm in the total sample and the non-obese group, the crude 45 mm odds
ratios (total and non-obese) and the non-obese adjusted 45 mm odds ratio come out as the paper
prints them. The other odds ratios of Table 2 differ from the printed values but lie inside the
paper's intervals, and at 47 mm the counts give PPV 26.4% and NPV 95.0% where the paper prints 26.9
and 94.0. The partial outcomes come from pairwise tests that the paper does not name and that give
a different pattern, and from two values that differ from the paper. The C-section claim is not
reproduced: the test across the three groups is not significant and one percentage is outside
tolerance. The fasting glucose difference across the three groups holds by one-way ANOVA with Tukey
HSD at p = 0.049, and leaving out one woman at a time moves it to 0.05 or above in 61 of 102
cases. One woman has no BMI in the file, though the paper places her in the obese group; with her
counted obese, the obese 45 mm row of Table 2 matches to the decimal, and the obese 47 mm row does
not. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/rocha-2020-01.yaml`](../../attempts/rocha-2020-01.yaml).

Checks made on the data: the SHA-256 of each file read against the version's checksums; every
column's type, range and missing values against legend.txt; the units (VAT in mm, BMI in kg/m2,
glucose in mg/dL, birth weight in g); the 'weeks,days' format of gestational ages; the codes of
the coded variables; duplicate rows (none); the inclusion and exclusion criteria of the paper.

- `reproduce_rocha_2020.ipynb`: the analysis. It runs in under a minute.
- `vat.py`: loading the table with its checksum, the BMI groups, the logistic regressions, ROC
  cut-offs, screening measures and group tests. Other notebooks on this dataset can import it.
