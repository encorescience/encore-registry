# Ciaramelli et al. (2021) from Dryad w3r2280qf

Tests the findings of [Ciaramelli et al. (2021)](https://doi.org/10.7554/elife.67387) on
[doi:10.5061/dryad.w3r2280qf](https://doi.org/10.5061/dryad.w3r2280qf) (version 134318), which holds the subjective
values of delayed rewards for 12 patients with vmPFC lesions and 41 controls, in a Standard condition and one with
episodic future thinking (EFT) cues, and the patients' lesion maps.

| Claim | Outcome |
|---|---|
| Patients and controls are matched | Reproduced, on an assumption: ages are known only by decade |
| Hyperbolic fits are worse in the EFT condition | Partially reproduced, on an assumption |
| Patients' EFT curves are often not monotonic | Reproduced |
| AuC: magnitude effect, its interaction with group, and the four post hoc tests (six claims) | Reproduced |
| AuC: EFT effect, with no interaction with group (two claims) | Reproduced |
| Bayesian tests of the EFT and magnitude effects (two claims) | Reproduced |
| Without the four patients with lateral prefrontal damage, and those four against the rest (two claims) | Reproduced |
| Patients make more inconsistent choices in the EFT condition | Reproduced |
| Testing site does not change the results | Reproduced |
| Lesion volumes, overlap by Brodmann area and ten bilateral lesions | Reproduced, on an assumption; the other two lesions are not both on the left, as the paper says |
| Cue-word test in Italy and in Canada (two claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made: file digests; counts by group, site, condition and amount; ranges and missing values; money against
fractions; the deposited AuC, inconsistent choices and R2 against values computed from the curves; the participant
sheets against the summary sheets; repeated curves; the grid of the adjusting procedure; the 12 lesions against the overlap map;
the lesion volumes with P3 mirrored, as its side does not fit the paper.
AuC, inconsistent choices, sheets and counts agree; the notebook shows the problems.

- `reproduce_ciaramelli_2021.ipynb`: the analysis, under a minute.
- `discounting.py`: loading the workbook and the lesion maps, AuC, hyperbolic fits, the mixed ANOVA, Fisher tests and
  the Bayes factor. Other notebooks on this dataset can import it.

The attempt record is [`attempts/ciaramelli-2021-01.yaml`](../../attempts/ciaramelli-2021-01.yaml).
