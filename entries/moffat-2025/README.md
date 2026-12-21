# Moffat and Cross (2025) from OSF wh2m3

Tests the findings of [Moffat and Cross (2025)](https://doi.org/10.1162/imag.a.962) on
[OSF:wh2m3](https://osf.io/wh2m3/), which holds the trial-level synchrony estimates and enjoyment
ratings of 43 participants, the kinematic measures of the 40 dyad videos, the trait scores, the
recognition rates, the per-ROI fNIRS GLM estimates, and the authors' analysis script, its rendered
output and the fitted models. Every file is at version 1.

| Claim | Outcome |
|---|---|
| Descriptive statistics (Supplementary Table 1) | Reproduced |
| Underestimation in both conditions | Reproduced |
| Less underestimation for performed movements | Reproduced |
| Body competence and empathy go with less underestimation | Reproduced (seed-sensitive) |
| Self-esteem and autistic traits: trends | Reproduced |
| Extraversion and body perception: no association | Reproduced |
| No trait slope differs between conditions | Reproduced |
| Enjoyment goes with less underestimation | Reproduced |
| Complexity goes with less underestimation | Reproduced |
| Recognition: no association | Reproduced (with the script's recognition rate) |
| Brain, conditions aggregated: IPL trends only | Reproduced (seed-sensitive) |
| Brain, performed: left IFG, STG, right MC, IPL | Reproduced (seed-sensitive) |
| Brain, unknown: no association | Reproduced |
| Brain, performed minus unknown contrasts | Partially reproduced (right MC on the HPD boundary) |
| Inverted responses with large underestimation | Reproduced |
| Body competence moderation (exploratory) | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's numbers come out of the deposited data with the deposited script's models, refit
here in Python. The trait model's reported slopes need the fNIRS priors that the deposited fit
`beh_m1.rds` stores; the priors the script assigns to it give slopes about twice as large. The
brain claims are tested with the brain-model formula the paper's Results print, as the claims
file fixes it; the script's model adds condition interactions with recognition and enjoyment, and
with it the right MC contrast is also substantial, as in Table 1. The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/moffat-2025-01.yaml`](../../attempts/moffat-2025-01.yaml).

Checks made on the data: the files' hashes against the target list; participant, trial, video,
ROI and condition counts; ranges of every variable used; the age summary against the Methods; the
data stored in the deposited trait-model fit against the tables; the posterior of each of the six deposited fits against its
refit here; the recognition rates against the trial table; the enjoyment slope's HPD against the authors'
rendered output `Analysis.html`; and a contrast of motor HbO
between mirroring and viewing, consistent with the condition labels. The fNIRS table holds GLM
estimates only, so their timing against the trials cannot be checked.

- `reproduce_moffat_2025.ipynb`: the analysis. It takes about 32 minutes, almost all of it
  sampling about 200 Bayesian model fits.
- `synchrony.py`: loading the tables as Analysis.Rmd prepares them, brms-style Gaussian multilevel
  models in numpyro, emmeans-style estimates and HPD intervals, and readers for the priors, data and
  posterior draws stored in the authors' fitted models. Other notebooks on this project can import it.
