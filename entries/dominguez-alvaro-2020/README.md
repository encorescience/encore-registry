# Dominguez-Alvaro et al. (2020) from EBRAINS 3GMJ-FEZ

Tests the findings of [Dominguez-Alvaro et al. (2020)](https://doi.org/10.1093/cercor/bhaa233) on
[EBRAINS 3GMJ-FEZ](https://doi.org/10.25493/3GMJ-FEZ), version v1, which holds the segmented synapses
of all 24 FIB/SEM stacks of the paper: layers II and III of the medial entorhinal cortex of four people.

All 32 claims were tested: 29 reproduced, 2 partially reproduced, 1 not reproduced.

| Claims | Outcome |
|---|---|
| Counts, density, AS and SS proportions (5 claims) | Reproduced |
| Synapse positions fit complete spatial randomness | Partially reproduced, on an assumption |
| Size of the synaptic junction by type and layer (5) | Reproduced |
| Shape proportions, horseshoe synapses, shape by layer (5) | Reproduced |
| Macular AS are smaller; AS of one shape do not differ between layers (2) | Reproduced |
| SS size does not differ significantly between shapes | Not reproduced |
| Postsynaptic targets, preferences, layers (7) | Reproduced, two on an assumption |
| Single and multiple synapses per spine head | Partially reproduced |
| Size by postsynaptic target (4) | Reproduced, two on an assumption |
| Overall shape and target split | Reproduced |

Four outcomes are fragile. The spatial claim depends on which synapses and which volume are analysed. That AS size does not
differ between targets in layer III rests on case means and on one large neck synapse. That SS size differs between shapes
is marginal when tested on case means. That AS of one shape do not differ between layers depends on the
Mann-Whitney test, which the criterion names: the t-test that the Methods' own rule would pick finds fragmented
AS larger in layer III (P = 0.043 for area, 0.046 for perimeter).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data, shown in the notebook: the section counts against the Methods (equal) and the raw stack
volumes (0.7 and 0.6% above the paper's totals),
the case means of size against Supplementary Table 2, duplicates between stacks, agreement of the two tables of
each stack, agreement of the tables with the 48 `.seg` archives, missing values,
and the synapses that the notes name as partners. The attempt record, with the reasons, is
[`attempts/dominguez-alvaro-2020-01.yaml`](../../attempts/dominguez-alvaro-2020-01.yaml).

- `reproduce_dominguez_alvaro_2020.ipynb`: the analysis. It takes seven to eight minutes (its last code cell prints the time), most of it the simulations
  of the spatial claim.
- `ec_synapses.py`: loading the tables, counting frames and section outlines, reading the tags and notes, the F, G and K
  functions, and the choice of test by the rule of the Methods. Other notebooks on this dataset can import it.
