# Functional networks in wide-field calcium imaging (O'Connor et al. 2022)

Tests the claims of O'Connor et al. (2022),
[doi:10.1016/j.neuroimage.2022.119735](https://doi.org/10.1016/j.neuroimage.2022.119735), on
[DANDI:000244](https://dandiarchive.org/dandiset/000244/0.260909.1523), version 0.260909.1523. The dandiset holds
raw cyan and violet frames of mouse cortex, 1.07 TB in all. This entry streams ten-minute runs, preprocesses them, and
compares connectomes, seed maps, graph measures and spectra between awake and anesthetized mice and between cell types.

| Claim | Outcome | Rests on a choice | Decided in |
|---|---|---|---|
| fig3-within-above-between | partially reproduced | no | `reproduce_o_connor_2022.ipynb` |
| fig3-connectomes-similar | reproduced | no | `reproduce_o_connor_2022.ipynb` |
| fig3-somatosensory-visual-lower-within | reproduced | yes | `reproduce_o_connor_2022.ipynb` |
| suppfig1-within-higher-infraslow | reproduced | yes | `reproduce_o_connor_2022.ipynb` |
| fig4-range-greater-infraslow | reproduced | yes | `reproduce_o_connor_2022.ipynb` |
| fig4-seed-maps-bilateral | reproduced | yes | `wakefulness_all_runs.ipynb` |
| fig4-retrosplenial-anesthesia | not reproduced | yes | `wakefulness_all_runs.ipynb` |
| fig4-somatosensory-anesthesia-infraslow | not reproduced | no | `wakefulness_all_runs.ipynb` |
| fig4-somatosensory-anesthesia-delta | partially reproduced | yes | `wakefulness_all_runs.ipynb` |
| fig4-visual-anesthesia | not reproduced | no | `wakefulness_all_runs.ipynb` |
| suppfig2-covariance | not reproduced | yes | `wakefulness_all_runs.ipynb` |
| fig5-seed-maps-bilateral | reproduced | no | `cell_types_all_runs.ipynb` |
| fig5-interneurons-differ-alike-infraslow | not reproduced | no | `cell_types_all_runs.ipynb` |
| fig5-interneurons-delta | partially reproduced | yes | `cell_types_all_runs.ipynb` |
| fig5-som-distinct-from-pv-vip | not reproduced | yes | `cell_types_all_runs.ipynb` |
| suppfig3-4-som-distinct | not reproduced | no | `cell_types_all_runs.ipynb` |
| fig6-differ-from-random | partially reproduced | yes | `reproduce_o_connor_2022.ipynb` |
| fig6-wakefulness-infraslow-no-change | not reproduced | yes | `wakefulness_all_runs.ipynb` |
| fig6-wakefulness-delta | partially reproduced | yes | `wakefulness_all_runs.ipynb` |
| fig6-som-distinct | partially reproduced | yes | `cell_types_all_runs.ipynb` |
| fig6-pv-vip-lower-modularity | not reproduced | no | `cell_types_all_runs.ipynb` |
| fig6-pv-vip-similar | not reproduced | yes | `cell_types_all_runs.ipynb` |
| fig6-pv-vip-transitivity-trend | partially reproduced | yes | `cell_types_all_runs.ipynb` |
| fig6-pv-vip-band-dependent | reproduced | yes | `cell_types_all_runs.ipynb` |
| suppfig6-7-threshold-trends | reproduced | yes | `reproduce_o_connor_2022.ipynb` |
| suppfig8-disjoint-above-60 | partially reproduced | yes | `reproduce_o_connor_2022.ipynb` |
| fig7a-wakefulness-infraslow | not reproduced | yes | `wakefulness_all_runs.ipynb` |
| fig7a-wakefulness-delta-biphasic | reproduced | yes | `wakefulness_all_runs.ipynb` |
| fig7b-cell-types | partially reproduced | no | `cell_types_all_runs.ipynb` |

"Rests on a choice" marks an outcome that another reading of what the paper leaves open would change.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The main differences are the subset of runs, an atlas projected from the Allen CCFv3 annotation, a
registration by two landmarks read by eye in each session, and graphs of 35 to 37 regions in place of 56. The attempt
record, with the reasons and every difference, is
[`attempts/o-connor-2022-01.yaml`](../../attempts/o-connor-2022-01.yaml).

Checks of the data made in the notebooks: counts of mice, runs and frames; brightness of the two channels; whether any two
runs are the same recording; whether the three files of a run follow each other; movement in the two states;
whether the landmarks agree between a mouse's two sessions; motion and the violet correction in three runs; and the fit of
the atlas and the brain mask to every session's image.

- `reproduce_o_connor_2022.ipynb`: the first three full runs of all 33 sessions, 99 of 226. It decides the claims about all
  five groups, shows the variants that need the pixels again for every claim, and shows the problems found in the files.
  About 43 minutes on four CPUs.
- `wakefulness_all_runs.ipynb`: the first six full runs of the 8 SLC mice imaged in both states, 96 runs. About 33 minutes.
- `cell_types_all_runs.ipynb`: the first six full runs of the awake sessions, 135 runs. About 46 minutes.
- `mesoscale.py`: streaming, motion correction, bleaching and violet regression, atlas, mask and registration.
  Other notebooks on this dandiset can import it.
- `connectivity.py`: networks, seed maps, graph measures and spectra from the run summaries.
- `criteria.py`: the criterion of each claim, applied to any reading of the open details.

Each notebook spends most of its time streaming. Six processes read at once, each with about 1.5 GB of memory.
