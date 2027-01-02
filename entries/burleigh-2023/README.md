# Burleigh, Jiang & Greening (2023) from OpenNeuro ds004393

Tests the findings of [Burleigh et al. (2023)](https://doi.org/10.1093/scan/nsac063) on [OpenNeuro
ds004393](https://openneuro.org/datasets/ds004393/versions/1.0.4), version 1.0.4, which holds fMRI,
skin conductance and ratings of 31 people conditioned to viewed and to imagined stimuli.

40 claims are reproduced, 4 partially reproduced, 8 not reproduced and 3 blocked. 21 outcomes rest on an assumption
about a method the paper leaves open. Four skin conductance outcomes depend on whether the filter
runs forwards only, as in the main reading and in the source that the group's earlier study cites
for it, or in both directions, as in the version before. They are scr-visual-acquisition,
scr-no-imagery-to-view-generalization, scr-other-pairs-not-different and scr-bayes-generalization.
A third verification round agreed with running it forwards only.

| Claim | Outcome |
|---|---|
| fear-three-way-interaction | reproduced |
| fear-percept-by-phase | reproduced |
| fear-cs-main-effect | reproduced |
| fear-imagery-acquisition | reproduced |
| fear-visual-acquisition | reproduced |
| fear-imagery-to-view-generalization | reproduced |
| fear-view-to-imagery-generalization | reproduced |
| fear-visual-phase-view-vs-imagine | reproduced |
| fear-imagery-phase-imagine-above-view | reproduced |
| fear-viewed-stimuli-between-phases | reproduced |
| fear-imagined-csplus-between-phases | reproduced |
| fear-generalized-csminus | reproduced (assumed) |
| fear-other-pairs-not-different | reproduced |
| fear-full-sample | reproduced |
| fear-no-order-effect | reproduced |
| fear-bayes-acquisition | reproduced |
| fear-bayes-generalization | reproduced |
| effort-interaction | reproduced |
| effort-pairs-not-different | reproduced |
| vividness-no-effects | reproduced |
| vividness-robust | reproduced |
| scr-three-way-interaction | reproduced (assumed) |
| scr-percept-by-phase | reproduced (assumed) |
| scr-cs-main-effect | reproduced (assumed) |
| scr-imagery-acquisition | reproduced (assumed) |
| scr-visual-acquisition | reproduced (assumed) |
| scr-no-imagery-to-view-generalization | reproduced (assumed) |
| scr-no-view-to-imagery-generalization | reproduced (assumed) |
| scr-conditioned-above-generalized-within-phase | partially reproduced (assumed) |
| scr-imagined-csplus-between-phases | reproduced (assumed) |
| scr-other-pairs-not-different | reproduced (assumed) |
| scr-no-order-effect | reproduced (assumed) |
| scr-bayes-acquisition | partially reproduced (assumed) |
| scr-bayes-generalization | partially reproduced (assumed) |
| roi-imagery-acquisition | reproduced |
| roi-visual-acquisition | reproduced (assumed) |
| roi-imagery-to-view-generalization | not reproduced (assumed) |
| roi-view-to-imagery-generalization | not reproduced |
| roi-no-csminus-above-csplus | reproduced |
| wholebrain-imagery-acquisition | reproduced |
| wholebrain-imagery-csminus-precentral | reproduced (assumed) |
| wholebrain-visual-acquisition | partially reproduced (assumed) |
| wholebrain-visual-no-csminus | reproduced |
| no-difference-visual-vs-imagery-acquisition | reproduced |
| mvpa-ain-imagery-to-visual-acquisition | not reproduced (assumed) |
| mvpa-ain-visual-to-imagery-acquisition | not reproduced |
| mvpa-ain-no-imagery-to-view-generalization | not reproduced (assumed) |
| mvpa-ain-no-view-to-imagery-generalization | reproduced (assumed) |
| mvpa-amygdala-imagery-to-visual-acquisition | not reproduced |
| mvpa-amygdala-no-visual-to-imagery-acquisition | reproduced |
| mvpa-amygdala-imagery-to-view-generalization | not reproduced |
| mvpa-amygdala-view-to-imagery-generalization | not reproduced |
| habituation-imagery-conjunction | blocked, data missing |
| visual-cortex-imagery-phase | blocked, data missing |
| visual-cortex-visual-phase | blocked, data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Checks made on the data. The trial codes were checked against the occipital response to viewed
stimuli and against the trigger channels of the SCR files, the event clock against the occipital
response and the same triggers, the 336 BOLD runs analysed (of 768) for duplicates and motion, every SCR file for
duplicates, length, noise and the response to the shock, the registration of every person and the recovery
of known displacements, and the files of version 1.0.4 against version 1.0.0. The problems found are
in the record.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/burleigh-2023-01.yaml`](../../attempts/burleigh-2023-01.yaml).

- `reproduce_burleigh_2023.ipynb`: the analysis. It takes about 20 to 40 minutes, most of it reading and
preprocessing 336 BOLD runs.
- `burleigh.py`: loading the files, the SCR measures, the first-level models, the group maps and the
cross-classification. Other notebooks on this dataset can import it.
- `feat_lite.py`: the steps of FSL's FEAT and FLAME that the paper uses, in Python.
