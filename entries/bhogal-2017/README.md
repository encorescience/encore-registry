# Bhogal & Mani (2017) from PhysioNet osv 1.0.0

Tests the findings of [Bhogal and Mani (2017)](https://doi.org/10.3389/fphys.2017.00555) on
[PhysioNet osv 1.0.0](https://physionet.org/content/osv/1.0.0/), which holds one hour of pulse
oximetry (SpO2, 1 sample/s) from each of the paper's 36 participants, their sex, age, BMI and
smoking status, and the authors' MATLAB script for one record.

| Claim | Outcome |
|---|---|
| 36 participants, 20 young and 16 old, ages differ | Reproduced |
| Mean SpO2 97.7 % and mean SD 0.707 % | Reproduced |
| Poincare SD2 (0.987) larger than SD1 (0.500) | Partially reproduced |
| Mean SpO2 inversely correlated with SD (r = -0.734) | Reproduced |
| DFA alpha1 1.30 and alpha2 0.87 | Reproduced (assumed DFA split) |
| DFA exponents not correlated with mean SpO2 | Not reproduced |
| Sample entropy 0.877 (m = 2, r = 0.2) | Not reproduced |
| Sample entropy below respiratory rate and near heart rate variability | Reproduced |
| Sample entropy inversely correlated with mean SpO2 (r = -0.779) | Partially reproduced |
| MSE increases with scale | Reproduced |
| Sum of MSE inversely correlated with mean SpO2 (r = -0.66) | Reproduced |
| No age difference in mean SpO2, SD, alpha1, alpha2 | Reproduced |
| No age difference in sample entropy | Reproduced |
| MSE lower in the old group (two-way ANOVA) | Reproduced |
| No sex difference | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The DFA, sample entropy and MSE values, computed as the deposited script and the PhysioNet programs
it calls (dfa.c, mse.c, sampen.m) compute them, reproduce the paper's. The notebook uses Python ports
of these programs in `osv.py`; neither the script nor the programs were run. Its DFA split (box sizes 4 to 45 and 49 to N/4) gives
Table 1's exponents, and a two-line fit to the mean DFA curve breaks between box sizes 41 and 45,
next to that split. The paper's sample entropy of 0.877 matches the m = 0 estimate that
`sampen(A,2,0.2)` returns first, where the Methods state m = 2 (0.112 here). The paper's SD1 of
0.500 matches the SD of SpO2 divided by sqrt(2), where the standard SD1 is 0.153. The MSE age
effect holds in the ANOVA on the 40 group-by-scale means the paper's degrees of freedom imply, but
not with participants as the unit (p = 0.17 to 0.21).

Checks made on the data: every file's SHA-256 against the version's list; sampling rate, units and
length of every record; the WFDB and text copies against each other; the header comments against
`participants.csv`; group and sex counts and ages against the Methods; and every pair of records for
a shared stretch of signal (none). Eight records hold SpO2 values above 100 %, and smoking status is
written five ways.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bhogal-2017-01.yaml`](../../attempts/bhogal-2017-01.yaml).

- `reproduce_bhogal_2017.ipynb`: the analysis. It takes about three minutes.
- `osv.py`: loading with checksums, and the measures as PhysioNet's dfa.c, sampen.m and mse.c
  compute them. Other notebooks on this dataset can import it.
