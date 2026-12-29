# Su, Kosillo, Jung et al. (2026) from dandisets 001950 and 001893

Tests the findings of [Su et al. (2026)](https://doi.org/10.1038/s41586-026-11026-0) on the anatomy,
gene expression and activity of noradrenaline neurons in the mouse locus coeruleus. The recordings are
in [DANDI:001950](https://dandiarchive.org/dandiset/001950/0.260928.2230) (task) and
[DANDI:001893](https://dandiarchive.org/dandiset/001893/0.260817.1647) (Patch-seq). The anatomy and
gene expression are read from the paper's public files outside DANDI.

| Claim | Outcome |
|---|---|
| figs12-trials-per-session | Reproduced |
| iti-mean | Partially reproduced |
| fig4c-choice-history | Reproduced |
| fig5a-engagement-reward-history | Reproduced |
| fig5e-switch-history | Reproduced |
| ed9h-spontaneous-lick-preference | Reproduced |
| fig6c-choice-change-rpe | Partially reproduced |
| fig4g-go-cue-excitation | Reproduced |
| fig4h-tonic-phasic-anticorrelation | Reproduced |
| figs15f-tonic-modulation-vs-engagement | Partially reproduced |
| fig5b-baseline-predicts-ignore | Reproduced |
| fig5c-ignore-ventral | Partially reproduced |
| fig5d-ignore-on-anatomy-axes | Partially reproduced |
| fig5g-switch-dorsal | Not reproduced |
| fig5h-switch-on-anatomy-axes | Not reproduced |
| fig5k-cortical-input-switch | Reproduced |
| figs17i-baseline-axons-vs-spiking | Reproduced |
| fig6-outcome-responsive-fraction | Reproduced |
| fig6a-outcome-space | Not reproduced |
| figs18d-outcome-not-on-anatomy-axes | Reproduced |
| fig6f-outcome-angles-nonuniform | Partially reproduced |
| fig6f-cortex-projecting-rpe-biased | Not reproduced |
| fig6g-rpe-vs-no-reward-populations | Reproduced |
| fig6h-opposing-behavior | Reproduced |
| fig6i-axons-rpe | Reproduced |
| fig6j-cortical-input-more-positive | Reproduced |
| figs14-waveform-space | Partially reproduced |
| ed15c-waveform-axis-vs-gene-and-projection | Partially reproduced |
| figs15q-spontaneous-vs-task-licks | Partially reproduced |
| figs15t-crosscorrelogram-outcome-axis | Reproduced |
| figs16-pupil-spiking | Partially reproduced |
| patchseq-sample | Reproduced |
| patchseq-ne-identity | Partially reproduced |
| patchseq-ap-waveform-spinal-vs-cortex | Reproduced |
| patchseq-ap-waveform-spinal-vs-cerebellum | Reproduced |
| patchseq-tau-cortex-vs-spinal | Partially reproduced |
| patchseq-tau-cortex-vs-cerebellum | Partially reproduced |
| lc-definition | Partially reproduced |
| axon-density | Blocked: methods underspecified |
| axon-length-and-branching | Reproduced |
| single-neuron-primary-targets | Reproduced |
| markov-renewal-model | Reproduced |
| cortical-innervation-by-distance | Reproduced |
| mapseq-consistent | Reproduced |
| dorsal-ventral-projection-targets | Reproduced |
| retrograde-dorsal-cortex-ventral-spinal | Reproduced |
| snrnaseq-single-cluster | Blocked: methods underspecified |
| pseudospace-graded-genes | Reproduced |
| merfish-pseudospace-dorsal-ventral | Reproduced |
| retroseq-projection-gene-space | Reproduced |
| projection-and-expression-axes | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The reasons, the numbers and the differences from the paper's method are in the attempt record,
[attempts/su-2026-02.yaml](../../attempts/su-2026-02.yaml).

Files:

- `su_2026_task_physiology.ipynb`: behaviour, spiking, axonal calcium and pupil in the task (31 claims)
- `su_2026_patchseq.ipynb`: Patch-seq recordings and the identity of the cells (6 claims)
- `su_2026_anatomy_genes.ipynb`: anatomy and gene expression (14 claims, two blocked)
- `earlier_findings.ipynb`: findings of an earlier attempt that this one, made without sight of it, did not report, checked on 001893 (no claims)
- `lcne_data.py`: streaming readers for both dandisets
- `lcne.py`, `lcne_claims.py`, `lcne_qmodel.py`: measures and tests of part 1, and the Q-learning model
- `lcne_patch.py`, `lcne_reads.py`: slice recordings, and marker genes in raw reads
- `lcne_morph.py`, `lcne_public.py`: reconstructions and atlas, and the other public tables
