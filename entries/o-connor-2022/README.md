# Functional networks in wide-field calcium imaging (O'Connor et al. 2022)

Tests the claims of O'Connor et al. (2022),
[doi:10.1016/j.neuroimage.2022.119735](https://doi.org/10.1016/j.neuroimage.2022.119735), on
[DANDI:000244](https://dandiarchive.org/dandiset/000244/0.260909.1523), version 0.260909.1523. The dandiset holds
raw cyan and violet frames of mouse cortex, 1.07 TB in all. This entry streams 99 of its 226 ten-minute runs,
the first three full ones of each session, preprocesses them, and compares connectomes, seed maps, graph
measures and spectra between awake and anesthetized mice and between cell types.

| Claim | Outcome | Rests on a choice the paper leaves open |
|---|---|---|
| fig3-within-above-between | partially reproduced | no |
| fig3-connectomes-similar | reproduced | no |
| fig3-somatosensory-visual-lower-within | reproduced | yes |
| suppfig1-within-higher-infraslow | reproduced | yes |
| fig4-range-greater-infraslow | reproduced | no |
| fig4-seed-maps-bilateral | reproduced | yes |
| fig4-retrosplenial-anesthesia | partially reproduced | no |
| fig4-somatosensory-anesthesia-infraslow | not reproduced | no |
| fig4-somatosensory-anesthesia-delta | reproduced | yes |
| fig4-visual-anesthesia | not reproduced | no |
| suppfig2-covariance | partially reproduced | yes |
| fig5-seed-maps-bilateral | reproduced | no |
| fig5-interneurons-differ-alike-infraslow | not reproduced | no |
| fig5-interneurons-delta | reproduced | yes |
| fig5-som-distinct-from-pv-vip | not reproduced | yes |
| suppfig3-4-som-distinct | not reproduced | no |
| fig6-differ-from-random | partially reproduced | yes |
| fig6-wakefulness-infraslow-no-change | not reproduced | yes |
| fig6-wakefulness-delta | partially reproduced | yes |
| fig6-som-distinct | not reproduced | yes |
| fig6-pv-vip-lower-modularity | not reproduced | no |
| fig6-pv-vip-similar | not reproduced | yes |
| fig6-pv-vip-transitivity-trend | not reproduced | yes |
| fig6-pv-vip-band-dependent | reproduced | yes |
| suppfig6-7-threshold-trends | reproduced | yes |
| suppfig8-disjoint-above-60 | partially reproduced | yes |
| fig7a-wakefulness-infraslow | not reproduced | yes |
| fig7a-wakefulness-delta-biphasic | partially reproduced | yes |
| fig7b-cell-types | partially reproduced | no |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The main differences are the subset of runs, an atlas projected from the Allen CCFv3 annotation, a
registration by two landmarks read by eye in each session, and graphs of 40 regions in place of 56. The attempt
record, with the reasons and every difference, is
[`attempts/o-connor-2022-01.yaml`](../../attempts/o-connor-2022-01.yaml).

Checks of the data made in the notebook: counts of mice, runs and frames; brightness of the two channels; whether any two
runs are the same recording; whether the three files of a run follow each other; movement in the two states;
whether the landmarks agree between a mouse's two sessions; shifts between runs; bleaching; and the fit of
the atlas to every session's image.

- `reproduce_o_connor_2022.ipynb`: the analysis. It takes about 42 minutes on four CPUs, most of it streaming, and
  about 6 GB of memory.
- `mesoscale.py`: streaming, motion correction, bleaching and violet regression, atlas and registration.
  Other notebooks on this dandiset can import it.
- `connectivity.py`: networks, seed maps, graph measures and spectra from the run summaries.
