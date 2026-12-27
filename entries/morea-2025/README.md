# Morea, Francis, Herzog & Manassi (2025) from OSF 4rn7p

Tests the findings of [Morea et al. (2025)](https://doi.org/10.1167/jov.25.12.16), "Dynamics of
vision: Grouping takes longer than crowding", on [OSF 4rn7p](https://osf.io/4rn7p/), which holds
one vernier threshold per observer and condition for each of the paper's four experiments and the
LAMINART simulation code with one simulated trial per condition.

| Claim | Outcome |
|---|---|
| Exp. 1: flanked thresholds above the unflanked vernier at 160 ms | Reproduced |
| Exp. 1: duration by flanker interaction | Reproduced |
| Exp. 1: less crowding with Cubes or Rectangles than Lines at 160 ms | Reproduced |
| Exp. 1: strong crowding by every flanker at 20 ms | Partially reproduced |
| Exp. 1: no difference between flankers at 20 ms | Reproduced |
| Exp. 1: thresholds drop from 20 to 160 ms for Cubes and Rectangles, not Lines | Reproduced |
| Exp. 1: model evidence follows the behaviour | Reproduced |
| Exp. 1: model segments the Cubes, not the Lines, by 160 ms | Reproduced |
| Exp. 2: strong crowding at 20 ms | Reproduced |
| Exp. 2: flanker by design interaction | Partially reproduced |
| Exp. 2: Cubes preview reduces crowding | Reproduced |
| Exp. 2: Lines preview does not | Reproduced |
| Exp. 2: postview does not change crowding | Reproduced |
| Exp. 2: preview improvement comparable to 160 ms (rests on an assumption) | Reproduced |
| Exp. 2: model evidence follows the behaviour | Reproduced |
| Exp. 3: effect of ISI | Partially reproduced |
| Exp. 3: preview effect up to 1,000 ms, not at 1,500 or 2,000 ms | Reproduced |
| Exp. 3: model evidence correlates with thresholds (r = -0.83) | Reproduced |
| Exp. 4: effect of the intermediate frame | Reproduced |
| Exp. 4: Cubes and Rectangles frames keep uncrowding | Reproduced |
| Exp. 4: Triangles and Central-Rectangle frames keep uncrowding | Reproduced |
| Exp. 4: Scrambled Cubes and Lines frames abolish it | Not reproduced |
| Exp. 4: Table 1 pairwise comparisons | Reproduced |
| Exp. 4: model evidence correlates with thresholds (r = -0.81) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The three partial outcomes come from numbers the paper prints that the data do not give: the
Rectangles and Cubes values of one Experiment 1 test appear exchanged, Experiment 2's
interaction F matches its design main effect, and Experiment 3's ANOVA F(7, 64) matches no
repeated-measures analysis. The one claim not reproduced is a claim of absence: the paper's
own test, which the data reproduce to its printed t and d, gives Scrambled Cubes an FDR-adjusted
p of 0.047, which the paper prints as 0.05 and calls not significant. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/morea-2025-01.yaml`](../../attempts/morea-2025-01.yaml).

Checks made on the data: the SHA-256 of every file against the target list; observer and
condition counts against the paper; threshold ranges against the PEST cap; the earlier versions of
`EXP3.csv` and `OSFfiles.zip` against the pinned ones; the deposited model evidence against the
contrast scores and the window of the simulation code, whose windows and GIF scaling are
printed line by line. The files hold no time series, so there is
no clock to check.

- `reproduce_morea_2025.ipynb`: the analysis. It runs in under a minute.
- `preview.py`: reading the files at their pinned versions, the repeated-measures ANOVAs and
  contrasts, and the model results. Other notebooks on this project can import it.
