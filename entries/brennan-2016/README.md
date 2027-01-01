# Brennan et al. (2016) from OpenNeuro ds002322

Tests the findings of [Brennan et al. (2016)](https://doi.org/10.1016/j.bandl.2016.04.008) on
[ds002322](https://openneuro.org/datasets/ds002322/versions/1.0.4), snapshot 1.0.4: fMRI of people
listening to the first chapter of *Alice in Wonderland*, with the authors' word by word values of the
syntactic predictors. 23 participants can be used, and a variant adds one more, preprocessed here.

| Claim | Outcome | Rests on an assumption |
|---|---|---|
| quiz-scores-above-chance | Reproduced | no |
| table1-roi-timecourse-counts | Partially reproduced | yes |
| predictor-correlations | Partially reproduced | no |
| fig4-cfg-surprisal-all-rois | Partially reproduced | yes |
| fig4-pos-ngrams-four-rois | Partially reproduced | yes |
| fig4-cfg-node-counts-latl-lptl | Partially reproduced | yes |
| fig4-mg-node-counts-four-rois | Reproduced | yes |
| table1-latl-markov | Reproduced | yes |
| table1-latl-cfg | Partially reproduced | yes |
| table1-latl-mg | Not reproduced | yes |
| table1-ratl-pos-bigram-cfg-surprisal | Not reproduced | yes |
| table1-lifg-markov | Not reproduced | yes |
| table1-lifg-no-hierarchical | Not reproduced | yes |
| table1-lptl-markov | Partially reproduced | yes |
| table1-lptl-cfg | Partially reproduced | yes |
| table1-lptl-mg | Not reproduced | no |
| table1-lipl-lprem-cfg-surprisal-only | Not reproduced | yes |
| table1-mg-absent-outside-left-temporal | Not reproduced | yes |
| fig5-word-rate-localizer | Reproduced | yes |
| fig5-pos-bigram-posterior-temporal | Reproduced | no |
| fig5-pos-bigram-fusiform | Reproduced | no |
| whole-brain-no-cfg-mg-effects | Not reproduced | no |
| fig5-cfg-surprisal-uncorrected-trends | Not reproduced | yes |
| whole-brain-mg-no-clusters-liberal | Not reproduced | yes |
| whole-brain-frequency-lifg | Reproduced | no |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The region outcomes depend heavily on details the paper leaves open. The notebook runs every reading, and
seven variants. Two details matter most.

- Serial correlation in the models, which the paper does not mention. Modelling it would change eight region
  outcomes, the word trigram, part-of-speech bigram and Minimalist Grammar results in LATL among them.
- Whether word frequency and prosodic breaks were made orthogonal to Word Rate. The outcomes above take them as
  orthogonal. The paper's correlation of -0.54 between CFG surprisal and word frequency then comes out (-0.52,
  against -0.08), though only with the clitics that have no time left out. This was changed after the first
  verification, when the results of both readings were known. With the other reading seven outcomes would differ,
  among them the Word Rate map (not reproduced) and the Minimalist Grammar effect in LATL (reproduced). The six
  region outcomes among the seven differ only because the regions then lie elsewhere. The outcome for the Word
  Rate map also depends on how an ambiguous sentence of Results 3.3 is read, which its section quotes.

The notebook's summary lists these outcomes, and those with regions from a localizer with Word Rate alone. The
attempt record, with the reasons and the differences from the paper's method, is
[`attempts/brennan-2016-01.yaml`](../../attempts/brennan-2016-01.yaml).

Checks made: participants, scores and sex against the paper; file integrity; the volumes in the
preprocessed images against the raw ones, for every participant; the raw images against the T1 images, and
seven T1 images against a template; the word annotations; the movement estimate on a volume moved by
known amounts; the shared clock, from auditory cortex; the mixed-model code against statsmodels.

- `reproduce_brennan_2016.ipynb`: the analysis. It takes about a quarter of an hour, half of it reading images.
- `alice.py`: loading the images and annotations, the predictors, movement, regions, mixed models and
  cluster inference. Other notebooks on this dataset can import it.
