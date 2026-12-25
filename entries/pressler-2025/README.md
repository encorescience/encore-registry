# Pressler and Strowbridge (2025) from dandiset 001789

Tests the findings of [Pressler and Strowbridge (2025)](https://doi.org/10.1523/jneurosci.1198-25.2025) that can be tested on
[DANDI:001789](https://dandiarchive.org/dandiset/001789/0.260423.1609), which holds 149 files of recordings from single cells or pairs in slices of the rat olfactory bulb (at least one cell is in two files).

| Claim | Outcome |
|---|---|
| fig1a-gc-epsp-latency | Reproduced |
| fig1c-ccpa-peak | Partially reproduced |
| fig1e-ccpa-initial-integral | Reproduced |
| fig1f-ccpa-initial-slope | Partially reproduced (rests on an assumption) |
| fig1ef-apv-initial-unchanged | Reproduced (rests on an assumption) |
| fig1h-ccpa-attenuation-declines | Reproduced |
| fig1i-apv-attenuation-grows | Reproduced |
| fig2c-ccpa-mc-no-change | Reproduced |
| fig2c-apv-mc-reduces | Reproduced (rests on an assumption) |
| fig2d-calcium-current-unchanged | Reproduced (rests on an assumption) |
| fig2e-ccpa-mtc-no-change | Reproduced |
| fig2e-apv-mtc-reduces | Reproduced (rests on an assumption) |
| fig3a-dendrodendritic-slopes | Reproduced |
| fig3b-spontaneous-slopes | Reproduced |
| fig3b-slope-amplitude | Reproduced |
| fig3c-truncated-gc-slopes | Partially reproduced |
| fig3e-landd-slope-larger | Partially reproduced |
| fig4b-adenosine-spontaneous-rate | Reproduced (rests on an assumption) |
| fig4-adenosine-amplitude-ns | Not reproduced |
| fig4d-ccpa-spontaneous-rate | Reproduced (rests on an assumption) |
| fig4e-adenosine-prefers-landd | Reproduced (rests on an assumption) |
| fig4f-ccpa-prefers-landd | Partially reproduced (rests on an assumption) |
| fig5b-ccpa-amplitude | Reproduced |
| fig5c-ccpa-probability | Reproduced |
| fig5e-glomerular-probability | Partially reproduced (rests on an assumption) |
| fig7c-etc-hyperpolarized | Reproduced (rests on an assumption) |
| fig7c-etc-larger-than-mc-mtc | Reproduced (rests on an assumption) |
| fig7c-mc-mtc-no-change | Reproduced (rests on an assumption) |
| fig9c-osn-gc-integral | Reproduced (rests on an assumption) |
| fig9d-osn-attenuation-declines | Reproduced (rests on an assumption) |
| Spiking and IPSCs of Figures 7F to 7J, 8 and 9F (twelve claims) | Blocked: the files hold the command potential |
| Figures 1A (block), 1B, 3D, 3E (paired-pulse ratio), 4C, 5A, 5F, 5G, 6, 7D, 8B, 8C and results without a figure (twenty claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data: units and ranges, sampling rates against the mains frequency, stimulus times from the artifacts, the length of the voltage step, the number of cells per figure,
the noise of the granule cells against that of the cells the event threshold is set on, sweeps stored more than once, and cells stored in two files. The problems they found, the assumptions and the differences from the paper's method are in
[`attempts/pressler-2025-01.yaml`](../../attempts/pressler-2025-01.yaml).

- `reproduce_pressler_2025.ipynb`: the analysis. It takes under two minutes, a third of it streaming the files.
- `ob_slice.py`: loading the files, average responses, EPSP slopes and the event detector. Other notebooks on this dandiset can import it.
