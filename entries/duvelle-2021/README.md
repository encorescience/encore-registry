# Duvelle, Grieves et al. (2021) from EBRAINS 10.25493/7NJQ-ANH

Tests the findings of [Duvelle et al. (2021)](https://doi.org/10.1016/j.cub.2021.01.005) on
[EBRAINS 10.25493/7NJQ-ANH](https://doi.org/10.25493/7NJQ-ANH), version v1, which holds the behaviour,
spikes, rate maps and place fields of 557 units from five rats in 30 sequences of five sessions in a
four-room maze whose doors were locked both ways (Closed-Door) or one way (One-Way).

| Outcome | Claims |
|---|---|
| Reproduced | 30 |
| Partially reproduced | 3 |
| Not reproduced | 2 |
| Blocked | 0 |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The two claims not reproduced are the lower locked-side push rate in One-Way C1 by the paper's post hoc
test (Table 1, D versus E) and the median cross-box correlation of 0.10 in O2 (Figure 4D). For the first,
the same test on the closed minus open difference gives the three F values of Table 1 (7.94, 32.53 and
7.54) and C1 p = 0.0026, so the paper most likely tested that difference; whether the claim should be
read that way is asked of a reader. For the second, the paper's code computes the figure on O1, where the
median is 0.101, but the data still differ from the 2-field shuffle there (Holm p = 0.0075), so O1 would
not meet the claim either. The three partial outcomes are the place-cell proportion test (the paper's
chi-square cannot come from its counts), one first-foraging condition (O2, distance 2) and the waveform
height of Table S2. The counts of sequences, units, place cells and fields match the paper exactly.
The behavioural statistics follow the paper's own `runRMANOVA.m` and `runANOVAN.m`, deposited with the data.
They reproduce the F values and post hoc p-values of Table 1 rows D, E, F, G and J, row I under the code's
Closed-Door-only design, and row D versus E only on the closed minus open difference. The remapping
patterns, the Figure S5D test and the door, box-centre and dummy-door positions of Figure 3D follow the
paper's scripts too. The attempt record, with the reasons, the differences from the paper's method and
the verifier's two rounds, is [`attempts/duvelle-2021-01.yaml`](../../attempts/duvelle-2021-01.yaml).

Checks made on the data: counts per rat, sequence type and session; 50 Hz position sampling; session
durations against the position time stamps; every spike inside its session's position span; the 2 cm map
bins and the maze frame from the positions; door coordinates against the positions at door-push flags;
push counts against the event flags; deposited push rates, session correlations and place fields against
recomputations from the deposited maps; the dataset's place-cell labels against the paper's classification
rule; the deposited Fuhs matrices and shuffle file against the paper's code; the door, box-centre and dummy-door
positions against those of the paper's code.

- `reproduce_duvelle_2021.ipynb`: the analysis. It takes about eight minutes, half of it reading and parsing
  the two MATLAB tables (1.4 GB) into memory; it needs about 4.5 GB of memory.
- `fourroom.py`: loading the MATLAB tables through the EBRAINS data proxy, map correlations, the Fuhs
  metric (as the Methods define it and as the paper's code computes it), field detection, and the ANOVA and
  post hoc of the paper's `runRMANOVA.m` and `runANOVAN.m`. Other notebooks on this dataset can import it.
