# Fiorilli et al. (2024) from EBRAINS dataset 10.25493/AM91-2D

Tests the findings of [Fiorilli et al. (2024)](https://doi.org/10.1093/cercor/bhae002) on
[EBRAINS 10.25493/AM91-2D](https://doi.org/10.25493/AM91-2D) (v1), which holds tetrode
recordings from S1BF, V2L, PER and HPC of 4 rats in 25 sessions of a visual, tactile and
visuotactile object discrimination task, with trial tables, whisker touches per video frame and
lick events.

| Claim | Outcome |
|---|---|
| unit-counts | Not reproduced |
| fig1d-above-chance | Reproduced |
| fig1d-multisensory-better | Reproduced |
| fig1e-multisensory-regardless-of-touches | Reproduced |
| fig2d-per-no-sampling-preference | Not reproduced |
| fig2c-sensory-choice-phase | Partially reproduced |
| fig2e-per-post-npr-preference | Not reproduced |
| fig3d-light-onset-v2l-hpc | Partially reproduced |
| fig3d-light-onset-absent-s1bf-per | Not reproduced |
| fig3e-v2l-touch-suppresses-light | Not reproduced (rests on an assumption) |
| fig4c-touch-s1bf-hpc | Partially reproduced |
| fig4c-touch-absent-v2l-per | Not reproduced |
| fig4e-touch-onset-s1bf-only | Partially reproduced |
| hpc-subfields-pooled | Reproduced |
| fig8b-per-no-choice-at-turn | Not reproduced |
| fig9a-licking-defines-iop | Partially reproduced (rests on an assumption) |
| fig5f-v2l-visual-object-cells, fig5f-no-object-cells-other-areas | Not reproduced (rest on an assumption) |
| v2l-object-auroc-control | Reproduced (rests on an assumption) |
| NPR-aligned GLM claims (fig8d, per-choice-cells-around-npr, fig10d, fig10f, fig10g, fig10h) | Blocked: methods underspecified |
| v2l-object-a-preference | Blocked: metadata insufficient |
| Population decoding (fig6a, fig6b, fig6c, fig6f, fig6e two claims, fig7b, fig7c, per-no-object-multisensory, fig8c) | Blocked: too large |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The light responses (fig3d, fig3e) are measured in the 200 ms after the light onset, with
multisensory trials aligned on it, as the Results and the Fig. 3 legend say. The Methods put the
window after the start of sampling, which in most multisensory trials comes before the light; that
reading would make fig3e partially reproduced, and leaves fig3d as it is.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/fiorilli-2024-01.yaml`](../../attempts/fiorilli-2024-01.yaml).

- `reproduce_fiorilli_2024.ipynb`: the analysis. It takes about 41 minutes: about 3 to stream the
  25 session pickles (5.5 GB), 2 for the Poisson GLM fits, and 29 for the permutation tests of the
  GLM, run in 4 processes.
- `vita.py`: reading the neo 0.8 pickles without neo (current neo cannot unpickle them), the
  area of each unit, the single-unit criteria, convolved and time-warped rates, AUROC permutation
  tests, touch onsets, licks, the proportion z-test, a batched Poisson GLM and its permutation test. Other notebooks on
  this dataset can import it.

Checks made on the data (notebook, cell `sanity`): sessions, trials and modality codes per session;
that the modality codes match the light and touch events (M is visuotactile, P the catch trials);
that each object goes with one side in correct trials; the order and durations of sample start,
retraction and poke; that spike times are sorted, in seconds, and agree with the files' own firing
rates; that touch frames fall on tracked video frames; the clock, by a contrast of V2L rates between
visual and tactile trials just after sample start (present) and 2 s before it (absent), and by the
first lick after the poke (median 0.31 s); the time of the light against the start of sampling by
trial type; the noise trials of the dataset's own loader (`code/Io.py`); the unit annotations and
the block's unit criteria. Whether the video frames share the spikes' clock could not be established:
the mean S1BF rate shows no response after touch onsets.

Problems found in the data: 25 sessions where the paper has 27; area labels that are missing for
most of rat-27's units and given in a different field for rat-16; per-rat and per-area unit counts
that do not match the paper's Supplementary Table S1; tetrodes per area that do not match the data
descriptor's Table 1; object codes -2 and 2 that are not described, and no names for the objects; a
`sample_start` event that marks the light in V trials and the first touch in T trials and in most VT
trials, without description.
