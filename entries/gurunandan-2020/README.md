# Gurunandan et al. (2020) from OpenNeuro ds003542 and ds003545

Tests the findings of [Gurunandan et al. (2020)](https://doi.org/10.1523/jneurosci.0851-20.2020) on
[ds003542](https://openneuro.org/datasets/ds003542/versions/1.0.0) (Experiment I, adults learning
Basque) and [ds003545](https://openneuro.org/datasets/ds003545/versions/1.0.0) (Experiment II,
adolescents scanned before and after English training).

| Claim | Outcome |
|---|---|
| exp1-ln-proficiency | Reproduced |
| exp1-groups-matched | Reproduced |
| exp2-ln-proficiency | Not reproduced |
| exp1-accuracy-interaction | Reproduced |
| exp1-fluency-interaction | Blocked (data missing) |
| exp1-rt-language | Blocked (data missing) |
| exp2-accuracy-language-modality | Reproduced |
| exp2-fluency-language | Blocked (data missing) |
| exp2-rt-training | Blocked (data missing) |
| fig2a-modality-differences | Partially reproduced |
| fig2b-modality-differences | Reproduced |
| fig2a-comprehension-variable-production-left | Not reproduced |
| fig2b-comprehension-variable-production-left | Reproduced |
| l1-laterality-differs-between-experiments | Reproduced |
| fig3a-l1-ln-correlation-reverses | Reproduced |
| fig3b-l1-ln-correlation-reverses | Not reproduced |
| fig3a-q-reading-speech-production | Reproduced |
| fig3b-q-reading-speech-production | Reproduced |
| fig4a-ldi-increase | Reproduced |
| fig4b-ldi-increase | Reproduced |
| fig4a-d-reading-speech-production | Partially reproduced |
| fig4b-d-reading-speech-production | Partially reproduced |
| exp2-hemisphere-switches | Partially reproduced |
| exp2-dissociation-maintained | Partially reproduced |
| fig5ia-comprehension-production-differ | Reproduced |
| fig5ib-comprehension-production-differ | Reproduced |
| fig5ia-comprehension-production-dissociate | Partially reproduced |
| fig5ib-comprehension-production-dissociate | Partially reproduced |
| fig5iia-reading-speech-same | Reproduced |
| fig5iib-reading-speech-same | Reproduced |
| fig5iia-reading-speech-converge | Reproduced |
| fig5iib-reading-speech-converge | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The laterality indices are the authors' own, from the datasets' `derivatives/` folders. They were
not recomputed from the images. Eight outcomes depend on which outlying values are left out or which
subjects are used; the notebook gives the outcome and values of each of the 23 claims
on these indices under five selections. Two results
on Figure 5 (fig5ib-comprehension-production-dissociate and fig5iia-reading-speech-converge) also depend on
how the data ellipses are fitted, which the paper does not say.

The failure of exp2-ln-proficiency is attributed to the deposited scores: `Ln_ses-02` is 46 for each of the
last eight subjects of ds003545.

Checks made: the range of the laterality indices, their marks against the 2 SD rule, group labels
across files, the paper's sample sizes and Table 1, trials per run, missing files, the scanner of
each session, and that the language mask covers both hemispheres.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/gurunandan-2020-01.yaml`](../../attempts/gurunandan-2020-01.yaml).

- `reproduce_gurunandan_2020.ipynb`: the analysis. It takes under a minute, and prints its own time.
- `laterality.py`: loading of the indices, scores and events, and the measures and tests of the
  paper. Other notebooks on these datasets can import it.
