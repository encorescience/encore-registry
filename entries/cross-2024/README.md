# Cross, Darda, Moffat, Muñoz, Humphries & Kirsch (2024) from OSF byje6

Tests the findings of [Cross et al. (2024)](https://doi.org/10.1038/s41598-024-72659-7) on the OSF
project [byje6](https://osf.io/byje6/) ("Double Dance"). The project holds participant by condition
mean ratings from the behavioural experiment (2012 and 2023 samples) and the fMRI experiment, ROI
responses for 19 action observation and 9 theory of mind regions, the stimulus videos and the
authors' R code. It holds no fMRI images, so the whole-brain findings cannot be tested.

| Claim | Outcome |
|---|---|
| Behavioural: synchrony raises enjoyment; gaze and the interaction do not | Reproduced |
| Behavioural: year affects enjoyment, age and dance experience do not | Reproduced |
| Behavioural: synchrony, gaze and their interaction raise togetherness; post hoc order | Reproduced |
| Behavioural: age predicts togetherness (negatively), dance experience does not | Reproduced (assumption) |
| Behavioural: variance explained, 7.3% and 36.9% | Reproduced |
| Behavioural: the 2012 and 2023 samples do not differ in results | Partially reproduced (assumption) |
| fMRI ratings: synchrony raises enjoyment; gaze only marginal | Reproduced |
| fMRI ratings: enjoyment and togetherness associated | Partially reproduced (assumption) |
| fMRI ratings: synchrony and gaze raise togetherness, no interaction | Reproduced |
| fMRI ratings: covariates of togetherness | Partially reproduced |
| fMRI ratings: variance explained, 45.5% and 63.7% | Reproduced |
| AON: gaze effects in 12 ROIs, synchrony effects in 4, age in right STS, left IFG interaction | Reproduced |
| ToM: gaze in right STS, synchrony in vmPFC, dmPFC and right TPJ, no other effects | Reproduced |
| ROI responses and ratings: enjoyment (AON), togetherness (AON) | Reproduced |
| ROI responses and ratings: enjoyment in left TPJ | Reproduced (assumption) |
| ROI responses and ratings: togetherness in left temporal pole | Partially reproduced (assumption) |
| Whole-brain analyses (four claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The models are refitted in Python. They match Supplementary Tables 1a and 2a and the emmeans and
emtrends output the authors deposited with their code, so the partial outcomes come from the
claims' criteria and from what the paper says, not from the fitting. Checks made in the notebook:
the pinned files against the current OSF listing; participant, condition and row counts; rating
ranges; the condition codes of each file against the R script's mapping; the per-participant
direction of the fMRI ratings (the counterbalanced button mapping is already undone in the files);
duplicates among participants' ROI profiles; the fitting, and the Kenward-Roger degrees of freedom,
against the authors' own deposited model output. Every fMRI claim is also run leaving out each
participant in turn, since the Methods report 19 participants and the files hold 20; several ROI
findings rest on single participants. The attempt record, with the reasons and the differences from
the paper's method, is [`attempts/cross-2024-01.yaml`](../../attempts/cross-2024-01.yaml).

- `reproduce_cross_2024.ipynb`: the analysis. It takes about two minutes.
- `doubledance.py`: loading the pinned files with hash checks, the condition coding of the authors'
  code, and a small linear mixed model fitter (ML or REML, Satterthwaite and Kenward-Roger degrees
  of freedom, Nakagawa R², emmeans-style contrasts and Tukey adjustment). Other notebooks on this project can
  import it.
