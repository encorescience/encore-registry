# Risk-taking in the balloon task (Schonberg et al. 2012)

Tests the findings of Schonberg et al. (2012), *Decreasing ventromedial prefrontal cortex activity
during sequential risk-taking*, doi:10.3389/fnins.2012.00080, on OpenNeuro ds000001, snapshot 1.0.0.

| Claim | Outcome |
|---|---|
| `table1-pumps-by-balloon` | Blocked: data missing |
| `table1-adjusted-pumps-by-balloon` | Blocked: data missing |
| `adjusted-pumps-below-tolerance` | Blocked: data missing |
| `table1-number-of-trials` | Blocked: data missing |
| `table1-cashout-trials` | Blocked: data missing |
| `table1-trial-win` | Blocked: data missing |
| `rt-no-balloon-effect` | Blocked: data missing |
| `rt-run-effect` | Reproduced |
| `no-run-effect` | Partially reproduced |
| `no-balloon-run-interaction` | Blocked: data missing |
| `fig3a-parametric-risk-regions` | Reproduced |
| `fig3a-vmpfc-decrease` | Reproduced |
| `fig3a-temporal-decrease` | Reproduced (resting on an assumption) |
| `vmpfc-decrease-vs-baseline` | Reproduced (resting on an assumption) |
| `no-difference-between-balloons` | Blocked: data missing |
| `fig3b-average-pumps` | Reproduced |
| `fig3b-average-control-dmn` | Reproduced |
| `pumps-rt-occipital` | Reproduced |
| `pumps-rt-no-negative` | Reproduced |
| `cash-parametric` | Reproduced |
| `cash-parametric-no-negative` | Reproduced |
| `fig4a-cash-average` | Reproduced |
| `cash-average-no-negative` | Reproduced |
| `fig4b-cash-rt` | Reproduced |
| `cash-rt-no-negative` | Reproduced |
| `fig5a-explosion-parametric` | Reproduced |
| `explosion-parametric-no-negative` | Reproduced |
| `fig5b-explosion-average` | Reproduced |
| `fig5b-explosion-vmpfc-negative` | Not reproduced |
| `explosion-no-ventral-striatum` | Reproduced |
| `table2-peak-z` | Partially reproduced |
| `neurosynth-vmpfc-terms` | Reproduced (resting on an assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

- `behaviour.ipynb`: the checks of the dataset, the effect of run on behaviour, and the NeuroSynth
  look-up. About two minutes.
- `imaging.ipynb`: the fMRI analysis from the raw images to the group maps, for every reading of the
  model. About 55 minutes on four processors.
- `bart.py`: reading the snapshot, FSL 4.1.6, preprocessing, first level, group level, and the
  matching to Table 2. Other notebooks on this dataset can import it.
- `flame1.py`: the group fit of FSL 4.1.6 (FLAME 1 with outlier de-weighting), compiled with numba.
- `behaviour.py`: behavioural measures and the NeuroSynth posterior.

Checks made: the counts of trials and cash-outs, age and sex against the paper; the files of every
snapshot against each other; image sizes; head motion; registration; the clock of the events against
the images, by the variance explained and by the response of visual cortex; coverage of the frontal lobe;
the group result without the two participants who stand out; slow response times; and the Python fits against the FSL programs.

The notebook downloads FSL 4.1.6 from the Debian archive and its templates and atlas from NeuroDebian
into a temporary directory. FSL's licence allows non-commercial use only.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/schonberg-2012-01.yaml`](../../attempts/schonberg-2012-01.yaml).
