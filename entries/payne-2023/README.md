# Payne et al. (2023) from SPARC:391

Tests the findings of [Payne et al. (2023)](https://doi.org/10.1063/5.0164951) on
[SPARC:391](https://sparc.science/datasets/391), version 1. The dataset holds two bipolar pelvic nerve
recordings, bladder pressure and electrically evoked potentials of 19 anesthetized rats. The paper
cross correlates the two recordings to separate afferent from efferent activity during voiding.

Of 36 claims, 12 are reproduced, 5 partially reproduced and 19 not reproduced.

| Claim | Outcome |
|---|---|
| `fig2-synthetic-model` | Reproduced |
| `fig3a-ecap-example` | Partially reproduced |
| `table1-recording-efficiency` | Not reproduced |
| `table1-latencies` | Not reproduced |
| `table1-conduction-velocities` | Partially reproduced |
| `table1-threshold-configuration` | Reproduced |
| `table1-threshold-population` | Not reproduced |
| `fig3b-fast-afferent-peak` | Reproduced |
| `fig3b-slow-afferent-peak` | Reproduced |
| `fig3b-efferent-peak` | Reproduced |
| `fig3c-ecap-lag-alignment` | Partially reproduced |
| `c-fiber-extraction-less-robust` | Not reproduced |
| `fig4-filling-minimal` | Reproduced |
| `fig4-fast-afferent-timecourse` | Reproduced |
| `fig4-slow-afferent-timecourse` | Reproduced |
| `fig4-efferent-timecourse` | Reproduced |
| `fig5a-capsaicin-example` | Not reproduced |
| `table3-capsaicin-increase` | Not reproduced |
| `fig5a-capsaicin-no-c-fiber-peak` | Not reproduced |
| `fig5b-pge2-example` | Not reproduced |
| `table3-pge2-increase` | Not reproduced |
| `fig5b-accessory-cut-example` | Not reproduced |
| `table3-accessory-reduction` | Not reproduced |
| `accessory-cut-abolishes` | Not reproduced |
| `accessory-ttx-small-decrease` | Not reproduced |
| `fig5c-pelvic-cut-example` | Reproduced |
| `table3-pelvic-reduction` | Not reproduced |
| `pelvic-block-lidocaine-ttx` | Not reproduced |
| `table3-response-counts` | Not reproduced |
| `fig6b1-extracted-weak` | Not reproduced |
| `fig6b1-rms-weak` | Not reproduced |
| `fig6b2-integrated-strong` | Reproduced |
| `fig6-integrated-strongest` | Reproduced |
| `integrated-pressure-saline-rats` | Partially reproduced |
| `integrated-pressure-capsaicin-unaffected` | Partially reproduced |
| `integrated-pressure-capsaicin-by-rat` | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The paper does not name its rats or voids, and leaves the rules for a peak, a response and an
abolished response open. Every reading is run, and the notebook shows how the outcomes depend on them. Two rules of
this attempt matter most: a rat without a peak above zero in its saline control has no response to
change or abolish, and a crush of the proximal nerve counts as the cut of Figure 5(c), as the Methods
describe the block as a crush.
The reasons and the differences from the paper's method are in
[`attempts/payne-2023-01.yaml`](../../attempts/payne-2023-01.yaml).

Checks made on the data: file sizes against their headers, sampling rates, duplicate recordings, the
marked voids against the pressure peaks and against bursts of nerve activity, and the labels of each
intervention in the manifest, the subject sheet and the void tables.

- `reproduce_payne_2023.ipynb`: the analysis. It takes about seven minutes, half of it streaming the
  recordings.
- `line.py`: loading of the recordings, pressure, void marks and evoked potentials, the cross
  correlation, and the measures of peaks and time courses. Other notebooks on this dataset can import it.
