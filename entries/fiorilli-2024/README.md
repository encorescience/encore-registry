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
| fig2e-per-post-npr-preference | Partially reproduced |
| fig3d-light-onset-v2l-hpc | Partially reproduced |
| fig3d-light-onset-absent-s1bf-per | Not reproduced |
| fig3e-v2l-touch-suppresses-light | Partially reproduced |
| fig4c-touch-s1bf-hpc | Partially reproduced |
| fig4c-touch-absent-v2l-per | Not reproduced |
| fig4e-touch-onset-s1bf-only | Partially reproduced |
| hpc-subfields-pooled | Reproduced |
| fig8b-per-no-choice-at-turn | Not reproduced |
| fig9a-licking-defines-iop | Not reproduced (rests on an assumption) |
| GLM claims (fig5f two claims, v2l-object-auroc-control, fig8d, per-choice-cells-around-npr, fig10d, fig10f, fig10g, fig10h) | Blocked: methods underspecified |
| v2l-object-a-preference | Blocked: metadata insufficient |
| Population decoding (fig6a, fig6b, fig6c, fig6f, fig6e two claims, fig7b, fig7c, per-no-object-multisensory, fig8c) | Blocked: too large |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/fiorilli-2024-01.yaml`](../../attempts/fiorilli-2024-01.yaml).

- `reproduce_fiorilli_2024.ipynb`: the analysis. It takes about 17 minutes: 4 to stream the 25
  session pickles (5.5 GB) and 8 for the GLM fits.
- `vita.py`: reading the neo 0.8 pickles without neo (current neo cannot unpickle them), the
  area of each unit, the single-unit criteria, convolved and time-warped rates, AUROC permutation
  tests, touch onsets, licks, the proportion z-test and a batched Poisson GLM. Other notebooks on
  this dataset can import it.

Checks made on the data (notebook, cell `sanity`): sessions, trials and modality codes per session;
that the modality codes match the light and touch events (M is visuotactile, P the catch trials);
that each object goes with one side in correct trials; the order and durations of sample start,
retraction and poke; that spike times are sorted, in seconds, and agree with the files' own firing
rates; that touch frames fall on tracked video frames; the clock, by a contrast of V2L rates between
visual and tactile trials just after sample start (present) and 2 s before it (absent), and by the
first lick after the poke (median 0.31 s).

Problems found in the data: 25 sessions where the paper has 27; area labels that are missing for
most of rat-27's units and given in a different field for rat-16; per-rat and per-area unit counts
that do not match the paper's Supplementary Table S1; object codes -2 and 2 that are not described,
and no names for the objects.
